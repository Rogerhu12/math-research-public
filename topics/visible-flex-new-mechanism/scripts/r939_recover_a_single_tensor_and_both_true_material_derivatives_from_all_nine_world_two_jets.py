"""Build one frozen material tensor and both spatial derivatives from the actual anchor worlds."""
import numpy as np
from scipy.special import logsumexp


def tensor_and_gradient(jets, power=1400., normalize=False):
    """Use jets shaped (time, 6, ..., 3). Return G[...,i,j], dG[...,i,j,k].

    All anchors must use identical local material coordinates. At a pole pass the Cartesian
    polar jets for all anchors. The return value uses those same coordinates. Set normalize=True
    for a new reference that returns any identically repeated tensor exactly. False reproduces
    the registered 47484035094 finite reference.
    """
    a = np.asarray(jets)
    if a.ndim < 3 or a.shape[1] != 6 or a.shape[-1] != 3 or power <= 0:
        raise ValueError('Expected time, six world jets, optional sites, XYZ and a positive power')
    tangent = np.stack([a[:, 1], a[:, 2]], axis=-1)
    hessian = np.stack([np.stack([a[:, 3], a[:, 4]], axis=-1),
                        np.stack([a[:, 4], a[:, 5]], axis=-1)], axis=-1)
    metric = np.einsum('t...ci,t...cj->t...ij', tangent, tangent)
    first = np.einsum('t...ci,t...cjk->t...ijk', tangent, hessian)
    dmetric = first + first.swapaxes(-2, -3)
    average = metric.mean(axis=0)
    davg = dmetric.mean(axis=0)

    inv = np.linalg.inv(np.linalg.cholesky(average))
    relative = inv @ metric @ inv.swapaxes(-1, -2)
    mu, eig = np.linalg.eigh(relative)
    if np.min(mu) <= 0:
        raise ValueError('A physical anchor metric is singular')
    vec = inv.swapaxes(-1, -2) @ eig
    dmu = np.einsum('t...ib,t...ijk,t...jb->t...bk', vec, dmetric, vec)
    dh = np.einsum('t...ib,...ijk,t...jb->t...bk', vec, davg, vec)
    dlog = dmu / mu[..., None] - dh
    score = power * np.log(mu)
    plus = logsumexp(score, axis=(0, -1), keepdims=True)
    minus = logsumexp(-score, axis=(0, -1), keepdims=True)
    offset = np.log(2*len(a)) if normalize else 0.
    upper = (np.squeeze(plus, axis=(0, -1))-offset) / power
    lower = -(np.squeeze(minus, axis=(0, -1))-offset) / power
    dupper = np.sum(np.exp(score-plus)[..., None] * dlog, axis=(0, -2))
    dlower = np.sum(np.exp(-score-minus)[..., None] * dlog, axis=(0, -2))
    hi, lo = np.exp(upper), np.exp(lower)
    scale = (hi+lo)/2
    dscale = (hi[..., None]*dupper + lo[..., None]*dlower)/2
    return (scale[..., None, None]*average,
            scale[..., None, None, None]*davg
            + average[..., None]*dscale[..., None, None, :])


def from_recovered_movie(movie, U, angle, power=1400., chunk=240, normalize=False):
    """Evaluate the actual nine anchor worlds in the inverse material chart, then freeze the tensor."""
    U, angle = np.broadcast_arrays(U, angle)
    if not U.size or chunk < 1:
        raise ValueError('Provide at least one point and a positive chunk size')
    target, gradient = [], []
    for start in range(0, U.size, chunk):
        part = slice(start, start+chunk)
        jets = np.stack([movie.jets(t, U.ravel()[part], angle.ravel()[part], True) for t in movie.times])
        g, dg = tensor_and_gradient(jets, power, normalize)
        target.append(g)
        gradient.append(dg)
    return (np.concatenate(target).reshape(U.shape+(2, 2)),
            np.concatenate(gradient).reshape(U.shape+(2, 2, 2)))
