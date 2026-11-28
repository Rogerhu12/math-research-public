"""R805 closed nonplanar head data and six world jets on the entire R803 torus.

The seed realizes prescribed longitudinal Cauchy two-jets at both full
heads; the interior three-component metric is an actual residual.  It is
not obtained by evolving the exact boundary equation across the half ring.
"""
from functools import lru_cache
import numpy as np
import jax
jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp
import r803_wide_dent_closed_track_torus as ref
from r740_rolled_disk_seed import rule


A = ref.A
PI = np.pi
Q = np.diag([1., -1., -1.])
COLLAR = .14


def unit(x):
    return x / jnp.linalg.norm(x)


def angular_bump(x):
    q = jnp.clip(4. * (x - .25), 0., 1.)
    return (4. * q * (1. - q)) ** 8


def warp(v, amplitude):
    u = jnp.abs(jnp.sin(v))
    return amplitude * angular_bump(jnp.where(jnp.cos(v) >= 0., u, 1. - u))


def sc_vectors(head):
    sign = 1. if head == 0 else -1.
    return (jnp.array([sign, 0., 0.]), jnp.array([0., sign, 0.]),
            jnp.array([0., 0., 1.]), 1. if head == 0 else -3.8)


def tangent(v, amplitude, n, along, up):
    angle = warp(v, amplitude)
    lift = jnp.cos(angle) * up + jnp.sin(angle) * along
    return -jnp.sin(v) * n + jnp.cos(v) * lift


def head_frame(v, amplitude, n, along, up):
    t, tv = jax.jvp(lambda u: tangent(u, amplitude, n, along, up),
                    (v,), (jnp.ones_like(v),))
    w = -unit(jnp.cross(t, tv))
    normal = jnp.cross(w, t)
    return w, t, normal, jnp.dot(tv, normal)


def head_corrections(v, amplitude, head, nodes, weights):
    n, along, up, kappa = sc_vectors(head)
    # Finite quadrature only approximates the displayed continuous primitive.
    # Cut exactly at both bump endpoints, also for partial primitives.
    def primitive(x):
        width = jnp.clip(x - .25, 0., .25)
        angles = amplitude * angular_bump(.25 + width * nodes)
        return width * ((weights @ jnp.sin(angles)) * along
                        - 2. * (weights @ (jnp.sin(angles / 2.) ** 2)) * up)
    sinv = jnp.sin(v)
    u = jnp.abs(sinv)
    positive = jnp.where(jnp.cos(v) >= 0., primitive(u),
                         primitive(1.) - primitive(1. - u))
    displacement = A * jnp.sign(sinv) * positive
    w, t, normal, h = head_frame(v, amplitude, n, along, up)
    wv = jax.jvp(lambda y: head_frame(y, amplitude, n, along, up)[0],
                 (v,), (jnp.ones_like(v),))[1]
    b = jnp.dot(wv, normal)
    lam = 1. + A * kappa * jnp.cos(v)
    lam_v = -A * kappa * jnp.sin(v)
    lam_vv = -A * kappa * jnp.cos(v)
    longitudinal_normal = (lam * b * b - lam_vv) / (A * h)
    fs = lam * w
    fss = lam * (-lam_v / A * t + longitudinal_normal * normal)
    return displacement, fs - lam * along, fss + lam * kappa * n


def correction_point(s, v, phase, amplitude, period, nodes, weights):
    total = jnp.zeros(3)
    for head in (0, 1):
        u = jnp.mod(s - head * period / 2. + period / 2., period) - period / 2.
        # C3 cutoff, identically one on the inner half of the signed collar.
        x = jnp.clip(2. * jnp.abs(u) / COLLAR - 1., 0., 1.)
        cutoff = 1. - (35. * x**4 - 84. * x**5 + 70. * x**6 - 20. * x**7)
        amp = (1. if head == 0 else -.8) * amplitude * jnp.sin(phase) ** 2
        d0, d1, d2 = head_corrections(v, amp, head, nodes, weights)
        total = total + cutoff * (d0 + u * d1 + .5 * u * u * d2)
    return total


@lru_cache(maxsize=32)
def correction_kernel(order, all_jets):
    nodes, weights = (jnp.asarray(y) for y in rule(order))
    per = ref.period(order)
    def point(z, t, amplitude):
        return correction_point(z[0], z[1], t, amplitude, per, nodes, weights)
    jac = jax.jacfwd(point)
    hess = jax.jacfwd(jac)
    def vector(z, t, amplitude):
        val = point(z, t, amplitude)
        if not all_jets:
            return val
        d = jac(z, t, amplitude)
        dd = hess(z, t, amplitude)
        return jnp.stack((val, d[:, 0], d[:, 1], dd[:, 0, 0],
                          dd[:, 0, 1], dd[:, 1, 1]))
    return jax.jit(jax.vmap(vector, in_axes=(0, None, None)))


def chart_jet(s, v, phase=0., amplitude=.0003, order=24, all_jets=True):
    s, v = np.broadcast_arrays(np.asarray(s, float), np.asarray(v, float))
    base = ref.chart_jet(s, v, phase=phase, order=order)
    z = np.column_stack((s.ravel(), v.ravel()))
    chunks = []
    kernel = correction_kernel(order, all_jets)
    for begin in range(0, len(z), 64):
        batch = z[begin:begin+64]
        padded = np.pad(batch, ((0, 64-len(batch)), (0, 0)), mode="edge")
        chunks.append(np.asarray(kernel(padded, phase, amplitude))[:len(batch)])
    corr = np.concatenate(chunks)
    if all_jets:
        return base + corr.reshape(s.shape + (6, 3))
    return base[..., 0, :] + corr.reshape(s.shape + (3,))


def darboux_residual(a, lam, lam_v, lam_vv, h, b, ell, h_s, b_s, b_v, ell_v):
    """Signed, zero-safe Gauss and both Codazzi rows for the fixed metric."""
    return np.stack((a * h * ell - lam * b*b + lam_vv,
                     a * h_s - lam * b_v - 2. * lam_v * b,
                     a * b_s - a * ell_v + lam_v * h), axis=-1)
