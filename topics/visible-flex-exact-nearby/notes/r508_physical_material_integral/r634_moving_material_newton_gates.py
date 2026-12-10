"""Directed rational prices for the moving nonlinear material equation."""
from fractions import Fraction as F
from math import factorial
import json


def decimal_up(x, digits=12):
    scale = 10**digits
    n = -(-x.numerator * scale // x.denominator)
    return f"{n // scale}.{n % scale:0{digits}d}"


def main():
    one = F(1)
    r = F(".001")
    c = F(".242")
    exp = one / (1 - 2*r)
    frame = F("13.252")
    p = F("1.530")
    head = frame + r + r*(p+r)
    first_head = 1+p+2*r
    delta = 2*r*exp*frame + exp*(r+r*(p+r))
    first = exp*(2*head + first_head)
    second = exp*(4*head + 4*first_head + 2)
    q = delta/c
    assert q < F(".121") and c-delta > F(".212")
    div = 1-q
    a0 = 1/div
    a1 = (first/c)/div**2
    a2 = (second/c)/div**2 + 2*(first/c)**2/div**3
    n1 = F(6184+54858)
    n2 = F(197420+2*1006524+2007295)
    n0 = 14*F(".79")+r*n1
    # The original Wiener bounds are fourteen times coefficient majorants.
    sup_h = a0*n2/14 + 2*a1*n1/14 + a2*n0/14
    w_h = (1+14*(a0-1))*n2 + 28*a1*n1 + 14*a2*n0
    assert sup_h < 1918000 and w_h < 321100000

    # Principal logarithm on the actual disk and its moving neighborhood.
    # exp(2.51)>sup|C| and exp(2.51)>1/inf Re(-C).
    exp_lo = sum(F("2.51")**i/factorial(i) for i in range(15))
    assert exp_lo > max(F("12.252")+delta, 1/(c-delta))
    assert F("2.51")**2 + F(11,7)**2 < 9
    # For the Wiener logarithm expand log(1+delta C/C_A).
    # Its nonconstant coefficient majorant is at most q/(1-q).
    log_w = 14*(3+q/div)
    assert log_w < 44
    x = exp/(c-delta)
    u = 5+F("1.726")*r
    assert x*u < 24 and x*4 < 19
    assert 14*x*u < 331 and 14*x*(1+log_w) < 3000

    # C2 closed-profile change at a zero, with the full original cap rows.
    norm = 2 / F(".981") / F(".388")
    specific = F(".000311661") + first*F(".000000174")
    kw =  F("2.00153")*F("2.004")
    assert F(".000006")*norm*delta < F(".000000918")
    assert kw*norm*delta < F(".615")
    assert specific < F(".000316725")
    assert F(".000098")*norm*specific < F(".000000164")
    assert kw*norm*specific < F(".0067")

    arithmetic = F(".3846014141606")
    assert 1/arithmetic < F("2.601")
    # For sup strips, (exp(delta)-1)^(-2)*exp(delta)
    # =1/(4*sinh(delta/2)^2)<=delta^(-2).
    assert 2/arithmetic < F("5.201")
    return dict(relativeC=decimal_up(q), absDeltaC=decimal_up(delta),
                closedProfileWhole=decimal_up(kw*norm*delta),
                closedProfileSpecified=decimal_up(kw*norm*specific),
                firstC=decimal_up(first), mixedC=decimal_up(second),
                normalizedDensitySecondSup=decimal_up(sup_h),
                normalizedDensitySecondWiener=decimal_up(w_h),
                movingTransportSup=["24","19/(s-t)"],
                movingTransportWiener=["331","3000/(s-t)"],
                fixedLabelZeroMeanSup="5.201/delta^2",
                fixedLabelZeroMeanWiener="2.601/delta")


if __name__ == "__main__":
    print(json.dumps(main(), sort_keys=True, separators=(",", ":")))
