"""Bound the exact metric collar needed when an orthonormal meridian frame starts at R433."""
import argparse
import importlib.util
import json
from fractions import Fraction
from pathlib import Path

import numpy as np

spec=importlib.util.spec_from_file_location("native_gram",Path(__file__).with_name("3f95_short_waist_native_complement_gram.py"))
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C)
A,I,rat=C.A,C.I,C.rat


def calculate(path,n):
    if A.digest(path)!=C.FRONT or n<2 or n%2:raise ValueError("R433 identity or angular lattice")
    with np.load(path,allow_pickle=False) as arch:
        cut=Fraction(float(arch["v"][0]))
        coeff=arch["coef"][0]
    k=coeff.shape[1]-1
    norming=1-(A.N.M.E.PI*(2*k)/n).square()/2
    if norming.l<=.5:raise ValueError("angular lattice")
    bank=A.Nodes(n,k)
    def jet(a,b):
        z=A.pack(coeff[a])
        if b==2:z=z*I(-(np.r_[0,np.arange(1,k+1),np.arange(1,k+1)]**2)[:,None])
        return bank.eval(z,b%2)
    V,U,P,B,D,T,W=[jet(a,b) for a,b in [(1,0),(0,1),(2,0),(1,1),(0,2),(2,1),(1,2)]]
    root=C.S.F.Bound();e,g,et,gt=C.metric(root,5,cut,cut);alpha=e.sqrt();f=g.sqrt()
    dot=A.dot
    E,F,G=dot(V,V),dot(V,U),dot(U,U)
    Eu,Et,Gu,Gt=2*dot(B,V),2*dot(P,V),2*dot(D,U),2*dot(B,U)
    Etu,Euu=2*(dot(B,P)+dot(V,T)),2*(dot(B,B)+dot(V,W))
    Fu,Ft,Ftu=dot(B,U)+dot(V,D),dot(P,U)+dot(V,B),dot(T,U)+dot(P,D)+dot(B,B)+dot(V,W)
    def absolute(x):return I(max(abs(float(np.min(x.l))),abs(float(np.max(x.h)))))
    def bound(x):
        return I(0.,float((absolute(x)/norming).h))
    def pos(x):return I(float(x.l),float(x.h))
    E0,G0,mix=bound(E-e),bound(G-g),bound(F)
    aa=pos(e+I(-float(E0.h),float(E0.h))).sqrt()
    gg=g+I(-float(G0.h),float(G0.h))
    b=(gg-(mix/aa).square()).sqrt()
    ab=aa*b
    u1,u2,etmax=bound(Eu),bound(Euu),bound(Et)
    a_u=u1/(2*aa)
    t=mix/aa;t_u=bound(Fu)/aa+t*a_u/aa
    eu=bound(dot(B,B)).sqrt()/aa
    ed_u=(bound(dot(D,D)).sqrt()+t_u+t*eu)/b
    bru=(bound(Gu)+2*t*t_u)/(2*b)
    d1=E0/(alpha*(aa+alpha));d1u=d1*eu+a_u/alpha
    a1=bound(Et-et/e*E)/(2*aa*e)
    a1u=bound(Etu-et/e*Eu)/(2*aa*e)+a1*a_u/aa
    w=bound(2*Ft-Eu)+(mix/aa.square())*etmax
    a2=w/(2*e*b)
    wu=bound(2*Ftu-Euu)+bound(Fu)*etmax/aa.square()+mix*bound(Etu)/aa.square()+mix*etmax*u1/aa.square().square()
    a2u=wu/(2*e*b)+a2*bru/b
    d2=(a1.square()+a2.square()).sqrt();d2u=a1u+a2u+a1*eu+a2*ed_u
    H=(t.square()+((G0+t.square())/(b+f)).square()).sqrt()
    detdiff=g*E0+e*G0+E0*G0+mix.square()
    fprime=(gt/(2*f*alpha))
    D0=(bound(Gt-gt)+mix*u1/aa.square())/(2*ab)+absolute(fprime)*detdiff/(ab*(ab+alpha*f))
    dist=rat(Fraction(1,50))
    # Bernstein hulls for a/ell, b/ell^2 and their first derivatives.
    ds=2*d1+dist*d2/4
    du=(rat(Fraction(2,5))*dist*d1u+dist.square()*d2u/20)/rat(Fraction(28,25))
    increment=(ds.square()+du.square()).sqrt()
    comp=dict(frame_H0=H,frame_D0=D0,radial_first_gap=d1,radial_second_gap=d2,
              du_first_gap=d1u,du_second_gap=d2u,normalized_collar_jacobian=increment)
    return dict(front=C.FRONT,source=A.digest(__file__),cut=str(cut),degree=k,angles=n,collar_arclength="1/50",
                bounds={k:float(v.h) for k,v in comp.items()})

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("front",type=Path);p.add_argument("out",type=Path)
    p.add_argument("--angles",type=int,default=2304)
    o=p.parse_args();r=calculate(o.front,o.angles);o.out.write_text(json.dumps(r)+"\n");print(json.dumps(r))
