"""Frictionless sphere contact with the current exterior of a nonlinear shell.

Units are mm, N, MPa. Area is natural midsurface area. Each pressure is a
one-sided numerical penalty and each center has only its own normal spring.
"""
import numpy as np
from q151_ritz import L

SIGNS = np.array([1., -1.])


def rotate_z(points, angle):
    c, s = np.cos(angle), np.sin(angle)
    out = np.empty_like(points)
    out[..., 0] = c*points[..., 0] - s*points[..., 1]
    out[..., 1] = s*points[..., 0] + c*points[..., 1]
    out[..., 2] = points[..., 2]
    return out


def skin(jets, sign, h):
    cross = np.cross(jets[1], jets[2])
    jac = np.linalg.norm(cross, axis=-1)
    n = cross / np.maximum(jac[..., None], 1e-16)
    z = np.broadcast_to(np.asarray(sign)*h/2, jac.shape)
    return jets[0]+z[..., None]*n, n, jac, z


class Band:
    """Exact broad phase; integral nodes stay fixed throughout the solve."""
    def __init__(self, field, exterior_sign, weights):
        b,g = field.basis,field.grid
        self.size,self.coeff_shape,self.nbase = field.size,b.shape,b.size
        self.B,self.H = b.B[:2],b.H[:2]
        self.ref = g.y0[:3].copy()
        self.extra = [np.stack([f[j] for f in b.extra],axis=-1) for j in range(3)]
        self.weights = weights
        self.sign = np.broadcast_to(exterior_sign,weights.shape)
        self.q,self.u,self.side,self.dq = g.q,g.u,g.side,g.dq
        self.anchor_x = np.zeros(field.size)
        self.anchor_pos = self.ref[0]
        self.harmonic_bound = abs(self.B[0]).max(axis=0)*abs(self.H[0]).max(axis=0)[:,None]
        self.extra_bound = np.sqrt((self.extra[0]**2).sum(axis=2)).max(axis=(0,1))

    def candidates(self,x,centers,radius,h):
        dc = x-self.anchor_x
        dz = dc[:self.nbase].reshape(self.coeff_shape)
        bound = float(np.sum(self.harmonic_bound*np.linalg.norm(dz,axis=-1))
                      +abs(dc[self.nbase:])@self.extra_bound)
        if bound>4.:
            z = x[:self.nbase].reshape(self.coeff_shape)
            mer = np.einsum('rmk,mkc->rmc',self.B[0],z)
            pos = self.ref[0]+np.einsum('rmc,um->ruc',mer,self.H[0],optimize=True)
            pos += self.extra[0]@x[self.nbase:]
            self.anchor_pos,self.anchor_x = pos,x.copy()
            bound=0.
        # Triangle bounds include all displacement and the full exterior offset.
        reach = radius+h/2+bound+1.e-8
        inside = np.zeros(self.weights.shape,dtype=bool)
        for center in centers:
            delta = self.anchor_pos-center
            inside |= np.einsum('ruc,ruc->ru',delta,delta)<=reach**2
        return np.nonzero(inside & (self.weights>0))

    def contribution(self,x,rotation,translation,centers,radius,penalty,stats):
        centers_body = (centers-translation)@rotation
        ri,ui = self.candidates(x,centers_body,radius,stats['h_mm'])
        grad,gd,moment,resultant = np.zeros_like(x),np.zeros(2),np.zeros(3),np.zeros(3)
        if not len(ri):
            return 0.,grad,gd,moment,resultant
        z = x[:self.nbase].reshape(self.coeff_shape)
        matrices,extras,jets = [],[],[]
        for j,(a,b) in enumerate(((0,0),(1,0),(0,1))):
            mat = self.B[a][ri]*self.H[b][ui,:,None]
            extra = self.extra[j][ri,ui]
            val = np.einsum('amk,mkc->ac',mat,z,optimize=True)
            val += extra@x[self.nbase:]
            matrices.append(mat)
            extras.append(extra)
            jets.append(self.ref[j,ri,ui]+val)
        X,p,q = jets
        cross = np.cross(p,q)
        jac = np.maximum(np.linalg.norm(cross,axis=-1),1.e-16)
        n = cross/jac[:,None]
        offset = self.sign[ri,ui]*stats['h_mm']/2
        surf = X+offset[:,None]*n
        rotated = surf@rotation.T
        lab = rotated+translation
        energy = 0.
        lab_gradient = np.zeros_like(lab)
        for i,center in enumerate(centers):
            vec = lab-center
            distance = np.linalg.norm(vec,axis=-1)
            delta = radius-distance
            active = np.flatnonzero(delta>0)
            if not len(active):
                continue
            r,u = ri[active],ui[active]
            w = self.weights[r,u]
            overlap = delta[active]
            load = penalty*w*overlap
            f = -load[:,None]*vec[active]/np.maximum(distance[active,None],1.e-16)
            lab_gradient[active] += f
            resultant += f.sum(axis=0)
            moment += np.cross(rotated[active],f).sum(axis=0)
            gd[i] -= SIGNS[i]*f[:,1].sum()
            energy += .5*(load@overlap)
            rec = stats['fingers'][i]
            rec['active_area_mm2'] += float(w.sum())
            rec['active_nodes'] += len(active)
            rec['pressure_normal_force_N'] += float(load.sum())
            j = int(np.argmax(overlap))
            if overlap[j]>rec['peak_overlap_mm']:
                rr,uu = r[j],u[j]
                rec['peak_overlap_mm'] = float(overlap[j])
                rec['peak_material'] = dict(chart='shoulder' if self.dq[rr]<0 else 'cap',
                                            side=int(self.side[rr]),q=float(self.q[rr]),u=float(self.u[uu]))
                rec['current_skin_body_mm'] = surf[active[j]].tolist()
        if np.any(lab_gradient):
            g = lab_gradient@rotation
            c = offset[:,None]*(g-(g*n).sum(-1)[:,None]*n)/jac[:,None]
            base = grad[:self.nbase].reshape(self.coeff_shape)
            for mat,extra,f in zip(matrices,extras,(g,np.cross(q,c),np.cross(c,p))):
                base += np.einsum('amk,ac->mkc',mat,f,optimize=True)
                grad[self.nbase:] += np.einsum('ace,ac->e',extra,f,optimize=True)
        return energy,grad,gd,moment,resultant


class Contact:
    def __init__(self, shell, radial_panels, angular_nodes, radius=10.):
        if angular_nodes%4 or radial_panels < 1 or radius<=0:
            raise ValueError('invalid contact grid or radius')
        self.shell, self.radius = shell, radius
        g = shell.grid
        # Split on an existing shoulder panel edge, so area is neither doubled
        # nor omitted; all caps and farther shoulders still participate.
        qmax = min(L,np.ceil(.30*g.nr/L)*L/g.nr)
        near = (g.dq < 0) & (g.q < qmax)
        sign = (g.side*np.where(g.dq<0,-1.,1.))[:,None]
        self.bands = [Band(shell, sign, shell.weights*(~near)[:,None])]
        nodes, weights = np.polynomial.legendre.leggauss(3)
        edges = np.linspace(0., qmax, radial_panels+1)
        q = ((edges[:-1,None]+edges[1:,None])/2+np.diff(edges)[:,None]*nodes/2).ravel()
        w = (np.diff(edges)[:,None]*weights/2).ravel()
        u = np.arange(angular_nodes)*2*np.pi/angular_nodes
        for side in (1,-1):
            # Fixed angular tiles bound construction memory without changing
            # any node or its quadrature weight. Only the sum order changes.
            tile = 256 if len(q)*len(u)>150_000 else len(u)
            for first in range(0,len(u),tile):
                f = shell.sample('shoulder',q,u[first:first+tile],side)
                jac = np.linalg.norm(np.cross(f.grid.y0[1],f.grid.y0[2]),axis=-1)
                self.bands.append(Band(f,-side,jac*w[:,None]*(2*np.pi/angular_nodes)))
                del f,jac
        eq = shell.sample('shoulder', [0.], [np.pi/2,3*np.pi/2], 1)
        p, _, _, _ = skin(eq.grid.y0,-1,shell.h)
        self.rest_centers = p[0].copy()
        self.rest_centers[:,1] += SIGNS*radius
        self.short_axis_skin_width_mm = float(p[0,0,1]-p[0,1,1])

    def value(self, x, angle, d, penalty, pose_rotation=None, translation=None):
        rotation = rotate_z(np.eye(3),angle).T
        if pose_rotation is not None:
            rotation = pose_rotation@rotation
        translation = np.zeros(3) if translation is None else translation
        centers = self.rest_centers.copy()
        centers[:,1] += SIGNS*d
        finger = dict(active_area_mm2=0.,active_nodes=0,peak_overlap_mm=0.,
                      pressure_normal_force_N=0.)
        stats = dict(h_mm=self.shell.h,fingers=[finger.copy(), finger.copy()])
        energy = 0.
        moment, resultant = np.zeros(3), np.zeros(3)
        grad, gd = np.zeros_like(x), np.zeros(2)
        for band in self.bands:
            e,g,c,m,f = band.contribution(x,rotation,translation,centers,self.radius,penalty,stats)
            energy += e
            grad += g
            gd += c
            moment += m
            resultant += f
        for i, f in enumerate(stats['fingers']):
            f['outward_center_force_N'] = float(-gd[i])
            f['center_travel_mm'] = float(d[i])
        stats['pose_moment_Nmm'] = moment.tolist()
        stats['pose_force_N'] = resultant.tolist()
        return energy, grad, gd, float(moment[2]), stats
