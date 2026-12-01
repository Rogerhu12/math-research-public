"""One-sided directed test for an exact fixed circular Cauchy trace of a fitted waist."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

spec=importlib.util.spec_from_file_location('caps',Path(__file__).with_name('3f95_strong_waist_rich_revolution_gram.py'))
F=importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)
C,D,T=F.C,F.D,F.T


def bounds(x):
    return [float(np.min(x.l)),float(np.max(x.h))]


def test(reference,arc,subdivisions,cap,rho):
    coefficient=T.Coeff(reference,arc)
    C.exact_at(coefficient.arc)
    rows=[]
    wanted=C.rat(Q(1)/(rho*rho))
    for upper in (True,False):
        e,g,p4,_=D.flat(coefficient,upper)
        ep=D.diff(e);gp=D.diff(g);gpp=D.diff(gp)
        def values(v):
            E,G,Ev,Gv,Gvv=[D.value(p,v) for p in (e,g,ep,gp,gpp)]
            K=-Gvv/(2*G*E)+Gv.square()/(4*G.square()*E)+Gv*Ev/(4*G*E.square())
            W=F.S.powi(v,4)*D.value(p4,v)/(E*G)
            return E,G,Gv,K,W
        start=values(C.rat(cap))
        end=values(C.rat(Q(1)))
        pts=[cap+(1-cap)*i/subdivisions for i in range(subdivisions+1)]
        lowerE=lowerG=lowerGp=float('inf');upperK=-float('inf')
        for i in range(0,subdivisions,64):
            sub=list(zip(pts[i:i+64],pts[i+1:i+65]))
            E,G,Gv,K,W=values(F.S.rows([C.box(a,b) for a,b in sub]))
            lowerE=min(lowerE,bounds(E)[0]);lowerG=min(lowerG,bounds(G)[0])
            lowerGp=min(lowerGp,bounds(Gv)[0]);upperK=max(upperK,bounds(K)[1])
        E,G,Gv,K,W=end
        neg=lowerE>0 and lowerG>0 and lowerGp>0 and upperK<0 and start[-1].l>0
        endwall=bool(W.h<0)
        finitewall=bool(W.l>0 and ((K.square()*G)/W).l>wanted.h)
        rows.append(dict(upper=upper,cap_W=bounds(start[-1]),end_W=bounds(W),end_K=bounds(K),end_G=bounds(G),
            meridian_curvature_squared=bounds((K.square()*G)/W) if W.l>0 else None,
            E_lower=lowerE,G_lower=lowerG,Gv_lower=lowerGp,K_upper=upperK,
            forced_rotation_hyperbolic=bool(neg),uniform_tube_excluded_for_fixed_cauchy=bool(neg and (endwall or finitewall))))
    return dict(reference=coefficient.sha,archive=hashlib.sha256(Path(reference).read_bytes()).hexdigest(),
        source=F.sha(__file__),cap_parameter=str(cap),radius=str(rho),rows=rows)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('reference',type=Path);p.add_argument('--arc',type=int,default=32768)
    p.add_argument('--cells',type=int,default=512);p.add_argument('--tube',type=Q,default=Q(37,100))
    p.add_argument('--cap',type=Q,default=(Q(1069,1000)-Q(51,50))/Q(1,10))
    o=p.parse_args()
    print(json.dumps(test(o.reference,o.arc,o.cells,o.cap,o.tube),allow_nan=False),flush=True)
