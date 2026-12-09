"""Bound the exact arclength Gamma20 curve minus its frozen Fourier waist in position and its first two angular derivatives."""
from fractions import Fraction as F
from math import comb,factorial
from pathlib import Path
import json,math,time
import numpy as np
from flint import arb,acb,ctx
ctx.prec=224
N=2048;NN=N//2
OUT="directed-whole-gamma20-minus-frozen-fourier-waist"
def ar(x):
    if isinstance(x,arb):return x
    f=F(x)
    return arb(f.numerator)/f.denominator
def upper(x):
    z=math.nextafter(float(x.upper()),math.inf)
    while not x<ar(z):z=math.nextafter(z,math.inf)
    return z
def fft(v):
    n=len(v)
    if n==1:return v
    a,b=fft(v[::2]),fft(v[1::2]);k=N//n
    t=[roots[j*k]*b[j] for j in range(n//2)]
    return [x+y for x,y in zip(a,t)]+[x-y for x,y in zip(a,t)]
roots=[acb((2*arb.pi()*j/N).cos(),(2*arb.pi()*j/N).sin()) for j in range(N)]

class Gamma:
    def __init__(self,cp):
        d=F(cp["arclength_transition_width"]);ks=1/F(cp["strong_circle_radius"]);kw=1/F(cp["weak_circle_radius"]);w=F(cp["weak_half_arclength"])
        self.d,self.ks,self.kw,self.h=ar(d),ar(ks),ar(kw),ar(F(cp["central_half_height"]))
        self.ts=arb.pi()/2-ar(w*kw+d*(ks+kw)/2);self.strong=self.ts/self.ks;self.q=self.strong+self.d+ar(w)
        self.end=self.strong+self.d;self.thetaend=arb.pi()/2-ar(w*kw);self.R=2*self.q/arb.pi()
        pc=[0]*18
        for j in range(9,18):
            for k in range(18-j):
                pc[j+k]+=comb(17,j)*comb(17-j,k)*(-1)**k
        self.intb=[arb(0)]+[ar(F(v,j+1)) for j,v in enumerate(pc)]
        c=[0]*9+[1]*9;M=[ks];z=F(1)
        for j in range(1,9):
            z*=F(18-j)/d;c=[y-x for x,y in zip(c,c[1:])];M.append(z*(ks-kw)*max(abs(x) for x in c))
        T=[F(1)]
        for j in range(9):
            T.append(sum(comb(j,k)*M[k]*T[j-k] for k in range(j+1)))
        self.t9=ar(T[9]);self.M10=self.R**10*self.t9
    def angle(self,s):
        if s<self.strong:return self.ks*s
        if s>self.end:return self.thetaend+self.kw*(s-self.end)
        if not (s>self.strong and s<self.end):raise ArithmeticError("uncertain curvature-piece selection")
        x=(s-self.strong)/self.d;t=arb(0)
        for c in reversed(self.intb):t=c+x*t
        return self.ts+self.d*(self.ks*x-(self.ks-self.kw)*t)
    def nodes(self):
        weights=[989,5888,-928,10496,-4540,10496,-928,5888,989]
        if sum(weights)!=28350:raise ValueError("invalid Newton-Cotes table")
        for k in range(9):
            if sum(F(w*j**k,28350*8**k) for j,w in enumerate(weights))!=F(1,k+1):raise ValueError("quadrature monomial identity failed")
        count=N;h=self.q/count;err=self.t9*h**10/factorial(9);extra=arb(0,err.upper())
        u=[self.angle(h*j/8) for j in range(8*count+1)]
        sin=[x.sin() for x in u];cos=[x.cos() for x in u]
        X=[arb(0)];Z=[arb(0)];acc=[arb(0),arb(0)]
        for i in range(count):
            for k,table in enumerate((sin,cos)):
                acc[k]+=h*sum(w*table[8*i+j] for j,w in enumerate(weights))/28350+extra
            if (i+1)%4==0:X.append(acc[0]);Z.append(acc[1])
        A=X[-1];out=[]
        for k in range(N):
            quadrant,j=divmod(k,N//4);q=j if quadrant in (0,2) else N//4-j
            out.append(((A-X[q])*(1 if quadrant in (0,3) else -1),self.h,Z[q]*(1 if quadrant<2 else -1)))
        return out

def certify(hf,cp):
    start=time.perf_counter();g=Gamma(cp);values=g.nodes()
    if hf.shape!=(NN+1,3,3):raise ValueError("expected the exact defining half Fourier table")
    report=[];eta=[]
    for j in range(3):
        f=hf[:,0,j]
        if f[0].imag or f[-1].imag:raise ValueError("undetectable Nyquist sine component")
        z=[acb(ar(float(x.real)),ar(float(x.imag))) for x in f]
        ff=[z[0]]+[t/2 for t in z[1:-1]]+[z[-1]]+[t.conjugate()/2 for t in reversed(z[1:-1])]
        observed=fft(ff);e=max(upper(abs(values[i][j]-observed[i].real)) for i in range(N));eta.append(e)
        bounds=[]
        for d in range(3):
            # Each omitted physical frequency and its aliased angular derivative are bounded by the same tail.
            tail=4*g.M10*(ar(NN)**(d-10)+ar(NN)**(d-9)/(9-d)) if j!=1 else arb(0)
            coeffnorm=(1 if d==0 else 0)+NN**d+2*sum(m**d for m in range(1,NN))
            bounds.append(upper(tail+ar(e)*coeffnorm))
        report.append(bounds)
    return dict(complete=True,world_difference_bounds_xyz_by_derivative=report,maximum_node_error_xyz=eta,
                tenth_angular_derivative_bound=upper(g.M10),ninth_tangent_arclength_derivative_bound=upper(g.t9),
                newton_cotes_cells=N,physical_fourier_nodes=N,seconds=time.perf_counter()-start)

def main():
    [source]=list(Path("sleeve").rglob("complete-gamma20-original-waist-negative-annuli-and-canonical-caps.npz"))
    with np.load(source) as f:res=certify(f["initial_fourier"],json.loads(str(f["curve_parameters"])))
    Path(OUT+".json").write_text(json.dumps(res,separators=(",",":"),allow_nan=False));print("COMPLETE DIRECTED GAMMA MINUS FOURIER",json.dumps(res),flush=True)
if __name__=="__main__":main()
