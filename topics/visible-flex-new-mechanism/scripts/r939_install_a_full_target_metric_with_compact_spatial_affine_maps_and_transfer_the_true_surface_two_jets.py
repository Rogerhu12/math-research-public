"""Finite ambient maps and their full material jets, with explicit global Lipschitz budgets."""
import numpy as np


def positive_power(matrix, power):
    eigen, directions = np.linalg.eigh(matrix)
    if np.min(eigen) <= 0:
        raise ValueError('The target and source metrics must be positive definite')
    return (directions*eigen[..., None, :]**power) @ directions.swapaxes(-1, -2)


def central_matrix(P, G):
    H = P.swapaxes(-1, -2) @ P
    inv = positive_power(H, -.5)
    U = P @ inv
    stretch = positive_power(inv @ G @ inv, .5)
    return U @ (stretch-np.eye(2)) @ U.swapaxes(-1, -2)


def installation(jets, C, w, A):
    """Return six actual DISPLACEMENT jets for x -> x + A W(x-C).

    jets has shape (6,...,3). w and the center data are fixed at this time.
    The formula uses physical coordinates and is independent of the input parametrization.
    """
    data = np.asarray(jets)
    if data.shape[0] != 6 or data.shape[-1] != 3:
        raise ValueError('Expected six Cartesian jets')
    out = np.zeros_like(data)
    if w <= 0:
        return out
    flat = data.reshape((6, -1, 3))
    xi = flat[0]-C
    rr = np.einsum('nd,nd->n', xi, xi)/w**2
    use = rr < 1.
    if not np.any(use):
        return out
    x = xi[use]
    y = flat[:, use]
    v = 1-rr[use]
    f = v**4
    df = -4*v**3
    ddf = 12*v**2
    ds = 2*np.einsum('nc,nc->n', x, y[1])/w**2
    du = 2*np.einsum('nc,nc->n', x, y[2])/w**2
    field = [f[:, None]*x, f[:, None]*y[1]+(df*ds)[:, None]*x,
             f[:, None]*y[2]+(df*du)[:, None]*x]
    for i, j, k, si, sj in [(1,1,3,ds,ds), (1,2,4,ds,du), (2,2,5,du,du)]:
        dij = 2*(np.einsum('nc,nc->n', y[i], y[j]) +
                 np.einsum('nc,nc->n', x, y[k]))/w**2
        field.append(f[:, None]*y[k]+(df*si)[:, None]*y[j]+(df*sj)[:, None]*y[i]
                     +(ddf*si*sj+df*dij)[:, None]*x)
    out.reshape(6, -1, 3)[:, use] = np.array(field) @ A.T
    return out


def support_radius(centers, poles, cap_length, requested):
    """A hard cap of intrinsic radius cap_length lies in its pole-centered Euclidean ball."""
    sep = np.linalg.norm(centers[:, None]-centers[None, :], axis=-1)
    np.fill_diagonal(sep, np.inf)
    hard = np.linalg.norm(centers[:, None]-poles[None, :], axis=-1).min(axis=1)-cap_length
    return np.maximum(0., np.minimum(np.minimum(requested, .499*sep.min(axis=1)), hard))


def limited_matrices(P, target, width, max_differential, max_hessian):
    """As widths approach zero the spatial C² displacement tends uniformly to zero."""
    A = central_matrix(P, target)
    raw = abs(np.linalg.eigvalsh(A)).max(axis=-1)
    upper = np.minimum(max_differential, width*max_hessian/8.5)
    upper = np.minimum(upper, width**2)
    scale = np.minimum(1., upper/np.maximum(raw, 1e-100))
    return A*scale[..., None, None], raw, scale
