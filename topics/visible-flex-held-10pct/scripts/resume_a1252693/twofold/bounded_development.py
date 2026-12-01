"""Evaluate the unchanged physical quadratures in small radial or angular batches."""
import numpy as np
from scipy.integrate import cumulative_simpson

from regular_cap_darboux import Discretization
from smallcut_c2_representative import SharedJetQuintic


def mean(flow, sol, angular, order):
    x = sol.x
    _, b1, b2 = flow.basis(angular)
    g, w = np.polynomial.legendre.leggauss(order)
    widths = np.diff(x)
    samples = ((x[:-1] + x[1:])[:, None] + widths[:, None]*g) / 2
    samples = samples.ravel()
    v = np.empty_like(samples)
    for j in range(0, len(samples), 8):
        at = samples[j:j+8]
        field = flow.base(at) + flow.q*sol.sol(at)
        frame = flow.frame(at, field, b1, b2)
        v[j:j+8] = np.mean(frame["V"][:, :, 2], axis=1)
    height = np.r_[0., np.cumsum(widths/2 * (v.reshape(-1, order) @ w))]
    first = np.empty_like(x)
    second = np.empty_like(x)
    for j in range(0, len(x), 8):
        at = x[j:j+8]
        frame, _, dw = flow.velocity_s(at, sol.sol(at), sol.sol(at, 1), b1, b2)
        first[j:j+8] = np.mean(frame["V"][:, :, 2], axis=1)
        second[j:j+8] = np.mean(dw[:, :, 2], axis=1)
    return SharedJetQuintic(x, np.stack((height, first, second))[:, None, :])


def projected(spec, b, H, nr, na, modes):
    x = np.linspace(0., 1., nr)
    radius = spec.radius*x
    theta = 2*np.pi*np.arange(na)/na
    speed = np.ones((nr, na))
    turn = np.zeros_like(speed)
    for j in range(1, nr, 32):
        at = x[j:j+32]
        disk = Discretization(at**2, np.ones(len(at)), len(H)-1, b.shape[1], na,
                              radius=spec.radius, slope=spec.slope)
        _, fields, _ = disk.fields(b, H)
        a, _, _, fr, P, D = fields
        positive = disk.E-fr**2
        speed[j:j+32] = np.sqrt(positive)
        turn[j:j+32] = -P*np.sqrt(disk.E)*a/(positive*np.sqrt(D))
    xy = np.empty((nr, na), dtype=complex)
    for j in range(0, na, 32):
        sl = slice(j, j+32)
        angle = theta[sl] + cumulative_simpson(turn[:, sl], x=radius, axis=0, initial=0.)
        derivative = speed[:, sl]*np.exp(1j*angle)
        xy[:, sl] = cumulative_simpson(derivative.real, x=radius, axis=0, initial=0.) + (
            1j*cumulative_simpson(derivative.imag, x=radius, axis=0, initial=0.))
    fit = np.empty((2, nr, len(modes)))
    for j in range(0, nr, 32):
        sl = slice(j, j+32)
        fit[0, sl] = 2*np.fft.rfft(xy[sl].real, axis=1)[:, modes].real/na
        fit[1, sl] = -2*np.fft.rfft(xy[sl].imag, axis=1)[:, modes].imag/na
    return fit
