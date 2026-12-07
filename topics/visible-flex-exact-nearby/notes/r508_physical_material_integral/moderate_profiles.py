"""Evaluate the two compact log-radius profiles of R540 at a material time.

The mathematical definition is the normalized convolution in R540.
This numerical evaluator is for reconstructing trial fields. Outward bounds
for the phase and residual are supplied by moderate_shell_lock.py and
moderate_shell_residual.py, independently of this quadrature.
"""
import math
from functools import lru_cache

from scipy.integrate import quad

HEIGHT = 1 / 64
WIDTH = 1 / 32
LENGTH = 7 / 32
STARTS = (1 / 16, 1 / 4)
JUMPS = (1, -2, 2, -1)


def density(s):
    if 0 < s < 1:
        return math.exp(4 - 1 / (s * (1 - s)))
    return 0.0


@lru_cache(maxsize=1)
def mass():
    return quad(density, 0, 1, epsabs=2e-15, epsrel=2e-14)[0]


def profiles(tau, north_turn, order=2):
    """Each tuple is (d, d_tau, d_tautau, ...), through order four."""
    if not 0 <= order <= 4:
        raise ValueError("supported orders are zero through four")
    t = (north_turn - tau) / HEIGHT
    result = []
    for start in STARTS:
        if t <= start or t >= start + 4 * LENGTH + WIDTH:
            result.append((0.0,) * (order + 1))
            continue
        jets = [0.0] * (order + 1)
        for corner, jump in zip((start, start + LENGTH, start + 3 * LENGTH,
                                 start + 4 * LENGTH), JUMPS):
            u = (t - corner) / WIDTH
            limit = max(0.0, min(1.0, u))
            for n in range(min(order, 2) + 1):
                p = 2 - n
                moment = quad(lambda s: density(s) * max(0., t-corner-WIDTH*s)**p,
                              0, limit, epsabs=3e-15, epsrel=3e-14)[0]
                jets[n] += jump * (-1)**n * HEIGHT**(2-n) * moment / math.factorial(p)
            if 0 < u < 1:
                value = density(u)
                if order >= 3:
                    jets[3] -= jump * value / (HEIGHT * WIDTH)
                if order >= 4 and value:
                    deriv = value * (1 - 2*u) / (u*(1-u))**2
                    jets[4] += jump * deriv / (HEIGHT * WIDTH)**2
        result.append(tuple(value/mass() for value in jets))
    return tuple(result)


def gamma_jets(tau, north_turn, x, y, order=2):
    left, right = profiles(tau, north_turn, order)
    return tuple(x*l + y*r for l, r in zip(left, right))
