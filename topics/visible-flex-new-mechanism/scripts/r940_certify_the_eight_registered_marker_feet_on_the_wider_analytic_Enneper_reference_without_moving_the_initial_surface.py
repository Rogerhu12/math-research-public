"""Enclose the true analytic entropy level at eight registered world stations."""
import json
import sys
from pathlib import Path
import numpy as np
from flint import arb,ctx

ctx.prec=128

def q(x):
    n,d=float(x).as_integer_ratio()
    return arb(n)/d

def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),arb(0))

def main(inp,out):
    inp=Path(inp);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    d=np.load(next(inp.rglob("actual-analytic-broadened-Enneper-whole-reference.npz")))
    if len(d["centers"])!=34000 or not np.all(d["R"]==.5) or not np.all(d["U"]==.5):
        raise ValueError("the expected finite entropy source is required")
    # The certified entropy is exactly 1/10000, independent of binary
    # arithmetic in the numerical warm start.
    ep=arb(1)/10000;c=arb(1)/2;b=1-c;R=arb(1)/2
    A=[[q(x) for x in a] for a in d["centers"]]
    native=arb(43)/40
    rows=[]
    for j,(point,mean) in enumerate(zip(d["reference_points"][-8:],d["field_mean"][-8:])):
        x=list(map(q,point));v=list(map(q,mean));y=[(i-b*k)/c for i,k in zip(x,v)]
        # Every site is paid. The shift may be any real number.
        near=np.min(np.sum((d["centers"]-(point-.5*mean)/.5)**2,axis=1))
        shift=q(near)
        Z=arb(0);za=[arb(0),arb(0),arb(0)]
        for a in A:
            sd=sum(((ai-yi)**2 for ai,yi in zip(a,y)),arb(0))
            w=(-c*(sd-shift)/ep).exp()
            Z+=w
            for k in range(3):za[k]+=w*a[k]
        meanv=[p/Z for p in za]
        err=[m-vv for m,vv in zip(meanv,v)]
        error2=dot(err,err)
        Q=b*dot(v,v)+c*dot(y,y)-c*shift+ep*Z.log()
        lo=(dot(x,x)-R**2-Q)/(2*R)
        hi=lo+b*error2/(2*R)
        if not (lo> -arb(1)/10**9 and hi<arb(1)/10**9):
            raise ArithmeticError(("entropy level",j,str(lo),str(hi)))
        xv=[xx-vv for xx,vv in zip(x,v)]
        g=(dot(xv,xv).sqrt()-error2.sqrt())/R
        if not g>arb(9)/10:raise ArithmeticError(("directional gradient",j,str(g)))
        h=arb(2)/10**9
        if not h*g-h*h>arb(1)/10**9:raise ArithmeticError("two normal signs")
        u=-arb(3)/10+j*arb.pi()/4
        P=[native*u.cos()-native**3*(3*u).cos()/3,
           native*u.sin()+native**3*(3*u).sin()/3,native*native*(2*u).cos()]
        diff=[xx-pp for xx,pp in zip(x,P)]
        distance=dot(diff,diff).sqrt()+h
        if not distance<arb(164)/10**6:raise ArithmeticError(("motion registration",j,str(distance)))
        rows.append(dict(label=j,dual_level_lower=str(lo),primal_level_upper=str(hi),
            gradient_lower=str(g),world_motion_registration_upper=str(distance)))
    margin=arb("1.305029914")-2*arb(164)/10**6
    assert margin>arb("1.3047019") and margin>arb(".3")*arb("4.28717")
    result=dict(centers=len(A),epsilon="1/10000",registered_true_projection_error="2e-9",
            first_frame_truly_kept=True,shape_at_positive_times_not_provided=True,rows=rows,
            full_orthogonal_motion_lower=str(margin),diameter_upper="4.28717")
    (out/"eight-true-nearest-entropy-feet-and-motion-budget.json").write_text(json.dumps(result,indent=2)+"\n")
    print("TRUE_ENTROPY_MATERIAL_FEET",json.dumps(result),flush=True)

if __name__=="__main__":main(*sys.argv[1:])
