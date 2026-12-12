"""Test inequality of exact enclosed volumes of periodic cardinal-quintic control nets."""
import math
import numpy as np

PRIME = 65521
DEGREE = 14


def quadrature():
    """A Newton-Cotes rule exact through degree 14 in the prime field."""
    p = PRIME
    xs = [i * pow(DEGREE, -1, p) % p for i in range(DEGREE + 1)]
    aug = [[pow(x, j, p) for x in xs] + [pow(j + 1, -1, p)]
           for j in range(DEGREE + 1)]
    for i in range(len(xs)):
        k = next(k for k in range(i, len(xs)) if aug[k][i] % p)
        aug[i], aug[k] = aug[k], aug[i]
        inv = pow(aug[i][i], -1, p)
        aug[i] = [v * inv % p for v in aug[i]]
        for k in range(len(xs)):
            if k != i:
                amount = aug[k][i]
                aug[k] = [(v - amount * w) % p for v, w in zip(aug[k], aug[i])]
    weights = [row[-1] for row in aug]
    for j in range(DEGREE + 1):
        if sum(w * pow(x, j, p) for w, x in zip(weights, xs)) % p != pow(j + 1, -1, p):
            raise ArithmeticError('the rational cubature moments did not reproduce')
    return weights


def basis(station, order):
    """Evaluate the six centered cardinal B-splines or their cell-coordinate derivatives."""
    p = PRIME
    degree = 5 - order
    inv = pow(math.factorial(degree) * DEGREE ** degree, -1, p)
    row = []
    for offset in range(-2, 4):
        result = 0
        for j in range(7):
            numerator = station + (3 - j - offset) * DEGREE
            if numerator > 0:
                result += (-1) ** j * math.comb(6, j) * pow(numerator, degree, p)
        row.append(result * inv % p)
    if sum(row) % p != int(order == 0):
        raise ArithmeticError('the periodic cardinal basis lost its partition of unity')
    return row


def combine(data, coefficients, axis):
    return sum(v * np.roll(data, 2 - i, axis=axis)
               for i, v in enumerate(coefficients)) % PRIME


def volume(controls, denominator):
    """Return the residue of the true signed geometric volume, with either orientation."""
    p = PRIME
    if denominator % p == 0:
        raise ValueError('integer coordinate denominator is not invertible')
    a = np.asarray(controls)
    if a.ndim != 3 or a.shape[-1] != 3 or a.dtype.kind not in 'iu':
        raise ValueError('expected a two-dimensional net of integer spatial triples')
    a = (a % p).astype(np.int64)
    weights = quadrature()
    b0 = [basis(i, 0) for i in range(DEGREE + 1)]
    b1 = [basis(i, 1) for i in range(DEGREE + 1)]
    result = 0
    for i, wi in enumerate(weights):
        base = combine(a, b0[i], 0)
        dx = combine(a, b1[i], 0)
        for j, wj in enumerate(weights):
            value = combine(base, b0[j], 1)
            tx = combine(dx, b0[j], 1)
            ty = combine(base, b1[j], 1)
            cross = np.cross(tx, ty) % p
            determinant = (value * cross).sum(axis=2) % p
            result = (result + wi * wj * int(determinant.sum(dtype=np.int64))) % p
    return result * pow(3 * (denominator % p) ** 3, -1, p) % p

def verify_volume_rule():
    # For X=(A(u)R(v),B(u)R(v),D(v)), the integral splits into
    # [integral (AB'-BA')][integral R^2 D']/2. Independent exact
    # cell polynomial integration gives the two residues 11820 and 28528.
    A = np.array([2, 1, -1, -2, -1, 1], dtype=np.int64)
    B = np.array([0, 2, 2, 0, -2, -2], dtype=np.int64)
    R = 9 + np.array([3, 1, -2, -3, -1, 2], dtype=np.int64)
    net = np.stack([A[:, None] * R, B[:, None] * R, np.broadcast_to(B, (6, 6))], axis=2)
    if volume(net, 1) != 14947:
        raise ArithmeticError('the signed volume integral failed independent polynomial calibration')
