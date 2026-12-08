"""Directional Gauss Taylor integrals using the original matched cuts and P6 tests."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import sys
import numpy as np


def f(x):
    return F(str(x))


def jet(x,y=0,z=0):
    return (f(x),f(y),f(z))


def add(*args):
    return tuple(map(sum,zip(*args)))


def times(a,b):
    return (a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[1]*b[1]+a[2]*b[0])


def prod(*args):
    y=jet(1)
    for x in args:
        y=times(x,y)
    return y


def chain(x,value,first,half_second):
    return (value,first*x[1],first*x[2]+half_second*x[1]**2)


def inverse(x,lo):
    return chain(x,1/lo,1/lo**2,1/lo**3)


def root(x,lo,d,up):
    assert d*d<lo
    return chain(x,up,1/(2*d),1/(8*d**3))


def iroot(x,lo,d):
    assert d*d<lo
    return chain(x,1/d,1/(2*d*lo),3/(8*d*lo**2))


def volume(desc):
    iw,w,u,W,d,Cmax,Dmax,l=[f(x) for x in desc]
    # l strictly exceeds sqrt of the angular-normalized material length.
    gamma=f("1.235")/16
    g=gamma*l
    def scaled(v,k,j):
        v=f(v)
        return jet(v,iw**k*j+k*v*g,k*g*iw**k*j+f(k*k)*v*g*g/2)
    R=jet('10.1',2);p=scaled('1.514',1,1);a=scaled('.515',1,1)
    C=scaled(Cmax,2,138);D=scaled(Dmax,2,138)
    ww=jet(w,w*g,w*g*g/2);U=jet(u,f('24.2')*l/16)
    S=add(R,times(a,a));Wj=add(S,times(p,p))
    s=inverse(S,W);r=inverse(R,W);b=iroot(Wj,W,d)
    rw=root(Wj,W,d,f('3.2'))
    P=prod(b,add(prod(ww,p,add(jet(1),C),s),U))
    A=add(prod(b,s,p,add(prod(ww,D),times(U,a))),prod(ww,a,rw,s,r))
    V=add(prod(ww,ww,rw,r,r),prod(ww,r,add(times(p,P),times(a,A))))
    return [x[2] for x in (V,P,A)]


def caps(side):
    w,iw,scale,e=map(f,[('.018316','54.61','.000712','.0000541'),
                          ('.009734','102.75','.000128','.000302')][side])
    g=f('2.53e-13')
    # Physical trace suprema of the scalar variation, in the order v,a,a_theta.
    h,ha,haa=map(f,['6.451e-12','2.630e-10','2.594e-8'])
    # The true slope is linearized first in the complete cap chart.
    def scaled(x,dx,k):
        x=f(x)
        return jet(x,iw**k*dx+k*x*g,k*g*iw**k*dx+f(k*k)*x*g*g/2)
    ww=jet(w,w*g,w*g*g/2);R=jet(5,2*h)
    p=scaled('.10',f('6.1')*scale*e,1);a=scaled('.002',ha,1)
    C=scaled(16,haa,2);U=jet('1.001')
    S=add(R,times(a,a));Wj=add(S,times(p,p));lo=f('4.01');d=f(2)
    P=prod(iroot(Wj,lo,d),add(prod(ww,p,add(jet(1),C),inverse(S,lo)),U))
    # Change in P from restoring the exact nonlinear outgoing slope,
    # using |dP/dp|=|C_geo|/W^(3/2)<1 at these polar traces.
    return P[2]+46*scale*e**2


def run(root):
    wf=next(root.rglob('test-suprema.npz'))
    with np.load(wf) as rows:
        x=rows['nodes'];waves=rows['upper'];end=rows['cuts']
    assert waves.shape==(4119,2,3,2) and end.shape==(2,2,2)
    head=json.loads(next(root.rglob('directional-head.json')).read_text())
    grid=np.asarray(head['grid'])
    assert head['state']=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'
    assert len(grid)==19602 and np.min(np.diff(grid))>1.000001e-12
    mi=volume(('1.112','1.726','.82','.628','.79','10.1','2.0','1.68'))
    ex=volume(('103','1.726','362','.567','.75','59000','20000','3.47'))
    Y=f('3.265e-12');prices=[]
    for proj in range(2):
        total=[]
        for wave in range(2):
            row=waves[:,proj,:,wave]
            mid=row[(x[:-1]<7.11)&(x[1:]>4.29)].max(axis=0)
            outer=row[(x[:-1]<4.29)|(x[1:]>7.11)].max(axis=0)
            # Decimal round-trip plus a strict relative guard for these
            # certified binary64 upper bounds.
            use=lambda arr,weights:sum(f(v)*w*f('1.000000000001') for v,w in zip(arr,weights))
            m,e,z=(use(mid,mi)*Y**2,use(outer,ex)*Y**2,use(end[:,proj,wave],list(map(caps,[0,1]))))
            total.append(dict(middle=float(m),outer=float(e),cut=float(z),total=float(m+e+z)))
        prices.append(total)
    print('FIRST_JET_TAYLOR',json.dumps(dict(prices=prices,clockMinimum=float(np.min(np.diff(grid))),
          waveSHA=hashlib.sha256(wf.read_bytes()).hexdigest())),flush=True)


if __name__=='__main__':
    run(Path(sys.argv[1]))
