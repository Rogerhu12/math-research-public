"""Necessary closed-carrier diameter from inward rolling balls on a prescribed ribbon.

Every inspected pair contributes a necessary bound for the closure, conditional
on exact evaluation of the prescribed positions/normals. Geometry computed in
this executable is floating point. It does not certify an upper bound for the
optimal material displacement.
"""
import argparse
import json
import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator

from torsion_binormal_closed_orbit_scan import branches, frame, lag_witness, periodic_primitive

TWO_PI = 2*np.pi
BASE = (.6808165942691267, -.7732071967795492, .13803098843432962)
PREVIOUS = (.6689368993043899, -.8111401181668043, .1759909000247717)


def orbit(parameters, n, m, which):
    par = branches(*parameters)[which]
    t = TWO_PI*np.arange(n)/n
    _, _, _, v, deriv = frame(t, par)
    closure = TWO_PI*deriv.mean(axis=0)
    if np.linalg.norm(closure) > 1.e-9 or v.min() < 1.e-5:
        raise ValueError("Closed orbit or regular frame preflight failed")
    xyz, tail = periodic_primitive(deriv)
    osc, _ = periodic_primitive(v[:, None])
    arc = v.mean()*t + osc[:, 0]-osc[0, 0]
    length = float(TWO_PI*v.mean())
    tp = np.r_[t, TWO_PI]
    mt = PchipInterpolator(np.r_[arc, length], tp)(length*np.arange(m)/m)
    pos = CubicSpline(tp, np.vstack((xyz, xyz[0])), bc_type='periodic')(mt)
    b, b1, _, speed, velocity = frame(mt, par)
    return (par, mt, pos, b, velocity/speed[:, None], -b1/speed[:, None],
            length, closure, tail)


def estimate(par, opts):
    m, b = opts.longitudinal, opts.reach_fraction
    pars, times, pos, bn, tangent, ncore, length, closure, tail = orbit(
        par, opts.quadrature, m, opts.branch_index)
    witness = lag_witness(pos)
    hw = opts.halfwidth
    us = np.linspace(-hw, hw, opts.layers)
    points = np.concatenate([pos+u*bn for u in us])
    normals = np.concatenate([(ncore+u*tangent)/np.hypot(1, u) for u in us])
    rows = []
    diam = 0.
    radius_ceiling, radius_pair = np.inf, None
    for sign in (-1, 1):
        best, ids = 0., None
        for i in range(0, len(points), opts.block):
            stop = min(len(points), i+opts.block)
            p = points[None]-points[i:stop, None]
            eta = sign*(normals[None]-normals[i:stop, None])
            sq = np.einsum('ijk,ijk->ij', p, p)
            h = b*np.einsum('ijk,ijk->ij', p, eta)
            nd2 = np.einsum('ijk,ijk->ij', eta, eta)
            if sign == -1:
                nsum = normals[None]+normals[i:stop, None]
                tdot = np.abs(np.einsum('ijk,ijk->ij', p, nsum))
                den = tdot+np.sqrt(tdot*tdot+sq*nd2)
                radii = np.divide(sq, den, out=np.full_like(sq, np.inf), where=(den > 1.e-22))
                kk, ll = np.unravel_index(np.argmin(radii), radii.shape)
                if float(radii[kk, ll]) < radius_ceiling:
                    radius_ceiling, radius_pair = float(radii[kk, ll]), [int(i+kk), int(ll)]
            a = (1-2*b)**2-b*b*nd2
            if np.min(a) <= 0.:
                raise ArithmeticError("The required positive quadratic denominator failed")
            bounds = (h+np.sqrt(h*h+a*sq))/a
            k, l = np.unravel_index(np.argmax(bounds), bounds.shape)
            if float(bounds[k, l]) > best:
                best = float(bounds[k, l])
                ids = [int(i+k), int(l)]
            diam = max(diam, float(np.sqrt(sq.max())))
        i, j = ids
        rho = b*best
        ci, cj = points[i]+sign*rho*normals[i], points[j]+sign*rho*normals[j]
        rows.append(dict(inward_sign=sign, necessary_D_sample=best,
                         pair=[list(divmod(i, m)), list(divmod(j, m))],
                         sample_t=[float(times[i % m]), float(times[j % m])],
                         transverse_u=[float(us[i//m]), float(us[j//m])],
                         baseline_chord=float(np.linalg.norm(points[j]-points[i])),
                         quadratic_identity_residual=float(np.linalg.norm(ci-cj)+2*rho-best),
                         witness_over_necessary_D=witness['material_chord_lower']/best,
                         D_headroom_for_this_witness=witness['material_chord_lower']/.3-best,
                         D_headroom_from_opposite_ball_disjointness=radius_ceiling/b-best))
    # Major-axis pair on the true core. Both normals are collinear with its chord.
    # The larger inward choice then costs 1/(1-4b) times the chord length.
    p0, p1 = pos[0], pos[m//2]
    nd = ncore[m//2]-ncore[0]
    ch = p1-p0
    return dict(c=pars[0], p=pars[1], q=pars[2], cb=pars[3], sb=pars[4], actual_length=length,
                closure=closure.tolist(), velocity_tail=float(tail), halfwidth=hw,
                D_sampled_prescribed_ribbon=diam, witness=witness,
                axial_core_chord=float(np.linalg.norm(ch)),
                axial_deltaN_dot_chord_over_length=float(nd@ch/np.linalg.norm(ch)),
                axial_costlier_sign_D=float(np.linalg.norm(ch)/(1-4*b)),
                opposite_ball_radius_ceiling=radius_ceiling,
                opposite_ball_D_ceiling=radius_ceiling/b,
                opposite_ball_pair=[list(divmod(i, m)) for i in radius_pair],
                opposite_ball_times=[float(times[i % m]) for i in radius_pair],
                opposite_ball_widths=[float(us[i//m]) for i in radius_pair],
                necessary_by_inward_orientation=rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--case', nargs=3, type=float, action='append')
    ap.add_argument('--branch-index', type=int, default=-1)
    ap.add_argument('--quadrature', type=int, default=8192)
    ap.add_argument('--longitudinal', type=int, default=512)
    ap.add_argument('--layers', type=int, default=5)
    ap.add_argument('--block', type=int, default=48)
    ap.add_argument('--halfwidth', type=float, default=.015)
    ap.add_argument('--reach-fraction', type=float, default=.1)
    opts = ap.parse_args()
    if (not 0 < opts.reach_fraction < .25 or opts.halfwidth <= 0 or opts.layers < 3
            or opts.layers % 2 != 1 or opts.longitudinal < 16 or opts.longitudinal % 4
            or opts.quadrature < opts.longitudinal or opts.block < 1):
        ap.error("Use b in (0,1/4), an odd layer count, and longitudinal count divisible by four.")
    print(json.dumps(dict(options=vars(opts), cases=[estimate(par, opts) for par in
                                                     (opts.case or [BASE, PREVIOUS])]),
                     allow_nan=False, sort_keys=True))


if __name__ == '__main__':
    main()
