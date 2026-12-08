"""An exact time envelope for true area on every patch of the fixed registered torus."""
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np

import r940_make_one_exact_periodic_biquintic_torus_movie_and_price_its_entire_initial_diameter_two_terminal_witnesses_and_focal_obstructions as obj
import r940_enclose_the_gauss_nodes_weights_and_bernstein_factors_for_a_rational_surface_area_norm as quad

UNIT=2**40


def evaluate(A,B,C):
    return np.einsum('ui,pijd,vj->puvd',B,A,C,optimize=True)


def gc(P):
    a=5*np.diff(P,axis=1);b=5*np.diff(P,axis=2)
    if max(abs(a).max(),abs(b).max())>=2**53:raise ArithmeticError('integer tangent coefficient too large')
    scale=np.maximum(abs(a).max(axis=(1,2,3)),abs(b).max(axis=(1,2,3))).astype(float)/obj.D
    return a.astype(float)/obj.D,b.astype(float)/obj.D,scale*(1.+2**-48)


def bern(n,x):
    return np.array([[math.comb(n,i)*u**i*(1-u)**(n-i) for i in range(n+1)] for u in x])


def values(pair,B):
    return evaluate(pair[0],B[4],B[5]),evaluate(pair[1],B[5],B[4])


def areas(X,Y):
    a,b=X;c,d=Y
    vals=[np.linalg.norm(np.cross(a,b),axis=-1),
          np.linalg.norm(np.cross(.5*(a+c),.5*(b+d)),axis=-1),
          np.linalg.norm(np.cross(c,d),axis=-1)]
    return np.stack([vals[0],2*vals[1]-.5*(vals[0]+vals[2]),vals[2]],axis=-1)


def sq(a,b):return np.sum(a*b,axis=-1)


def row(P,N,B,G,weights,inter):
    p=gc(P);q=gc(N)
    r=areas(values(p,B),values(q,B))
    A=np.rint(UNIT*evaluate(r,inter,inter)).astype(np.int64)
    if abs(A).max()>=2**45:raise ArithmeticError('check integer summation range')
    bot=A.min(axis=(1,2,3)).astype(float)/UNIT
    if bot.min()<=0:raise ArithmeticError('trial density lacks a positive Bernstein envelope')
    ma=abs(A).max(axis=(1,2,3)).astype(float)/UNIT
    approx=evaluate(A.astype(float)/UNIT,G[5],G[5])
    a,b=values(p,G);c,d=values(q,G)
    n0=np.cross(a,b);n1=.5*(np.cross(a,d)+np.cross(c,b));n2=np.cross(c,d)
    a0,a1,a2=np.moveaxis(approx,-1,0)
    v0=sq(n0,n0)-a0*a0;v1=sq(n0,n1)-a0*a1
    v2=(sq(n0,n2)+2*sq(n1,n1)-a0*a2-2*a1*a1)/3
    v3=sq(n1,n2)-a1*a2;v4=sq(n2,n2)-a2*a2
    vals=np.stack([v0,v1,v2,v3,v4],axis=-1)
    mm=np.maximum(p[-1],q[-1])
    # Certified Gauss Bernstein factors have absolute error <=2^-51.
    # Each contraction uses <=36 positive basis terms. Each evaluated
    # component differs by <2^-40 M, a mixed cross by <2^-36 M^2.
    # The allowances below include both degree-four time products and
    # subtracting the square of the *fixed dyadic* trial coefficients.
    e=2**-29*mm**4+2**-34*ma**2
    absval=(abs(vals)+e[:,None,None,None])*(1.+2**-42)
    wprod=(weights[:,None]*weights[None,:])*(1.+2**-45)
    squared=np.einsum('uv,puvk->pk',wprod,absval**2,optimize=True)
    up=np.sqrt(squared)/bot[:,None]*(1.+2**-35)
    err=np.ceil(up*UNIT).astype(np.int64)
    return A.sum((0,1,2)),err.sum(0),float(bot.min()),float(up.max())


def exact_values(mean,err):
    a,b,c=map(int,mean)
    v=[6*a,3*(a+b),a+4*b+c,3*(b+c),6*c]
    return [(F(z-216*int(e),216*UNIT),F(z+216*int(e),216*UNIT)) for z,e in zip(v,err)]


def srlo(a,den=10**12):
    n=math.isqrt(int(a.numerator)*den**2//int(a.denominator))
    return F(n,den)


def main():
    source=next(Path('saved-registered-inputs').rglob('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz'))
    d=np.load(source)
    if int(d['spatial_denominator'])!=obj.Q:raise ValueError('different input scale')
    J=d['J']
    if J.shape!=(48,96,32,3,3,3):raise ValueError(J.shape)
    _,weights,G=quad.quadrature(19)
    wtotal=sum(F.from_float(float(u)) for u in weights)
    if not F(1)<=wtotal<F(1)+F(1,10**12):raise ArithmeticError('positive Gauss rule')
    equally=np.linspace(0.,1.,6);B={k:bern(k,equally) for k in (4,5)}
    inter=np.linalg.inv(B[5]);records=[];brackets=[]
    P=obj.control(J[0]).reshape(-1,6,6,3)
    for j in range(47):
        Q=obj.control(J[j+1]).reshape(-1,6,6,3)
        mean=[0]*3;err=[0]*5;bot=np.inf;mx=0.
        for i in range(0,len(P),36):
            a,b,c,e=row(P[i:i+36],Q[i:i+36],B,G,weights,inter)
            mean=[v+int(t) for v,t in zip(mean,a)]
            err=[v+int(t) for v,t in zip(err,b)]
            bot=min(bot,c);mx=max(mx,e)
        s=exact_values(mean,err)
        brackets.append(s)
        records.append(dict(slab=j,mean=mean,root_error=err,min_trial=bot,
            maximum_single_patch_error=mx,lower=[str(z[0]) for z in s],upper=[str(z[1]) for z in s]))
        print('AREA SLAB',j,[float(s[0][0]),float(s[-1][1])],max(err)/UNIT,flush=True)
        P=Q
    lo=min(v[0] for s in brackets for v in s);hi=max(v[1] for s in brackets for v in s)
    l0,h0=brackets[0][0];le,he=brackets[-1][-1]
    min_K_hi=min(min(s[0][1],s[-1][1]) for s in brackets)
    max_K_lo=max(max(s[0][0],s[-1][0]) for s in brackets)
    eps=max(F(0),(max_K_lo-min_K_hi)/(max_K_lo+min_K_hi))
    min_scale=srlo(l0/hi);terminal_scale=srlo(l0/he)
    radius=min_scale*F(4741,5000)
    d0=F(94815804,10**7);mark=(terminal_scale*F(84809914,10**7)-F(27220450,10**7))/2
    image=(terminal_scale*F(120651468,10**7)-d0)/2
    result=dict(area_all=[float(lo),float(hi)],A0=[float(l0),float(h0)],AT=[float(le),float(he)],
        peak_area_upper_over_A0=float(hi/l0),witness_area_error=str(eps),numeric_area_error_lower=float(eps),
        lower_similarity=str(min_scale),terminal_similarity_lower=str(terminal_scale),
        normalized_reach_lower=float(radius),normalized_initial_diameter_upper=float(d0),
        normalized_mark_lower=float(mark),normalized_image_lower=float(image),
        reaches_required_radius=bool(10*radius>d0),positive_full_macro=bool(mark>F(3,10)*d0 and image>0),
        cells=47*96*32,gauss_nodes_per_cell=19**2,
        max_area_envelope_error=max(max(row['root_error'])/UNIT for row in records),
        exact_global=[str(v) for v in (lo,hi,l0,h0,le,he,radius,mark,image)])
    with open('continuous-rational-torus-areas-and-exact-equalization-bounds.json','w') as f:
        json.dump(dict(summary=result,slabs=records),f)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()
