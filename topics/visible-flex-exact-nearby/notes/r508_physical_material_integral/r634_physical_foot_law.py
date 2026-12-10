"""One angular derivative of the continuous R497 plane body in both actual R607 feet."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar
from p24_wave_exterior import Angular
from nonlinear_optical_exterior_mass import field_rows
from r634_continuous_source import D,endpoints,product,reciprocal,pos,sha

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

def rate(V,e,m):
    # The two metric fields share the same q,w,u on the whole scalar segment.
    u,w=[D(Ball.endpoints(*m[k])) for k in ("u","w")]
    q=Ball.endpoints(*m["q"]);z=pos(np.sqrt(max(0.,m["q"][1])))
    ww=w*w
    def source(i,j):
        h=1.699863e-7*(.00342**2,.00342,1.,2*2048*5.91)[i]*2.32*9**j
        return pos(e[:,i,j]+(h if m["on" if i<=2 else "edge"] else 0.))[:,None]
    def v(i,j):
        er=source(i,j)
        return D(V[j][min(2,i)].a[max(0,i-2)]+Ball(0.,float(np.max(er))),er)
    y,p,a,pp,pa,aa=[v(i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    W=2*y-(p*p+a*a)/ww;C=(aa+u*p)/ww-1;M0=(pa-u*a)/ww;S=(pp-u*p)/ww-1
    def widen(x,l,h):
        d=pos(np.max(x.d));x.v=clip(x.v,l-d,h+d);return x
    W=widen(W,.6299,7.28);C=widen(C,-20.,-.3859)
    Q=-w*C/W.sqrt()
    rat=pos(Q.d*reciprocal(Q.v).mag())
    iw=root(W.v);osm=pos(w.v.mag()*reciprocal(iw).mag())
    cs=reciprocal(C.v).mag();ws=reciprocal(W.v).mag()
    dlog=pos(cs*C.d+.5*ws*W.d)
    ad=pos(osm*(M0.d+M0.v.mag()*cs*C.d))
    qdc=pos((ad+z*dlog)*(1+rat))
    Ft=S*C-M0*M0+D(q)*W/ww
    H=u*S/C+p*Ft/(C*W)
    # The angular derivative is taken on the continuous baseline only.
    def ajet(i,j):
        return F(V[j][min(2,i)].a[max(0,i-2)],
                 V[j+1][min(2,i)].a[max(0,i-2)]/3)
    vb,pb,ab,ss,sb,bb=[ajet(i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    ub=F(u.v);wb=F(w.v);jj=wb*wb
    Wb=2*vb-(pb*pb+ab*ab)/jj;Cb=(bb+ub*pb)/jj-1;Mb=(sb-ub*ab)/jj;Sb=(ss-ub*pb)/jj-1
    Wb.v=clip(Wb.v,.6299-pos(np.max(W.d)),7.28+pos(np.max(W.d)))
    Cb.v=clip(Cb.v,-20.-pos(np.max(C.d)),-.3859+pos(np.max(C.d)))
    fb=Cb*Sb-Mb*Mb+F(q)*Wb/jj
    hb=ub*Sb/Cb+pb*fb/(Cb*Wb)
    maxrow=lambda x:np.broadcast_to(np.max(x,axis=-1),len(e))
    rr=reciprocal(Q.v).mag()
    return np.column_stack([maxrow(x) for x in (
        qdc,H.d,np.ones((len(e),1))*rr*hb.d.mag(), dlog,rat,
        ad,np.ones((len(e),1))*z*dlog)])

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
    need=np.ones(len(g),dtype=bool)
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
        V=field_rows(an,m["i"],a,b)
        try:prices=rate(V,pos(e),m)
        except (ArithmeticError,ValueError):
            prices=rate(field_rows(Angular(z,4*angles),m["i"],a,b),pos(e),m)
        h=pos((right-left)*(1+1e-9))[:,None]
        stats.append(np.r_[pos(np.sum(h*prices,axis=0)),np.max(prices,axis=0)])
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/f"law-{part:03d}.npz",indices=ids,stats=stats,
                        edges=edges[ids],need=np.flatnonzero(need),lo=lo[ids],hi=hi[ids])
    st=np.array(stats); print("R634_MATERIAL_LAW",part,len(ids),st[:,:7].sum(axis=0).tolist(),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("rootdir",type=Path);p.add_argument("out",type=Path)
    p.add_argument("part",type=int);p.add_argument("count",type=int);p.add_argument("--angles",type=int,default=64)
    a=p.parse_args();run(a.rootdir,a.out,a.part,a.count,a.angles)
