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
    def __init__(self, field, exterior_sign, weights):
        self.field, self.sign, self.weights = field, exterior_sign, weights

    def contribution(self, x, rotation, translation, centers, radius, penalty, stats):
        field = self.field
        jets = field.jets(x)
        surf, n, jac, offset = skin(jets, self.sign, stats['h_mm'])
        rotated = surf@rotation.T
        lab = rotated+translation
        grad_lab = np.zeros_like(lab)
        energy = 0.
        moment, resultant = np.zeros(3), np.zeros(3)
        center_derivative = np.zeros(2)
        for i, center in enumerate(centers):
            vector = lab-center
            distance = np.linalg.norm(vector, axis=-1)
            overlap = np.maximum(radius-distance, 0.)
            active = (overlap > 0) & (self.weights > 0)
            if not np.any(active):
                continue
            measure, delta = self.weights[active], overlap[active]
            density = penalty*delta
            unit = vector[active] / np.maximum(distance[active,None], 1.e-16)
            force_gradient = -(measure*density)[:,None]*unit
            grad_lab[active] += force_gradient
            center_derivative[i] -= SIGNS[i]*np.sum(force_gradient[:,1])
            moment += np.cross(rotated[active],force_gradient).sum(axis=0)
            resultant += force_gradient.sum(axis=0)
            energy += .5*np.dot(measure*density,delta)
            rec = stats['fingers'][i]
            rec['active_area_mm2'] += float(measure.sum())
            rec['active_nodes'] += int(active.sum())
            if delta.max() > rec['peak_overlap_mm']:
                r,u = np.unravel_index(np.argmax(np.where(active,overlap,-1.)),overlap.shape)
                grid = field.grid
                rec['peak_overlap_mm'] = float(delta.max())
                rec['peak_material'] = dict(chart='shoulder' if grid.dq[r]<0 else 'cap',
                                            side=int(grid.side[r]),q=float(grid.q[r]),u=float(grid.u[u]))
                rec['current_skin_body_mm'] = surf[r,u].tolist()
            rec['pressure_normal_force_N'] += float(measure@density)
        grad = np.zeros(field.size)
        if grad_lab.any():
            g = grad_lab@rotation
            # d(normalized(p x q)) = (I-nn.T)d(p x q)/|p x q|.
            c = offset[...,None]*(g-(g*n).sum(-1)[...,None]*n)/np.maximum(jac[...,None],1.e-16)
            f = np.zeros_like(jets)
            f[0],f[1],f[2] = g,np.cross(jets[2],c),np.cross(c,jets[1])
            grad = field.jet_adjoint(f)
        return energy, grad, center_derivative, moment, resultant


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
            f = shell.sample('shoulder', q, u, side)
            _, _, jac, _ = skin(f.grid.y0, -side, shell.h)
            self.bands.append(Band(f, -side, jac*w[:,None]*(2*np.pi/angular_nodes)))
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
