# sculpture

Military models, generated from Python with [Sculta](https://github.com/wrong-nebula/sculta).

**Viewer:** https://vivainio.github.io/sculpture/

| Script | Model |
|---|---|
| `gen_leopard2.py` | Leopard 2A6-style main battle tank |
| `gen_howitzer.py` | PzH 2000-style self-propelled howitzer |
| `gen_himars.py` | HIMARS-style rocket launcher |
| `gen_m777.py` | M777-style towed howitzer |
| `gen_airdefence.py` | Stinger, Gepard, NASAMS, IRIS-T SLM and Patriot-style air defence |
| `gen_apc.py` | M113, Stryker, Boxer and Patria 6x6-style personnel carriers |
| `gen_naval.py` | Queen Elizabeth carrier, Arleigh Burke and Type 45 destroyers, Visby corvette and Type 212A submarine, plus a lineup |
| `gen_missiles.py` | Tomahawk, Storm Shadow, JASSM, Taurus and NSM-style cruise missiles, plus a lineup |

Every scene includes a 1.80 m figure (`human()` in `milkit.py`) for scale.

These are visual models with estimated proportions, not accurate to scale.

`glbtool.py` merges meshes by material; the ships use it instead of boolean unions.

The viewer's menu tree is `CATALOG` in `make_viewer.py`.

## Build

Needs Python 3 and Node.

```sh
./build.sh
python3 make_viewer.py   # then open view.html
```
