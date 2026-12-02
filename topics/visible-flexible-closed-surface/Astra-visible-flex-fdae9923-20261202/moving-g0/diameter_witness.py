"""A rigid-motion independent lower diameter for the exact R9011 initial embedding."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
import numpy as np
from mpmath import iv
iv.dps=40; Q=iv.mpf

def const(s):
    exact=Q(s);machine=Q(float(s));return Q([min(exact.a,machine.a),max(exact.b,machine.b)])

def deboor(t,c,x,d=5):
    i=max(j for j in range(len(c)) if t[j]<=x)
    b=c[i-d:i+1]
    for z in range(1,d+1):
        for j in range(d,z-1,-1):
            a=(x-t[j+i-d])/(t[j+i-z+1]-t[j+i-d]);b[j]=(1-a)*b[j-1]+a*b[j]
    return b[-1]

def certify(path):
    P=np.load(path);assert sha256(P['coeff'].astype('<f8').tobytes()).hexdigest()=='253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630'
    assert np.array_equal(P['desc'][:3],[[0,0,0],[0,1,0],[0,2,0]])
    y=F(163,256);knots=[F(float(v)) for v in P['knots']]
    corr=[deboor(knots,[F(0)]*3+[F(float(v)) for v in P['coeff'][:,j]]+[F(0)]*3,y) for j in (0,2)]
    c,d,k,g=map(const,('-.5014824793677607','.7931279734076653','.06410821791077513','.1'))
    n=1024;total=[Q(0),Q(0)];end=int(y*n);assert F(end,n)==y
    for i in range(2*end+1):
        v=Q(i)/(2*n);left=i<=n;th=2*iv.pi*v if left else iv.pi*(2*v-1)
        s,t=iv.sin(th),iv.cos(th);C=c if left else d;K=k if left else 0
        p=iv.pi*v*v*(3-2*v)+C*s**3+K*s**3*t
        p1=6*iv.pi*v*(1-v)+6*iv.pi*C*s*s*t+2*iv.pi*K*(3*s*s*t*t-s**4)
        ell=1+g*(iv.sqrt(p1*p1+Q('.25'))-4);w=1 if i in (0,2*end) else (4 if i%2 else 2)
        for j,T in enumerate((iv.sin(p),iv.cos(p))):total[j]+=w*ell*T
    yq=Q(y.numerator)/y.denominator;err=yq*Q('3.51e9')/(2880*n**4)
    v=[q/(6*n)+const(o)+Q(b.numerator)/b.denominator+Q([-1,1])*err for q,o,b in zip(total,('.17','.061'),corr)]
    diam=2*iv.sqrt(v[0]**2+v[1]**2);bound=10/diam.a
    print('mean radius and height',v,'diameter lower',float(diam.a),'necessary focal upper',float(bound.b))
    assert diam.a>Q('1.24634') and bound.b<Q('8.0235')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('field');certify(p.parse_args().field)
