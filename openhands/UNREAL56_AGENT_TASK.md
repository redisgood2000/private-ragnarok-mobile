# OpenHands task: Unreal 5.6 C++ mobile foundation

## Objective

Work only on the Unreal client in `client/Unreal` on branch `feature/unreal-5.6-cpp-foundation`. Review the C++ source, correct compile errors, implement and test the mobile virtual-joystick movement path, and prepare a reproducible Unreal 5.6 Editor build report.

## Agent permissions and boundaries

- Use the disposable OpenHands workspace seeded from `feature/unreal-5.6-cpp-foundation`; the Agent Server entrypoint creates local branch `agent/openhands-validation` for all agent edits.
- Do not modify `main`, the Unity client, ASP.NET Core backend, database schema, or production infrastructure.
- Do not push, merge, deploy, publish APKs, or change GitHub branch protections.
- Do not request, read, print, or persist production secrets, JWT keys, database credentials, Firebase service-account files, Android signing keys, or proprietary Ragnarok GRF files.
- Do not add paid services or new external runtime dependencies without human approval.
- Keep all changes reviewable as a patch or report in the disposable workspace; the agent has no GitHub write token and must not push. Human approval is required before any integration.

## Required work

1. Inspect the full Unreal module and project configuration against Unreal Engine 5.6 APIs.
2. Compile the Editor target using an installed UE 5.6 toolchain if available. If unavailable, report that limitation rather than claiming a successful build.
3. Verify that the camera remains fixed at its isometric world orientation while the character rotates.
4. Verify WASD and Android default virtual joystick axis mappings feed the same movement functions.
5. Check touch-interface availability, dead zones, diagonal normalization, collision, and character movement behavior.
6. Add focused automated or reproducible manual tests where Unreal permits.
7. Do not create or claim a binary .umap unless it was generated and saved by Unreal Editor.
8. Produce a concise report with files changed, exact build command, build logs/result, unresolved risks, and manual device-test steps.

## Acceptance criteria

- UE 5.6 Editor target compiles without errors.
- Keyboard and virtual joystick mappings both reach the same movement code.
- Camera orientation does not rotate with character facing direction.
- No changes outside `client/Unreal` and this task's test/report files.
- No credentials, proprietary assets, commits to main, pushes, merges, or deployments.
