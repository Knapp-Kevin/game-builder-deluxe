using System.IO;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace GBD
{
    public static class GBDSceneBuilder
    {
        [MenuItem("Game Builder Deluxe/Create Prototype Scene")]
        public static void Create()
        {
            const string path = "Assets/GBD/Prototype.unity";
            if (File.Exists(path) || AssetDatabase.LoadAssetAtPath<SceneAsset>(path) != null)
                throw new System.InvalidOperationException("Prototype already exists; use the existing scene.");
            if (!Application.isBatchMode && !EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo()) return;
            var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
            new GameObject("GBD Prototype").AddComponent<GBDPrototype>();
            if (!EditorSceneManager.SaveScene(scene,path))
                throw new System.IO.IOException("Could not save prototype scene.");
            EditorBuildSettings.scenes = new[] { new EditorBuildSettingsScene(path,true) };
            Debug.Log("GBD SCENE CREATED " + path);
        }
    }
}
