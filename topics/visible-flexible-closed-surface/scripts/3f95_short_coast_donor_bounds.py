"""Directed terminal slope and regularity bounds for the W585 negative-to-flat transition."""
import importlib.util
import json
import math
from pathlib import Path
from mpmath import iv
s=importlib.util.spec_from_file_location('old',Path(__file__).with_name('3f95_short_accelerated_bounds.py'))
old=importlib.util.module_from_spec(s);s.loader.exec_module(old)


def check():
    prior=old.verify();iv.dps=55;I=iv.mpf
    a=I('.4');d=I('.006');eps=I('1e-8');f0=1+I('.01')*a**4;v0=I('.04')*a**3;c0=I('.12')*a**2
    ci=(4-c0)/d;fa=f0+v0*d+c0*d*d/2+ci*d**3/6;va=v0+c0*d+ci*d*d/2;mu=iv.sqrt(4/fa)
    def state(z):
        ch=(iv.exp(mu*z)+iv.exp(-mu*z))/2;sh=(iv.exp(mu*z)-iv.exp(-mu*z))/2
        return fa*ch+va*sh/mu,fa*mu*sh+va*ch
    def finalv(z):
        f,v=state(z);return v+mu**2*f*eps/2
    native=I(6124895493223875)/36028797018963968
    def bracket(target):
        lo=I('.037');hi=I('.040')
        assert finalv(lo)<target<finalv(hi)
        for _ in range(41):
            mid=(lo+hi)/2
            if finalv(mid)<target:lo=mid
            elif finalv(mid)>target:hi=mid
            else:raise ArithmeticError('Insufficient precision')
        return I([lo.a,hi.b])
    t=I([bracket(I('.17')).a,bracket(native).b])
    f,v=state(t);fb=f+v*eps+mu**2*f*eps**2/3
    minr=I('.16');maxr=1/I('.63');M=I(prior['M'][1])
    rv=(maxr-minr)*I('1.875')/I('.008')+I('.0173')*I('1.875')/I('.015')+I('.2744')*I('1.875')/I('.030')
    Aw=2*maxr*rv/minr*iv.exp(iv.ln(f)*(2+4*mu**2*M*M))
    H0=mu*M;H=I('3.34');Ah0=mu*Aw/2
    am=I('.18');Ab=I(10000)
    assert H0*iv.exp(am*(1+H**2)*eps)<H and Ah0*iv.exp(am*(2+4*H**2)*eps)<Ab
    dq=eps*(Ab+am*I('1.67')*(1+H*H));db=eps*(mu*Ab+am*H*(1+H*H))
    assert minr-dq>I('.1598') and M+dq<I('1.67') and dq<I('.000101') and db<I('.000201')
    def flat(x,y):
        return (1+mu**2*(x-y)**2/4)/((x+y)/2)
    flat0=max(flat(x,y).b for x in (minr,M) for y in (minr,M))
    bp=mu*(M-minr)/2
    kp=flat0+(flat0*dq+2*bp*db+db*db)/(minr-dq)
    kn=mu*mu*(M+dq)
    assert kp<I('6.26') and kn<I('6.64')
    bu=Ab/(minr-dq);ell=I('.000002')
    assert fb-ell*bu>I('.87')
    # Q²+b² rho_c²=(1+b²)rho², so the sole coast curvature rescales by f_e/D.
    coastK=kp*fb/(fb-ell*bu)
    assert coastK<I('7.17')
    # Add both final pieces to the complete surface estimates, keeping unrounded parents.
    olde=I('.020985');oldc=I('.2301');oldz=I(prior['heightDeficit'][1])
    end_length=eps+ell
    x=I('6.25')*(oldc+2*olde)/2
    factor=iv.atan2(x,iv.sqrt(1-x*x))/x
    chord=I('1.098166')*factor*(oldc+2*iv.sqrt(olde**2+(oldz+end_length)**2))
    assert chord<I('.35739') and I(prior['dr'][1])+end_length<olde
    assert I(prior['support'][0])-(1+I('1.5')*I('7.149'))*end_length>I('.4478')
    vals=dict(accelerationCoastLength=t,flatBeginning=a+d+t+eps,flatBeginningRadius=fb,flatSlope=I('.17'),nativeDyadicSlope=native,
              initialWeightedDerivative=Aw,descendingWeightedDerivative=Ah0,db=db,dq=dq,flatUpper=kp,negativeUpper=kn,
              coastLength=ell,coastUpper=coastK,angularDerivativeB=bu,completeShortGeodesic=chord)
    return {n:[math.nextafter(float(x.a),-math.inf),math.nextafter(float(x.b),math.inf)] for n,x in vals.items()}

if __name__=='__main__':print(json.dumps(check(),indent=2))
