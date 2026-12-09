"""Directed Gauss integration of the first and second moments of every
cell normal of a periodic biquintic torus. These polynomial integrals
enclose the nonpolynomial area on each cell, including both endpoint
normalizations before evaluating the two genuine motion measures."""
from pathlib import Path
from fractions import Fraction
from math import comb,factorial
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from flint import arb,ctx
from canonical_joint_normal import report
from forward_bounds import I,down,up,isum,stack
from certified_initial_hull import lower,upper
from true_oriented_initial_area import cross,ai,sum_axis,sqrtbox
from true_area_scale_endpoint_quadratics import quadratic

FAMILY='full_quantized_registered_cartesian_torus_before_its_exact_area_normalization.npz'

def fr(x):return arb(x.numerator)/x.denominator

def legendre(x,n):
    a=x*0+1;b=x
    for k in range(2,n+1):a,b=b,((2*k-1)*x*b-(k-1)*a)/k
    return a if n==0 else b

def gauss10():
    guesses=leggauss(10)[0];out=[];previous=Fraction(-1)
    for x in guesses:
        mid=Fraction(float(x));lo=mid-Fraction(1,2**36);hi=mid+Fraction(1,2**36)
        v=legendre(lo,10)
        if previous>=lo or not v*legendre(hi,10)<0:raise ArithmeticError('Legendre root bracket')
        for i in range(93):
            m=(lo+hi)/2;y=legendre(m,10)
            if y*v>0:lo=m;v=y
            else:hi=m
        previous=hi;root=fr(lo).union(fr(hi));w=(1-root**2)/(100*legendre(root,9)**2)
        out.append(((root+1)/2,w))
    if not previous<1 or not sum(w for x,w in out).contains(1):raise ArithmeticError('quadrature mass')
    return out

def values(u,n,der):
    # All ten Gauss nodes lie strictly inside the unit cell.
    a=[]
    for r in range(-2,4):
        q=sum((-1)**j*comb(6,j)*(u+3-r-j)**(5-der) for j in range(4-r))
        a.append(q*(n**der)/factorial(5-der))
    return a

def convolution(C,axis,coef):
    return isum(C.roll(-r,axis)*ai(v) for r,v in zip(range(-2,4),coef))

def moments(C,gauss,sub):
    sh=C.l.shape[:2];lc=[];uc=[]
    for ix in range(sub):
        us=[((ix+x)/sub,w) for x,w in gauss]
        Ax=[(convolution(C,0,values(u,sh[0],0)),convolution(C,0,values(u,sh[0],1)),ai(w)) for u,w in us]
        for iy in range(sub):
            vs=[((iy+x)/sub,w) for x,w in gauss];S1=I(np.zeros(sh+(3,)));S2=I(np.zeros(sh))
            for u,du,wu in Ax:
                V=I(np.zeros(sh+(3,)));d=I(np.zeros(sh))
                for v,w in vs:
                    t1=convolution(du,1,values(v,sh[1],0));t2=convolution(u,1,values(v,sh[1],1))
                    b=cross(t1,t2);V+=b*ai(w);d+=isum(b[...,k].sq() for k in (0,1,2))*ai(w)
                S1+=wu*V;S2+=wu*d
            low=sqrtbox(isum(S1[...,k].sq() for k in (0,1,2)))
            high=sqrtbox(S2)
            lc.append(sum_axis(sum_axis(low,0),0));uc.append(sum_axis(sum_axis(high,0),0))
    den=int(np.prod(sh)*sub**2)
    L=isum(lc)/den;U=isum(uc)/den
    return arb(float(L.l)),arb(float(U.h))

def at(C,pt,den):
    u=[];ind=[];n,m=C.shape[:2]
    for x,l in zip(pt,(n,m)):
        a=Fraction(float(x))%1*l;i=a.numerator//a.denominator;z=a-i
        u.append(values(z,l,0));ind.append([(i+r)%l for r in range(-2,4)])
    result=[]
    for k in range(3):
        v=sum(x*y*int(C[i,j,k]) for x,i in zip(u[0],ind[0]) for y,j in zip(u[1],ind[1]))/den
        result.append(fr(v))
    return result

def main():
    ctx.prec=192;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    data=np.load(p/FAMILY)
    Ls=[];Us=[];hist=[]
    controls=[data['controls'][k] for k in (0,-1)];den=int(data['denominator'])
    if den!=2**32 or max(abs(v).max() for v in controls)>=2**52:raise ArithmeticError('exact dyadic controls')
    D=arb(int(data['dnum']))/int(data['dden'])
    X,Y=[[at(C,pt,den) for pt in data['anchors']] for C in controls]
    xs=[at(controls[1],q,den) for q in data['raw_chord_labels']]
    chord=sum((a-b)**2 for a,b in zip(*xs)).sqrt().lower()
    measures=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())['measures']
    qs=[quadratic(X,Y,r) for r in measures];gauss=gauss10()
    for sub in (1,2,4):
        vv=[moments(I(c.astype(float)/den),gauss,sub) for c in controls]
        sl=(vv[0][0]/vv[1][1]).sqrt().lower();su=(vv[0][1]/vv[1][0]).sqrt().upper()
        runs=[]
        for r,(a,b,c) in zip(measures,qs):
            if c/b<sl:cost=a+b*sl**2-2*c*sl
            elif c/b>su:cost=a+b*su**2-2*c*su
            else:cost=a-c*c/b
            ratio=(cost.sqrt()/D).lower() if cost>0 else arb(0)
            runs.append(dict(sign=int(r['sign']),positive_scale_interval_motion_ratio=str(ratio),passed=bool(ratio>arb(3)/10)))
        E=((sl*chord-D)/2).lower()
        hist.append(dict(sub=sub,areas=[[str(a),str(b)] for a,b in vv],full_scale=[str(sl),str(su)],true_chord_lower=str(chord),unmarked_gap=str(E),branches=runs))
        print('directed-dyadic-world-endpoint',hist[-1],flush=True)
        if all(r['passed'] for r in runs) and E>0:break
    rr=dict(initial_diameter_upper=str(D),all_records=hist,quadrature='ten distinct interval-root-isolated Gauss nodes per axis, exact vector normal and its second moment on every subcell',
       current_same_world_signed_motions=all(r['passed'] for r in runs),actual_positive_unmarked_gap=bool(E>0),position_grid=list(controls[0].shape),reach='not asserted by the area or position tests')
    report(out,'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json',rr)
if __name__=='__main__':main()
