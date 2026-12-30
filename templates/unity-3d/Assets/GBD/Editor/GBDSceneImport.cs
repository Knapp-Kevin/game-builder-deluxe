using System;
using System.Collections.Generic;
using System.IO;
using System.Text.RegularExpressions;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

namespace GBD
{
    // Only for the fresh project produced by the portable scene planner.
    public static class GBDSceneImport
    {
        [Serializable] public class Item { public string id, kind; public int[] position_mm, scale_milli; }
        [Serializable] public class Plan { public int version; public Item[] entities; }

        private static bool Valid(int[] a, int min, int max)
        {
            if (a == null || a.Length != 3) return false;
            foreach (int x in a) if (x < min || x > max) return false;
            return true;
        }

        public static void Import()
        {
            if (!Application.isBatchMode) throw new InvalidOperationException("Batch mode required.");
            string path = Path.Combine(Directory.GetParent(Application.dataPath).FullName, "gbd-scene.json");
            const string output = "Assets/GBD/PortableScene.unity";
            if (File.Exists(output) || AssetDatabase.LoadAssetAtPath<SceneAsset>(output) != null)
                throw new IOException("Scene exists; refusing overwrite.");
            if (new FileInfo(path).Length > 16384) throw new IOException("Scene plan too large.");
            var plan = JsonUtility.FromJson<Plan>(File.ReadAllText(path));
            if (plan == null || plan.version != 1 || plan.entities == null || plan.entities.Length > 16)
                throw new InvalidOperationException("Invalid scene plan.");
            var ids = new HashSet<string>(StringComparer.Ordinal);
            foreach (var item in plan.entities)
                if (item == null || item.id == null || !Regex.IsMatch(item.id, @"\A[a-z][a-z0-9_]{0,31}\z") ||
                    !ids.Add(item.id) || (item.kind != "cube" && item.kind != "sphere") ||
                    !Valid(item.position_mm, -100000, 100000) || !Valid(item.scale_milli, 1, 10000))
                    throw new InvalidOperationException("Invalid entity.");
            var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
            foreach (var item in plan.entities)
            {
                var actor = GameObject.CreatePrimitive(item.kind == "cube" ? PrimitiveType.Cube : PrimitiveType.Sphere);
                actor.name = item.id;
                int[] p = item.position_mm, s = item.scale_milli;
                actor.transform.position = new Vector3(p[0]/1000f,p[1]/1000f,p[2]/1000f);
                actor.transform.localScale = new Vector3(s[0]/1000f,s[1]/1000f,s[2]/1000f);
            }
            if (!EditorSceneManager.SaveScene(scene, output)) throw new IOException("Scene save failed.");
            AssetDatabase.SaveAssets();
            Debug.Log("GBD_PORTABLE_SCENE_PASS");
        }
    }
}
