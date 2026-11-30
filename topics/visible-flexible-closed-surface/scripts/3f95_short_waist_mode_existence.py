"""Exact-rational residual proof that a thick waist has a true periodic third bending mode."""
from fractions import Fraction as Q
from math import isqrt,ceil
from pathlib import Path
import importlib.util
import numpy as np
from scipy.fft import dct

sp=importlib.util.spec_from_file_location('waist',Path(__file__).with_name('3f95_short_waist_resonant_modes.py'))
model=importlib.util.module_from_spec(sp);sp.loader.exec_module(model)

def add(a,b):
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]
def scale(a,k):return [v*k for v in a]
def mul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z=x*y/2;c[i+j]+=z;c[abs(i-j)]+=z
    return c
def power(a,n):
    b=[Q(1)]
    for _ in range(n):b=mul(b,a)
    return b
def norm(a):return sum(map(abs,a))
def to_v(a):
    t0=[Q(1)];t1=[Q(-1),Q(2)];p=[a[0]]
    if len(a)>1:p=add(p,scale(t1,a[1]))
    for k in range(2,len(a)):
        z=add(add(scale(t1,-2),[Q(0)]+scale(t1,4)),scale(t0,-1))
        p=add(p,scale(z,a[k]));t0,t1=t1,z
    return p
V=[Q(1,2),Q(1,2)]
def from_v(p):
    out=[Q(0)]
    for k in reversed(p):out=add(mul(out,V),[k])
    return out
def sqrtq(q):
    den=1<<90;v=isqrt((q.numerator*den*den)//q.denominator)
    return Q(v,den),Q(v+1,den)
def bound_gain(b,side,n=512):
    total=0;floor=Q(1)
    for i in range(n):
        l,h=Q(i,n),Q(i+1,n)
        yl=l*sqrtq(2-h*h)[0];yr=h*sqrtq(2-l*l)[1]
        if side<0:yl,yr=-yr,-yl
        def rng(k,p):
            v=[yl**k,yr**k]
            if yl<=0<=yr:v.append(Q(0))
            return min(q*p for q in v),max(q*p for q in v)
        al,ah=rng(1,Q(3,4));l6,h6=rng(6,b)
        rl=1+al+l6
        l5,h5=rng(5,-24*b);l7,h7=rng(7,30*b)
        growth=16*max(abs(Q(3,4)+l5+l7),abs(Q(3,4)+h5+h7))/(rl*(2-h*h)*sqrtq(2-h*h)[0])
        total+=Q(ceil(growth*(1<<32)),1<<32)/n
        floor=min(floor,rl)
    return total,floor

def certify(b,side,deg=58):
    # Floating DOP853 and DCT merely propose a polynomial. All further operations on its literal coefficients are rational.
    j=np.arange(deg+1);v=(1+np.cos(np.pi*j/deg))/2
    sol=model.shoot(float(b),side,True)
    cf=dct(sol.sol(v)[0],type=1)/deg;cf[[0,-1]]/=2
    pc=[Q(float(z)) for z in cf]
    pc[0]+=1-sum(x*(-1)**i for i,x in enumerate(pc))
    pol=to_v(pc)
    dp=from_v([k*z for k,z in enumerate(pol) if k])
    av=from_v([2*z/(k+2) for k,z in enumerate(pol)])
    Y=add([Q(2)],scale(power(V,2),-1))
    # V is v=(1+cos t)/2. The integrable initial singularity has been removed.
    # Positive denominator r(2-v²)^(3/2). Numerator p'*(...)-2σk C*average(p).
    a=Q(3,4);k=Q(8)
    plain=add(scale(mul(mul(V,power(Y,2)),dp),side*a),scale(av,-2*side*k*a))
    roots=add(mul(mul(Y,add([Q(1)],scale(mul(power(V,6),power(Y,3)),b))),dp),
              scale(mul(add(scale(mul(power(V,5),power(Y,2)),-24),scale(mul(power(V,7),power(Y,3)),30)),av),-2*k*b))
    # sqrt(2-v²)=sqrt(2)*sum binomial(1/2,j)(-v²/2)^j. Uniform tail after order 64 < 2^-63.
    sq=sqrtq(Q(2))[0];w=[sq];term=Q(1);pw=[Q(1)];v2=power(V,2)
    for j in range(1,65):
        term*=-(Q(3,2)-j)/(2*j);pw=mul(pw,v2);w=add(w,scale(pw,term*sq))
    gain,lower=bound_gain(b,side)
    residual=(norm(add(plain,mul(roots,w)))+Q(1,1<<62)*norm(roots))/lower
    # P(0)=1 and av is an average. Scalar Volterra Grönwall applies with exp(int |A|).
    # 3^ceil(gain) is a fully rational upper bound for that factor.
    error=residual*3**ceil(gain);at_end=sum(pc)
    if error>abs(at_end)/2:raise ArithmeticError((b,float(error),float(at_end),float(residual),float(gain)))
    return (at_end-error,at_end+error),dict(b=str(b),side=side,integral_upper=float(gain),
               defect_upper=float(residual),error_upper=float(error),endpoint=float(at_end))

if __name__=='__main__':
    for side,br in [(1,[Q(-375,1000),Q(-373,1000)]),(-1,[Q(210,1000),Q(234,1000)])]:
        checks=[certify(b,side) for b in br]
        (l,r),(v,w)=[z[0] for z in checks]
        assert (r<0<v) or (w<0<l)
        for _,report in checks:print(report,flush=True)
