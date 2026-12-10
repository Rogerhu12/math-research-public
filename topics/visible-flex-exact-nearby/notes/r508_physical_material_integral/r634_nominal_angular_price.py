"""One angular derivative of the continuous R497 plane body in both actual R607 feet."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar
from p24_wave_exterior import Angular
from nonlinear_optical_exterior_mass import field_rows
from r634_continuous_source import endpoints,product,reciprocal,pos,sha

M=.73697
UP=1.21687
def root(x):
    a,b=endpoints(x)
    if np.any(a<=0):raise ArithmeticError("square root touches zero")
    return Ball.endpoints(np.nextafter(np.sqrt(a),-np.inf),np.nextafter(np.sqrt(b),np.inf))
def div(x,y):return product(x,reciprocal(y))
def clip(x,lo,hi):
    a,b=endpoints(x);a=np.maximum(a,lo);b=np.minimum(b,hi)
    if np.any(a>b):raise ValueError("incompatible enclosures")
    return Ball.endpoints(a,b)
class F:
    """Signed interval value and derivative on either actual characteristic."""
    def __init__(self,v,d=0.):
        self.v=v if isinstance(v,Ball) else Ball(v)
        self.d=d if isinstance(d,Ball) else Ball(d)
    @staticmethod
    def get(v):return v if isinstance(v,F) else F(v)
    def __neg__(s):return F(-s.v,-s.d)
    def __add__(s,t):
        t=F.get(t);return F(s.v+t.v,s.d+t.d)
    __radd__=__add__
    def __sub__(s,t):return s+(-F.get(t))
    def __rsub__(s,t):return F.get(t)+(-s)
    def __mul__(s,t):
        t=F.get(t);return F(product(s.v,t.v),product(s.d,t.v)+product(s.v,t.d))
    __rmul__=__mul__
    def inv(s):
        v=reciprocal(s.v);return F(v,-product(product(v,v),s.d))
    def __truediv__(s,t):return s*F.get(t).inv()
    def __rtruediv__(s,t):return F.get(t)*s.inv()
    def sqrt(s):
        v=root(s.v);return F(v,div(s.d,2*v))

def evaluate(V,err,m):
    u,q,qp,q2,q3,w=[Ball.endpoints(*m[k]) for k in ("u","q","qt","q2","q3","w")]
    def b(i,j):
        return V[j][min(i,2)].a[max(0,i-2)]*(2 if i==4 else 1)
    def error(i,j):
        if i>3:raise ValueError("no such response derivative")
        h0=(.00342**2,.00342,1.,2*2048*5.91)[i]*2.32*9**j*1.699863e-7
        return pos(err[i,j]+(h0 if m["on" if i<=2 else "edge"] else 0.))
    def a(i,j):return b(i,j)+Ball(0.,error(i,j))
    ww=product(w,w)
    va,pa,aa=a(0,0),a(1,0),a(0,1)
    C=clip(div(a(0,2)+product(u,pa),ww)-1,-20.,-.3859)
    W=clip(2*va-div(product(pa,pa)+product(aa,aa),ww),.6299,7.28)
    Mt=div(a(1,1)-product(u,aa),ww)
    S=div(a(2,0)-product(u,pa),ww)-1
    Ft=product(S,C)-product(Mt,Mt)+div(product(q,W),ww)
    H=div(product(u,S),C)+div(product(pa,Ft),product(C,W))
    A=div(product(w,-C),root(W))
    # Exact derivative in theta, even though the label angle is X=3 theta.
    d=div(-Mt,C);gap=div(root(q),A)
    c=Ball.endpoints(np.minimum(endpoints(d-gap)[0],endpoints(d+gap)[0]),
                     np.maximum(endpoints(d-gap)[1],endpoints(d+gap)[1]))
    def f(i,j):return F(b(i,j),b(i,j+1)/3)
    # Two endpoint-free derivative estimates extend W,C from the true field to v_b.
    dW=2*error(0,0)+(error(1,0)*(pa.mag()+b(1,0).mag())+
                     error(0,1)*(aa.mag()+b(0,1).mag()))*reciprocal(ww).mag()
    dC=(error(0,2)+u.mag()*error(1,0))*reciprocal(ww).mag()
    qn=F(q);qt=F(qp);qpp=F(q2);w=F(w);u=F(u);ww=w*w
    v,p,a0,pp,pa,aa,ppa,paa,aaa,top=[f(i,j) for i,j in (
        (0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(2,1),(1,2),(0,3),(3,0))]
    W=2*v-(p*p+a0*a0)/ww;C=(aa+u*p)/ww-1
    W.v=clip(W.v,.6299-pos(dW),7.28+pos(dW));C.v=clip(C.v,-20.-pos(dC),-.3859+pos(dC))
    Q=-w*C/W.sqrt();S=(pp-u*p)/ww-1;M0=(pa-u*a0)/ww
    v0=-M0/C;sa=(ppa-u*pa)/ww;ma=(paa-u*aa)/ww;ca=(aaa+u*pa)/ww
    wa=-2*(p*M0+a0*C);waa=-2*(pa*M0+p*ma+aa*C+a0*ca)
    Wd=-2*(p*S+a0*M0)+v0*wa;L=(-waa/W+wa*wa/(W*W)+ca*wa/(C*W))/(2*Q*Q)
    T=S-M0*M0/C;F0=C*T+qn*W/ww
    g=2*p*T/W-u;h=u*S/C+p*F0/(C*W)
    sd=(top-qn*p-u*pp)/ww-2*u*(S+1)+v0*sa
    md=sa-qn*a0/ww-2*u*M0+v0*ma
    cd=ma+u*(S-C)+qn*p/ww+v0*ca
    gd=2*((pp+v0*pa)*T+p*(sd+2*v0*md+v0*v0*cd)-p*T*Wd/W)/W-qn
    volume=w*ww*(-2*qn/(ww*W.sqrt())+3*F0/(W*W.sqrt()))/Q
    B=-gd/2-g*g/4-h*g/2+qn*L+volume
    P=-qpp/(4*qn*qn)+5*qt*qt/(16*qn*qn*qn)-h*qt/(4*qn*qn)+B/qn
    pm=P.v.mag(); dp=P.d.mag(); dr=pos(2*H.mag()+6*86.1*root(q).mag()/M)
    # First term is the joint angular price. The second is its independent
    # global-Q alternative, useful if the actual material chart is wide.
    vx=dp*root(q).mag();qa=reciprocal(A).mag()
    return pos([np.max(vx*np.minimum(qa,1/.0805)),np.max(vx*qa),
                np.max(vx)/.0805,np.max(vx)])

def run(rootdir,out,part,count,angles):
    c=rootdir/"core";mc=c/"r607-wave-clock.json";jets=c/"actual-r607-bivariate-jets.npz"
    if sha(mc)!="c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599" or sha(jets)!="d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59":raise ValueError("original input hash")
    g=sorted(json.loads(mc.read_text()),key=lambda v:v["l"])
    edges=np.array([[j["l"],j["r"]] for j in g])
    if not np.array_equal(edges[1:,0],edges[:-1,1]):raise ValueError("clock gap")
    q=np.array([v["q"] for v in g]); dt=edges[:,1]-edges[:,0]
    l=dt*np.sqrt(np.maximum(q[:,0],0))*M*(1-1e-9)
    h=dt*np.sqrt(np.maximum(q[:,1],0))*UP*(1+1e-9)
    lo=np.maximum(np.r_[0,np.cumsum(l[:-1])]*(1-1e-9),.685-np.cumsum(h[::-1])[::-1]*(1+1e-9))-1e-7
    hi=np.minimum(np.cumsum(h)*(1+1e-9),.700-np.r_[np.cumsum(l[:0:-1])[::-1],0]*(1-1e-9))+1e-7
    if np.any(lo>hi):raise ValueError("empty optical clock")
    need=(lo<=5/8)&(hi>=1/16)
    with np.load(jets) as ff:
        node,reg,short,sl,sr,lg,low=[ff[k] for k in ("nodes","regular","sleeve","sl","sr","lowGrid","low")]
    z=Scalar(c/"meta.json",c/"jets.bin");an=Angular(z,angles);stats=[]
    ids=np.array_split(np.flatnonzero(need),count)[part]
    for p in out.glob("pilot-*.npz"):
        with np.load(p) as f:
            if not np.array_equal(f["need"],np.flatnonzero(need)):raise ValueError("pilot mismatch")
            ids=np.setdiff1d(ids,f["indices"])
    for ix in ids:
        m=g[ix];a=m["l"];b=m["r"]
        if a<z.times[m["i"]] or b>z.times[m["i"]+1]:raise ValueError("reference junction")
        cuts=np.unique(np.r_[a,b,*[v[np.searchsorted(v,a,"right"):np.searchsorted(v,b)] for v in (node,lg,sl,sr)]])
        left=cuts[:-1];right=cuts[1:]
        n=np.searchsorted(node,left,"right")-1;k=np.searchsorted(lg,left,"right")-1
        if np.any(right>node[n+1]) or np.any(right>lg[k+1]):raise ValueError("material jump")
        e=reg[n]+low[k]+(left<sl[n])[:,None,None]*short[n,0]+(right>sr[n])[:,None,None]*short[n,1]
        # Scalar base is smooth at every P6 and added-quintic seam. The true H
        # and characteristic velocity enter only undifferentiated.
        V=field_rows(an,m["i"],a,b);er=pos(np.max(e,axis=0))
        try:prices=evaluate(V,er,m)
        except (ArithmeticError,ValueError):
            prices=evaluate(field_rows(Angular(z,4*angles),m["i"],a,b),er,m)
        pure=pos(2.82/M*reciprocal(root(Ball.endpoints(*m["q"]))).mag()*
                 np.sum((right-left)*e[:,3,0])*(1+1e-9))
        stats.append([*prices,float(pure)])
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/f"angular-{part:03d}.npz",indices=ids,stats=stats,
                        edges=edges[ids],need=np.flatnonzero(need),lo=lo[ids],hi=hi[ids])
    st=np.array(stats); print("R634_CONTINUOUS_ANGULAR",part,len(ids),
        np.max(st[:,0]),dt[ids]@st[:,3],np.sum(st[:,4]),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("rootdir",type=Path);p.add_argument("out",type=Path)
    p.add_argument("part",type=int);p.add_argument("count",type=int);p.add_argument("--angles",type=int,default=64)
    a=p.parse_args();run(a.rootdir,a.out,a.part,a.count,a.angles)
