"""R844 scalar capacity and one explicit degree-one material chart.

Quadrature belongs to the supplied parent material. The two endpoint values of
the scalar are fixed. Their normal derivatives and all interior Fourier modes in
the declared finite space remain free. No quantity here claims a continuous
capacity error or a physical shell sample that was not read.
"""
import numpy as np
from scipy.interpolate import BSpline, CubicSpline

from r836_horizontal_dirichlet_full_qr import HorizontalSolve, Leaf, Material
from r844_two_marked_boundary_spectrum_and_physical_jets import normalized_weights


def angular_basis(phi, order, derivative):
    phi = np.asarray(phi, float)
    phase = phi[:, None] * np.arange(1, order + 1)[None, :] + derivative * np.pi / 2
    powers = np.arange(1, order + 1, dtype=float) ** derivative
    return np.column_stack((np.full(len(phi), float(derivative == 0)),
                            np.cos(phase) * powers, np.sin(phase) * powers))


class CapacityBasis:
    def __init__(self, breaks, order):
        knots = np.asarray(breaks, float)
        if (knots.ndim != 1 or len(knots) < 2 or not np.isfinite(knots).all()
                or np.any(np.diff(knots) <= 0)):
            raise ValueError("ordered distinct material breaks required")
        if not isinstance(order, (int, np.integer)) or order < 1:
            raise ValueError("positive complete Fourier order required")
        self.a, self.b = knots[0], knots[-1]
        self.order = order
        self.angular_columns = 2 * order + 1
        t = np.r_[[self.a] * 5, knots, [self.b] * 5]
        nr = len(t) - 6
        self.radial = BSpline(t, np.eye(nr)[:, 1:-1], 5, extrapolate=False)
        self.columns = (nr - 2) * self.angular_columns

    def block(self, r, phi):
        br = [self.radial(r, nu=d) for d in range(3)]
        bt = [angular_basis(phi, self.order, d) for d in range(3)]
        active = np.flatnonzero(np.any(np.stack(br) != 0, axis=(0, 1)))
        na = self.angular_columns
        ids = (active[:, None] * na + np.arange(na)).ravel()
        out = []
        for dr, dp in ((0,0), (1,0), (0,1), (2,0), (1,1), (0,2)):
            out.append(np.einsum("uj,vk->uvjk", br[dr][:, active], bt[dp])
                       .reshape(len(r), len(phi), len(ids)))
        return ids, out

    def jet(self, r, phi, coefficients, lift):
        r = np.asarray(r, float)
        phi = np.asarray(phi, float)
        ids, basis = self.block(r, phi)
        ans = np.stack([b @ np.asarray(coefficients)[ids] for b in basis])
        if lift:
            ans[0] += ((self.b - r) / (self.b - self.a))[:, None]
            ans[1] -= 1 / (self.b - self.a)
        return ans


class CapacityFit:
    """Fit and differentiate the positive scalar Dirichlet energy by support-local QR."""
    def __init__(self, basis, r, phi, measure, target, zr, zp, block_size=3):
        self.basis = basis
        self.r, self.phi = np.asarray(r, float), np.asarray(phi, float)
        self.grid_shape = (len(self.r), len(self.phi))
        self.measure = np.asarray(measure, float)
        self.target = np.asarray(target, float)
        self.zr, self.zp = np.asarray(zr, float), np.asarray(zp, float)
        if (self.target.shape != (*self.grid_shape, 2, 2) or self.measure.shape != self.grid_shape
                or self.zr.shape != self.grid_shape or self.zp.shape != self.grid_shape):
            raise ValueError("full material tensor, material quadrature and actual height slopes required")
        if (not isinstance(block_size, (int, np.integer)) or block_size <= 0
                or np.any(np.diff(self.r) <= 0) or np.any(self.r < basis.a) or np.any(self.r > basis.b)
                or not np.array_equal(self.target[...,1,0], self.target[...,0,1])):
            raise ValueError("invalid capacity layout or nonsymmetric supplied material")
        self.data, leaves = [], []
        for start in range(0, len(self.r), block_size):
            rows = slice(start, min(start + block_size, len(self.r)))
            ids, vals = basis.block(self.r[rows], self.phi)
            tr = self.target[rows]
            mat = Material.from_metric(tr[...,0,0].ravel(), tr[...,0,1].ravel(),
                                       tr[...,1,1].ravel(), self.zr[rows].ravel(), self.zp[rows].ravel())
            wr = self.measure[rows].ravel()
            gr, gp = (vals[d].reshape(len(wr), len(ids)) for d in (1,2))
            lift = np.zeros((len(wr), 2))
            lift[:,0] = -1 / (basis.b - basis.a)
            lift_p = np.zeros_like(lift)
            A = mat.energy_rows(gr, gp, wr)
            b = mat.energy_rows(lift, lift_p, wr)
            leaves.append(Leaf(ids, A, b))
            self.data.append((rows, mat, ids, gr, gp, lift, lift_p, wr))
        self.qr = HorizontalSolve(leaves, basis.columns)
        self.xy = self.qr.solve()
        self.coeff = self.xy[:,0].copy()
        self.flux, energy = self.qr.physical_flux_and_energy(self.xy)
        self.m = 2 * energy
        if not np.isfinite(self.m) or self.m <= 0:
            raise ValueError("finite positive capacity required")
        self.length = 2 * np.pi / self.m

    def variation(self, dtgt, dzr, dzp, dmeasure=None):
        dtgt, dzr, dzp = np.asarray(dtgt), np.asarray(dzr), np.asarray(dzp)
        dw = np.zeros_like(self.measure) if dmeasure is None else np.asarray(dmeasure)
        if (dtgt.shape != self.target.shape or dzr.shape != self.grid_shape
                or dzp.shape != self.grid_shape or dw.shape != self.grid_shape
                or not np.array_equal(dtgt[...,0,1], dtgt[...,1,0])):
            raise ValueError("incomplete capacity direction at fixed physical labels")
        linear = []
        for rows, mat, ids, gr, gp, lr, lp, wr in self.data:
            t = dtgt[rows]
            logw, beta = mat.derivative(t[...,0,0].ravel(),t[...,0,1].ravel(),t[...,1,1].ravel(),
                                        dzr[rows].ravel(),dzp[rows].ravel())
            args = (wr, dw[rows].ravel(), logw, beta)
            da = mat.row_derivative(gr, gp, 0., 0., *args)
            db = mat.row_derivative(lr, lp, 0., 0., *args)
            linear.append((ids, da, db))
        dxy = self.qr.variation(self.xy, linear)
        dm, stationary = 0., 0.
        for leaf, (ids, da, db) in zip(self.qr.leaves, linear, strict=True):
            residual = leaf.A @ self.xy[ids] + leaf.b
            fixed = da @ self.xy[ids] + db
            stationary += 2 * float(np.sum(residual * fixed))
            dm += 2 * float(np.sum(residual * (fixed + leaf.A @ dxy[ids])))
        return dict(coeff=dxy[:,0], capacity=dm, width=-self.length * dm/self.m,
                    stationary_derivative=stationary, finite_flux_term=dm-stationary)


def marked_flux(target, zr, zp, grad, length, direction=None):
    """Desired (alpha_r, alpha_phi) on the actual material representation."""
    shape = np.shape(zr)
    t = np.asarray(target)
    if np.shape(zp) != shape or np.shape(grad) != (2,*shape) or t.shape != (*shape,2,2):
        raise ValueError("flux arrays must share their actual material grid")
    mat = Material.from_metric(t[...,0,0].ravel(),t[...,0,1].ravel(),t[...,1,1].ravel(),
                               np.ravel(zr),np.ravel(zp))
    gr, gp = np.reshape(grad, (2,-1))
    angular_flux = mat.w * (gr + mat.beta*gp)
    radial_flux = mat.beta * angular_flux + gp/mat.w
    direct = np.stack((length * radial_flux, -length * angular_flux)).reshape((2,*shape))
    if direction is None:
        return direct
    dt, dzr, dzp, dg, dl = direction
    dt, dg = np.asarray(dt), np.asarray(dg)
    if (dt.shape != t.shape or np.shape(dzr) != shape or np.shape(dzp) != shape
            or dg.shape != (2,*shape)):
        raise ValueError("incomplete fixed-label conjugate-flux derivative")
    lw, db = mat.derivative(dt[...,0,0].ravel(),dt[...,0,1].ravel(),dt[...,1,1].ravel(),
                            np.ravel(dzr),np.ravel(dzp))
    dgr, dgp = dg.reshape(2, -1)
    dag = lw*angular_flux + mat.w*(dgr + db*gp + mat.beta*dgp)
    drg = db*angular_flux + mat.beta*dag + (dgp-lw*gp)/mat.w
    dd = np.stack((dl*radial_flux+length*drg, -dl*angular_flux-length*dag)).reshape((2,*shape))
    return direct, dd


class MaterialAngle:
    """One material C2 finite chart, with radial integration only on phi=0.

    The angular part is integrated on the literal odd trigonometric interpolant;
    the radial cubic splines and the anchored flux spline specify the position
    between samples. This chart need not be the exact conjugate.
    """
    def __init__(self, r, phi, desired, variation=False):
        self.r = r = np.asarray(r,float)
        phi = np.asarray(phi,float)
        normalized_weights(phi)
        if (len(phi) % 2 != 1 or phi[0] != 0. or len(r) < 2 or np.any(np.diff(r)<=0)
                or not np.isfinite(r).all() or np.shape(desired) != (2,len(r),len(phi))
                or not np.isfinite(desired).all()):
            raise ValueError("need increasing full radial grid and odd full material angles from zero")
        self.turn = 0. if variation else 1.
        self.n = np.rint(np.fft.fftfreq(len(phi))*len(phi)).astype(int)
        j = np.fft.fft(desired[1], axis=1)/len(phi)
        self.original_angular_mean = j[:,0].real.copy()
        coeff = np.zeros_like(j)
        nonzero = self.n != 0
        coeff[:,nonzero] = j[:,nonzero]/(1j*self.n[nonzero])
        # At material angle zero the nonconstant primitive must vanish on every radius.
        coeff[:,0] = -np.sum(coeff[:,nonzero],axis=1)
        self.primitive = CubicSpline(r,coeff,axis=0,extrapolate=False)
        self.anchor_rate = CubicSpline(r,desired[0,:,0],extrapolate=False)
        self.anchor = self.anchor_rate.antiderivative()
        self.outer = r[-1]
        self.outer_value = self.anchor(self.outer)

    def jet(self, r, phi):
        r, phi = np.asarray(r,float),np.asarray(phi,float)
        if np.any(r < self.r[0]) or np.any(r > self.r[-1]):
            raise ValueError("requested mark outside fitted radial interval")
        phase = np.exp(1j*self.n[:,None]*phi[None,:])
        vals = []
        for dr, dp in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            z = (self.primitive(r, dr) @ ((1j*self.n[:,None])**dp*phase)).real
            if dp == 0:
                anch = self.anchor(r)-self.outer_value if dr == 0 else self.anchor_rate(r, dr-1)
                z += anch[:,None]
                if dr == 0:
                    z += self.turn * phi
            elif dr == 0 and dp == 1:
                z += self.turn
            vals.append(z)
        return np.stack(vals)

    def original_flux_defect(self, r, phi, desired):
        j = self.jet(r,phi)
        actual = j[1:3]
        if actual.shape != np.shape(desired):
            raise ValueError("incompatible fixed material comparison")
        return actual - desired


def x_jet(capacity, r, phi, variation=None):
    omega = capacity.basis.jet(r,phi,capacity.coeff,True)
    minus = -omega
    minus[0] += 1
    if variation is None:
        return capacity.length * minus
    domega = capacity.basis.jet(r,phi,variation["coeff"],False)
    return variation["width"] * minus - capacity.length*domega
