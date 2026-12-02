"""Full-angle directed second-form bounds at an original R436 curved latitude."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib
import json
from pathlib import Path

import numpy as np

P=importlib.import_module('2026-12-02-2f975-fixed-directed-flat-ring')
R=P.R;F=R.F;C,T,S,I=R.C,R.T,R.S,R.I


class Local(P.LocalSpans):
    def __getitem__(self,j):
        # The reference polynomial extractor requests bez[-1] on the upper side.
        return super().__getitem__(j+self.n if j<0 else j)


def jets(ph,cor,cn,sn):
    r,rv,rvv,z,zv,zvv,B,Bv,Bvv,Cz,Cv,Cvv=ph
    ep=C.rat(S.eps)
    vals=((rv-3*ep*Bv*cn,ep*Bv*sn,zv+ep*Cv*cn),(8*ep*B*sn,r,-3*ep*Cz*sn),
          (rvv-3*ep*Bvv*cn,ep*Bvv*sn,zvv+ep*Cvv*cn),
          (8*ep*Bv*sn,rv,-3*ep*Cv*sn),(24*ep*B*cn-r,8*ep*B*sn,-9*ep*Cz*cn))
    return [tuple(a+b for a,b in zip(g,h,strict=True)) for g,h in zip(vals,cor[1:],strict=True)]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('native','reference','overlay','out'):p.add_argument(k,type=Path)
    p.add_argument('--arc',type=int,default=8192);p.add_argument('--n',type=int,default=12288)
    p.add_argument('--v',type=Q,default=Q(1,40))
    a=p.parse_args()
    if not 0<a.v<1 or a.v==S.d or a.n%6:raise ValueError('ring or sector count')
    for path in (a.native,a.reference,a.overlay):R.threefold(path)
    ar=T.Arc(a.arc)
    orig=T.Coeff
    try:
        T.Coeff=lambda path,count:Local(path,ar)
        f=F.Family(a.native,a.reference,a.overlay,a.arc)
    finally:T.Coeff=orig
    if f.ref.sha!='53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d':raise ValueError('fixed 53d')
    sub=[(a.v,a.v)];root=S.F.Bound()
    tb=R.table(a.n,f.orig.ks);tc=R.table(a.n,f.corr.ks)
    degree=max(4,len(f.orig.ks),len(f.corr.ks))
    result=[]
    for upper in (False,True):
        ph=C.parts(root,sub,upper,False,a.v<S.d)
        nr=384;tr=R.table(nr,f.ref.ks)
        rho=T.jets(f.ref.params(sub,ph,upper,False),tr)
        V,U,A,M,D=jets(ph,rho,R.trig(nr,3,True),R.trig(nr,3,False))
        E=R.even_mean(S.norm2(V));G=R.even_mean(S.norm2(U))
        Ev=2*R.even_mean(S.dot(V,A));Gv=2*R.even_mean(S.dot(U,M))
        Gvv=2*R.even_mean(S.norm2(M)-S.dot(A,D))
        K=(Ev*Gv/E+Gv.square()/G-2*Gvv)/(4*E*G)
        cor=f.jet(sub,ph,upper,False,tb,tc)
        V,U,A,M,D=jets(ph,cor,R.trig(a.n,3,True),R.trig(a.n,3,False))
        # Orientation is taken as -cross(X_x,X_u) in both physical chart grids.
        N=tuple((1 if upper else -1)*z for z in S.cross(V,U))
        l,b,h=(S.dot(N,z) for z in (A,M,D));det=l*h-b.square()
        row=dict(chart=0 if upper else 5,K=P.bound(K),L=P.angular_range(l,3*degree,a.n),
                 H=P.angular_range(h,3*degree,a.n),det=P.angular_range(det,6*degree,a.n))
        result.append(row)
    out=dict(native=f.orig.sha,reference=f.ref.sha,overlay=f.corr.sha,archive=F.sha(a.overlay),
             v=str(a.v),full_angles=a.n,arc=a.arc,records=result)
    a.out.write_text(json.dumps(out));print(json.dumps(out),flush=True)

if __name__=='__main__':main()
