#!/usr/bin/env python3
"""Completed 2026-11-13 administrative snapshot; --emit-historical-source emits its original file."""
from pathlib import Path as _P
from runpy import run_path as _read
_read(str(_P(__file__).resolve().parents[1] / "scripts/restore_ended_publisher_program.py"))["restore"](
    globals(), "2026-11-13-root-compact_git_duplicate_packs_verified_v3.py",
    "c351162c4d9a0b265f06e3b6ff20728ebcdb24c21bd48acce2dd31212fba9e30", "45102077db6678b3a633f63cf2d5f941b4449827c08c7e70982689fe876461e7",
    [[0,14],"out=B/'git_midx_maintenance_20261113T1340-report.json'\n",[15,16],"def run(args,label):\n    start=time.monotonic();log=B/('git_midx_20261113T1340-'+label+'.log')\n",[18,20],"        child=subprocess.Popen(command,cwd=R,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)\n",[23,45],"run(['multi-pack-index','write','--preferred-pack=pack-1beac3da7406801423b2119401a37f696f3c4881.idx'],'write')\n",[54,64]])
