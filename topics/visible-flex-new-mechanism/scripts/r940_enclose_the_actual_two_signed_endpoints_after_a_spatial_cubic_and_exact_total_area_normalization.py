"""Directed terminal and initial prices for a compact cubic before exact equiareal rescaling."""
from fractions import Fraction
from flint import arb
import numpy as np
from signed_directed_quaternion_support import quadratic
from area_normalized_centered_physical_world_fields import rational

DEN=2**27
N=9

def slope(C):
    a=np.pad(np.asarray(C,dtype=np.int64).reshape(N,N,N,3),((1,1),(1,1),(1,1),(0,0)))
    return sum(int(abs(np.diff(a,axis=k)).sum(axis=-1).max())*2 for k in range(3))

def kernel(x):
    if x>2 or x< -2:return arb(0)
    positive=lambda x:(x+abs(x))/2
    return sum((w*positive(x+j)**3 for j,w in zip((2,1,0,-1,-2),(1,-4,6,-4,1))),arb(0))/6

def points(X,c):
    out=[]
    for p in X:
        basis=[[kernel(2*p[k]+4-j) for j in range(N)] for k in range(3)]
        z=np.asarray(p,object).copy()
        for i in range(N):
            if not basis[0][i]:continue
            for j in range(N):
                if not basis[1][j]:continue
                w=basis[0][i]*basis[1][j]
                for k in range(N):
                    if not basis[2][k] or not np.any(c[i,j,k]):continue
                    v=w*basis[2][k]/DEN
                    for l in range(3):z[l]+=v*int(c[i,j,k,l])
        out.append(z)
    return np.asarray(out,object)

def enclose(d,bank,C,controls):
    max_slope=max(slope(v) for v in controls)
    if max_slope>=DEN:return {'valid':False}
    base=d.endpoint;ep=d.W.ep
    # The physical rational basis and its newly selected centered field use one verified DEN.
    from recenter_and_normalize_the_complete_actual_bounded_quarter_world import DEN as BDEN
    loss=bank.lipschitz_numerator(C)
    dy=lambda z:np.array([arb(int(a))/BDEN for a in z.ravel()],object).reshape(z.shape)
    old,cur=([dy(f[j]) for j in (0,-1)] for f in (d.coeff,C))
    l0,l1=[arb(int(loss[j]))/BDEN for j in (0,-1)]
    v0,v=[arb(slope(controls[i]))/DEN for i in (0,-1)]
    if max(loss)>=BDEN or not v<1 or not v0<1:return {'valid':False}
    cap=base['raw_cap']+sum(((z@z).sqrt() for z in old[0]),arb(0))+sum(((z@z).sqrt() for z in cur[0]),arb(0))
    displacement0=arb(int(abs(controls[0]).reshape(-1,3).sum(axis=-1).max()))/DEN
    cap+=2*displacement0
    ratio=(d.areas[0]/d.areas[1]).sqrt()
    lo=(ratio*(1-l0)*(1-v0)/((1+l1)*(1+v))).lower()
    hi=(ratio*(1+l0)*(1+v0)/((1-l1)*(1-v))).upper()
    raw=lambda z,j:bank.points(d.old.points(z,old[j]),cur[j])
    X0=points(raw(base['marks'][0],0),controls[0]) if np.any(controls[0]) else raw(base['marks'][0],0)
    X1=points(raw(base['marks'][1],1),controls[-1])
    signs=[]
    for sign,rec in zip((1,-1),ep['signed']):
        ix=[base['labels'].index(int(i)) for i in rec['labels']]
        a,b,c=quadratic(X0[ix].tolist(),X1[ix].tolist(),dict(labels=list(range(len(ix))),weights=rec['weights'],sign=sign))
        if not b>0:return {'valid':False}
        if c/b<lo:square=a+b*lo**2-2*c*lo
        elif c/b>hi:square=a+b*hi**2-2*c*hi
        else:square=a-c*c/b
        signs.append((square.sqrt()/cap).lower() if square>0 else arb(0))
    T=points(raw(base['chord'],1),controls[-1]);z=T[0]-T[1]
    im=(rational(d.sref)/((1+l0)*(1+v0))*(lo*(z@z).sqrt()-cap)/2).lower()
    D=(rational(d.sref)*cap/((1-l0)*(1-v0))).upper()
    return dict(valid=bool(min(signs)>arb(3)/10 and im>0),D=str(D),signed=list(map(str,signs)),image=str(im),
                area_scale_ratio=[str(lo),str(hi)],world_Lipschitz_numerator=max_slope,denominator=DEN)
