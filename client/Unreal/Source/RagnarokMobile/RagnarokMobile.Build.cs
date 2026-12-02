using UnrealBuildTool;
public class RagnarokMobile : ModuleRules { public RagnarokMobile(ReadOnlyTargetRules Target) : base(Target) { PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs; PublicDependencyModuleNames.AddRange(new[] { "Core", "CoreUObject", "Engine", "InputCore" }); } }
