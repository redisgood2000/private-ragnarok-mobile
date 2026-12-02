# Unreal Engine 5.6 migration foundation

This is a parallel C++ client foundation. The Unity project remains the behavioral reference and is intentionally retained unchanged.

## Included

- Unreal Engine association set to 5.6
- Game and editor C++ targets
- Runtime module with minimal dependencies
- Character class with a world-fixed isometric spring-arm camera
- Camera-relative movement shared by keyboard and gamepad/virtual-joystick axes
- Game mode selecting the C++ character as its default pawn
- Android left virtual joystick defaults with an 0.18 axis dead zone
- C++ graybox arena actor with a large floor, boundary walls, and scale landmarks
- Manual GitHub Actions editor-build workflow for a repository-owned UE 5.6 Windows runner

## Create the first test map

The repository contains the C++ arena actor, not a binary .umap asset. Unreal map files are editor-generated binary assets and must be created in Unreal Editor.

1. Install Unreal Engine 5.6 and Visual Studio 2022 with the Desktop development with C++ workload.
2. Open RagnarokMobile.uproject from this directory and allow Unreal to generate project files.
3. Compile the RagnarokMobileEditor target from the editor or IDE.
4. In Content Browser, create a level named L_TestArena under Content/Maps.
5. Add an instance of RagnarokTestArena to the level.
6. Add a PlayerStart at (0, 0, 100) and rotate it toward the center landmark.
7. Add a Directional Light and Sky Light for visibility.
8. In World Settings, set GameMode Override to RagnarokGameMode.
9. Save the level and set it as the Editor Startup Map and Game Default Map in Project Settings > Maps & Modes.
10. Press Play. Use WASD on desktop or the left virtual joystick on a touch device.

The arena actor uses Unreal's built-in Engine BasicShapes cube mesh as a graybox placeholder. Replace it only after movement, collision, camera framing, and scale have been validated.

## Mobile input

- `DefaultInput.ini` maps WASD and `Gamepad_LeftX/Gamepad_LeftY` to the same `MoveRight/MoveForward` axis handlers.
- The default touch interface is Unreal's built-in `LeftVirtualJoystickOnly`; the second virtual stick is intentionally omitted because camera rotation is fixed for this milestone.
- Touch interface is configured to appear on touch-capable platforms without forcing it on desktop. Use `-faketouches` for desktop PIE touch testing, or temporarily set `bAlwaysShowTouchInterface=True` while debugging.
- The 0.18 gamepad axis dead zone is a starting point and must be tuned on physical Android hardware.
- No custom UMG joystick has been added. The built-in virtual joystick is the lowest-risk first input path.

## Source audit notes

- Current C++ module dependencies cover Core, CoreUObject, Engine, and InputCore used by the classes.
- The character uses legacy axis bindings for a minimal smoke test. Enhanced Input and custom UMG touch controls are deliberately deferred.
- The spring arm uses absolute rotation so character facing changes do not rotate the isometric camera. Movement reads the spring arm's world yaw.
- Character speed and arena dimensions are provisional tuning values, not verified parity with the Unity prototype.
- A real .umap cannot be authored safely as plain text; the editor steps above create the binary level asset.

## Build verification

Workflow: `.github/workflows/unreal-5.6-build.yml`  
Source validator: `Tests/validate_project.py`  
Local Windows build script: `Tests/Build-Unreal56.ps1`

The workflow is manually dispatched and requires a repository-owned Windows self-hosted runner with:
- Unreal Engine 5.6 installed
- Visual Studio 2022 C++ workload and Windows SDK
- Runner labels `self-hosted`, `Windows`, `X64`, and `UnrealEngine-5.6`
- Machine environment variable `UE_ROOT` pointing to the UE 5.6 installation

The Ubuntu source-audit job runs on branch pushes and pull requests; it validates the project descriptor, required source files, game-mode wiring, joystick mappings, and arena source. The manually dispatched Windows job builds the Win64 Editor target only; it does not package Android. No self-hosted runner or Unreal installation was available during this source-only operation, so the project remains **not build-verified** until the Windows job succeeds.

## OpenHands autonomous agent

The OpenHands FastAPI bridge, dedicated Agent Server container, Docker Compose setup, smoke tests, and CI workflow are included in this branch under `agent-bridge/` and `agent-server/`. The task brief for this Unreal milestone is `openhands/UNREAL56_AGENT_TASK.md`. The earlier draft PR #1 remains open as the original integration proposal: https://github.com/redisgood2000/private-ragnarok-mobile/pull/1. The stack is source-integrated but **not deployed or connected to a live model provider**.

The agent is restricted to a disposable local branch and reviewable patch. It must not push, merge, deploy, access production credentials, or modify the Unity/backend systems. Human review remains mandatory. Do not claim autonomous execution until the bridge, Agent Server, workspace, and model provider have all been configured and health-checked.

## Migration rules

- Keep client/Unity unchanged as the reference until every replacement is verified.
- Keep the existing ASP.NET Core 8 + PostgreSQL backend and API/SignalR contract stable during the first client milestone.
- Never commit secrets, signing keys, database credentials, or private production endpoints.
- Do not redistribute proprietary Ragnarok assets without the required rights; use original or properly licensed art.
