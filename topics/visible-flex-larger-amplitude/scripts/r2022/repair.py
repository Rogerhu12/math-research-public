"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r2022/source.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,233],
    "    r=j.sqrt((a/E-m)**2+(b-F*a/E)**2/J+4.e-8)",
    [234,330],
    "    assert part==2\n    arc=get_file(16523610273,\"4e81f0fbd11cf35573e621af400ab981dceccac833a3e05a7eb1c62c7462e112\")\n    with np.load(io.BytesIO(arc.read(\"coupled-state.npz\")),allow_pickle=False) as f:\n        assert int(f[\"paid\"])==108\n        z=f[\"controls\"]\n    saved=report(z,L,D,K,159,81,368)",
    [331,337],
    "        if stage!=2:continue\n        damping=2.e-4",
    [338,344],
    "                for tau in [1e-6,1e-7,1e-8,1e-9,1e-10]:",
    [345,368]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
