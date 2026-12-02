# Unreal Engine 5.6 migration foundation

This is a parallel C++ client foundation. The Unity project remains the behavioral reference and is intentionally retained unchanged.

## Included

- Unreal Engine association set to 5.6
- Game and editor C++ targets
- Minimal runtime module dependencies
- Character class with spring-arm isometric follow camera
- Configurable MoveForward and MoveRight axis movement
- Game mode selecting the C++ character as its default pawn
- Basic keyboard axis mappings for an early desktop smoke test

## Open locally

1. Install Unreal Engine 5.6 and Visual Studio 2022 with the Desktop development with C++ workload on Windows.
2. Open RagnarokMobile.uproject from this directory.
3. Allow Unreal to generate project files and compile the editor target.
4. Create a test level with a floor and PlayerStart, then launch Play. The configured game mode spawns the C++ character.
5. Add mobile touch controls in the later mobile-input milestone.

## Migration rules

- Keep client/Unity unchanged as the reference until every replacement is verified.
- Keep the existing ASP.NET Core 8 + PostgreSQL backend and API/SignalR contract stable during the first client milestone.
- Never commit secrets, signing keys, database credentials, or private production endpoints.
- Do not redistribute proprietary Ragnarok assets without the required rights; use original or properly licensed art.
- Movement values in this scaffold are provisional, not a claim of parity with Unity.

## Not yet implemented or verified

No Unreal build has been run. No map, imported art, animation, Enhanced Input assets, touch UI, Android SDK/NDK packaging profile, SignalR transport, authentication UI, or backend integration is included yet. Open and compile in Unreal 5.6 before treating this as build-verified.
