"""Localized physical deformations for the torus, in its existing world coordinates before material registration."""
import numpy as np
from scipy.sparse import csr_matrix
from coupled_quotient import physical
from new_coordinate import clock
from projected_station import ProjectedStation


class PeriodicBumps:
    def __init__(self, centers, concentration):
        self.centers = np.asarray(centers, float)
        self.concentration = np.broadcast_to(concentration, len(self.centers)).copy()
        if np.any(self.concentration <= 0):
            raise ValueError('positive concentration required')
        self.size = len(self.centers)

    def jets(self, sites):
        angle = 2*np.pi*(np.asarray(sites)[:, None, :] - self.centers[None, :, :])
        c, s = np.cos(angle), np.sin(angle)
        a = self.concentration[None, :]
        y = np.exp(-a*np.sum(1-c, axis=2))
        dx, dy = [-2*np.pi*a*s[:, :, j] for j in (0,1)]
        xx, yy = [-(2*np.pi)**2*a*c[:, :, j] for j in (0,1)]
        return {(0,0): y, (1,0): y*dx, (0,1): y*dy,
                (2,0): .5*y*(dx**2+xx), (1,1): y*dx*dy, (0,2): .5*y*(dy**2+yy)}


class PhysicalBumpStation(ProjectedStation):
    """All additional directions are actual world fields. The already registered chart stays fixed."""
    def ray_rows(self, sites, vectors):
        q, J = self.chart(sites)
        W, V = self.columns(q)
        e = np.einsum('pij,pj->pi', J, vectors)
        ray = np.einsum('pa,pai->pi', e, W[:,1:3])
        d = 2*np.einsum('pa,pahi,pi->ph', e, V[:,1:3], ray)
        # Different sites have different loads. Do not construct a dense temporal zero block.
        rows, cols, vals = [], [], []
        k = self.b.size
        for node, weight in clock(self.t, self.nt):
            rows.append(np.repeat(np.arange(len(d)), 3*k))
            cols.append(np.tile(5*k*node+np.arange(3*k), len(d)))
            vals.append((weight*d).ravel())
        return csr_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),
                          shape=(len(d),self.nt*5*k))

    def directional_gram(self, sites, C):
        q, J = self.chart(sites)
        W, V = self.actual_direction(q, C)
        A = J.swapaxes(1,2) @ W[:,1:3]
        dA = J.swapaxes(1,2) @ V[:,1:3]
        g = dA @ A.swapaxes(1,2)
        return g + g.swapaxes(1,2)


def select_centers(material_points, severity, counts=(9,9), concentrations=(3.,12.)):
    """Use the most strained points, with periodic separation at each spatial scale."""
    z = np.mod(material_points,1.)
    order = np.argsort(-np.asarray(severity), kind='stable')
    result, rates = [], []
    for requested, rate in zip(counts, concentrations):
        chosen = []
        distance = .18*np.sqrt(3./rate)
        for i in order:
            delta = (z[chosen]-z[i]+.5)%1.-.5
            if len(chosen) and np.min(np.linalg.norm(delta,axis=1)) < distance:
                continue
            chosen.append(i)
            if len(chosen)==requested:
                break
        result.extend(z[chosen]); rates.extend([rate]*len(chosen))
    return np.asarray(result),np.asarray(rates)
