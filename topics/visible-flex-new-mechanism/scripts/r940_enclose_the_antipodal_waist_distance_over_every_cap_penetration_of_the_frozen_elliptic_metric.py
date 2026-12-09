"""Enclose the complete antipodal intrinsic distance of one fixed radial target.
Only the proposed momenta use floating point. The lower and upper distances use integers.
"""
import json
import math
import sys
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r940_construct_a_whole_rotating_reference_for_the_frozen_g_before_bending_the_actual_elliptic_cap import exact_perimeter
from r940_screen_the_true_two_ended_gauss_codazzi_flux_and_freeze_a_matched_area_bounded_curvature_target_on_the_elliptic_sphere import I, true_target, dej

SCALE = 1 << 30

def floor_grid(x):
    return (x.numerator * SCALE) // x.denominator

def ceil_grid(x):
    return -floor_grid(-x)

def sqrt_floor_ratio(p, c):
    if p == 0:
        return SCALE
    if p >= c:
        return 0
    return math.isqrt(((c*c-p*p)*SCALE*SCALE)//(c*c))

def main():
    data = np.load(sys.argv[1])
    R = exact_perimeter()
    knots, controls, length, _ = true_target(data, data['radius_controls'], R)
    cells = []
    def append(width, lower, upper):
        cells.append((floor_grid(width), ceil_grid(width),
                      max(0, floor_grid(lower)), ceil_grid(upper)))
    for j in range(32):
        append(Q(2,25*32), R.l, controls[0].h)
    for i in range(5, len(knots)-6):
        a,b = knots[i:i+2]
        if b == a:
            continue
        for j in range(80):
            width = length*(b-a)/80
            midpoint = a+(b-a)*Q(2*j+1,160)
            C = dej(knots, controls, midpoint, i)
            append(width, C.l-width/2, C.h+width/2)
    for j in range(80):
        d = Q(3,800)
        append(d, Q(3,10)-(j+1)*d, Q(3,10)-j*d)
    lower_pi = floor_grid(Q(3141592653589793,10**15))
    upper_pi = ceil_grid(Q(3141592653589794,10**15))
    lower = np.array([x[2] for x in cells], dtype=float)/SCALE
    widths = np.array([x[0] for x in cells], dtype=float)/SCALE
    least = 1 << 140
    worst = None
    minimum = cells[0][2]
    for j, cell in enumerate(cells):
        minimum = min(minimum, cell[2])
        # The maximizing p is interior when the derivative changes sign.
        # Bisection only chooses an admissible integer. Its optimality is unnecessary.
        lo, hi = 0., minimum/SCALE
        if j:
            for _ in range(23):
                p = (lo+hi)/2
                ratio = p/lower[:j]
                d = math.pi-2*np.sum(widths[:j]*ratio/(lower[:j]*np.sqrt(np.maximum(1e-30,1-ratio*ratio))))
                if d >= 0:
                    lo = p
                else:
                    hi = p
        else:
            lo = hi
        momentum = min(minimum,max(0,int(lo*SCALE)))
        bound = momentum*lower_pi + 2*sum(
            w*sqrt_floor_ratio(momentum,c) for w,_,c,_ in cells[:j]
        )
        if bound < least:
            least, worst = bound, [j,momentum/SCALE]
    # The exact upper path along the rim has length pi R.
    max_rim = ceil_grid(R.h)*upper_pi
    outer_chord = 2*(Q(73,20)+Q(26,25))
    bound_required = outer_chord + (Q(3141592653589794,10**15)-2)*Q(19,20)
    report = dict(cells=len(cells), all_penetration_antipodal_lower=math.nextafter(least/SCALE**2,-math.inf),
                  direct_rim_upper=math.nextafter(max_rim/SCALE**2, math.inf),
                  worst_cell_and_admissible_momentum=worst,
                  chord_and_tangent_lower_for_tube=math.nextafter(float(bound_required),math.inf),
                  passes_that_specific_endpoint_demand=Q(least,SCALE**2)>bound_required)
    print('ALL_PENETRATIONS_OF_THE_FROZEN_ANTIPODAL_METRIC',json.dumps(report),flush=True)
    Path(sys.argv[2]).write_text(json.dumps(report,indent=2))
if __name__=='__main__':
    main()
