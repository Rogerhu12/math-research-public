"""Joint exact-arclength equatorial Fourier controls and a common cap/cone height shift."""
from fractions import Fraction
import numpy as np
from physical_center_jet import center


def cutoff(s, width):
    t = np.clip(s / width, 0.0, 1.0)
    value = (1.0-t)**3*(1.0+3.0*t+6.0*t*t)
    first = -30.0*t*t*(1.0-t)**2/width
    second = -60.0*t*(1.0-t)*(1.0-2.0*t)/width**2
    return value, first, second


def core_modes_for(data, selections):
    """Choose physical support frequencies in the specified order from the stored equator."""
    available = [int(k) for k in data["core_frequencies"]]
    if selections is None:
        return [4, 8]
    if list(selections) == ["all"]:
        return available
    pieces = [value for item in selections for value in str(item).split(",")]
    modes = [int(item) for item in pieces]
    if not modes or len(set(modes)) != len(modes):
        raise ValueError("Specify at least one distinct support frequency")
    if any(k <= 0 or k % 2 or k not in available for k in modes):
        raise ValueError("Each selected frequency must be a positive even mode of the stored equator")
    return modes


class InnerPorts:
    def __init__(self, data, end, theta, radial, tied=False, quarter=768, core_modes=None):
        self.end = end
        self.radial = np.array(radial)
        self.theta = np.array(theta)
        self.freq = data["core_frequencies"].astype(int)
        self.base = data["core_coefficients"].copy()
        self.odd = data["odd"]
        self.warp = float(data["chart_E0"])
        self.width = float(data["lift_width"])
        self.core_modes = core_modes_for(data, core_modes)
        if tied and self.core_modes != [4, 8]:
            raise ValueError("The tied 2/6 family uses the original independent 4/8 modes")
        self.labels = [f"c{k}" for k in self.core_modes] + (["c2_minus_c6"] if tied else []) + ["cone_z"]
        self.basis = np.zeros((len(self.labels), len(self.freq)))
        for j, combination in enumerate([[(k, 1)] for k in self.core_modes] + ([[(2,1),(6,-1)]] if tied else [])):
            for h, sign in combination:
                where = np.flatnonzero(self.freq == h)
                if len(where) != 1:
                    raise ValueError("The original center lacks the selected support frequency")
                self.basis[j,where[0]] = sign
        self.quad = np.linspace(0.0, np.pi/2, quarter+1)
        weights = np.full(quarter+1, 2.0/quarter)
        weights[[0,-1]] *= .5
        self.C = np.cos(np.outer(self.odd,self.quad))*weights
        self.S = np.sin(np.outer(self.odd,self.quad))*weights
        phase = np.outer(self.theta,self.odd)
        self.a0 = np.cos(phase), np.sin(phase)
        self.a1 = -self.a0[1]*self.odd, self.a0[0]*self.odd
        self.B = cutoff(self.radial, self.end)
        self.H = cutoff(self.radial, self.width)
        self.old = self.center_pair(self.base)

    def center_pair(self, coeff, direction=None):
        real = center(self.freq, coeff, self.warp, self.theta, direction)
        quadrature = center(self.freq, coeff, self.warp, self.quad, direction)[0]
        projected = np.stack([self.C@quadrature[:,0], self.S@quadrature[:,1]])
        return real[0][:,:2], real[1][:,:2], projected

    def coefficients(self,q):
        values = self.base + q @ self.basis
        if "c2_minus_c6" in self.labels:
            i2=int(np.flatnonzero(self.freq==2)[0]);i6=int(np.flatnonzero(self.freq==6)[0])
            exact=lambda x: Fraction.from_float(float(x))
            value=exact(self.base[i6])-(exact(values[i2])-exact(self.base[i2]))
            values[i6]=float(value)
            if exact(values[i6])!=value:
                raise ValueError("The tied binary64 move crosses a support-coefficient lattice; use the untied 4/8 family")
        return values

    def changes(self,q, column=None):
        coeff = self.coefficients(q)
        if column == len(q)-1:
            zero = np.zeros((len(self.theta),2))
            return zero, zero, np.zeros((2,len(self.odd))), 1.0
        if column is not None:
            return (*self.center_pair(coeff, self.basis[column]), 0.0)
        new = self.center_pair(coeff)
        return (*(b-a for a,b in zip(self.old, new)), q[-1])

    def first_jet(self, q, column=None):
        position, tangent, p, dz = self.changes(q, column)
        projected = np.column_stack([self.a0[i]@p[i] for i in (0,1)])
        dprojected = np.column_stack([self.a1[i]@p[i] for i in (0,1)])
        n, nr = len(self.theta), len(self.radial)
        ds = np.zeros((n,nr,3))
        dt = np.zeros_like(ds)
        ds[:,:,:2] = (projected[:,None,:]*self.B[1][None,:,None]
                      +(position-projected)[:,None,:]*self.H[1][None,:,None])
        dt[:,:,:2] = (dprojected[:,None,:]*self.B[0][None,:,None]
                      +(tangent-dprojected)[:,None,:]*self.H[0][None,:,None])
        ds[:,:,2] = -self.B[1][None,:]*dz
        return ds, dt

    def install(self, data, q):
        """Add the true finite support change to a shared-jet chart in place."""
        _,_,p,dz = self.changes(q)
        B = cutoff(data["knots"], self.end)
        if np.min(np.abs(data["knots"]-self.end)) != 0:
            raise ValueError("Insert the actual port knot before installing its piecewise quintic")
        n = len(self.odd)
        for d,w in enumerate(B):
            data["jets"][d,:n] += p[0,:,None]*w[None,:]
            data["jets"][d,n:2*n] += p[1,:,None]*w[None,:]
            data["jets"][d,2*n] += dz*((1-w) if d==0 else -w)
        data["core_coefficients"] = self.coefficients(q)
