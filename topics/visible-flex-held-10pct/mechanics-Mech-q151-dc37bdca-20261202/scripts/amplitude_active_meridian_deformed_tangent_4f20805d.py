"""Assemble a source tangent using every basis function active on each sampled meridian block."""
from copy import copy
import numpy as np

from koiter_block_tangent_kernel_4f20805d import cartesian_tangent
from fold_source_blocks_4f20805d import tiles as single_tiles
from free_shell_source_angular_half_4f20805d import half_rule
import amplitude_actual_deformed_section_4f20805d as baseline

require = baseline.require


def compressed_tangent(shell, x):
    """Inactive directions must have exact zero value, slope and curvature on the entire block."""
    basis = shell.basis
    modes, radial_size, components = basis.shape
    active = np.zeros(radial_size, dtype=bool)
    for derivatives in basis.B:
        active |= np.any(derivatives != 0., axis=(0, 1))
    keep = np.flatnonzero(active)
    if len(keep) == radial_size:
        return np.arange(shell.size), cartesian_tangent(shell, x)
    require(len(keep) > 0, 'All physical meridian directions vanished on a source block')
    reduced_basis = copy(basis)
    reduced_basis.B = [np.ascontiguousarray(b[:, :, keep]) for b in basis.B]
    reduced_basis.shape = (modes, len(keep), components)
    reduced_basis.size = int(np.prod(reduced_basis.shape))
    indices = np.concatenate((np.arange(basis.size).reshape(basis.shape)[:, keep, :].ravel(),
                              np.arange(basis.size, shell.size)))
    reduced = copy(shell)
    reduced.basis = reduced_basis
    reduced.size = len(indices)
    # Use the actual full-field jet evaluation, including its original summation order.
    actual_jets = shell.jets(x)
    reduced.jets = lambda _: actual_jets
    return indices, cartesian_tangent(reduced, x[indices])


def add_block(matrix, indices, block):
    if len(indices) == len(matrix):
        matrix += block
        return
    # Bound temporary scatter indexing memory independently of the full physical dimension.
    for at in range(0, len(indices), 64):
        rows = indices[at:at+64]
        matrix[np.ix_(rows, indices)] += block[at:at+64]


def paired_tiles(q, phase, x, vectors, acc, guard, update):
    """Integrate the signed G3 rule or both actual 128-point orbits of the qualified G5 union."""
    if not hasattr(q.rule, 'signed_even'):
        return single_tiles(q, phase, x, vectors, acc, guard, update)
    even = q.rule.signed_even
    odd = half_rule(even)
    combined = {}
    counts = []
    for label, orbit in (('even128', even), ('odd128', odd)):
        sub = copy(q)
        sub.rule = orbit
        values = acc if not combined else {k: np.zeros_like(v) for k, v in acc.items()}
        if 'totals' in values:
            values['totals'][2] = np.inf
        data, count = single_tiles(sub, phase+'_'+label, x, vectors, values, guard, update)
        counts.append(count)
        if not combined:
            combined = data
            continue
        for k, v in data.items():
            if k == 'strain':
                np.maximum(combined[k], v, out=combined[k])
            elif k == 'totals':
                old = combined[k]
                old[:2] = .5*(old[:2]+v[:2])
                old[2] = min(old[2], v[2])
                old[3] = max(old[3], v[3])
            else:
                combined[k] += v
                combined[k] *= .5
    require(counts == [556, 556], 'Incorrect coverage of the union of G5 source angles')
    return combined, sum(counts)


def union(even):
    odd = half_rule(even)
    rule = copy(even)
    rule.signed_even = even
    rule.u = np.arange(256)*2*np.pi/256
    rule.wu = np.full(256, 2*np.pi/256)
    require(np.array_equal(rule.u[::2], even.u) and np.array_equal(rule.u[1::2], odd.u),
            'Different qualified even or odd material orbit')
    digest = baseline.radial.digest
    rule.meta = dict(even.meta, nt=256, u_sha256=digest(rule.u), angular_weights_sha256=digest(rule.wu),
                     even_rule=even.meta, odd_rule=odd.meta, composite_weights=[.5, .5])
    return rule


def assemble(q, x, probes, D, guard):
    n = len(x)
    acc = dict(H=np.zeros((n,n)), force=np.zeros(n), totals=np.array([0.,0.,np.inf,0.]),
               strain=np.zeros(3), probe_fd=np.zeros((n,2)))
    def update(saved, s, j0, sign, index):
        y = s.jets(x)
        total, g = s.energy_gradient(x)
        _, jac, e, k = s.forms_at(y)
        em = s.s.invariant(e, s.Cm)[0].sum()
        eb = s.s.invariant(k, s.Cb)[0].sum()
        require(abs(float(em+eb-total)) <= 1e-9*max(1.,abs(float(total))), 'Energy split changed')
        saved['totals'][:2] += (em, eb)
        saved['totals'][2] = min(saved['totals'][2], float(np.min(jac/j0)))
        saved['force'] += g
        for j, strain in enumerate((e, e-sign*s.h*k/2, e+sign*s.h*k/2)):
            a, b, c = strain
            mean = .5*(s.s.ai[0]*a+2*s.s.ai[1]*b+s.s.ai[2]*c)
            radius = np.sqrt(np.maximum(0., mean**2-s.s.detai*(a*c-b*b)))
            saved['strain'][j] = max(saved['strain'][j], float(np.max(abs(mean)+radius)))
        indices, matrix = compressed_tangent(s, x)
        v = probes[:,index%2]
        direct = s.hessian_action(x)(v)
        action = np.zeros_like(direct)
        action[indices] = matrix @ v[indices]
        error = float(np.linalg.norm(action-direct)/max(np.linalg.norm(direct),np.finfo(float).tiny))
        require(np.isfinite(error) and error <= 2e-8, 'Physical block tangent differs from full analytic HVP')
        saved['totals'][3] = max(saved['totals'][3], error)
        add_block(saved['H'], indices, matrix)
        for j, v in enumerate(probes.T):
            step = 1e-4
            saved['probe_fd'][:,j] += (s.energy_gradient(x+step*v)[1]-s.energy_gradient(x-step*v)[1])/(2*step)
    data, count = paired_tiles(q, 'full_section', x, (probes,), acc, guard, update)
    raw = data['H']
    skew = float(np.linalg.norm(raw-raw.T)/max(1.,np.linalg.norm(raw)))
    H = (raw+raw.T)/2
    physical = H @ probes
    fd = data['probe_fd']
    physical_fd = np.linalg.norm(physical-fd,axis=0)/np.maximum(np.linalg.norm(physical,axis=0),1.)
    action = D.T @ physical
    proj_error = np.linalg.norm(action-D.T@fd,axis=0)/np.maximum(np.linalg.norm(action,axis=0),1.)
    require(skew <= 1e-7 and max(proj_error) <= 2e-5 and np.isfinite(H).all() and data['totals'][2]>0,
            'Complete physical Hessian validation failed')
    totals = data['totals']
    digest = baseline.radial.digest
    return H, data['force'], dict(source_blocks=count, membrane_J=float(totals[0]/1000),
        bending_J=float(totals[1]/1000), total_J=float(np.sum(totals[:2])/1000),
        min_area_ratio=float(totals[2]), local_HVP_relative_max=float(totals[3]), skew_relative=skew,
        physical_centered_gradient_relative=physical_fd.tolist(),
        original_projected_centered_gradient_relative=proj_error.tolist(),
        quadrature_mid_abs=float(data['strain'][0]), quadrature_exterior_abs=float(data['strain'][1]),
        quadrature_interior_abs=float(data['strain'][2]), symmetric_H_sha256=digest(H),
        full_gradient_sha256=digest(data['force']))
