# Private Ragnarok Mobile OpenHands Agent Server

Runs the OpenHands Agent Server in a dedicated container, separate from the bridge, Unity Android client, and ASP.NET Core game API.

## Configuration

- Root directory: `/agent-server`
- Dockerfile: `Dockerfile`
- Healthcheck: `/health`
- Private network only; no public domain.
- Persistent volume mount: `/data`
- Required variables: `OH_SESSION_API_KEYS_0` (random session key), `OH_SECRET_KEY` (stable encryption secret), and Railway-provided `PORT`.

The entrypoint seeds a disposable checkout from `feature/unreal-5.6-cpp-foundation` and creates local-only branch `agent/openhands-validation`. It does not push or modify `main`.

Do not place production database credentials, JWT signing keys, Firebase service-account files, Android signing keys, or proprietary GRF assets in this workspace. This prototype uses an in-container workspace, not per-task VM isolation. Treat agent-executed code as untrusted.
