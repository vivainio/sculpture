#!/bin/sh
# Build all models (needs Python 3 and Node).
set -e
cd "$(dirname "$0")"
python3 gen_tank.py
npx -y sculta-3d@0.4.7 eval --scene --out tank.glb --render tank.png < tank.sculta > /dev/null
for v in howitzer himars m777 missiles; do python3 "gen_$v.py"; done
