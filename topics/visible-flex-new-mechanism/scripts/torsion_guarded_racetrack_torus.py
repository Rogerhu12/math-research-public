"""Maintain a sampled embedded torus while fitting circular metric symmetry.

The starting torus uses a smooth, convex, closed transverse profile with a
straight interval reproducing the binormal collar. Every accepted trial must
pass independent rank, curvature, normal-ball, diameter, and triangle-contact
guards. Intermediate geometry tests sample the straight homotopy of vertex
positions. They are not a continuous triangle collision certificate.
"""
import argparse
import functools
import json
import os
import time

for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = os.environ.get('TORUS_BLAS_THREADS', '1')

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import expit
from scipy.sparse.linalg import LinearOperator, lsmr

import torsion_full_torus_periodic_fit as base


def smooth(u):
    if u <= 0.:
        return 0.
    if u >= 1.:
        return 1.
    return float(expit(-1/u+1/(1-u)))


@functools.lru_cache(maxsize=24)
def race_quarter(r, h):
    t0 = h/r
    t1 = min(2*t0, .80*np.pi/2)
    if not 0 < t0 < t1:
        raise ValueError("The requested initial rolling profile has no regular cap")
    def turning(t):
        return smooth((t-t0)/(t1-t0))
    scale = (np.pi/2)/quad(turning, 0., np.pi/2, points=[t0, t1],
                           epsabs=1.e-13, epsrel=1.e-13)[0]
    def rhs(t, y):
        return scale*turning(t), r*np.cos(y[0]), r*np.sin(y[0])
    sol = solve_ivp(rhs, [0., np.pi/2], [0., 0., 0.], method='DOP853',
                    atol=1.e-13, rtol=2.e-12, max_step=.025, dense_output=True)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.sol, float(sol.y[2, -1])


def race(v, r, h, sign):
    sol, ymax = race_quarter(float(r), float(h))
    z = (v+np.pi) % (2*np.pi)-np.pi
    w = np.abs(z)
    q = np.minimum(w, np.pi-w)
    phi, p, c = sol(q)
    p, c = np.where(q <= h/r, r*q, p), np.where(q <= h/r, 0., c)
    phi = np.where(q <= h/r, 0., phi)
    side = np.where(w <= np.pi/2, 1., -1.)
    return (np.sign(z)*p, sign*np.where(side > 0., c, 2*ymax-c),
            r*side*np.cos(phi), sign*np.sign(z)*r*np.sin(phi))


class RaceFields(base.Fields):
    def __init__(self, orbit, theta, v, desc, radius, sign, halfwidth):
        super().__init__(orbit, theta, v, desc, radius, sign, halfwidth)
        y, tang, normal, bn, k = orbit.data(theta)
        p, q, dp, dq = race(v, radius, halfwidth, sign)
        # The old window starts at arcsin(h/r), so it also vanishes on |v|<=h/r.
        self.y[:] = (y[:, None]+p[None, :, None]*bn[:, None]
                     +q[None, :, None]*normal[:, None]).reshape(-1, 3)
        self.a[:] = (tang[:, None]-p[None, :, None]*normal[:, None]+
                     q[None, :, None]*(bn-k[:, None]*tang)[:, None]).reshape(-1, 3)
        self.c[:] = ((dp[None, :, None]*bn[:, None]+dq[None, :, None]*normal[:, None])
                     /radius).reshape(-1, 3)


def deriv_theta(y, shape):
    return base.angular_derivative(y.reshape((*shape, 3))).reshape(-1, 3)


class Jets:
    """Linear position and first/second derivative maps on a rectangular grid."""
    def __init__(self, orbit, theta, v, desc, r, h):
        self.o, self.r = orbit, r
        self.f = RaceFields(orbit, theta, v, desc, r, -1, h)
        self.shape = self.f.shape
        eps = 2.e-5
        fp = RaceFields(orbit, theta, v+eps, desc, r, -1, h)
        fm = RaceFields(orbit, theta, v-eps, desc, r, -1, h)
        self.cc0 = (fp.c-fm.c)/(2*eps*r)
        self.cc = []
        for (ids, mp), (_, mm) in zip(fp.block, fm.block):
            self.cc.append((ids, (mp[2]-mm[2])/(2*eps*r)))

    def apply(self, x, linear=False):
        y, a, c = self.f.apply(x, derivative=linear)
        aa = deriv_theta(a, self.shape)/self.o.d
        ac = deriv_theta(c, self.shape)/self.o.d
        cc = np.zeros_like(c) if linear else self.cc0.copy()
        for k, (ids, m) in enumerate(self.cc):
            cc[:, k] += m @ np.asarray(x).ravel()[ids]
        return y, a, c, aa, ac, cc


def geometry(jets, x):
    y, a, c, aa, ac, cc = jets.apply(x)
    cross = np.cross(a, c)
    area = np.linalg.norm(cross, axis=1)
    n = cross/np.maximum(area, 1.e-14)[:, None]
    e, f, g = base.dot(a, a), base.dot(a, c), base.dot(c, c)
    h0, h1, h2 = base.dot(n, aa), base.dot(n, ac), base.dot(n, cc)
    det = np.maximum(area**2, 1.e-18)
    trace = (g*h0+e*h2-2*f*h1)/det
    gauss = (h0*h2-h1**2)/det
    kmax = .5*(np.abs(trace)+np.sqrt(np.maximum(0, trace**2-4*gauss)))
    return (y, a, c, aa, ac, cc, n, area, e, f, g, kmax)


class Extra:
    """Relative metric variance and physical directional curvature penalty."""
    def __init__(self, jets, rho, weight):
        self.j, self.rho, self.weight = jets, rho, weight
        ns, nv = jets.shape
        self.mm = np.sqrt(ns*nv)
        alpha = (np.arange(8)*np.pi/8)[:, None]
        self.u, self.v = np.cos(alpha), np.sin(alpha)
        self.derivative_columns = None

    def data(self, x, jac=False):
        _, a, c, aa, ac, cc, norm, area, e, f, g, _ = geometry(self.j, x)
        u, v = self.u, self.v
        e, g = np.maximum(e, 1.e-10), np.maximum(g, 1.e-10)
        corr = np.clip(f/np.sqrt(e*g), -.999999, .999999)
        metric = np.column_stack((np.log(e), np.arctanh(corr), np.log(g)))
        we = (u[..., None]*a[None]+v[..., None]*c[None])
        se = u[..., None]**2*aa[None]+2*(u*v)[..., None]*ac[None]+v[..., None]**2*cc[None]
        ii = np.einsum('ki,hki->hk', norm, se)
        hinge = self.rho*np.abs(ii)-base.dot(we, we)
        cw = self.weight/(np.sqrt(len(u))*self.mm)
        res = np.r_[(base.subtract_mean(metric, self.j.shape)/self.mm).ravel(),
                    (cw*np.maximum(hinge, 0.)).ravel()]
        if not jac:
            return res

        def one(vv):
            _, da, dc, daa, dac, dcc = self.j.apply(vv, linear=True)
            de, df, dg = 2*base.dot(a, da), base.dot(da, c)+base.dot(a, dc), 2*base.dot(c, dc)
            dz = (df/np.sqrt(e*g)-.5*corr*(de/e+dg/g))/(1-corr**2)
            dm = np.column_stack((de/e, dz, dg/g))
            nc = np.cross(da, c)+np.cross(a, dc)
            dn = (nc-norm*base.dot(nc, norm)[:, None])/np.maximum(area, 1.e-12)[:, None]
            dwe = u[..., None]*da[None]+v[..., None]*dc[None]
            dse = u[..., None]**2*daa[None]+2*(u*v)[..., None]*dac[None]+v[..., None]**2*dcc[None]
            di = np.einsum('ki,hki->hk', dn, se)+np.einsum('ki,hki->hk', norm, dse)
            dh = (hinge > 0.)*(self.rho*np.sign(ii)*di-2*base.dot(we, dwe))
            return np.r_[(base.subtract_mean(dm, self.j.shape)/self.mm).ravel(),
                         (cw*dh).ravel()]
        n = self.j.f.ncoef
        mat = np.column_stack([one(col) for col in np.eye(n)])
        return res, mat


class Monitor:
    def __init__(self, orbit, desc, r, args):
        self.r, self.o, self.args = r, orbit, args
        ns, nv = args.guard_theta, args.guard_v
        z = args.halfwidth/r
        shoulder = z*np.array([.5, 1., 1.25, 1.5, 1.75, 2., 2.5])
        self.v = np.unique(np.round(np.mod(np.r_[base.grid(nv), shoulder, -shoulder,
                                               np.pi+shoulder, np.pi-shoulder], base.TAU), 12))
        self.j = Jets(orbit, base.grid(ns), self.v, desc, r, args.halfwidth)
        self.mesh = RaceFields(orbit, base.grid(args.mesh_nodes), base.grid(args.mesh_nodes),
                               desc, r, -1, args.halfwidth)

    def check(self, x, old=None, cheap=False):
        y, a, c, _, _, _, n, area, e, f, g, k = geometry(self.j, x)
        raw = np.column_stack((e, f, g)).reshape((*self.j.shape, 3))
        err = base.relative_eigen_error(raw.mean(axis=0), raw)
        index = int(np.argmax(k))
        rec = dict(min_area=float(np.min(area)), max_curvature=float(k[index]),
                   curvature_arg=[int(z) for z in np.unravel_index(index, self.j.shape)],
                   relative_metric=err, mesh_contacts=None, homotopy_contacts=None)
        mesh = self.mesh.apply(x)[0]
        if cheap:
            return rec, mesh
        d, rn, _, _ = base.vertex_pairs(y, n)
        rloc = 1/max(float(k[index]), 1.e-15)
        witness = self.o.witness['material_chord_lower']
        dtheta = base.TAU/self.j.shape[0]
        dv = np.max(np.diff(np.r_[self.v, self.v[0]+base.TAU]))
        dpad = (d+self.o.d*np.max(np.sqrt(e))*dtheta
                +self.r*np.max(np.sqrt(g))*dv)
        rec.update(D=d, estimated_padded_D=float(dpad), normal_radius=float(rn),
                   local_radius=rloc, sampled_reach=float(min(rloc, rn)),
                   sampled_reach_ratio=float(min(rloc, rn)/d), material_witness_over_D=witness/d,
                   material_witness_over_padded_D=float(witness/dpad))
        m = self.args.mesh_nodes
        contacts = base.mesh_contacts(mesh, m, m)
        rec['mesh_contacts'] = contacts['nonadjacent_triangle_contacts']
        rec['mesh_pair_examples'] = contacts['example_pairs']
        rec['homotopy_contacts'] = []
        if old is not None and rec['mesh_contacts'] == 0:
            for t in self.args.bridge_fractions:
                mid = (1-t)*old+t*mesh
                count = base.mesh_contacts(mid, m, m)['nonadjacent_triangle_contacts']
                rec['homotopy_contacts'].append(count)
                if count:
                    break
        return rec, mesh


def guarded(rec, floor, opts, diameter_limit):
    return (rec['min_area'] >= opts.area_floor and rec['relative_metric'] is not None
            and rec['max_curvature'] <= 1/floor and rec['D'] <= diameter_limit
            and rec['normal_radius'] >= floor and rec['mesh_contacts'] == 0
            and not any(rec['homotopy_contacts']))


class Solver:
    def __init__(self, orbit, desc, opts, radius):
        from types import SimpleNamespace
        self.opts, self.r, self.o = opts, radius, orbit
        self.monitor = Monitor(orbit, desc, radius, opts)
        g = Jets(orbit, base.grid(opts.theta_nodes), base.grid(opts.v_nodes), desc,
                 radius, opts.halfwidth)
        stage_goal = min(orbit.reach_goal, max(.85*radius, opts.initial_radius))
        proxy = SimpleNamespace(diameter_limit=orbit.diameter_limit, reach_goal=stage_goal)
        self.original = base.Problem(g.f, proxy, desc, opts)
        self.extra = Extra(g, stage_goal, opts.curvature_weight)

    def residual(self, x):
        return np.r_[self.original.residual(x), self.extra.data(x)]

    def direction(self, x):
        r0 = self.original.residual(x)
        j0 = self.original.jac(x)
        r1, j1 = self.extra.data(x, jac=True)
        ns, nv = len(r0), len(x)
        def fwd(v):
            v = np.asarray(v).ravel()
            return np.r_[j0 @ v, j1 @ v]
        def rev(w):
            w = np.asarray(w).ravel()
            return j0.rmatvec(w[:ns])+j1.T @ w[ns:]
        op = LinearOperator((len(r0)+len(r1), nv), matvec=fwd, rmatvec=rev,
                            dtype=np.float64)
        res = np.r_[r0, r1]
        vec = lsmr(op, -res, damp=self.opts.damping, maxiter=self.opts.lsmr_steps,
                   atol=1.e-7, btol=1.e-7)
        return vec[0], float(.5*res@res), int(vec[2])

    def check_linearization(self):
        rng = np.random.default_rng(2851)
        x = rng.normal(0., 1.e-6, self.original.f.ncoef)
        vec = rng.normal(size=len(x))
        vec /= np.linalg.norm(vec)
        _, jac = self.extra.data(x, jac=True)
        step = 2.e-7
        fd = (self.extra.data(x+step*vec)-self.extra.data(x-step*vec))/(2*step)
        rel = float(np.linalg.norm(fd-jac@vec)/max(1.e-9, np.linalg.norm(fd)))
        if rel > 5.e-4:
            raise ArithmeticError(f"Extra metric/curvature Jacobian FD mismatch {rel}")
        return rel

    def correct(self, x, rec, mesh, floor, reference, iterations):
        opts = self.opts
        log = []
        for it in range(iterations):
            direction, cost, lsm = self.direction(x)
            dirs = [('gauss_newton', direction)]
            if it == 0 and opts.use_return_direction:
                dirs.append(('official_negative_return_direction', reference*(self.r/.28)-x))
            accepted = None
            rejection = dict(cost=0, rank_or_curvature=0, diameter_or_ball_or_contact=0)
            for label, vec in dirs:
                for power in range(opts.line_steps):
                    t = 2.**(-power)
                    trial = x+t*vec
                    rs = self.residual(trial)
                    fc = float(.5*rs@rs)
                    if not np.isfinite(fc) or fc >= cost-1.e-12:
                        rejection['cost'] += 1
                        continue
                    quick, _ = self.monitor.check(trial, cheap=True)
                    if (quick['min_area'] < opts.area_floor or quick['relative_metric'] is None
                            or quick['max_curvature'] > 1/floor):
                        rejection['rank_or_curvature'] += 1
                        continue
                    checks, candidate = self.monitor.check(trial, old=mesh)
                    if not guarded(checks, floor, opts, self.o.diameter_limit):
                        rejection['diameter_or_ball_or_contact'] += 1
                        continue
                    if accepted is None or fc < accepted[0]:
                        accepted = (fc, trial, checks, candidate, label, t)
                    break
            if accepted is None:
                log.append(dict(iteration=it, cost=cost, lsmr_iterations=lsm,
                                rejected=rejection, accepted=False))
                break
            fc, x, rec, mesh, label, weight = accepted
            log.append(dict(iteration=it, cost=cost, new_cost=fc, lsmr_iterations=lsm,
                            rejected=rejection, accepted=True, direction=label, step=weight,
                            tested_reach=rec['sampled_reach'], tested_area=rec['min_area'],
                            tested_triangle_intersections=rec['mesh_contacts']))
        return x, rec, mesh, log


REFERENCE_MODES = [[0,1,0,1,0],[0,1,1,0,1],[0,1,1,1,0],[0,1,2,0,1],[0,1,2,1,0],[0,1,3,0,1],[0,1,3,1,0],[0,1,4,0,1],[0,1,4,1,0],[0,3,0,1,0],[0,3,1,0,1],[0,3,1,1,0],[0,3,2,0,1],[0,3,2,1,0],[0,3,3,0,1],[0,3,3,1,0],[0,3,4,0,1],[0,3,4,1,0],[0,5,0,1,0],[0,5,1,0,1],[0,5,1,1,0],[0,5,2,0,1],[0,5,2,1,0],[0,5,3,0,1],[0,5,3,1,0],[0,5,4,0,1],[0,5,4,1,0],[1,1,0,0,0],[1,1,1,0,0],[1,1,1,1,1],[1,1,2,0,0],[1,1,2,1,1],[1,1,3,0,0],[1,1,3,1,1],[1,1,4,0,0],[1,1,4,1,1],[1,3,0,0,0],[1,3,1,0,0],[1,3,1,1,1],[1,3,2,0,0],[1,3,2,1,1],[1,3,3,0,0],[1,3,3,1,1],[1,3,4,0,0],[1,3,4,1,1],[1,5,0,0,0],[1,5,1,0,0],[1,5,1,1,1],[1,5,2,0,0],[1,5,2,1,1],[1,5,3,0,0],[1,5,3,1,1],[1,5,4,0,0],[1,5,4,1,1],[2,0,1,0,1],[2,0,2,0,1],[2,0,3,0,1],[2,0,4,0,1],[2,2,0,1,0],[2,2,1,0,1],[2,2,1,1,0],[2,2,2,0,1],[2,2,2,1,0],[2,2,3,0,1],[2,2,3,1,0],[2,2,4,0,1],[2,2,4,1,0],[2,4,0,1,0],[2,4,1,0,1],[2,4,1,1,0],[2,4,2,0,1],[2,4,2,1,0],[2,4,3,0,1],[2,4,3,1,0],[2,4,4,0,1],[2,4,4,1,0]]
REFERENCE_COEFFICIENTS = [0.23994397651347746,-0.09473109128010353,0.0977068400446501,-0.045868549037250364,0.015763912120962797,-0.011851139092478355,-0.0013515584371400014,-0.001995764628998971,0.006519957949085345,-0.047169791619112916,-0.07722264193959107,0.03439710259850732,-0.036559378018939936,0.03142908036070644,-0.019899150862186243,0.011599574423464307,-0.007664419468490655,0.0029357763793595787,0.004302821647429385,0.007892742380942772,0.014294163408316332,0.01098169805062634,0.0060290865113617545,0.004108352650174016,0.0009186226765177641,0.001512416148235253,-0.001757504786470428,-0.02100697821863358,-0.028125736283106786,0.32686239339311146,0.004125530689488128,0.10364069506111354,-0.009650974415494009,0.005570279988273385,-0.006960733296349215,0.001452883427232225,0.22563851946882776,0.025034012312775307,0.1427247168475281,0.012608683776795193,0.05572221923945411,-0.0015223092513399527,0.010004554827977383,-0.0001028850323020775,0.001872477342090834,0.04020352764905345,0.004651432250729032,0.06612551965189684,0.010876452921291607,0.03564772929276665,-0.0003352848110773006,0.014001632097777104,-0.001334391431045492,0.002698536766023735,-0.11699034813330801,-0.048567531624930375,-0.017533888742311873,-0.0031019514336571062,-0.28459554573553314,0.24678852206806323,-0.02647280507920527,0.07446670308542867,-0.021027843749297136,0.0016890333131540458,-0.007289268260975312,-0.0015588112038182023,0.0007304520185795742,-0.06543603981596903,0.11888478787142984,-0.015047290116492862,0.06311607761905608,-0.013365413719995913,0.017881300602055207,0.003971492848744564,0.0026369652436103183,0.0016663976130451986]
REFERENCE_RECEIPT = "run 46854104895 / job 143366061118 / e079303e7d19f203dbc5f537599e2276b62e98128f80129cba01b18fcb51ed21"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--case', nargs=3, type=float, default=base.BASE)
    ap.add_argument('--branch-index', type=int, default=-1)
    ap.add_argument('--halfwidth', type=float, default=.015)
    ap.add_argument('--initial-radius', type=float, default=.065)
    ap.add_argument('--final-radius', type=float, default=.280)
    ap.add_argument('--radius-step', type=float, default=.035)
    ap.add_argument('--min-radius-step', type=float, default=.004)
    ap.add_argument('--theta-nodes', type=int, default=28)
    ap.add_argument('--v-nodes', type=int, default=28)
    ap.add_argument('--theta-modes', type=int, default=5)
    ap.add_argument('--v-modes', type=int, default=4)
    ap.add_argument('--guard-theta', type=int, default=32)
    ap.add_argument('--guard-v', type=int, default=20)
    ap.add_argument('--mesh-nodes', type=int, default=20)
    ap.add_argument('--bridge-fractions', type=float, nargs='*', default=[.25, .5, .75])
    ap.add_argument('--geometry-nodes', type=int, default=8)
    ap.add_argument('--geometry-weight', type=float, default=1.5)
    ap.add_argument('--area-weight', type=float, default=.7)
    ap.add_argument('--gauge-weight', type=float, default=.2)
    ap.add_argument('--regularization', type=float, default=.0001)
    ap.add_argument('--curvature-weight', type=float, default=1.5)
    ap.add_argument('--area-floor', type=float, default=.28)
    ap.add_argument('--floor-initial-fraction', type=float, default=.65)
    ap.add_argument('--floor-radius-fraction', type=float, default=.25)
    ap.add_argument('--damping', type=float, default=.012)
    ap.add_argument('--lsmr-steps', type=int, default=45)
    ap.add_argument('--stage-iters', type=int, default=3)
    ap.add_argument('--final-iters', type=int, default=5)
    ap.add_argument('--line-steps', type=int, default=7)
    ap.add_argument('--max-stage-attempts', type=int, default=20)
    ap.add_argument('--orbit-nodes', type=int, default=4096)
    ap.add_argument('--use-return-direction', action=argparse.BooleanOptionalAction, default=True)
    opts = ap.parse_args()
    if (not 0 < opts.halfwidth < .45*opts.initial_radius <= .45*opts.final_radius
            or not 0 < opts.min_radius_step <= opts.radius_step
            or min(opts.guard_theta, opts.guard_v, opts.mesh_nodes) < 12
            or any(n % 4 for n in (opts.theta_nodes, opts.v_nodes, opts.guard_theta, opts.guard_v,
                                    opts.mesh_nodes))
            or opts.theta_nodes < 4*opts.theta_modes+2 or opts.v_nodes < 4*opts.v_modes+2
            or not 0 < opts.floor_initial_fraction < 1.
            or min(opts.lsmr_steps, opts.stage_iters, opts.line_steps, opts.max_stage_attempts) < 1
            or any(t <= 0. or t >= 1. for t in opts.bridge_fractions)):
        ap.error("Invalid radius, resolution, homotopy fractions, or continuation budget.")
    orb = base.Orbit(opts.case, opts.branch_index, opts.orbit_nodes)
    desc = base.modes(opts.theta_modes, opts.v_modes)
    coeffs = dict(zip(map(tuple, REFERENCE_MODES), REFERENCE_COEFFICIENTS))
    reference = np.array([coeffs.get(key, 0.) for key in desc])
    x = np.zeros(len(desc))
    r = opts.initial_radius
    start = time.perf_counter_ns()
    solver = Solver(orb, desc, opts, r)
    check = solver.check_linearization()
    rec, mesh = solver.monitor.check(x)
    initial = rec.copy()
    floor = opts.floor_initial_fraction*rec['sampled_reach']
    basic = dict(parameters=vars(opts), core_parameters=orb.par, actual_core_length=orb.length,
                 orbit_closure_residual=orb.period_error, material_witness=orb.witness,
                 target_D=orb.diameter_limit, target_reach=orb.reach_goal,
                 reference=REFERENCE_RECEIPT, descriptor_order=desc, jacobian_FD_relative=check,
                 initial=initial, guard_scope="Finite metric, curvature, ordered normal pairs, mesh contacts and homotopy samples.")
    if floor <= 0. or not guarded(rec, floor, opts, orb.diameter_limit):
        print(json.dumps(base.convert(dict(**basic, status='initial_seed_rejected',
                                           elapsed_ns=time.perf_counter_ns()-start)),
                         sort_keys=True, allow_nan=False))
        return
    x, rec, mesh, inner = solver.correct(x, rec, mesh, floor, reference, opts.stage_iters)
    stages = [dict(radius=r, floor=floor, admitted=True, corrected=inner, state=rec)]
    step = opts.radius_step
    for _ in range(opts.max_stage_attempts):
        if r >= opts.final_radius-1.e-10:
            break
        trial_r = min(opts.final_radius, r+step)
        nxt = Solver(orb, desc, opts, trial_r)
        prop, coords = nxt.monitor.check(x, old=mesh)
        prop_floor = max(floor, min(opts.floor_initial_fraction*rec['sampled_reach'],
                                     opts.floor_radius_fraction*trial_r))
        accepted = guarded(prop, prop_floor, opts, orb.diameter_limit)
        if not accepted:
            stages.append(dict(radius=trial_r, floor=prop_floor, admitted=False, state=prop))
            step *= .5
            if step < opts.min_radius_step:
                break
            continue
        floor, r = prop_floor, trial_r
        x, rec, mesh, inner = nxt.correct(x, prop, coords, floor, reference, opts.stage_iters)
        stages.append(dict(radius=r, floor=floor, admitted=True, corrected=inner, state=rec))
        solver = nxt
        step = min(opts.radius_step, step*1.5)
    x, rec, mesh, tail = solver.correct(x, rec, mesh, floor, reference, opts.final_iters)
    fine_opts = argparse.Namespace(**vars(opts))
    fine_opts.guard_theta = max(64, 2*opts.guard_theta)
    fine_opts.guard_v = max(40, 2*opts.guard_v)
    fine_opts.mesh_nodes = max(32, opts.mesh_nodes+12)
    fine_monitor = Monitor(orb, desc, r, fine_opts)
    refined, _ = fine_monitor.check(x)
    status = 'requested_profile_radius_reached' if r >= opts.final_radius-1.e-10 else 'radius_guard_stalled'
    report = dict(**basic, status=status, accepted_profile_radius=r, final_hard_floor=floor,
                  stages=stages, final_corrections=tail, coarse_final=rec, fine_final=refined,
                  coefficients=x, elapsed_ns=time.perf_counter_ns()-start)
    print(json.dumps(base.convert(report), allow_nan=False, sort_keys=True))


if __name__ == '__main__':
    main()
