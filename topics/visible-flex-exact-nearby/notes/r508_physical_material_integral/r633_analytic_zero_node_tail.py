"""Directed prices for the entire untested angular zero-node equation at the R607 lock."""
import json
from fractions import Fraction as F
from math import isqrt

from r633_new_physical_harmonic_strong_change import dec, exp_upper
from r633_all_untested_high_material_rows import GROUPS, ENERGIES, exp_minus, strong_tail

K=20001
N=3*K
Q=F(1,4096)
DELTA=F(3,4096)
LOW=F(1,80)


def sqrt_hi(x):
    scale=10**130
    return F(isqrt(x.numerator*scale**2//x.denominator)+1,scale)


def root_coercivity():
    rho=dec('.00018')/dec('.005')
    real = dec('.05')-dec('25.61')*rho**2/(1-rho**2)
    assert real > dec('.0167')
    pi=F(355,113)
    t=pi*dec('.00114')/(4*dec('.005'))
    # Alternating elementary evaluations throughout [0,.9].
    tangent=(t-t**3/6+t**5/120)/(1-t*t/2)
    assert tangent<dec('.18102')
    arg=5*t
    co=1-arg**2/2+arg**4/24-arg**6/720
    a=dec('.05')*co
    x=(1-tangent)/(1+tangent)
    assert a*a*x**5>LOW*LOW
    assert LOW-2*dec('3.09')*Q-dec('66.22')*Q*Q>dec('.01098')
    assert (1+Q**2)/dec('.01098')<92
    assert (1+Q**2)/(dec('.05')-2*dec('3.09')*Q-dec('66.22')*Q**2)<21


def recover(s0,s1,s2,s3):
    assert (s0-s1)*N>F(3,2) and (s1-s2)*N>1
    sharp=4*exp_minus(dec('.015')*K)+dec('1.8e-9')*(
        10000*exp_minus(dec('.015')*(K-354))+20000*exp_minus(dec('.015')*K))
    sharp+=500*sum(h*exp_minus(dec('.015')*(K-j)) for g,h in zip(GROUPS,ENERGIES) for j in g)
    assert 49*(1-exp_minus(2*(dec('.015')-3*s0)))>1
    gamma=7*exp_upper(s0*N,300)*sharp
    e=92*gamma
    l1=dec('1.415')*exp_minus((s0-s1)*N)
    l2=dec('1.415')*exp_minus((s1-s2)*N)
    l02=dec('1.415')*exp_minus((s0-s2)*N)
    q=(dec('25.61')+dec('3.09')*Q)*e
    g=(dec('3.09')+dec('21.26')*Q)*e
    v=dec('66.22')*Q*e
    fl=l1*(sqrt_hi(F(N+4,1)/DELTA)*q+sqrt_hi(DELTA*N)*g+sqrt_hi(DELTA/N)*v)
    fl+=(DELTA/N)*strong_tail(K,s1)
    v1=l1*sqrt_hi(DELTA/(4*N))*e
    p1=(fl+dec('3.09')*N*v1)/LOW
    p=l2*p1
    pt=N*p
    vv=l02*sqrt_hi(DELTA/(4*N))*e
    vt=N*vv
    vtt=N*vt
    pp=(strong_tail(K,s2)+2*dec('3.09')*pt+dec('21.26')*vtt+730*p+
        (326+dec('4.06')/(dec('.005')-s2))*vt+dec('66.22')*vv)/LOW
    weight=2*exp_minus((s2-s3)*N)*sqrt_hi(1/(1-exp_minus(6*(s2-s3))))
    slots=[vv,103*p,103*vt,103**2*(pp+dec('1.003')*p),
           103**2*(pt+dec('1.003')*vt),103**2*(vtt+dec('1.003')*p),
           103**2*p,103**2*vt]
    return dict(source=float(gamma), analyticH1=float(e), radialFlux=float(fl),
                strongSource=float(strong_tail(K,s2)), partialStrip=float(s2), finalStrip=float(s3),
                slots=[float(v*weight) for v in slots])


if __name__=='__main__':
    root_coercivity()
    whole=recover(*map(dec,('.00018','.00014','.00010','.000021')))
    negative=recover(*map(dec,('.00114','.00108','.00102','.0009')))
    assert max(negative['slots'])<1.37e-10 and max(whole['slots'])<1e-32
    print(json.dumps(dict(material=whole,negative=negative,realH1=3.413e-57,
               returnedTraceDual=4.10e-55,phaseChange=3.413e-48),sort_keys=True))
