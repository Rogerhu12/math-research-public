"""Exact partial-packet Rayleigh witness for a literal marked eight-packet field."""
import argparse,inspect,json,importlib.util
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
def module(n):
    sp=importlib.util.spec_from_file_location(n,HERE/(n+'.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
A=module('3f95_strong_packet_successor_point');C=module('3f95_strong_eight_child_correlated_gram')
I=A.I;Z=A.Z;ONE=A.ONE
def native():
    if C.J.filehash(A.__file__)!='15c0a277334581a45725992c50f511cd572387b4dc9171c5ef720ef41490e5e9':raise ValueError('point core source')
    h=inspect.getsource(A.native)
    for s,t in [('a,ap,app=P.get_a(x);sqrt3=I(3).sqrt()','a,ap,app=S.jets((x-Q(".108"))/S.L)[:3]'),
                ('cos=[ct,(-ct-sqrt3*st)/2,(-ct+sqrt3*st)/2]','cos=[ct*I(r.l,r.h)-st*I(i.l,i.h) for r,i in S.phases()]'),
                ('n=[I(3)-sum','n=[I(4)-sum'),('[(2,-1),(1,-1),(0,-1)]','[(3,-1),(2,-1),(1,-1),(0,-1)]')]:
        if h.count(s)!=1:raise ValueError('unexpected source')
        h=h.replace(s,t)
    n=dict(vars(A),S=C.S);exec(compile(h,str(__file__),'exec'),n);return n['native']
def proof(o):
    x,y,ct,st=o.x,o.y,o.cos,o.sin
    if not (Q('.108')<x<Q('.374') and abs(y)<Q('.04') and ct**2+st**2==1):raise ValueError('invalid witness')
    hs,_=C.inputs(o.files);fn=native();m,q=A.P.moments(16);ps=A.C.pieces();g=[Z]*3
    v=I(Q(1,2))
    for j in range(4):v=((1+v)/2).sqrt()
    w=(ONE-v**2).sqrt();co,si=ONE,Z
    for j in range(48):
        V,U=fn(x,y,co,si,m,q,ps);g=[a+b/48 for a,b in zip(g,A.fp(V,U))]
        co,si=co*v-si*w,si*v+co*w
    co,si=I(ct),I(st);V,U=fn(x,y,co,si,m,q,ps)
    for path in o.files:
        with np.load(path,allow_pickle=False) as z:dv,du=A.correction(z,x,y,co,si)
        V=[a+b for a,b in zip(V,dv)];U=[a+b for a,b in zip(U,du)]
    r=[a-b for a,b in zip(A.fp(V,U),g)]
    best=0;ray=None
    for i in range(-250,251):
        t=Q(i,250)
        for k,l in ((0,2),(2,0)):
            v=(r[k]+2*t*r[1]+t*t*r[l])/(g[k]+2*t*g[1]+t*t*g[l])
            b=max(v.l,-v.h)
            if b>best:best=b;ray=[k,str(t)]
    return dict(fields=hs,x=str(x),y=str(y),phase=[str(ct),str(st)],ray=ray,lower=best,unit=A.P.D,approx=best/A.P.D)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',nargs='+',type=Path);p.add_argument('--x',type=Q,default=Q('.2928944'));p.add_argument('--y',type=Q,default=Q('.0160773'));p.add_argument('--cos',type=Q,default=Q(5,13));p.add_argument('--sin',type=Q,default=Q(12,13));print(json.dumps(proof(p.parse_args())))
