"""Outward all-angle physical Gram bound for the frozen coupled shoulder outside the lift and before the collar."""
import argparse
from fractions import Fraction as F
import json
import math
from pathlib import Path

import numpy as np
from angular_chart import inverse_chart_square
from cartesian_band_domain import sha, read
from geometry_f9f458c8_q20_metric_algebra import iv_column, numerators
from interval_prefix_metric import polynomial_l1_range, quintic_powers, pmul
from interval_tail_metric import add


def upper(value):
    result = float(value)
    return math.nextafter(result, math.inf) if F(result) < value else result


def powers(k, data):
    return tuple(arr[:, :, 0] for arr in quintic_powers(k, data))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('trial', 'tensor', 'physical', 'out'):
        parser.add_argument('--' + key, type=Path, required=True)
    parser.add_argument('--start', type=int)
    parser.add_argument('--stop', type=int)
    args = parser.parse_args()
    record = read(args.trial.with_suffix('.json'))
    assert sha(args.trial) == record['arrays'] and sha(args.tensor) == record['original_shoulder']
    physical = read(args.physical)
    assert physical['physical_metric_transfer_paid']
    with np.load(args.tensor) as z:
        k = z['knots']; y = z['jets']; rad = z['radius_jets']; odd = z['odd']; even = z['even']
        cutoff = z['lift_width'].item(); e = F(z['chart_warp'].item()); end = F(z['physical_end'].item())
    with np.load(args.trial) as z:
        assert np.array_equal(z['shoulder_s'], k) and np.array_equal(z['shoulder_odd'], odd) and np.array_equal(z['shoulder_even'], even)
        delta = z['shoulder_jets']
        left_band = z['spline_knots'][0]
    left = int(np.searchsorted(k, cutoff)); right = int(np.searchsorted(k, left_band))
    assert k[left] == cutoff and k[right] == left_band and F(k[right]) < 3*end/4
    start = left if args.start is None else args.start
    stop = right if args.stop is None else args.stop
    assert left <= start < stop <= right
    inv, tail = inverse_chart_square(e, 42)
    results = []
    for i in range(start, stop):
        section = slice(i, i+2)
        knots = k[section]
        h = F(knots[1])-F(knots[0])
        # The candidate is an exact sum of two binary Hermite arrays.
        # Convert each array to interval powers before adding its coefficients.
        c = add(powers(knots, y[..., section]), powers(knots, delta[..., section]))
        r = powers(knots, rad[..., section]); r0 = F(rad[0,0,i])
        dlo = r[0].copy(); dhi = r[1].copy(); dlo[0,0] = dhi[0,0] = 0
        rmin = r0-F(polynomial_l1_range((dlo,dhi)))
        assert rmin > 0
        n = numerators(c, iv_column([e]), r, h, odd, even)[:3]
        def rows(t):
            a,b,c = (F(polynomial_l1_range(x)) for x in t)
            return max(a+b/rmin, b/rmin+c/rmin**2)
        raw = rows(n)
        w = min(raw/(1-abs(e))**2, rows([pmul(v,inv) for v in n])+raw*tail)
        physical_upper = w*F(physical['metric_transfer_norm_upper'])+F(physical['diagonal_metric_difference_upper'])
        results.append(upper(physical_upper))
        if (i+1-start)%40 == 0:
            print(i+1, max(results), flush=True)
    report = dict(source=sha(Path(__file__)), candidate=sha(args.trial), tensor=sha(args.tensor),
                  fixed_metric=record['same_global_metric'], transfer=sha(args.physical),
                  spans=[start,stop], admissible=[left,right], material=[k[start],k[stop]],
                  complete_prefix=start==left and stop==right, angle='entire circle', upper=max(results),
                  worst=start+int(np.argmax(results)), threshold=1e-6, within_threshold=max(results)<1e-6,
                  scope='Exact dyadic Hermite sums, full finite Laurent convolution, bounded chart reciprocal tail and physical profile transfer; only the stated shoulder spans.')
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(report,indent=2)+'\n')
    print(report['upper'], report['worst'])


if __name__=='__main__':
    main()
