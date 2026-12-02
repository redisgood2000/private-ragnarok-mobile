# Unreal Engine 5.6 migration foundation

This is a parallel C++ client foundation. The Unity project remains the behavioral reference and is intentionally retained unchanged.

## Included

- Unreal Engine association set to 5.6
- Game and editor C++ targets
- Runtime module with minimal dependencies
- Character class with a spring-arm isometric follow camera
- Configurable MoveForward and MoveRight axis movement
- Game mode selecting the C++ character as its default pawn
- Basic keyboard axis mappings for early desktop smoke testing
- C++ graybox arena actor with a large floor, boundary walls, and scale landmarks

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
10. Press Play. Use WASD; the camera should follow from the elevated isometric angle.

The arena actor uses Unreal's built-in Engine BasicShapes cube mesh as a graybox placeholder. Replace it only after movement, collision, camera framing, and scale have been validated.

## Source audit notes

- Current C++ module dependencies cover Core, CoreUObject, Engine, and InputCore used by the classes.
- The character uses legacy axis bindings configured in DefaultInput.ini for a simple first smoke test. Enhanced Input and touch controls are deliberately deferred.
- The camera is fixed relative to the character; movement direction is based on controller yaw. Configure the PlayerController yaw to match the desired camera heading or revise the movement basis in a separately tested pass.
- Character speed and arena dimensions are provisional tuning values, not verified parity with the Unity prototype.
- A real .umap cannot be authored safely as plain text; the editor steps above create the binary level asset.

## Migration rules

- Keep client/Unity unchanged as the reference until every replacement is verified.
- Keep the existing ASP.NET Core 8 + PostgreSQL backend and API/SignalR contract stable during the first client milestone.
- Never commit secrets, signing keys, database credentials, or private production endpoints.
- Do not redistribute proprietary Ragnarok assets without the required rights; use original or properly licensed art.

## Build verification status

**Not build-verified.** No Unreal Engine 5.6 installation or C++ toolchain is available in this repository operation. A successful editor compile and Play-in-Editor smoke test are still required. No Android SDK/NDK packaging profile, map binary, imported art, animation, touch UI, SignalR transport, authentication UI, or backend integration is included yet.
