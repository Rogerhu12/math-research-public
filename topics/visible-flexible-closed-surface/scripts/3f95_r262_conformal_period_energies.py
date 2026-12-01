"""Estimate marked conformal period energies on a literal closed six-chart family.

The periodic Qp trial potentials and rotated scalar potentials are conforming.
Quadrature and the sparse solve below are numerical. Their results are not a
continuum certificate. Equal normalized scalar area does not imply equality
of these two harmonic period energies.
"""
import argparse
import hashlib
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

J = np.array([[0., -1.], [1., 0.]])


def read_module(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def shape(order, t):
    nodes = np.linspace(0., 1., order + 1)
    polys = []
    for k, node in enumerate(nodes):
        others = np.delete(nodes, k)
        polys.append(Polynomial.fromroots(others) / np.prod(node - others))
    return np.array([p(t) for p in polys]), np.array([p.deriv()(t) for p in polys])


class Rule:
    def __init__(self, nr, nu, order, nquad):
        if min(nr, nu) < 2 or not 1 <= order <= 4 or nquad < order + 1:
            raise ValueError('invalid periodic grid or quadrature')
        self.nr, self.nu, self.p = nr, nu, order
        self.size = 6 * nr * nu * order ** 2
        abscissas, weights = leggauss(nquad)
        offsets = np.arange(order + 1)
        self.ids = []
        for j in range(6):
            ix = ((j * nr + np.arange(nr)[:, None]) * order + offsets[None, :]) % (6 * nr * order)
            iy = (np.arange(nu)[:, None] * order + offsets) % (nu * order)
            self.ids.append((ix[:, None, :, None] * (nu * order) + iy[None, :, None, :]).reshape(nr * nu, -1))
        self.terms = []
        for a, wa in zip((1 + abscissas) / 2, weights / 2):
            x = (np.arange(nr) + a) / nr
            v, dv = shape(order, a)
            for b, wb in zip((1 + abscissas) / 2, weights / 2):
                u = (2 * np.pi / nu) * (np.arange(nu) + b)
                t, dt = shape(order, b)
                grad = np.column_stack(((6*nr*np.outer(dv, t)).ravel(), (nu*np.outer(v, dt)).ravel()))
                self.terms.append((x, u, wa * wb / (6*nr*nu), grad))


def form(f, j, x, u, h, shift):
    # q=(j+x)/6 and a=u/(2*pi) both have period one. One-sided radial
    # gradients of a continuous finite element function are allowed at seams.
    six = f.six(j, x, (u + shift) % (2*np.pi), h)
    v, w = 6 * six[1], 2*np.pi * six[2]
    area = np.linalg.norm(np.cross(v, w), axis=-1)
    if not np.all(area > 0):
        raise ArithmeticError('nonpositive sampled area')
    def gram(a, b):
        return (np.sum(a*b, axis=-1)/area).ravel()
    a, b, c = gram(w,w), -gram(v,w), gram(v,v)
    return np.stack((a,b,b,c), axis=-1).reshape(-1,2,2)


def solve(f, h, shift, rule):
    size = rule.size
    rr, cc, data = [], [], []
    rhs = np.zeros((size, 2))
    for j, ix in enumerate(rule.ids):
        k = np.zeros((len(ix), ix.shape[1], ix.shape[1]))
        for x,u,wt,g in rule.terms:
            a = form(f,j,x,u,h,shift)
            ga = np.einsum('id,edk->eik',g,a)
            k += wt * (ga @ g.T)
            np.add.at(rhs, ix.ravel(), (-wt*ga).reshape(-1,2))
        rr.append(np.broadcast_to(ix[:,:,None],k.shape).ravel())
        cc.append(np.broadcast_to(ix[:,None,:],k.shape).ravel())
        data.append(k.ravel())
    system = coo_matrix((np.concatenate(data),(np.concatenate(rr),np.concatenate(cc))),
                        shape=(size,size)).tocsc()
    # Remove the single constant mode, with the same gauge for both periods.
    z = np.zeros((size,2))
    z[1:] = splu(system[1:,1:].tocsc()).solve(rhs[1:])
    residual = np.max(np.abs(system@z-rhs))
    return z,float(residual)


def trial(z, ix, g):
    return np.eye(2)[None,:,:] + np.einsum('ia,eik->eak',g,z[ix])


def energy(f,h,shift,rule,z):
    total = np.zeros((2,2))
    for j,ix in enumerate(rule.ids):
        for x,u,wt,g in rule.terms:
            e = trial(z,ix,g)
            total += wt*np.sum(np.swapaxes(e,1,2)@form(f,j,x,u,h,shift)@e,axis=0)
    return (total + total.T)/2


def correlate(f,rule,times,shifts,zs,xi,h_destination,swap):
    old,new = (1,0) if swap else (0,1)
    eta = J @ h_destination @ xi
    gain = penalty = en0 = 0.
    for j,ix in enumerate(rule.ids):
        for x,u,wt,g in rule.terms:
            e = trial(zs[old],ix,g) @ xi
            flux = (trial(zs[new],ix,g) @ eta) @ J
            a = form(f,j,x,u,times[old],shifts[old])
            b = form(f,j,x,u,times[new],shifts[new])
            term = lambda p,A,q: np.einsum('ei,eij,ej->e',p,A,q)
            defect = flux - np.einsum('eij,ej->ei',b,e)
            gain += wt * np.sum(term(e,b-a,e))
            penalty += wt * np.sum(term(defect,J.T@b@J,defect))
            en0 += wt * np.sum(term(e,a,e))
    ratio = 1 + (gain-penalty)/en0
    return dict(period=xi.tolist(),coenergy_change=gain,flux_defect=penalty,reference_trial=en0,
        ratio_model=ratio,epsilon_model=max(0.,(ratio**2-1)/(ratio**2+1)))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--factory', type=Path, required=True)
    p.add_argument('--inputs', nargs='*', default=[], type=Path)
    p.add_argument('--phases', nargs=2, type=float, default=(0.,np.pi/3))
    p.add_argument('--shift-rate', type=float, default=0.)
    p.add_argument('--radial', type=int, default=6)
    p.add_argument('--angles', type=int, default=16)
    p.add_argument('--degree', type=int, default=3)
    p.add_argument('--quadrature', type=int)
    p.add_argument('--observer-quadrature', type=int)
    p.add_argument('--save-potentials', type=Path)
    q = p.parse_args()
    # The complete factory imports its streamed-grid module, which reads
    # --out during import even when this observer constructs no training grid.
    original_argv = sys.argv
    with tempfile.TemporaryDirectory(prefix='period-observer-') as tmp:
        sys.argv = [*original_argv, '--out', tmp]
        try:
            f = read_module(q.factory).load_family(*q.inputs)
        finally:
            sys.argv = original_argv
    times = q.phases
    shifts = [q.shift_rate*h for h in times]
    run = Rule(q.radial,q.angles,q.degree,q.quadrature or q.degree+2)
    observe = Rule(q.radial,q.angles,q.degree,q.observer_quadrature or q.degree+4)
    two = [solve(f,h,s,run) for h,s in zip(times,shifts)]
    zs = [v[0] for v in two]
    H = [energy(f,h,s,observe,z) for h,s,z in zip(times,shifts,zs)]
    models = []
    for old,new in [(0,1),(1,0)]:
        values,vec = eigh(H[new],H[old])
        xi = vec[:,-1]
        models.append(correlate(f,observe,times,shifts,zs,xi,H[new],old==1))
    hash_array = lambda x: hashlib.sha256(np.ascontiguousarray(x,dtype='<f8').tobytes()).hexdigest()
    print(json.dumps(dict(stage='finite conformal-period energies',physical=f.physical,
         factory_source=hashlib.sha256(q.factory.read_bytes()).hexdigest(),phases=list(times),
         shift_rate=q.shift_rate,radial=q.radial,angles=q.angles,degree=q.degree,
         training_order=q.quadrature or q.degree+2,observer_order=q.observer_quadrature or q.degree+4,
         potential_sha=[hash_array(z) for z in zs],sparse_residual=[v[1] for v in two],
         observed_trial_matrices=[h.tolist() for h in H],
         observed_determinants=[float(np.linalg.det(h)) for h in H],observed_directional_tests=models,
         continuous_enclosure=False,unknowns_per_period=run.size-1),allow_nan=False),flush=True)
    if q.save_potentials:
        np.savez_compressed(q.save_potentials, **dict(z0=zs[0],z1=zs[1],phases=times,physical=f.physical,
                            radial=q.radial,angles=q.angles,degree=q.degree,shift_rate=q.shift_rate))


if __name__=='__main__':main()
