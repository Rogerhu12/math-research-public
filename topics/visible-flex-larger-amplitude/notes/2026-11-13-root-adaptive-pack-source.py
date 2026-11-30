#!/usr/bin/env python3
"""Completed 2026-11-13 administrative snapshot; --emit-historical-source emits its original file."""
from pathlib import Path as _P
from runpy import run_path as _read
_read(str(_P(__file__).resolve().parents[1] / "scripts/restore_ended_publisher_program.py"))["restore"](
    globals(), "2026-11-13-root-lowfree-maintain_git_pack_space.py",
    "261a4a25b83061bff2516665a9e8ef15b39fdd94d89dd1537daf56cb21691ec9", "52ca6712a20af9f15a6661e14de8dfe4148e7eb6f99658538cbba33aa860660b",
    [[0,64],[81,87],"        batch_size=min(1024**3,max(16*1024**2,(free-800*1024**2)//3))\n",[88,94],"    run(['multi-pack-index','verify'],'verify-after');report['final']=check();report['formal_success']=True;report['end_utc']=time.strftime('%FT%TZ',time.gmtime());save();print(json.dumps(report['final']),flush=True)\n",[123,124]])
