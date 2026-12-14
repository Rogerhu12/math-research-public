"""Change both convex return cores while rebuilding their true rolling fillets.

All reported inequalities are samples. In particular contour sampling does not
exclude a second contact branch, and this calculation proves no reach bound.
"""
import json
import os
from pathlib import Path

import numpy as np
from scipy.linalg import eigh, svdvals
from scipy.sparse.linalg import splu
from scipy.stats import qmc

from r940_register_a_whole_spindle_complement_on_its_actual_two_body_rolling_receiver import (
    R, R2, Receiver, dot, norm, unit,
)
from r940_pull_the_true_spindle_receiver_back_by_a_global_unwrapped_material_diffeomorphism import global_axis
from r940_test_the_short_spindle_receivers_by_independent_world_functions_on_their_complete_disks import (
    S, V, basis, boundary_jets, factors, rays, spindle,
)
from r940_balance_the_harmonic_disk_clocks_and_area_measures_of_three_short_physical_receivers import (
    boundary, local, material, mesh, radial, stiffness, transition,
)
from r940_match_the_complete_boundary_response_matrices_of_three_short_spindle_disks import harmonic_traces


class RectangularCore:
    """A box plus a horizontal-normal disk in the xz plane."""
    def __init__(self, center, disk_radius, x_width, y_width, z_width):
        self.center = center
        self.radius = disk_radius
        self.widths = np.array([x_width, y_width, z_width])

    def residual(self, points):
        relative = points - [self.center, 0., 0.]
        residual = np.sign(relative) * np.maximum(abs(relative) - self.widths, 0.)
        length = np.hypot(residual[:, 0], residual[:, 2])
        scale = np.maximum(0., 1 - self.radius / np.maximum(length, 1.e-16))
        residual[:, 0] *= scale
        residual[:, 2] *= scale
        return residual


class TwoBodySurface(Receiver):
    def __init__(self, a, core):
        self.core = core
        super().__init__(a, 1.)

    def dplate(self, points):
        return self.core.residual(points)

    def seam_margin(self):
        if self.nn is None:
            return float('nan')
        # In the inherited construction the first and last of 101 normals
        # at a common center are the two active normals of the inflated bodies.
        normals = self.n.reshape(-1, 101, 3)
        first = (self.d + R) * normals[:, 0]
        second = (R2 + R) * normals[:, -1]
        chord = second - first
        fraction = np.clip(-dot(first, chord) / np.maximum(dot(chord, chord), 1.e-20), 0., 1.)
        return float(np.min(norm(first + fraction[:, None] * chord)) - 2*R)


def hard_centers(a):
    v, fraction = np.meshgrid(np.linspace(0., V, 111), np.linspace(0., 1., 127))
    v, fraction = v.ravel(), fraction.ravel()
    X, ds, dv = spindle(a, S(v) * fraction, v)
    return X + R * unit(np.cross(ds, dv))


def candidates(a, sigma, bank):
    old_center = sigma * a * np.cos(1.70 / a)
    old_radius = sigma * (np.sqrt(1.12**2 - (a*np.sin(1.70/a))**2) - R2)
    yield [old_center, old_radius, 0., 0., 0.]
    # Vary shape and placement separately on each disk. Rectangular side
    # lengths may vanish; the fixed positive disk and the .225 parallel remain.
    seeds = np.array([
        [-.12,-.16,.12,0.,.22], [-.16,-.17,.25,.005,.09],
        [.08,-.18,.10,0.,.32], [0.,-.30,.20,.012,.36],
        [-.14,-.27,.04,.035,.40], [.10,-.08,.03,.012,.29],
        [0.,-.05,.05,0.,0.], [-.08,-.05,.07,0.,.08],
        [.04,-.06,.03,0.,.08], [-.04,-.09,.10,0.,.11],
        [0.,-.12,.01,.025,.26], [-.04,-.10,.16,0.,.04],
    ])
    sobol = qmc.Sobol(5, scramble=True, seed=85257+bank)
    trial = sobol.random_base2(6)
    bounds = np.array([[-.27,.24],[-.36,.10],[0.,.40],[0.,.125],[0.,.52]])
    for row in np.vstack([seeds, bounds[:,0] + trial * (bounds[:,1]-bounds[:,0])]):
        yield [old_center+row[0], old_radius+row[1], *row[2:]]


class Quadrature:
    def __init__(self, a, level):
        self.n, self.w = rays(a, level)
        _, self.grad = basis(self.n, 5)
        b, bd, wt = boundary_jets(a, 2*level)
        val, grad = basis(b, 5)
        self.trace = val
        self.flux = wt[:,None] * np.einsum('ni,nib->nb', bd, grad)
        radial.radius = boundary
        material.twist = transition
        r, t, _, self.faces = mesh(level, 4*level)
        self.free, self.bdy = np.flatnonzero(r<1), np.flatnonzero(r==1)
        self.s, self.v, _ = radial.coords(r,t)
        self.labels = harmonic_traces(len(self.bdy), 12)[:,1:]

    def evaluate(self, obj):
        X, N, _ = obj.surface(self.n)
        cosine = dot(self.n, N)
        if min(cosine) <= 0:
            raise ValueError('negative radial projection')
        tangents = self.grad - N[:,:,None] * np.einsum('ni,nib->nb',N,self.grad)[:,None,:]
        matrix = (tangents*np.sqrt(self.w/cosine)[:,None,None]).reshape(-1, tangents.shape[-1])
        energy = matrix.T @ matrix
        area = float(self.w @ (norm(X)**2 / cosine))
        labels = self.labels
        X = obj.surface(unit(global_axis(obj, self.s, self.v)))[0]
        _, inverse, triangles = local(X, self.faces)
        L = stiffness(inverse, triangles, self.faces, len(X))
        U = np.empty((len(X), labels.shape[1]))
        U[self.bdy] = labels
        U[self.free] = splu(L[self.free][:,self.free].tocsc()).solve(-L[self.free][:,self.bdy]@labels)
        G = labels.T @ (L@U)[self.bdy]
        return factors(energy), (G+G.T)/2, area


def pair(first, second, boundary_form):
    world = svdvals(first[0].T @ boundary_form @ second[0])[0]**2
    levels = eigh(first[1],second[1],eigvals_only=True)
    direct = max(levels[-1],1/levels[0])
    return dict(world=float((world-1)/(world+1)), direct=float((direct-1)/(direct+1)),
                areas=[first[2],second[2]])


def main():
    bank = int(os.environ.get('BANK','0'))
    level = int(os.environ.get('RINGS','20'))
    poses = [(.83,.9294921875),(.66,.9091796875)]
    quad = [Quadrature(a,level) for a,_ in poses]
    form = quad[0].trace.T @ quad[1].flux
    records = []
    matrices = []
    for j,(a,sigma) in enumerate(poses):
        centers = hard_centers(a)
        output, grams = [], []
        for index, params in enumerate(candidates(a,sigma,bank)):
            core = RectangularCore(*params)
            if norm(core.residual(np.zeros((1,3))))[0] > .12:
                continue
            hard = float(norm(core.residual(centers)).min()-R-R2)
            if hard < .00025:
                continue
            obj = TwoBodySurface(a,core)
            seam = obj.seam_margin()
            if not np.isfinite(seam) or seam < .00005:
                continue
            values = quad[j].evaluate(obj)
            output.append(dict(index=index,params=params,hard=hard,seam=seam))
            grams.append(values)
        if not output or output[0]['index'] != 0:
            raise AssertionError(('unpriced original',j,output[:1]))
        records.append(output)
        matrices.append(grams)
        print('SIGNED_CORE_SCREENS', bank,j,len(output),output[0], flush=True)

    priced = []
    for i,first in enumerate(matrices[0]):
        for j,second in enumerate(matrices[1]):
            row = pair(first,second,form)
            row.update(which=[i,j],core=[records[0][i],records[1][j]])
            priced.append(row)
    original = priced[0]
    by_metric = sorted(priced,key=lambda x:x['direct'])
    by_area = sorted(priced,key=lambda x:x['direct']+.12*abs(x['areas'][0]-x['areas'][1]))
    chosen = [original, by_metric[0], by_area[0], min(priced,key=lambda x:x['world'])]
    hold = [Quadrature(a,level+24) for a,_ in poses]
    form2 = hold[0].trace.T @ hold[1].flux
    for row in chosen:
        values = []
        for j,(a,_) in enumerate(poses):
            obj = TwoBodySurface(a,RectangularCore(*row['core'][j]['params']))
            values.append(hold[j].evaluate(obj))
        row['independent'] = pair(*values,form2)
        print('BOTH_REBUILT_ROLLING_CORES',json.dumps(row),flush=True)
    path = Path('two-rebuilt-rolling-cores.json')
    path.write_text(json.dumps(dict(bank=bank,chosen=chosen,records=records),indent=2))


if __name__ == '__main__':
    main()
