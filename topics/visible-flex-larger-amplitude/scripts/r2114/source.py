"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r2106/source.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,547],
    "    a,s,paid=[[16539482507,\"aceb2f8c06d24d0cbc499b9270bb794d076879a56d96d629b548ce633a69d03d\",93],[16539482507,\"aceb2f8c06d24d0cbc499b9270bb794d076879a56d96d629b548ce633a69d03d\",93],[16536633484,\"f6c8e502ffafe9d1ba9259eeb22c6a736b74825fc9284dc2f407e7c6b0bb917d\",129]][part]",
    [548,553],
    "    n=len(ts)-1; k=[7,10,8][part]; nt=2*(n+k)\n    eps=[5.e-7,2.2e-7,1.25e-6][part]\n    limit=[12,14,10][part]",
    [556,619],
    "            for step in [1.e-9,1.e-10,1.e-11]:",
    [620,652],
    "    final=validation(w,L,D,K,t,181,94,420,8*(n+k)+1)\n    bound=check_time(w,L,D,K,t,181,94,420)",
    [654,657]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
