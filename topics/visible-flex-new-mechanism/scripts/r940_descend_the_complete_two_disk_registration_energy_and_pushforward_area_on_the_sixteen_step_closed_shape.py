"""Global two-disk material-clock energies and shape loads on one retained closed world.

The state is the complete parent's physical world field. No parent's nonlinear
iterations, spherical-coordinate optimization, or local patch integration is replayed.
"""
import argparse
import itertools
import json
import time
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree

from capsule_geometry import CapsuleGeometry


def dot(a, b):
    return np.einsum("...i,...i->...", a, b)


def emit(label, data):
    print(label, json.dumps(data, sort_keys=True), flush=True)


def radial_moments(u, mass, reference_area, degree, weight):
    z = u[:, 0] + 1j * u[:, 1]
    powers = [np.ones_like(z)]
    for _ in range(degree):
        powers.append(powers[-1] * z)
    phi = np.zeros(len(z))
    phi_gradient = np.zeros((len(z), 2))
    labels, moments = [], []
    objective = 0.
    for order in range(1, degree + 1):
        for q in range((order + 1) // 2):
            p = order - q
            signal = powers[p] * powers[q].conj()
            moment = mass @ signal / reference_area
            coefficient = weight * 4.**(-order)
            objective += coefficient * abs(moment)**2
            factor = 2 * coefficient * moment.conjugate() / reference_area
            phi += (factor * signal).real
            dz = p * powers[p-1] * powers[q].conj()
            dzbar = q * powers[p] * powers[q-1].conj() if q else 0.
            phi_gradient[:, 0] += (factor * (dz + dzbar)).real
            phi_gradient[:, 1] += (1j * factor * (dz - dzbar)).real
            labels.append((p, q))
            moments.append(moment)
    return objective, phi, phi_gradient, np.array(labels), np.array(moments)


class Disk:
    def __init__(self, ids, faces, boundary, trace, vertex_count):
        lookup = np.full(vertex_count, -1, dtype=np.int64)
        lookup[ids] = np.arange(len(ids))
        local_faces = lookup[faces]
        self.faces = local_faces[(local_faces >= 0).all(axis=1)]
        self.ids = ids
        self.boundary = lookup[boundary]
        flags = np.ones(len(ids), dtype=bool)
        flags[self.boundary] = False
        self.interior = np.flatnonzero(flags)
        self.trace = np.column_stack([trace.real, trace.imag])
        self.image_area = .5 * abs(np.imag(np.vdot(trace, np.roll(trace, -1))))

    def evaluate(self, all_x, reference_area, degree, weight, with_load):
        x = all_x[self.ids]
        f = self.faces
        e1 = x[f[:, 1]] - x[f[:, 0]]
        e2 = x[f[:, 2]] - x[f[:, 0]]
        cross = np.cross(e1, e2)
        twice = np.linalg.norm(cross, axis=1)
        if not np.all(twice > 0):
            raise ArithmeticError("A true world triangle has collapsed")
        a = .5 * twice
        n_scaled = cross / (twice * twice)[:, None]
        grads = np.stack([np.cross(n_scaled, e2-e1),
                          np.cross(n_scaled, -e2),
                          np.cross(n_scaled, e1)], axis=1)
        mass = np.bincount(f.ravel(), weights=np.repeat(a / 3., 3), minlength=len(x))
        total = float(a.sum())
        if reference_area is None:
            reference_area = total
        local_k = a[:, None, None] * (grads @ grads.swapaxes(1, 2))
        stiffness = coo_matrix((local_k.ravel(), (np.repeat(f, 3, axis=1).ravel(),
            np.tile(f, (1, 3)).ravel())), shape=(len(x), len(x))).tocsr()
        interior = self.interior
        u = np.zeros((len(x), 2))
        u[self.boundary] = self.trace
        lu = splu(stiffness[interior][:, interior].tocsc(), permc_spec="MMD_AT_PLUS_A")
        u[interior] = lu.solve(-(stiffness @ u)[interior])
        du = np.einsum("fja,fjc->fca", grads, u[f])
        norm2 = np.einsum("fca,fca->f", du, du)
        energy = float(.5 * (a @ norm2))
        penalty, phi, rhs, pq, moments = radial_moments(u, mass, reference_area, degree, weight)
        z = u[:, 0] + 1j*u[:, 1]
        signed = .5 * np.imag((z[f[:, 1]] - z[f[:, 0]]).conj() * (z[f[:, 2]] - z[f[:, 0]]))
        oriented = np.sign(signed.sum()) * signed
        report = dict(vertices=len(x), triangles=len(f), area=total, reference_area=reference_area,
            dirichlet_energy=energy, boundary_polygon_area=self.image_area,
            normalized_energy_excess=energy/self.image_area-1., radial_penalty=float(penalty),
            objective=float(energy/self.image_area-1.+penalty), maximum_harmonic_radius=float(abs(z).max()),
            nonpositive_image_faces=int((oriented <= 0).sum()), minimum_signed_image_area=float(oriented.min()),
            dirichlet_linear_residual=float(np.abs((stiffness @ u)[interior]).max()),
            maximum_normalized_nonradial_moment=float(np.abs(moments).max()))
        if not with_load:
            return report, None
        adjoint = np.zeros_like(u)
        forcing = mass[:, None] * rhs
        adjoint[interior] = lu.solve(forcing[interior])
        report['adjoint_linear_residual'] = float(np.abs((stiffness @ adjoint - forcing)[interior]).max())
        da = np.einsum("fja,fjc->fca", grads, adjoint[f])
        stress = (.5*norm2/self.image_area + phi[f].mean(axis=1)
                  - np.einsum("fca,fca->f", du, da))
        element = stress[:, None, None] * grads
        for j in range(2):
            xj, zj = du[:, j], da[:, j]
            gbx = np.einsum("fia,fa->fi", grads, xj)
            gbz = np.einsum("fia,fa->fi", grads, zj)
            element -= gbx[:, :, None] * xj[:, None] / self.image_area
            element += gbx[:, :, None] * zj[:, None] + gbz[:, :, None] * xj[:, None]
        element *= a[:, None, None]
        load = np.stack([np.bincount(f.ravel(), weights=element[:, :, k].ravel(), minlength=len(x))
                         for k in range(3)], axis=1)
        return report, dict(u=u, adjoint=adjoint, load=load, mass=mass, powers=pq, moments=moments)

def transform_mask(mask, L):
    out = mask.copy()
    out[:, 1:3] = np.einsum("nij,nj->ni", L, mask[:, 1:3])
    h = mask[:, [3, 4, 4, 5]].reshape(-1, 2, 2)
    h = L @ h @ L.swapaxes(1, 2)
    out[:, 3] = h[:, 0, 0]
    out[:, 4] = h[:, 0, 1]
    out[:, 5] = h[:, 1, 1]
    return out


def geometry(kernel, w, d, faces, baseline_orientation=None):
    slack = np.empty(len(w))
    normals = np.empty((len(w), 3))
    matrix_min = np.full(3, np.inf)
    scalar_max = np.full(3, -np.inf)
    for start in range(0, len(w), 10000):
        ids = np.arange(start, min(start + 10000, len(w)))
        result = kernel.linearize(w[ids], d, stations=ids)
        lower = np.linalg.eigvalsh(result.matrices)[..., 0]
        slack[ids] = np.minimum(lower.min(axis=1), -result.scalars.max(axis=1))
        matrix_min = np.minimum(matrix_min, lower.min(axis=0))
        scalar_max = np.maximum(scalar_max, result.scalars.max(axis=0))
        normals[ids] = result.N
    x = w[:, 0]
    oriented = dot(np.cross(x[faces[:, 1]]-x[faces[:, 0]], x[faces[:, 2]]-x[faces[:, 0]]),
                   normals[faces].sum(axis=1))
    if baseline_orientation is None:
        baseline_orientation = 1.
    oriented *= baseline_orientation
    report = dict(psd_minima=matrix_min.tolist(), scalar_maxima=scalar_max.tolist(),
                  maximum_violation=float(max(0., -slack.min())), orientation=baseline_orientation,
                  minimum_face_normal_dot=float(oriented.min()), nonpositive_mesh_faces=int((oriented<=0).sum()))
    return report, slack, normals


def supported_scalar_jet(w, center, radius, mask):
    """(1-|X-c|²/R²)_+^4 has three continuous jets across its support boundary."""
    x = w[:, 0] - center
    z = np.maximum(0., 1. - dot(x, x)/radius**2)
    z1 = -2*dot(x[:, None], w[:, 1:3])/radius**2
    pairs = [(0, 0), (0, 1), (1, 1)]
    z2 = -2*(dot(x[:, None], w[:, 3:]) +
             np.stack([dot(w[:, 1+i], w[:, 1+j]) for i, j in pairs], axis=1))/radius**2
    b = np.zeros((len(x), 6))
    b[:, 0] = z**4
    b[:, 1:3] = 4*z[:, None]**3*z1
    for k, (i, j) in enumerate(pairs):
        b[:, 3+k] = 12*z**2*z1[:, i]*z1[:, j] + 4*z**3*z2[:, k]
    out = b * mask[:, :1]
    out[:, 1:] += b[:, :1] * mask[:, 1:]
    for k, (i, j) in enumerate(pairs):
        out[:, 3+k] += b[:, 1+i]*mask[:, 1+j] + b[:, 1+j]*mask[:, 1+i]
    return out


def choose_field(w, mask, area_mass, load, normals, slack, cfg):
    x = w[:, 0]
    tree = cKDTree(x)
    movable = (np.abs(mask).max(axis=1) > 1e-14)
    active = np.flatnonzero(movable & (slack < cfg['station_buffer']))
    active_tree = cKDTree(x[active]) if len(active) else None
    signs = np.asarray(list(itertools.product([-1., 1.], repeat=3)))
    best = []
    samples = np.flatnonzero((mask[:, 0] > .05) & (x > -.015).all(axis=1) &
                             (area_mass > 0) & (slack > cfg['station_buffer']))[::cfg['candidate_stride']]
    if not len(samples):
        raise ArithmeticError("No movable candidate stations")
    score = np.abs(dot(load[samples], normals[samples])) / area_mass[samples]
    # Keep both the strongest pressure rows and a separate uniform collection.
    samples = np.unique(np.r_[samples[np.argsort(score)[-cfg['pressure_candidates']:]],
                              samples[::max(1, len(samples)//cfg['uniform_candidates'])]])
    for radius_cap in cfg['radii']:
        taken = []
        for j in samples[np.argsort(-np.abs(dot(load[samples], normals[samples]))/area_mass[samples])]:
            center, normal = x[j], normals[j]
            if taken and min(np.linalg.norm(center-p) for p in taken) < .42*radius_cap:
                continue
            orbit = signs * center
            radius = radius_cap
            if active_tree is not None:
                guard = active_tree.query(orbit)[0].min()
                radius = min(radius, .88*guard)
            if radius < cfg['minimum_radius']:
                continue
            records = []
            work = 0.
            size = 0.
            for c, n in zip(orbit, signs*normal):
                ids = np.asarray(tree.query_ball_point(c, radius), dtype=int)
                if not len(ids):
                    continue
                diff = x[ids] - c
                phi = mask[ids, 0]*np.maximum(0., 1.-dot(diff, diff)/radius**2)**4
                work += float(phi @ (load[ids] @ n))
                size += float((phi**2) @ area_mass[ids])
                records.append((c, n, ids))
            if size < 1e-12 or not np.isfinite(work):
                continue
            # R² offsets the cost of second derivatives for the smaller support sizes.
            rank = abs(work)*radius**2/np.sqrt(size)
            best.append((rank, work, size, radius, center, normal, records))
            taken.append(center)
            if len(taken) >= cfg['candidates_per_scale']:
                break
    best.sort(key=lambda a: -a[0])
    if not best or best[0][0] <= 1e-15:
        raise ArithmeticError("The guarded normal fields give no resolvable work")
    dw = np.zeros_like(w)
    params = []
    for _, work, size, radius, center, normal, records in best[:cfg['kept_directions']]:
        coefficient = -work*radius**4/size
        params.append([*center, *normal, radius, coefficient])
        for c, n, ids in records:
            jet = supported_scalar_jet(w[ids], c, radius, mask[ids])
            dw[ids] += coefficient * jet[:, :, None] * n[None, None]
    amplitude = np.linalg.norm(dw[:, 0], axis=1).max()
    if amplitude <= 0:
        raise ArithmeticError("The physical direction is zero")
    scale = cfg['field_peak']/amplitude
    dw *= scale
    params = np.asarray(params)
    params[:, -1] *= scale
    work = float(np.sum(load * dw[:, 0]))
    if work >= 0:
        raise ArithmeticError(("The full-domain adjoint disagrees with the proposed descent",work))
    return dw, params, dict(active_station_count=len(active), tested_directions=len(best),
        retained_directions=len(params), slope=work, field_peak=float(np.linalg.norm(dw[:,0],axis=1).max()),
        maximum_hard_six=float(np.abs(dw[~movable]).max(initial=0.)),
        maximum_guarded_six=float(np.abs(dw[active]).max(initial=0.)))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("config")
    parser.add_argument("parent")
    parser.add_argument("output")
    args = parser.parse_args()
    cfg = json.loads(Path(args.config).read_text())
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    began = time.perf_counter()
    with np.load(args.parent, allow_pickle=False) as data:
        w = data['physical_six_normalized'].copy()
        faces = data['F'].astype(np.int64)
        shape = data['world_normal'].shape[:2]
        nrow, nang = shape
        normals = np.vstack([data['world_normal'].reshape(-1, 3), [[0., -1., 0.], [0., 1., 0.]]])
        mask = np.concatenate([data['soft_mask_six_global_rows'].reshape(-1, 6),
                               data['soft_mask_pole_six'].reshape(2, 6)])
        L = data['source_chart_transform']
        mask = transform_mask(mask, L)
        s = np.ravel(data['material_s'])
        trace = np.exp(2j*np.pi*s / float(data['period']))
        diameter = float(data['initial_diameter_epigraph'])
    if nrow != 2113 or nang != 256 or len(s) != nang or len(w) != nrow*nang+2:
        raise ValueError(("Unexpected retained whole-sphere layout", nrow, nang, len(s), len(w)))
    nr = nrow*nang
    mid = nrow//2
    boundary = np.arange(mid*nang, (mid+1)*nang)
    disks = [Disk(np.r_[np.arange((mid+1)*nang), nr], faces, boundary, trace, len(w)),
             Disk(np.r_[np.arange(mid*nang, nr), nr+1], faces, boundary, trace, len(w))]
    if sum(len(disk.faces) for disk in disks) != len(faces):
        raise ArithmeticError("The two disks do not partition all of the physical faces")
    kernel = CapsuleGeometry(w, normals, rank_floor=cfg['rank_floor'], support_floor=cfg['support_floor'])
    base_geometry, slack, normals = geometry(kernel, w, diameter, faces)
    emit("WHOLE_PARENT_GEOMETRY", base_geometry)
    if base_geometry['maximum_violation'] > 2e-9 or base_geometry['nonpositive_mesh_faces']:
        raise ArithmeticError(("Physical baseline did not reproduce its prerequisites", base_geometry))
    reference_area = [None, None]
    base_reports = []
    total_load = np.zeros((len(w), 3))
    total_mass = np.zeros(len(w))
    for k, disk in enumerate(disks):
        report, field = disk.evaluate(w[:, 0], None, cfg['degree'], cfg['moment_weight'], True)
        emit("WHOLE_DISK_BASE", dict(side=k, **report))
        base_reports.append(report)
        reference_area[k] = report['reference_area']
        total_load[disk.ids] += field['load']
        total_mass[disk.ids] += field['mass']
        np.savez_compressed(out/f'actual-full-disk-{k}-harmonics-adjoint-and-load.npz',
                            material_ids=disk.ids, boundary_global=boundary, **field)
        del field
    (out/'baseline.json').write_text(json.dumps(dict(disks=base_reports,geometry=base_geometry)))
    dw, params, field_report = choose_field(w, mask, total_mass, total_load, normals, slack, cfg)
    np.savez_compressed(out/'actual-C2-ambient-descent-field.npz', parameters=params, physical_direction=dw,
                        original_full_nodal_load=total_load, original_mass=total_mass, diameter=diameter)
    emit("WHOLE_PHYSICAL_FIELD", field_report)

    def actual_state(step, with_load=False):
        x = w[:, 0]+step*dw[:, 0]
        reports = []
        for k, disk in enumerate(disks):
            report, field = disk.evaluate(x, reference_area[k], cfg['degree'], cfg['moment_weight'], with_load)
            reports.append(report)
            if with_load:
                np.savez_compressed(out/f'chosen-full-disk-{k}-harmonics-adjoint-and-load.npz',
                                    material_ids=disk.ids, boundary_global=boundary, **field)
        return reports

    def value(reports):
        return sum(v['objective'] for v in reports)

    parent_value = value(base_reports)
    eps = cfg['fd_step']
    plus, minus = actual_state(eps), actual_state(-eps)
    fd = (value(plus)-value(minus))/(2*eps)
    error = abs(fd-field_report['slope'])
    audit = dict(fd=fd, slope=field_report['slope'], absolute_error=error,
                 relative_error=error/max(1e-12, abs(fd), abs(field_report['slope'])))
    emit('GLOBAL_END_TO_END_FINITE_DIFFERENCE', audit)
    (out/'audit.json').write_text(json.dumps(audit))
    if error > cfg['fd_absolute']+cfg['fd_relative']*abs(field_report['slope']):
        raise ArithmeticError(('Global physical objective failed its independent centered difference', audit))

    trials = []
    chosen = None
    for j in range(cfg['backtracks']):
        step = 2.**(-j)
        candidate = w + step*dw
        geom, _, _ = geometry(kernel, candidate, diameter, faces, base_geometry['orientation'])
        report = dict(step=step, geometry=geom)
        if geom['maximum_violation'] <= 2e-9 and geom['nonpositive_mesh_faces'] == 0:
            ds = actual_state(step)
            report['disks'] = ds
            report['objective'] = value(ds)
            if report['objective'] <= parent_value + .05*step*field_report['slope']:
                if not np.all(np.isfinite(candidate)):
                    raise ArithmeticError('Nonfinite accepted physical two-jet')
                np.savez_compressed(out/'accepted-C2-world-and-full-capsule-budget.npz',
                                    V=candidate[:,0],physical_six_normalized=candidate,
                                    parameters=params,step=step,diameter=diameter)
                chosen = report
        trials.append(report)
        emit('GLOBAL_PHYSICAL_TRIAL', report)
        if chosen is not None:
            break
    summary = dict(parent_run=cfg['parent_run'], baseline_value=parent_value, baseline=base_reports,
                   field=field_report,audit=audit,chosen=chosen,trials=trials,degree=cfg['degree'],
                   seconds=time.perf_counter()-began, full_sphere_reoptimized_locally=False,
                   sampled_geometry_only=True, continuous_metric_certified=False, completion=False)
    (out/'summary.json').write_text(json.dumps(summary, sort_keys=True))
    emit('WHOLE_MATERIAL_DISK_RESULT', summary)


if __name__ == '__main__':
    main()
