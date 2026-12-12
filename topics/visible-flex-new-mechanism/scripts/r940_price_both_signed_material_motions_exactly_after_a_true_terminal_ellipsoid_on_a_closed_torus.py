"""Exact signed material motion of a rational endpoint under a positive rational world Gram."""
from fractions import Fraction as F
from math import isqrt
import numpy as np


def determinant(A):
    return sum(A[0, j] * (A[1, (j+1)%3] * A[2, (j+2)%3]
                           - A[1, (j+2)%3] * A[2, (j+1)%3]) for j in range(3))


def radical_sign(a, b, d):
    """Sign of a+b*sqrt(d), including the algebraic equality case."""
    if d <= 0:
        raise ValueError('the terminal spatial form must be positive definite')
    sa = int(a > 0) - int(a < 0)
    sb = int(b > 0) - int(b < 0)
    if not sb or sa == sb:
        return sa
    if not sa:
        return sb
    gap = a*a - b*b*d
    return sa * (int(gap > 0) - int(gap < 0))


def moments(X, Y, weights):
    w = np.array([F(int(v)) for v in weights], dtype=object)
    if any(v != int(v) for v in weights) or any(v < 0 for v in w) or sum(w) <= 0:
        raise ValueError('marker weights do not define a probability measure')
    w = w / sum(w)
    X = np.array(X, dtype=object)
    Y = np.array(Y, dtype=object)
    x = X - w @ X
    y = Y - w @ Y
    return ((x*w[:, None]).T @ x, (y*w[:, None]).T @ y, (y*w[:, None]).T @ x)


def certificate(C, P, component):
    """Return the sum of endpoint variances and an exact strict upper-support test."""
    if component not in (-1, 1) or not np.array_equal(P, P.T):
        raise ValueError('invalid signed problem')
    X, Y, H = C
    detp = determinant(P)
    if P[0, 0] <= 0 or P[0, 0]*P[1, 1]-P[0, 1]**2 <= 0 or detp <= 0:
        raise ValueError('the terminal world form is not positive')
    M = H.T @ P @ H
    t = np.trace(M)
    b = (t*t-np.trace(M@M))/2
    u = component * determinant(H)
    base = np.trace(X) + np.trace(P@Y)

    def support_below(z):
        if z <= 0 or 6*z*z < 2*t:
            return False
        # All four quaternion eigenvalues are real. Nonnegative translated
        # coefficients and a positive constant are equivalent to all roots < z.
        if radical_sign(4*z**3-4*t*z, -8*u, detp) < 0:
            return False
        return radical_sign(z**4 - 2*t*z*z + t*t - 4*b, -8*u*z, detp) > 0
    return base, support_below


def priced_sign(C, P, component, diameter, bits=40):
    base, support_below = certificate(C, P, component)
    def exceeds(q):
        return support_below((base-diameter**2*q*q)/2)
    lo, hi = 0, 1 << bits
    while exceeds(F(hi, 1 << bits)):
        hi *= 2
    while hi-lo > 1:
        mid = (hi+lo)//2
        if exceeds(F(mid, 1 << bits)):
            lo = mid
        else:
            hi = mid
    return dict(squared_test=exceeds(F(3, 10)), lower=lo, upper=hi, denominator=1 << bits)


def marked_endpoint_data(cert, K0, K1, witness):
    cache = {}
    def point(i, sample):
        q = tuple(float(v) for v in sample)
        key = (i, q)
        if key not in cache:
            cache[key] = cert.exact_point((K0, K1)[i], q)
        return cache[key]
    result = []
    for section in witness['weighted']:
        q = [witness['points'][j] for j in section['labels']]
        result.append(moments([point(0, z) for z in q], [point(1, z) for z in q], section['weights']))
    a, b = [point(1, z) for z in witness['proof']['terminal_pair']]
    return result, np.array(a, dtype=object)-np.array(b, dtype=object)


def exact_world_form(weights, axes, unit):
    P = np.array([[F(int(i==j)) for j in range(3)] for i in range(3)], dtype=object)
    for v, e in zip(weights, axes):
        f = F(int(v), int(unit))
        e = [int(z) for z in e]
        n = sum(z*z for z in e)
        for i in range(3):
            for j in range(3):
                P[i, j] += f * (int(i==j)+F(e[i]*e[j], n))
    return P


def endpoint_window(data, P, diameter):
    pairs, chord = data
    signs = [priced_sign(C, P, sign, diameter) for sign, C in zip((1, -1), pairs)]
    terminal = chord @ P @ chord
    denominator = 1 << 44
    numerator = isqrt(terminal.numerator * denominator**2 // terminal.denominator)
    image = (F(numerator, denominator)-diameter)/2
    return dict(valid=all(row['squared_test'] for row in signs) and image>0,
                signed=signs, image_lower=[image.numerator, image.denominator])


def check_algebra():
    I = np.array([[F(int(i==j)) for j in range(3)] for i in range(3)], dtype=object)
    for P, H, plus, minus in [
            (I,I,F(3),F(1)), (4*I, I, F(6),F(2)),
            (I,np.diag([F(-1),F(2),F(3)]),F(4),F(6)),
            (I,np.diag([F(0),F(1),F(2)]),F(3),F(3)),
            (I,0*I,F(0),F(0))]:
        for sign, answer in ((1, plus),(-1, minus)):
            _, below = certificate((I,I,H),P,sign)
            if below(answer) or not below(answer+F(1, 2**95)):
                raise ArithmeticError('failed an exact quaternion threshold test')
    if radical_sign(-F(3), F(1), F(9)) or radical_sign(F(3), -F(1), F(10)) >= 0:
        raise ArithmeticError('failed an exact radical sign')
