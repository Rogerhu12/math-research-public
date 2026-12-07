"""Rational bounds for the complete directional primitive at the locked label."""
import json
from fractions import Fraction as F
from pathlib import Path
import sys

def root_up(v,n):
    scale=10**12
    a,b=0,scale
    while b**n*v.denominator<v.numerator*scale**n:b*=2
    while b-a>1:
        c=(a+b)//2
        if c**n*v.denominator<v.numerator*scale**n:a=c
        else:b=c
    return F(b,scale)

def eu(x):
    return (1-x/256)**(-256)

def up(a, scale=10**12):
    return -((-a.numerator*scale)//a.denominator)/scale

def prices(gap):
    f=F
    inner=f('.00075');outer=f('.00080')
    northa=f('.0018'); northreal=f('.88967364')
    hn1=f('1.172');hn2=f('.215'); hnstrip=f('.00199')
    hn2near=hn2*root_up((hn1/((hnstrip-northa)*hn2))**5,9)
    hnlo=northreal-f('.001')*hn2near
    assert hnlo>f('.820') and outer<hnlo*f('.001')
    ep=f('.00000000004005');m=f('.39464');M=f('2.531')
    # The finite transport, including its c-correction, is holomorphic with real derivative >=m.
    assert f('.0026')<m*f('.008')-ep
    close=ep/m
    err1=close/(f('.0026')-f('.0018'))
    uy=outer/hnlo
    yim=(uy+ep)/m
    xangle=(f('2.55')*yim)
    assert uy<f('.001') and yim<f('.00254') and xangle<f('.0065')
    assert (1+f('.43')*eu(f('.008')))**2*f('.39')<1-f('.43')**2
    assert (1-f('.43')*eu(f('.008')))**2*f('2.55')>1-f('.43')**2
    xvhi=f('2.55')*(1/m+err1)/hnlo
    xvlo=f('.39')*(1/M-err1)/hn1
    assert xvhi<8 and xvlo>f('.13')
    # R497 polynomial bandwidth is <=196 in y. W and C on the larger complex strip are nonzero.
    wlo=f('.995'); whi=f('1.722')
    Wlo=f('.568');Clo=f('.243'); dy=f('7.65')
    K=f('2.477');FF=f('1.885e-9')*eu(196*yim)+2*K*f('8.95940e-11')
    W=f('4.425')*eu(194*yim)+2*f('8.95940e-11')
    pa=f('1.511')*eu(96*yim);angp=f('.512')*eu(97*yim)
    u=abs(f.from_float(gap['absU']))+f('1e-10')
    kabs=abs(f.from_float(gap['kLower']))+f('1e-10')
    km=-f.from_float(gap['kUpper'])-f('1e-11')
    kp=f.from_float(gap['absKPrime'])+f('1e-10')
    assert km>f('.00000227') and kp<f('20.538') and u<f('.39')
    q=(dy*97*angp+u*pa+whi)*root_up(1/Wlo,2)
    qi=root_up(W,2)/(wlo*Clo)
    A=dy*194*f('4.425')*eu(194*yim)/Wlo
    g=u+2*whi*pa*(kabs/wlo**2+FF/Wlo)/Clo
    # The inverse square roots are rounded upward.
    w3WV=whi**3*(2*K*root_up(1/Wlo,2)+3*FF*root_up(1/Wlo**3,2))
    D=q*(kp/(2*km)+g)**2*root_up(1/km,2)/8+w3WV*root_up(1/km,2)/2 +root_up(kabs,2)*qi*A*A/8
    mid=D*8*f('1.561')

    # True roots use their respective virtual extensions; both physical integrals stop after 1e-6.
    t=f('.0001');cut=f('.000001')
    dx=f('.002494')*t/f('.0004')
    assert xangle+dx<f('.0072')
    wmax=f('4.457');wmin=f('.599');qmax=f('2.5');qmin=f('.48')
    qkap=f('21'); qkaplo=f('2.1')
    rootA=3*wmax/(f('.008')-xangle-dx)/wmin
    rootg=f('.4')+wmax/(f('.0004')-t)/wmin+f('2.08')*rootA
    tL=(1+t*qkap/((f('.0004')-t)*qkaplo))/2
    scaledD=qmax*(tL+t*rootg)**2*root_up(1/qkaplo,2)/8
    scaledD+=t*t*f('118')*f('1.6')*wmax*root_up(1/qkaplo,2)/2
    scaledD+=t**3*root_up(qkap,2)*rootA**2/(8*qmin)
    fpbound=scaledD*9
    # The previously measured reachable Jacobian differs from 1 by <.04 on the full time disc.
    assert xvhi*f('1.04')<9
    tau=root_up(t,2);T=root_up(cut,2)
    assert tau*tau==t and T*T==cut
    fp=fpbound*(f(2,3)/T**3+2/(t*T)+2*T/(t*t*(1-T/tau)))
    ce=3/(outer-inner)*(wmax/(2*wmin)+f(5,36)*(8/xvlo+qmax/qmin))
    total=mid+2*fp+ce
    def exp_small(x):
        return (1+x/8192)**(-8192)
    directionA=f('.058405'); singleA=f('.102483')
    aComplex=f(2,3)*total+100; qComplex=total+100
    diagPrime=64000*directionA*root_up(aComplex/directionA,48)
    onePrime=64000*singleA*root_up(qComplex/singleA,48)
    Sobolev={j:up(root_up(directionA*(directionA+diagPrime/j),2)) for j in [11700,32768,65536,262144]}
    return dict(firstPhaseResidualDerivative=up(diagPrime),singleLegResidualDerivative=up(onePrime),
                highHalfSobolevPhaseResidual=Sobolev,outerNormalizedLabelStrip=float(outer),innerNormalizedLabelStrip=float(inner),
                trueNorthDerivativeLower=-up(-hnlo),
                intermediateImaginaryMobiusUpper=up(yim),intermediateImaginaryPhysicalUpper=up(xangle),
                physicalJacobianLower=-up(-xvlo),physicalJacobianUpper=up(xvhi),
                maxInteriorMaterialDensity=up(D,1),integratedInterior=up(mid,1),
                finitePartPerEndpoint=up(fp,1),angularEndpointPrimitive=up(ce,1),
                completeQBound=up(total,1),HankelHalfNorm={j:up(total*exp_small(2*inner*j),10**100) for j in [32768,49152,65536,262144]})

if __name__=='__main__':
    with Path(sys.argv[1]).open() as f: print(json.dumps(prices(json.load(f)),indent=2))
