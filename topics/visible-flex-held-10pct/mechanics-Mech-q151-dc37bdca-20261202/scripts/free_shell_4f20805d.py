"""Free full-domain Cartesian Ritz shell for material-amplitude and fixture controls.

The three displacement components, both angular parities and both hemispheres
are independent. No material patch is fixed. All generalized coordinates are
affine at every phase, and the six-row body frame is optional. Units: mm, N, MPa.
"""
from pathlib import Path
from types import SimpleNamespace
import os
import tempfile

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh, null_space

from q151_ritz import E, NU, R, W, HALF, Basis, Grid, Ritz, cap_speed, cap_slope, components, dot, forms
from ritz_tangent import reference_tangent


def grid_cache(source, location):
    dest = Path(location or tempfile.mkdtemp(prefix='q151-amplitude-grid-'))
    dest.mkdir(parents=True, exist_ok=True)
    for name in ('15391484434', '15391678210', 'joined'):
        link = dest/name
        if not link.exists():
            try:
                link.symlink_to((Path(source)/name).resolve(), target_is_directory=True)
            except FileExistsError:
                pass
    return dest


class Field:
    def jets(self, x):
        return self.grid.y0 + self.basis.apply(x)

    def position_adjoint(self, forces):
        mer = np.einsum('ruc,um->rmc', forces, self.basis.H[0], optimize=True)
        coefficients = np.einsum('rmk,rmc->mkc', self.basis.B[0], mer).ravel()
        return np.r_[coefficients, [np.vdot(forces, f[0]).real for f in self.basis.extra]]

    position_row = position_adjoint

    def jet_adjoint(self, forces):
        return self.position_adjoint(forces[0]) + self.basis.adj(forces[1:])


class FreeShell(Field):
    def __init__(self, cache, nr, nt, K, M, h_mm, scale=1., angles=None,
                 grid_dir=None, oversample=2):
        self.h, self.scale = float(h_mm), float(scale)
        if min(self.h, self.scale) <= 0:
            raise ValueError('thickness and dimension multiplier must be positive')
        self.grid_dir = grid_cache(cache, grid_dir or os.environ.get('Q151_GRID_DIR'))
        self.grid = g = Grid(self.grid_dir, nr, nt, ss=oversample)
        for name in ('y0', 'yr', 'samples'):
            setattr(g, name, getattr(g, name)*self.scale)
        self.s = s = Ritz(g, K, M, 'free', 'q151')
        self.basis = s.basis
        self.K, self.M = K, M
        self.Cm = s.Cm = E*self.h/(2*(1-NU**2))
        self.Cb = s.Cb = E*self.h**3/(24*(1-NU**2))
        self.weights = s.weights
        self.area = float(self.weights.sum())
        self.centroid = (g.y0[0]*self.weights[...,None]).sum(axis=(0,1))/self.area
        self.centered = g.y0[0]-self.centroid
        self._source, self._geom = cache, None
        self.enrichment, self.enrichment_coeff = [], {}
        def extend(label, jets):
            w = self.weights/self.area
            def inner(a,b):
                return sum(np.einsum('ruc,ruc,ru->',v,z,w) for v,z in zip(a,b))
            v = jets.copy()
            initial = np.sqrt(inner(v,v))
            coeff = np.zeros(len(self.basis.extra))
            for _ in range(2):
                for i, previous in enumerate(self.basis.extra):
                    a = inner(v,previous)
                    coeff[i] += a
                    v -= a*previous
            norm = np.sqrt(inner(v,v))
            if norm > 1e-11*max(1.,initial):
                self.enrichment.append(label)
                self.basis.extra.append(v/norm)
                coeff = np.r_[coeff,norm]
            self.enrichment_coeff[label] = coeff
        for axis, unit in enumerate(np.eye(3)):
            rot = np.cross(unit,g.y0)
            rot[0] = np.cross(unit,self.centered)
            extend(f'rigid_rotation_{axis}',rot)
        extend('revolution_minus_natural',g.yr-g.y0)
        if angles is None:
            angles = np.arange(15.,180.,15.)
        self.angles = tuple(sorted(set(float(a)%180. for a in angles if float(a)%180.)))
        for a in self.angles:
            phase, _ = g.phase(np.deg2rad(a))
            extend(f'phase_{a:g}',phase-g.y0)
        self.size = self.basis.size+len(self.basis.extra)
        s.size = self.size+2
        # An axisymmetric registration template keeps every prescribed F_alpha
        # in the same rigid frame. F_alpha = R_alpha F0(u-alpha) gives the
        # same zero cross moment against Y_rev by change of angular variable.
        _,_,_,rev_jac = forms(g.yr)
        rev_w = rev_jac*g.w[:,None]*(2*np.pi/g.nt)
        self.registration_weights = rev_w/rev_w.sum()
        self.registration_template = g.yr[0]-(self.registration_weights[...,None]*g.yr[0]).sum(axis=(0,1))
        self.gauge = self.pose_rows(rev_w, g.yr[0])
        self.rings = np.argsort(abs(g.d-HALF))[:2]
        if set(g.side[self.rings]) != {-1,1}:
            raise ValueError('equator needs one Gauss latitude per hemisphere')
        u = g.u
        er = np.stack((np.cos(u),np.sin(u),np.zeros_like(u)),axis=-1)
        fields = []
        for trig in (np.cos,np.sin):
            f = np.zeros_like(g.y0[0])
            f[self.rings] = er*(2*trig(2*u)/(len(u)*len(self.rings)))[:,None]
            fields.append(f)
        self.observables = np.array([self.position_adjoint(f) for f in fields])
        self.natural_observables = np.array([np.vdot(f,g.y0[0]).real for f in fields])
        self.natural_C = float(self.natural_observables[0])
        self._reference = None

    def frame(self,density):
        w = self.weights*np.broadcast_to(density,self.weights.shape)
        return self.pose_rows(w,self.grid.y0[0])

    def pose_rows(self,w,p):
        if w.sum() <= 0:
            raise ValueError('pose frame needs nonzero reference area')
        w = w/w.sum()
        v = p-(w[...,None]*p).sum(axis=(0,1))
        fields = [w[...,None]*a for a in np.eye(3)]
        fields += [w[...,None]*np.cross(a,v) for a in np.eye(3)]
        return np.asarray([self.position_adjoint(f) for f in fields])

    def enrichment_seed(self,label):
        x = np.zeros(self.size)
        c = self.enrichment_coeff[label]
        x[self.basis.size:self.basis.size+len(c)] = c
        return x

    def phase_seed(self,angle_deg):
        angles = np.r_[0.,self.angles,180.]
        a = angle_deg%180.
        i = np.searchsorted(angles,a,side='right')-1
        lo,hi = angles[i:i+2]
        def seed(deg):
            return (np.zeros(self.size) if deg in (0.,180.)
                    else self.enrichment_seed(f'phase_{deg:g}'))
        w = (a-lo)/(hi-lo)
        return (1-w)*seed(lo)+w*seed(hi)

    def projected_equator(self,alpha_rad):
        ca,sa = np.cos(2*alpha_rad),np.sin(2*alpha_rad)
        rotate = np.array([[ca,sa],[-sa,ca]])
        return rotate@self.natural_observables, rotate@self.observables

    def forms_at(self,y):
        a,b,n,jac = forms(y)
        e = np.asarray([(v-v0)/2 for v,v0 in zip(a,self.s.a)])
        k = np.asarray([v-v0 for v,v0 in zip(b,self.s.b)])
        return n,jac,e,k

    def energy_gradient(self,x):
        y = self.jets(x)
        n,jac,e,k = self.forms_at(y)
        wm,S = self.s.invariant(e,self.Cm)
        wb,B = self.s.invariant(k,self.Cb)
        sv,bv = ([v[...,None] for v in m] for m in (S,B))
        p,q,r,s,t = y[1:]
        gn = bv[0]*r+2*bv[1]*s+bv[2]*t
        gc = (gn-dot(gn,n)[...,None]*n)/np.maximum(jac,1e-18)[...,None]
        f = np.stack((sv[0]*p+sv[1]*q+np.cross(q,gc),
                      sv[1]*p+sv[2]*q+np.cross(gc,p),bv[0]*n,2*bv[1]*n,bv[2]*n))
        return float(wm.sum()+wb.sum()), self.basis.adj(f)

    def hessian_action(self,x):
        """Return the analytic second variation, including geometric stiffness."""
        y = self.jets(x)
        n,jac,e,k = self.forms_at(y)
        sv = [a[...,None] for a in self.s.invariant(e,self.Cm)[1]]
        bv = [a[...,None] for a in self.s.invariant(k,self.Cb)[1]]
        p,q,r,s,t = y[1:]
        j = np.maximum(jac,1e-18)[...,None]
        gn = bv[0]*r+2*bv[1]*s+bv[2]*t
        ng = dot(gn,n)[...,None]
        gc = (gn-ng*n)/j
        def action(v):
            _,dp,dq,dr,ds,dt = self.basis.apply(v)
            dc = np.cross(dp,q)+np.cross(p,dq)
            dj = dot(n,dc)[...,None]
            dn = (dc-n*dj)/j
            de = (dot(p,dp),(dot(p,dq)+dot(q,dp))/2,dot(q,dq))
            dk = [dot(dn,w)+dot(n,dw) for w,dw in zip((r,s,t),(dr,ds,dt))]
            dsig = [a[...,None] for a in self.s.invariant(de,self.Cm)[1]]
            dm = [a[...,None] for a in self.s.invariant(dk,self.Cb)[1]]
            dgn = dm[0]*r+2*dm[1]*s+dm[2]*t+bv[0]*dr+2*bv[1]*ds+bv[2]*dt
            dng = (dot(dgn,n)+dot(gn,dn))[...,None]
            dgc = (dgn-dng*n-ng*dn-gc*dj)/j
            f = np.stack((dsig[0]*p+dsig[1]*q+sv[0]*dp+sv[1]*dq+np.cross(dq,gc)+np.cross(q,dgc),
                          dsig[1]*p+dsig[2]*q+sv[1]*dp+sv[2]*dq+np.cross(dgc,p)+np.cross(gc,dp),
                          dm[0]*n+bv[0]*dn,2*(dm[1]*n+bv[1]*dn),dm[2]*n+bv[2]*dn))
            return self.basis.adj(f)
        return action

    def strains(self,x):
        y = self.jets(x)
        _,jac,e,k = self.forms_at(y)
        wm = self.s.invariant(e,self.Cm)[0].sum()
        wb = self.s.invariant(k,self.Cb)[0].sum()
        def extrema(f):
            a,b,c = f
            ai = self.s.ai
            mid = (ai[0]*a+2*ai[1]*b+ai[2]*c)/2
            disc = np.sqrt(np.maximum(mid**2-self.s.detai*(a*c-b*b),0))
            return float((mid-disc).min()),float((mid+disc).max())
        middle = extrema(e)
        g = self.grid
        outward_sign = g.side*np.where(g.dq<0,-1.,1.)
        # b_ij=n.X_ij gives a(z)=a-2zb at signed normal offset z.
        offset = (self.h/2*outward_sign)[:,None]
        outer,inner = extrema(e-offset*k),extrema(e+offset*k)
        diff = y[0]-g.yr[0]
        covariance = np.einsum('ruc,rud,ru->cd',self.registration_template,y[0],
                               self.registration_weights)
        registration_values = np.linalg.eigvalsh((covariance+covariance.T)/2)
        return dict(membrane_J=float(wm/1000),bending_J=float(wb/1000),total_J=float((wm+wb)/1000),
                    registration_min_eigen_mm2=float(registration_values[0]),
                    mid_min=middle[0],mid_max=middle[1],mid_abs=max(map(abs,middle)),
                    surface_abs=max(map(abs,outer+inner)),exterior_min=outer[0],exterior_max=outer[1],
                    interior_min=inner[0],interior_max=inner[1],
                    min_area_ratio=float(np.min(jac*np.sqrt(self.s.detai))),
                    rms_distance_B_mm=float(np.sqrt(np.sum(self.weights*dot(diff,diff))/self.area)))

    def sample(self,chart,q,u,side):
        """Same affine coordinate system, on any independent chart tensor grid."""
        from q151_geometry import Q151Geometry
        if self._geom is None:
            self._geom = Q151Geometry.from_cache(self._source)
        geom = self._geom
        q,u = np.asarray(q,float),np.asarray(u,float)
        if chart=='shoulder':
            d,dq,dd = HALF-q,-np.ones_like(q),np.zeros_like(q)
        elif chart=='cap':
            d = np.array([quad(cap_speed,0,v,epsabs=1e-14)[0] for v in q])
            dq = cap_speed(q)
            z = q/R
            dd = cap_slope(q)*W*(30-60*z**2+30*z**4)/(16*R*dq)
        else:
            raise ValueError('unknown material chart')
        fac = side*np.pi/(2*HALF)
        g = SimpleNamespace(q=q,u=u,d=d,dq=dq,dqq=dd,side=np.full_like(q,side),
                            polar=np.pi/2+fac*(d-HALF),polq=fac*dq,polqq=fac*dd)
        basis = Basis(g,(np.ones_like(q),np.zeros_like(q),np.zeros_like(q)),self.K,self.M)
        scale = self.scale*150/geom.height
        g.y0 = np.asarray(geom.jets(chart,q,u,side=side))*scale
        raw_spectrum = None
        for label in self.enrichment:
            if label.startswith('rigid_rotation_'):
                axis = np.eye(3)[int(label.split('_')[-1])]
                raw = np.cross(axis,g.y0)
                raw[0] = np.cross(axis,g.y0[0]-self.centroid)
            elif label=='revolution_minus_natural':
                raw = np.asarray(geom.jets(chart,q,u,side=side,reference='revolution'))*scale-g.y0
            else:
                a = np.deg2rad(float(label.split('_')[-1]))
                if raw_spectrum is None:
                    count = self.grid.nt*self.grid.ss
                    angles = np.arange(count)*2*np.pi/count
                    original = np.asarray(geom.jets(chart,q,angles,side=side))*scale
                    raw_spectrum = np.fft.fft(components(original,angles),axis=2)/count
                    frequency = np.fft.fftfreq(count,1/count)
                exp = np.exp(1j*frequency[:,None]*(u-a)[None,:])
                shifted = np.einsum('drkc,ku->druc',raw_spectrum,exp,optimize=True).real
                raw = components(shifted,u,True)-g.y0
            c = self.enrichment_coeff[label]
            for i,field in enumerate(basis.extra):
                raw -= c[i]*field
            basis.extra.append(raw/c[-1])
        sample = Field()
        sample.grid,sample.basis,sample.size = g,basis,self.size
        return sample

    def reference_stiffness(self):
        if self._reference is None:
            self._reference = reference_tangent(self.s,np.zeros(self.s.size),np.arange(2,self.s.size))
        return self._reference

    def whitener(self,gauge=None):
        H = self.reference_stiffness()
        q = (np.eye(self.size) if gauge is None else
             null_space(np.asarray(gauge)/np.linalg.norm(gauge,axis=1)[:,None]))
        ht = q.T@H@q
        value,vec = eigh((ht+ht.T)/2)
        clipped=np.maximum(value,max(1e-10,value[-1]*1e-13))
        self.last_whitened_min=float(np.min(value/clipped))
        return (q@vec)/np.sqrt(clipped)
