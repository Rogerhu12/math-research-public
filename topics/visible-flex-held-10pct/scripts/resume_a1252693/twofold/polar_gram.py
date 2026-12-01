"""Bound all three Gram defects on a fixed flat-pole collar, retaining their signs."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

import numpy as np
from mpmath import iv

CAP = Path(__file__).resolve().parents[2] / "resume_605683e0/q20"
sys.path.insert(0, str(CAP))
from regular_cap_darboux import R, W, digest, write
from regular_cap_certify import Box, box, up
from regular_flat_poles import I
from regular_tensor_cap import polynomials
from regular_tensor_certificate import hi, lo

A, B = Q(1, 10**9), Q(1, 10**5)


def grid(boxes, column=False):
    left = np.array([lo(v) for v in boxes])
    right = np.array([hi(v) for v in boxes])
    return Box(left[:, None], right[:, None]) if column else Box(left, right)


def norm(v):
    return np.maximum(abs(v.l), abs(v.h))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("tensor", "field", "basis", "out"):
        p.add_argument("--" + key, type=Path, required=True)
    p.add_argument("--radial", type=int, default=1024)
    p.add_argument("--angular", type=int, default=512)
    args = p.parse_args()
    iv.dps = 60
    polys, info = polynomials(args.tensor, args.field, args.basis)
    assert info["exact_common_cartesian_twojet"]
    polys[0, 1][1] -= Q(R)
    polys[1, 1][1] -= Q(R)
    polys[2, 0][0] = Q(0)
    theta = [iv.mpf([0, 1])*iv.pi/(2*args.angular) + j*iv.pi/(2*args.angular)
             for j in range(args.angular)]
    cs = {m: grid([iv.cos(m*t) for t in theta]) for m in range(5)}
    sn = {m: grid([iv.sin(m*t) for t in theta]) for m in range(5)}
    coeff = {}
    tail = [Q(0)]*3
    for (axis, m), row in polys.items():
        for power, c in enumerate(row):
            if not c:
                continue
            assert power >= max(1, m)
            scaled = c/Q(R)*(B/Q(R))**(power-1)
            if power > 4:
                tail[axis] += abs(scaled)*power
                continue
            q = I(scaled)
            q = Box(lo(q), hi(q))
            val = sn[m] if axis == 1 else cs[m]
            az = m*cs[m] if axis == 1 else -m*sn[m]
            for component, ang in enumerate((val, power*val, az)):
                key = (axis, power-1, component)
                coeff[key] = coeff.get(key, box(0.)) + q*ang
    place = [A + (B-A)*j/args.radial for j in range(args.radial+1)]
    log_width = iv.log(I(B/A))
    t = [iv.log(I(r/A))/log_width for r in place]
    window = lambda v: v**3*(10-15*v+6*v**2)
    rate = lambda v: 30*v**2*(1-v)**2/log_width
    cols = [[], [], []]
    for i, (r, s) in enumerate(zip(place, place[1:])):
        u, v = t[i:i+2]
        cols[0].append(iv.mpf([I(r/B).a, I(s/B).b]))
        cols[1].append(iv.mpf([window(u).a, window(v).b]))  # monotone
        end_values = [rate(u), rate(v)]
        if r*r <= A*B <= s*s:
            end_values.append(rate(iv.mpf(1)/2))
        cols[2].append(iv.mpf([min(z.a for z in end_values), max(z.b for z in end_values)]))
    maxima = np.zeros(4)
    for i in range(0, args.radial, 32):
        v, cut, mu = [grid(values[i:i+32], True) for values in cols]
        power = [box(1.), v, v.sq(), v.sq()*v]
        columns = []
        for axis in range(3):
            e = hi(I(tail[axis]))
            terms = []
            for k in range(3):
                total = Box(-e, e)
                for j in range(4):
                    if (axis, j, k) in coeff:
                        total += power[j]*coeff[axis, j, k]
                terms.append(total)
            base, rr, aa = terms
            columns.append((cut*rr + mu*base, cut*aa))
        (xr, xt), (yr, yt), (zr, zt) = columns
        xb = I(B/Q(R))
        x = v*Box(lo(xb), hi(xb))
        x2 = x.sq()
        w = W*x*(15-10*x2+3*x2.sq())*(1/8)
        br = W*x*(15-5*x2+x2.sq())*(1/16)
        bg = cut*w + mu*br
        E = 2*(cs[1]*xr + sn[1]*yr) + xr.sq() + yr.sq() + (zr-bg)*(zr+bg)
        G = 2*(-sn[1]*xt + cs[1]*yt) + xt.sq() + yt.sq() + zt.sq()
        F = cs[1]*xt + sn[1]*yt - sn[1]*xr + cs[1]*yr + xr*xt + yr*yt + zr*zt
        e, f, g = map(norm, (E, F, G))
        maxima = np.maximum(maxima, [e.max(), f.max(), g.max(), up(np.maximum(e,g)+f).max()])
    result = dict(tensor=digest(args.tensor), field=digest(args.field), basis=digest(args.basis),
                  radial=args.radial, quadrant=args.angular, physical_radii=[str(A), str(B)],
                  discarded_derivative_bounds=[hi(I(v)) for v in tail],
                  absolute_entries=maxima[:3].tolist(), relative_op=float(maxima[3]))
    write(args.out, result)
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
