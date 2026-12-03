"""Enclose the original frozen metric's one-sided Gaussian-curvature slope at its developable cap rim."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
from flint import arb,ctx
from bbc97128_waist_interval import EXPECTED,ball

def source_thirds(d):
    j=d['radial_intervals'];L=Q(d['meridian_scale']);out=[[],[]]
    knot=[Q(0)]*4+[Q(i,j) for i in range(1,j)]+[Q(1)]*4
    for r in d['rows']:
        c=r['component']
        if c==1:continue
        p=list(map(Q,r['coefficients']));kn=knot
        for a in [3,2,1]:
            p=[a*(p[i+1]-p[i])/(kn[i+a+1]-kn[i+1]) for i in range(len(p)-1)]
            kn=kn[1:-1]
        if p[-1]:out[c//2].append((r['frequency'],ball(-p[-1]/L**3)))
    return out

def cap_angle_curvature(z,e,h,c):
    if z<e:return arb(0),arb(0)
    if z>e+h:return -c*(z-e-h/2),-c
    x=(z-e)/h
    angle=-c*h*x**4*(arb(5)/2+x*(x-3))
    k=-c*x**3*(10+x*(6*x-15))
    if not z>e:angle=angle.union(arb(0));k=k.union(arb(0))
    if not z<e+h:angle=angle.union(-c*(z-e-h/2));k=k.union(-c)
    return angle,k

def check(fn):
    bb=Path(fn).read_bytes()
    if hashlib.sha256(bb).hexdigest()!=EXPECTED:raise ValueError('incorrect original fixed metric')
    d=json.loads(bb);q=d['cylindrical_cap'];rho=ball(Q(d['flat_radius']))
    def h(a):return ball(Q(str(a))).union(ball(Q.from_float(float(a))))
    e,ha,c=(h(q[k]) for k in ['eta','ramp','curvature'])
    if not rho>e+ha or not e>0 or not c>0:raise ArithmeticError('invalid cap')
    terms=source_thirds(d);pi=arb.pi()
    for n in [128,512,2048,8192,32768,131072]:
        I=arb(0)
        for j in range(n):
            u=(pi*j/(2*n)).union(pi*(j+1)/(2*n));theta,k=cap_angle_curvature(rho*u.cos(),e,ha,c)
            if k==0:continue
            X,Z=[sum((coef*(i*u).cos() for i,coef in row),arb(0)) for row in terms]
            I+=k*u.sin()**2*(theta.cos()*X-theta.sin()*Z)
        I/=n
        if I>0 or I<0:
            return dict(source_sha256=EXPECTED,precision=ctx.prec,quadrant_cells=n,exterior_K_slope=I.str(18),
                        lower=I.lower().str(16),upper=I.upper().str(16),
                        strictly_positive=bool(I>0),strictly_negative=bool(I<0))
    raise ArithmeticError('exterior Gaussian slope unresolved')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source');a=p.parse_args();ctx.prec=112
    print(json.dumps(check(a.source)),flush=True)
