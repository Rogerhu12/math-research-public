#!/usr/bin/env bash
# Pass the two original, unexpanded ZIP archives and an output directory.
set -euo pipefail
if [ "$#" -ne 3 ]; then exit 2; fi
src="$(cd "$(dirname "$0")"; pwd)"
bank="$(realpath "$1")"
geometry="$(realpath "$2")"
mkdir -p "$3"
out="$(cd "$3"; pwd)"
python "$src/r633_one_harmonic_material_bounds.py" "$bank" "$geometry" "$out/material.f64"
g++ -O3 -std=c++17 -fno-fast-math "$src/r633_one_harmonic_inertia.cpp" -o "$out/scalar-count"
for j in 12500 17001 20000; do "$out/scalar-count" "$out/material.f64" "$j" 0.000001 8; done
python "$src/r633_new_physical_harmonic_strong_change.py" "$geometry"
python "$src/r633_three_physical_harmonics.py"
python "$src/r633_two_consecutive_material_cosines.py" "$bank" "$out/material.f64" "$out/consecutive.f64"
g++ -O3 -std=c++17 -fno-fast-math "$src/r633_two_consecutive_material_inertia.cpp" -o "$out/pair-count"
"$out/pair-count" "$out/consecutive.f64" 9103 30 .0000001
