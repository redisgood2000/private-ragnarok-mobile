using UnrealBuildTool;
public class RagnarokMobileEditorTarget : TargetRules { public RagnarokMobileEditorTarget(TargetInfo Target) : base(Target) { Type = TargetType.Editor; DefaultBuildSettings = BuildSettingsVersion.V5; IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_6; ExtraModuleNames.Add("RagnarokMobile"); } }
