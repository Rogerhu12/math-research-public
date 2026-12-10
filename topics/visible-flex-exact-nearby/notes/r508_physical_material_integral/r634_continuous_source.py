"""A pointwise comparison to the continuous R497 reference in the central R607 body."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, Scalar
from p24_wave_exterior import Angular
from nonlinear_optical_exterior_mass import field_rows

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def pos(x):return np.nextafter((1+1e-12)*np.asarray(x)+1e-180,np.inf)

def endpoints(x):
    lo=x.c-x.r;hi=x.c+x.r
    return np.nextafter(lo,-np.inf),np.nextafter(hi,np.inf)

def product(x,y):
    a,b=endpoints(x);c,d=endpoints(y)
    corners=np.broadcast_arrays(a*c,a*d,b*c,b*d)
    return Ball.endpoints(np.nextafter(np.minimum.reduce(corners),-np.inf),
                          np.nextafter(np.maximum.reduce(corners),np.inf))

def reciprocal(x):
    a,b=endpoints(x)
    if np.any((a<=0)&(b>=0)):raise ArithmeticError("true closed reciprocal interval contains zero")
    return Ball.endpoints(np.nextafter(1/b,-np.inf),np.nextafter(1/a,np.inf))
    
class D:
    """Closed value on the whole segment with an absolute derivative for each actual subrow."""
    __slots__=("v","d")
    def __init__(self,v,d=0.):
        self.v=v if isinstance(v,Ball) else Ball(v)
        self.d=d
    @staticmethod
    def get(x):return x if isinstance(x,D) else D(x)
    def __neg__(x):return D(-x.v,x.d)
    def __add__(x,y):
        y=D.get(y);return D(x.v+y.v,pos(x.d+y.d))
    __radd__=__add__
    def __sub__(x,y):return x+-D.get(y)
    def __rsub__(x,y):return D.get(y)+(-x)
    def __mul__(x,y):
        y=D.get(y);return D(product(x.v,y.v),pos(x.d*y.v.mag()+y.d*x.v.mag()))
    __rmul__=__mul__
    def inv(x):
        t=reciprocal(x.v); return D(t,pos(x.d*t.mag()**2))
    def __truediv__(x,y):return x*D.get(y).inv()
    def __rtruediv__(x,y):return D.get(y)*x.inv()
    def sqrt(x):
        t=x.v.sqrt();return D(t,pos(.5*x.d*t.recip().mag()))

def bound(vbase,err,m,with_endpoint=False):
    # m gives the actual radial metric on both sides of this scalar homotopy.
    u,q,qt,mu,w=[D(Ball.endpoints(*m[k])) for k in ("u","q","qt","q2","w")]
    gam=-mu/(4*q*q.sqrt())+5*qt*qt/(16*q*q*q.sqrt())
    pulse=(.00342**2,.00342,1.,2*2048*5.91)
    def field(i,j,regular=True):
        base=vbase[j][min(i,2)].a[max(0,i-2)]
        held=1.699863e-7*pulse[i]*2.32*9**j if m["on" if i<=2 else "edge"] else 0.
        e=pos((err[:,i,j] if regular else np.zeros(len(err)))+held)[:,None]
        return D(base+Ball(0.,float(np.max(e))),e)
    v,p,a,pp,pa,aa,ppa,paa,aaa=[field(i,j) for i,j in (
        (0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(2,1),(1,2),(0,3))]
    top=field(3,0,False)
    ww=w*w
    W=2*v-(p*p+a*a)/ww
    C=(aa+u*p)/ww-1; S=(pp-u*p)/ww-1; M=(pa-u*a)/ww
    # W_A and C_A have the complete true R607 interval floors from R617.
    # Extend them to the whole *scalar* segment by the derivative bounds
    # just computed at the same (tau,X); the radial metric has no variation.
    # One maximum over the physical subrows suffices to enclose value slots.
    def clip_path(x,l,h):
        spread=float(np.max(x.d))*(1+1e-11)+1e-12
        a,b=endpoints(x.v)
        lo=np.maximum(a,l-spread);hi=np.minimum(b,h+spread)
        if np.any(lo>hi):raise ArithmeticError("disjoint true endpoint and homotopy interval")
        return D(Ball.endpoints(lo,hi),x.d)
    if with_endpoint:
        W=clip_path(W,.6299,7.28);C=clip_path(C,-20.,-.3859)
    Q=-w*C/W.sqrt()
    if np.any(Q.v.c-Q.v.r<=0): raise ValueError("lost positive physical density")
    drift=-M/C
    sa=(ppa-u*pa)/ww;ma=(paa-u*aa)/ww;ca=(aaa+u*pa)/ww
    wa=-2*(p*M+a*C);waa=-2*(pa*M+p*ma+aa*C+a*ca)
    Wd=-2*(p*S+a*M)+drift*wa
    L=(-waa/W+wa*wa/(W*W)+ca*wa/(C*W))/(2*Q*Q)
    T=S-M*M/C;F=C*T+q*W/ww
    g=2*p*T/W-u;H=u*S/C+p*F/(C*W)
    sd=(top-q*p-u*pp)/ww-2*u*(S+1)+drift*sa
    md=sa-q*a/ww-2*u*M+drift*ma
    cd=ma+u*(S-C)+q*p/ww+drift*ca
    gd=2*((pp+drift*pa)*T+p*(sd+2*drift*md+drift*drift*cd)-p*T*Wd/W)/W-q
    volume=w*ww*(-2*q/(ww*W.sqrt())+3*F/(W*W.sqrt()))/Q
    B=-gd/2-g*g/4-H*g/2+q*L+volume
    # Gamma is exactly independent of the scalar. We also price replacing Q by Q_b.
    if q.v.c-q.v.r<=0:raise ValueError("bad radial potential")
    qb=(Q*B).d;qh=(Q*H).d;rq=reciprocal(Q.v).mag()
    x=(qt/(4*q*q.sqrt())).v.mag(); f=reciprocal(q.v.sqrt()).mag()
    parts=np.stack([np.max(t,axis=1) for t in [x*H.d,f*B.d,
        rq*gam.v.mag()*Q.d,rq*x*qh,rq*f*qb]],axis=1)
    joint=np.stack([np.max(x*H.d+f*B.d,axis=1),
        np.max(rq*(gam.v.mag()*Q.d+x*qh+f*qb),axis=1)],axis=1)
    return pos(np.c_[joint,parts])

def run(base,out,part,count,angles):
    model=base/"q-model/common-signed-q-density.npz"
    receipt=json.loads((base/"q-model/common-signed-q-density.json").read_text())
    if sha(model)!=receipt["member"] or len(set(receipt["tapes"]))!=16:
        raise ValueError("different common signed Q model or original tape set")
    with np.load(model) as f:
        r=f["rows"];lower=f["actionLower"];upper=f["actionUpper"]
    clk=base/"core/r607-wave-clock.json";tape=base/"core/actual-r607-bivariate-jets.npz"
    if sha(clk)!="c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599" or sha(tape)!="d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59":raise ValueError("wrong input")
    metrics=sorted(json.loads(clk.read_text()),key=lambda m:m["l"])
    cuts=np.array([m["r"] for m in metrics])
    ix=np.searchsorted(cuts,r[:,0],"right");hit=(lower<=5/8)&(upper>=1/16)
    if np.any(r[:,1]>cuts[ix]):raise ValueError("crossed a metric cell")
    selected=np.array_split(np.unique(ix[hit]),count)[part]
    for pilot in sorted(out.glob("central-physical-source-pilot*.npz")):
        with np.load(pilot) as old:
            old_indices=old["indices"]
            if str(old["model"])!=sha(model):raise ValueError("wrong pilot")
        selected=np.setdiff1d(selected,np.unique(ix[old_indices]))
    z=Scalar(base/"core/meta.json",base/"core/jets.bin");ang=Angular(z,angles)
    with np.load(tape) as f:
        node,reg,short,sl,sr,lg,low=[f[k] for k in ("nodes","regular","sleeve","sl","sr","lowGrid","low")]
    stats=np.zeros((len(r),7)); done=np.zeros(len(r),bool)
    for j in selected:
        inds=np.flatnonzero((ix==j)&hit);m=metrics[j]
        A=r[inds,0];B=r[inds,1]
        if A.min()<m["l"] or m["l"]<z.times[m["i"]] or m["r"]>z.times[m["i"]+1]:
            raise ValueError("wrong material metric chart")
        n=np.searchsorted(node,A,"right")-1;k=np.searchsorted(lg,A,"right")-1
        if np.any(B>node[n+1]) or np.any(B>lg[k+1]):raise ValueError("crossed response seam")
        e=reg[n]+low[k]+(A<sl[n])[:,None,None]*short[n,0]+(B>sr[n])[:,None,None]*short[n,1]
        e=e*1.000001+1e-130
        for sectors in (angles,2*angles,4*angles):
            chart=ang if sectors==angles else Angular(z,sectors)
            V=field_rows(chart,m["i"],A.min(),B.max())
            try:
                try:
                    stats[inds]=bound(V,e,m)
                except (ArithmeticError,ValueError):
                    stats[inds]=bound(V,e,m,with_endpoint=True)
            except (ArithmeticError,ValueError):
                if sectors==4*angles:raise
                continue
            break
        done[inds]=True
    out.mkdir(parents=True,exist_ok=True)
    nums=np.where(done)[0];outfile=out/f"central-physical-source-{part:03d}.npz"
    np.savez_compressed(outfile,indices=nums,costs=stats[done],
                         material=r[done,:2],model=sha(model))
    total=pos(((r[:,1]-r[:,0])[:,None]*stats).sum(axis=0))
    print("R634_CONTINUOUS_SOURCE",part,count,len(nums),total.tolist(),sha(outfile),flush=True)
def collect(base,out):
    model=base/"q-model/common-signed-q-density.npz"
    with np.load(model) as f:
        r=f["rows"];lo=f["actionLower"];hi=f["actionUpper"]
    need=(lo<=5/8)&(hi>=1/16)
    seen=np.zeros(len(r),dtype=bool);stats=np.zeros((len(r),7))
    members={}
    for p in sorted(out.glob("central-physical-source-*.npz")):
        with np.load(p) as f:
            ii=f["indices"];values=f["costs"]
            if (str(f["model"])!=sha(model) or len(np.unique(ii))!=len(ii)
                    or np.any(seen[ii]) or not np.array_equal(f["material"],r[ii,:2])
                    or not np.all(np.isfinite(values)) or np.min(values)<0):
                raise ValueError("bad, repeated, or unaligned response enclosure")
            stats[ii]=values;seen[ii]=True;members[p.name]=sha(p)
    if not np.array_equal(seen,need):raise ValueError("incomplete central support")
    dt=np.nextafter((r[:,1]-r[:,0])*(1+1e-10)+1e-300,np.inf)
    total=np.nextafter((dt[:,None]*stats).sum(axis=0)*(1+1e-8)+1e-130,np.inf)
    arms=np.nextafter(total[:2]*(1+1e-10)/.73697,np.inf)
    record=dict(rows=int(need.sum()),material=total.tolist(),planeArms=arms.tolist(),
                model=sha(model),parts=members)
    (out/"continuous-material-summary.json").write_text(json.dumps(record,indent=2)+"\n")
    print("R634_CONTINUOUS_SOURCE_COMPLETE",json.dumps(record),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("base",type=Path);p.add_argument("out",type=Path)
    p.add_argument("part",type=int);p.add_argument("count",type=int);p.add_argument("--angles",type=int,default=64)
    v=p.parse_args()
    if v.part<0:collect(v.base,v.out)
    else:run(v.base,v.out,v.part,v.count,v.angles)
