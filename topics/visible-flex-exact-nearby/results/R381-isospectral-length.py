"""Dyadic interval certificate for the signed-weight transform at epsilon=-24/5.

The normalized meridional height multiplier is 43/100. Only integer operations,
Fraction and isqrt are used. All endpoints are rounded outwards.
"""
from fractions import Fraction
from math import factorial, isqrt

D = 1 << 150


class Box:
    def __init__(self, lo, hi=None):
        self.lo = lo
        self.hi = lo if hi is None else hi

    @staticmethod
    def point(x):
        v = Fraction(x) * D
        return Box(v.numerator // v.denominator, -(-v.numerator // v.denominator))

    def __add__(self, b):
        return Box(self.lo + b.lo, self.hi + b.hi)

    def __sub__(self, b):
        return Box(self.lo - b.hi, self.hi - b.lo)

    def __mul__(self, b):
        e = (self.lo * b.lo, self.lo * b.hi, self.hi * b.lo, self.hi * b.hi)
        return Box(min(e) // D, -(-max(e) // D))

    def __truediv__(self, b):
        assert b.lo > 0
        return self * Box(D * D // b.hi, -(-D * D // b.lo))

    def square(self):
        hi = max(self.lo**2, self.hi**2)
        lo = 0 if self.lo <= 0 <= self.hi else min(self.lo**2, self.hi**2)
        return Box(lo // D, -(-hi // D))

    def sqrt(self):
        assert self.lo >= 0
        u = self.hi * D
        top = isqrt(u)
        return Box(isqrt(self.lo * D), top + (top * top < u))


def horner(coeff, x):
    v = coeff[-1]
    for z in reversed(coeff[:-1]):
        v = z + v * x
    return v


def centered_error(rad):
    z = Box.point(rad)
    return Box(-z.hi, z.hi)


def main():
    point = Box.point
    zero, one = point(0), point(1)
    eps = point(Fraction(-24, 5))
    height = point(Fraction(43, 100))
    n = 6000
    dt = point(Fraction(3, n))
    nterms = 51
    coeff = [Fraction(1)]
    for k in range(nterms):
        a = -Fraction(9, 2) * coeff[k]
        if k:
            a += 81 * coeff[k - 1]
        coeff.append(a / ((2*k+1)*(2*k+2)))
    penv = [point(x) for x in coeff]
    dpenv = [point(k*coeff[k]) for k in range(1, nterms+1)]
    L = nterms + 1
    lead = Fraction(9, 2)**L / factorial(L)
    rem = centered_error(lead / (1-Fraction(9, 2*(L+1))))
    rem_d = centered_error(L*lead / (1-Fraction(9, 2*L)))
    expcoeff = [point(Fraction(1, factorial(k))) for k in range(24)]
    exp_rem = centered_error(2*Fraction(9, 16)**24 / factorial(24))

    def exponential(t):
        # Taylor remainder for exp(z), |z| <= 9/16, exp(|z|)<2.
        z = point(Fraction(-1,16)) * t.square()
        x = horner(expcoeff, z) + exp_rem
        for _ in range(5):
            x = x.square()
        return x

    def curve(t, e, integral):
        v = t.square() * point(Fraction(1,9))
        w = horner(penv, v) + rem
        wp = t * point(Fraction(2,9)) * (horner(dpenv, v) + rem_d)
        d = wp/w
        I = (t*e + integral) * point(Fraction(1,4))
        L0 = I - t*e*point(Fraction(1,2))
        v = d + point(2)*t
        L1 = I - e*v*point(Fraction(1,3))
        L0p = t.square()*e
        L1p = e*v.square()*point(Fraction(1,3))
        E, A, B = one+eps*I, one+eps*L0, one+eps*L1
        assert min(E.lo,A.lo,B.lo) > 0
        r = A/(B*w)
        rprime = r*(eps*L0p/A-eps*L1p/B-d)
        yprime = height*(E/(B*w)).square()
        return (rprime.square()+yprime.square()).sqrt(), r, w, d, I, rprime, yprime, w*B/E

    def arc(t, state):
        speed,r,w,d,I,rprime,yprime,wt = state
        p = point(Fraction(10,3))
        x = height*rprime/yprime
        negK = height.square()*(point(Fraction(1,2))-t.square())*wt.square().square()/(height.square()+x.square()).square()
        cosine = (one-(p*rprime/speed).square()).sqrt()
        return p*negK.sqrt()*speed/cosine, negK*p*r/cosine

    integral, length, loss = zero, zero, zero
    left_e = exponential(zero)
    for i in range(n):
        tl, tr = point(Fraction(3*i,n)), point(Fraction(3*(i+1),n))
        t = Box(tl.lo,tr.hi)
        right_e = exponential(tr)
        e = Box(right_e.lo,left_e.hi)
        next_integral = integral + dt*e
        integral_cell = Box(integral.lo, next_integral.hi)
        state = curve(t,e,integral_cell)
        length = length + dt*state[0]
        if i < 140:
            loss = loss + dt*arc(t,state)[0]
        if i == 139:
            _, curvature = arc(tr,curve(tr,right_e,next_integral))
            assert curvature.lo > 18*D and loss.hi < point(Fraction(18,100)).lo
        left_e, integral = right_e, next_integral
    _, r3, w3, d3, I3, _, _, _ = curve(point(3),left_e,integral)
    assert w3.lo > 9*D and D < d3.lo <= d3.hi < 6*D
    assert I3.lo > point(Fraction(156,1000)).hi and I3.hi < point(Fraction(158,1000)).lo
    assert left_e.hi < point(Fraction(1,10**7)).lo
    # Analytic tail bounds in the accompanying proof: radius decreases to
    # zero, 0< E/B<3/2 and w(t)>=w(3)exp(t-3).
    tail = r3 + height*point(Fraction(9,8))/w3.square()
    half = length+tail
    assert half.hi < point(Fraction(146,100)).lo
    print("cells",n,"dyadic_digits",150)
    print("upper_micro_meridian_0_3", -(-length.hi*10**6//D))
    print("upper_micro_positive_tail", -(-tail.hi*10**6//D))
    print("upper_micro_half_length", -(-half.hi*10**6//D))
    print("upper_micro_material_arc_loss", -(-loss.hi*10**6//D))
    print("lower_milli_absolute_meridional_curvature", curvature.lo*1000//D)


if __name__ == '__main__':
    main()
