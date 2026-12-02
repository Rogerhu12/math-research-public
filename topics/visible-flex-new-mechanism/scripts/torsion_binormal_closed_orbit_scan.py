"""Public Actions search on closed constant-torsion binormal ribbons.

All reported numerical distances, closure residuals, curvature maxima and ordered
normal-ball minima are floating samples. They do not certify an entire annulus
or produce a transverse closure. The analytic metric is du^2+(1+u^2)ds^2.
"""
import argparse
import hashlib
import json
import math
import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.spatial.distance import cdist
from scipy.stats import qmc


TWO_PI = 2 * np.pi


def branches(c, p, q):
    """All nonnegative cot(beta) solutions, including the beta=pi/2 limit."""
    s = np.sqrt(1 - c*c)
    a = 2*c - 1 + s*s*(0.5 + q/4)
    disc = (p*c)**2 + 4*a
    if disc < -1e-14:
        return []
    root = math.sqrt(max(0.0, disc))
    values = sorted({max(0.0, x) for x in ((-p*c-root)/2, (-p*c+root)/2)
                     if x >= -1e-14})
    return [(c, p, q, float(x / np.hypot(x, s)), float(s / np.hypot(x, s)))
            for x in values]


def rotate_xy(x, y, ct, st):
    return x*ct-y*st, x*st+y*ct


def frame(t, param):
    c, p, q, cb, sb = param
    s = np.sqrt(1-c*c)
    co, si = np.cos(2*t), np.sin(2*t)
    theta = t + (p/2)*si + (q/4)*np.sin(4*t)
    th1 = 1 + p*co + q*np.cos(4*t)
    th2 = -2*p*si - 4*q*np.sin(4*t)
    ct, st = np.cos(theta), np.sin(theta)
    bx, by = rotate_xy(s*cb + c*sb*co, -sb*si, ct, st)
    b = np.column_stack((bx, by, c*cb-s*sb*co))
    omega = np.column_stack((-2*s*ct, -2*s*st, th1-2*c))
    omega1 = np.column_stack((2*s*st*th1, -2*s*ct*th1, th2))
    b1 = np.cross(omega, b)
    b2 = np.cross(omega1, b) + np.cross(omega, b1)
    speed = np.linalg.norm(b1, axis=1)
    velocity = np.cross(b, b1)
    return b, b1, b2, speed, velocity


def periodic_primitive(samples):
    """Primitive of the nonconstant Fourier part, in the original parameter."""
    n = len(samples)
    coeff = np.fft.fft(samples, axis=0) / n
    freq = np.fft.fftfreq(n, 1/n)
    div = np.ones(n, dtype=complex)
    div[1:] = 1/(1j*freq[1:])
    div[0] = 0
    # The unpaired Nyquist term has zero cosine-primitive at sampling nodes.
    if n % 2 == 0:
        div[n//2] = 0
    primitive = np.fft.ifft(n*coeff*div[:, None], axis=0).real
    return primitive, np.max(np.abs(coeff[np.abs(freq) >= n*3/8]))


def lag_witness(positions):
    """For each fixed cyclic arclength difference, maximize over phase exactly on the mesh."""
    n = len(positions)
    lags = np.arange(1, n//2 + 1)
    i = np.arange(n)[:, None]
    j = (i+lags) % n
    chord = np.linalg.norm(positions[j] - positions[:, None, :], axis=2)
    spread = np.ptp(chord, axis=0)
    col = int(np.argmax(spread))
    lo, hi = int(np.argmin(chord[:, col])), int(np.argmax(chord[:, col]))
    lag = int(lags[col])
    return dict(material_chord_lower=float(spread[col]/2), lag=lag/n,
                phase=((hi-lo) % n)/n,
                labels=[lo/n, ((lo+lag) % n)/n, hi/n, ((hi+lag) % n)/n],
                chord_before=float(chord[lo, col]), chord_after=float(chord[hi, col]))


def normal_minimum(x, norm, second=None, edge_sign=None, core_tangent=None):
    """First-order normal ball test, including outward edge conormals on a band."""
    best, pair = np.inf, None
    for start in range(0, len(x), 40):
        sl = slice(start, min(start+40, len(x)))
        delta = x[None, :, :] - x[sl, None, :]
        d2 = np.einsum('ijk,ijk->ij', delta, delta)
        if core_tangent is not None:
            along = np.einsum('ijk,ik->ij', delta, core_tangent[sl])
            numer = np.sqrt(np.maximum(0, d2 - along**2))
        else:
            proj = np.einsum('ijk,ik->ij', delta, norm[sl])
            side = np.einsum('ijk,ik->ij', delta, second[sl])
            outward = np.maximum(0, side * edge_sign[sl, None])
            numer = np.hypot(proj, outward)
        radius = np.full_like(d2, np.inf)
        np.divide(d2, 2*numer, out=radius, where=(numer > 1e-14))
        radius[d2 < 1e-26] = 0.0
        radius[np.arange(sl.stop-start), np.arange(start, sl.stop)] = np.inf
        row, col = np.unravel_index(np.argmin(radius), radius.shape)
        if radius[row, col] < best:
            best, pair = float(radius[row, col]), [int(start+row), int(col)]
    return best, pair


def evaluate(param, n, m, halfwidth, final=False):
    """N parameter nodes, M equal-arclength orbit nodes; halfwidth is absolute."""
    t = TWO_PI*np.arange(n)/n
    b, b1, b2, speed, deriv = frame(t, param)
    if speed.min() < 1e-6:
        return None
    xyz, xtail = periodic_primitive(deriv)
    # Actual closure is tested before periodic reconstruction; averaging must not mask a failure.
    period = TWO_PI*np.mean(deriv, axis=0)
    if np.linalg.norm(period) > 1e-8:
        return None
    arc_osc, stail = periodic_primitive(speed[:, None])
    arclen = speed.mean()*t + arc_osc[:, 0]-arc_osc[0, 0]
    total = float(TWO_PI*speed.mean())
    if np.any(np.diff(np.r_[arclen, total]) <= 0):
        return None
    ta = np.r_[t, TWO_PI]
    ti = PchipInterpolator(np.r_[arclen, total], ta)(total*np.arange(m)/m)
    cs = CubicSpline(ta, np.vstack((xyz, xyz[0])), bc_type='periodic')
    sample = cs(ti)
    bm, bm1, _, vm, dm = frame(ti, param)
    tangent = dm/vm[:, None]
    principal_normal = -bm1/vm[:, None]
    witness = lag_witness(sample)
    # Equal-arclength samples can be at most L/(2M) from the full orbit.
    # D_upper_arc is geometric padding conditional on the floating integration/interpolation.
    sampled_d = float(cdist(sample, sample).max())
    d_upper = sampled_d + total/m + 2*halfwidth
    curv = np.einsum('ij,ij->i', deriv, b2)/speed**3
    k = float(np.max(np.abs(curv)))
    principal = (k + np.sqrt(k*k+4))/2
    core_r, pair = normal_minimum(sample, None, core_tangent=tangent)
    observed_r = min(core_r, 1/principal)
    result = dict(c=param[0], p=param[1], q=param[2], cos_beta=param[3], sin_beta=param[4],
                  n=n, m=m, halfwidth=halfwidth, length=total, speed_min=float(speed.min()),
                  closure=period.tolist(), velocity_tail=float(xtail), speed_tail=float(stail),
                  D_sample_core=sampled_d, D_upper_arc=d_upper,
                  max_abs_kappa=k, max_abs_kappa_D=k*d_upper, tau_D=d_upper,
                  max_abs_principal=principal, local_radius_ratio=float(1/(principal*d_upper)),
                  core_sample_normal_radius=core_r, core_normal_arg=pair,
                  **witness)
    result['witness_times'] = [float(ti[int(round(x*m)) % m]) for x in witness['labels']]
    if final:
        us = np.linspace(-halfwidth, halfwidth, 5)
        layers = [sample+u*bm for u in us]
        points = np.concatenate(layers)
        normals = np.concatenate([(principal_normal + u*tangent)/np.hypot(1, u) for u in us])
        conormals = np.tile(bm, (len(us), 1))
        signs = np.repeat([-1, 0, 0, 0, 1], m)
        rb, arg = normal_minimum(points, normals, conormals, signs)
        # This is the actual finite-width band screen, while the standalone core is a diagnostic.
        observed_r = min(rb, 1/principal)
        result.update(band_sample_normal_radius=rb, band_arg_layer_long=[divmod(i, m) for i in arg],
                      band_D_sample=float(max(cdist(a, z).max() for a in [layers[0], layers[-1]]
                                             for z in [layers[0], layers[-1]])))
    result['material_ratio'] = result['material_chord_lower']/d_upper
    result['normal_radius_ratio'] = observed_r/d_upper
    result['score'] = min(result['material_ratio']/0.3, result['normal_radius_ratio']/0.1)
    return result


def work(arg):
    return evaluate(*arg)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--power', type=int, default=13, help='number of Sobol inputs is 2**power')
    parser.add_argument('--n', type=int, default=256)
    parser.add_argument('--m', type=int, default=64)
    parser.add_argument('--refine-n', type=int, default=2048)
    parser.add_argument('--refine-m', type=int, default=320)
    parser.add_argument('--halfwidth', type=float, default=.015)
    parser.add_argument('--retain', type=int, default=30)
    parser.add_argument('--top', type=int, default=8)
    parser.add_argument('--jobs', type=int, default=min(4, os.cpu_count() or 1))
    parser.add_argument('--seed', type=int, default=112602)
    parser.add_argument('--c-range', type=float, nargs=2, default=[.15, .95])
    parser.add_argument('--p-range', type=float, nargs=2, default=[-2.5, 2.5])
    parser.add_argument('--q-range', type=float, nargs=2, default=[-2.5, 2.5])
    parser.add_argument('--case', type=float, nargs=3, action='append',
                        help='run only the listed c,p,q triples and the two reference cases')
    opts = parser.parse_args()
    if (min(opts.n, opts.m, opts.refine_n, opts.refine_m) < 16 or opts.halfwidth <= 0
            or opts.jobs < 1 or opts.top < 1 or opts.retain < 1):
        parser.error('Use at least 16 longitudinal nodes and a strictly positive halfwidth.')
    ref = [(2 - np.sqrt(3), 0., 0.), (.5, 0., 0.)]
    if opts.case:
        tuples = ref + list(map(tuple, opts.case))
    else:
        design = qmc.Sobol(3, scramble=True, seed=opts.seed).random_base2(opts.power)
        bounds = np.array([opts.c_range, opts.p_range, opts.q_range])
        tuples = ref + list(map(tuple, qmc.scale(design, bounds[:, 0], bounds[:, 1])))
    raw = [v for point in tuples for v in branches(*point)]
    params = list(dict.fromkeys(raw))
    coarse_args = [(param, opts.n, opts.m, opts.halfwidth, False) for param in params]
    with ProcessPoolExecutor(opts.jobs) as pool:
        rows = [r for r in pool.map(work, coarse_args, chunksize=12) if r is not None]
    rows.sort(key=lambda r: r['score'], reverse=True)
    key = lambda r: (r['c'], r['p'], r['q'], r['cos_beta'], r['sin_beta'])
    requested = [key(r) for r in rows[:opts.retain]]
    requested += [v for point in ref for v in branches(*point)]
    final_args = [(param, opts.refine_n, opts.refine_m, opts.halfwidth, True)
                  for param in dict.fromkeys(requested)]
    with ProcessPoolExecutor(opts.jobs) as pool:
        refined = [r for r in pool.map(work, final_args, chunksize=1) if r is not None]
    refined.sort(key=lambda r: r['score'], reverse=True)
    refrows = [r for r in refined if r['p'] == r['q'] == 0 and any(abs(r['c']-v[0])<1e-12 for v in ref)]
    checksum = hashlib.sha256(json.dumps(refined, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    print(json.dumps(dict(parameters=vars(opts), requested_points=len(tuples), branches=len(params),
                          coarse_returned=len(rows), actual_refined=len(refined),
                          simultaneous_floating=int(sum(r['score'] >= 1 for r in refined)),
                          refined_sha256=checksum, reference=refrows, best=refined[:opts.top]),
                     allow_nan=False, sort_keys=True))


if __name__ == '__main__':
    main()
