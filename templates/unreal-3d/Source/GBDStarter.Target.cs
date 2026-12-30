using UnrealBuildTool;
public class GBDStarterTarget : TargetRules
{
    public GBDStarterTarget(TargetInfo Target) : base(Target)
    {
        Type = TargetType.Game;
        DefaultBuildSettings = BuildSettingsVersion.V5;
        ExtraModuleNames.Add("GBDStarter");
    }
}
