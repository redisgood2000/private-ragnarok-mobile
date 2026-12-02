using UnrealBuildTool;
public class RagnarokMobileTarget : TargetRules { public RagnarokMobileTarget(TargetInfo Target) : base(Target) { Type = TargetType.Game; DefaultBuildSettings = BuildSettingsVersion.V5; IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_6; ExtraModuleNames.Add("RagnarokMobile"); } }
