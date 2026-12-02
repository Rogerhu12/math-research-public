"""Fit a globally periodic torus through a prescribed open binormal ribbon.

The central curve is the actual closed constant-torsion candidate. The map is
defined on a genuine two-torus even before fitting. Only full-rank, injective
maps qualify as embeddings. All geometry and metric output is finite sampling.
Run in the same directory as torsion_binormal_closed_orbit_scan.py.
"""
import argparse
import hashlib
import json
import os
import time

for name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[name] = os.environ.get('TORUS_BLAS_THREADS', '1')

import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.optimize import least_squares
from scipy.sparse.linalg import LinearOperator
from scipy.spatial import cKDTree
from scipy.special import expit

from torsion_binormal_closed_orbit_scan import branches, frame, lag_witness, periodic_primitive

TAU = 2*np.pi
BASE = (.6808165942691267, -.7732071967795492, .13803098843432962)


def dot(x, y):
    return np.einsum('...i,...i->...', x, y)


def grid(n):
    return TAU*np.arange(n)/n


class Orbit:
    def __init__(self, pars, branch, n):
        roots = branches(*pars)
        self.par = roots[branch]
        t = grid(n)
        _, _, _, speed, velocity = frame(t, self.par)
        self.period_error = TAU*np.mean(velocity, axis=0)
        if np.linalg.norm(self.period_error) > 1.e-9 or np.min(speed) < 1.e-5:
            raise ValueError("Orbit failed closure or regularity preflight")
        self.d = float(np.mean(speed))
        self.length = TAU*self.d
        osc, _ = periodic_primitive(speed[:, None])
        arc = self.d*t + osc[:, 0]-osc[0, 0]
        xy, _ = periodic_primitive(velocity)
        tp = np.r_[t, TAU]
        self.invert = PchipInterpolator(np.r_[arc, self.length], tp)
        self.positions = CubicSpline(tp, np.vstack((xy, xy[0])), bc_type='periodic')
        self.witness = lag_witness(self.data(grid(512))[0])
        self.diameter_limit = float(self.witness['material_chord_lower']/.3)
        self.reach_goal = .1*self.diameter_limit

    def data(self, theta):
        t = self.invert(self.d*np.mod(theta, TAU))
        b, b1, b2, v, velocity = frame(t, self.par)
        return (self.positions(t), velocity/v[:, None], -b1/v[:, None],
                b, dot(velocity, b2)/v**3)


def cutoff(v, halfwidth, radius):
    v0 = np.arcsin(halfwidth/radius)
    v1 = min(.9*np.pi, 3*v0)
    a, b = 1-np.cos(v0), 1-np.cos(v1)
    z = (1-np.cos(v)-a)/(b-a)
    h = np.zeros_like(z)
    dh = np.zeros_like(z)
    h[z >= 1.] = 1.
    inside = (z > 0.) & (z < 1.)
    w = z[inside]
    val = expit(-1/w + 1/(1-w))
    h[inside] = val
    dh[inside] = val*(1-val)*(w**-2+(1-w)**-2)*np.sin(v[inside])/(b-a)
    f = (1-np.cos(v))*h
    fp = np.sin(v)*h+(1-np.cos(v))*dh
    return f, fp


def trig(x, n, sine):
    if sine:
        return np.sin(n*x), n*np.cos(n*x)
    return np.cos(n*x), -n*np.sin(n*x)


def modes(k, m):
    out = []
    for j, (long_parity, joint_sign) in enumerate(((1, -1), (1, 1), (0, -1))):
        for n in range(long_parity, k+1, 2):
            for l in range(m+1):
                for sn in range(2 if n else 1):
                    for sl in range(2 if l else 1):
                        if (-1)**(sn+sl) == joint_sign:
                            out.append((j, n, l, sn, sl))
    return out


class Fields:
    """Values and first derivatives. The derivative columns use fixed length scales."""
    def __init__(self, orbit, theta, v, desc, radius, sign, halfwidth):
        self.shape = (len(theta), len(v))
        nrow = len(theta)*len(v)
        xyz, tangent, normal, binormal, k = orbit.data(theta)
        z, zp = cutoff(v, halfwidth, radius)
        p, pp = radius*np.sin(v), radius*np.cos(v)
        q, qp = sign*radius*z, sign*radius*zp
        self.y = (xyz[:, None, :]+p[None, :, None]*binormal[:, None, :]
                  +q[None, :, None]*normal[:, None, :]).reshape(nrow, 3)
        self.a = (tangent[:, None, :]-p[None, :, None]*normal[:, None, :]
                  +q[None, :, None]*(binormal-k[:, None]*tangent)[:, None, :]).reshape(nrow, 3)
        self.c = ((pp[None, :, None]*binormal[:, None, :]
                   +qp[None, :, None]*normal[:, None, :])/radius).reshape(nrow, 3)
        self.block = []
        for j in range(3):
            ids, mat = [], [[], [], []]
            for i, (component, n, m, sn, sm) in enumerate(desc):
                if component != j:
                    continue
                lon, dlon = trig(theta, n, sn)
                trans, dtrans = trig(v, m, sm)
                ids.append(i)
                wt = z*trans
                mat[0].append(np.outer(lon, wt).ravel())
                mat[1].append(np.outer(dlon, wt/orbit.d).ravel())
                mat[2].append(np.outer(lon, (zp*trans+z*dtrans)/radius).ravel())
            self.block.append((np.array(ids, dtype=int), [np.ascontiguousarray(np.array(u).T)
                                                         for u in mat]))
        self.ncoef = len(desc)

    def apply(self, x, derivative=False):
        out = ([np.zeros_like(self.y) for _ in range(3)] if derivative else
               [q.copy() for q in (self.y, self.a, self.c)])
        x = np.asarray(x).ravel()
        for j, (ids, matrices) in enumerate(self.block):
            for y, mat in zip(out, matrices):
                y[:, j] += mat @ x[ids]
        return out

    def transpose(self, gy, ga, gc):
        out = np.zeros(self.ncoef)
        for j, (ids, mats) in enumerate(self.block):
            out[ids] = sum(mat.T @ h[:, j] for mat, h in zip(mats, (gy, ga, gc)))
        return out


def subtract_mean(q, shape):
    q = q.reshape((*shape, 3))
    return (q-q.mean(axis=0)).reshape(-1, 3)


class Problem:
    def __init__(self, field, orbit, desc, args):
        self.f, self.o, self.opts = field, orbit, args
        ns, nv = field.shape
        self.n = ns*nv
        self.scale = np.array([1., np.sqrt(2.), 1.])/np.sqrt(self.n)
        # Soft all-pair geometry constraints on an independent subgrid.
        si = np.unique(np.linspace(0, ns-1, min(ns, args.geometry_nodes), dtype=int))
        vi = np.unique(np.linspace(0, nv-1, min(nv, args.geometry_nodes), dtype=int))
        ii = (si[:, None]*nv+vi).ravel()
        rows, cols = np.nonzero(~np.eye(len(ii), dtype=bool))
        self.ii, self.jj = ii[rows], ii[cols]
        self.reg = (args.regularization/np.sqrt(len(desc))
                    * np.array([1+n*n+m*m for _, n, m, _, _ in desc]))
        self.geo_weight = args.geometry_weight/np.sqrt(len(rows))
        self.cached = None

    def state(self, x):
        if self.cached is not None and np.array_equal(self.cached[0], x):
            return self.cached[1]
        y, a, c = self.f.apply(x)
        cross = np.cross(a, c)
        area = np.maximum(np.linalg.norm(cross, axis=1), 1.e-12)
        norm = cross/area[:, None]
        raw = np.column_stack((dot(a, a), dot(a, c), dot(c, c)))
        det = raw[:, 0]*raw[:, 2]-raw[:, 1]**2
        ns, nv = self.f.shape
        gauge = (raw[:, 2].reshape(ns, nv).mean(axis=0)-1.)
        sep = y[self.jj]-y[self.ii]
        d2 = dot(sep, sep)
        ds = np.sqrt(np.maximum(d2, 1.e-24))
        zn = dot(norm[self.ii], sep)
        diam, rho = self.o.diameter_limit, self.o.reach_goal
        den = rho**2+d2
        rr = (2*rho*np.abs(zn)-d2)/den
        dd = ds/diam-1.
        gz = (rr > 0.)*2*rho*np.sign(zn)/den
        gd2 = -(rr > 0.).astype(float)*(1+rr)/den
        reach_dx = gz[:, None]*norm[self.ii]+2*gd2[:, None]*sep
        reach_dn = gz[:, None]*sep
        diam_dx = ((dd > 0.)/(diam*ds))[:, None]*sep
        res = np.concatenate(((subtract_mean(raw, self.f.shape)*self.scale).ravel(),
                              self.opts.gauge_weight*gauge/np.sqrt(nv),
                              self.opts.area_weight*np.minimum(det-.25, 0.)/np.sqrt(self.n),
                              self.geo_weight*np.maximum(dd, 0.),
                              self.geo_weight*np.maximum(rr, 0.), self.reg*x))
        state = (res, a, c, norm, area, raw, det, diam_dx, reach_dx, reach_dn)
        self.cached = (np.array(x, copy=True), state)
        return state

    def residual(self, x):
        return self.state(x)[0]

    def jac(self, x):
        res, a, c, norm, area, raw, det, diam_dx, reach_dx, reach_dn = self.state(x)
        ns, nv = self.f.shape
        n, ng = self.n, len(self.ii)
        gw = self.opts.gauge_weight/np.sqrt(nv)
        aw = self.opts.area_weight*(det < .25)/np.sqrt(n)
        det_grad = np.column_stack((raw[:, 2], -2*raw[:, 1], raw[:, 0]))
        ii, jj, geo = self.ii, self.jj, self.geo_weight

        def jvp(v):
            dy, da, dc = self.f.apply(v, derivative=True)
            dr = np.column_stack((2*dot(a, da), dot(da, c)+dot(a, dc), 2*dot(c, dc)))
            dn0 = np.cross(da, c)+np.cross(a, dc)
            dn = (dn0-norm*dot(dn0, norm)[:, None])/area[:, None]
            dsep = dy[jj]-dy[ii]
            return np.concatenate(((subtract_mean(dr, self.f.shape)*self.scale).ravel(),
                                   gw*dr[:, 2].reshape(ns, nv).mean(axis=0),
                                   aw*dot(det_grad, dr), geo*dot(diam_dx, dsep),
                                   geo*(dot(reach_dx, dsep)+dot(reach_dn, dn[ii])),
                                   self.reg*np.asarray(v).ravel()))

        def adj(w):
            v = np.asarray(w).ravel()
            offs = np.cumsum([3*n, nv, n, ng, ng])
            zm, zg, za, zd, zr, zreg = np.split(v, offs)
            h = subtract_mean(zm.reshape(n, 3)*self.scale, self.f.shape)
            h[:, 2] += np.tile(zg*gw/ns, ns)
            h += (za*aw)[:, None]*det_grad
            ga = 2*h[:, :1]*a+h[:, 1:2]*c
            gc = h[:, 1:2]*a+2*h[:, 2:3]*c
            gy = np.zeros_like(a)
            gn = np.zeros_like(a)
            zsep = geo*(zd[:, None]*diam_dx+zr[:, None]*reach_dx)
            np.add.at(gy, jj, zsep)
            np.add.at(gy, ii, -zsep)
            np.add.at(gn, ii, (geo*zr)[:, None]*reach_dn)
            gn = (gn-norm*dot(gn, norm)[:, None])/area[:, None]
            ga += np.cross(c, gn)
            gc += np.cross(gn, a)
            return self.f.transpose(gy, ga, gc)+self.reg*zreg

        return LinearOperator((len(res), self.f.ncoef), matvec=jvp, rmatvec=adj,
                              dtype=np.float64)



def vertex_pairs(y, norm):
    dmax, reach, ids, ir = 0., np.inf, None, None
    for start in range(0, len(y), 32):
        end = min(len(y), start+32)
        ds = y[None]-y[start:end, None]
        d2 = dot(ds, ds)
        loc = np.unravel_index(np.argmax(d2), d2.shape)
        if d2[loc] > dmax:
            dmax, ids = float(d2[loc]), [int(start+loc[0]), int(loc[1])]
        proj = np.abs(np.einsum('ijk,ik->ij', ds, norm[start:end]))
        rad = np.full_like(d2, np.inf)
        np.divide(d2, 2*proj, out=rad, where=(proj > 1.e-14))
        rad[d2 < 1.e-24] = 0.
        rad[np.arange(end-start), np.arange(start, end)] = np.inf
        loc = np.unravel_index(np.argmin(rad), rad.shape)
        if rad[loc] < reach:
            reach, ir = float(rad[loc]), [int(start+loc[0]), int(loc[1])]
    return float(np.sqrt(dmax)), reach, ids, ir


def mesh_contacts(y, ns, nv):
    ids = np.arange(ns*nv).reshape(ns, nv)
    s1, v1 = np.roll(ids, -1, axis=0), np.roll(ids, -1, axis=1)
    diag = np.roll(s1, -1, axis=1)
    tris = np.concatenate((np.stack((ids, s1, diag), axis=-1).reshape(-1, 3),
                           np.stack((ids, diag, v1), axis=-1).reshape(-1, 3)))
    arr = y[tris]
    center = arr.mean(axis=1)
    radii = np.linalg.norm(arr-center[:, None], axis=2).max(axis=1)
    tree = cKDTree(center)
    total, cop_count, hitids, near = 0, 0, [], 0
    # Query in batches so a poorly conditioned map does not allocate an all-pairs array.
    for st in range(0, len(arr), 64):
        cand = tree.query_ball_point(center[st:st+64], radii[st:st+64]+radii.max())
        ij = [(st+i, j) for i, row in enumerate(cand) for j in row if j > st+i]
        if not ij:
            continue
        ij = np.asarray(ij)
        ii, jj = ij[:, 0], ij[:, 1]
        sep = np.linalg.norm(center[ii]-center[jj], axis=1)
        valid = (sep <= radii[ii]+radii[jj]+1.e-10)
        valid &= ~(tris[ii, :, None] == tris[jj, None, :]).any(axis=(1, 2))
        ii, jj = ii[valid], jj[valid]
        if not len(ii):
            continue
        a, b = arr[ii], arr[jj]
        valid = ((a.min(axis=1) <= b.max(axis=1)+1.e-10) &
                 (b.min(axis=1) <= a.max(axis=1)+1.e-10)).all(axis=1)
        a, b, ii, jj = a[valid], b[valid], ii[valid], jj[valid]
        if not len(ii):
            continue
        near += len(ii)
        hit = np.zeros(len(ii), dtype=bool)

        def edge_hits(src, tar):
            e1, e2 = tar[:, 1]-tar[:, 0], tar[:, 2]-tar[:, 0]
            out = np.zeros(len(ii), dtype=bool)
            for i in range(3):
                d = src[:, (i+1) % 3]-src[:, i]
                hv = np.cross(d, e2)
                denom = dot(e1, hv)
                ok = np.abs(denom) > 1.e-13
                inv = np.divide(1., denom, out=np.zeros_like(denom), where=ok)
                tvec = src[:, i]-tar[:, 0]
                u0 = dot(tvec, hv)*inv
                qq = np.cross(tvec, e1)
                v0 = dot(d, qq)*inv
                tt = dot(e2, qq)*inv
                eps = 1.e-9
                out |= (ok & (u0 >= -eps) & (v0 >= -eps) & (u0+v0 <= 1+eps)
                        & (tt >= -eps) & (tt <= 1+eps))
            return out

        hit |= edge_hits(a, b) | edge_hits(b, a)
        na = np.cross(a[:, 1]-a[:, 0], a[:, 2]-a[:, 0])
        nb = np.cross(b[:, 1]-b[:, 0], b[:, 2]-b[:, 0])
        an, bn = np.linalg.norm(na, axis=1), np.linalg.norm(nb, axis=1)
        cp = ((an > 1.e-11) & (bn > 1.e-11) &
              (np.linalg.norm(np.cross(na, nb), axis=1) < 1.e-8*an*bn) &
              (np.abs(dot(na, b[:, 0]-a[:, 0])) < 1.e-9*an))
        if np.any(cp):
            ac, bc, nc = a[cp], b[cp], na[cp]
            overlap = np.ones(len(ac), dtype=bool)
            for tri in (ac, bc):
                for k in range(3):
                    axis = np.cross(nc, tri[:, (k+1) % 3]-tri[:, k])
                    xa = np.einsum('nij,nj->ni', ac, axis)
                    xb = np.einsum('nij,nj->ni', bc, axis)
                    tol = 1.e-9*np.linalg.norm(axis, axis=1)
                    overlap &= ((xa.min(axis=1) <= xb.max(axis=1)+tol) &
                                (xb.min(axis=1) <= xa.max(axis=1)+tol))
            hit[cp] |= overlap
            cop_count += int(np.count_nonzero(overlap))
        total += int(np.count_nonzero(hit))
        hitids += np.column_stack((ii[hit], jj[hit])).tolist()[:max(0, 4-len(hitids))]
    return dict(nonadjacent_triangle_contacts=total, coplanar_contacts=cop_count,
                tested_after_boxes=near, triangle_count=len(tris), example_pairs=hitids)


def relative_eigen_error(target, other):
    e0, f0, g0 = np.moveaxis(target, -1, 0)
    e, f, g = np.moveaxis(other, -1, 0)
    det0 = e0*g0-f0*f0
    if np.min(det0) <= 1.e-12:
        return None
    trace = (e*g0+g*e0-2*f*f0)/det0
    prod = (e*g-f*f)/det0
    disc = np.sqrt(np.maximum(0, trace**2-4*prod))
    return float(np.max(np.maximum(np.abs((trace+disc)/2-1),
                                   np.abs((trace-disc)/2-1))))


def angular_derivative(x):
    n = len(x)
    freq = np.fft.fftfreq(n, 1/n)
    if n % 2 == 0:
        freq[n//2] = 0
    return np.fft.ifft((1j*freq)[:, None, None]*np.fft.fft(x, axis=0), axis=0).real


def report_geometry(orbit, desc, radius, sign, h, x, ns, nv, mesh_size):
    theta = grid(ns)
    v0 = np.arcsin(h/radius)
    extra = np.array([.5, 1., 1.25, 1.5, 1.75, 2., 2.5, 3.])*v0
    v = np.unique(np.round(np.mod(np.r_[grid(nv), extra, -extra], TAU), 12))
    nv1 = len(v)
    fields = Fields(orbit, theta, v, desc, radius, sign, h)
    y, a, c = fields.apply(x)
    n = np.cross(a, c)
    area = np.linalg.norm(n, axis=1)
    n /= np.maximum(1.e-14, area)[:, None]
    raw = np.column_stack((dot(a, a), dot(a, c), dot(c, c))).reshape(ns, nv1, 3)
    fixed_err = relative_eigen_error(raw.mean(axis=0), raw)
    slide = [relative_eigen_error(raw, np.roll(raw, i, axis=0)) for i in range(ns)]
    bad = any(q is None for q in slide)
    ds = orbit.d
    shape = (ns, nv1, 3)
    h11 = dot(n, angular_derivative(a.reshape(shape)).reshape(-1, 3)/ds)
    h12 = dot(n, angular_derivative(c.reshape(shape)).reshape(-1, 3)/ds)
    eps = 2.e-5
    def shifted(delta):
        return Fields(orbit, theta, v+delta, desc, radius, sign, h).apply(x)[2]
    h22 = dot(n, (shifted(eps)-shifted(-eps))/(2*eps*radius))
    e, f, g = raw.reshape(-1, 3).T
    det = e*g-f*f
    tr = (g*h11+e*h22-2*f*h12)/np.maximum(det, 1.e-18)
    gauss = (h11*h22-h12*h12)/np.maximum(det, 1.e-18)
    curv = .5*(np.abs(tr)+np.sqrt(np.maximum(0, tr**2-4*gauss)))
    diam, rpairs, di, ri = vertex_pairs(y, n)
    rcurv = 1/max(float(np.max(curv)), 1.e-18)
    vgap = float(np.max(np.diff(np.r_[v, v[0]+TAU])))
    padded = (diam + ds*np.max(np.linalg.norm(a, axis=1))*TAU/ns
              + radius*np.max(np.linalg.norm(c, axis=1))*vgap)
    loose = orbit.witness['material_chord_lower']
    # Fresh triangulation on a uniform transverse mesh avoids nearly zero-width triangles.
    ms, mv = min(ns, mesh_size), min(nv, mesh_size)
    mesh_y = Fields(orbit, grid(ms), grid(mv), desc, radius, sign, h).apply(x)[0]
    contacts = mesh_contacts(mesh_y, ms, mv)
    dletter = lambda idx: [int(idx//nv1), int(idx % nv1)]
    full_area = float(np.min(area))
    worst = np.unravel_index(np.argmax(curv), (ns, nv1))
    return dict(metric_relative_to_angular_mean=fixed_err,
                metric_worst_longitudinal_slide=None if bad else float(max(slide)),
                metric_witness_slide=slide[int(round(ns*orbit.witness['phase'])) % ns],
                metric_nondimensional_offmean_Linf=float(np.max(np.abs(raw-raw.mean(axis=0)))),
                dimensionless_area_min=full_area, principal_curvature_max=float(np.max(curv)),
                principal_curvature_arg=[float(theta[worst[0]]), float(v[worst[1]])],
                sampled_K_min=float(np.min(gauss)), sampled_K_max=float(np.max(gauss)),
                sampled_D=diam, estimated_D_with_mesh_padding=float(padded),
                D_pair=[dletter(i) for i in di], directed_normal_radius=rpairs,
                normal_pair=None if ri is None else [dletter(i) for i in ri],
                local_radius=rcurv, sampled_reach_ratio=min(rpairs, rcurv)/diam,
                material_over_sampled_D=loose/diam, material_over_padded_D=loose/padded,
                longitudinal_nodes=ns, transverse_nodes=nv1,
                transverse_angles=[float(v0), float(3*v0)], **contacts)


def check_derivative(problem):
    rng = np.random.default_rng(9283)
    x = rng.normal(0., 1.e-4, problem.f.ncoef)
    j = problem.jac(x)
    v = rng.normal(size=j.shape[1])
    v /= np.linalg.norm(v)
    w = rng.normal(size=j.shape[0])
    fwd, rev = j @ v, j.rmatvec(w)
    lval, rval = float(fwd @ w), float(v @ rev)
    eps = 2.e-7
    fd = (problem.residual(x+eps*v)-problem.residual(x-eps*v))/(2*eps)
    adj_err = abs(lval-rval)/max(1., abs(lval), abs(rval))
    finite_err = np.linalg.norm(fwd-fd)/max(1.e-8, np.linalg.norm(fwd))
    if adj_err > 1.e-8 or finite_err > 3.e-4:
        raise ArithmeticError(f"Jacobian self-check failed: adj={adj_err}, FD={finite_err}")
    return dict(dot_product_relative=float(adj_err), centered_FD_relative=float(finite_err))


def convert(v):
    if isinstance(v, dict):
        return {k: convert(x) for k, x in v.items()}
    if isinstance(v, (tuple, list, np.ndarray)):
        return [convert(x) for x in v]
    if isinstance(v, (float, np.floating)):
        return float(v) if np.isfinite(v) else None
    if isinstance(v, np.integer):
        return int(v)
    return v


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--case', type=float, nargs=3, default=BASE)
    ap.add_argument('--branch-index', type=int, default=-1)
    ap.add_argument('--radius', type=float, action='append')
    ap.add_argument('--sign', type=int, choices=(-1, 1), action='append')
    ap.add_argument('--halfwidth', type=float, default=.015)
    ap.add_argument('--theta-nodes', type=int, default=28)
    ap.add_argument('--v-nodes', type=int, default=28)
    ap.add_argument('--theta-modes', type=int, default=5)
    ap.add_argument('--v-modes', type=int, default=4)
    ap.add_argument('--geometry-nodes', type=int, default=8)
    ap.add_argument('--geometry-weight', type=float, default=2.)
    ap.add_argument('--area-weight', type=float, default=.5)
    ap.add_argument('--gauge-weight', type=float, default=.25)
    ap.add_argument('--regularization', type=float, default=.0001)
    ap.add_argument('--max-evaluations', type=int, default=48)
    ap.add_argument('--lsmr-steps', type=int, default=52)
    ap.add_argument('--diagnostic-theta', type=int, default=72)
    ap.add_argument('--diagnostic-v', type=int, default=48)
    ap.add_argument('--mesh-nodes', type=int, default=36)
    ap.add_argument('--orbit-nodes', type=int, default=4096)
    args = ap.parse_args()
    radii, signs = args.radius or [.28], args.sign or [-1, 1]
    if (not all(0 < args.halfwidth < .5*r for r in radii)
            or min(args.theta_modes, args.v_modes) < 1
            or args.theta_nodes < 4*args.theta_modes+2 or args.v_nodes < 4*args.v_modes+2
            or min(args.diagnostic_theta, args.diagnostic_v, args.mesh_nodes, args.geometry_nodes) < 4
            or args.orbit_nodes < 128 or min(args.lsmr_steps, args.max_evaluations) < 1
            or any(x % 4 for x in (args.theta_nodes, args.v_nodes, args.diagnostic_theta))):
        ap.error("Use positive widths, sufficiently resolved modes, and quadrature grids divisible by 4.")
    orbit = Orbit(args.case, args.branch_index, args.orbit_nodes)
    desc = modes(args.theta_modes, args.v_modes)
    results = []
    for radius in radii:
        for sign in signs:
            field = Fields(orbit, grid(args.theta_nodes), grid(args.v_nodes), desc,
                           radius, sign, args.halfwidth)
            problem = Problem(field, orbit, desc, args)
            check = check_derivative(problem)
            x0 = np.zeros(len(desc))
            r0 = problem.residual(x0)
            initial = report_geometry(orbit, desc, radius, sign, args.halfwidth, x0,
                                      args.diagnostic_theta, args.diagnostic_v, args.mesh_nodes)
            start = time.perf_counter_ns()
            fit = least_squares(problem.residual, x0, jac=problem.jac, method='trf',
                                tr_solver='lsmr', tr_options=dict(maxiter=args.lsmr_steps,
                                                                  atol=1.e-8, btol=1.e-8),
                                ftol=1.e-9, xtol=1.e-9, gtol=1.e-9,
                                max_nfev=args.max_evaluations)
            elapsed = time.perf_counter_ns()-start
            fitted = report_geometry(orbit, desc, radius, sign, args.halfwidth, fit.x,
                                     args.diagnostic_theta, args.diagnostic_v, args.mesh_nodes)
            # The open central ribbon follows algebraically from the window.
            # Off-grid probes here check reconstruction and both global torus symmetries.
            probe = np.array([.13, .92, 2.37, 4.81])
            pv = np.array([.03, .29, 2.61, 5.73])
            def values(th, vv):
                return Fields(orbit, th, vv, desc, radius, sign, args.halfwidth).apply(fit.x)[0]
            seed = values(probe, pv)
            rotz, roty = np.array([-1., -1., 1.]), np.array([-1., 1., -1.])
            symmetry = dict(longitudinal_period=float(np.max(np.abs(values(probe+TAU, pv)-seed))),
                            transverse_period=float(np.max(np.abs(values(probe, pv+TAU)-seed))),
                            z_halfturn=float(np.max(np.abs(values(probe+np.pi, pv)-seed*rotz))),
                            y_halfturn=float(np.max(np.abs(values(-probe, -pv)-seed*roty))))
            inner = np.linspace(-.9, .9, 5)*np.arcsin(args.halfwidth/radius)
            axis = orbit.data(probe)
            exact_band = axis[0][:, None, :]+radius*np.sin(inner)[None, :, None]*axis[3][:, None, :]
            symmetry['open_collar_reconstruction'] = float(np.max(np.abs(
                values(probe, inner).reshape(exact_band.shape)-exact_band)))
            results.append(dict(radius=radius, sign=sign, matrix_free_check=check,
                                solver_ns=elapsed, scipy_status=int(fit.status), scipy_message=fit.message,
                                nfev=int(fit.nfev), njev=int(fit.njev), cost_initial=float(.5*dot(r0, r0)),
                                cost_final=float(fit.cost), optimality=float(fit.optimality),
                                initial=initial, fitted=fitted, symmetries=symmetry,
                                coefficients=fit.x.tolist()))
    clean = convert(results)
    data_hash = hashlib.sha256(json.dumps(clean, allow_nan=False, sort_keys=True,
                                          separators=(',', ':')).encode()).hexdigest()
    print(json.dumps(convert(dict(parameters=vars(args), core_parameters=orbit.par,
                                  analytic_closure_residual=orbit.period_error.tolist(),
                                  actual_core_length=orbit.length, true_arclength_witness=orbit.witness,
                                  diameter_target=orbit.diameter_limit, reach_target=orbit.reach_goal,
                                  descriptor_order=desc, cases=clean, cases_sha256=data_hash,
                                  limitations="Finite numerical optimization and validation, no fixed-metric limit or closed embeddedness certificate.")),
                     sort_keys=True, allow_nan=False))


if __name__ == '__main__':
    main()
