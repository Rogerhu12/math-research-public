#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1
runtime=$(realpath -m "${1:?runtime path}")
mkdir -p "$runtime"
cd "$(dirname "$0")"
if [[ ! -e "$runtime/a.npz" ]]; then
 python c3_flat_world.py --fixed-disk --linear-gate --arc --steps 30 --output "$runtime/a.npz" > "$runtime/a.log"
fi
if [[ ! -e "$runtime/b.npz" ]]; then
 python c3_flat_world.py --fixed-disk --linear-gate --arc --steps 75 --start "$runtime/a.npz" --output "$runtime/b.npz" > "$runtime/b.log"
fi
if [[ ! -e "$runtime/c.npz" ]]; then
 python c3_flat_world.py --linear-gate --arc --limits 2.56,1.87,.36,1.7,9,3,.1 --steps 70 --start "$runtime/b.npz" --output "$runtime/c.npz" > "$runtime/c.log"
fi
if [[ ! -e "$runtime/d.npz" ]]; then
 python c3_flat_world.py --arc --limits 2.56,1.87,.36,1.7,9,3,.1 --steps 70 --nt 55 --nq 36 --start "$runtime/c.npz" --output "$runtime/d.npz" --full-diameter > "$runtime/d.log"
fi
python c3_flat_world.py --arc --limits 2.65,1.95,.37,3,4,3,.1 --steps 50 --nt 65 --nq 32 --extra .03,.07,.13,.23,.82,.93 --start "$runtime/d.npz" --output "$runtime/e.npz" --full-diameter > "$runtime/e.log"
tail -2 "$runtime/e.log"

