"""Use the actual finite Fourier rim and meridional derivative to test two frozen circle-orbit invariants."""
from pathlib import Path
from fractions import Fraction
import json,math
import numpy as np
from flint import arb,ctx
ctx.prec=224
M=8192

def ar(x):
    if isinstance(x,arb):return x
    v=Fraction(x)
    return arb(v.numerator)/v.denominator

def outward(x):
    lo=math.nextafter(float(x.lower()),-math.inf)
    hi=math.nextafter(float(x.upper()),math.inf)
    if not (ar(lo)<=x and x<=ar(hi)):raise ArithmeticError("interval export")
    return [lo,hi]

def find_sites(C):
    k=np.arange(len(C))
    def evaluate(i,j):
        coef=np.zeros((M//2+1,3),complex)
        coef[:len(k)]=C[:,i]*(1j*k[:,None])**j*M/2
        coef[0]*=2
        return np.fft.irfft(coef,n=M,axis=0)
    a=evaluate(1,0);b=evaluate(0,1);c=evaluate(0,2)
    dot=lambda x,y:np.einsum("ij,ij->i",x,y)
    E=dot(a,a);F=dot(a,b);G=dot(b,b);e=a-(F/G)[:,None]*b
    kg=dot(c,e)/(G*np.sqrt(dot(e,e)))
    sites=set([int(np.argmin(kg)),int(np.argmax(kg)),*range(0,M,M//16)])
    A=np.linalg.cholesky(np.array([[E.mean(),F.mean()],[F.mean(),G.mean()]]))
    candidates=[]
    for phi in np.arange(512)*np.pi/512:
        d=np.linalg.solve(A.T,[np.cos(phi),np.sin(phi)])
        f=d[0]**2*E+2*d[0]*d[1]*F+d[1]**2*G
        i,j=int(f.argmin()),int(f.argmax());candidates.append(((f[j]-f[i])/(f[j]+f[i]),i,j,d))
    tests=[]
    for _,i,j,d in sorted(candidates,key=lambda v:v[0],reverse=True)[:20]:
        tests.append((i,j,*(int(round(v*(1<<30))) for v in d)));sites.update((i,j))
    return sorted(sites),tests

def exact_jet(C,j):
    theta=2*arb.pi()*j/M
    Fs=[arb(0) for _ in range(3)];Fu=[arb(0) for _ in range(3)];Fuu=[arb(0) for _ in range(3)]
    for k in range(len(C)):
        angle=k*theta;sn=angle.sin();cs=angle.cos()
        for a in range(3):
            z,h=C[k,0,a],C[k,1,a];vr,vi=ar(float(z.real)),ar(float(z.imag))
            Fs[a]+=cs*ar(float(h.real))-sn*ar(float(h.imag))
            Fu[a]-=k*(sn*vr+cs*vi)
            Fuu[a]-=k*k*(cs*vr-sn*vi)
    def dot(a,b):return sum((x*y for x,y in zip(a,b)),arb(0))
    E,F,G=dot(Fs,Fs),dot(Fs,Fu),dot(Fu,Fu)
    if not G>0 or not E*G-F*F>0:raise ArithmeticError("nonimmersed rim")
    con=[a-F*b/G for a,b in zip(Fs,Fu)]
    kg=dot(Fuu,con)/(G*dot(con,con).sqrt())
    return E,F,G,kg

def main():
    [f]=list(Path("canonical").rglob("*.npz"))
    with np.load(f) as z:C=z["hard"].copy()
    if C.shape!=(1025,3,3):raise ArithmeticError("unexpected actual rim jet")
    sites,tests=find_sites(C);jets={j:exact_jet(C,j) for j in sites}
    kgmin=min(sites,key=lambda j:float(jets[j][3].mid()));kgmax=max(sites,key=lambda j:float(jets[j][3].mid()))
    best=None
    for i,j,a,b in tests:
        def length2(k):
            E,F,G,_=jets[k];return a*a*E+2*a*b*F+b*b*G
        p,q=length2(i),length2(j);eps=(q-p)/(q+p)
        if best is None or eps>best[0]:best=eps,i,j,a,b
    eps,i,j,a,b=best
    kdiff=jets[kgmax][3]-jets[kgmin][3]
    # Independently, a nonzero real Nyquist position mode gives an exact highest
    # |Fu|^2 coefficient, with complex Fourier convention at frequencies +/-1024.
    coeff=[]
    for z in C[-1,0]:
        if z.imag!=0:raise ArithmeticError("non-real Nyquist rim coefficient")
        coeff.append(Fraction(float(z.real)))
    ny=-sum((v*v for v in coeff),Fraction(0))*1024**2/4
    report=dict(samples_denominator=M,directed_sites=len(sites),direction_numerators=[a,b],direction_common_denominator=1<<30,
       metric_comparison_sites=[i,j],frozen_rim_clock_relative_error_lower=outward(eps),geodesic_curvature_sites=[kgmin,kgmax],
       signed_geodesic_curvature=[outward(jets[kgmin][3]),outward(jets[kgmax][3])],
       strict_geodesic_curvature_oscillation_bound=outward(kdiff),nyquist_exact_tangent_norm_squared_coefficient=str(ny),
       arbitrary_rim_orbit_exactly_obstructed=bool(kdiff>0),frozen_relative_error_is_positive=bool(eps>0))
    Path("exact-frozen-gamma20-rim-orbit-witnesses.json").write_text(json.dumps(report,separators=(",",":")))
    print("DIRECTED COMPLETE FROZEN GAMMA20 RIM CLOCK AND GEODESIC CURVATURE",json.dumps(report,separators=(",",":")),flush=True)
if __name__=="__main__":main()
