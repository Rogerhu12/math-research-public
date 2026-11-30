"""Use the existing continuous whole-prefix geometry algebra with exact Hermite coefficients.

Only the coefficient conversion changes: endpoint differences are computed in
exact rational arithmetic before outward conversion, so tiny inserted spans
cannot create a false u/h error. All original full-box geometric tests remain.
"""
from pathlib import Path
from fractions import Fraction as Q
import math
import sys

import numpy as np

SCRIPTS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(SCRIPTS / "resume_closed"))
import tensor_interval_geometry as geo
from interval_prefix_metric import quintic_powers, rational_float

_CACHE = None


def exact_coefficients(knots, jets, derivative):
    global _CACHE
    if _CACHE is None or _CACHE[0] is not knots or _CACHE[1] is not jets:
        _CACHE = (knots, jets, quintic_powers(knots, jets))
    power = _CACHE[2]
    pieces = [geo.take(power, i) for i in range(6)]
    if derivative:
        widths = [Q.from_float(float(b))-Q.from_float(float(a))
                  for a,b in zip(knots,knots[1:])]
        intervals = np.asarray([rational_float(h**derivative) for h in widths]).T
        denominator = (intervals[0][None,:],intervals[1][None,:])
        pieces = [geo.div(geo.scale(pieces[j],math.factorial(j)//math.factorial(j-derivative)),denominator)
                  for j in range(derivative,6)]
    degree = len(pieces)-1
    out = []
    for k in range(degree+1):
        value = geo.exact(np.zeros_like(pieces[0][0]))
        for j in range(k+1):
            coefficient = rational_float(Q(math.comb(k,j),math.comb(degree,j)))
            value = geo.add(value,geo.mul(pieces[j],coefficient))
        out.append(value)
    return geo.stack(out)


geo.hermite_bernstein = exact_coefficients
if __name__ == "__main__":
    geo.main()
