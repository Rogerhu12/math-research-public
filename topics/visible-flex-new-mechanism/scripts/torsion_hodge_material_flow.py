"""Recover the archived physical torus and measure its canonical conformal circle flow.

The Hodge equation is solved on odd Fourier grids. The output uses actual
flattened-coordinate orbits, with full-phase metric oscillation, physical
marked-chord lower bounds and an independent grid refinement. A small
physical-shape search admits only trials with improved sampled reach, zero
mesh contacts, and lower verified full-phase metric variation.
"""
import argparse
import json
import os
import time
from types import SimpleNamespace

for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = os.environ.get('TORUS_BLAS_THREADS', '1')

import numpy as np
from scipy.ndimage import map_coordinates, spline_filter
from scipy.sparse.linalg import LinearOperator, cg
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist

import torsion_full_torus_periodic_fit as base
import torsion_guarded_racetrack_torus as race

COEFFICIENTS = np.array([0.08107774082104752,-0.05312949227787529,-0.011425132843348661,-0.04319193000635999,-0.028450330510197148,-0.013110753231087544,-0.00680380980299477,-0.004792686012488676,-0.0024418784968981383,-0.020887665741063738,-0.0053477783552124515,0.0038729041722394037,0.008931008154340142,-0.002653523640442537,0.008587900144091764,-0.0025044594734623194,0.002611401064893375,-0.0009318520117926181,0.008528706530016842,0.0033877696357362554,0.0030433370370625185,0.0014452877171318174,0.0010174360432962908,0.00008580852513364454,0.0011604882399043654,0.00006284710851612553,0.00036445299006142073,-0.0061615201583291425,-0.010463474600802861,0.08972146212282033,-0.003845950186366496,0.000779453761185648,-0.003227634821364424,-0.020870250360190787,-0.0014302812197298199,-0.0066199293922453405,0.10174015761848423,-0.004116186299687572,0.044139446123998366,-0.015265777348306746,0.012532172676339479,-0.0036442071767877264,-0.003988225455066106,-0.0025682112570764516,-0.0011387486495748826,0.02462423620271444,-0.002787640889738966,0.004146743719121519,-0.004334870403680684,-0.0036994481150049675,-0.002064132884240272,-0.004678838454169145,-0.001046761283963782,-0.0014893903407550255,-0.021310728016902484,-0.014203758226472235,-0.0019218361131517361,-0.0009848767061817862,-0.10660499212165575,0.06764900085823697,0.026738439857696004,0.01418800033341997,0.022967915512527096,-0.009578848392370344,0.004532314056437021,-0.0023266969932828384,0.0036743374242716237,-0.0370441765162376,0.01682790624768493,0.0062249626510032284,-0.0023138449823741055,0.008394340452982922,-0.007868649871280388,0.002358844105457026,-0.002073384016489531,0.0017738002199494097])
MODES = [tuple(m) for m in [[0,1,0,1,0],[0,1,1,0,1],[0,1,1,1,0],[0,1,2,0,1],[0,1,2,1,0],[0,1,3,0,1],[0,1,3,1,0],[0,1,4,0,1],[0,1,4,1,0],[0,3,0,1,0],[0,3,1,0,1],[0,3,1,1,0],[0,3,2,0,1],[0,3,2,1,0],[0,3,3,0,1],[0,3,3,1,0],[0,3,4,0,1],[0,3,4,1,0],[0,5,0,1,0],[0,5,1,0,1],[0,5,1,1,0],[0,5,2,0,1],[0,5,2,1,0],[0,5,3,0,1],[0,5,3,1,0],[0,5,4,0,1],[0,5,4,1,0],[1,1,0,0,0],[1,1,1,0,0],[1,1,1,1,1],[1,1,2,0,0],[1,1,2,1,1],[1,1,3,0,0],[1,1,3,1,1],[1,1,4,0,0],[1,1,4,1,1],[1,3,0,0,0],[1,3,1,0,0],[1,3,1,1,1],[1,3,2,0,0],[1,3,2,1,1],[1,3,3,0,0],[1,3,3,1,1],[1,3,4,0,0],[1,3,4,1,1],[1,5,0,0,0],[1,5,1,0,0],[1,5,1,1,1],[1,5,2,0,0],[1,5,2,1,1],[1,5,3,0,0],[1,5,3,1,1],[1,5,4,0,0],[1,5,4,1,1],[2,0,1,0,1],[2,0,2,0,1],[2,0,3,0,1],[2,0,4,0,1],[2,2,0,1,0],[2,2,1,0,1],[2,2,1,1,0],[2,2,2,0,1],[2,2,2,1,0],[2,2,3,0,1],[2,2,3,1,0],[2,2,4,0,1],[2,2,4,1,0],[2,4,0,1,0],[2,4,1,0,1],[2,4,1,1,0],[2,4,2,0,1],[2,4,2,1,0],[2,4,3,0,1],[2,4,3,1,0],[2,4,4,0,1],[2,4,4,1,0]]]
RADIUS = 0.21429687500000003
RECEIPT = "46859930427 / 143386214733 / summary SHA256 f2ceefdaa3532f4bf77902e8877db0adb306a07d91dae0c3b37839cbde0ae795"
TAU = 2*np.pi


def periodic(x):
    # A tiny negative roundoff can have a remainder exactly equal to TAU.
    # The periodic KD tree requires a genuinely half-open box on every call.
    y = np.remainder(x, TAU)
    return np.where(y >= TAU, 0., y)


def wrap(x):
    return periodic(x+np.pi)-np.pi


class Checkpoint:
    def __init__(self, path):
        self.path = path
        self.start = time.perf_counter_ns()
        parent = os.path.dirname(os.path.abspath(path))
        os.makedirs(parent, exist_ok=True)
        self.file = open(path, 'w', encoding='utf-8')
        self.index = 0

    def save(self, kind, value):
        record = dict(index=self.index, kind=kind, elapsed_ns=time.perf_counter_ns()-self.start,
                      value=base.convert(value))
        line = json.dumps(record, allow_nan=False, sort_keys=True, separators=(',', ':'))
        self.file.write(line+'\n')
        self.file.flush()
        os.fsync(self.file.fileno())
        print('HODGE_CHECKPOINT '+line, flush=True)
        self.index += 1

    def close(self):
        self.file.close()


def coeffs(a):
    return spline_filter(a, order=3, mode='grid-wrap')


def at(cf, xy):
    n = cf.shape[0]
    return map_coordinates(cf, np.asarray(xy)*n/TAU, order=3, mode='grid-wrap',
                           prefilter=False)


class Harmonic:
    def __init__(self, e, f, g, tol, maxit):
        self.n = len(e)
        n = self.n
        if n % 2 == 0:
            raise ValueError("Odd Fourier grids exclude a spurious Nyquist nullspace")
        self.e, self.f, self.g = e, f, g
        area = np.sqrt(np.maximum(e*g-f*f, 0.))
        if area.min() < 1.e-8:
            raise ArithmeticError("Singular physical metric on the Hodge solve grid")
        self.area = area
        aa, ab, bb = g/area, -f/area, e/area
        k = np.fft.fftfreq(n, 1/n)
        self.k1, self.k2 = k[:, None], k[None, :]
        k1, k2 = self.k1, self.k2
        den = aa.mean()*k1*k1+2*ab.mean()*k1*k2+bb.mean()*k2*k2
        den[0, 0] = 1.
        def operator(x):
            x = x.reshape(n, n)
            dx, dy = self.grad(x)
            return (-self.div(aa*dx+ab*dy, ab*dx+bb*dy)+x.mean()).ravel()
        def pre(x):
            return np.fft.ifft2(np.fft.fft2(x.reshape(n, n))/den).real.ravel()
        dim = n*n
        lhs = LinearOperator((dim, dim), matvec=operator, dtype=float)
        precond = LinearOperator((dim, dim), matvec=pre, dtype=float)
        rhs = self.div(ab, bb)
        rhs -= rhs.mean()
        self.iters = 0
        def count(_):
            self.iters += 1
        ans, self.cginfo = cg(lhs, rhs.ravel(), M=precond, rtol=tol, atol=1.e-13,
                              maxiter=maxit, callback=count)
        self.pot = ans.reshape(n, n)
        self.pot -= self.pot.mean()
        bt, bv = self.grad(self.pot)
        bv += 1.
        qt, qv = aa*bt+ab*bv, ab*bt+bb*bv
        self.b1, self.b2 = bt, bv
        self.lam = (bt*qt+bv*qv)/area
        if self.lam.min() <= 0.:
            raise ArithmeticError("Nonpositive pointwise squared harmonic norm")
        self.res = float(np.max(np.abs(self.div(qt, qv))))
        self.rel_res = self.res/max(1., float(np.max(np.abs(rhs))))
        at0, av0 = qv, -qt
        self.avgt, self.avgv = float(at0.mean()), float(av0.mean())
        if self.avgt <= 1.e-9:
            raise ArithmeticError("Flat longitudinal period has an invalid sign")
        ksq = k1*k1+k2*k2
        ksq[0, 0] = 1.
        fh = (-1j*k1*np.fft.fft2(at0)-1j*k2*np.fft.fft2(av0))/ksq
        fh[0, 0] = 0.
        h = np.fft.ifft2(fh).real
        ht, hv = self.grad(h)
        self.alpha_defect = float(max(np.max(np.abs(ht+self.avgt-at0)),
                                      np.max(np.abs(hv+self.avgv-av0))))
        self.xpot = (h-self.avgv*self.pot)/self.avgt
        self.dx1, self.dx2 = self.grad(self.xpot)
        self.dy1, self.dy2 = bt, bv-1
        jac = (1+self.dx1)*(1+self.dy2)-self.dx2*self.dy1
        self.chart_min_jac = float(jac.min())
        self.jac_error = float(np.max(np.abs(jac-self.lam*area/self.avgt)))
        self.period_variation = [float(TAU*np.ptp(at0.mean(axis=0))),
                                 float(TAU*np.ptp(av0.mean(axis=1))),
                                 float(TAU*np.ptp(bt.mean(axis=0))),
                                 float(TAU*np.ptp(bv.mean(axis=1)))]
        self.cf = [coeffs(y) for y in (self.xpot, self.pot, self.dx1, self.dx2, self.dy1, self.dy2)]
        t0, v0 = np.meshgrid(base.grid(n), base.grid(n), indexing='ij')
        self.original = np.stack((t0.ravel(), v0.ravel()))
        flat = periodic(self.original+np.stack((self.xpot.ravel(), self.pot.ravel())))
        self.tree = cKDTree(flat.T, boxsize=TAU)

    def grad(self, x):
        f = np.fft.fft2(x)
        return (np.fft.ifft2(1j*self.k1*f).real, np.fft.ifft2(1j*self.k2*f).real)

    def div(self, a, b):
        return np.fft.ifft2(1j*self.k1*np.fft.fft2(a)+1j*self.k2*np.fft.fft2(b)).real

    def forward(self, p):
        return periodic(p+np.stack((at(self.cf[0], p), at(self.cf[1], p))))

    def inverse(self, target):
        shape = target.shape[1:]
        target = periodic(target.reshape(2, -1))
        _, idx = self.tree.query(target.T)
        q = self.original[:, idx].copy()
        for _ in range(14):
            err = wrap(self.forward(q)-target)
            if np.max(np.abs(err)) < 5.e-11:
                break
            a = 1+at(self.cf[2], q)
            b = at(self.cf[3], q)
            c = at(self.cf[4], q)
            d = 1+at(self.cf[5], q)
            den = a*d-b*c
            den = np.where(np.abs(den) < 1.e-8, np.where(den >= 0., 1.e-8, -1.e-8), den)
            dq = np.stack(((d*err[0]-b*err[1])/den, (a*err[1]-c*err[0])/den))
            # Trust the nearest physical lookup when a coarse inverse is poorly resolved.
            scale = np.maximum(1., np.max(np.abs(dq), axis=0)/(4*TAU/self.n))
            q = periodic(q-dq/scale)
        norm = float(np.max(np.abs(wrap(self.forward(q)-target))))
        return q.reshape((2, *shape)), norm

    def flatten(self, m):
        u, v = np.meshgrid(base.grid(m), base.grid(m), indexing='ij')
        points, inverse_error = self.inverse(np.stack((u, v)))
        # Interpolate log(lambda) to retain positivity on coarse inverse grids.
        logell = at(coeffs(np.log(self.lam)), points)
        spread = np.ptp(logell, axis=0)
        j = int(np.argmax(spread))
        i0, i1 = int(np.argmin(logell[:, j])), int(np.argmax(logell[:, j]))
        maxerr = float(np.expm1(min(700., spread[j])))
        quarter = np.roll(logell, -m//4, axis=0)
        qerr = float(np.max(np.abs(np.expm1(np.clip(logell-quarter, -700, 700)))))
        return points, dict(full_phase_metric_error=maxerr, quarter_phase_metric_error=qerr,
                            worst_leaf_index=j, extrema_x_indices=[i0, i1],
                            worst_phase_fraction=((i0-i1) % m)/m, inverse_residual=inverse_error,
                            leaf_log_lambda_spread=float(spread[j]))

    def diagnostics(self):
        return dict(cg_info=int(self.cginfo), cg_iterations=self.iters,
                    discrete_divergence_Linf=self.res, discrete_relative_residual=self.rel_res,
                    lambda_min=float(self.lam.min()), lambda_max=float(self.lam.max()),
                    beta_periods=[0., TAU], alpha_periods=[TAU*self.avgt, TAU*self.avgv],
                    measured_period_variation=self.period_variation, positive_chart_jacobian_min=self.chart_min_jac,
                    chart_area_identity_Linf=self.jac_error, closed_alpha_reconstruction_Linf=self.alpha_defect)


def physical(orb, x, r, n, opt):
    field = race.RaceFields(orb, base.grid(n), base.grid(n), MODES, r, -1, opt.halfwidth)
    y, a, c = field.apply(x)
    a, c = a*orb.d, c*r
    rt = lambda p: p.reshape(n, n)
    hodge = Harmonic(rt(base.dot(a,a)), rt(base.dot(a,c)), rt(base.dot(c,c)),
                     opt.cg_tol, opt.cg_steps)
    return y.reshape(n, n, 3), a.reshape(n,n,3), c.reshape(n,n,3), hodge


def material(physical_y, pinv, hodge, orb, m, opts, dpad):
    cf = [coeffs(physical_y[..., j]) for j in range(3)]
    def xyz(p):
        return np.stack([at(q, p) for q in cf], axis=-1)
    pts = xyz(pinv)
    # All coordinate tracks use the canonical closed harmonic flow.
    ix = np.unique(np.floor(np.arange(min(40, m))*m/min(40,m)).astype(int))
    iy = np.unique(np.floor(np.arange(min(opts.material_leaves, m))*m/min(opts.material_leaves,m)).astype(int))
    orig = pts[ix[:, None], iy].reshape(-1, 3)
    before = cdist(orig, orig)
    quarter, best = None, None
    for j in sorted(set([m//4]+[int(round(i*m/opts.material_phases)) % m for i in range(1,opts.material_phases)])):
        moved = pts[((ix+j) % m)[:, None], iy].reshape(-1, 3)
        delta = np.abs(cdist(moved,moved)-before)
        k, l = np.unravel_index(np.argmax(delta), delta.shape)
        aa, bb = orig-orig.mean(axis=0), moved-moved.mean(axis=0)
        u, _, vt = np.linalg.svd(aa.T@bb)
        residual = np.linalg.norm(aa@(u@vt)-bb, axis=1)
        chord, rms = float(delta[k,l]/2), float(np.sqrt(np.mean(residual**2)))
        item = dict(phase_fraction=j/m, physical_chord_lower=chord,
                    physical_Procrustes_RMS_lower=rms,
                    sample_Procrustes_sup=float(residual.max()), lower_over_estimated_padded_D=max(chord,rms)/dpad,
                    flat_material_labels=[[int(ix[k//len(iy)]),int(iy[k % len(iy)])],
                                          [int(ix[l//len(iy)]),int(iy[l % len(iy)])]])
        if j == m//4:
            quarter = item
        if best is None or max(chord,rms) > max(best['physical_chord_lower'],best['physical_Procrustes_RMS_lower']):
            best = item
    p0 = np.stack((base.grid(m), np.zeros(m)))
    mapped = hodge.forward(p0)
    mapped[0] += np.pi/2
    p1, err = hodge.inverse(mapped)
    yy0, yy1 = xyz(p0), xyz(p1)
    oldd = float(np.linalg.norm(yy0[0]-yy0[m//2]))
    newd = float(np.linalg.norm(yy1[0]-yy1[m//2]))
    return dict(actual_quarter=quarter, best_tested=best, original_core_pair_before=oldd,
                actual_advected_core_pair_after=newd, actual_core_pair_chord_lower=abs(oldd-newd)/2,
                core_max_transverse_parameter_drift=float(np.max(np.abs(wrap(p1[1])))),
                core_advection_inverse_residual=err, advected_major_labels=p1[:, [0,m//2]].T.tolist())


def analytic_control(n, m, opts):
    t, v = np.meshgrid(base.grid(n), base.grid(n), indexing='ij')
    u = t+.16*np.sin(t)*np.sin(v)
    y = v+.20*np.sin(t)+.13*np.sin(2*v)
    ut, uv = 1+.16*np.cos(t)*np.sin(v), .16*np.sin(t)*np.cos(v)
    yt, yv = .20*np.cos(t), 1+.26*np.cos(2*v)
    factor = np.exp(.44*np.cos(y)+.18*np.sin(2*y))
    e = factor*(ut**2+.54*ut*yt+1.4*yt**2)
    f = factor*(ut*uv+.27*(ut*yv+uv*yt)+1.4*yt*yv)
    g = factor*(uv**2+.54*uv*yv+1.4*yv**2)
    sol = Harmonic(e,f,g,opts.cg_tol,opts.cg_steps)
    _, measured = sol.flatten(m)
    true_lam = 1/((1.4-.27**2)*factor)
    return dict(n=n, beta_component_error=float(max(np.max(np.abs(sol.b1-yt)),np.max(np.abs(sol.b2-yv)))),
                lambda_error=float(np.max(np.abs(sol.lam-true_lam))), **sol.diagnostics(), **measured)


def short_hodge(orb, x, r, n, m, opt, full=False):
    y, at, cv, sol = physical(orb,x,r,n,opt)
    uv, shifts = sol.flatten(m)
    lp = np.log(sol.lam)
    la, lb = sol.grad(lp)
    speed = sol.avgt*(sol.b2*la-sol.b1*lb)/(sol.area*sol.lam)
    weights = sol.area*sol.lam
    action = float(np.sqrt(np.sum(weights*speed**2)/np.sum(weights)))
    state = dict(resolution=n, flat_nodes=m, flat_directional_loglambda_RMS=action,
                 **sol.diagnostics(), **shifts)
    if full:
        flat = y.reshape(-1, 3)
        diam = 0.
        for i in range(0,len(flat),48):
            diam = max(diam,float(cdist(flat[i:i+48],flat).max()))
        dpad = diam+TAU/n*(np.max(np.linalg.norm(at,axis=2))+np.max(np.linalg.norm(cv,axis=2)))
        state.update(D_mesh=diam, estimated_D_with_derivative_padding=float(dpad),
                     material=material(y,uv,sol,orb,m,opt,dpad))
    return state


def monitor(orb,x,r,opt,fine,oldmesh=None):
    arg = SimpleNamespace(**vars(opt))
    arg.guard_theta,arg.guard_v,arg.mesh_nodes = ((64,40,32) if fine else (32,20,20))
    arg.bridge_fractions = [.25,.5,.75]
    mon = race.Monitor(orb,MODES,r,arg)
    return mon.check(x,old=oldmesh)


def local_k(orb,x,r,n,v):
    jet = race.Jets(orb,base.grid(n),v,MODES,r,.015)
    y,a,c,_,_,_,norm,area,_,_,_,curv = race.geometry(jet,x)
    pick = (np.arange(0,n,2)[:,None]*len(v)+np.arange(0,len(v),2)).ravel()
    _, rn, _, _ = base.vertex_pairs(y[pick],norm[pick])
    return float(np.max(curv)),float(rn),float(np.min(area))


def directions(x, stage, count, rng):
    # Unit coordinates: 0.025 for the profile radius; 0.030 Euclidean norm
    # for the Fourier coefficient field. They describe changes of physical shape.
    nn = np.array([b[1] for b in MODES])
    mm = np.array([b[2] for b in MODES])
    vecs = [np.r_[1.,np.zeros(len(x))],np.r_[0.,-x/.03],
            np.r_[0.,-x*(nn**2+mm**2)/(1+nn**2+mm**2)/.03],
            np.r_[0.,-x*nn**2/(1+mm**2)/.03],
            np.r_[0.,-x*mm**2/(1+nn**2)/.03]]
    for _ in range(max(0,count-len(vecs))):
        v = rng.normal(size=len(x))/(1+.2*nn**2+.14*mm**2)
        vecs.append(np.r_[.28*rng.normal(),v])
    cleaned=[]
    for v in vecs[:count]:
        w=v.copy()
        for u in cleaned:
            w-=np.dot(w,u)*u
        size=np.linalg.norm(w)
        if size>1.e-8:
            cleaned.append(w/size)
    return np.array(cleaned)


def optimize(orb,r,x,opt,checkpoint):
    history=[]
    rng=np.random.default_rng(opt.seed)
    start_check, coarse_mesh=monitor(orb,x,r,opt,False)
    start_fine, fine_mesh=monitor(orb,x,r,opt,True)
    checkpoint.save('initial_geometry', dict(radius=r, coarse=start_check, fine=start_fine))
    if start_check['mesh_contacts'] or start_fine['mesh_contacts']:
        return r,x,[dict(status='initial_contact',coarse=start_check,fine=start_fine)]
    def guard_ok(rec,floor):
        return (rec['mesh_contacts']==0 and not any(rec['homotopy_contacts'])
                and rec['sampled_reach']>=floor and rec['D']<=orb.diameter_limit
                and rec['min_area']>=opt.area_floor)
    for stage in range(opt.shape_stages):
        base_reach=start_fine['sampled_reach']
        required=base_reach*(1+opt.reach_gain)
        check0=short_hodge(orb,x,r,opt.verify_grid,opt.verify_flat,opt)
        checkpoint.save('shape_stage_start', dict(stage=stage, radius=r, coefficients=x,
                        old_verified_reach=base_reach, hard_reach_floor=required, harmonic=check0))
        n,m=opt.search_grid,opt.search_flat
        v0=opt.halfwidth/r
        ex=v0*np.array([.75,1.,1.4,1.75,2.,2.5])
        vs=np.unique(periodic(np.round(periodic(np.r_[base.grid(n),ex,-ex,np.pi+ex,np.pi-ex]),12)))
        def trial(v):
            rr=r+.025*v[0]
            xx=x+.03*v[1:]
            return rr,xx
        def score(v):
            rr,xx=trial(v)
            h=short_hodge(orb,xx,rr,n,m,opt)
            kk,rn,aa=local_k(orb,xx,rr,n,vs)
            # Finite derivatives of a scalar invariant and a physical radius
            # drive the proposal. Independent finer geometric guards decide admission.
            return np.array([h['leaf_log_lambda_spread']+.12*np.log1p(h['flat_directional_loglambda_RMS']),
                             np.log(max(kk,1/max(rn,1.e-8)))]),h,kk,rn,aa
        vzero=np.zeros(len(x)+1)
        baseline=score(vzero)[0]
        d=directions(x,stage,opt.directions,rng)
        grads=[]
        for v in d:
            plus=score(opt.fd_step*v)[0]
            minus=score(-opt.fd_step*v)[0]
            grads.append((plus-minus)/(2*opt.fd_step))
        gm,gk=np.asarray(grads).T
        gm/=max(np.linalg.norm(gm),1.e-10)
        gk/=max(np.linalg.norm(gk),1.e-10)
        combos=[-(w*gm+(1-w)*gk)@d for w in (.15,.38,.55,.78)]
        combos.extend([d[0],-d[0],d[1],-d[1]])
        candidates=[]
        for direction in combos:
            direction=direction/max(np.linalg.norm(direction),1.e-12)
            for weight in (.30,.70,1.25):
                shift=weight*direction
                val,hd,k,rn,aa=score(shift)
                if aa < opt.area_floor*.75 or k > 1.5/required:
                    continue
                key=(val[0]-baseline[0])+.70*(val[1]-baseline[1])
                candidates.append((float(key),shift,hd['leaf_log_lambda_spread'],k,rn))
        candidates.sort(key=lambda z:z[0])
        tested,admitted=[],None
        for key,shift,pre,k,rn in candidates[:opt.finalists]:
            rr,xx=trial(shift)
            coarse,cm=monitor(orb,xx,rr,opt,False,coarse_mesh)
            if not guard_ok(coarse,required):
                tested.append(dict(key=key,radius=rr,coarse=coarse,admitted=False))
                continue
            high,fm=monitor(orb,xx,rr,opt,True,fine_mesh)
            if not guard_ok(high,required):
                tested.append(dict(key=key,radius=rr,coarse=coarse,fine=high,admitted=False))
                continue
            hv=short_hodge(orb,xx,rr,opt.verify_grid,opt.verify_flat,opt)
            good=(hv['cg_info']==0 and hv['inverse_residual']<opt.inverse_tolerance
                  and hv['positive_chart_jacobian_min']>0.
                  and hv['leaf_log_lambda_spread']<check0['leaf_log_lambda_spread']-opt.metric_gain)
            tested.append(dict(key=key,radius=rr,coarse=coarse,fine=high,
                               verification=hv,admitted=good))
            checkpoint.save('shape_candidate_harmonic', dict(stage=stage, data=tested[-1]))
            if good:
                admitted=(rr,xx,coarse,cm,high,fm,hv)
                break
        history.append(dict(stage=stage,old_verified_reach=base_reach,hard_reach_floor=required,
                 old_harmonic=check0,tested=tested,estimated_candidates=len(candidates),
                 accepted=admitted is not None))
        rr, xx = (r,x) if admitted is None else admitted[:2]
        checkpoint.save('shape_stage_complete', dict(record=history[-1], radius=rr, coefficients=xx))
        if admitted is None:
            break
        r,x,start_check,coarse_mesh,start_fine,fine_mesh,_=admitted
    return r,x,history


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--grids',type=int,nargs='+',default=[33,65,97])
    ap.add_argument('--flat-nodes',type=int,default=64)
    ap.add_argument('--search-grid',type=int,default=25)
    ap.add_argument('--search-flat',type=int,default=32)
    ap.add_argument('--verify-grid',type=int,default=49)
    ap.add_argument('--verify-flat',type=int,default=64)
    ap.add_argument('--cg-tol',type=float,default=2.e-10)
    ap.add_argument('--cg-steps',type=int,default=700)
    ap.add_argument('--material-leaves',type=int,default=12)
    ap.add_argument('--material-phases',type=int,default=12)
    ap.add_argument('--shape-stages',type=int,default=2)
    ap.add_argument('--directions',type=int,default=8)
    ap.add_argument('--finalists',type=int,default=8)
    ap.add_argument('--reach-gain',type=float,default=.035)
    ap.add_argument('--metric-gain',type=float,default=.002)
    ap.add_argument('--fd-step',type=float,default=.16)
    ap.add_argument('--area-floor',type=float,default=.25)
    ap.add_argument('--inverse-tolerance',type=float,default=.002)
    ap.add_argument('--halfwidth',type=float,default=.015)
    ap.add_argument('--seed',type=int,default=22611)
    ap.add_argument('--checkpoint-file',default=os.environ.get('HODGE_CHECKPOINT_FILE','hodge_checkpoints.jsonl'))
    opts=ap.parse_args()
    ns=list(opts.grids)+[opts.verify_grid,opts.search_grid]
    if (any(n<15 or n%2==0 for n in ns) or
        any(m<16 or m%4 for m in (opts.flat_nodes,opts.search_flat,opts.verify_flat))
        or opts.halfwidth!=.015 or opts.directions<2 or min(opts.reach_gain,opts.metric_gain)<=0
        or opts.shape_stages<0 or min(opts.material_leaves,opts.material_phases)<2):
        ap.error("Use odd PDE grids, periodic phase grids divisible by four, and the archived .015 collar")
    start=time.perf_counter_ns()
    checkpoint=Checkpoint(opts.checkpoint_file)
    try:
        # Include the edge case that caused the preceding public run to fail.
        edge=periodic(np.array([0., -np.nextafter(0.,1.), TAU, -TAU, np.nextafter(TAU,0.)]))
        if np.any(edge<0.) or np.any(edge>=TAU):
            raise ArithmeticError('Half-open periodic normalization failed')
        checkpoint.save('periodic_regression', dict(wrapped=edge, reference=RECEIPT))
        orb=base.Orbit(base.BASE,-1,4096)
        ctrl=[]
        for n in opts.grids:
            row=analytic_control(n,opts.flat_nodes,opts)
            checkpoint.save('control',row)
            ctrl.append(row)
        if max(t['beta_component_error'] for t in ctrl)>.001:
            raise ArithmeticError("Analytic benchmark harmonic one-form mismatch")
        archived=[]
        for n in opts.grids:
            row=short_hodge(orb,COEFFICIENTS,RADIUS,n,opts.flat_nodes,opts,True)
            checkpoint.save('baseline',row)
            archived.append(row)
        r,x,stages=optimize(orb,RADIUS,COEFFICIENTS.copy(),opts,checkpoint)
        changed=(r!=RADIUS or not np.array_equal(x,COEFFICIENTS))
        after=[]
        for i,n in enumerate(opts.grids):
            row=(short_hodge(orb,x,r,n,opts.flat_nodes,opts,True) if changed else archived[i])
            checkpoint.save('final_grid',dict(shape_changed=changed,grid=row))
            after.append(row)
        final_geometry,_=monitor(orb,x,r,opts,True)
        checkpoint.save('final_geometry',dict(radius=r,coefficients=x,geometry=final_geometry))
        result=dict(options=vars(opts),archived_receipt=RECEIPT,control=ctrl,
                    baseline_radius=RADIUS,baseline=archived,shape_history=stages,
                    final_radius=r,final_coefficients=x,final=after,final_geometry=final_geometry,
                    science_ns=time.perf_counter_ns()-start,
                    status="Finite physical torus Hodge diagnostics; no certificate of an exact Killing field, reach, or shape flex.")
        print(json.dumps(base.convert(result),allow_nan=False,sort_keys=True),flush=True)
    finally:
        checkpoint.close()
        print('HODGE_EXECUTION_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
