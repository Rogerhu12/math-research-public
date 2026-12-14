"""Test fixed interior rolling radii at the actual contacts of two convex bodies."""
import json
import os
from pathlib import Path

import numpy as np

import r940_join_the_rebuilt_spindle_returns_to_a_nonconvex_initial_unit_diameter_guard as upper
import r940_verify_the_complete_moving_fillet_and_full_spindle_disk_for_two_deforming_rectangular_cores as lower


def main():
    r = float(os.environ["RADIUS"])
    radius1 = float(os.environ["INNER_ONE"])
    radius2 = float(os.environ["INNER_TWO"])
    e = .001
    assert .202 <= r <= .204 and .35 <= radius1 <= .411 and .21 <= radius2 < .225
    def fixed(p):
        q = p.copy()
        q[2] += .7*(p[1]-.29)
        q[4] += .7*(p[1]-.29)
        q[1] = .29
        return q
    lower.LOW = fixed(lower.LOW)
    upper.FIRST = fixed(upper.FIRST)
    upper.CHANGE = upper.INITIAL-upper.FIRST
    def cosine(a,b):
        t = 2*r
        return (t*t-np.sqrt((a*a-t*t)*(b*b-t*t)))/(a*b)
    l1 = r+radius1/(1+e)**2
    l2 = r+radius2/(1+e)**2
    limit = cosine(l1,l2)
    shift = 2*r*(3*e+e*e)
    physical_l2 = r+.225
    # At height zero the moving center c is inside the original first core.
    for t,p in [(0,upper.FIRST),(1,upper.INITIAL)]:
        a = .83+.17*t
        c,d,wx,wy,wz = p
        assert abs(c)<a-.60 and wx+d>.40
    bound = max(d+np.linalg.norm([wx,wy,wz]) for c,d,wx,wy,wz in (upper.FIRST,upper.INITIAL))
    upper_margin = (.60+r-bound-shift)/physical_l2-4*e-limit
    assert upper_margin>1.e-7
    # Reuse the true contact and hard-window enclosures. Only the two-angle
    # floor changes. An infinite old margin is a geometrically excluded contact.
    former = lower.prices
    def fixed_prices(boxes,cap,high,radius_value=r,anisotropy=e):
        _, old, hard = former(boxes,cap,high,radius_value,anisotropy)
        amin = .66+.17*(boxes[:,0]-boxes[:,3])
        g = amin*lower.sn(lower.VC)
        d = amin*lower.cs(lower.VC)/np.sqrt(1-g*g)
        previous = cosine(r+d/(1+e)**2,r+.225/(1+e)**2)
        margin = old+physical_l2*(previous-limit)-1.e-8
        return (margin>0)&(hard>0), margin, hard
    lower.prices = fixed_prices
    result = dict(r=r,inner=[radius1,radius2],outer_stretch=e,upper_slack=upper_margin,
                  side=lower.certify(False,upper.FIRST,r,e),tip=lower.certify(True,upper.FIRST,r,e))
    print('FIXED_INNER_RADII',json.dumps(result),flush=True)
    Path('interior-radii.json').write_text(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
