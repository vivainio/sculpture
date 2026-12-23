"""Build a drag-to-rotate viewer for every .glb here.

    python3 make_viewer.py          view.html, self-contained, opens from disk
    python3 make_viewer.py --site   site/, loads each model on demand (for web hosting)
"""
import base64, glob, json, os, shutil, sys

# Menu tree. A dict is a folder (nest as deep as you like); a tuple is a model:
# (file name without .glb, Wikipedia article titles...). Unlisted models go under "Other".
CATALOG = {
    "Land": {
        "Armour": {
            "Leopard 2A6": ("leopard2", "Leopard_2"),
            "Personnel carriers": {
                "M113": ("m113", "M113_armored_personnel_carrier"),
                "Stryker": ("stryker", "Stryker"),
                "Boxer": ("boxer", "Boxer_(armoured_fighting_vehicle)"),
                "Patria 6x6": ("patria_6x6", "Patria_6×6"),
            },
        },
        "Artillery": {
            "Self-propelled": {"PzH 2000": ("howitzer", "Panzerhaubitze_2000")},
            "Towed": {"M777": ("m777", "M777_howitzer")},
            "Rocket": {"M142 HIMARS": ("himars", "M142_HIMARS")},
        },
        "Air defence": {
            "Man-portable": {"FIM-92 Stinger": ("stinger", "FIM-92_Stinger")},
            "Gun": {"Gepard": ("gepard", "Flakpanzer_Gepard")},
            "Short range": {"NASAMS": ("nasams", "NASAMS")},
            "Medium range": {"IRIS-T SLM": ("iris_t", "IRIS-T")},
            "Long range": {"MIM-104 Patriot": ("patriot", "MIM-104_Patriot")},
        },
    },
    "Naval": {
        "All, side by side": ("fleet_lineup", "Queen_Elizabeth-class_aircraft_carrier", "Arleigh_Burke-class_destroyer",
                              "Type_45_destroyer", "Visby-class_corvette", "Type_212_submarine"),
        "Carriers": {"Queen Elizabeth class": ("queen_elizabeth", "Queen_Elizabeth-class_aircraft_carrier")},
        "Destroyers": {
            "Arleigh Burke class": ("burke", "Arleigh_Burke-class_destroyer"),
            "Type 45": ("type45", "Type_45_destroyer"),
        },
        "Corvettes": {"Visby class": ("visby", "Visby-class_corvette")},
        "Submarines": {"Type 212A": ("type212", "Type_212_submarine")},
    },
    "Missiles": {
        "Cruise": {
            "All, side by side": ("missile_lineup", "Tomahawk_missile", "Storm_Shadow", "AGM-158_JASSM",
                                  "Taurus_KEPD_350", "Naval_Strike_Missile"),
            "Tomahawk": ("tomahawk", "Tomahawk_missile"),
            "Storm Shadow": ("storm_shadow", "Storm_Shadow"),
            "JASSM": ("jassm", "AGM-158_JASSM"),
            "Taurus KEPD 350": ("taurus", "Taurus_KEPD_350"),
            "Naval Strike Missile": ("nsm", "Naval_Strike_Missile"),
        },
    },
}

PAGE = '''<!DOCTYPE html>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Model viewer</title>
<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/4.0.0/model-viewer.min.js"></script>
<style>
html,body{margin:0;height:100%}
body{display:flex;background:#cfd6e0;font:14px/1.4 sans-serif}
nav{width:240px;flex:none;overflow:auto;background:#f5f7fa;padding:10px;box-sizing:border-box}
nav input{width:100%;box-sizing:border-box;padding:5px;margin-bottom:8px}
details details,details a{margin-left:14px}
summary{cursor:pointer;font-weight:bold;padding:3px 0}
nav a{display:block;padding:3px 6px;color:#123;text-decoration:none;border-radius:4px}
nav a:hover{background:#e3e8ef}nav a.on{background:#2d4a22;color:#fff}
nav [hidden]{display:none}
main{flex:1;position:relative;min-width:0}
model-viewer{width:100%;height:100%}
footer{position:absolute;bottom:10px;left:10px;right:10px;display:flex;flex-wrap:wrap;gap:12px;background:#fffc;padding:6px 10px;border-radius:4px}
@media(max-width:600px){body{flex-direction:column}nav{width:auto;max-height:40%}}
</style>
<nav><input type="search" placeholder="Filter models"></nav>
<main>
<model-viewer camera-controls exposure="1.8" shadow-intensity="1" environment-image="neutral" camera-orbit="45deg 65deg auto"></model-viewer>
<footer></footer>
</main>
<script>
const tree = __TREE__;
const view = document.querySelector("model-viewer"), nav = document.querySelector("nav");
const byId = {};
function el(tag, text, parent) {
  const e = document.createElement(tag);
  e.textContent = text;
  if (parent) parent.append(e);
  return e;
}
function build(node, parent) {
  for (const [label, item] of Object.entries(node)) {
    if (item.src) {
      const a = el("a", label, parent);
      a.href = "#" + item.id;
      byId[item.id] = {...item, link: a};
    } else {
      const d = el("details", "", parent);
      el("summary", label, d);
      build(item, d);
    }
  }
}
build(tree, nav);

function show() {
  const m = byId[location.hash.slice(1)] || Object.values(byId)[0];
  view.src = m.src;
  nav.querySelector("a.on")?.classList.remove("on");
  m.link.classList.add("on");
  for (let p = m.link.parentElement; p !== nav; p = p.parentElement) p.open = true;
  document.querySelector("footer").replaceChildren(...m.wiki.map(title => {
    const a = el("a", "Wikipedia: " + title.replaceAll("_", " "));
    a.href = "https://en.wikipedia.org/wiki/" + title; a.target = "_blank"; a.rel = "noopener";
    return a;
  }));
}
addEventListener("hashchange", show);
show();

nav.querySelector("input").oninput = e => {
  const q = e.target.value.trim().toLowerCase();
  for (const m of Object.values(byId)) m.link.hidden = !m.link.textContent.toLowerCase().includes(q);
  for (const d of [...nav.querySelectorAll("details")].reverse()) {
    d.hidden = !d.querySelector("a:not([hidden])");
    if (q) d.open = true;
  }
};
</script>
'''

site = "--site" in sys.argv
files = {f[:-4]: f for f in sorted(glob.glob("*.glb"))}
if not files:
    raise SystemExit("no .glb models found, build them first")
if site:
    os.makedirs("site", exist_ok=True)

used = set()
def resolve(node):
    """Catalog -> page tree, dropping models that have not been built."""
    out = {}
    for label, item in node.items():
        if isinstance(item, dict):
            sub = resolve(item)
            if sub:
                out[label] = sub
            continue
        name, *wiki = item
        if name not in files:
            print("warning: not built:", name)
            continue
        used.add(name)
        if site:
            shutil.copy(files[name], "site")
            src = files[name]
        else:
            src = "data:model/gltf-binary;base64," + base64.b64encode(open(files[name], "rb").read()).decode()
        out[label] = dict(id=name, src=src, wiki=wiki)
    return out

tree = resolve(CATALOG)
other = resolve({n: (n,) for n in files if n not in used})
if other:
    tree["Other"] = other
out = "site/index.html" if site else "view.html"
open(out, "w").write(PAGE.replace("__TREE__", json.dumps(tree)))
print(out, ":", len(used), "models")
