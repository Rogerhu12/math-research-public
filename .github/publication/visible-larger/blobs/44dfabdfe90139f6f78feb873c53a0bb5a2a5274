"""A fixed true Run125 initial sphere with independent smooth phase-dependent Cartesian shoulder fields."""
import hashlib
from pathlib import Path

import numpy as np
from numpy.polynomial.chebyshev import chebvander, chebder, chebval
from scipy.interpolate import CubicSpline
import r1028_registered_two_height_annulus as old
import r1028_elliptic_grip_and_registered_caps as caps


def array_sha(a):
    return hashlib.sha256(np.ascontiguousarray(a, dtype="<f8").tobytes()).hexdigest()


class Donor:
    def __init__(self, folder):
        from r1028_run125_two_height_finite_static_spheres import archive
        target = Path(folder) / "terminal-field.npz"
        with np.load(target, allow_pickle=False) as record:
            self.d = old.Dictionary(str(record["family"]), int(record["nrad"]), int(record["modes"]))
            self.z = np.array(record["z"], dtype=float)
            original = old.Dictionary(str(record["target_family"]), int(record["target_nrad"]), int(record["target_modes"]))
            old_z = np.array(record["target_coefficients"], dtype=float)
            if old.coefficient_hash(old_z) != str(record["target_sha256"]):
                raise ValueError("saved donor radial-design parent does not match its recorded whole word")
            self.d.frozen_metric = original, old_z
        self.identity = dict(archive=archive(target), actual_initial_word=array_sha(self.z),
                             radial_design_parent=array_sha(old_z), nrad=self.d.nrad, modes=self.d.modes,
                             physical_family=self.d.family)
        self.macro = caps.analytic_macro(self.d, self.z)

    def pose(self, alpha):
        if alpha == 0.:
            return np.eye(3), np.eye(3)
        return caps.registered(self.d, alpha)

    def jets(self, r, q, alpha):
        align, turn = self.pose(alpha)
        base = self.d.tile(r, q-alpha).jets(self.z)
        return base @ turn.T @ align.T if alpha != 0. else base


class Spatial:
    """Nested r,psi functions. All radial position, first and second traces vanish on each rim."""
    def __init__(self, nr, freq):
        self.nr = int(nr)
        self.freq = int(freq)
        self.shape = (self.nr, 2*self.freq+1, 3)
        self.size = int(np.prod(self.shape))

    def grid(self, r, q):
        return Tile(self, r, q)

    def lift(self, previous, coefficient):
        if self.nr < previous.nr or self.freq < previous.freq:
            raise ValueError("nested unit-field dimensions moved backwards")
        out = np.zeros(self.shape)
        out[:previous.nr, :2*previous.freq+1] = np.asarray(coefficient).reshape(previous.shape)
        return out


class Tile:
    def __init__(self, model, r, q):
        self.r, self.q = np.asarray(r), np.asarray(q)
        self.shape = model.shape
        x = (self.r-old.A)/(old.B-old.A)
        if np.min(x) < -1e-13 or np.max(x) > 1+1e-13:
            raise ValueError("annular radial argument is outside the physical surface")
        x = np.clip(x, 0., 1.)
        y = 2*x-1
        scale = 1./(old.B-old.A)
        s = x*(1-x)
        ds = (1-2*x)*scale
        dds = -2*scale**2
        W = 64*s**3
        W1 = 192*s*s*ds
        W2 = 384*s*ds*ds + 192*s*s*dds
        v = chebvander(y, model.nr-1)
        # Use derivatives of the same polynomial evaluated for the position.
        coef = np.eye(model.nr)
        v1 = (2*scale)*chebval(y, chebder(coef, axis=0)).T
        v2 = (2*scale)**2*chebval(y, chebder(coef, m=2, axis=0)).T
        self.radial = (W[:,None]*v, W1[:,None]*v+W[:,None]*v1,
                       W2[:,None]*v+2*W1[:,None]*v1+W[:,None]*v2)
        k = np.arange(1, model.freq+1)
        angle = self.q[:,None]*k
        c, s = np.cos(angle), np.sin(angle)
        def interleave(first, a, b):
            return np.column_stack((first, np.stack((a,b),axis=-1).reshape(len(self.q),-1)))
        self.angular = (interleave(np.ones(len(self.q)), c,s),
                        interleave(np.zeros(len(self.q)), -k*s,k*c),
                        interleave(np.zeros(len(self.q)), -k*k*c,-k*k*s))

    def apply(self, coefficients):
        weight = np.asarray(coefficients).reshape(self.shape)
        out = []
        radial = [np.einsum("ri,ijc->rjc", a, weight, optimize=True) for a in self.radial]
        for dr,dq in old.ORDER:
            out.append(np.einsum("rjc,qj->rqc",radial[dr],self.angular[dq],optimize=True))
        return np.stack(out, axis=-2)

    def adjoint(self, force):
        grad = np.zeros(self.shape)
        for slot,(dr,dq) in enumerate(old.ORDER):
            tmp = np.einsum("rqc,qj->rjc",force[:,:,slot],self.angular[dq],optimize=True)
            grad += np.einsum("ri,rjc->ijc",self.radial[dr],tmp,optimize=True)
        return grad.ravel()


class Field:
    def __init__(self, donor, space, times, words):
        self.donor, self.space = donor, space
        self.times = np.asarray(times, dtype=float)
        self.words = np.array(words, dtype=float, copy=True).reshape((len(self.times),)+space.shape)
        if self.times[0] != 0. or self.times[-1] != np.pi or np.any(self.words[0] != 0.):
            raise ValueError("the frozen initial position and physical time interval must agree")
        self.curve = CubicSpline(self.times, self.words, axis=0, bc_type="natural", extrapolate=False)

    def at(self, alpha):
        if alpha == 0.:
            return self.words[0]
        if alpha == np.pi:
            return self.words[-1]
        return self.curve(alpha)

    def jets(self, r, q, alpha, tile=None):
        base = self.donor.jets(r,q,alpha)
        if alpha == 0.:
            return base
        tile = self.space.grid(r,q) if tile is None else tile
        return base + tile.apply(self.at(alpha))

    def identity(self):
        joined = np.concatenate((np.frombuffer(bytes.fromhex(self.donor.identity["actual_initial_word"]),dtype=np.uint8),
                                 np.frombuffer(bytes.fromhex(array_sha(self.times)),dtype=np.uint8),
                                 np.frombuffer(bytes.fromhex(array_sha(self.words)),dtype=np.uint8)))
        return hashlib.sha256(joined.tobytes()+np.asarray(self.words.shape,dtype="<i8").tobytes()).hexdigest()

    def archive(self, path):
        from r1028_run125_two_height_finite_static_spheres import archive
        np.savez(path, times=self.times, cartesian_coefficients=self.words, radial_degree=self.space.nr-1,
                 angular_modes=self.space.freq, donor=np.asarray(self.donor.z,dtype="<f8"),
                 physical_initial_sha256=self.donor.identity["actual_initial_word"],
                 physical_field_sha256=self.identity())
        return dict(**archive(path), actual_whole_field_sha256=self.identity(), phase_knots=len(self.times),
                    cartesian_free_per_positive_phase=self.space.size, initial_correction_exactly_zero=True)
