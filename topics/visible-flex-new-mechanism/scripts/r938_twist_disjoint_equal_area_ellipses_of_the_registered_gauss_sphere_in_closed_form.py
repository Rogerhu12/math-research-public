"""A single integrable twist per disjoint sphere ellipse, including the parallel-frame primitive."""
import hashlib
import numpy as np
from r938_apply_an_exact_spherical_area_map_to_the_entire_registered_periodic_gauss_frame import MappedFrame, Shear


class Ellipse:
    """Four reflected copies in Darboux coordinates (longitude, normal height)."""
    def __init__(self, spec):
        self.A, self.z0, self.B, self.core = map(float, spec)
        if not (0 < self.A < np.pi / 4 and self.B > 0 and
                abs(self.z0) + self.B < 1 and (self.core == -1 or 0 <= self.core < 1)):
            raise ValueError("Invalid disjoint ellipse parameters")

    def profile(self, w):
        if self.core == -1:
            q = np.maximum(0., 1 - w)
            return q**4, -4*q**3, 12*q**2
        width = 1 - self.core
        q = np.clip((1 - w) / width, 0., 1.)
        # C^3 flat continuation at both ends. Direct evaluation near q=1 avoids cancellation.
        a = np.minimum(q, 1 - q)
        step = a**4 * (35 + a*(-84 + a*(70 - 20*a)))
        qp = q*(1-q)
        return np.where(q <= .5, step, 1-step), -140*qp**3/width, 420*qp**2*(1-2*q)/width**2

    def sphere_jacobian_bound(self, amplitude):
        # In the ellipse plane the exact shear size is 4*w*|amplitude*b_ww|/(A*B).
        # For the power profile max 12*w*(1-w)^2 = 16/9.
        max_wbww = 16/9 if self.core == -1 else (420/16)/(1-self.core)**2
        shear = 4*abs(amplitude)*max_wbww/(self.A*self.B)
        plane = (np.hypot(2., shear) + shear)/2
        lo, hi = self.z0-self.B, self.z0+self.B
        bmin = np.sqrt(1-max(abs(lo), abs(hi))**2)
        near = np.clip(0., lo, hi)
        bmax = np.sqrt(1-near**2)
        ratio = max(self.A*bmax,self.B/bmin)/min(self.A*bmin,self.B/bmax)
        return float(plane*ratio if amplitude else 1.)

    def pull(self, theta, z, phi, derivative, amplitude):
        # Every sector center has four reflected copies. At a mirror the map is the identity.
        sector = np.floor(theta/(np.pi/2)).astype(int)
        center = (sector+.5)*(np.pi/2)
        x = (theta-center)/self.A
        v = (z-self.z0)/self.B
        w = x*x+v*v
        ids = np.flatnonzero(w < 1)
        out = [theta.copy(),z.copy(),phi.copy()]
        der = None if derivative is None else [a.copy() for a in derivative]
        if not amplitude or not len(ids):
            return *out, der
        x,v,w = x[ids],v[ids],w[ids]
        alpha = amplitude*np.where(sector[ids]%2, -1., 1.)
        b,bw,bww = self.profile(w)
        ab = self.A*self.B
        psi = 2*alpha*bw/ab
        cs,sn = np.cos(psi),np.sin(psi)
        xp,vp = cs*x-sn*v, sn*x+cs*v
        primitive = self.A*self.z0*(xp-x)+.5*ab*(xp*vp-x*v-w*psi)+alpha*b
        out[0][ids] = center[ids]+self.A*xp
        out[1][ids] = self.z0+self.B*vp
        out[2][ids] -= primitive
        if der is not None:
            dx,dv = derivative[0][ids]/self.A, derivative[1][ids]/self.B
            dw = 2*(x[:,None]*dx+v[:,None]*dv)
            dpsi = (2*alpha*bww/ab)[:,None]*dw
            der[0][ids] = self.A*(cs[:,None]*dx-sn[:,None]*dv-vp[:,None]*dpsi)
            der[1][ids] = self.B*(sn[:,None]*dx+cs[:,None]*dv+xp[:,None]*dpsi)
        return *out, der


class EllipseFamily:
    def __init__(self, specs, amplitudes):
        self.specs = np.asarray(specs, dtype=float)
        self.amplitudes = np.asarray(amplitudes, dtype=float)
        if len(self.specs) != len(self.amplitudes):
            raise ValueError("Missing ellipse amplitude")
        self.orbits = [Ellipse(row) for row in self.specs]
        intervals = sorted((o.z0-o.B,o.z0+o.B) for o in self.orbits)
        if any(a[1]>=b[0] for a,b in zip(intervals,intervals[1:])):
            raise ValueError("Separate ellipse orbits need disjoint enclosing height intervals")

    def path(self, theta,z,phi,derivative,count):
        if count != 1:
            raise ValueError("This definition has exactly one map per disjoint orbit")
        for orb,alpha in zip(self.orbits,self.amplitudes):
            theta,z,phi,derivative=orb.pull(theta,z,phi,derivative,alpha)
        yield 1,(theta,z,phi,derivative)


class EllipticFrame(MappedFrame):
    def __init__(self, source, specs, amplitudes):
        self.S=source
        self.g,self.C,self.T,self.breaks=source.g,source.C,source.T,source.breaks
        self.map=EllipseFamily(specs, amplitudes)
        self.count=1

    def archive(self,path,prior,hard):
        np.savez_compressed(path,source_frame_sha256=hard,prior_sha256=prior,
                            ellipse_specs=self.map.specs,amplitudes=self.map.amplitudes)

    @classmethod
    def load(cls,raw,prior,path):
        with np.load(path,allow_pickle=False) as f:
            for p,k in [(raw,"source_frame_sha256"),(prior,"prior_sha256")]:
                with open(p,"rb") as fd:
                    if hashlib.file_digest(fd,"sha256").hexdigest() != str(f[k]):
                        raise ValueError("Different base frame")
            return cls(Shear.load(raw,prior),f["ellipse_specs"],f["amplitudes"])
