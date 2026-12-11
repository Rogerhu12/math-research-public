"""Exact rational last-span B-splines and an outward interval for the fixed metric's pole."""
from pathlib import Path
from fractions import Fraction as F
import numpy as np
import json,sys,hashlib
from math import comb
def add(a,b):
    v=[F(0)]*max(len(a),len(b))
    for i,x in enumerate(a):v[i]+=x
    for i,x in enumerate(b):v[i]+=x
    return v
def times(a,b):
    v=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):v[i+j]+=x*y
    return v
def scale(a,k):return [x*k for x in a]
def spline_last(kn):
    t=[F(0)]*5+[F(str(x)) for x in kn]+[F(1)]*5
    b=[[F(int(t[i]<1 and t[i+1]==1))] for i in range(len(t)-1)]
    for d in range(1,6):
        z=[]
        for i in range(len(t)-d-1):
            u=[F(0)];v=[F(0)]
            if t[i+d]!=t[i]:u=times(b[i],[(1-t[i])/(t[i+d]-t[i]),-1/(t[i+d]-t[i])])
            if t[i+d+1]!=t[i+1]:v=times(b[i+1],[(t[i+d+1]-1)/(t[i+d+1]-t[i+1]),1/(t[i+d+1]-t[i+1])])
            z.append(add(u,v))
        b=z
    return b[3:-3]
def interval(a,b):
    lo=float(min(a,b));hi=float(max(a,b))
    return [float(np.nextafter(lo,-np.inf)),float(np.nextafter(hi,np.inf))]
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    source=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(source,allow_pickle=False);x=data["seed"][0]
    B=spline_last(cfg["knots"]);n=len(B);Q=[F(0)]*6;D=[F(0)]*6
    for i,b in enumerate(B):
        Q=add(Q,scale(b,F(float(x[3+i]))));D=add(D,scale(b,F(float(x[3+n+i]))))
    assert Q[:3]==[0,0,0] and D[:3]==[0,0,0]
    power=cfg["power"];den=F(1)
    for i in range(1,power+1):den*=F(2*i,2*i+1)
    M=F(str(cfg["gap"]))/(den-F(1,2*power+1))
    C=F(str(cfg["base"]))+M*F(comb(2*power,power),4**power)
    L=F(str(cfg["scale"]));K=F(str(cfg["start_K"]))
    # These decimal endpoints are strict classical bounds for pi.
    plo=F("3.1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679")
    phi=plo+F(1,10**100)
    base=10*C-C*K*L*L/2-6*L
    k=[-6*(base+4*Q[3]/pi)/L**3 for pi in [plo,phi]]
    major=F(str(cfg["base"]))+M*den
    D0=2*major;limit=100/(D0*D0)
    assert max(k)<-limit
    result=dict(polar_curvature=interval(*k),waist_diameter=interval(D0,D0),
      reach_curvature_limit=interval(limit,limit),strict_gap=interval(-max(k)-limit,-min(k)-limit),
      J_free_cubic_numerator=str(Q[3].numerator),J_free_cubic_denominator=str(Q[3].denominator),
      shared_tensor_polar_order=3,interpretation="Exact decimal configuration, exact binary64 saved free coefficients, exact quintic basis, pi enclosed.")
    f=out/"fixed-pole-curvature.json";f.write_text(json.dumps(result,indent=2))
    print("FIXED_POLE_OBSTRUCTION "+json.dumps(dict(result,sha=hashlib.sha256(f.read_bytes()).hexdigest())),flush=True)
if __name__=="__main__":main()
