"""Build a drag-to-rotate viewer for every .glb here.

    python3 make_viewer.py          view.html, self-contained, opens from disk
    python3 make_viewer.py --site   site/, loads each model on demand (for web hosting)
"""
import base64, glob, json, os, shutil, sys

PAGE = '''<!DOCTYPE html>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Model viewer</title>
<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/4.0.0/model-viewer.min.js"></script>
<style>html,body{margin:0;height:100%;background:#cfd6e0}model-viewer{width:100%;height:100%}
nav{position:fixed;top:10px;left:10px;z-index:1;display:flex;flex-wrap:wrap;gap:6px}
button{font:14px sans-serif;padding:6px 12px}</style>
<nav></nav>
<model-viewer camera-controls exposure="1.8" shadow-intensity="1" environment-image="neutral" camera-orbit="45deg 65deg auto"></model-viewer>
<script>
const models = MODELS;
const view = document.querySelector("model-viewer");
for (const name in models) {
  const b = document.createElement("button");
  b.textContent = name; b.onclick = () => view.src = models[name];
  document.querySelector("nav").append(b);
}
view.src = models[Object.keys(models)[0]];
</script>
'''

site = "--site" in sys.argv
files = sorted(glob.glob("*.glb"))
if not files:
    raise SystemExit("no .glb models found, build them first")
if site:
    os.makedirs("site", exist_ok=True)
    for f in files:
        shutil.copy(f, "site")
    models = {f[:-4]: f for f in files}
else:
    models = {f[:-4]: "data:model/gltf-binary;base64," + base64.b64encode(open(f, "rb").read()).decode()
              for f in files}
out = "site/index.html" if site else "view.html"
open(out, "w").write(PAGE.replace("MODELS", json.dumps(models)))
print(out, ":", ", ".join(models))
