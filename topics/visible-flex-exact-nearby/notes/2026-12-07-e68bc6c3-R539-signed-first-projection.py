"""Use the actual first left singular test on the omitted two parameters and the complete source."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import json
import sys
D=lambda x:F(str(x))
Q=10**46
def up(x):return F(-(-x.numerator*Q//x.denominator),Q)
def down(x):return F(x.numerator*Q//x.denominator,Q)
def upper_root(x):return F(isqrt(-(-x.numerator*Q*Q//x.denominator))+1,Q)
def lower_root(x):return F(isqrt(x.numerator*Q*Q//x.denominator),Q)
def hyp(*a):return upper_root(sum(x*x for x in a))
def show(x):
    K=10**26;n=-(-x.numerator*K//x.denominator);return f'{n//K}.{n%K:026d}'
def price(run,mode):
    j=0 if mode==3 else 1
    pick=lambda x,y: D((x,y)[j])
    r=run['newFrames'][j];p=run['result'][j]
    assert r['m']==p['m']==mode and r['leftHash']==p['leftHash'] and r['rightHash']==p['rightHash']
    # The scalar R501 normalization transfer is included once in each directional residual.
    alpha=pick('.304343','.366012');beta=pick('.004130','.004601');sigma=D(r['sig'][0])
    gram=max(map(D,r['gramDeviation']))+D('1e-11')
    def defect(i):
        z=D(r['zeroNodalDerivativeDualUpper'][i])
        f=sum(D(r[k][i]) for k in ('physicalBulkUpper','twoPrincipalEndpointResidualUpper','additionalTruePolarUpper'))+alpha*z+D('2e-12')
        h=hyp(*[D(abs(x[i]))+D(y[i]) for x,y in zip(r['nominalScalarRows'],r['scalarRowsError'])])
        return hyp(f,h+(beta*z if i>=2 else 0)+D('2e-12'))+D('4.283e-8')
    eR,eL=defect(0),defect(2)
    g=pick('.00261975141','.00131039400');s=pick('.00036448590','.00060676000')
    high=(g*eL+sigma*eR)/(g*g-sigma*sigma)
    low=lower_root(1-gram-high*high)
    normTrial=pick('1.240e-10','1.127e-10')
    n=3*mode;interp=1+upper_root(D(1+n*n))/(D(1449)*D('3.14'))
    pair=D(abs(p['signedTrueLeftPairMid'][0]))+D(p['signedTrueLeftPairRadius'][0])+D('3e-23')
    # exact pairing with the Schur functional of f minus B applied to the nodal trace of the given trial
    signed=pair+(sigma*upper_root(1+gram)+eL)*interp*normTrial
    zv=pick('5.36e-13','5.36e-13')
    az=pick('.09738','.09294')
    s0=1/(D(1449)*D('3.14'));hz=upper_root(1+(1+n*n)*s0*s0)
    total=pick('1.220455e-12','1.223650e-12')+alpha*zv
    projection=(signed+high*total)/low
    node=hyp(projection/s,total/g)
    old=(1+hz*hyp(alpha,beta))*node+hz*zv/az
    seed=hyp(pick('1.336287e-11','1.212663e-11'),D('1.483e-14'))
    gap=pick('.000098','.000184');inv=pick('8452.69','7000.82')
    shell=pick('5.628e-10','4.644e-10')
    extra=pick('1.176e-16','1.110e-16')+D('4e-16')+D('1e-15')
    full=seed+shell+(1+inv*gap)*old+inv*(extra+gap*seed)
    return {key:show(v) for key,v in dict(right=eR,left=eL,highComponent=high,leftPair=signed,exactFirstProjection=projection,
              condensedTotal=total,condensedCorrection=node,wholeR512TrialError=old,wholeR540Correction=full).items()}
if __name__=='__main__':
    src=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('2026-12-07-e68bc6c3-R487-specific-material-newton-receipt.json')
    p=json.loads(src.read_text());print(json.dumps([{'m':m,**price(p,m)} for m in (3,7)],indent=2))
