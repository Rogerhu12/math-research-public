"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r2122/fixed.py"
if base.name=="fixed.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,218],
    "    z=np.zeros(O.N);mu=5.e-13\n    print('STAGE',level,config,t,O.N,O.inspect(A,B),flush=True)\n    results=[];timer=time.monotonic()\n    for it,power in enumerate([2,2,2,2,3,4,6,8,10,12,12]):",
    [222,282],
    "    tx,ty,tq=grids(337,231,229)",
    [283,291],
    "    levels=[(69,69,40,157,110,115),(83,83,49,183,139,142)]",
    [292,302]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
