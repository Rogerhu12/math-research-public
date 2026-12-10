"""Enclose the negative-band response to a distributed physical pressure source."""
from fractions import Fraction as F
from math import isqrt
import json

def root_upper(x):
    scale=10**22
    return F(isqrt(x.numerator*scale**2//x.denominator)+1,scale)

def upper(x,n):
    s=10**n
    return F((x.numerator*s+x.denominator-1)//x.denominator,s)

def decimal(x):
    y=upper(x,12)
    n=y.numerator*10**12//y.denominator
    return f"{n//10**12}.{n%10**12:012d}"

def row(source,curvature,output):
    s,A,out=map(F,(source,curvature,output))
    x=min(3*s,F('.0054'))
    # Lower integral of Re(Phi_X), sin(v)/v >= 1-v^2/6; pi<22/7.
    image=x*(1-(50*F(22,7)*x)**2/6)/(F('1.977')*F('1.017'))
    assert F('.000005')<A<min(F('.0023749'),image)
    a=(A-F('.000005'))*F('.7654')
    room=a/(6*F('5.74'))-out
    assert 0<room and out<F('.001')
    evalgain=root_upper(1+4/a)
    common=28_000_000*evalgain
    h=common*root_upper(F('1.593')*F('7.278'))/F('1.3')
    p=common*F('5.74')*root_upper(1/(F('1.0019')*F('.612')))
    c=F('6.1');Apt=82
    coeffroom=F('.005')-out
    ya=h/room;yaa=2*h/room**2
    yt=c*ya+Apt*p
    yta=c*yaa+c*ya/coeffroom+Apt*p/room+Apt*p/coeffroom
    st=yta+F('.390')*ya
    tt=yaa+F('.390')*yt
    # Physical Gauss sign is irrelevant to this norm. The pure test angular
    # derivative from the compact type correction is an independent term.
    weak_potential=2+3*F('.79')*20/F('.612')
    adj=F('.79')/F('.242')
    ss=(F('8.217')*tt+2*F('1.476')*st+weak_potential*(h+F('1.6')*yt+F('.75')*ya)+20*adj*(yaa+ya/coeffroom))/F('.242')
    impulse=root_upper(F('1.593')*F('7.278'))*F('1.017')*F('1.977')
    assert impulse<F('6.87') and 20/F('.242')<83
    gains=[h,yt,ya,ss,st,tt,yt,ya]
    return {'physicalSourceWidth':source,'initialCurvatureWidth':curvature,'outputPhysicalWidth':output,
            'terminalCurvatureWidthAtLeast':decimal(a),'inputSquareRootMultiplierUpper':decimal(impulse),
            'propagatedEightPerUnitInput':[decimal(v) for v in gains],'additionalInstantaneousDensityInHss':'83'}
if __name__=='__main__':
    print(json.dumps([row(*v) for v in (('.000021','.000030','0'),('.000021','.000030','.0000003'),('.00114','.00160','.000021'),('.005','.00236','.000045'))],separators=(',',':')))
