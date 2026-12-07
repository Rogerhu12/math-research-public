"""Positive weight, angular flow and finite material shooting coefficients."""
from fractions import Fraction as F
from math import isqrt
import json
def q(x):return F(str(x))
def rootup(x):
    k=10**30;r=isqrt(x.numerator*k*k//x.denominator)
    return F(r+1,k)
def up(x):
    n=(x.numerator*10**20+x.denominator-1)//x.denominator
    return str(n//10**20)+'.'+str(n%10**20).zfill(20)
def run(m):
    e=q('1e-5');cl=q('.388');cm=q('7.53');wm=q('1.723');wl=q('.6314');T=q('2.55')
    dct=q(1262);P=q('1.512');A=q('.513');M=q('1.142')
    dw=2*e+q('2.00003')*e*T+(1+q('2.00003')*e)*(2*(P+A)*e+2*e*e)
    dc=q('2.00003')*e*(cm+1)+(1+q('2.00003')*e)*(1+P+e)*e
    xt=e/cl
    dy=e*(1/cl+dct/(4*cl*cl))
    dx=e*(2/cl+dct/(cl*cl))
    dwang=2*wm*(P*M+A*cm)
    rW=(dw+dwang*xt)/wl
    dcLog=(dc+dct*xt/4)/(cl-dc-dct*xt)
    # (1-chi)|log((-C(z,Psi))/(-C*(theta)))| including chi(1-chi)<=1/4.
    ll=q('1.5')*rW/(1-rW)+dcLog+dy
    A0=q('.10052')*(1-ll);A1=q('15.1')/(1-ll)
    ratio=rootup(A1/A0);pull=3*m*xt/(1-dx/2)
    loss=ratio*pull
    assert 0<loss<1 and dx<q('.09')
    return dict(absoluteFlow=up(xt),logFlowJacobian=up(dx),absoluteMultiplierExponent=up(dy),logPrincipalWeightChange=up(ll),relativeDistortion=up(loss),inverseUpper=up(1/(A0*(1-loss))))
if __name__=='__main__':print(json.dumps({m:run(m) for m in [3,7]},indent=2))
