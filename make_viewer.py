"""Bundle every .glb here into view.html, a drag-to-rotate viewer."""
import base64, glob, json
models = {f[:-4]: "data:model/gltf-binary;base64," + base64.b64encode(open(f, "rb").read()).decode()
          for f in sorted(glob.glob("*.glb"))}
open("view.html", "w").write('''<!DOCTYPE html>
<meta charset="utf-8"><title>Model viewer</title>
<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/4.0.0/model-viewer.min.js"></script>
<style>html,body{margin:0;height:100%;background:#cfd6e0}model-viewer{width:100%;height:100%}
nav{position:fixed;top:10px;left:10px;z-index:1}button{font:14px sans-serif;padding:6px 12px;margin-right:6px}</style>
<nav></nav>
<model-viewer camera-controls exposure="1.8" shadow-intensity="1" environment-image="neutral" camera-orbit="45deg 65deg auto"></model-viewer>
<script>
const models = ''' + json.dumps(models) + ''';
const view = document.querySelector("model-viewer");
for (const name in models) {
  const b = document.createElement("button");
  b.textContent = name; b.onclick = () => view.src = models[name];
  document.querySelector("nav").append(b);
}
view.src = models[Object.keys(models)[0]];
</script>
''')
print(", ".join(models))
