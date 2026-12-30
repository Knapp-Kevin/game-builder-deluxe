# Three.js 3D starter

Original playable source; exact engine package is pinned in the lockfile. No npm dependencies are bundled.

```sh
python pipelines/create_project.py --engine threejs --output ../my-threejs-game
cd ../my-threejs-game
npm ci --ignore-scripts --no-audit --no-fund
npm test
python -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000 in a local browser. Arrow keys/WASD move the player to the gold beacon; R resets. The DOM HUD reports goal completion. Primitive visuals are rendered by the engine and the rules are independently tested. A separately installed browser is required; no remote service or credential is used.

This starter is independent of any third-party MCP server. See the engine coverage report for observed runtime status and connector restrictions.
