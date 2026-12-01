"""Directed original radial metric curvature and actual end forms at one curved-waist point."""
import argparse
from fractions import Fraction as Q
import importlib.util
import json
from pathlib import Path
import numpy as np

sp=importlib.util.spec_from_file_location('complete_gram',Path(__file__).with_name('3f95_strong_waist_rich_revolution_gram.py'))
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
C,S,T,I=F.C,F.S,F.T,F.I


def jets(ph,cor,cn,sn):
    r,rv,rvv,z,zv,zvv,B,Bv,Bvv,Cz,Cv,Cvv=ph
    ep=C.rat(S.eps)
    vec=((rv-3*ep*Bv*cn,ep*Bv*sn,zv+ep*Cv*cn),
         (8*ep*B*sn,r,-3*ep*Cz*sn),
         (rvv-3*ep*Bvv*cn,ep*Bvv*sn,zvv+ep*Cvv*cn),
         (8*ep*Bv*sn,rv,-3*ep*Cv*sn),
         (24*ep*B*cn-r,8*ep*B*sn,-9*ep*Cz*cn))
    return [[a+b for a,b in zip(g,h,strict=True)] for g,h in zip(vec,cor[1:],strict=True)]


def interval(x):
    return [float(np.min(x.l)),float(np.max(x.h))]


def main():
    p=argparse.ArgumentParser()
    for k in ('native','reference','overlay'):p.add_argument(k,type=Path)
    p.add_argument('--out',type=Path);p.add_argument('--radial',type=Q,default=Q(1,40))
    p.add_argument('--angle-index',type=int,default=3);p.add_argument('--denominator',type=int,default=84)
    o=p.parse_args();n=o.denominator
    if n%6:raise ValueError('phase pi/3 must be an exact lattice step')
    f=F.Family(o.native,o.reference,o.overlay,8192);bound=S.F.Bound();v=o.radial
    if not 0<v<1 or v==S.d:raise ValueError('use an open material meridian cell')
    rows=[];sub=[(v,v)]
    for upper in (True,False):
        ph=C.parts(bound,sub,upper,False,v<S.d)
        # E and G, both their first derivatives, and G'' come from exact
        # angular quadrature on products of target Fourier polynomials.
        nr=2*max(4,len(f.ref.ks))+5
        tr=C.table(nr,f.ref.ks)
        r=T.jets(f.ref.params(sub,ph,upper,False),tr)
        V,U,A,M,D=jets(ph,r,C.trig(nr,3,True),C.trig(nr,3,False))
        E=C.mean(S.norm2(V));G=C.mean(S.norm2(U))
        Ev=2*C.mean(S.dot(V,A));Gv=2*C.mean(S.dot(U,M))
        Gvv=2*C.mean(S.norm2(M)-S.dot(A,D))
        K=(Ev*Gv/E+Gv.square()/G-2*Gvv)/(4*E*G)
        # The determinant of II in an exact isometry has the sign of K.
        # Use original chart X_x cross X_u at both ends of the same material point.
        b=f.jet(sub,ph,upper,False,C.table(n,f.orig.ks),C.table(n,f.corr.ks))
        V,U,A,M,D=jets(ph,b,C.trig(n,3,True),C.trig(n,3,False))
        N=S.cross(V,U);length=S.norm2(N).sqrt();N=[(-1 if upper else 1)*k/length for k in N]
        w=S.dot(N,D)/G
        l=S.dot(N,A)/E
        mix=(-1 if upper else 1)*S.dot(N,M)/(E*G).sqrt()
        ix=[o.angle_index%n,(o.angle_index-n//6)%n]
        test=[interval(w[:,i]) for i in ix]
        rows.append(dict(chart=0 if upper else 5,x=str(1-v if upper else v),target_K=interval(K),
                    latitude_II=test,radial_II=[interval(l[:,i]) for i in ix],
                    mixed_II=[interval(mix[:,i]) for i in ix],
                    opposing_latitude=K.l.min()>0 and (test[0][1]<0<test[1][0] or test[1][1]<0<test[0][0])))
    out=dict(native=F.sha(o.native),reference_archive=F.sha(o.reference),metric=f.ref.sha,
             archive=F.sha(o.overlay),coefficient=f.corr.sha,base=f.amp,angle_pi=str(Q(2*o.angle_index,n)),rows=rows)
    print(json.dumps(out),flush=True)
    if o.out:o.out.write_text(json.dumps(out)+'\n')


if __name__=='__main__':main()
