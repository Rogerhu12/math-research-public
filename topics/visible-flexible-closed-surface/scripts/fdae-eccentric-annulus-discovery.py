"""Discover an intrinsic rotational annulus with fixed eccentric planar collars.

The radial metric is free during discovery. No output is a fixed-metric
convergence claim or a certificate for a closed surface.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import least_squares
from scipy.spatial.distance import pdist


def emit(event, **data):
    print(json.dumps(dict(event=event, **data), allow_nan=False), flush=True)


def step(t, order):
    q = np.clip(t, 0., 1.)
    if order == 0:
        return q**3*(10-15*q+6*q*q)
    inside = (t > 0) & (t < 1)
    if order == 1:
        return inside*(30*q*q*(1-q)**2)
    return inside*(60*q*(1-q)*(1-2*q))


class Family:
    def __init__(self, options):
        self.o = options
        a = options.collar
        knots = np.r_[np.repeat(a, 5), np.linspace(a, 1-a, options.spans+1),
                      np.repeat(1-a, 5)]
        full = np.eye(len(knots)-6)
        self.spline = BSpline(knots, full[:, 3:-3], 5, extrapolate=False)
        self.nr = full.shape[0]-6
        self.channels = [(dim, k) for dim in (0, 1, 2)
                         for k in range(options.degree+1)
                         if not (dim == 1 and k == 0)]
        self.nc = len(self.channels)

    def radial(self, v, derivative):
        values = np.nan_to_num(self.spline(v, derivative))
        values[(v < self.o.collar) | (v > 1-self.o.collar)] = 0.
        return values

    def angular(self, u, derivative):
        out = np.zeros((len(u), self.nc, 3))
        for i, (dim, k) in enumerate(self.channels):
            shift = -np.pi/2 if dim == 1 else 0.
            out[:, i, dim] = k**derivative*np.cos(k*u+shift+derivative*np.pi/2)
        return out

    def base(self, v, u, dv, du):
        o = self.o
        q = (v-o.collar)/(1-2*o.collar)
        S = step(q, dv)/(1-2*o.collar)**dv
        R = (o.inner+(o.outer-o.inner)*v if dv == 0 else
             np.full_like(v, o.outer-o.inner) if dv == 1 else np.zeros_like(v))
        x = np.zeros((len(v), len(u), 3))
        x[:, :, 0] = R[:, None]*np.cos(u+du*np.pi/2)
        x[:, :, 1] = R[:, None]*np.sin(u+du*np.pi/2)
        if du == 0:
            x[:, :, 0] += o.offset*S[:, None]
            x[:, :, 2] += o.height*((1-S) if dv == 0 else -S)[:, None]
        return x

    def jet(self, c, v, u, dv, du):
        return self.base(v, u, dv, du)+np.einsum(
            'rk,ukd->rud', self.radial(v, dv)@c, self.angular(u, du), optimize=True)


class Objective:
    def __init__(self, family, v, u, output):
        self.f, self.v, self.u, self.output = family, v, u, output
        self.r0, self.r1 = family.radial(v, 0), family.radial(v, 1)
        self.a0, self.a1 = family.angular(u, 0), family.angular(u, 1)
        self.v0, self.u0 = family.base(v, u, 1, 0), family.base(v, u, 0, 1)
        self.bv = np.einsum('ri,ujd->rudij', self.r1, self.a0).reshape(
            len(v), len(u), 3, -1)
        self.bu = np.einsum('ri,ujd->rudij', self.r0, self.a1).reshape(
            len(v), len(u), 3, -1)
        self.geometry = family.o.curvature_weight > 0
        if self.geometry:
            self.r2, self.a2 = family.radial(v, 2), family.angular(u, 2)
            self.second_base = [family.base(v, u, x, y) for x,y in [(2,0),(1,1),(0,2)]]
            self.second_jac = [np.einsum('ri,ujd->rudij', rad, ang).reshape(
                len(v), len(u), 3, -1) for rad,ang in
                [(self.r2,self.a0),(self.r1,self.a1),(self.r0,self.a2)]]
            # Fixed material ray directions, whitened only by the initial
            # radial mean. Their derivatives therefore vanish in this solve.
            e0 = np.mean(np.sum(self.v0**2,axis=-1),axis=1)
            g0 = np.mean(np.sum(self.u0**2,axis=-1),axis=1)
            phi = np.pi*np.arange(family.o.curvature_rays)/family.o.curvature_rays
            self.ray_a = (np.cos(phi)[None,:]/np.sqrt(e0)[:,None])**2
            self.ray_b = np.cos(phi)[None,:]*np.sin(phi)[None,:]/np.sqrt(e0*g0)[:,None]
            self.ray_c = (np.sin(phi)[None,:]/np.sqrt(g0)[:,None])**2
        self.calls, self.best, self.last = 0, float('inf'), None

    def evaluate(self, coeff, need_jac=False):
        c = coeff.reshape(self.f.nr, self.f.nc)
        V = self.v0+np.einsum('rk,ukd->rud', self.r1@c, self.a0, optimize=True)
        U = self.u0+np.einsum('rk,ukd->rud', self.r0@c, self.a1, optimize=True)
        E, F, G = (np.sum(V*V, axis=-1), np.sum(V*U, axis=-1), np.sum(U*U, axis=-1))
        eb, gb = E.mean(axis=1, keepdims=True), G.mean(axis=1, keepdims=True)
        root = np.sqrt(eb*gb)
        res = np.stack((E/eb-1, np.sqrt(2)*F/root, G/gb-1), axis=-1)
        parts = [res.ravel()]
        if self.geometry:
            Q = [base+np.einsum('rk,ukd->rud', rad@c, ang, optimize=True)
                 for base,rad,ang in zip(self.second_base,
                    [self.r2,self.r1,self.r0], [self.a0,self.a1,self.a2])]
            cross = np.cross(V,U); area = np.linalg.norm(cross,axis=-1)
            normal = cross/area[:,:,None]
            ii = [np.sum(normal*q,axis=-1) for q in Q]
            ra,rb,rc = [x[:,None,:] for x in [self.ray_a,self.ray_b,self.ray_c]]
            numerator = ii[0][:,:,None]*ra+2*ii[1][:,:,None]*rb+ii[2][:,:,None]*rc
            denominator = E[:,:,None]*ra+2*F[:,:,None]*rb+G[:,:,None]*rc
            k = numerator/denominator
            over = np.maximum(np.abs(k)-self.f.o.curvature_limit,0.)
            parts.append((self.f.o.curvature_weight*over).ravel())
        if self.f.o.speed_weight > 0:
            speed = np.sqrt(eb[:,0])
            speed_over = np.maximum(speed-self.f.o.speed_limit,0.)
            parts.append(self.f.o.speed_weight*speed_over)
        if not need_jac:
            self.calls += 1
            cost = float(sum(np.sum(x*x) for x in parts)/res.size)
            if cost < self.best:
                self.best = cost
                self.last = c.copy()
                tmp = self.output/'best.tmp.npz'
                np.savez(tmp, c=c, options=json.dumps(vars(self.f.o), default=str))
                os.replace(tmp, self.output/'best.npz')
                if self.calls == 1 or self.calls % 10 == 0:
                    emit('iterate', calls=self.calls, mean_square=cost,
                         spectral_peak=float(np.max((np.abs(E/eb+G/gb-2)+
                             np.hypot(E/eb-G/gb, 2*F/root))/2)))
            return np.concatenate(parts)
        dE = 2*np.einsum('rud,rudn->run', V, self.bv)
        dF = np.einsum('rud,rudn->run', U, self.bv)+np.einsum('rud,rudn->run', V, self.bu)
        dG = 2*np.einsum('rud,rudn->run', U, self.bu)
        de, dg = dE.mean(axis=1, keepdims=True), dG.mean(axis=1, keepdims=True)
        jE = (dE-(E/eb)[:, :, None]*de)/eb[:, :, None]
        jF = np.sqrt(2)*(dF-F[:, :, None]*(de/eb[:, :, None]+dg/gb[:, :, None])/2)/root[:, :, None]
        jG = (dG-(G/gb)[:, :, None]*dg)/gb[:, :, None]
        jac_parts = [np.stack((jE, jF, jG), axis=2).reshape(res.size, coeff.size)]
        if self.geometry:
            dcross = np.cross(np.moveaxis(self.bv,-1,-2),U[:,:,None,:])+np.cross(
                V[:,:,None,:],np.moveaxis(self.bu,-1,-2))
            dcross = np.moveaxis(dcross,-2,-1)
            dn = (dcross-normal[:,:,:,None]*np.einsum('rud,rudn->run',normal,dcross)[:,:,None,:])/area[:,:,None,None]
            dii = [np.einsum('rudn,rud->run',dn,q)+np.einsum('rud,rudn->run',normal,jq)
                   for q,jq in zip(Q,self.second_jac)]
            dnum = (dii[0][:,:,None,:]*ra[:,:,:,None]+2*dii[1][:,:,None,:]*rb[:,:,:,None]+
                    dii[2][:,:,None,:]*rc[:,:,:,None])
            dden = (dE[:,:,None,:]*ra[:,:,:,None]+2*dF[:,:,None,:]*rb[:,:,:,None]+
                    dG[:,:,None,:]*rc[:,:,:,None])
            dk = (dnum-k[:,:,:,None]*dden)/denominator[:,:,:,None]
            jk = self.f.o.curvature_weight*(np.sign(k)*(over>0))[:,:,:,None]*dk
            jac_parts.append(jk.reshape(-1,coeff.size))
        if self.f.o.speed_weight > 0:
            jac_parts.append(self.f.o.speed_weight*(speed_over>0)[:,None]*de[:,0,:]/(2*speed[:,None]))
        return np.concatenate(jac_parts,axis=0)


def observe(family, c, nv, nu):
    v = (np.arange(nv)+.417)/nv
    u = 2*np.pi*(np.arange(nu)+.319)/nu
    X, V, U, VV, VU, UU = [family.jet(c, v, u, a, b)
                            for a, b in [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]]
    E, F, G = (np.sum(V*V, axis=-1), np.sum(V*U, axis=-1), np.sum(U*U, axis=-1))
    eb, gb = E.mean(axis=1, keepdims=True), G.mean(axis=1, keepdims=True)
    peak = (np.abs(E/eb+G/gb-2)+np.hypot(E/eb-G/gb, 2*F/np.sqrt(eb*gb)))/2
    normal = np.cross(V, U)
    area = np.linalg.norm(normal, axis=-1)
    normal /= area[:, :, None]
    e, f, g = [np.sum(normal*Q, axis=-1) for Q in (VV, VU, UU)]
    det = E*G-F*F
    trace = (e*G+g*E-2*f*F)/det
    kd = (e*g-f*f)/det
    curvature = (np.abs(trace)+np.sqrt(np.maximum(0., trace*trace-4*kd)))/2
    cloud = X.reshape(-1, 3)[::max(1, X.size//3//1800)]
    return dict(radial=nv, angular=nu, peak=float(peak.max()),
                max_abs_curvature=float(curvature.max()), min_area=float(area.min()),
                sampled_diameter_lower=float(pdist(cloud).max()),
                mean_E_range=[float(eb.min()), float(eb.max())],
                mean_G_range=[float(gb.min()), float(gb.max())])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--spans', type=int, default=10)
    p.add_argument('--degree', type=int, default=5)
    p.add_argument('--radial', type=int, default=36)
    p.add_argument('--angular', type=int, default=40)
    p.add_argument('--evaluations', type=int, default=80)
    p.add_argument('--inner', type=float, default=.65)
    p.add_argument('--outer', type=float, default=1.2)
    p.add_argument('--offset', type=float, default=.2)
    p.add_argument('--height', type=float, default=.3)
    p.add_argument('--collar', type=float, default=.08)
    p.add_argument('--bound', type=float, default=.5)
    p.add_argument('--curvature-weight', type=float, default=0.)
    p.add_argument('--curvature-limit', type=float, default=2.9)
    p.add_argument('--curvature-rays', type=int, default=8)
    p.add_argument('--speed-weight', type=float, default=0.)
    p.add_argument('--speed-limit', type=float, default=2.)
    p.add_argument('--warm', type=Path)
    o = p.parse_args()
    o.out.mkdir(parents=True, exist_ok=True)
    f = Family(o)
    c = np.zeros((f.nr, f.nc))
    if o.warm:
        c = np.load(o.warm)['c']
        if c.shape != (f.nr, f.nc):
            raise ValueError('warm space differs')
    v = (np.arange(o.radial)+.5)/o.radial
    u = 2*np.pi*np.arange(o.angular)/o.angular
    obj = Objective(f, v, u, o.out)
    rng = np.random.default_rng(20261202)
    z = rng.standard_normal(c.size); z /= np.linalg.norm(z)
    h = 2e-7
    delta = (obj.evaluate(c.ravel()+h*z)-obj.evaluate(c.ravel()-h*z))/(2*h)
    analytic = obj.evaluate(c.ravel(), True)@z
    err = float(np.linalg.norm(delta-analytic)/np.linalg.norm(analytic))
    if err > 2e-7:
        raise ArithmeticError(('actual full mean-metric Jacobian', err))
    emit('start', unknowns=c.size, jacobian_relative_difference=err,
         options={k:str(v) if isinstance(v, Path) else v for k,v in vars(o).items()},
         observed=observe(f, c, 101, 111))
    r = least_squares(obj.evaluate, c.ravel(), jac=lambda q:obj.evaluate(q, True),
                      bounds=(-o.bound, o.bound), max_nfev=o.evaluations,
                      ftol=1e-12, xtol=1e-12, gtol=2e-11, x_scale='jac')
    c = r.x.reshape(c.shape)
    output = o.out/'field.npz'
    np.savez(output, c=c, options=json.dumps(vars(o), default=str))
    emit('terminal', message=r.message, nfev=r.nfev, njev=r.njev,
         coefficient_sha256=hashlib.sha256(c.tobytes()).hexdigest(),
         archive_sha256=hashlib.sha256(output.read_bytes()).hexdigest(),
         observations=[observe(f, c, nv, nu) for nv,nu in [(101,111),(173,157)]])


if __name__ == '__main__':
    main()
