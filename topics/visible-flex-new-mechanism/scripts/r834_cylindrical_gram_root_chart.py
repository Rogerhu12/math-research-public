"""R834. Algebraic roots in one real material chart and a single C2 radial primitive.

All coordinates are unscaled physical partial derivatives. This module performs
no source fetching. Each enclosing Actions allocation owns its actual tensor
grid, material target, parent jets, receipts and complete all-angle readout.
"""
from dataclasses import dataclass

import numpy as np
from scipy.interpolate import CubicHermiteSpline


def _sign(s):
    if s not in (-1, 1):
        raise ValueError("a connected real chart requires a signed branch")
    return int(s)


def _minimum_guard(value, name):
    if not np.isfinite(value).all() or np.any(value <= 0):
        raise ValueError(f"{name} must be finite and positive at all supplied points")


@dataclass
class MaterialRoots:
    t: np.ndarray
    z: np.ndarray
    p: np.ndarray
    h: np.ndarray
    A: np.ndarray
    a: np.ndarray
    B: np.ndarray
    D: np.ndarray
    d: np.ndarray
    V: np.ndarray
    U: np.ndarray
    sigma: int

    def variation(self, de, df, dh, dt, dz, dp):
        dA = de - 2 * self.z * dz
        da = dA - 2 * self.t * dt
        dB = df - self.p * dz - self.z * dp
        dD = dA * (self.h - self.p**2) + self.A * (dh - 2 * self.p * dp) - 2 * self.B * dB
        dd = da / (2 * self.d)
        dV = (dt * self.B + self.t * dB - dA * self.V
              + self.sigma * (self.D * da + self.a * dD) / (2 * np.sqrt(self.a * self.D))) / self.A
        dU = (dB - dt * self.V - self.t * dV - dd * self.U) / self.d
        return dd, dV, dU

    def gram_from_defects(self, l, m, n):
        return np.stack((2 * self.d * l + l*l,
                         self.d * m + self.t * n + self.U * l + l*m,
                         2 * self.U * m + 2 * self.V * n + m*m + n*n), axis=-1)


def roots(e, f, h, t, z, p, epsilon=1, sigma=1):
    epsilon, sigma = _sign(epsilon), _sign(sigma)
    e, f, h, t, z, p = np.broadcast_arrays(*[np.asarray(x, dtype=float)
                                             for x in (e, f, h, t, z, p)])
    A = e - z*z
    a = A - t*t
    B = f - z*p
    D = A * (h - p*p) - B*B
    _minimum_guard(a, "radial branch margin")
    _minimum_guard(D, "projected material determinant")
    d = epsilon * np.sqrt(a)
    V = (t*B + sigma*np.sqrt(a*D)) / A
    U = (B - t*V) / d
    return MaterialRoots(t, z, p, h, A, a, B, D, d, V, U, sigma)


def source_rate_difference(current, original_radial, original_t, original_z, target_e_change):
    """Requires the same real branch of the signed radial root as the parent."""
    denom = current.d + original_radial
    if np.any(current.d * original_radial <= 0) or not np.isfinite(denom).all():
        raise ValueError("the parent and candidate real chart signs differ")
    return (target_e_change - (current.t-original_t)*(current.t+original_t)
            - (current.z-original_z)*(current.z+original_z)) / denom


def material_cylindrical(world, phi, alpha=0):
    """Decompose the actual unscaled six world jets into R,T,Z six jets."""
    world = np.asarray(world)
    phi = np.asarray(phi)
    if world.shape[0] != 6 or world.shape[-1] != 3:
        raise ValueError("requires unscaled world jets [F,Fr,Fphi,Frr,Frphi,Fphiphi]")
    phase = np.exp(-1j * (phi+alpha))
    xy = (world[..., 0] + 1j*world[..., 1]) * phase
    X, Xr, Xp, Xrr, Xrp, Xpp = xy
    J = np.stack((X, Xr, Xp-1j*X, Xrr, Xrp-1j*Xr, Xpp-2j*Xp-X))
    return J.real, J.imag, world[..., 2]


def physical_six(R, T, Z, phi, alpha=0):
    R, T, Z = (np.asarray(x) for x in (R,T,Z))
    if R.shape != T.shape or T.shape != Z.shape or R.shape[0] != 6:
        raise ValueError("three complete material scalar jets are required")
    X, Xr, Xp, Xrr, Xrp, Xpp = R + 1j*T
    w = np.exp(1j*(np.asarray(phi)+alpha))
    xy = np.stack((X, Xr, Xp+1j*X, Xrr, Xrp+1j*Xr, Xpp+2j*Xp-X))*w
    return np.stack((xy.real, xy.imag, Z), axis=-1)


def moving_seam_anchor(B, Bp, Bpp, sr, srr, ds, drs, dps):
    """Return the constant-of-integration jets for integral from s(phi) to r."""
    return B, Bp-ds*sr, Bpp-drs*sr*sr-2*dps*sr-ds*srr


class OneFixedRadialChart:
    """Cubic radial rate and its exact integral, with actual Fourier angular derivatives.

    The two sampled rate tensors are corrections to the same retained parent,
    never its full rate. The outer correction need not vanish, so its genuine
    Fourier position is included. The caller validates one branch over the
    whole radial interval and checks both ends and any atlas overlaps.
    """

    def __init__(self, radial, rate, rate_r, outer_correction):
        radial = np.asarray(radial, dtype=float)
        rate = np.asarray(rate, dtype=float)
        rate_r = np.asarray(rate_r, dtype=float)
        outer_correction = np.asarray(outer_correction, dtype=float)
        if (radial.ndim != 1 or len(radial) < 2 or not np.all(np.diff(radial)>0)
                or rate.ndim != 2 or rate.shape[0] != len(radial)
                or rate.shape[1] < 3 or rate.shape[1] % 2 != 1
                or rate.shape != rate_r.shape or outer_correction.shape != (rate.shape[1],)):
            raise ValueError("requires increasing radii and one common uniform odd angular lattice")
        if not all(np.isfinite(z).all() for z in (radial,rate,rate_r,outer_correction)):
            raise ValueError("nonfinite finite radial primitive data")
        n = rate.shape[1]
        self.k = np.fft.fftfreq(n, d=1/n)
        self.interval = (radial[0], radial[-1])
        c = np.fft.fft(rate,axis=1)/n
        cr = np.fft.fft(rate_r,axis=1)/n
        self.rate = CubicHermiteSpline(radial,c,cr,axis=0,extrapolate=False)
        self.integral = self.rate.antiderivative()
        self.anchor = np.fft.fft(outer_correction)/n-self.integral(radial[-1])

    def jets(self, radial, phi):
        """A tensor product grid, with correction R, Rr, Rphi, Rrr, Rrphi, Rphiphi."""
        radial, phi = np.asarray(radial,float),np.asarray(phi,float)
        if (radial.ndim!=1 or phi.ndim!=1 or not np.isfinite(phi).all()
                or not np.isfinite(radial).all() or np.any(radial<self.interval[0])
                or np.any(radial>self.interval[1])):
            raise ValueError("query must lie inside the true material chart")
        v = self.integral(radial)+self.anchor
        vr = self.rate(radial)
        vrr = self.rate(radial,nu=1)
        w = np.exp(1j*self.k[:,None]*phi)
        ik = 1j*self.k
        return np.stack(tuple((a@w).real for a in (v,vr,v*ik,vrr,vr*ik,v*ik**2)))
