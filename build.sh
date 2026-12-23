#!/bin/sh
# Build all models (needs Python 3 and Node).
set -e
cd "$(dirname "$0")"
for v in leopard2 howitzer himars m777 missiles airdefence naval apc; do python3 "gen_$v.py"; done
