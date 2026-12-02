"""Continue the actual steered Bates--Melko core to an exactly helical corridor.

Start with its signed curvature in normalized arclength and flatten a prescribed
quarter-end neighborhood. Change curvature away from the corridor and solve the
two independent Euclidean closing equations. Every indicator concerns an open
binormal band, every numerical bound is floating. The closure is also checked
by directly integrating the Frenet system over four quarters.

For any constant signed curvature k and torsion 1 on a corridor, Omega=T+kB is
constant. Frenet uniqueness makes its arclength shift h a spatial screw on the
whole binormal band in that corridor. Its axial translation is h/sqrt(1+k^2).
Consequently the four-marker repair applies for every h strictly shorter than
the corridor, conditional on a global thick, longitudinally isometric carrier.
"""
import argparse
import json
import os
import time

for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = os.environ.get('TORUS_BLAS_THREADS', '1')

import numpy as np
from scipy.fft import dct
from scipy.integrate import solve_ivp
from scipy.spatial.distance import cdist

from torsion_binormal_closed_orbit_scan import normal_minimum
from torsion_full_torus_periodic_fit import BASE, Orbit
from torsion_long_rail_scalar_closure_scan import N0, Q0, plain, rolling_bounds, smoothstep


def cosine_reference(orbit, degree):
    nodes = np.linspace(0., 1., degree+1)
    values = orbit.data(.5*np.pi*nodes)[4]
    coef = dct(values, type=1)/degree
    coef[[0, -1]] *= .5
    def reference(x):
        return np.polynomial.chebyshev.chebval(np.cos(np.pi*x), coef)
    fine = np.linspace(0., 1., 2057)
    err = np.max(abs(reference(fine)-orbit.data(.5*np.pi*fine)[4]))
    return reference, coef, float(err)


class Profile:
    def __init__(self, ref, h, side, width, policy):
        self.ref, self.h, self.side, self.width, self.policy = ref, h, side, width, policy
        self.transition = min(.105, .6*width) if width > 0 else .05
        x = np.linspace(0., width, 49)
        grid = x if side == 0 else 1-x
        self.target = (ref(float(side)) if policy == 0 else
                       float(np.mean((ref(grid)[:-1]+ref(grid)[1:])*.5)) if width else ref(float(side)))
        self.cache = {}

    def basis(self, x):
        # x is arclength divided by the quarter length. One endpoint has a
        # strict plateau, the other is extended evenly. All cutoff junctions
        # are flat to every order; support for corrections avoids the plateau.
        dist = x if self.side == 0 else 1.-x
        if self.width:
            avail = smoothstep((dist-self.width)/self.transition)
            mask = 1.-avail
        else:
            avail, mask = np.ones_like(dist), np.zeros_like(dist)
        y = np.clip((dist-self.width)/(1.-self.width), 0., 1.)
        modes = (np.ones_like(y), np.cos(np.pi*y), np.cos(2*np.pi*y))
        base = self.ref(x)*avail+self.target*mask
        return base, np.stack([avail*f for f in modes]+[mask], axis=-1)

    def sampled(self, steps):
        if steps not in self.cache:
            g = np.sqrt(3)/6
            x = (np.arange(steps)[:, None]+np.array([.5-g, .5+g]))/steps
            self.cache[steps] = self.basis(x)
        return self.cache[steps]

    def values(self, x, z):
        base, basis = self.basis(x)
        return base+basis@z[:4]

    def length(self, z):
        return self.h*np.exp(z[4])

    def plateau(self, z):
        return self.target+z[3]


def exponential(kappa, h):
    # Unit-duration right multiplication in SE(3) by a constant Frenet twist,
    # where h is the physical arclength of each elementary step.
    k = np.asarray(kappa)
    a = 1.+k*k
    om = np.sqrt(a)
    ang = h*om
    c = 2*np.sin(ang/2)**2
    sc = np.sin(ang)/om
    m = np.zeros(k.shape+(4, 4))
    m[..., 0, 0] = 1.-k*k*c/a
    m[..., 0, 1] = -k*sc
    m[..., 0, 2] = k*c/a
    m[..., 1, 0] = k*sc
    m[..., 1, 1] = 1.-c
    m[..., 1, 2] = -sc
    m[..., 2, 0] = k*c/a
    m[..., 2, 1] = sc
    m[..., 2, 2] = 1.-c/a
    m[..., 0, 3] = (h+k*k*sc)/a
    m[..., 1, 3] = k*c/a
    m[..., 2, 3] = k*(h-sc)/a
    m[..., 3, 3] = 1.
    return m


def steps_for(profile, z, n):
    base, basis = profile.sampled(n)
    k = base+basis@z[:4]
    # Chronological fourth-order, two-exponential commutator-free rule for
    # a right-invariant matrix evolution. The first factor favors the earlier
    # Gauss node. Constant twists are propagated exactly.
    a, b = .5+np.sqrt(3)/3, .5-np.sqrt(3)/3
    first, second = a*k[:, 0]+b*k[:, 1], b*k[:, 0]+a*k[:, 1]
    h = profile.length(z)/(2*n)
    return exponential(first, h) @ exponential(second, h)


def endpoint(profile, z, n):
    m = steps_for(profile, z, n)
    while len(m) > 1:
        pairs = len(m)//2*2
        blocks = m[:pairs:2]@m[1:pairs:2]
        m = np.concatenate((blocks, m[-1:])) if pairs < len(m) else blocks
    return m[0]


def closing(m):
    p, n = m[:3, 3], m[:3, 1]
    return np.array([N0@n, p@np.cross(N0, n)])


def correct(profile, z0, n):
    # An underdetermined Newton corrector takes the smallest scaled step
    # solving both geometric periods; norm caps keep the predictor local.
    penalties = ((1., .9, .38, 0., .08),
                 (.8, .9, .64, .55, .12),
                 (.85, .72, .85, 1.3, .22))[profile.policy]
    scale = np.array(penalties)
    active = np.flatnonzero(scale)
    z = z0.copy()
    for it in range(22):
        value = closing(endpoint(profile, z, n))
        if np.linalg.norm(value, ord=np.inf) < 3.e-11:
            return z, it, float(np.linalg.norm(value))
        perturb = np.eye(5)[active]*1.e-5
        jac = np.stack([(closing(endpoint(profile, z+d, n))-
                         closing(endpoint(profile, z-d, n)))/(2.e-5) for d in perturb], axis=1)
        grad = jac*scale[active]
        if np.linalg.svd(grad, compute_uv=False)[-1] < 1.e-6:
            break
        step = np.zeros(5)
        step[active] = -scale[active]*np.linalg.lstsq(grad, value, rcond=1.e-10)[0]
        step /= max(1., np.max(abs(step[:4]))/1.4, abs(step[4])/.12)
        for frac in (1., .5, .25, .125, .0625):
            new = z+frac*step
            if max(abs(new[:4])) > 15. or abs(new[4]) > .9:
                continue
            if np.linalg.norm(closing(endpoint(profile, new, n))) < np.linalg.norm(value):
                z = new
                break
        else:
            break
    return None, it, float(np.linalg.norm(value))


def full_samples(profile, z, m, substeps=4):
    steps = steps_for(profile, z, (m//4)*substeps)
    g = np.eye(4)
    quarter = [g.copy()]
    for j, step in enumerate(steps, start=1):
        g = g@step
        if j % substeps == 0:
            quarter.append(g.copy())
    quarter = np.stack(quarter)
    n = m//4
    j = np.arange(m)
    half = j%(2*n)
    reflected = half > n
    data = quarter[np.minimum(half, 2*n-half)]
    p = data[:, :3, 3].copy()
    t, normal, b = [data[:, :3, i].copy() for i in range(3)]
    nh, ph = g[:3, 1], g[:3, 3]
    qh = 2*np.outer(nh, nh)-np.eye(3)
    rot, trans = qh@Q0, ph-qh@ph
    p[reflected] = ph+(p[reflected]-ph)@qh.T
    for a, sign in ((t, -1), (normal, 1), (b, -1)):
        a[reflected] = sign*a[reflected]@qh.T
    last = j >= 2*n
    p[last] = p[last]@rot.T+trans
    for a in (t, normal, b):
        a[last] = a[last]@rot.T
    err = max(np.linalg.norm(rot@trans+trans), np.linalg.norm(rot@rot-np.eye(3)),
              np.linalg.norm(closing(g)))
    return p, t, normal, b, float(err)


def independent_closed_integration(profile, z):
    # Integrate the complete curve without using its reflecting isometries.
    # Every quarter is integrated separately so the solver samples every
    # smooth cutoff transition. Its curvature is defined by exact reflection.
    h = profile.length(z)
    state = np.r_[np.zeros(3), np.eye(3).ravel()]
    for quarter in range(4):
        def ode(x, y):
            t, n, b = y[3:].reshape(3, 3).T
            u = 1.-x if quarter % 2 else x
            k = float(profile.values(np.asarray(u), z))
            return np.r_[h*t, h*np.column_stack((k*n, -k*t+b, -n)).ravel()]
        sol = solve_ivp(ode, (0., 1.), state, method='DOP853', rtol=9.e-11,
                        atol=1.e-12, max_step=.04)
        if not sol.success:
            raise ArithmeticError(sol.message)
        state = sol.y[:, -1]
    return dict(position=float(np.linalg.norm(state[:3])),
                frame=float(np.linalg.norm(state[3:].reshape(3, 3)-np.eye(3))))


def weighted_motion(x, y, weights):
    a, b = weights@x, weights@y
    xc, yc = x-a, y-b
    u, sing, vt = np.linalg.svd((weights[:, None]*xc).T@yc)
    # Orthogonal Procrustes on O(3), allowing reflections. The weighted sum
    # of squared residuals at this optimal alignment bounds the uniform error.
    e = np.sum((xc@(u@vt)-yc)**2, axis=1)
    return float(np.sqrt(max(0., weights@e))), e


def improve_weights(x, y, i, j, rounds):
    w = np.full(len(x), .12/len(x))
    w[i] += .44
    w[j] += .44
    best, residuals = weighted_motion(x, y, w)
    for _ in range(rounds):
        worst = np.argmax(residuals)
        if residuals[worst] <= best*best+1.e-11:
            break
        target = np.zeros(len(x))
        target[worst] = 1.
        found = None
        for step in (.33, .16, .075, .035, .015, .006, .002, .0006):
            trial = (1.-step)*w+step*target
            value, er = weighted_motion(x, y, trial)
            if value > best+1.e-12 and (found is None or value > found[0]):
                found = value, er, trial
        if found is None:
            break
        best, residuals, w = found
    return best, w


def material(p, length, corridor, margin, deep):
    m = len(p)
    distance = cdist(p, p)
    cap = min(m//2, int(np.floor((corridor-margin)*m/length)))
    if cap < 1:
        return dict(lower=0., phase=0., corridor_slack=corridor, type='none')
    phases = []
    uniform = np.full(m, 1./m)
    for k in range(1, cap+1):
        label = (np.arange(m)+k)%m
        change = np.abs(distance-distance[np.ix_(label, label)])
        i, j = np.unravel_index(np.argmax(change), change.shape)
        chord = .5*float(change[i, j])
        rms = weighted_motion(p, p[label], uniform)[0]
        phases.append((max(rms, chord), k, int(i), int(j), rms, chord))
    phases.sort(reverse=True)
    best = None
    for _, k, i, j, rms, chord in phases[:(8 if deep else 3)]:
        shifted = np.roll(p, -k, axis=0)
        value, w = improve_weights(p, shifted, i, j, 28 if deep else 8)
        lower = max(value, rms, chord)
        if best is not None and lower <= best['lower']:
            continue
        typ = 'weighted_Procrustes' if lower == value else 'uniform_RMS' if lower == rms else 'chord'
        # Uniform background + the explicit excess weights reconstruct w.
        bg = float(w.min())
        idx = np.flatnonzero(w > bg+2.e-14)
        best = dict(lower=lower, phase=k*length/m, phase_nodes=k,
                    corridor_slack=corridor-k*length/m, type=typ,
                    pair=[i, j], chord_before=distance[i, j],
                    chord_after=np.linalg.norm(shifted[i]-shifted[j]), chord_lower=chord,
                    uniform_RMS_lower=rms, weighted_lower=value, weights_background=bg,
                    weights_excess=[[int(a), float(w[a]-bg)] for a in idx],
                    total_weights=float(w.sum()))
    return best

def measure(profile, z, count, opts, deep):
    h = profile.length(z)
    length = 4*h
    p, t, n, b, closure = full_samples(profile, z, count, substeps=8 if deep else 4)
    hw = opts.halfwidth
    corridor = 2*profile.width*h
    mtest = material(p, length, corridor, opts.patch_margin, deep)
    kgrid = np.linspace(0., 1., max(1025, 4*count+1))
    kmax = np.max(abs(profile.values(kgrid, z)))
    principal = .5*(kmax+np.sqrt(kmax*kmax+4.))
    core_radius, pair = normal_minimum(p, None, core_tangent=t)
    ds = length/count
    dc = float(cdist(p, p).max())
    # The norm is separately convex in each transverse variable. Longitudinal
    # speed at either edge is sqrt(1+hw^2); each endpoint loses <= ds/2.
    de = max(cdist(p+u*b, p+v*b).max() for u in (-hw, hw) for v in (-hw, hw))
    dpad = min(dc+ds+2*hw, de+np.hypot(1., hw)*ds)
    obs = min(core_radius, 1./principal)
    row = dict(side=profile.side, width=profile.width, policy=profile.policy, z=z.copy(),
               base_quarter=profile.h, quarter=h, length=length, material=mtest, nodes=count,
               exact_corridor_length=corridor, plateau_k=profile.plateau(z),
               screw_advance_at_phase=mtest['phase']/np.hypot(1., profile.plateau(z)),
               halfwidth=hw, sampled_D_core=dc, sampled_D_band=de, padded_D_band=dpad,
               kappa_max_sampled=kmax, principal_max_from_sampled_k=principal,
               core_radius=core_radius, core_pair=pair, local_radius_ratio=1./(principal*dpad),
               reflected_closure_residual=closure)
    if deep:
        us = np.linspace(-hw, hw, 5)
        points = np.concatenate([p+u*b for u in us])
        normals = np.concatenate([(n+u*t)/np.hypot(1., u) for u in us])
        edge = np.repeat([-1, 0, 0, 0, 1], count)
        rb, ids = normal_minimum(points, normals, second=np.tile(b, (5, 1)), edge_sign=edge)
        obs = min(rb, 1./principal)
        mroll = rolling_bounds(points, normals)
        row.update(whole_band_normal_radius=rb, whole_band_normal_pair=[list(divmod(i, count)) for i in ids],
                   rolling=mroll, direct_full_period=independent_closed_integration(profile, z))
        row['closing_D_window_for_this_witness'] = [
            dict(sign=v['sign'], lower=max(v['lower'], de),
                 upper=min(10*mroll['radius_ceiling'], mtest['lower']/.3))
            for v in mroll['necessary_D']]
    row.update(material_ratio=mtest['lower']/dpad, observed_radius_ratio=obs/dpad,
               score=min(mtest['lower']/(.3*dpad), obs/(.1*dpad)))
    return row


def reference_control(orbit, reference, n, opts):
    pr = Profile(reference, orbit.length/4, 0, 0., 0)
    z = np.zeros(5)
    p, t, nrm, b, er = full_samples(pr, z, n, substeps=12)
    pos, tr, nr, br, _ = orbit.data(2*np.pi*np.arange(n)/n)
    r = np.stack((tr[0], nr[0], br[0]), axis=1)
    src = (p, t, nrm, b)
    expected = (pos-pos[0], tr, nr, br)
    errors = [float(np.max(np.linalg.norm(a@r.T-v, axis=1))) for a, v in zip(src, expected)]
    material_free = material(p, orbit.length, orbit.length/4+opts.patch_margin,
                             opts.patch_margin, True)
    return dict(position_frame_max_errors=errors, reflected_closure_residual=er,
                amplitude_without_corridor_restriction=material_free, nodes=n)


def run(opts):
    orbit = Orbit(BASE, -1, opts.reference_nodes)
    ref, coef, err = cosine_reference(orbit, opts.degree)
    control = reference_control(orbit, ref, opts.refine_nodes, opts)
    if max(control['position_frame_max_errors']) > 2.e-5:
        raise ArithmeticError('Original arclength and Frenet reference disagree: '+str(control))
    ranked, summary, attempts = [], [], 0
    for side in range(2):
        for policy in range(3):
            z = np.zeros(5)
            for w in opts.widths:
                profile = Profile(ref, orbit.length/4, side, w, policy)
                attempts += 1
                sol, iterations, residual = correct(profile, z, opts.steps)
                if sol is None:
                    summary.append(dict(side=side, policy=policy, width=w, status='closure_stalled',
                                        iterations=iterations, residual=residual))
                    # A later width can have a different endpoint-Jacobian rank.
                    continue
                z = sol
                val = measure(profile, z, opts.coarse_nodes, opts, False)
                summary.append(dict(side=side, policy=policy, width=w, status='closed_discrete',
                                    iterations=iterations, residual=residual, score=val['score'],
                                    material=val['material_ratio'], radius=val['observed_radius_ratio'],
                                    corridor=val['exact_corridor_length'], phase=val['material']['phase']))
                ranked.append((val['score'], side, policy, w, z.copy()))
    ranked.sort(key=lambda v: v[0], reverse=True)
    fine = []
    for _, side, policy, w, z0 in ranked[:opts.final_count]:
        profile = Profile(ref, orbit.length/4, side, w, policy)
        sol, it, res = correct(profile, z0, opts.fine_steps)
        if sol is None:
            continue
        val = measure(profile, sol, opts.refine_nodes, opts, True)
        val.update(final_corrector_iterations=it, fine_period_residual=res)
        if max(val['direct_full_period'].values()) <= 2.e-6:
            fine.append(val)
    fine.sort(key=lambda v: v['score'], reverse=True)
    return dict(actual_BM_parameters=list(orbit.par), reference_length=orbit.length,
                reference_cosine_degree=len(coef)-1, reference_k_error_sampled=err,
                reference=control, parameters=vars(opts), attempted=attempts, closed_coarse=len(ranked),
                fine_checked=len(fine), simultaneous_floating=sum(int(v['score'] >= 1) for v in fine),
                progress=summary, best=fine,
                prior_long_rail=dict(run=46864241994, job=143401262086, best_score=.5541184844528101),
                prior_closed_torus=dict(run=46859930427, job=143386214733,
                                        tested_radius_over_D=.01187386388689445),
                limits='An actual constant-curvature corridor and a floating periodic band. No global closed carrier or certified continuum reach.')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--reference-nodes', type=int, default=8192)
    ap.add_argument('--degree', type=int, default=128)
    ap.add_argument('--steps', type=int, default=144)
    ap.add_argument('--fine-steps', type=int, default=1024)
    ap.add_argument('--coarse-nodes', type=int, default=80)
    ap.add_argument('--refine-nodes', type=int, default=320)
    ap.add_argument('--final-count', type=int, default=8)
    ap.add_argument('--halfwidth', type=float, default=.015)
    ap.add_argument('--patch-margin', type=float, default=.012)
    ap.add_argument('--widths', type=float, nargs='+',
                    default=[.06, .12, .18, .24, .30, .36, .40, .44, .48, .52, .56, .60, .64, .68])
    opts = ap.parse_args()
    if (min(opts.coarse_nodes, opts.refine_nodes) < 16 or opts.coarse_nodes%4 or opts.refine_nodes%4 or
        min(opts.steps, opts.fine_steps, opts.degree) < 16 or opts.reference_nodes < 512 or
        min(opts.widths) <= 0 or max(opts.widths) > .80 or opts.widths != sorted(set(opts.widths)) or
        min(opts.halfwidth, opts.patch_margin) <= 0 or opts.final_count < 1):
        ap.error('Invalid resolution, corridor widths, or safety margin')
    start = time.perf_counter_ns()
    try:
        result = run(opts)
        result['elapsed_ns'] = time.perf_counter_ns()-start
        print(json.dumps(plain(result), sort_keys=True, allow_nan=False))
    finally:
        print('HELIX_CONTINUATION_EXECUTION_NS', time.perf_counter_ns()-start, flush=True)


if __name__ == '__main__':
    main()
