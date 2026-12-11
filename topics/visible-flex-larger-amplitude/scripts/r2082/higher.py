"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r2082/first.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,533],
    "    st=time.monotonic();history=[];audits=[];tests=[]\n    a,s,paid=[[16525584810,\"e2559a7373db2e5b87f6bd004ccd1172e4c910eed65f6e37300dc25189fae049\",76],[16527476260,\"724fbc43ebe7bdef2a91ecec655ac6ce15d1839e10faa044bb65f5201f7224c1\",76],[16526848953,\"7d6b0fe3b147cb7eb67b09e7bbdcc0cc5d6b3dd496a12445f45d2a251a2d3c76\",63],[16527105880,\"62ba4b7e9217fb6e1ce00fe73a8644e142fe5111a1e601da5c3c1473b6b2f31f\",76]][int(os.environ['SECTION'])]\n    arc=get_file(a,s)\n    with np.load(io.BytesIO(arc.read(\"coupled-state.npz\")),allow_pickle=False) as f:\n        assert int(f[\"paid\"])==paid and f[\"t\"]==t\n        d,m,k=map(int,[f[\"D\"],f[\"M\"],f[\"K\"]])\n        old=position_space(d,m,k);ol=d,k;z=f[\"z\"]\n    assert (d,m,k)==(33,31,16)\n    for stage,(D,M,K,nx,ny,nq,eps,limit) in enumerate([\n        (41,39,21,87,55,61,2.e-7,33),\n        (49,49,25,101,65,75,1.e-7,28)]):",
    [537,564],
    "            for u in range(0,len(A),280):\n                b=slice(u,u+280)",
    [566,572],
    "        mu=2.e-10",
    [573,603],
    "        del F,I,H,C,row",
    [604,611]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
