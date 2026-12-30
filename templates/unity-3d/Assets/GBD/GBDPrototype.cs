using UnityEngine;

namespace GBD
{
    // Original scene assembly and movement. No imported third-party art.
    public sealed class GBDPrototype : MonoBehaviour
    {
        private Transform player;
        private bool won;
        private static readonly Vector3 StartPosition = new Vector3(-3, .35f, 0);
        private static readonly Vector3 Goal = new Vector3(3, .35f, 0);

        private static Transform Shape(PrimitiveType type, string label, Vector3 position, Vector3 scale, Color color)
        {
            var obj = GameObject.CreatePrimitive(type);
            obj.name = label;
            obj.transform.position = position;
            obj.transform.localScale = scale;
            obj.GetComponent<Renderer>().material.color = color;
            return obj.transform;
        }

        void Start()
        {
            Shape(PrimitiveType.Cube, "Board", new Vector3(0,-.15f,0), new Vector3(8.6f,.2f,5.6f), new Color(.19f,.31f,.38f));
            player = Shape(PrimitiveType.Cube, "Player", StartPosition, new Vector3(.5f,.7f,.5f), new Color(.27f,.84f,.65f));
            Shape(PrimitiveType.Cylinder, "Beacon", new Vector3(3,.06f,0), new Vector3(.65f,.06f,.65f), new Color(.95f,.78f,.4f));
            var view = new GameObject("Prototype Camera").AddComponent<Camera>();
            view.orthographic = true;
            view.orthographicSize = 4.5f;
            view.transform.position = new Vector3(0,10,8);
            view.transform.LookAt(Vector3.zero);
            view.backgroundColor = new Color(.08f,.15f,.21f);
            view.clearFlags = CameraClearFlags.SolidColor;
            var lamp = new GameObject("Prototype Light").AddComponent<Light>();
            lamp.type = LightType.Directional;
            lamp.intensity = 1.5f;
            lamp.transform.rotation = Quaternion.Euler(45,-30,0);
        }

        void Update()
        {
            if (Input.GetKeyDown(KeyCode.R)) { player.position = StartPosition; won = false; }
            if (won) return;
            float x = (Input.GetKey(KeyCode.RightArrow) || Input.GetKey(KeyCode.D) ? 1 : 0)
                      - (Input.GetKey(KeyCode.LeftArrow) || Input.GetKey(KeyCode.A) ? 1 : 0);
            float z = (Input.GetKey(KeyCode.DownArrow) || Input.GetKey(KeyCode.S) ? 1 : 0)
                      - (Input.GetKey(KeyCode.UpArrow) || Input.GetKey(KeyCode.W) ? 1 : 0);
            bool smoke = System.Array.IndexOf(System.Environment.GetCommandLineArgs(), "-gbdSmoke") >= 0;
            if (smoke) { x = 1; z = 0; }
            var next = player.position + Vector3.ClampMagnitude(new Vector3(x,0,z),1) * (3 * Mathf.Min(Time.deltaTime,.05f));
            next.x = Mathf.Clamp(next.x,-4,4); next.z = Mathf.Clamp(next.z,-2.5f,2.5f);
            player.position = next;
            if (Vector3.Distance(next, Goal) < .45f)
            {
                won = true;
                Debug.Log("PLAYTEST PASS");
                if (smoke) Application.Quit(0);
            }
        }

        void OnGUI()
        {
            GUI.Label(new Rect(20,20,300,28), won ? "Goal reached!" : "Reach the gold beacon");
            GUI.Label(new Rect(20,48,350,28), "Arrow keys / WASD · R to reset");
        }
    }
}
