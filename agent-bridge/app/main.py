from __future__ import annotations

import asyncio
import hmac
from copy import deepcopy
from datetime import datetime, timezone
from threading import Lock
from typing import Any
from uuid import uuid4

import httpx
from fastapi import Depends, FastAPI, Header, HTTPException, Request, Response, status
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    bridge_api_key: str
    openhands_base_url: str = "http://127.0.0.1:8000"
    openhands_session_api_key: str
    openhands_working_dir: str = "workspace/project"
    llm_api_key: str | None = None
    llm_model: str = "openai/gpt-4.1"
    llm_base_url: str | None = None
    http_timeout_seconds: float = 20.0


settings = Settings()
app = FastAPI(
    title="Private Ragnarok Mobile OpenHands Bridge",
    version="0.1.0",
    description="Authenticated developer gateway and task runner for OpenHands.",
)

TASKS: dict[str, dict[str, Any]] = {}
TASKS_LOCK = Lock()
MAX_TASK_RECORDS = 100


class TaskRequest(BaseModel):
    task: str = Field(min_length=10, max_length=5000)


async def require_bridge_key(
    x_bridge_key: str | None = Header(default=None, alias="X-Bridge-Key"),
) -> None:
    if not x_bridge_key or not hmac.compare_digest(x_bridge_key, settings.bridge_api_key):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing or invalid bridge API key")


def openhands_headers() -> dict[str, str]:
    return {
        "X-Session-API-Key": settings.openhands_session_api_key,
        "Accept": "application/json",
    }


def upstream_url(path: str) -> str:
    return f"{settings.openhands_base_url.rstrip('/')}/{path.lstrip('/')}"


async def forward(
    method: str,
    path: str,
    *,
    body: Any = None,
    params: dict[str, Any] | None = None,
) -> Response:
    try:
        async with httpx.AsyncClient(timeout=settings.http_timeout_seconds) as client:
            upstream = await client.request(
                method,
                upstream_url(path),
                headers=openhands_headers(),
                json=body if body is not None else None,
                params=params,
            )
    except httpx.TimeoutException as exc:
        raise HTTPException(status_code=504, detail="OpenHands Agent Server timed out") from exc
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail="Cannot reach OpenHands Agent Server") from exc

    content_type = upstream.headers.get("content-type", "application/json")
    return Response(
        content=upstream.content,
        status_code=upstream.status_code,
        media_type=content_type.split(";")[0],
    )


def execute_openhands_task(task_id: str, prompt: str) -> dict[str, Any]:
    """Run one SDK conversation against the remote Agent Server."""
    if not settings.llm_api_key:
        raise RuntimeError("LLM_API_KEY is not configured on the bridge service")

    from pydantic import SecretStr
    from openhands.sdk import Conversation, LLM, Workspace
    from openhands.tools.preset.default import get_default_agent

    llm = LLM(
        usage_id="private-ragnarok-mobile-agent",
        model=settings.llm_model,
        base_url=settings.llm_base_url,
        api_key=SecretStr(settings.llm_api_key),
    )
    agent = get_default_agent(llm=llm, cli_mode=True)
    workspace = Workspace(
        host=settings.openhands_base_url,
        api_key=settings.openhands_session_api_key,
        working_dir=settings.openhands_working_dir,
    )

    def on_event(event: Any) -> None:
        event_record = {
            "type": type(event).__name__,
            "summary": str(event)[:1200],
            "at": datetime.now(timezone.utc).isoformat(),
        }
        with TASKS_LOCK:
            record = TASKS.get(task_id)
            if record is not None:
                record["events"].append(event_record)
                record["events"] = record["events"][-40:]

    conversation = Conversation(agent=agent, workspace=workspace, callbacks=[on_event])
    with TASKS_LOCK:
        TASKS[task_id]["conversation_id"] = str(conversation.state.id)

    try:
        conversation.send_message(prompt)
        conversation.run()
        state = conversation.state
        stats = conversation.conversation_stats.get_combined_metrics()
        return {
            "conversation_id": str(state.id),
            "execution_status": str(getattr(state, "execution_status", "unknown")),
            "accumulated_cost": getattr(stats, "accumulated_cost", None),
        }
    finally:
        conversation.close()


async def run_task(task_id: str, prompt: str) -> None:
    with TASKS_LOCK:
        TASKS[task_id]["status"] = "running"
        TASKS[task_id]["started_at"] = datetime.now(timezone.utc).isoformat()
    try:
        result = await asyncio.to_thread(execute_openhands_task, task_id, prompt)
        with TASKS_LOCK:
            TASKS[task_id].update(status="completed", result=result, finished_at=datetime.now(timezone.utc).isoformat())
    except Exception as exc:
        with TASKS_LOCK:
            TASKS[task_id].update(
                status="failed",
                error=f"{type(exc).__name__}: {str(exc)[:1000]}",
                finished_at=datetime.now(timezone.utc).isoformat(),
            )


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "service": "private-ragnarok-mobile-openhands-bridge", "version": "0.1.0"}


@app.get("/api/agent/health", dependencies=[Depends(require_bridge_key)])
async def agent_health() -> Response:
    return await forward("GET", "/health")


@app.get("/api/agent/conversations/search", dependencies=[Depends(require_bridge_key)])
async def search_conversations(request: Request) -> Response:
    return await forward("GET", "/api/conversations/search", params=dict(request.query_params))


@app.post("/api/agent/conversations", dependencies=[Depends(require_bridge_key)])
async def create_conversation(request: Request) -> Response:
    body = await request.json()
    if not isinstance(body, dict):
        raise HTTPException(status_code=400, detail="Expected a JSON object")
    return await forward("POST", "/api/conversations", body=body)


@app.get("/api/agent/conversations/{conversation_id}", dependencies=[Depends(require_bridge_key)])
async def get_conversation(conversation_id: str) -> Response:
    return await forward("GET", f"/api/conversations/{conversation_id}")


@app.get("/api/agent/conversations/{conversation_id}/events", dependencies=[Depends(require_bridge_key)])
async def get_events(conversation_id: str, request: Request) -> Response:
    return await forward("GET", f"/api/conversations/{conversation_id}/events", params=dict(request.query_params))


@app.post("/api/agent/conversations/{conversation_id}/events", dependencies=[Depends(require_bridge_key)])
async def send_event(conversation_id: str, request: Request) -> Response:
    body = await request.json()
    if not isinstance(body, dict):
        raise HTTPException(status_code=400, detail="Expected a JSON object")
    return await forward("POST", f"/api/conversations/{conversation_id}/events", body=body)


@app.post("/api/tasks", dependencies=[Depends(require_bridge_key)])
async def start_task(payload: TaskRequest) -> dict[str, str]:
    if not settings.llm_api_key:
        raise HTTPException(status_code=503, detail="Agent model provider is not configured")

    task_id = str(uuid4())
    with TASKS_LOCK:
        if any(item["status"] in {"queued", "running"} for item in TASKS.values()):
            raise HTTPException(status_code=409, detail="An agent task is already running")

        while len(TASKS) >= MAX_TASK_RECORDS:
            oldest_finished = next(
                (key for key, item in TASKS.items() if item["status"] not in {"queued", "running"}),
                None,
            )
            if oldest_finished is None:
                break
            del TASKS[oldest_finished]

        TASKS[task_id] = {
            "task_id": task_id,
            "task": payload.task,
            "status": "queued",
            "events": [],
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
    asyncio.create_task(run_task(task_id, payload.task))
    return {"task_id": task_id, "status": "queued"}


@app.get("/api/tasks/{task_id}", dependencies=[Depends(require_bridge_key)])
async def get_task(task_id: str) -> dict[str, Any]:
    with TASKS_LOCK:
        record = TASKS.get(task_id)
        if record is None:
            raise HTTPException(status_code=404, detail="Task not found")
        return deepcopy(record)
