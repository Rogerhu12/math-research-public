"""Exact scalar checks for the positive cutoff and true negative continuation."""
from fractions import Fraction
from math import factorial


def q(value):
    return Fraction(str(value))


def root_bounds(value, degree):
    """Outward rational nth roots by integer bisection on a fixed grid."""
    assert value >= 0 and degree in (2, 3)
    scale = 10**20
    target = value.numerator * scale**degree
    denominator = value.denominator
    lo, hi = 0, scale
    while denominator * hi**degree <= target:
        hi *= 2
    while lo+1 < hi:
        mid = (lo+hi)//2
        if denominator * mid**degree <= target:
            lo = mid
        else:
            hi = mid
    return Fraction(lo, scale), Fraction(hi, scale)


def lower(value, degree):
    return root_bounds(value, degree)[0]


def upper(value, degree):
    return root_bounds(value, degree)[1]


def exp_upper(value):
    assert 0 <= value < 1
    n = 32
    return (sum(value**j / factorial(j) for j in range(n))
            + value**n / factorial(n) / (1 - value/(n+1)))


def main():
    P, tau, rho = q(".000040"), q(".000011"), q(".045")
    xmin, xmax = q(".2383968742994"), q(".2383968743003")
    assert Fraction(2147184947341121,9007199254740992) < xmin-tau
    assert xmax+P < Fraction(4295308144604611,18014398509481984)
    X, c = q(".000007141"), q(".238")
    mu, sigma = q(8), q(16)
    U, V, m, nv = q(".651"), q("1.851"), q("1.141"), q(".701")
    beta, gamma, slope, kk = q(".211"), q("1.12"), q("6.001"), q(".00245")
    assert 61*P < kk
    assert q("1.11957") * (q("1.0679")-q("0.00001")) > 1
    assert gamma*m < 2
    assert m+gamma*beta*(1+U**2+kk*V**2)*m < 50
    assert q(2)/3*lower(q(59),2) > 5
    assert upper(q(61),2) < mu
    assert (18000+61*50)/(2*lower(q(59),2)) < 1400
    assert beta*(U**2+kk*(2*m*nv+nv**2)) < q(".1")
    for body in (U,V):
        assert beta*(1+U**2+kk*V**2+2*(body+q(".393")*slope)*max(U,kk*V)) < 3
    assert gamma*slope*q(".000000006668")+q(".000000012") < q(".0000002")
    flow = q("1.001")
    assert exp_upper(q(".1")*P)<flow
    b = Fraction(5,3)
    assert 2*c*(1+q(3)/2) < q("1.2")
    assert 2*q(".476")+2*c*(b+3)+8*q(".476")+q("14.4") < q("21.5")
    assert 2*q(".952")+b*(b+5)*q("1.2")+8*q(".952")+q("17.136") < q("40.3")

    sp, sm = upper(P,2), lower(P,2)
    N = 3*X+q(".0000002")
    ystar = 6*c*upper(rho/5,3)
    assert ystar < q(".298")
    A = (q("1.2")*(N+q(".1")*X*(1+4+b))
         + mu*ystar*(N+q(".1")*X*(2+4+b)) + 1400*X*ystar
         + 8*c*sigma*X/(lower(q(5),3)*lower(rho**2,3)))
    B = flow*((q(".476")*N+q("21.5")*q(".1")*X
               +(q(".952")*N+q("40.3")*q(".1")*X)*mu*sp
               +q(".952")*1400*X*sp)/5
              +16*c*sigma*X*P*sp/(lower(q(5),3)*lower(rho**5,3)))
    assert A < q(".00408") < q(".0041")
    assert B < q(".0000178") < q(".000018")
    top = flow*X*(q(".476")+q(".952")*mu*sp)/(5*P*sm)
    assert top < q("2.97")

    q0 = lower(q("49.16"),2)
    b0 = q(9)
    Jtop = tau*(3*b0/(4*q0)+q("1.30"))*q("2.97")
    assert Jtop < q(".000074")
    coef = 3*(3*b0/(2*q0)*upper(q(2),3)+q("1.30"))/lower(b0**2,3)
    assert coef < q("2.59")
    Jvol = q("2.59")*upper(q(".0041")**2*q(".000018"),3)*2*sp
    assert Jvol < q(".000022")
    J = q(".000096")
    assert Jtop+Jvol < J

    st, lt = upper(tau,2), lower(tau,2)
    e85 = exp_upper(q(".85"))
    pr = q(".724")*e85
    assert pr < q("1.695")
    impulse = X/(q0*lt)+340*X*st/q0
    mean, F, F1 = q(".000000003424"), q(".0000000485"), q(".0000187")
    base = X+pr*impulse+q("1.695")*mean+q(".0000013")
    assert base < q(".000531")
    H = base+pr*J
    assert H < q(".000695")
    v = (mean+upper(q(".005"),2)*F+e85*(impulse+J)
         +(e85-1)*mean+q("1.724")*q(".005")*e85/q0*(170*F+30*F1))
    assert v < q(".0011")
    cut = q(".2333968743003")
    strict = 25*(q(".000695")+q("1.44")*upper(cut,2)*F)
    assert strict < q(".0174")
    assert q(".0174")/q(".5338") < q(".033")
    for key,value in (("top slope",top),("source mass",A),("scaled source slope",B),
                      ("top cost",Jtop),("volume cost using displayed bounds",Jvol),
                      ("shell",H),("even shell",v),("strict",strict)):
        print(f"{key}: {float(value):.12g}")
    print("all comparisons passed with rational upper and lower enclosures")


if __name__ == "__main__":
    main()
