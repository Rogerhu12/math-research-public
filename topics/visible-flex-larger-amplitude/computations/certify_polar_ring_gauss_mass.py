"""R1378 supplement. Rational curvature, core and Gauss-mass bounds for a polar jet."""
from fractions import Fraction as F
from certify_free_curvature_polar_core import add, bernstein, deriv, mul, scale, value


def verify():
    p = F(".610284844633622")
    a = (1-p)/(1+p)
    R = F(".9502569345206172")
    ell = R*(1+a)
    beta = list(map(F, [".004719097399851495", ".009625000000000002",
                        ".013750000000000002"]))
    om = [1, -1]
    sq = mul(om, om)
    at = [1, a]
    atsq = mul(at, at)
    base = mul(beta, mul(sq, om))
    bstar = (1-p*p)/8
    assert ell < F("1.181")

    def components(B):
        return (mul([0, 2], mul(at, deriv(B))),
                scale(mul(atsq, add(deriv(B), mul([0, 1], deriv(deriv(B))))), -1))

    P0, Q0 = components(base)
    P0 = add([1, -a], P0)
    Q0 = add([a], Q0)
    H = mul([0, 0, 0, 1], sq)
    dP, dQ = components(H)
    lo, hi = F(".9"), F(1)
    assert dQ == scale(mul(atsq, [0, 0, 9, -32, 25]), -1)
    assert value(dQ, 1) == -2*(1+a)**2
    assert value(add(Q0, scale(dQ, bstar)), 1) == 0
    for b in [F(0), F(".15")]:
        P = add(P0, scale(dP, b))
        Q = add(Q0, scale(dQ, b))
        one_minus_slope = add(at, scale(P, -1))
        assert one_minus_slope[0] == 0
        assert min(bernstein(P)) > F(".674")
        assert min(bernstein(one_minus_slope[1:])) > F(".415")
        assert min(bernstein(Q, F(0), lo)) > F(".145")
    assert max(bernstein(dQ, lo, hi)) < 0
    assert max(bernstein(deriv(dQ), lo, hi)) < 0
    assert max(bernstein(deriv(add(Q0, scale(dQ, bstar))), lo, hi)) < -1
    print("m=3, 0<=b<=.15, P>.674, (1+at-P)/t>.415, Q>.145 on t<=.9")

    for bound, cut, claim in [(".11", ".984", ".018"), (".15", ".973", ".014")]:
        t = F(cut)**2
        qmin = min(min(bernstein(add(Q0, scale(dQ, b)), F(0), t))
                   for b in [F(0), F(bound)])
        bmax = max(max(bernstein(add(base, scale(H, b)), F(0), t))
                   for b in [F(0), F(bound)])
        assert qmin > 0 and 1-2*bmax > 0
        assert 4*qmin*(1-2*bmax)/F("1.181")**2 > F(claim)
        print(f"m=3, b<={bound}, v<={cut}, K>{claim}")

    # The same cap polynomial has one transition on the larger design interval.
    outer = F(".87")
    for b in [F(0), F(".5")]:
        P = add(P0, scale(dP, b))
        Q = add(Q0, scale(dQ, b))
        loss = add(at, scale(P, -1))
        assert loss[0] == 0
        assert min(bernstein(P)) > F(".384")
        assert min(bernstein(loss[1:])) > F(".205")
        assert min(bernstein(Q, F(0), outer)) > F(".029")
    assert max(bernstein(dQ, outer, F(1))) < 0
    assert max(bernstein(deriv(dQ), outer, F(1))) < 0
    assert max(bernstein(deriv(add(Q0, scale(dQ, bstar))), outer, F(1))) < 0
    print("m=3, 0<=b<=.5, P>.384, (1+at-P)/t>.205, Q>.029 on t<=.87")
    for bound, cut in [(".3", ".9545"), (".5", ".9455")]:
        width = F(cut)**2/4
        qmin = min(min(bernstein(add(Q0, scale(dQ, b)), j*width, (j+1)*width))
                   for j in range(4) for b in [F(0), F(bound)])
        bmax = max(max(bernstein(add(base, scale(H, b)), j*width, (j+1)*width))
                   for j in range(4) for b in [F(0), F(bound)])
        assert qmin > 0 and 1-2*bmax > 0
        assert 4*qmin*(1-2*bmax)/F("1.181")**2 > F(".015")
        print(f"m=3, b<={bound}, v<={cut}, K>.015")

    # Normalized negative mass = p - min r_s. Its minimizer is the unique zero.
    for m, b, left, right, mlo, mhi in [
        (0, ".102", ".875106732", ".875106734", ".00625018", ".00625020"),
        (0, ".11", ".8502977378", ".8502977385", ".01004744", ".01004746"),
        (3, ".102", ".976512011", ".976512013", ".00108281", ".00108283"),
        (3, ".11", ".970433557", ".970433559", ".00181494", ".00181497"),
        (3, ".15", ".948243120", ".948243123", ".00703612", ".00703615"),
        (3, ".30", ".912081439", ".912081442", ".03539968", ".03539971"),
        (3, ".50", ".894651792", ".894651795", ".07876909", ".07876913"),
    ]:
        b, l, u = F(b), F(left), F(right)
        f = mul([0]*m + [1], sq)
        P1, Q1 = components(f)
        P, Q = add(P0, scale(P1, b)), add(Q0, scale(Q1, b))
        assert value(Q, l) > 0 > value(Q, u)
        bp = bernstein(P, l, u)
        assert min(bp) > 0
        assert F(mlo) < p-max(bp)/(1+a*l) <= p-min(bp)/(1+a*u) < F(mhi)
        print(f"m={m}, b={b}, t* in ({left},{right}), M-/(2pi) in ({mlo},{mhi})")

    for m, low, high in [(0, "19.3842", "19.3843"), (3, "2.47165", "2.47167")]:
        f = mul([0]*m + [1], sq)
        _, Q1 = components(f)
        c = -value(deriv(add(Q0, scale(Q1, bstar))), 1)
        assert c > 0 and F(low) < 4*(1+a)**2/c < F(high)
        print(f"m={m}, quadratic coefficient for M-/(2pi) in ({low},{high})")


if __name__ == "__main__":
    verify()
