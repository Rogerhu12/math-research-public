#!/usr/bin/env bash
set -euo pipefail
prime=${1:?Usage: run-robert-q2.sh 7|11}
case "$prime" in 7|11) ;; *) exit 2 ;; esac
script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
task_work=$(mktemp -d /tmp/rank2-robert-q2.XXXXXXXX)
trap 'rm -rf -- "$task_work"' EXIT
g++ -O3 -std=c++17 "$script_dir/robert-q2-marks.cpp" -lgmpxx -lgmp -o "$task_work/marks"
{
  "$task_work/marks" "$prime" "$task_work"
  /usr/bin/sage -python -B "$script_dir/robert-q2-ghost.py" "$prime" "$task_work"
  /usr/bin/sage -python -B "$script_dir/robert-q2-manin.py" "$prime"
} 2>&1 | tee "$task_work/computation.txt"
printf 'EXACT_OUTPUT_SHA256 prime=%s\n' "$prime"
(cd "$task_work" && sha256sum computation.txt "q2marks-$prime-137.txt" "q2marks-$prime-219.txt")
