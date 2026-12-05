"""Close the full material latitude and fit a single translating center at each radial station."""
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import brentq

import r939_reconstruct_the_scalar_radius_at_every_material_point_about_three_distinct_spatial_centers_on_the_full_meridian_spindle as ray

bd = ray.bd
belt = ray.belt
md = ray.md
mer = md.mer
patch = ray.patch


class SavedWorld:
    def __init__(self, cfg):
        self.cfg = cfg
        self.world = belt.World(cfg)
        with np.load('bands/fitted-whole-latitude-poses.npz') as z:
            self.poses = (z['t'], z['R'], z['b'])
        with np.load('newradius/three-center-radial-controls.npz') as z:
            self.radii = (z['times'], z['knots'], z['c'])
        with np.load('newradius/joint-physical-radius-and-patch-weights.npz') as z:
            self.weights = z['x']

    def from_meridian(self, t, s, u, y, H):
        frame = belt.frame(self.world, self.cfg, self.poses, t, s, u, y, H, None, None)
        return ray.extend(frame, self.radii, self.cfg).change(self.weights)

    def from_radial_cache(self, z):
        s, u = np.meshgrid(z['s'], z['u'], indexing='ij')
        shape = s.shape
        s, u = s.ravel(), u.ravel()
        H = z['target'].reshape(-1, 2, 2)
        y = z['actual_jets'].reshape(6, -1, 3)
        t = float(z['t'])
        blocks = []
        for idx in np.array_split(np.arange(len(s)), int(np.ceil(len(s)/500))):
            ym = self.world.update(t, s[idx], u[idx], y[:, idx], H[idx], None, None)
            blocks.append(self.from_meridian(t, s[idx], u[idx], ym, H[idx]))
        return np.concatenate(blocks, axis=1).reshape(6, *shape, 3)


def center_on_sphere(P, U, H):
    """Use the true mean radial equation and every angular shear and mean-free radial equation."""
    pm = P.mean(axis=0)
    radial = H[:, 0, 0] - (P*P).sum(axis=1)
    sh = np.sqrt(np.maximum(H[:, 0, 0]*H[:, 1, 1], 1e-12))
    g = np.maximum(H[:, 0, 0], .02)
    M = np.vstack((U/sh[:, None], 2*(P-pm)/g[:, None], .015*np.eye(3)))
    b = np.r_[(H[:, 0, 1]-(P*U).sum(axis=1))/sh, (radial-radial.mean())/g, np.zeros(3)]
    R2 = float(radial.mean()+pm@pm)
    if R2 <= 1e-14:
        return -pm, R2, 'zero_or_infeasible_radius'
    R = np.sqrt(R2)
    vals, axes = np.linalg.eigh(M.T@M)
    # x=d+pm. Diagonalize the constrained least-squares problem in x.
    vals -= vals[0]
    rhs = axes.T @ (M.T@(b+M@pm))
    scale = max(1., float(vals[-1]), float(np.linalg.norm(rhs)/R))
    lowest = vals < 1e-13*scale
    best = np.zeros(3)
    best[~lowest] = rhs[~lowest]/vals[~lowest]
    if np.linalg.norm(rhs[lowest]) < 1e-14*scale*R and np.linalg.norm(best) <= R:
        sub = (axes.T@pm)[lowest]
        if np.linalg.norm(sub) < 1e-14:
            sub = np.zeros(np.count_nonzero(lowest))
            sub[0] = 1.
        best[lowest] = sub/np.linalg.norm(sub)*np.sqrt(max(0., R2-best@best))
        status = 'minimum_eigenspace'
    else:
        def residual(lam):
            return np.linalg.norm(rhs/(vals+lam))-R
        lo = max(np.linalg.norm(rhs[lowest])/(2*R), np.finfo(float).tiny)
        if residual(lo) <= 0:
            lo = np.finfo(float).tiny
        hi = max(1., 2*np.linalg.norm(rhs)/R)
        lam = brentq(residual, lo, hi, xtol=1e-15, rtol=1e-14)
        best = rhs/(vals+lam)
        status = 'secular'
    return axes@best-pm, R2, status


def closed_mode(P, U, H, strength_list, mixed):
    nr, na = P.shape[:2]
    answer = np.zeros_like(P)
    levels = np.zeros(nr)
    residuals = np.zeros(nr)
    for group in np.array_split(np.arange(nr), int(np.ceil(nr/5))):
        fields = (P[group].swapaxes(0, 1), U[group].swapaxes(0, 1),
                  H[group, :, ::-1, ::-1].swapaxes(0, 1))
        for strength in strength_list:
            delta, detail = mer.endpoint(*fields, np.full(na, 2*np.pi/na), np.ones(na), strength, mixed)
            if delta is not None:
                answer[group] = delta.swapaxes(0, 1)
                levels[group] = strength
                residuals[group] = detail['residual']
                break
    return answer, levels, residuals


def radial_matrices(ss, end, cells):
    edges = np.linspace(-end, end, cells+1)
    knots = np.r_[[edges[0]]*4, edges, [edges[-1]]*4]
    n = len(knots)-5
    spl = BSpline(knots, np.eye(n), 4)
    return knots, [spl.derivative(j)(ss)[:, 3:-3] for j in range(3)]


def fit(world, cfg, out, report, save):
    ts = cfg['meridian']['meridian_times']
    controls = []
    for it, t in enumerate(ts):
        with np.load(f'meridian/actual-radial-input-{it:02d}.npz') as z:
            if abs(float(z['t'])-t)>1e-12:
                raise ValueError('mismatched time in the radial cache')
            whole = world.from_radial_cache(z)
            s, u, H = z['s'], z['u'], z['target']
        np.savez_compressed(out/f'actual-closed-ring-input-{it:02d}.npz', t=t, s=s, u=u, Y=whole, H=H)
        ids = np.flatnonzero(abs(s)<cfg['ring_end'])
        ss = s[ids]
        y = whole[:,ids]
        H = H[ids]
        if np.max(abs(u-np.arange(len(u))*2*np.pi/len(u)))>1e-12:
            raise ValueError('original hard material angles must form the zero-based uniform grid')
        knots, (B, Bs, Bss) = radial_matrices(ss, cfg['ring_end'], cfg['ring_cells'])
        nb = B.shape[1]
        k = np.arange(cfg['max_mode']+1)
        phase = np.exp(1j*u[:,None]*k)
        multi = np.r_[1.,np.full(len(k)-1, 2.)]
        w = np.sqrt(np.gradient(ss))
        W = w[:,None]
        gram = (W*B).T@(W*B)+cfg['rough']**4*(W*Bss).T@(W*Bss)+1e-7*np.eye(nb)
        cen_gram = (W*Bs).T@(W*Bs)+cfg['center_rough']**2*(W*Bss).T@(W*Bss)+.003*(W*B).T@(W*B)
        center_matrix = np.linalg.solve(cen_gram, (W*Bs).T*w)
        this = []
        rows = []
        for mixed in (False, True):
            if t==.5:
                delta = np.zeros_like(y[2]); strengths = np.ones(len(ss)); root_errors = np.zeros(len(ss))
            else:
                delta, strengths, root_errors = closed_mode(y[2], y[1], H, cfg['continuation'], mixed)
            delta_hat = (np.fft.rfft(delta, axis=1)/len(u))[:,:len(k)]
            primitive = np.zeros_like(delta_hat)
            primitive[:,1:] = delta_hat[:,1:]/(1j*k[None,1:,None])
            # Regularize the retained upper angular modes before the same clamped radial fit for all coordinates.
            primitive /= (1+(k/cfg['angular_rolloff'])**4)[None,:,None]
            co = np.linalg.solve(gram, (W*B).T@(W*primitive.reshape(len(ss),-1))).reshape(nb,len(k),3)
            angular = np.einsum('rb,bkc,uk->ruc', B, co, phase*(multi*1j*k)).real
            radial = np.einsum('rb,bkc,uk->ruc', Bs, co, phase*multi).real
            P = y[1]+radial
            U = y[2]+angular
            d = np.zeros((len(ss),3));R2 = np.zeros(len(ss));stats = []
            for i in range(len(ss)):
                if t!=.5:
                    d[i], R2[i], q = center_on_sphere(P[i], U[i], H[i])
                    stats.append(q)
            ct = center_matrix@d
            cfull = co.copy();cfull[:,0] += ct
            this.extend((co, cfull))
            fitted = Bs@ct
            rows.append(dict(mixed=mixed, stations=len(ss), min_strength=float(strengths.min()),
                        unavailable=int(np.sum(strengths==0)), closed=float(root_errors.max()),
                        dc_error=float(np.linalg.norm(delta_hat[:,0],axis=1).max()),
                        mean_radial_sphere_infeasible=stats.count('zero_or_infeasible_radius'),
                        max_center_rate=float(np.linalg.norm(d,axis=1).max()),
                        center_clamp_rms=float(np.sqrt(np.mean((fitted-d)**2)))))
        controls.append(this)
        np.savez_compressed(out/'closed-latitudes-and-centers.npz', times=np.asarray(ts[:it+1]),
                            knots=knots, coeff=np.asarray(controls))
        report['fits'].append(dict(t=t,modes=rows));save()
    return np.asarray(ts), knots, np.asarray(controls)


def spatial_jets(t, s, u, model):
    ts, knots, control = model
    C = mer.at_time(t, ts, control)
    nr, nk = C.shape[1:3]
    spl = BSpline(knots, np.eye(nr+6), 4)
    k = np.arange(nk)
    E = np.exp(1j*u[:,None]*k) * np.r_[1.,np.full(nk-1,2.)]
    pos = np.clip(np.searchsorted(knots, s, side='right')-5, 0, nr+1)
    idx = pos[:,None]+np.arange(5)
    full = np.pad(C, ((0,0),(3,3),(0,0),(0,0)))
    cc = full[:,idx]
    R = [np.take_along_axis(spl.derivative(j)(s),idx,axis=1) for j in range(3)]
    return np.stack([np.einsum('pr,mprkc,pk->mpc',R[a],cc,E*(1j*k)**b,optimize=True).real
            for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)


def guarded(t, y, d, cfg):
    # The initial convex diameter gate uses both actual endpoints of this displacement.
    v = np.zeros((6,len(y[0])));v[0]=1.
    rate = patch.smooth(min(1.,t/.30))
    if rate<1:
        center = np.array([2433437,-159725,-75724])/1048576.
        src=y.copy();src[0]-=center
        dst=src+d
        prod=patch.pose.product(patch.taper(patch.square(src),cfg['ball_flat']**2,cfg['ball_stop']**2),
                                patch.taper(patch.square(dst),cfg['ball_flat']**2,cfg['ball_stop']**2))
        v=(1-rate)*prod;v[0]+=rate
    return patch.vector_product(v,d)
