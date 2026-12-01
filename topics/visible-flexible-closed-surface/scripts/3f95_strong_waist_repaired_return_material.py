"""Transport the actual three-label material witness through a literal nonuniform repair."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
from importlib import import_module
from pathlib import Path
import json
import numpy as np

A=import_module('3f95_strong_waist_exact_foot_equator_material')


def midpoint(pts,c):
    t=[F(0)]*5+[F(float(x)) for x in pts]+[F(float(pts[-1]))]*5
    u=F(float(pts[-1]))/2
    i=max(j for j,q in enumerate(t) if q<=u)
    Q=np.zeros((6,*c.shape[1:]),dtype=object)
    for j in range(6):
        idx=i-5+j-3
        if 0<=idx<len(c):
            Q[j]=np.vectorize(lambda z:F(float(z)),otypes=[object])(c[idx])
    for r in range(1,6):
        for j in range(5,r-1,-1):
            idx=i-5+j
            a=(u-t[idx])/(t[idx+6-r]-t[idx])
            Q[j]=(1-a)*Q[j-1]+a*Q[j]
    return Q[5]


def run(base,files,control):
    old=A.compute(base,files)
    with np.load(control,allow_pickle=False) as z:
        if (str(z['source'])!='1d5f2ac20cdb332e201e949618bc405b370a949c4a1dbc71ad9895c14bc97ca3'
            or str(z['g'])!=A.G or str(z['parent'])!=old['physical']):
            raise ValueError('wrong physical continuation')
        p=z['points'];cols=z['c'];m=int(z['modes'])
        if not (np.all(np.diff(p)>0) and p[0]==0 and len(p)==39 and len(cols)==6 and m==8):
            raise ValueError('different spatial or temporal basis')
        c=cols.reshape(len(cols),len(p)-2,2*m+1,3)
        mid=[midpoint(p,x) for x in (c[0],c[-1])]
    # The two endpoint body-frame angles are pi/3 times integers; the
    # ambient rotations do not change the maximum displacement norm.
    B=A.W.Box;q=A.W.sqrtbox(B(3))*F(1,2)
    co=[B(x)*F(1,2) for x in (2,1,-1,-2,-1,1)]
    si=[B(0),q,q,B(0),-q,-q]
    budgets=[]
    for y in mid:
        lengths=[]
        for j in range(6):
            w=[B(1)]+[co[k*j%6] for k in range(1,m+1)]+[si[k*j%6] for k in range(1,m+1)]
            v=[sum(a*b for a,b in zip(w,y[:,d],strict=True)) for d in range(3)]
            def square(x):
                lo=0 if x.l<=0<=x.h else min(x.l*x.l,x.h*x.h)
                return B(lo,max(x.l*x.l,x.h*x.h))
            lengths.append(A.W.sqrtbox(sum(square(x) for x in v)).h)
        budgets.append(max(lengths))
    lower=F(old['proper_and_improper_lower'])-sum(budgets)
    return dict(archive=sha256(control.read_bytes()).hexdigest(),target=A.G,base=old['physical'],
                endpoint_movement_upper=[str(v) for v in budgets],all_isometry_material_lower=str(lower),
                lower_decimal=float(lower)-1.e-14)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('base','prior1','prior2','field'):p.add_argument(k,type=Path)
    v=p.parse_args();print(json.dumps(run(v.base,[v.prior1,v.prior2],v.field)),flush=True)
