using System.IO;
using UnityEditor;
using UnityEditor.Build.Reporting;
using UnityEngine;

namespace GBD
{
    // Only called explicitly in a fresh disposable project by the qualification runner.
    public static class GBDQualification
    {
        public static void Build()
        {
            if (!Application.isBatchMode)
                throw new System.InvalidOperationException("Qualification build requires batch mode.");
            GBDSceneBuilder.Create();
            var target = EditorUserBuildSettings.activeBuildTarget;
            if (target != BuildTarget.StandaloneWindows64 && target != BuildTarget.StandaloneLinux64)
                throw new System.InvalidOperationException("Select Windows64 or Linux64 build support.");
            string output = target == BuildTarget.StandaloneWindows64
                ? "Build/GBDQualification.exe" : "Build/GBDQualification";
            if (File.Exists(output) || Directory.Exists("Build"))
                throw new IOException("Use a fresh project; Build already exists.");
            Directory.CreateDirectory("Build");
            var report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
            {
                scenes = new[] { "Assets/GBD/Prototype.unity" },
                locationPathName = output,
                target = target,
                options = BuildOptions.Development
            });
            if (report.summary.result != BuildResult.Succeeded || !File.Exists(output))
                throw new System.InvalidOperationException("Player build failed: " + report.summary.result);
            Debug.Log("GBD_UNITY_BUILD_PASS");
        }
    }
}
