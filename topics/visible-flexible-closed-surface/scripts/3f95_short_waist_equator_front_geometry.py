"""Directed curvature, cylindrical support and seam of the physical R433 annulus."""
import argparse
import hashlib,importlib.util,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
spec=importlib.util.spec_from_file_location("gram",Path(__file__).with_name("3f95_short_waist_equator_front_gram_cover.py"))
G=importlib.util.module_from_spec(spec);spec.loader.exec_module(G)
I,rat,S=G.I,G.rat,G.S


class Cells:
    def __init__(self,n,k):
        self.nodes=G.Nodes(n,k)
        self.maxstep=G.N.M.E.PI/n
        self.order=np.r_[0,np.arange(1,k+1),np.arange(1,k+1)]
        self.k=k

    def eval(self,q,j):
        k=self.k
        z=q
        if j==2:
            z=I(-self.order[:,None]**2)*q
        at=self.nodes.eval(z,1 if j==1 else 0)
        # Every parameter angle is within pi/n of its closest certified
        # angular node. The absolute coefficient sum bounds the next derivative.
        a=np.maximum(abs(q.l),abs(q.h))
        loss=np.nextafter((self.order**(j+1))@a*(1+8*len(a)*2**-52)+1e-300,np.inf)
        pad=(self.maxstep*I(loss)).h[:,None]
        return I(np.nextafter(at.l-pad,-np.inf),np.nextafter(at.h+pad,np.inf))


def main(o):
    with np.load(o.front,allow_pickle=False) as f:
        c=f['coef'].copy();v=list(map(Q,f['v']))
    if G.digest(o.front)!=o.expected:raise ValueError("wrong physical front")
    ep=c[-1]
    if (np.any(ep[0,:,2]) or np.any(ep[1,:,:2]) or np.any(ep[1,1:,2]) or np.any(ep[2,1:,2])
        or ep[1,0,2].imag or ep[2,0,2].imag):raise ValueError("end plane/tangent data")
    # The true R395 signed seam coordinate is proportional to (v-1)(2-d+v-1).
    # Adjust only the zero mode of Z_vv at the seam. Its exact rational value
    # makes Z_ss=0 on both sides while keeping the plane and the true derivatives.
    old=Q(ep[2,0,2].real);fixed=Q(ep[1,0,2].real)*Q(400,391)
    delta=fixed-old
    h=v[-1]-v[-2]
    gchange=5*abs(delta)*h/2
    # Last panel has e >= (5/4)^2(2v-d)^2 > 1 from the original z derivative.
    assert v[-2]>Q(99,100) and gchange<Q(1,10**15)
    bank=Cells(o.angles,c.shape[2]-1)
    best=[np.inf,np.inf,0.,np.inf,0.]
    bad=[];tests=0;mass=Q()
    for i,(a,b) in enumerate(zip(v,v[1:])):
        if i<o.first or i>=o.last:continue
        l,r=G.pack(c[i]),G.pack(c[i+1])
        if i==len(v)-2:
            r=I(r.l.copy(),r.h.copy())
            # Include both the literal archive and the exactly clamped counterpart.
            r.l[2,0,2]=min(r.l[2,0,2],rat(fixed).l)
            r.h[2,0,2]=max(r.h[2,0,2],rat(fixed).h)
        p=G.hermite(a,b,l,r);scale=rat(b-a)
        v1=[(j+1)*z/scale for j,z in enumerate(p[1:])]
        a2=[(j+1)*z/scale for j,z in enumerate(v1[1:])]
        tables=[[bank.eval(z,j) for z in row] for row,j in ((p,0),(v1,0),(p,1),(a2,0),(v1,1),(p,2))]
        for k in range(o.split):
            t=S.box(Q(k,o.split),Q(k+1,o.split));mass+=(b-a)/o.split
            jets=[G.at(row,t) for row in tables]
            x=[[p[j] for j in range(3)] for p in jets]
            m,sp,off,rho=G.T.features(x,-1)
            norm=float(np.max(S.norm2(x[0]).h))
            if not np.all(np.isfinite([m,sp,off,rho,norm])):raise ArithmeticError("nonfinite")
            tests+=1
            if m<=0 or sp<=.37 or off>=1:bad.append([i,k,m,sp,off])
            best=[min(best[0],m),min(best[1],sp),max(best[2],off),min(best[3],rho),max(best[4],norm)]
    out=dict(source=G.digest(__file__),gram=G.digest(G.__file__),field=G.digest(o.front),
             area_width=str(mass),first=o.first,last=min(o.last,len(v)-1),tests=tests,angles=o.angles,split=o.split,
             extrema=best,unresolved=bad,clamped_Zvv_delta=str(delta),normalized_speed_change_upper=str(gchange))
    o.out.write_text(json.dumps(out)+'\n');print(json.dumps({**out,'unresolved':len(bad)}),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('front',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--expected',required=True);p.add_argument('--angles',type=int,default=1536)
    p.add_argument('--split',type=int,default=8);p.add_argument('--first',type=int,default=0)
    p.add_argument('--last',type=int,default=2**20);main(p.parse_args())

