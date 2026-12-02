"""Scan smooth constant-torsion closed curves with a long, exact straight rail.

A quarter consists of a smooth controlled-curvature cap of length a followed
by a straight rail of length ell. Rotations of order two about the principal
normal lines at the quarter endpoints close the whole curve if those axes
intersect orthogonally. Rail rotation enforces orthogonality algebraically.
One signed scalar enforces intersection. All numerical tests are floating
point and the generated surface is a longitudinally closed band.
"""
import argparse
import json
import os
import time

for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = os.environ.get('TORUS_BLAS_THREADS', '1')

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.spatial.distance import cdist
from scipy.special import expit
from scipy.stats import qmc

from torsion_binormal_closed_orbit_scan import normal_minimum

TAU = 2*np.pi
N0 = np.array([0., 1., 0.])
Q0 = np.diag([-1., 1., -1.])


def smoothstep(x):
    a = np.asarray(x, dtype=float)
    y = np.zeros_like(a)
    y[a >= 1.] = 1.
    i = (a > 0.) & (a < 1.)
    w = a[i]
    y[i] = expit(-1/w+1/(1-w))
    return y


def cap_turn(x, par, z):
    # par fields are a, three plateau controls with z replacing the third,
    # and two break locations. The cut is identically flat at x=1.
    a, k1, k2, d1, d2 = np.moveaxis(np.asarray(par), -1, 0)
    h1 = smoothstep((x-d1+.045)/.09)
    h2 = smoothstep((x-d2+.045)/.09)
    end = 1-smoothstep((x-.90)/.095)
    return (k1+(k2-k1)*h1+(z-k2)*h2)*end


def batch_end(par, z, steps):
    par = np.asarray(par)
    z = np.asarray(z)
    a = par[:, 0]
    n = len(par)
    t, nn, b = (np.broadcast_to(v, (n, 3)).copy() for v in np.eye(3))
    p = np.zeros_like(t)
    dx = 1/steps
    for i in range(steps):
        k = cap_turn((i+.5)*dx, par, z)
        d2 = a*a+k*k
        d = np.sqrt(d2)
        ang = d*dx
        sn, cm = np.sin(ang), 2*np.sin(ang/2)**2
        cc = 1-cm
        sd = sn/d
        p += ((a*(a*a*dx+k*k*sd)/d2)[:, None]*t+
              (a*k*cm/d2)[:, None]*nn+(a*a*k*(dx-sd)/d2)[:, None]*b)
        at, ct = (a*a+k*k*cc)/d2, a*k*cm/d2
        nt = t*at[:, None]+nn*(k*sd)[:, None]+b*ct[:, None]
        nnew = -t*(k*sd)[:, None]+nn*cc[:, None]+b*(a*sd)[:, None]
        bnew = t*ct[:, None]-nn*(a*sd)[:, None]+b*((k*k+a*a*cc)/d2)[:, None]
        t, nn, b = nt, nnew, bnew
    return p, t, nn, b


def closing(data, ref=None):
    p, t, nn, b = data
    phase = np.mod(np.arctan2(-nn[..., 1], b[..., 1]), np.pi)
    if ref is not None:
        phase = phase+np.pi*np.rint((ref-phase)/np.pi)
    nh = np.cos(phase)[..., None]*nn+np.sin(phase)[..., None]*b
    ph = p+phase[..., None]*t
    unit = np.cross(N0, nh)
    val = np.sum(ph*unit, axis=-1)
    return phase, val, ph, nh


def generate(opts):
    bounds = np.array([[.42, 2.50], [-5., 9.], [-8., 8.], [.12, .39], [.54, .79]])
    sob = qmc.Sobol(5, scramble=True, seed=opts.seed).random_base2(opts.power)
    controls = qmc.scale(sob, bounds[:, 0], bounds[:, 1])
    zgrid = np.linspace(-opts.z_span, opts.z_span, opts.z_nodes)
    records = []
    for st in range(0, len(controls), opts.batch):
        seeds = controls[st:st+opts.batch]
        pars = np.repeat(seeds, len(zgrid), axis=0)
        z = np.tile(zgrid, len(seeds))
        dat = batch_end(pars, z, opts.midpoint_steps)
        phases = closing(dat)[0].reshape(len(seeds), -1)
        # A principal phase lives modulo pi. The lifts chosen at neighboring
        # grid points are made continuous before testing the scalar period.
        phases = .5*np.unwrap(2*phases, axis=1)
        brackets = []
        for w in range(-2, 4):
            ell = phases+w*np.pi
            _, fn, _, _ = closing(dat, ell.ravel())
            fn = fn.reshape(len(seeds), -1)
            a = seeds[:, :1]
            pair = ((fn[:, :-1]*fn[:, 1:] <= 0.) &
                    (np.maximum(ell[:, :-1], ell[:, 1:]) > .8*a) &
                    (np.minimum(ell[:, :-1], ell[:, 1:]) < opts.max_rail+.2) &
                    (np.abs(np.diff(ell, axis=1)) < 1.3))
            si, zi = np.nonzero(pair)
            for i, j in zip(si, zi):
                brackets.append((int(i), int(j), float((ell[i, j]+ell[i, j+1])/2),
                                 float(fn[i, j])))
        if not brackets:
            continue
        ind = np.array([z[0] for z in brackets])
        zi = np.array([z[1] for z in brackets])
        ref = np.array([z[2] for z in brackets])
        fl = np.array([z[3] for z in brackets])
        par = seeds[ind]
        lo0, hi0 = zgrid[zi], zgrid[zi+1]
        lo, hi = lo0.copy(), hi0.copy()
        for _ in range(opts.bisections):
            mid = (lo+hi)/2
            _, fm, _, _ = closing(batch_end(par, mid, opts.midpoint_steps), ref)
            left = fl*fm <= 0
            hi = np.where(left, mid, hi)
            lo = np.where(left, lo, mid)
            fl = np.where(left, fl, fm)
        z = (lo+hi)/2
        dat = batch_end(par, z, opts.midpoint_steps)
        ell, residual, ph, nh = closing(dat, ref)
        # At exact closure, the common intersection has y=ph_y. Its chord
        # radii are |ph_y| and |ph dot nh|. These provide a fast rejection
        # bound before the full curve and band are sampled.
        amplitude = np.abs(np.abs(ph[:, 1])-np.abs(np.sum(ph*nh, axis=1)))
        dlow = 2*np.maximum(np.abs(ph[:, 1]), np.abs(np.sum(ph*nh, axis=1)))
        kmax = np.max(np.abs(np.column_stack((par[:, 1], par[:, 2], z))), axis=1)/par[:, 0]
        principal = .5*(kmax+np.sqrt(kmax*kmax+4))
        score = np.minimum(amplitude/(.3*np.maximum(dlow, 1.e-8)),
                           1/(.1*np.maximum(dlow, 1.e-8)*principal))
        valid = ((ell > par[:, 0]+opts.rail_extra) & (ell <= opts.max_rail) &
                 (np.abs(residual) < 4.e-3) & (dlow > .5) &
                 (np.hypot(dat[2][:, 1], dat[3][:, 1]) > 1.e-4))
        for i in np.flatnonzero(valid):
            records.append((float(score[i]), tuple(par[i]), float(z[i]),
                            float(lo0[i]), float(hi0[i]), float(ell[i])))
    records.sort(key=lambda d: d[0], reverse=True)
    unique, seen = [], set()
    for r in records:
        key = (r[1], round(r[2], 4), round(r[5], 3))
        if key not in seen:
            seen.add(key)
            unique.append(r)
    return unique, len(records), len(controls)


def adaptive_cap(par, z, dense=False):
    a = par[0]
    def ode(x, y):
        frame = y[3:].reshape(3, 3)
        t, n, b = frame.T
        k = float(cap_turn(x, par, z))
        return np.r_[a*t, np.column_stack((k*n, -k*t+a*b, -a*n)).ravel()]
    y0 = np.r_[np.zeros(3), np.eye(3).ravel()]
    ans = solve_ivp(ode, (0., 1.), y0, method='DOP853', rtol=2.e-10, atol=2.e-12,
                    max_step=.035, dense_output=dense)
    if not ans.success:
        raise ArithmeticError(ans.message)
    y = ans.y[:, -1]
    t, n, b = y[3:].reshape(3, 3).T
    return (y[:3], t, n, b), ans.sol


def corrected(row):
    upper, par, approx, lo, hi, ell0 = row
    par = np.array(par)
    cached = {}
    def val(z):
        if z not in cached:
            dat, _ = adaptive_cap(par, z)
            cached[z] = float(closing(dat, ell0)[1])
        return cached[z]
    if val(lo)*val(hi) > 0.:
        return None
    root = brentq(val, lo, hi, xtol=5.e-12, rtol=5.e-13)
    dat, sol = adaptive_cap(par, root, dense=True)
    ell, residual, ph, nh = closing(dat, ell0)
    if abs(residual) > 2.e-8:
        return None
    return par, root, float(ell), ph, nh, dat, sol, upper


def curve(s, cap):
    par, z, ell, ph, nh, end, sol, _ = cap
    a = par[0]
    h = a+ell
    half = np.mod(s, 2*h)
    mirror = half > h
    u = np.minimum(half, 2*h-half)
    piece = sol(np.minimum(u/a, 1.)).T
    p = piece[:, :3].copy()
    mats = piece[:, 3:].reshape(-1, 3, 3)
    t, n, b = [mats[:, :, i].copy() for i in range(3)]
    rail = u >= a
    v = u[rail]-a
    p0, t0, n0, b0 = end
    p[rail] = p0+v[:, None]*t0
    t[rail] = t0
    n[rail] = np.cos(v)[:, None]*n0+np.sin(v)[:, None]*b0
    b[rail] = -np.sin(v)[:, None]*n0+np.cos(v)[:, None]*b0
    qh = 2*np.outer(nh, nh)-np.eye(3)
    p[mirror] = ph+(p[mirror]-ph) @ qh.T
    for arr, factor in [(t, -1.), (n, 1.), (b, -1.)]:
        arr[mirror] = factor*arr[mirror] @ qh.T
    qtwo = qh@Q0
    trans = ph-qh@ph
    last = s >= 2*h
    p[last] = p[last] @ qtwo.T+trans
    for arr in (t, n, b):
        arr[last] = arr[last] @ qtwo.T
    return p, t, n, b, qtwo, trans


def rolling_bounds(points, normals, b=.1):
    best = {-1: (0., None), 1: (0., None)}
    ceiling, pair = np.inf, None
    for i in range(0, len(points), 32):
        e = min(i+32, len(points))
        delta = points[None]-points[i:e, None]
        d2 = np.einsum('ijk,ijk->ij', delta, delta)
        dn = normals[None]-normals[i:e, None]
        nn = np.einsum('ijk,ijk->ij', dn, dn)
        dnproj = np.einsum('ijk,ijk->ij', dn, delta)
        plus = np.abs(np.einsum('ijk,ijk->ij', normals[None]+normals[i:e, None], delta))
        den = plus+np.sqrt(plus**2+d2*nn)
        rad = np.divide(d2, den, out=np.full_like(d2, np.inf), where=den > 1.e-22)
        ij = np.unravel_index(np.argmin(rad), rad.shape)
        if rad[ij] < ceiling:
            ceiling, pair = float(rad[ij]), [int(i+ij[0]), int(ij[1])]
        aa = (1-2*b)**2-b*b*nn
        for sign in (-1, 1):
            h = sign*b*dnproj
            need = (h+np.sqrt(h*h+aa*d2))/aa
            ij = np.unravel_index(np.argmax(need), need.shape)
            if need[ij] > best[sign][0]:
                best[sign] = float(need[ij]), [int(i+ij[0]), int(ij[1])]
    return (dict(radius_ceiling=ceiling, radius_pair=pair,
                 necessary_D=[dict(sign=k, lower=v[0], pair=v[1]) for k, v in best.items()]))


def measure(row, m, hw, full):
    cap = corrected(row)
    if cap is None:
        return None
    par, z, ell, ph, nh, end, _, score_upper = cap
    a = par[0]
    h = a+ell
    if ell <= a:
        return None
    length = 4*h
    s = length*np.arange(m)/m
    p, t, n, b, qtwo, trans = curve(s, cap)
    two = m//2
    first, second = np.linalg.norm(p[two]-p[0]), np.linalg.norm(p[3*m//4]-p[m//4])
    mat = abs(first-second)/2
    d0 = float(cdist(p, p).max())
    dpad = d0+length/m+2*hw
    k = max(abs(float(z)), abs(par[1]), abs(par[2]))/a
    kp = .5*(k+np.sqrt(k*k+4))
    rp, pair = normal_minimum(p, None, core_tangent=t)
    closure = qtwo@trans+trans
    frame_end = np.linalg.norm(qtwo@qtwo-np.eye(3), ord='fro')
    eq = np.cross(N0, nh)
    end_er = max(abs(N0@nh), abs(ph@eq), np.linalg.norm(closure), frame_end)
    radii = [abs(float(ph[1])), abs(float(ph@nh))]
    res = dict(cap_length=float(a), plateau_turn_rates=[float(par[1]), float(par[2]), float(z)],
               switch_points=[float(par[3]), float(par[4])], rail_half_length=ell,
               quarter_phase=h, total_length=length, exact_rail_length=2*ell,
               corridor_length_margin=ell-a, closure_vector=closure.tolist(),
               frame_closure_Frobenius=float(frame_end), axis_orthogonality=float(N0@nh),
               axis_coplanarity=float(ph@eq), cap_end_tangent=end[1].tolist(),
               quarter_endpoint=ph.tolist(), quarter_normal=nh.tolist(),
               axis_radii=radii, opposite_chord_before=float(first),
               opposite_chord_after=float(second), material_quarter_chord_lower=float(mat),
               material_fraction=float(mat/dpad), sampled_D_core=d0,
               estimated_D_upper_with_arclength_padding=dpad, max_abs_kappa=float(k),
               band_abs_principal_upper=float(kp), local_radius_ratio=1/(kp*dpad),
               core_ordered_normal_radius=rp, core_normal_pair=pair,
               coarse_screen_upper=score_upper,
               maximum_geometric_closure_error=float(end_er),
               longitudinal_nodes=m, halfwidth=hw)
    obs = min(rp, 1/kp)
    if full:
        us = np.linspace(-hw, hw, 5)
        points = np.concatenate([p+u*b for u in us])
        normals = np.concatenate([(n+u*t)/np.hypot(1, u) for u in us])
        edge = np.repeat([-1, 0, 0, 0, 1], m)
        rb, ids = normal_minimum(points, normals, second=np.tile(b, (5, 1)), edge_sign=edge)
        db = max(cdist(p+u*b, p+v*b).max() for u in (-hw, hw) for v in (-hw, hw))
        obs = min(rb, 1/kp)
        res.update(whole_band_normal_radius=rb, whole_band_normal_pair=[list(divmod(i, m)) for i in ids],
                   whole_band_sampled_D=float(db), rolling=rolling_bounds(points, normals))
    res['observed_radius_ratio'] = obs/dpad
    res['score'] = min(mat/(.3*dpad), obs/(.1*dpad))
    return res


def plain(v):
    if isinstance(v, dict):
        return {k: plain(x) for k, x in v.items()}
    if isinstance(v, (tuple, list, np.ndarray)):
        return [plain(x) for x in v]
    if isinstance(v, np.integer):
        return int(v)
    if isinstance(v, (np.floating, float)):
        return float(v) if np.isfinite(v) else None
    return v


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--power', type=int, default=10)
    ap.add_argument('--seed', type=int, default=120212)
    ap.add_argument('--z-nodes', type=int, default=25)
    ap.add_argument('--z-span', type=float, default=9.)
    ap.add_argument('--midpoint-steps', type=int, default=72)
    ap.add_argument('--bisections', type=int, default=18)
    ap.add_argument('--batch', type=int, default=64)
    ap.add_argument('--max-rail', type=float, default=4.8)
    ap.add_argument('--rail-extra', type=float, default=.012)
    ap.add_argument('--retain', type=int, default=36)
    ap.add_argument('--final-count', type=int, default=8)
    ap.add_argument('--coarse-m', type=int, default=96)
    ap.add_argument('--refine-m', type=int, default=320)
    ap.add_argument('--halfwidth', type=float, default=.015)
    opts = ap.parse_args()
    if (min(opts.z_nodes, opts.midpoint_steps, opts.bisections) < 3 or opts.halfwidth <= 0.
            or not 1 <= opts.power <= 19 or min(opts.batch, opts.retain, opts.final_count) < 1
            or min(opts.coarse_m, opts.refine_m) < 16 or opts.coarse_m % 4 or opts.refine_m % 4):
        ap.error("Invalid search sizes or transverse width")
    start = time.perf_counter_ns()
    roots, count, designs = generate(opts)
    candidates = []
    for row in roots[:opts.retain]:
        val = measure(row, opts.coarse_m, opts.halfwidth, False)
        if val is not None and val['maximum_geometric_closure_error'] < 1.e-7:
            candidates.append((val['score'], row, val))
    candidates.sort(key=lambda s: s[0], reverse=True)
    best = [measure(row, opts.refine_m, opts.halfwidth, True)
            for _, row, _ in candidates[:opts.final_count]]
    best = [x for x in best if x is not None]
    best.sort(key=lambda v: v['score'], reverse=True)
    summary = dict(parameters=vars(opts), scalar_designs=designs, scalar_grid_branches=count,
                   unique_coarse_periods=len(roots), high_accuracy_returned=len(candidates),
                   fine_bands=len(best), simultaneous_floating=sum(int(q['score'] >= 1.) for q in best),
                   best=best, elapsed_ns=time.perf_counter_ns()-start,
                   prior_closed_torus=dict(run=46859930427, job=143386214733,
                       tested_reach_over_D=.01187386388689445, max_curvature=31.293696754677995,
                       metric_error=.9463946042716955, nonadjacent_triangle_contacts=0),
                   limits="Periodic curves and open binormal ribbons only. No assumption that their closed-carrier extensions exist.")
    print(json.dumps(plain(summary), sort_keys=True, allow_nan=False))


if __name__ == '__main__':
    main()
