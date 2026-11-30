"""Directed all-phase metric of exact arclength on every parallel of the thick tube."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
from mpmath import iv
from mpmath.libmp import to_rational

P=Path(__file__).with_name('3f95_r262_thick_constant_width_tube.py')
spec=importlib.util.spec_from_file_location('closed_tube',P)
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C)
if hashlib.sha256(P.read_bytes()).hexdigest()!='58b36f04c1482be53a74c0b9e5f2075e1e2e26841f63f4d72c121400d6149295':
    raise ValueError('Different whole-spine and fixed-patch input')

def dyadic(q,up=False):
    z=1<<64
    return Q(-((-q.numerator*z)//q.denominator) if up else (q.numerator*z)//q.denominator,z)

def interval(x):
    return tuple(dyadic(Q(*to_rational(p)),bool(i)) for i,p in enumerate(x._mpi_))

def prod(a,b):
    v=[x*y for x in a for y in b]
    return min(v),max(v)

def f(x):
    k=abs(x)
    y=(max(k-C.L,0)**4-max(k-C.H,0)**4)/C.DEN
    return y if x>=0 else -y

def fx(y):
    return 4*(max(y-C.L,0)**3-max(y-C.H,0)**3)/C.DEN

def certify(n):
    iv.dps=40
    delta=interval(2*iv.pi/n)
    off=(Q(0),Q(0));mag=Q(0);point=Q(0)
    for j in range(n):
        ang=iv.pi*(iv.mpf(1)/2+2*iv.mpf([j,j+1])/n)
        co=interval(iv.cos(ang));si=interval(iv.sin(ang))
        a,b=co;fm=(f(a),f(b))
        minimal=Q(0) if a<=0<=b else min(abs(a),abs(b))
        fq=(fx(minimal),fx(max(abs(a),abs(b))))
        sd=prod((-si[1],-si[0]),fq)
        dx=prod(fm,delta)
        # Enclose all partial as well as complete cell integrals.
        low=off[0]+min(Q(0),dx[0])+sd[0]
        high=off[1]+max(Q(0),dx[1])+sd[1]
        mag=max(mag,abs(low),abs(high))
        point=max(point,low,-high)
        off=dyadic(off[0]+dx[0]),dyadic(off[1]+dx[1],True)
    if not off[0]<=0<=off[1]:raise ArithmeticError('Failure at the exactly equal total circumference')
    allowed=Q(224,1000)
    # w_max = d max|B|/sqrt(1-a^2).  The larger positive eigenvalue excess l
    # is the positive root l^2-w^2*l-w^2=0. All threshold tests are rational.
    w2=(C.AMPLITUDE*mag)**2/(1-C.A**2)
    low2=(C.AMPLITUDE*point)**2/(1-C.A**2)
    if not allowed**2>w2*(1+allowed):raise ArithmeticError(('The whole new chart was too wide',float(mag)))
    witnessed=Q(22,100);eps=Q(99,1000)
    if not witnessed**2<low2*(1+witnessed) or not witnessed/(2+witnessed)>eps:
        raise ArithmeticError('The actual shear lower witness was not enclosed')
    return dict(cells=n,outer_B_upper=str(mag),outer_B_upper_decimal=float(mag),
                B_lower=str(point),B_lower_decimal=float(point),
                complete_new_chart_upper=str(allowed),new_chart_lower=str(witnessed),
                any_shared_metric_new_chart_lower=str(eps),
                old_chart_lower=C.certificate()['original_metric_error_lower']['exact'],
                initial_target='exact ring torus du^2(1+a cos v)^2+a^2 dv^2',
                both_common_area_and_parallel_speed_exact=True)

def positions(u,v,t):
    from math import pi
    import numpy as np
    from scipy.optimize import brentq
    ring=C.Tube();um=np.asarray(u);vm=np.asarray(v);U,V=np.broadcast_arrays(um,vm)
    result=np.empty((*U.shape,3));shear=np.empty(U.shape)
    for ij in np.ndindex(U.shape):
        coord=float(U[ij])%(2*pi);v0=float(V[ij]);q=float(C.A)*np.cos(v0)
        def rule(th):
            return (ring.arclength(th,t)+q*(th-ring.th0))/(1+q)-coord
        th=ring.th0 if coord==0 else brentq(rule,ring.th0,ring.end,xtol=6e-15,rtol=9e-16)
        f0,df,_=C.curve_functions(th);h=1+t*float(C.AMPLITUDE)*f0
        n=np.array([np.cos(th),np.sin(th)]);tan=np.array([-n[1],n[0]])
        result[ij][:2]=(h+q)*n+t*float(C.AMPLITUDE)*df*tan
        result[ij][2]=float(C.A)*np.sin(v0)
        shear[ij]=-np.sin(v0)*(coord-(th-ring.th0))
    return result,shear

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--cells',type=int,default=8192)
    o=p.parse_args()
    if not 1024<=o.cells<=65536:raise ValueError('Unexpected integration size')
    print(json.dumps(dict(result=certify(o.cells),source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())))
