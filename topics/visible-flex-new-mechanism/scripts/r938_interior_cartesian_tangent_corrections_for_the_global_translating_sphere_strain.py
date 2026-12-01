"""Tangent and curvature variations on the two full moving material samples."""
import numpy as np
from scipy.optimize import linprog
from r938_the_complete_translating_turn_and_its_longitudinal_material_inverse import chart
from r938_real_local_spatial_jets_at_the_three_extrema_of_the_translating_sphere import insert
from r938_concentrated_principal_curvature_fields_with_broad_two_jet_transitions import extend
from r938_free_both_material_witnesses_on_the_actual_118_change_translating_sphere import FourMobile

def controls(donor, count):
    rows = sorted(donor['selected'] + donor['independent'], key=lambda r: r['operator'], reverse=True)
    labels, points = [], []
    for row in rows:
        if row['time'] in (0., 1.):
            continue
        label = tuple(row['gram_peak'][0])
        p = chart([label])[0, 0]
        if all(np.linalg.norm(p - q) > .027 for q in points):
            labels.append(label)
            points.append(p)
        if len(labels) == count:
            break
    return labels

def install(mesh, donor, new_centers, radius):
    insert(mesh, donor['local_cartesian_centers'], donor['local_cartesian_radius'])
    extend(mesh, donor['principal_curvature_fields'])
    old_width = mesh.nvar
    insert(mesh, new_centers, radius)
    mesh.choose(donor['material_clock_strength'])
    mesh.choose_section(donor['spatial_section_amplitude'])
    return old_width

def attach_physical_segments(meshes, donor, new_centers, radius):
    labels = set()
    for mesh in meshes:
        mesh.attach_contacts()
        for table in mesh.short.tables:
            labels.update(table.labels)
    if labels:
        companion = FourMobile(2, labels, donor['original_centers'], donor['new_centers'],
                               donor['peak_centers'], [], independent=False)
        install(companion, donor, new_centers, radius)
        for mesh in meshes:
            if companion.nvar != mesh.nvar:
                raise ValueError('inconsistent complete contact field')
            mesh.short.attach(companion)
    return len(labels)

def weights(time, windows):
    centers, radii = np.asarray(windows, dtype=float).T
    if np.any(centers - radii <= 0.) or np.any(centers + radii >= 1.):
        raise ValueError('temporal support touches an endpoint')
    offset = (time - centers) / radii
    return np.maximum(0., 1. - offset * offset)**3

def constraints(mesh, packet, radius, count):
    Y, normal, gram, directions, eigen, principal, curvature, balls, position, _ = packet
    basis = mesh.b
    dual = np.linalg.solve(gram, Y[:, 1:3])
    result = []
    for j in range(2):
        error = eigen[:, j] - 1.
        for i in np.argsort(-np.abs(error))[:count]:
            v = directions[i, :, j]
            derivative = 2 * np.outer(v @ basis[i, 1:3], v @ Y[i, 1:3])
            result.append((0, abs(error[i]), np.sign(error[i]) * derivative))
        for i in np.argsort(-abs(curvature[:, j]))[:count // 2]:
            k = curvature[i, j]
            v = principal[i, :, j]
            vv = np.array((v[0]**2, 2*v[0]*v[1], v[1]**2))
            H = vv @ Y[i, 3:]
            dH = vv @ basis[i, 3:] - (dual[i] @ H) @ basis[i, 1:3]
            dT = np.outer(v @ basis[i, 1:3], v @ Y[i, 1:3])
            derivative = radius*np.sign(k)*(np.outer(dH, normal[i]) - 2*k*dT)
            result.append((1, radius*abs(k), derivative))
    for score, i, j, sign in balls[:count]:
        if score < .5:
            continue
        if (i,j) in mesh.short.index:
            derivative = score*mesh.short.log_row(i, j, normal, dual)
        else:
            chord = position[j] - position[i]
            length2, normal_part = chord @ chord, normal[i] @ chord
            if length2 <= 0. or normal_part == 0.:
                continue
            derivative = score*(np.outer(basis[j,0]-basis[i,0], normal[i]/normal_part-2*chord/length2)
                                - np.outer((dual[i] @ chord) @ basis[i,1:3],normal[i]/normal_part))
        result.append((2, score, derivative))
    return result

def propose(rows, shape, trust, count, visit, peaks):
    # Spatial columns and temporal envelopes are selected by their actual ability
    # to change the largest generalized Gram eigenvalue errors on either net.
    energy = np.zeros(shape[:2])
    for w, group, value, J in rows:
        if group == 0 and value > .72*peaks[0]:
            energy += w[:,None] * np.linalg.norm(J,axis=1)[None,:] * (value/peaks[0])**4
    rank = np.argsort(-energy.ravel(),kind='stable')
    active = rank[energy.ravel()[rank] > 0.][:count]
    if not len(active):
        raise ArithmeticError('all interior degrees have zero first variation at the measured strain peaks')
    it, ix = np.unravel_index(active, shape[:2])
    n = len(active)*3
    scales = np.maximum(peaks, 1.e-6)
    A, rhs = [], []
    for w, group, value, J in rows:
        if group and value < .58*peaks[group]:
            continue
        line = np.zeros(n+3)
        line[:n] = (w[it,None]*J[ix]).ravel()/scales[group]
        line[n+group] = -1.
        A.append(line)
        rhs.append(-value/scales[group])
    A = np.asarray(A)
    # Bound the variation in each normalized inequality. Large two-jet
    # columns can otherwise dominate a finite trial despite small coefficients.
    gain = np.maximum(1., np.max(np.abs(A[:,:n]),axis=0))
    A[:,:n] /= gain
    objective = np.r_[np.zeros(n), 1., .02, .02]
    bounds = [(-trust,trust)]*n + [(0.,None),(0.,1.035),(0.,1.035)]
    sol = linprog(objective,A_ub=A,b_ub=rhs,bounds=bounds,method='highs')
    meta = dict(success=bool(sol.success),status=int(sol.status),message=sol.message,
                rows=len(rhs),time_spatial_pairs=active.tolist(),visit=visit)
    if not sol.success:
        return None, meta
    step = np.zeros(shape)
    step[it,ix] = (sol.x[:n]/gain).reshape(-1,3)
    meta.update(predicted_peaks=(sol.x[n:]*scales).tolist(), maximum_change=float(abs(step).max()))
    return step, meta
