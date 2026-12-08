"""Directed comparison between the exact R607 foot density and the signed R497 trial."""
from fractions import Fraction as F
from math import isqrt
import json
from pathlib import Path

def Q(x): return F(str(x))
def expu(x):
    assert 0<=x<100
    v=F(1); a=F(1)
    for k in range(1,241):
        a*=x/k;v+=a
    return v+a*x/241/(1-x/242)
def sqrtu(x):
    scale=10**32
    return F(isqrt(x.numerator*scale**2//x.denominator)+1,scale)

def check(label):
    A=json.loads(label.read_text())["phase"]["physicalOutputLabel"]
    l0=sum(3*(j+1)*abs(F.from_float(a)) for j,a in enumerate(A))
    l1=sum(3*(j+1)**2*abs(F.from_float(a)) for j,a in enumerate(A))
    assert l0<Q('.137096') and l1<Q('.184295')
    # Extend the exact reference residual to the wider R567/R575 strip.
    # exp(256*.07158)<1e8 and the true baseline speed is <510 there.
    assert expu(256*Q('.07158'))<10**8
    assert (Q('2.816')+Q('3.827')*Q('2.945')*Q('1.112'))/Q('.0312')<510
    M=Q('21991')*10*10**8
    N=726;r=Q('.07158')
    # exp(-Nr) bound via positive Taylor lower sums; no directed inversion ambiguity.
    def expl(x):
        a=v=F(1)
        for k in range(1,241):a=a*x/k;v+=a
        return v
    gap=1-1/expl(r)
    tau=2*(2*N+1+1/gap)*M/(gap*expl(N*r))
    baseline=(N*Q('1.800271e-6')+tau)/Q('.542227')
    assert baseline<Q('.00246')
    # Sum both positive and negative Fourier weights without assuming an
    # angular point evaluation has norm one. q is the entire scalar change.
    L=Q('1.561');rho=Q('.007');xi=Q('1.7e-7');eta=Q('8.449e-13')
    # cosh(j*rho) is enclosed by geometric recurrence using exp(rho)
    # above and 1/exp(rho) above, both on the positive real axis.
    ep=expu(rho);en=1/expl(rho)
    # Avoid raising huge rational denominators to 354: dyadic outward bases.
    scale=10**16
    ceil=lambda x:F(-(-x.numerator*scale//x.denominator),scale)
    ep,en=ceil(ep),ceil(en)
    cp=cn=F(1);D=F(1)
    for j in range(1,355):
        cp=ceil(cp*ep);cn=ceil(cn*en);D+=(cp+cn)**2/2
    K=sqrtu(L*D); E=K*Q('1.346e-13')
    ell=F(7,2048);T=Q('.0142')
    def slot(t,der,pulse):
        return L*Q(t)+(1062 if der else 1)*E+xi*T*pulse
    v=slot('2.866986e-12',False,ell**2*Q('2.5'))
    p=slot('3.529710e-11',False,ell*Q('2.5'))
    a=slot('1.306350e-12',False,ell**2*Q('.85'))
    ra=slot('8.014091e-11',True,ell*Q('.85'))
    aa=slot('4.448938e-11',True,ell**2*Q('3.4'))
    g=L*Q('1.236')*eta+T*ell**2*xi
    gp=L*Q('24.2')*eta+T*ell*xi
    iw=1/Q('.898');CF=Q('.45');UB=Q('1.004')
    dm=Q('1.000001')*(2*Q('1.475')*g+iw**2*(ra+UB*a+gp*(Q('.707')*Q('1.73')+Q('.00001'))))
    dc=Q('1.000001')*(2*Q('13.251')*g+iw**2*(aa+UB*p+gp*(Q('1.529')*Q('1.73')+Q('.00001'))))
    dw=2*v+Q('1.000001')*(2*g*(Q('1.53')**2+Q('.71')**2)+(Q('3.06')+Q('.00001'))*p*iw+(Q('1.42')+Q('.00001'))*a*iw)
    dn=2*eta*Q('45.458')+2*xi*Q('.076398')
    # |sqrt(W)|<2.699, Re sqrt(W)>.78; extend c by zero at nonshared turns.
    dvel=dm/CF+Q('1.475')*dc/CF**2+Q('2.699')*iw/CF*dn+Q('3.827')*(
        dw*iw/(2*Q('.78')*CF)+Q('2.699')*iw*(Q('1.000001')*g/CF+dc/CF**2))+55*Q('1e-11')
    logjac=baseline+3*dvel*(1/rho+Q('35.591')/Q('.542227'))
    displ=Q('1.800271e-6')+3*Q('5.254634')*dvel
    # New density includes transported endpoint labels and both exact
    # real conjugacies; H0' is evaluated at the BARE northern foot.
    shift=displ+Q('4.2e-8')
    labelhi=Q('1.007342')*Q('1.005902')*Q('1.000021')*Q('1.000007')*expu(Q('.184295')*shift/Q('.86290'))
    labello=Q('.9926651')*Q('.994111')*(1-Q('.000021'))*(1-Q('.000007'))/expu(Q('.184295')*shift/Q('.86290'))
    gain=expu(2*logjac)*labelhi**2
    floor=labello**2/expu(2*logjac)
    assert dvel<Q('.00000129') and logjac<Q('.00327') and Q('.966')<floor<gain<Q('1.034')
    return {k:float(x) for k,x in dict(derivativeResidualTail=tau,baselineLog=baseline,angularEvaluation=K,
        deltaM=dm,deltaC=dc,deltaW=dw,deltaRootSpeed=dn,velocity=dvel,logJacobian=logjac,
        position=displ,labelUpper=labelhi,labelLower=labello,densityLower=floor,densityUpper=gain).items()}

if __name__=='__main__':
    print(json.dumps(check(Path(__file__).resolve().parents[1]/'2026-12-06-e68bc6c3-amplitude-anchored-physical-foot-receipt.json')))
