"""Directed evaluation of the monotone centered cubic B-spline cumulative distribution."""
from fractions import Fraction
import math
from flint import arb


def directed_cubic_cdf(x):
    if x<=-2:return arb(0)
    if x>=2:return arb(1)
    def endpoint(v):
        if v<=-2:return Fraction(0)
        if v>=2:return Fraction(1)
        if v>0:return 1-endpoint(-v)
        return ((v+2)**4-4*max(Fraction(0),v+1)**4)/24
    # Convert only outward: the subsequent polynomial operates on exact rationals.
    low=math.nextafter(float(x.lower()),-math.inf);high=math.nextafter(float(x.upper()),math.inf)
    if not math.isfinite(low) or not math.isfinite(high):raise ArithmeticError(('nonfinite true spline input',str(x)))
    if not (arb(low)<x and arb(high)>x):raise ArithmeticError(('outward spline endpoints',str(x)))
    a=endpoint(Fraction(low));b=endpoint(Fraction(high))
    if not 0<=a<=b<=1:raise ArithmeticError('invalid cubic probability')
    m=(a+b)/2;rad=(b-a)/2
    return arb(m.numerator)/m.denominator+arb(0,(arb(rad.numerator)/rad.denominator).upper())
