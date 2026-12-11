"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r1898/meridian.py"
if base.name=="meridian.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,88],
    "    # First contact: lambda=L. Keep the Codazzi off-diagonal Hessian term.",
    [88,91],
    "    fac=doub\n    trace=fac*(G*(1+s*C11)+s*(E*C22-2*f*C12))/D[0]\n    w=fac*s;L=L0-fac*sq(s)/2\n    gap=sq(L)-K;mu=K/L\n    if not gap>0:raise ValueError(\"positive eigengap\")\n    z=K*gap+mu*trace\n    k=2/gap; h=k*sq(L)*sq(w)/D[0]\n    a=A0+z*E+k*(kx-mu*w)*(kx-L*w)+h*sq(f)\n    b0=H0+z*f+k*(kx-(mu+L)*w/2)*ky+h*G*f\n    c=B0+z*G+k*sq(ky)+h*sq(G)\n    return K,gap,a,c,a*c-sq(b0)",
    [100,120],
    "    global doub\n    idx=int(os.environ['SECTION'])\n    doub=ar(['0','0.4','1.6','4.8','11.2','27.2'][idx])\n    print(\"CURVATURE_TOUCH\",idx,doub,ar(\"3.014\")-doub/800,doub/20,flush=True)\n    part=0",
    [121,148],
    "        if dep>=11:",
    [149,156],
    "        result=dict(section=idx,doub=str(doub),bounds=[a0,a1],end=stop,calls=ctr,leaves=leaves,slabs=rad,lower=list(map(str,lo or [])),bad=bad,seconds=round(monotonic()-starttime,2))",
    [157,166]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
