"""An exact all-time upper bound after removing one common ambient rotation.

For each cylindrical atom the material time frequency is 2*j+4*k.
Nonzero frequencies change the atom by at most twice its absolute literal
coefficient. A material half-turn pair gives an exact lower bound for D0.
"""
import argparse
from fractions import Fraction
import hashlib
from pathlib import Path
import numpy as np


def bound(data, ratio, minimum_diameter):
    modes, x = data['modes'], data['x']
    if (modes.shape != (len(x), 4) or not np.issubdtype(modes.dtype, np.integer)
            or not np.isfinite(x).all() or ratio <= 0):
        raise ValueError('Invalid literal finite-clock world')
    totals = [Fraction() for _ in range(3)]
    radial_point = Fraction()
    for value, row in zip(x, modes):
        c, n, j, k = map(int, row)
        if c not in (0, 1, 2) or n < 0 or j < 0:
            raise ValueError('Invalid cylindrical mode')
        a = Fraction.from_float(float(value))
        if 2*j+4*k:
            totals[c] += abs(a)
        # At s=q=u=0 the odd radial atoms vanish. At q=pi the
        # cylindrical value is unchanged and the ambient xy vector reverses.
        if c == 0 and j % 2 == 0:
            radial_point += a
    square = sum(a*a for a in totals)
    chord = 2*abs(radial_point)
    if chord <= minimum_diameter or square >= (ratio*radial_point)**2:
        raise ArithmeticError('Requested strict displacement ratio did not follow')
    print('nonstationary coefficient sums', *map(str, totals))
    print('strict lower diameter chord', chord)
    print('all-time material displacement divided by actual D0 <', ratio)
    print('exact squared margin', (ratio*radial_point)**2-square)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('state', type=Path)
    p.add_argument('--ratio', type=Fraction, default=Fraction('0.01015'))
    p.add_argument('--minimum-diameter', type=Fraction, default=Fraction('2.74991802'))
    args = p.parse_args()
    print('world sha256', hashlib.sha256(args.state.read_bytes()).hexdigest())
    with np.load(args.state, allow_pickle=False) as data:
        bound(data, args.ratio, args.minimum_diameter)
