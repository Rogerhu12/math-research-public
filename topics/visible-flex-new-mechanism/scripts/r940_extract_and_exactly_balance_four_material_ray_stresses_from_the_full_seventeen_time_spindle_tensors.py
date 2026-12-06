"""Exact finite common-metric witnesses from balanced rank-one projectors on a two-dimensional material tangent space."""
from fractions import Fraction as Q
from itertools import combinations
import numpy as np
from scipy.linalg import eigh


def form(a):
    return (Q(float(a[0,0])),(Q(float(a[1,0]))+Q(float(a[0,1])))/2,Q(float(a[1,1])))


def psd(a):
    return a[0]>=0 and a[2]>=0 and a[0]*a[2]>=a[1]**2


def difference(a,s,b):
    return tuple(x-s*y for x,y in zip(a,b,strict=True))


def ray(v):
    x,y=map(int,np.rint((2**28)*np.asarray(v)/np.linalg.norm(v)))
    if x<0 or (x==0 and y<0):x,y=-x,-y
    from math import gcd
    g=gcd(x,y)
    return x//g,y//g


def coordinates(v):
    x,y=v;k=x*x+y*y
    return (Q(x*x-y*y,k),Q(2*x*y,k))


def value(q,v):
    x,y=v
    return (q[0]*x*x+2*q[1]*x*y+q[2]*y*y)/(x*x+y*y)


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def minus(a,b):
    return a[0]-b[0],a[1]-b[1]


def witness(matrices,g,error):
    A=np.array(matrices);R=(1+error)/(1-error);Y=(2*R/(1+R))*g
    forms=[form(a) for a in A]
    if any(not psd(q) or q[0]*q[2]==q[1]**2 for q in forms):raise ArithmeticError('Nonpositive original Gram tensor')
    possible=[]
    for i in range(len(A)):
        for j in range(i):
            e,v=eigh(A[i],A[j]);possible.extend([(e[-1],ray(v[:,-1])),(1/e[0],ray(v[:,0]))])
    single=[v for _,v in sorted(possible,reverse=True)[:8]]
    left=[];right=[]
    for bucket,family in [(left,Y-A),(right,R*A-Y)]:
        eig,V=np.linalg.eigh(family)
        for j in np.argsort(eig[:,0])[:9]:bucket.append(ray(V[j,:,0]))
        bucket.extend(single[:3])
        bucket[:]=list(dict.fromkeys(bucket))
    rays=set(left+right+single);coords={v:coordinates(v) for v in rays};low={};high={}
    for v in rays:
        vals=[(value(q,v),j) for j,q in enumerate(forms)]
        high[v]=max(vals);low[v]=min(vals)
    best=Q(0);record=None
    def save(a,b):
        nonlocal best,record
        numer=sum(c*high[v][0] for c,v in a);denom=sum(c*low[v][0] for c,v in b)
        if numer<=best*denom:return
        ca=tuple(sum(w*coords[v][k] for w,v in a) for k in (0,1))
        cb=tuple(sum(w*coords[v][k] for w,v in b) for k in (0,1))
        if ca!=cb or sum(w for w,v in a)!=1 or sum(w for w,v in b)!=1:raise ArithmeticError('Inexact balance of the two positive stresses')
        best=numer/denom
        record=dict(numerator=[dict(weight=str(w),direction=v,time_index=high[v][1]) for w,v in a],
                    denominator=[dict(weight=str(w),direction=v,time_index=low[v][1]) for w,v in b],
                    ratio=str(best),relative_lower=str((best-1)/(best+1)))
    for v in rays:save([(Q(1),v)],[(Q(1),v)])
    single_max=best
    for a,b in combinations(left,2):
        u=minus(coords[b],coords[a])
        for c,d in combinations(right,2):
            v=minus(coords[d],coords[c]);span=det(u,v)
            if not span:continue
            delta=minus(coords[c],coords[a])
            s=det(delta,v)/span;t=det(delta,u)/span
            if 0<s<1 and 0<t<1:save([(1-s,a),(s,b)],[(1-t,c),(t,d)])
    return dict(**record,relative_lower_display=float((best-1)/(best+1)),single_selected_ray_ratio=str(single_max))


def certificate(g,count=3):
    A=g['all_material_tensors'];center=g['metric'];errors=g['actual_error']
    high=Q(float(np.max(errors)))+Q(1,10**11)
    total=0
    for x,row in zip(center,A,strict=True):
        q=form(x)
        if not psd(q) or q[0]*q[2]==q[1]**2:raise ArithmeticError('Invalid proposed center')
        for a in row:
            f=form(a)
            increment=Q(1,10**11)
            while not psd(difference(f,1-high,q)) or not psd(difference(tuple((1+high)*z for z in q),1,f)):
                high+=increment;increment*=2
                if high>=1:raise ArithmeticError('Could not obtain a meaningful exact upper bound from this center')
            total+=1
    ids=np.argsort(errors)[-count:][::-1]
    lower=[]
    for i in ids:
        row=witness(A[i],center[i],float(errors[i]))
        lower.append(dict(material_index=int(i),x=float(g['x'][i]),u=float(g['u'][i]),**row))
    return dict(points=len(center),time_tensors=total,upper=str(high),upper_display=float(high),witnesses=lower,
                best_finite_lower_display=max(v['relative_lower_display'] for v in lower))
