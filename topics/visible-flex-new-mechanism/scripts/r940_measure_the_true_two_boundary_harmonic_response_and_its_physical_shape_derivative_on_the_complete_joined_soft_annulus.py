"""Measure the full two-boundary harmonic response of a genuine joined physical annulus.

The two boundary labels are inherited from the exact rotational hard pieces. A
quarter mesh suffices for the even cos(2 n theta) data by the two exact spatial
reflections. Physical Dirichlet energy and derivatives use the same triangles.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

config = json.loads(Path(sys.argv[1]).read_text())
output = Path(sys.argv[2])
output.mkdir(exist_ok=True, parents=True)
archive = np.load(next(Path(sys.argv[3]).rglob(config["world_file"])))
world = archive["world_six_global_rows"]
middle = (len(world) - 1) // 2
world = world[middle:]
normals = archive["world_normal"][middle:]
mask = archive["hard_region"][middle:]
negative = np.flatnonzero((mask == 2).all(axis=1))
positive = np.flatnonzero((mask == 3).all(axis=1))
first, last = int(negative[-1]), int(positive[0])
period = float(archive["period"])
sigma = 2 * np.pi / period
nfull = world.shape[1]
assert nfull % 4 == 0 and first + 2 < last
angular_frequency = np.tile(np.arange(0, 12, 2), 2)
boundary_side = np.repeat([0, 1], 6)


def make_mesh(stride):
    rows = np.unique(np.r_[np.arange(first, last, stride), last])
    cols = np.arange(0, nfull // 4 + 1, stride)
    assert cols[-1] == nfull // 4
    xyz = world[rows][:, cols, 0]
    outnormal = normals[rows][:, cols]
    nr, nc = xyz.shape[:2]
    ids = np.arange(nr * nc).reshape(nr, nc)
    # At the first corner of each triangle, one side is a circumferential edge
    # and the other is a radial edge. This handles very narrow true radial cells.
    a, b, c, d = ids[:-1, :-1], ids[:-1, 1:], ids[1:, :-1], ids[1:, 1:]
    faces = np.r_[np.stack([a, b, c], axis=-1).reshape(-1, 3),
                  np.stack([d, c, b], axis=-1).reshape(-1, 3)]
    angles = 2 * np.pi * cols / nfull
    f = np.cos(angles[:, None] * np.arange(0, 12, 2)[None, :])
    values = np.zeros((2 * nc, 12))
    values[:nc, :6] = f
    values[nc:, 6:] = f
    boundary = np.r_[ids[0], ids[-1]]
    return rows, cols, xyz.reshape(-1, 3), outnormal.reshape(-1, 3), faces, boundary, values


def assemble(x, faces):
    triangle = x[faces]
    e1 = triangle[:, 1] - triangle[:, 0]
    e2 = triangle[:, 2] - triangle[:, 0]
    cross = np.cross(e1, e2)
    double_area = np.linalg.norm(cross, axis=1)
    assert double_area.min() > 0
    unit = cross / double_area[:, None]
    grad1 = np.cross(e2, unit) / double_area[:, None]
    grad2 = np.cross(unit, e1) / double_area[:, None]
    grad = np.stack([-grad1-grad2, grad1, grad2], axis=1)
    area = .5 * double_area
    local = area[:, None, None] * (grad @ grad.swapaxes(1, 2))
    i = np.broadcast_to(faces[:, :, None], local.shape)
    j = np.broadcast_to(faces[:, None, :], local.shape)
    return coo_matrix((local.ravel(), (i.ravel(), j.ravel())), shape=(len(x), len(x))).tocsr(), grad, area


def harmonic_energy(x, faces, boundary, boundary_values):
    stiffness, grad, area = assemble(x, faces)
    free = np.setdiff1d(np.arange(len(x)), boundary, assume_unique=True)
    solution = np.zeros((len(x), boundary_values.shape[1]))
    solution[boundary] = boundary_values
    free_stiffness = stiffness[free][:, free].tocsc()
    factor = splu(free_stiffness, permc_spec="MMD_AT_PLUS_A")
    solution[free] = factor.solve(-stiffness[free][:, boundary] @ boundary_values)
    # Eliminate the constant mode before evaluation on each triangle.
    local = solution[faces]
    grads = (grad[:, 1, None, :] * (local[:, 1]-local[:, 0])[:, :, None] +
             grad[:, 2, None, :] * (local[:, 2]-local[:, 0])[:, :, None])
    weighted = (np.sqrt(area)[:, None, None] * grads).transpose(0, 2, 1).reshape(-1, solution.shape[1])
    energy = weighted.T @ weighted
    residual = stiffness @ solution
    return solution, energy, grads, area, grad, residual[boundary], np.abs(residual[free]).max()


def normalised(energy):
    ed = np.sqrt(np.diag(energy))
    return energy / ed[:, None] / ed[None, :]


def level_density(x, faces, u, grad_u, tspan):
    # Each interval sample uses the actual PL level line and its spatial length
    # inside every crossed triangle. These are independent of the input latitudes.
    result = []
    uv = u[faces]
    order = np.argsort(uv, axis=1)
    v = np.take_along_axis(uv, order, axis=1)
    xyz = x[np.take_along_axis(faces, order, axis=1)]
    rho = -2*np.log(np.maximum(1.e-240, tspan*np.linalg.norm(grad_u, axis=1)))
    for lev in np.linspace(.025, .975, 39):
        ix = np.flatnonzero((v[:, 0] < lev) & (v[:, 2] >= lev))
        lo, md, hi = v[ix].T
        va, vb, vc = xyz[ix, 0], xyz[ix, 1], xyz[ix, 2]
        point = va + ((lev-lo)/(hi-lo))[:, None]*(vc-va)
        lower = lev <= md
        end = np.empty_like(point)
        end[lower] = va[lower]+((lev-lo[lower])/(md[lower]-lo[lower]))[:, None]*(vb[lower]-va[lower])
        end[~lower] = vb[~lower]+((lev-md[~lower])/(hi[~lower]-md[~lower]))[:, None]*(vc[~lower]-vb[~lower])
        w = np.linalg.norm(point-end, axis=1)
        valid = w > 1.e-14
        w, rv = w[valid], rho[ix[valid]]
        mean = np.average(rv, weights=w)
        rms = np.sqrt(np.average((rv-mean)**2, weights=w))
        result.append([lev, 4*w.sum(), rv.min(), rv.max(), mean, rms])
    return np.asarray(result)


def shape_gradient(faces, area, grad, gu, gv, vertex_count):
    # Shape derivative of the Dirichlet pairing for fixed material boundary
    # data. Harmonicity cancels all derivatives of the two interior potentials.
    uv = (gu*gv).sum(axis=1)
    result = np.zeros((vertex_count, 3))
    for i in range(3):
        b = grad[:, i]
        force = uv[:, None]*b - (b*gu).sum(axis=1)[:, None]*gv - (b*gv).sum(axis=1)[:, None]*gu
        np.add.at(result, faces[:, i], area[:, None]*force)
    return result


def evaluate(stride):
    rows, cols, x, normal, faces, boundary, values = make_mesh(stride)
    U, L, grads, area, grad, reactions, residual = harmonic_energy(x, faces, boundary, values)
    S = normalised(L)
    different = angular_frequency[:, None] != angular_frequency[None, :]
    i, j = np.unravel_index(np.argmax(np.where(different, np.abs(S), -1)), S.shape)
    ri, rj = grads[:, i], grads[:, j]
    Gij = shape_gradient(faces, area, grad, ri, rj, len(x))
    Gii = shape_gradient(faces, area, grad, ri, ri, len(x))
    Gjj = shape_gradient(faces, area, grad, rj, rj, len(x))
    force = Gij/np.sqrt(L[i,i]*L[j,j]) - .5*S[i,j]*(Gii/L[i,i]+Gjj/L[j,j])
    # Use a smooth true two-jet registration perturbation of the whole soft
    # region for the finite-difference check. It vanishes on both fixed circles.
    domain = (U[:,6]).clip(0,1)
    bump = np.sin(np.pi*domain)**4
    angle = np.broadcast_to((2*np.pi*cols/nfull)[None, :], (len(rows),len(cols))).ravel()
    speed = bump*(.7*np.cos(2*angle)+.3*np.cos(4*angle))
    direction = speed[:, None]*normal
    tspan = 2*np.pi/(4*L[6,6])
    cap = 1. / (4*L[6,6])
    nc = len(cols)
    weights = np.ones(nc)
    weights[[0,-1]] = .5
    weights /= weights.sum()
    ratio_dn = np.r_[-reactions[:nc,6],reactions[nc:,6]].reshape(2,nc)/L[6,6]/weights[None,:]
    levels = level_density(x, faces, U[:,6], grads[:,6], tspan)
    report = dict(stride=stride,vertices=len(x),faces=len(faces),whole_conductance=4*L[6,6],inverse_capacity=cap,
                  tspan=tspan,offdiagonal_pair=[int(i),int(j)],offdiagonal=float(S[i,j]),
                  boundary_modes=[int(angular_frequency[i]),int(angular_frequency[j])],
                  sides=[int(boundary_side[i]),int(boundary_side[j])],maximum_interior_residual=float(residual),
                  min_boundary_flux_ratio=float(ratio_dn.min()),max_boundary_flux_ratio=float(ratio_dn.max()),
                  max_level_logdensity_rms=float(levels[:,-1].max()),max_level_logdensity_range=float((levels[:,3]-levels[:,2]).max()),
                  grad_harmonic_min=float(np.linalg.norm(grads[:,6],axis=-1).min()),
                  total_force=np.linalg.norm(force.sum(axis=0)),total_torque=np.linalg.norm(np.cross(x,force).sum(axis=0)),
                  uniform_scale=float(abs((x*force).sum())))
    if stride==2:
        eps=8.e-6
        costs=[]
        for sign in [-1,1]:
            _, trial, _, _, _, _, _ = harmonic_energy(x+sign*eps*direction,faces,boundary,values[:,[i,j]])
            costs.append(normalised(trial)[0,1])
        report["fd_step"]=eps
        report["fd_direction"]=(costs[1]-costs[0])/(2*eps)
        report["analytic_direction"]=float((force*direction).sum())
    np.savez_compressed(output/f"whole-harmonic-soft-annulus-dtn-and-shape-action-{stride}.npz",
        source_rows=rows,source_angular_ids=cols,frequencies=angular_frequency,boundary_side=boundary_side,
        full_energy=4*L,normalised_energy=S,harmonic_potentials=U,quarter_boundary_reactions=reactions,
        radial_harmonic_coordinate=U[:,6],quarter_flux_ratios=ratio_dn,complete_free_level_density=levels,
        selected_original_shape_gradient=force.reshape(len(rows),nc,3),
        selected_normal_shape_gradient=(force*normal).sum(axis=1).reshape(len(rows),nc),report=json.dumps(report))
    print("whole physical harmonic annulus",json.dumps(report),flush=True)
    return report


reports=[evaluate(s) for s in config["strides"]]
(output/"whole_harmonic_annulus_summary.json").write_text(json.dumps(reports,indent=2)+"\n")
