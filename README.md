# sculpture

Ground military vehicle models, generated from Python with [Sculta](https://github.com/wrong-nebula/sculta).

**Viewer:** https://vivainio.github.io/sculpture/

| Script | Model |
|---|---|
| `gen_tank.py` | main battle tank (generic) |
| `gen_howitzer.py` | PzH 2000-style self-propelled howitzer |
| `gen_himars.py` | HIMARS-style rocket launcher |
| `gen_m777.py` | M777-style towed howitzer |
| `gen_missiles.py` | Tomahawk, Storm Shadow, JASSM, Taurus and NSM-style cruise missiles, plus a lineup |

Every scene includes a 1.80 m figure (`human()` in `milkit.py`) for scale.

These are visual models with estimated proportions, not accurate to scale.

## Build

Needs Python 3 and Node.

```sh
./build.sh
python3 make_viewer.py   # then open view.html
```
