"""Resolve the FIXED prescribed-area scale on its original two analytic integrands.

Each integration box lies in a single polynomial knot cell. The global upper
bounds for both directional derivatives give the tensor Gauss error by Fubini.
"""
from pathlib import Path
from fractions import Fraction
import json
import math
import time
import numpy as np
from scipy import sparse
from scipy.special import roots_legendre
from flint import arb,ctx
import r940_price_closed_representatives_and_dual_period_calibrations_on_the_actual_prescribed_area_torus_before_a_common_metric_continuation as target
ctx.prec=180

def exact(x):
    if isinstance(x, (int,np.integer)):return arb(int(x))
    a,b=float(x).as_integer_ratio()
    return arb(a)/b

def frac(x):return arb(x.numerator)/x.denominator
def enclosure(a,b):
    return arb(frac((a+b)/2),frac((b-a)/2))
def asfloat(x,tol=1e-13):
    f=float(x.mid())
    if not abs(x-exact(f))<exact(tol):raise ArithmeticError('uncontrolled scalar conversion')
    return f
def leg(n,x):
    a=1;b=x
    for k in range(2,n+1):a,b=b,((2*k-1)*x*b-(k-1)*a)/k
    return b,a
def gauss(n):
    xs=[];ws=[];tiny=Fraction(1,10**12)
    for guess in roots_legendre(n)[0]:
        g=Fraction.from_float(float(guess));a=g-tiny;b=g+tiny
        pos=leg(n,a)[0]>0
        if pos==(leg(n,b)[0]>0):raise ArithmeticError('root bracket')
        for j in range(118):
            m=(a+b)/2;v=leg(n,m)[0]
            if v==0:a=m;b=m;break
            if pos==(v>0):a=m
            else:b=m
        z=enclosure(a,b);L,P=leg(n,z);D=n*(P-z*L)/(1-z*z)
        xs.append((1+z)/2);ws.append(1/((1-z*z)*D*D))
    if not (sum(ws)-1).contains(0):raise ArithmeticError('weights')
    if not all(xs[k]<xs[k+1] for k in range(n-1)):raise ArithmeticError('overlapping roots')
    return xs,ws
def bound(c,u,axis):
    dims=c.shape[:2];n=u.shape[axis];f=np.asarray(target.original.fit.frozen.freqs(dims[axis]),int)
    if axis==0:v=c
    else:v=c.T
    amp=[exact(float(np.sum(abs(z.real)+abs(z.imag))))*(1+arb(1)/10**11) for z in v]
    t=exact(float(abs(u).max()));du=u.copy();out=[]
    for j in range(33):
        if 0<j<=5:du=du-np.roll(du,1,axis=axis)
        v=sum(a*(2*arb.pi()*int(abs(k))/n)**j for a,k in zip(amp,f))
        if j<=5:v+=2*(exact(float(abs(du).max()))+t*arb(1)/10**12*(2**j))
        out.append(v)
    return out
def errors(c,u,n,sub):
    ans=arb(0);upper=[]
    for axis in (0,1):
        q=bound(c,u,axis);Y=[q[0].exp()]
        for i in range(1,2*n+1):
            Y.append(sum(math.comb(i-1,j-1)*q[j]*Y[i-j]/sub**j for j in range(1,i+1)))
        ans+=Y[-1]*frac(Fraction(math.factorial(n)**4,(2*n+1)*math.factorial(2*n)**3))
        upper.append(asfloat(q[0]))
    return ans,max(upper)
def table(n,k,sub,x):
    m=n*sub;theta=2*arb.pi()/m
    def cis(a):return complex(asfloat(a.cos(),1e-15),asfloat(a.sin(),1e-15))
    z=np.array([[cis(theta*(j*int(l))) for l in k] for j in range(m)])
    q=np.array([[cis(theta*t*int(l)) for l in k] for t in x])
    return (z[:,None,:]*q[None,:,:]).reshape(m*len(x),len(k))
def spline_matrix(n,sub,x):
    size=len(x);weights=[];rows=[];cols=[]
    for s0 in range(sub):
        for k,xx in enumerate(x):
            t=(s0+xx)/sub
            w=[]
            for o in range(-2,4):
                l=3-o
                a=sum((-1)**j*math.comb(6,j)*(t+l-j)**5 for j in range(l+1))/120
                if not a>0:raise ArithmeticError('spline positivity')
                w.append(asfloat(a,1e-15))
            if abs(sum(w)-1)>1e-14:raise ArithmeticError('partition')
            rr=(np.arange(n)*sub+s0)*size+k
            rows.extend(np.repeat(rr,6));cols.extend(((np.arange(n)[:,None]+np.arange(-2,4))%n).ravel());weights.extend(np.tile(w,n))
    return sparse.csr_matrix((weights,(rows,cols)),shape=(n*sub*size,n))
def exp_box(y,e):
    if np.max(abs(y))+e>=16:raise ArithmeticError('range')
    t=y/128;v=np.ones_like(t)
    for j in range(14,0,-1):v=1+t*v/j
    # Horner on |t|<=1/8 has absolute floating error < 4e-16.
    # Squaring seven times amplifies relative errors by at most 128.
    for j in range(7):v=v*v
    rad=(e*1.000001+2e-13)*abs(v)
    return v,rad
def main():
    st=time.monotonic();z=np.load(next(Path('resolvent').rglob('new-area-preserving-implicit-torus-target-and-original-input.npz')))
    # Combining two Fourier arrays is rounded once. Its error is bounded by
    # the componentwise absolute input mass below, independently of cancellation.
    raw=z['base'];c=raw[:,:,0]+raw[:,:,2];old=z['original'];new=z['controls'];assert old.shape==new.shape
    mass=float(np.sum(np.abs(raw[:,:,[0,2]].real)+np.abs(raw[:,:,[0,2]].imag)))
    # Use individual channels for the Peano bounds, so a contracted sum never
    # understates the true exact binary Fourier derivative through cancellation.
    # Outward inflate each coefficient's nonnegative real magnitude by lost ulps.
    cmag=np.abs(c.real)+np.abs(c.imag)+4e-15*(np.abs(raw[:,:,0].real)+np.abs(raw[:,:,0].imag)+np.abs(raw[:,:,2].real)+np.abs(raw[:,:,2].imag))
    if max(c.shape)>200 or max(old.shape)>500:raise ArithmeticError('dot/roundoff budget')
    plans=[]
    for sub in (1,2,4):
        for n in (8,12,16):
            er=[errors(cmag.astype(complex),a,n,sub)[0] for a in (old,new)]
            plans.append([n,sub,[str(v) for v in er]])
            if max(float(v.upper()) for v in er)<3e-8:break
        else:continue
        break
    else:raise ArithmeticError(('Gauss derivative budget',plans))
    x,w=gauss(n);ww=np.array([asfloat(a,1e-15) for a in w])
    nx,ny=old.shape;k,l=[np.asarray(target.original.fit.frozen.freqs(v),int) for v in c.shape]
    X,Y=table(nx,k,sub,x),table(ny,l,sub,x);basis=spline_matrix(nx,sub,x),spline_matrix(ny,sub,x)
    trig=((X@c)@Y.T).real
    # Two complex dot products, each with <=200 summands. Coefficient
    # addition, both root-table conversions/products, and either association
    # contribute less than 2e-12 times the L1 mass.
    ret=[]
    for i,a in enumerate((old,new)):
        b=(basis[1]@(basis[0]@a).T).T;yy=trig+2*b
        ee=2e-12*(mass+2*float(abs(a).max())+1.)
        v,rad=exp_box(yy,ee)
        wx=np.tile(ww,nx*sub)/(nx*sub);wy=np.tile(ww,ny*sub)/(ny*sub)
        mean=float((wx@v)@wy);rr=float((wx@rad)@wy)
        # <= 32000 scalar terms in each BLAS summation for the stated domain;
        # fractions and endpoint budget also cover Gauss weight conversion.
        if max(len(wx),len(wy))>32000 or min(ww)<.005:raise ArithmeticError('summation budget')
        re=exact(rr)*(1+arb(1)/10**10)+exact(mean)*arb(1)/10**10+er[i]
        ret.append(arb(exact(mean),re))
    mult=ret[0]/ret[1];lo=math.nextafter(float(mult.lower()),-math.inf);hi=math.nextafter(float(mult.upper()),math.inf)
    if not exact(lo)<mult or not mult<exact(hi):raise ArithmeticError('directed terminal binary bracket')
    if not (hi-lo<5e-9 and ret[0]>0 and ret[1]>0):raise ArithmeticError('scale width')
    out=dict(original_metric_area=str(ret[0]),resolvent_area_before_normalizing=str(ret[1]),scale=[str(Fraction.from_float(lo)),str(Fraction.from_float(hi))],width=hi-lo,
             gauss_order=n,subdivision=sub,knot_cells=nx*ny,points=int(trig.size),derivative_remainders=[str(v) for v in er],tested_plans=plans,seconds=time.monotonic()-st)
    Path('tight-true-area-normalizer-of-the-same-prescribed-torus-metric.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
