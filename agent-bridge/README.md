# Private Ragnarok Mobile — OpenHands Agent Bridge

FastAPI control plane for OpenHands SDK conversations against a separate OpenHands Agent Server. This is developer tooling; it is not part of the Unity Android client or the ASP.NET Core game API.

## Architecture

```text
Developer / future Unity Dev Console
       |
       | X-Bridge-Key
       v
Ragnarok Agent Bridge (FastAPI + OpenHands SDK)
       |
       | private network + X-Session-API-Key
       v
OpenHands Agent Server (dedicated container)
       |
       v
Persistent disposable checkout of this repository
```

The bridge starts SDK conversations. The Agent Server executes tools in its own workspace. This prototype uses the Agent Server's in-container workspace rather than DockerWorkspace; nested Docker is not assumed to be available in Railway.

## Local run

From the repository root:

1. Copy `agent-bridge/.env.example` to `agent-bridge/.env` and generate unique secrets.
2. Set `OH_SECRET_KEY` in the root environment.
3. Set a real model-provider key as `LLM_API_KEY` in the ignored local env file.
4. Start both services:

```bash
docker compose -f docker-compose.agent.yml up --build
```

Bridge: `http://127.0.0.1:8787`; OpenAPI docs: `http://127.0.0.1:8787/docs`.

## Agent Server deployment

Use a dedicated Railway project, not the existing Ragnarok Online / FluxCP project and not the game API's production resources.

- Repository: `redisgood2000/private-ragnarok-mobile`
- Branch: `feature/unreal-5.6-cpp-foundation`
- Root directory: `/agent-server`
- Dockerfile: `Dockerfile`
- Healthcheck: `/health`
- Private network only; do not expose a public domain.
- Persistent volume mount: `/data`
- Variables: `PORT=8000`, `OH_SESSION_API_KEYS_0` (unique random secret), `OH_SECRET_KEY` (stable encryption secret).

The entrypoint seeds a disposable checkout from the integration branch and creates local branch `agent/openhands-validation`. It does not check out or push to `main`.

## Bridge deployment

- Same repository and branch; root directory `/agent-bridge`.
- Dockerfile: `Dockerfile`; healthcheck: `/health`; public port: `8787` only if protected with HTTPS and the bridge key.
- `BRIDGE_API_KEY`: separate long random secret.
- `OPENHANDS_BASE_URL=http://openhands-agent.railway.internal:8000`.
- `OPENHANDS_SESSION_API_KEY`: same value as server's `OH_SESSION_API_KEYS_0`.
- `OPENHANDS_WORKING_DIR=workspace/project`.
- `LLM_MODEL`, `LLM_API_KEY`, optional `LLM_BASE_URL`: model provider configuration. Store credentials as Railway secrets.

Do not deploy these services into the existing FluxCP/Ragnarok Online project. No Railway service is created by this repository change.

## API

All `/api/*` routes require `X-Bridge-Key`.

- `GET /health` — bridge liveness only.
- `GET /api/agent/health` — checks the Agent Server.
- `POST /api/tasks` — starts one OpenHands SDK task.
- `GET /api/tasks/{task_id}` — task status, conversation ID and recent event summaries.
- `GET /api/agent/conversations/search` — search conversations.
- `POST /api/agent/conversations` — forward conversation creation.
- `GET /api/agent/conversations/{id}` — retrieve a conversation.
- `GET/POST /api/agent/conversations/{id}/events` — retrieve or send events.

Example:

```bash
curl -X POST http://127.0.0.1:8787/api/tasks \
  -H "X-Bridge-Key: $BRIDGE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"task":"Inspect the Unity integration plan and current game code. Report the Unity project structure, missing client components, and a safe implementation sequence. Do not modify files, commit, or push."}'
```

## Security and approval boundary

- Keep the Agent Server private; use a long random session key.
- Protect every `/api/*` route with a separate bridge key and HTTPS when public.
- Store provider credentials only in ignored local env files or Railway secrets.
- Do not place production database credentials, JWT signing keys, Firebase service-account keys, Android signing keys, or proprietary GRF files in the agent workspace.
- The agent has no GitHub write token. It cannot push, merge, or deploy.
- Review changes and tests; human approval is required before merge or production deployment.

## Prototype limitations

Task state is held in bridge process memory and is lost on restart. This prototype has no web UI, durable queue, GitHub PR automation, event streaming, per-task VM isolation, or Android/Unity build toolchain installation. Real model execution and Railway hosting are not included in this code-only integration.
