"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r2090/source.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,422],
    "    return j.concatenate((r[:3],j.array([1.e-9-r[3]*r[4]]),k,j.array([q,w]),a))",
    [423,478],
    "            R.append((F[:,4:]*cf).ravel())\n            if not a:\n                base=F[:,:4]\n                if normal:Q0=np.empty((len(F),4,N))\n            else:\n                val=np.asarray(rmetric(F[:,:3],base[:,:3],self.goal,epsGram))\n                val=np.column_stack((val,gweight*(F[:,3]-base[:,3])))\n                R.append((val*cf).ravel())\n                if normal:AU,AV=map(np.asarray,rderiv(F[:,:3],base[:,:3],self.goal,epsGram))",
    [486,496],
    "                mask=np.max(abs(h[ix,4:]),axis=(-2,-1))>1.e-16\n                J=H[:,4:][mask]\n                if len(J):\n                    D[a]=dsyrk(1.,J,1.,D[a],trans=1,lower=1,overwrite_c=1)\n                    G[a]+=J.T@(cf*F[ix,4:][mask])\n                if not a:Q0[ix]=H[:,:4]\n                else:\n                    U=np.concatenate([AU[ix]@H[:,:3],gweight*H[:,3:4]],axis=1).reshape(-1,N)\n                    V=np.concatenate([AV[ix]@Q0[ix,:3],-gweight*Q0[ix,3:4]],axis=1).reshape(-1,N)",
    [505,601],
    "        gauss=1.e-9-k[:,0]*k[:,1]\n        if not t:gauss0=gauss\n        p=dict(t=float(t),dg=float(abs(gauss-gauss0).max()),rms=float(np.mean((gauss-gauss0)**2)**.5),AV=integral_diag(J,N,area,x,y,ref),gram=metric_max(J,ref),spec=float(physical(togram(J),ref).max()),area=float(area.min()),reachSupport=float(np.min(dot(wg*P,N)-.333*dot(wg*N,N))),",
    [602,648],
    "    global epsGram,timepen,npar,prior,gweight\n    part=int(os.environ['SECTION'])\n    D,M,K,nx,ny,nq,nt,limit,epsGram=[\n       (25,21,12,54,34,34,17,126,1.5e-6),\n       (23,21,12,51,35,35,19,129,2.e-6),\n       (26,25,14,56,40,40,19,93,1.e-6)][part]\n    gweight=[3.e-5,2.e-4,5.e-6][part]",
    [654,713]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
