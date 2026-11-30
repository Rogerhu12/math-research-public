"""Angular controls of the actual finite periodic Hermite Cauchy bands.

Each column is a true position, radial-velocity or radial-acceleration profile.
The product with the angular mode is sampled with its first two derivatives
at every shared knot. All subsequent reads use that single Hermite surface.
"""
import numpy as np
from scipy.interpolate import BPoly

from r935_shared_cartesian_hermite_field_for_cauchy_circle_data import ChainOfRings


class AngularControls:
    def __init__(self, field, coeff, max_frequency, translation_scale):
        self.field = field
        self.frequency = int(max_frequency)
        self.translation_scale=float(translation_scale)
        if not np.isfinite(self.translation_scale) or self.translation_scale<=0.:
            raise ValueError('a positive finite length is required for the Cartesian ring displacements')
        angular_knots = np.linspace(0.,2*np.pi,field.count+1)
        angles = angular_knots[:-1]
        shape = (len(field.rings), 3, field.count, 3, 3)
        c = np.asarray(coeff, float).reshape(shape)
        if not 0 <= self.frequency < field.count // 2:
            raise ValueError('unsupported angular frequency at these Hermite knots')
        self.labels = []
        vectors = []
        for r in range(len(field.rings)):
            for trace in range(3):
                for k in range(self.frequency + 1):
                    for mode in ('constant',) if k == 0 else ('cos', 'sin'):
                        if k == 0:
                            w, a, b = np.ones_like(angles), np.zeros_like(angles), np.zeros_like(angles)
                        elif mode == 'cos':
                            w, a = np.cos(k * angles), -k * np.sin(k * angles)
                            b = -k * k * w
                        else:
                            w, a = np.sin(k * angles), k * np.cos(k * angles)
                            b = -k * k * w
                        d = np.zeros_like(c)
                        h = c[r, trace]
                        d[r, trace, :, 0] = w[:, None] * h[:, 0]
                        d[r, trace, :, 1] = w[:, None] * h[:, 1] + a[:, None] * h[:, 0]
                        d[r, trace, :, 2] = w[:, None] * h[:, 2] + 2*a[:, None]*h[:, 1] + b[:, None]*h[:, 0]
                        self.labels.append((r, trace, k, mode))
                        vectors.append(d.reshape(field.size, 3))
            # On a constrained circle this translates only its position. Its local
            # two tangents, mixed derivative and second fundamental form stay fixed.
            # Between circles the shared radial Hermite field supplies every derivative.
            for axis in range(3):
                d=np.zeros_like(c)
                d[r,0,:,0,axis]=self.translation_scale
                self.labels.append((r,-1,axis,'translate'))
                vectors.append(d.reshape(field.size,3))
        self.controls = np.stack(vectors)
        self.size = len(self.labels)
        self._angle = []
        for r in range(len(field.rings)):
            blocks = self.controls.reshape(self.size, *shape)[:, r]
            block = 3 * (1 + 2*self.frequency) + 3
            first = r * block
            last = first + block
            values = blocks[first:last].transpose(2, 3, 1, 0, 4)
            self._angle.append((slice(first,last), BPoly.from_derivatives(angular_knots, np.concatenate([values, values[:1]]))))
        self.center = np.asarray([float(kind == 'constant') for _, _, _, kind in self.labels])
        self.identity_debit = float(np.max(abs(self.coefficients(self.center) - coeff)))

    def coefficients(self, weights):
        return np.einsum('k,kjc->jc', weights, self.controls)

    def _radial(self, i, y):
        f = self.field
        if isinstance(f, ChainOfRings):
            selected = (y >= f.knots[i]) & (y <= f.knots[i+2])
            use = slice(3*i, 3*i+3)
            return selected, [f.radial_fields(y[selected], nu=j)[:,use] for j in range(3)]
        center, width = f.rings[i], f.widths[i]
        selected = abs(y - center) < width
        d = y[selected] - center
        u = abs(d)/width
        v = (1-u)**3 * (1+3*u+6*u*u)
        vy = -30*u*u*(1-u)**2*np.sign(d)/width
        vyy = -60*u*(1-u)*(1-2*u)/width**2
        return selected, [np.stack(group,axis=1) for group in
                          ((v, d*v, .5*d*d*v), (vy,v+d*vy,d*v+.5*d*d*vy),
                           (vyy,2*vy+d*vyy,v+2*d*vy+.5*d*d*vyy))]

    def jets(self, y, p, count=6):
        y,p = np.broadcast_arrays(np.asarray(y,float), np.asarray(p,float))
        if count not in (1,3,6):
            raise ValueError('jet count must be 1, 3 or 6')
        y=y.ravel();p=np.remainder(p.ravel(),2*np.pi)
        z=np.zeros((len(y), self.size, count, 3))
        orders=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))[:count]
        for i,(columns, angle) in enumerate(self._angle):
            mask, radial = self._radial(i,y)
            if not np.any(mask):
                continue
            a=[angle(p[mask],nu=k) for k in range(max(b for _,b in orders)+1)]
            for j,(qr,qa) in enumerate(orders):
                z[mask,columns,j] = np.einsum('nj,njkc->nkc',radial[qr],a[qa])
        return z

    def balance_translations(self,weights,bound):
        """Minimize integrated squared radial jerk of this finite displacement over ring translations."""
        w=np.array(weights,float,copy=True)
        if not isinstance(self.field,ChainOfRings):
            return w,None
        co=self.coefficients(w)
        tau=2*np.pi
        mean=np.stack([a.integrate(0.,tau)/tau for a in self.field.interpolants(co)])
        zero=np.zeros((1,3,3));data=np.concatenate((zero,mean,zero))
        h=np.diff(self.field.knots);C,V,L=np.moveaxis(data,1,0)
        r=np.diff(C,axis=0)-.5*h[:,None]*(V[:-1]+V[1:])-(h*h/12.)[:,None]*(L[:-1]-L[1:])
        # Proportionality to h^5 follows from the exact S5''' square integral.
        residual=(h**5/np.sum(h**5))[:,None]*np.sum(r,axis=0)
        shifts=np.cumsum(residual-r,axis=0)
        end=shifts[-1].copy();move=shifts[:-1]
        inc=np.zeros_like(w)
        for j,(ring,_,axis,kind) in enumerate(self.labels):
            if kind=='translate':inc[j]=move[ring,axis]/self.translation_scale
        pos=inc>0.;neg=inc<0.;factor=1.
        if np.any(pos):factor=min(factor,float(np.min((bound-w[pos])/inc[pos])))
        if np.any(neg):factor=min(factor,float(np.min((-bound-w[neg])/inc[neg])))
        factor=max(0.,factor)
        new=w+factor*inc
        cost=lambda z:float(720*tau*np.sum(np.sum(z*z,axis=1)/h**5))
        return new,dict(optimal_constant_translations=move.tolist(),right_clamp_debit=end.tolist(),used_fraction=factor,
            zero_mode_jerk_before=cost(r),zero_mode_jerk_optimum=cost(residual),
            zero_mode_jerk_after=cost(r+factor*(residual-r)))

    def check(self,y,p,direction):
        coef=self.coefficients(direction)
        reference=self.field.value(y,p,coef).reshape(-1,6,3)
        actual=np.einsum('nkic,k->nic',self.jets(y,p),direction)
        return float(np.max(abs(actual-reference)))
