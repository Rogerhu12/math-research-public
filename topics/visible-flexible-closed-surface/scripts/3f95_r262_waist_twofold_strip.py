"""Rational analytic-strip, removed-mode tail, and point arithmetic budgets for the twofold field."""
from fractions import Fraction as Q
import json
from math import factorial

def exp_upper(x):
    n=160
    return sum(x**j/factorial(j) for j in range(n))+x**n/factorial(n)/(1-x/(n+1))

def check():
    one=Q(1);alpha=Q(1,32);X=Q(1,5);strip=Q(3,25)
    cosh=lambda x:1/(1-x*x/2)
    sinh=lambda x:x/(1-x*x/6)
    amp=alpha*cosh(2*X);d=2*amp
    h=sinh(amp);c=cosh(amp);p=h*h+d*d
    assert p<Q('.006') and 1-p>Q('.996')**2
    # w is the root with positive real part, so |w-1|<=p.
    # The exactly evaluated real mean k also lies in this broader interval.
    k=Q('1.002')
    assert 1+p< Q('1.006')
    assert p+(k-1)<Q('.009')
    # xi -> u - (u(xi)-xi) contracts the full closed horizontal strip.
    assert strip+X*Q('.009')<X
    # Independent rational real expansion of k in angular() verifies the two-sided bound.
    lamlow=Q('.037');lamhigh=Q('.041')
    wlow=Q('.996')
    trig=cosh(X)
    T=max(c*trig,h);N=max(c*trig+d*h*trig,d*c)/wlow
    B=2*T*N;e=N+lamhigh*B;n=2*e*T
    U=(c*c+2*d*d)*h+4*c*amp
    Up=c*d*(c*c+2*h*h+2*d*d+4)+12*h*d*amp
    logw=(c*h*d+4*d*amp)/wlow**2
    om=k*U/wlow**3
    beta=om/lamlow
    bu=(k/wlow)**2*(Up+3*U*logw)/(wlow**2*lamlow)
    a=lamhigh*beta**2/Q('1.02');au=2*lamhigh*beta*bu/Q('1.02')
    A=a*n;eu=T+om*n;Au=au*n+a*(om*e+lamhigh*T)
    ell=Q(1,10);native=max(e+ell*A,Q('1.02')*T+ell*eu+ell**2*Au/2)
    assert native<100
    # At most 649 one-sided Hermite-Fourier scalar coefficients after reflection.
    modes=324
    correction=(2*modes+1)*6*Q('.9')*128*2500*exp_upper(strip*modes)
    tangent=native+correction
    assert 3*tangent*tangent+2<10**54
    K=1536
    y=strip*(K+1)
    exp_low=sum(y**j/factorial(j) for j in range(601))
    tail=2*10**54/exp_low/(1-1/(1+strip))
    assert tail<Q(1,10**19)
    # Real-frame error and arithmetic real sample statements are checked separately.
    # Fitted ranges use |l|<=.1, |V|,|U|<1.2, |v|,|u|<.08 and
    # a six-term rounding/weight error <=2e-15.
    frame=Q(4,10**14);hermite=Q(2,10**15);vel=Q('1.2');corr=Q('.08')
    # In the residual polynomial, frame uncertainty is diminished by powers of l.
    # A/e/T/eu/Au entrywise caps actually checked (1,1.01,1.01,1.2,5).
    # Use a single bound for all 3* Gram terms directly.
    native_error=(Q('1.02')+ell+ell**2/2)*frame+Q(2,10**15)
    correction_error=hermite+Q(1,10**14)*Q('.2')+Q(1,10**15)
    # direct derivative of l²e2, l²(f2+l f3), l³(g3+l g4) wrt frame:
    baseline_error=ell**2*3*(2*(Q(5)+Q('1.2')+Q('1.01')))*frame+Q(2,10**15)
    centered=baseline_error+6*(native_error*corr+vel*correction_error+corr*correction_error)+Q(1,10**14)
    assert centered<Q(2,10**12)
    return dict(strip=str(strip),inverse_lip='.009',complex_native_tangent_cap=float(native),
                tail=float(tail),centered_budget=float(centered))

if __name__=='__main__':print(json.dumps(check()))
