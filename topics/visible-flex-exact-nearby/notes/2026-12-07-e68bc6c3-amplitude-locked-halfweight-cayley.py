"""Rational two-halfweight price in the actual R518 first-Born ordering."""
from fractions import Fraction as F
from math import isqrt, factorial
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import json

def load(name):
    p=Path(__file__).with_name('2026-12-07-e68bc6c3-amplitude-locked-subprincipal-'+name+'.py')
    spec=spec_from_file_location(name,p);m=module_from_spec(spec);spec.loader.exec_module(m)
    return m
g=load('gauge')
three=load('gauge-three-mode')
def sum_square(x,y):
    z=x*x+y*y; m=10**16
    return F(isqrt((z.numerator*m*m)//z.denominator)+1,m)
def trig(j):
    lo=g.pi_hi*g.alpha_lo*j;hi=g.pi_lo*g.alpha_hi*j
    # Round the Taylor center down to 18 decimals to keep rational powers small.
    p=F((lo*10**18)//1,10**18)
    s=sum((-1)**i*p**(2*i+1)/factorial(2*i+1) for i in range(25))
    c=sum((-1)**i*p**(2*i)/factorial(2*i) for i in range(25))
    err=abs(hi-p)+max(abs(p)**50/factorial(50),abs(p)**49/factorial(49))
    return s,c,err
def price(J=200,dq=F('.2'),da=F('.1')):
    assert J>=200 and dq>=0 and da>=0
    rr=[-.24163480899073,-.05628315357809,.02983719725316]
    ii=[.14795461585170,-.01801985899783,.00629674705262]
    v=F(0)
    for j,dd in enumerate(three.d,1):
        t,c,e=trig(j)
        re,im=F(rr[j-1]),F(ii[j-1])
        v+=2*sum_square(3*dd*(abs(t)+e),abs(c*im-t*re)+e*(abs(re)+abs(im)))
    B=g.pi_hi*F('.70254181488')
    gf=2*sum(three.d);df=2*sum(x*three.chord_upper(j) for j,x in enumerate(three.d,1))
    true=da+df
    s=(v+dq)/3
    assert s<J and 2*gf<J
    exp=1/(1-2*gf/J)
    GL=1/(1-s/J)
    A0=((s+B)*true+2*s*B)/(J-s)
    Eg=(exp-1)*(df+2*B+true)
    Ecayley=2*B**3/(3*J*J)
    total=exp*A0+Eg+Ecayley
    mult=exp*GL
    raw=(F('.6123940')-total-da)/mult
    def up(x):return three.up(x,10)
    def down(x):return F((x*10**10)//1,10**10)
    return {'cutoff':J,'assumedSupQminusQ3':str(dq),'assumedSupAminusA3':str(da),
            'exactChosenSlowFluctuationUpper':up(v),'unshiftedAmplitudeUpper':up(s),
            'diagonalMeanPhaseHalfUpper':up(B),'knownRawGaugeCostUpper':up(total),
            'originalRawErrorMultiplierUpper':up(mult),'remainingOriginalTwoHalfweightErrorStrictLower':str((down(raw)*10**10).numerator//10**10)+"."+str((down(raw)*10**10).numerator%10**10).zfill(10)}
if __name__=='__main__':print(json.dumps(price(),indent=2))
