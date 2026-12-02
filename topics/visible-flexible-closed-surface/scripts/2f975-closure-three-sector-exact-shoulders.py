"""Pay both stationary-in-world exact rotational shoulders after the genuine sector bend."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np


def load(n):
    p=Path(__file__).with_name(n+'.py');s=importlib.util.spec_from_file_location(n,p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


U=load('3f95_strong_waist_rich_revolution_tube');M=load('2f975-closure-three-sector-static')
F,C,T,S,I,D=U.F,U.C,U.T,U.S,U.I,U.D
M.S=S;M.I=I;M.F=C.rat;M.zero=I(0);M.one=I(1)
single=M.distortion
def two(r,d,flat):
    # A sum of the three horizontal sector projections is zero. At most two
    # can exceed the positive threshold, even where the other two overlap.
    return [2*v for v in single(r,d,flat)]
M.distortion=two


def main(o):
    imports=[F.sha(p) for p in (o.native,o.reference,o.overlay)]
    expected=['257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f',
              '275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5',
              'f584457a436ac46902203ac8d4cb2cfdb31f4158ac65a3d151204296a3e897b6']
    if imports!=expected:raise ValueError('foreign parent')
    from functools import lru_cache
    T.Arc=lru_cache(maxsize=1)(T.Arc)
    f=F.Family(o.native,o.reference,o.overlay,o.arc)
    if f.v>=Q(1,2):raise ArithmeticError('unexpected cut')
    edges=[f.v*i/o.rad for i in range(o.rad+1)]
    v=S.rows([C.box(l,h) for l,h in zip(edges,edges[1:])])
    z=C.rat(S.c*S.fz)+I(0,float((C.rat(f.v)*C.rat(f.v)*C.rat(f.v)/30).h))
    if (z-C.rat(S.c*S.fz)).h>.079:raise ValueError('height gate')
    out=[]
    for side in [True,False]:
        e,g,p,_=D.flat(f.ref,side);E,G,P=[D.value(k,v) for k in (e,g,p)]
        r=G.sqrt();r1=D.value(D.diff(g),v)/(2*r)
        r2=D.value(D.diff(D.diff(g)),v)/(2*r)-r1.square()/r
        h=(P/G).sqrt()
        if np.max(h.h)>.1 or np.max(r.h)>1.099 or np.min(r.l)<1.:raise ValueError('exact radius, height or primitive bound')
        z1=v.square()*h;z2=2*v*h+v.square()*(D.value(D.diff(p),v)-P*D.value(D.diff(g),v)/G)/(2*G*h)
        n0=-z1/E.sqrt();nz=r1/E.sqrt();km=(n0*r2+nz*z2)/E;ka=-n0/r
        k=I(np.zeros_like(km.h),np.maximum(M.ab(km).h,M.ab(ka).h));support=(r-C.rat(S.axis))*n0+z*nz
        out.append(M.evaluate(r,z,k,support,I(0),True))
    result=dict(physical='e6e2a96d50810408540daacbd823e58d59bb289fd8682ae74e873e4a4b8610a5',metric='89388d37bd663644a222282a698f848093db547cdf58abd48bba89fe4a33f178',inputs=imports,radius='.36976',cut=str(f.v),rad=o.rad,arc=o.arc,upper_lower=out,source=F.sha(__file__),static_source=F.sha(M.__file__))
    result['passed']=all(v[0]<1/.36976-1e-9 and v[1]>.369760001 and v[2]<2 and v[3]>.369760001 for v in out)
    print(json.dumps(result),flush=True);o.out.write_text(json.dumps(result))
    if not result['passed']:raise ArithmeticError('shoulder needs refinement')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('native','reference','overlay','out'):p.add_argument(n,type=Path)
    p.add_argument('--rad',type=int,default=1024);p.add_argument('--arc',type=int,default=4096);main(p.parse_args())
