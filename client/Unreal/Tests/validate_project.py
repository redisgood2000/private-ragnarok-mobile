from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []


def require(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


project_path = ROOT / "RagnarokMobile.uproject"
try:
    project = json.loads(project_path.read_text(encoding="utf-8"))
except (OSError, json.JSONDecodeError) as exc:
    raise SystemExit(f"Invalid Unreal project descriptor: {exc}")

require(project.get("EngineAssociation") == "5.6", "Project must target Unreal Engine 5.6")
modules = project.get("Modules", [])
require(any(m.get("Name") == "RagnarokMobile" and m.get("Type") == "Runtime" for m in modules),
        "RagnarokMobile runtime module is missing")

required_files = [
    "Source/RagnarokMobile.Target.cs",
    "Source/RagnarokMobileEditor.Target.cs",
    "Source/RagnarokMobile/RagnarokMobile.Build.cs",
    "Source/RagnarokMobile/Private/RagnarokMobile.cpp",
    "Source/RagnarokMobile/Public/RagnarokCharacter.h",
    "Source/RagnarokMobile/Private/RagnarokCharacter.cpp",
    "Source/RagnarokMobile/Public/RagnarokGameMode.h",
    "Source/RagnarokMobile/Private/RagnarokGameMode.cpp",
    "Source/RagnarokMobile/Public/RagnarokTestArena.h",
    "Source/RagnarokMobile/Private/RagnarokTestArena.cpp",
    "Config/DefaultEngine.ini",
    "Config/DefaultInput.ini",
]
for relative in required_files:
    require((ROOT / relative).is_file(), f"Required source file missing: {relative}")

engine_config = (ROOT / "Config/DefaultEngine.ini").read_text(encoding="utf-8")
input_config = (ROOT / "Config/DefaultInput.ini").read_text(encoding="utf-8")
character_source = (ROOT / "Source/RagnarokMobile/Private/RagnarokCharacter.cpp").read_text(encoding="utf-8")
arena_source = (ROOT / "Source/RagnarokMobile/Private/RagnarokTestArena.cpp").read_text(encoding="utf-8")

require("/Script/RagnarokMobile.RagnarokGameMode" in engine_config,
        "Default game mode is not configured")
for axis in ("MoveForward", "MoveRight"):
    require(f'AxisName="{axis}"' in input_config, f"Missing {axis} axis mapping")
for key in ("Gamepad_LeftX", "Gamepad_LeftY"):
    require(f'Key={key}' in input_config, f"Missing mobile joystick mapping for {key}")
require("DefaultTouchInterface=" in input_config and "LeftVirtualJoystickOnly" in input_config,
        "Left-only mobile virtual joystick is not configured")
require("bAlwaysShowTouchInterface=False" in input_config,
        "Touch interface should be platform-detected by default")
require("SetUsingAbsoluteRotation(true)" in character_source,
        "Isometric camera is not configured for absolute world rotation")
require("CameraBoom->GetComponentRotation()" in character_source,
        "Movement is not based on camera orientation")
require("ARagnarokTestArena::ARagnarokTestArena()" in arena_source,
        "Graybox test arena constructor is missing")

if errors:
    print("Unreal source audit FAILED:")
    for error in errors:
        print(f" - {error}")
    raise SystemExit(1)

print(f"Unreal source audit passed: UE {project['EngineAssociation']}, {len(required_files)} required files, mobile axis mappings and arena source present.")
