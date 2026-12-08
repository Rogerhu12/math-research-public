"""Full physical normal derivative at fixed coordinates of the interpolating harmonic chart."""
import numpy as np
from scipy.ndimage import spline_filter
from density_jac import solves
from normal_density import PARS


def tangent_variations(samples, ids, normals, L, raw, dL):
    value = np.stack([
        samples.basis.b[j][:, ids].toarray()[:, :, None] * normals[ids]
        for j in (1, 2)
    ], axis=1)
    return value @ L.T + np.einsum('aji,hki->ajhk', raw, dL[ids])


def columns(sample, chunk=8):
    st, o, sh = sample.phase, sample.o, sample.phase.sh
    J = np.empty((len(sample.x), PARS+2))
    J[:, -2:] = -sample.gradz
    base = st.ig.field(sample.h)[:, 1:3]
    T = o.T.reshape(-1, 2, 3)
    for k in range(0, PARS, chunk):
        ids = np.arange(k, min(PARS, k+chunk))
        dT = tangent_variations(st.ig, ids, st.n, sample.L, base, sample.dL)
        dG = np.einsum('aihq,ajq->aijh', dT, T) + np.einsum('aiq,ajhq->aijh', T, dT)
        dG = dG.reshape(*sh, 2, 2, len(ids))
        dl = .5*np.einsum('abij,abijh->abh', o.inverse, dG)
        dC = o.C[..., None]*dl[:, :, None, None, :] - o.density[:, :, None, None, None]*np.einsum(
            'abij,abjkh,abkl->abilh', o.inverse, dG, o.inverse)
        Cgrad = np.einsum('abijh,abjk->abikh', dC, o.D).reshape(*sh, 2, 2*len(ids))
        rhs = np.fft.ifft2(
            o.k[:, None, None]*np.fft.fft2(Cgrad[:, :, 0], axes=(0, 1)) +
            o.l[None, :, None]*np.fft.fft2(Cgrad[:, :, 1], axes=(0, 1)), axes=(0, 1)).real
        pot, _ = solves(o, rhs)
        filt = np.stack([spline_filter(pot[:, :, j], order=5, mode='grid-wrap')
                         for j in range(2*len(ids))], axis=-1).reshape(-1, 2*len(ids))
        dU = (sample.b.b[0] @ filt).reshape(-1, 2, len(ids))
        dK = np.stack([(sample.b.b[1+j] @ filt).reshape(-1, 2, len(ids))
                       for j in range(2)], axis=2)
        mark_dt = tangent_variations(sample.samples, ids, st.n, sample.L, sample.Wraw[:, 1:3], sample.dL)
        value = np.einsum('pji,pjhi->ph', sample.actual_tangent_dual, mark_dt)
        value -= np.mean(o.density[..., None]*dl, axis=(0, 1))/o.density.mean()
        value -= np.einsum('pji,pijh->ph', sample.Kinv, dK)
        J[:, ids] = value - np.einsum('pi,pih->ph', sample.gradz, dU)
    return J
