"""The three fixed reference coefficients and the half-order return price."""
from fractions import Fraction as F
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import json
path=Path(__file__).with_name("2026-12-07-e68bc6c3-amplitude-locked-subprincipal-gauge.py")
spec=spec_from_file_location("gauge",path)
gauge=module_from_spec(spec);spec.loader.exec_module(gauge)
d=[F(".006693124823"),F(".006754694398"),F(".091678005965")]
def chord_upper(j):
    a,b=j*gauge.alpha_lo,j*gauge.alpha_hi
    n=(a+F(1,2))//1
    if (b+F(1,2))//1!=n:return F(2)
    x=gauge.pi_hi*max(abs(a-n),abs(b-n))
    # A positive Taylor remainder after the x^9 term bounds sin from above.
    t=x;y=x
    for k in range(1,5):
        t *= -x*x/((2*k)*(2*k+1))
        y+=t
    return min(F(2),2*y)
def up(x,n=9):
    u=10**n; v=-((-x.numerator*u)//x.denominator)
    return f"{v//u}.{v%u:0{n}d}"
def price(J=200):
    J=int(J)
    assert J>=200
    chord=[chord_upper(i) for i in range(1,4)]
    g=2*sum(d); dg=2*sum((i+1)*e for i,e in enumerate(d))
    delta=2*sum(x*y for x,y in zip(d,chord))
    da=2*sum((i+1)*d[i]*chord[i] for i in range(3))
    mean=2*gauge.pi_hi*F(".70254181487")
    a=mean+delta
    G=g+dg/(2*J);D=delta+da/(2*J);A=a+da/(2*J)
    f=1+dg/J**2
    overhead=f**2*da/2+G*D+G**2*delta/(3*J)+2*G*A+G**2*a/J+mean**2/2
    # The illustrative unpriced r gate uses delta_r=.1, L_r=100.
    # Outward sqrt(.1*(.1+100/200)) by a rational supersolution.
    sqrtu=F(".244949")
    out={"cutoff":J,"chosen_sine_coefficients":[str(-2*z) for z in d],
         "gSup":up(g),"gPrimeSup":up(dg),"aMinusMeanSup":up(delta),
         "aPrimeSup":up(da),"modelConjugationFactor":up(f),
         "secondOrderCoefficientOfB2":up(f*f),"secondOrderOverhead":up(overhead),
         "halfOrderOverhead":up(overhead/J)}
    if J==200:
        assert sqrtu*sqrtu>=F(".1")*(F(".1")+F(100,J))
        R=F(".6123940")-overhead/J-f*sqrtu
        assert R>F(".3086")
        out["conditionalRemainingHalfOrderBudgetLower"]="0.3086"
    return out
if __name__=="__main__":print(json.dumps(price(),indent=2))
