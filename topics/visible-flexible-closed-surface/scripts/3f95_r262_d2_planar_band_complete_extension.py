"""Two directed witnesses for a complete extension of a centrally symmetric collar."""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
src=Path(__file__).with_name("3f95_r262_d2_planar_band_cover.py")
sp=importlib.util.spec_from_file_location("fixed_band",src)
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
G,I,Q,rat=F.G,F.I,F.Q,F.rat


def vectors(z): return [z[i] for i in range(3)]
def mids(z): return (z.l+z.h)/2


def directed_row(bank,order,rows):
    def angular(c,d):
        if d==2: c=-I(order[:,None]**2)*c
        return vectors(bank.eval(c,int(d==1)))
    p,v,vr=angular(rows[0],0),angular(rows[1],0),angular(rows[2],0)
    u,vu,uu=angular(rows[0],1),angular(rows[1],1),angular(rows[0],2)
    w=[-q for q in F.cross(v,u)]
    ar=F.dot(w,w).sqrt()
    if ar.l.min()<=0: raise ValueError("singular sampled area")
    n=[q/ar for q in w]
    E,H,G0=F.dot(v,v),F.dot(v,u),F.dot(u,u)
    L,M,N=F.dot(n,vr),F.dot(n,vu),F.dot(n,uu)
    # Both extremal generalized eigenvectors are only proposed by floating
    # linear algebra. Each literal material direction is then checked with
    # the interval numerator and the actual positive first form.
    def matrix(a,b,c):
        return np.stack((np.stack((mids(a),mids(b)),-1),
                         np.stack((mids(b),mids(c)),-1)),-2)
    mat=matrix(E,H,G0); B=matrix(L,M,N)
    chol=np.linalg.cholesky(mat)
    inv=np.linalg.inv(chol)
    _,U=np.linalg.eigh(inv@B@inv.swapaxes(-1,-2))
    D=inv.swapaxes(-1,-2)@U
    best=None
    for i in (0,1):
        a=I(D[:,0,i]);b=I(D[:,1,i])
        denom=a.square()*E+2*a*b*H+b.square()*G0
        if denom.l.min()<=0:raise ArithmeticError("nonpositive first form")
        y=(a.square()*L+2*a*b*M+b.square()*N)/denom
        lb=np.maximum(y.l,-y.h)
        j=int(np.argmax(lb))
        item=(float(lb[j]),j,[float(a.l[j]),float(b.l[j])])
        if best is None or item[0]>best[0]:best=item
    return p,n,v,best


def extension(p,n,v,k):
    p2=F.dot(p,p); r=p2.sqrt()
    pn=F.dot(p,n)
    direction=[I(k)*x-y for x,y in zip(p,n)]
    length=F.dot(direction,direction).sqrt()
    valid=((I(k)*pn).l>1)&((I(k)*p2-pn).l>0)
    score=(2+2*length).l.copy()
    score[~valid]=-np.inf
    j=int(np.argmax(score)); a=-F.dot(p,v)/(r*F.dot(v,v).sqrt())
    if a.l[j]<=0 or a.h[j]>=1: raise ValueError("outward meridian check failed")
    old=2*I(k)*r[j]+2*(1-(1-a[j].square()).sqrt())
    return dict(j=j,full_direction_lower=float(score[j]),meridian_lower=float(old.l),
                r=[float(r.l[j]),float(r.h[j])],meridian_cosine=[float(a.l[j]),float(a.h[j])],
                pos_normal_dot=[float(pn.l[j]),float(pn.h[j])],
                potential_direction=[float(direction[i].l[j]) for i in range(3)])


def main(o):
    h,knots,rows,mat=F.packet(o.packet,o.expected)
    K=h["n"]//2
    if o.angles<4*K or o.angles%4:raise ValueError("angle grid")
    bank=G.Nodes(o.angles,K)
    order=np.r_[0,np.arange(1,K+1),np.arange(1,K+1)]
    tests=[];best=(-1,None,None,None)
    for i in range(len(rows)-1,-1,-1):
        p,n,v,point=directed_row(bank,order,F.packed(rows[i],i==len(rows)-1))
        if point[0]>best[0]:best=(point[0],i,point[1],point[2])
        if i<=o.cuts:
            tests.append(dict(cut=i,v=str(knots[i]),k_lower=best[0],k_row=best[1],
                              k_angle=best[2],k_rayleigh=best[3],**extension(p,n,v,best[0])))
    tests.reverse()
    ans=dict(field=h["sha256"],source=G.digest(__file__),case=h["case"],
             angles=o.angles,claimed_domain="complete C2 extension that retains the marked position and tangent plane on the band",
             cuts=tests)
    o.out.write_text(json.dumps(ans)+"\n")
    print(json.dumps(ans),flush=True)
    if h["sha256"]=="bee1c044cb35078b57ba952377308f6a259f870e02d08288ad357f6e359ba8fa":
        if tests[0]["full_direction_lower"]<=10:raise ValueError("original R440 gate")


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("packet",type=Path);ap.add_argument("out",type=Path)
    ap.add_argument("--expected");ap.add_argument("--cuts",type=int,default=7)
    ap.add_argument("--angles",type=int,default=512);main(ap.parse_args())
