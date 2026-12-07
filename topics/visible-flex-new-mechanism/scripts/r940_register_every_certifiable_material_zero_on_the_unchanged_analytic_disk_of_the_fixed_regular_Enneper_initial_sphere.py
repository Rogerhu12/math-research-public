"""Register original directed zeros on the unchanged analytic part of the fixed Enneper sphere."""
import json,math,time
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.spatial import cKDTree
from flint import arb,arb_mat,ctx
ctx.prec=140
Q=6553600
def xa(a,b):return [a-a**3/3+a*b*b,b+a*a*b-b**3/3,a*a-b*b]
def ta(a,b):return [1-a*a+b*b,2*a*b,2*a]
def tb(a,b):return [2*a*b,1+a*a-b*b,-2*b]
def exact(x):
    q=Fraction.from_float(float(x));return arb(q.numerator)/q.denominator
def ma(xx):return arb_mat([[x] for x in xx])
def maxabs(xx):return max(abs(t) for t in xx)
def point(x0,direction,grad,ge,ew,p):
    j=int(np.argmax(abs(direction)));dq=int(abs(direction[j]));di=direction/dq;x=x0/Q
    a,b=map(float,p);t=0.
    for it in range(7):
        A=np.array([ta(a,b),tb(a,b),-di]).T
        try:d=np.linalg.solve(A,np.array(xa(a,b))-x-t*di)
        except np.linalg.LinAlgError:return
        a-=d[0];b-=d[1];t-=d[2]
    if not np.isfinite([a,b,t]).all() or abs(t)*np.linalg.norm(di)>.02 or a*a+b*b>(43/40+.000000001)**2:return
    r=arb(1)/2**46;u=[exact(v) for v in [a,b,t]];ai,bi,ti=u
    x=[arb(int(v))/Q for v in x0];v=[arb(int(z))/dq for z in direction]
    P=xa(ai,bi);H=ma([P[k]-x[k]-ti*v[k] for k in range(3)])
    J=arb_mat([list(a) for a in zip(ta(ai,bi),tb(ai,bi),[-t for t in v])])
    try:C=J.inv()
    except (ZeroDivisionError,ValueError):return
    # The trial inverse need only enclose a single real preconditioner. Its interval
    # inverse at the exact dyadic midpoint does so.
    interval=arb(0,r);ap=ai+interval;bp=bi+interval
    JJ=arb_mat([list(a) for a in zip(ta(ap,bp),tb(ap,bp),[-t for t in v])]);E=arb_mat([[int(i==j) for j in range(3)] for i in range(3)])-C*JJ
    delta=C*H
    if not all(abs(delta[j,0])+r*sum(abs(E[j,k]) for k in range(3))<r for j in range(3)):return
    if not ap**2+bp**2<=(arb(43)/40)**2:return
    # The old world zero and this zero belong to the same directed line. The raw
    # polar vector is 1-Lipschitz, so the line derivative is strictly one-signed
    # along the complete interval between both brackets.
    length=sum(c*c for c in v).sqrt()
    slope=abs(sum(arb(int(grad[k]))*v[k] for k in range(3)))/length
    if not slope>arb(int(ge))+arb(int(ew))+Q*(abs(ti)+r)*length+10:return
    X=xa(ap,bp);w=1+ap*ap+bp*bp;N=[-2*ap/w,2*bp/w,(1-ap*ap-bp*bp)/w]
    cc=[X,ta(ap,bp),tb(ap,bp),[-2*ap,2*bp,arb(2)],[2*bp,2*ap,arb(0)],[2*ap,-2*bp,arb(-2)],N]
    vals=[]
    for col in cc:
        aa=[]
        for t in col:
            f=float(t)
            if not abs(t-exact(f))<arb(1)/10**11:return
            aa.append(f)
        vals.append(aa)
    return vals
def main():
    tic=time.perf_counter();out=Path("out");out.mkdir(exist_ok=True)
    old=np.load(next(Path("world").rglob("whole-continuous-cap-directed-world-points-and-normals.npz")))
    z=np.load(next(Path("centers").rglob("rigorous-physical-site-integers-and-upper-surface-samples.npz")))
    mixed=np.load(next(Path("mixed").rglob("actual-C4-Enneper-free-mixed-cell-world-two-jets.npz")))
    X=old["position_base"];di=old["integer_direction"];g=old["gradient_axis"];ge=old["gradient_ball_radius"];ew=np.maximum(old["positive_t"],old["negative_t"])
    ns=np.array([[0.,0.]]+[[43/40*i/88*f(2*np.pi*j/256) for f in [np.cos,np.sin]] for i in range(1,89) for j in range(256)])
    raw=z["hx"];dist,idx=cKDTree(raw/Q).query(X/Q,k=1);ids=[];W=[];param=[]
    for j in np.flatnonzero(dist<.045):
        data=point(X[j],di[j],g[j],ge[j],ew[j],ns[idx[j]])
        if data is not None:ids.append(j);W.append(data)
    ids=np.array(ids);W=np.array(W);allcert=np.union1d(ids,mixed["source_station"]);rest=np.setdiff1d(np.arange(len(X)),allcert);both=np.intersect1d(ids,mixed["source_station"])
    if len(both) or not len(W):raise ValueError(("world registration overlap or no hard zero",len(both),len(W)))
    np.savez_compressed(out/"actual-native-Enneper-C4-registered-world-source-jets.npz",source_station=ids,six=W[:,:6],outward=W[:,6],unresolved=rest,error=1e-11)
    summary=dict(whole_original_world_stations=len(X),exact_native_hard_registrations=len(W),previous_free_mixed_open_stations=len(mixed["source_station"]),
        total_certified_jets=len(allcert),remaining=len(rest),certified_native_candidates=int((dist<.045).sum()),seconds=time.perf_counter()-tic)
    (out/"actual-whole-known-and-unresolved-registered-C4-jets.json").write_text(json.dumps(summary,indent=2))
    print("ACTUAL_COMPLETE_HARD_ENNEPER_ZERO_JETS",json.dumps(summary),flush=True)
if __name__=="__main__":main()
