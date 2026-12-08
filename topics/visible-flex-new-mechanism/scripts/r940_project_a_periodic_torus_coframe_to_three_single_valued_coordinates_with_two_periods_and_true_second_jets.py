"""Periodic three-coordinate coframe repair on a unit coordinate torus."""
import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.interpolate import CubicSpline


def nearest_coframe(tangent, factor):
    # factor is the lower triangular square root of the fixed material Gram.
    relative = np.linalg.solve(factor, tangent)
    left, singular, right = np.linalg.svd(relative, full_matrices=False)
    frame = left @ right
    return factor @ frame, singular


def full_hodge(one_form):
    """Orthogonal flat projection, with the two harmonic rows kept separately."""
    n, m = one_form.shape[:2]
    if n % 2 != 1 or m % 2 != 1:
        raise ValueError("Odd material grids retain a real derivative at every frequency")
    freq = 2*np.pi*np.stack(np.meshgrid(np.fft.fftfreq(n)*n,
        np.fft.fftfreq(m)*m, indexing="ij"), axis=-1)
    squared = np.sum(freq**2, axis=-1)
    transformed = np.fft.fftn(one_form, axes=(0, 1), norm="forward")
    potential = -1j*np.einsum("nmi,nmid->nmd", freq, transformed)
    outcome = np.zeros_like(potential)
    np.divide(potential, squared[..., None], out=outcome,
              where=squared[..., None] > 0)
    exact = 1j*freq[..., :, None]*outcome[..., None, :]
    harmonic = transformed[0, 0].real
    coexact = transformed-exact
    coexact[0, 0] = 0
    curl = 1j*(freq[:, :, 0, None]*transformed[:, :, 1]
              -freq[:, :, 1, None]*transformed[:, :, 0])
    size = lambda z: float(np.sum(abs(z)**2))
    total = size(transformed)
    parts = [size(exact), size(coexact), size(harmonic)]
    return np.fft.ifftn(exact, axes=(0, 1), norm="forward").real, {
        "form_energy": total, "exact_coexact_harmonic_energies": parts,
        "parseval_gap": abs(total-sum(parts)), "mean_rows": harmonic.tolist(),
        "curl_rms": np.sqrt(size(curl)), "scalar_potentials": 3}


class Basis:
    """A real, zero-mean trigonometric basis with exact derivatives."""
    def __init__(self, ks=8, ku=4):
        positive = [(i, j) for i in range(ks+1) for j in range(-ku, ku+1)
                    if (i > 0 or j > 0) and (i/ks)**2+(j/ku)**2 <= 1.00000001]
        q = 2*np.pi*np.array(positive)
        self.freq = np.repeat(q, 2, axis=0)
        self.phase = np.tile([0., -np.pi/2], len(q))
        self.size = len(self.freq)

    def six(self, material):
        phase = np.asarray(material) @ self.freq.T + self.phase
        c, s = np.cos(phase), np.sin(phase)
        u, v = self.freq.T
        return np.stack([c, -s*u, -s*v, -c*u*u, -c*u*v, -c*v*v], axis=1)


class Correction:
    def __init__(self, parent, basis, clock, coefficients):
        self.parent, self.basis = parent, basis
        self.clock = np.array(clock)
        self.coefficients = np.array(coefficients)
        self.spline = CubicSpline(self.clock, self.coefficients, axis=0)

    def six(self, h, material):
        return self.parent.six(float(h), material) + self.basis.six(material)@self.spline(h)


def principal_rows(world, basis, count):
    t = world[:, 1:3]
    inv = np.linalg.inv(np.linalg.cholesky(t @ t.swapaxes(1, 2)))
    normal = np.cross(t[:, 1], t[:, 0])
    normal /= np.linalg.norm(normal, axis=1)[:, None]
    second = np.einsum("pjd,pd->pj", world[:, 3:], normal)[:, [0,1,1,2]].reshape(-1,2,2)
    k, vec = np.linalg.eigh(inv@second@inv.swapaxes(1, 2))
    which = abs(k).argmax(axis=1)
    index = np.arange(len(k))
    extremal = k[index, which]
    direction = (inv.swapaxes(1,2) @ vec)[index,:,which]
    # Select separated material sites in the actual tangent-plane geometry.
    order = np.argsort(-abs(extremal))
    selected = []
    for j in order:
        if not selected or np.min(np.linalg.norm(world[selected,0]-world[j,0],axis=1))>.24:
            selected.append(int(j))
        if len(selected) == count:
            break
    rows = []
    for j in selected:
        v = direction[j]
        v2 = np.array([v[0]**2, 2*v[0]*v[1], v[1]**2])
        forward = v @ t[j]
        # Christoffel acceleration of the parent's actual immersion.
        gamma = np.linalg.solve(t[j]@t[j].T, t[j]@(v2@world[j, 3:]))
        scalar = v2@basis[j, 3:] - gamma@basis[j, 1:3]
        tangential = v@basis[j, 1:3]
        row = scalar[:,None]*normal[j] - 2*extremal[j]*tangential[:,None]*forward
        rows.append(row)
    return rows, selected


def point_rows(zero_points):
    eye = np.eye(3)
    return [phi[:, None]*e for phi in zero_points for e in eye]


def solve_step(world, factor, basis, mark_basis, regularizer, exponent, guarded,
               prescribed_frame=None, extra_constraints=(), extra_values=()):
    tangent = world[:, 1:3]
    target, singular = nearest_coframe(tangent, factor)
    if prescribed_frame is not None:
        target = prescribed_frame
    z = np.linalg.inv(factor)
    defect = z@(target-tangent)
    grad = z@basis[:, 1:3]
    log_peak = np.max(abs(2*np.log(singular)), axis=1)
    weights = 1 + 8*(log_peak/max(float(log_peak.max()), 1e-14))**exponent
    weights /= weights.mean()
    root = np.sqrt(weights / len(weights))[:, None, None]
    matrix = (root*grad).reshape(-1, grad.shape[-1])
    rhs = (root*defect).reshape(-1, 3)
    lhs = matrix.T@matrix + np.diag(regularizer)
    factorization = cho_factor(lhs, lower=True, check_finite=False)
    unconstrained = cho_solve(factorization, matrix.T@rhs)
    rows = point_rows(mark_basis)
    if guarded:
        more, selected = principal_rows(world, basis, 18)
        rows.extend(more)
    else:
        selected = []
    rhs_constraints = np.r_[np.zeros(len(rows)),np.asarray(extra_values)]
    rows.extend(extra_constraints)
    constraints = np.stack(rows)
    norm = np.linalg.norm(constraints.reshape(len(rows),-1),axis=1)
    constraints /= np.maximum(norm[:,None,None],1e-18)
    inverse = cho_solve(factorization, constraints.transpose(1,0,2).reshape(len(lhs),-1))
    inverse = inverse.reshape(len(lhs),len(rows),3).transpose(1,0,2)
    dual = np.einsum("ikd,jkd->ij",constraints,inverse)
    intended = rhs_constraints/np.maximum(norm,1e-18)
    raw_value = np.einsum("ikd,kd->i",constraints,unconstrained)-intended
    multiplier = np.linalg.lstsq(dual, raw_value, rcond=2e-11)[0]
    result = unconstrained - np.einsum("i,ikd->kd",multiplier,inverse)
    # Exact Euclidean normal-equation descent for frozen pointwise frames.
    d = matrix@result
    directional = -2*float(np.sum(rhs*d))
    predicted = -2*(float(np.sum(d*d))+float(np.sum(regularizer[:,None]*result**2))+float(multiplier@intended))
    return result, dict(derivative=directional, constrained_identity=predicted,
        kernel_residual=float(max(abs(np.einsum("ikd,kd->i", constraints,result)-intended))),
        most_curved_sites=selected, unconstrained_size=float(np.linalg.norm(unconstrained)),
        constrained_size=float(np.linalg.norm(result)), minimum_singular=float(singular.min()))
