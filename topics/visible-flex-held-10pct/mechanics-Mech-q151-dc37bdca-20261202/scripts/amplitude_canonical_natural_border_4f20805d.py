"""Natural Koiter reference for the fixed, directly sampled material F5 space.

Only the 2970 unchanged Cartesian bulk columns can reuse the accepted natural
matrix.  All 15 canonical F15 columns and 24 new F5 columns have fresh physical
cross and diagonal entries.  A saved legacy 2985 matrix is never relabelled as
the canonical matrix.  Numeric checkpoints belong in the Actions artifact.
"""
from copy import copy
from itertools import islice
import json
from pathlib import Path
import time

import numpy as np
from scipy.linalg import eigh, null_space

import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps
from koiter_block_tangent_kernel_4f20805d import local_material_tangent
from q151_ritz import E, NU
from amplitude_multithickness_source_geometry_4f20805d import require
import amplitude_canonical_explicit_frame_4f20805d as explicit_frame

HVP_GATE = 2.e-8
SKEW_GATE = 1.e-7


def physical_border(block, zero):
    """Both unsymmetrized sides of the exact new physical natural border."""
    tangent = local_material_tangent(block, zero)
    basis = block.basis
    nb, ne = basis.size, len(basis.extra)
    nr, nt = tangent.shape[:2]
    fields = np.stack([v[1:].transpose(1, 2, 0, 3).reshape(nr, nt, 15)
                       for v in basis.extra], axis=-1)
    left_force = tangent @ fields
    right_force = tangent.swapaxes(-1, -2) @ fields
    # The Cartesian adjoint is unchanged.  Avoid reevaluating all extra dot
    # products 78 times: their complete block is one explicit matrix product.
    bare = copy(basis)
    bare.extra = []
    left = np.empty((nb + ne, ne))
    right = np.empty((ne, nb))
    for j in range(ne):
        left[:nb, j] = bare.adj(left_force[..., j].reshape(nr, nt, 5, 3)
                               .transpose(2, 0, 1, 3))
        right[j] = bare.adj(right_force[..., j].reshape(nr, nt, 5, 3)
                            .transpose(2, 0, 1, 3))
    left[nb:] = fields.reshape(-1, ne).T @ left_force.reshape(-1, ne)
    return left, right


def component_matrix(accepted, left, right, nb):
    """Keep the literal accepted bulk block and install fresh physical extras."""
    n = left.shape[0]
    result = np.empty((n, n))
    result[:nb, :nb] = accepted[:nb, :nb]
    result[:, nb:] = left
    result[nb:, :nb] = right
    skew = float(np.linalg.norm(result - result.T) / np.linalg.norm(result))
    require(np.isfinite(skew) and skew <= SKEW_GATE,
            'New physical natural component is not symmetric to the established gate')
    result[:] = (result + result.T) * .5
    return result, skew


def source_components(a, model, accepted_m, accepted_b, rule, origin,
                      geometry_receipt, prepared=None, coordinate_frame=None):
    """Resume one genuine G3 traversal of the 39-column canonical border.

    The accepted analytic geometry remains tied to its original source audit.
    A distinct explicit frame is checked against raw analytic columns on this
    required traversal; its old coordinate hashes are never asserted equal.
    The input matrices retain their original signed producer identity in origin.
    Independent complete-source HVPs check the reused Cartesian bulk action.
    """
    old = model.parent.legacy_parent
    nb, ne, n = model.basis.size, len(model.basis.extra), model.size
    require(nb == 2970 and ne == 39 and n == 3009 and old.size == 2985,
            'Different fixed canonical material dictionary')
    require(model.parent.basis.size == nb and old.basis.size == nb and
            model.basis.shape == old.basis.shape and
            all(np.array_equal(x, y) for x, y in zip(model.basis.B, old.basis.B, strict=True)) and
            all(np.array_equal(x, y) for x, y in zip(model.basis.H, old.basis.H, strict=True)),
            'Accepted Cartesian bulk columns changed')
    require(geometry_receipt['all_material_geometry_pass'] and
            not geometry_receipt['physical_natural_reference_ready'],
            'Source geometry qualification must precede new physical tensors')
    require(rule.meta['order'] == 3 and rule.meta['nt'] == 128 and
            rule.meta['cap_panels'] == 16, 'Different accepted natural source rule')
    require(accepted_m.shape == accepted_b.shape == (2985, 2985) and
            np.isfinite(accepted_m).all() and np.isfinite(accepted_b).all(),
            'Invalid signed legacy natural components')
    if coordinate_frame is not None:
        require(coordinate_frame['same_analytic_raw_material_span'] and
                not coordinate_frame['original_byte_coordinate_identity'] and
                coordinate_frame['native_canonical_extra_sha256'] ==
                    [radial.digest(v) for v in model.parent.basis.extra],
                'Different explicit frame before its physical source traversal')
    source_origin = origin
    if coordinate_frame is not None:
        source_origin = dict(origin)
        keep = ('producer', 'manifest_sha256', 'document_sha256', 'identity',
                'square_matrix_sha256', 'recovered_source_blocks', 'reused_physical_columns')
        source_origin['metric'] = {k: origin['metric'][k] for k in keep}
    identity = dict(origin=source_origin, geometry_receipt=geometry_receipt,
        explicit_coordinate_frame=(explicit_frame.coordinate_identity(coordinate_frame)
                                   if coordinate_frame is not None else None),
        script_sha256=radial.sha(Path(__file__)), rule=rule.meta,
        natural_components_sha256=[radial.digest(accepted_m), radial.digest(accepted_b)],
        canonical_extras_sha256=[radial.digest(v) for v in model.basis.extra],
        gauge_sha256=radial.digest(model.gauge), bulk_columns=nb, new_columns=ne,
        bulk_shape=list(model.basis.shape), natural_component_HVP_gate=HVP_GATE,
        natural_component_skew_gate=SKEW_GATE)
    signature = nested.signature(identity)
    folder = a.out / 'canonical_natural_border' / signature
    folder.mkdir(parents=True, exist_ok=True)
    pointer = folder / 'cursor.json'
    arrays = {name: np.zeros(shape) for name, shape in (
        ('m_left', (n, ne)), ('b_left', (n, ne)),
        ('m_right', (ne, nb)), ('b_right', (ne, nb)),
        ('m_bulk_action', (n,)), ('b_bulk_action', (n,)))}
    done, generation, previous = 0, 0, None
    worst = dict(membrane=0., bending=0.)
    coordinates = dict(verified_blocks=0, material_nodes=0,
        maximum_relative_by_column_and_jet=np.zeros((ne, 6)).tolist(), natural_relative=0.)
    if pointer.exists():
        meta = json.loads(pointer.read_bytes())
        require(meta['contract'] == signature and 0 <= meta['blocks'] <= 328 and
                Path(meta['file']).name == meta['file'], 'Changed natural border checkpoint')
        previous = folder / meta['file']
        require(radial.sha(previous) == meta['sha256'], 'Changed natural border numeric archive')
        with np.load(previous, allow_pickle=False) as z:
            require(set(z.files) == set(arrays), 'Incomplete natural border accumulator')
            for name, value in arrays.items():
                saved = z[name]
                require(saved.shape == value.shape and np.isfinite(saved).all() and
                        radial.digest(saved) == meta['payload_sha256'][name],
                        'Changed physical natural accumulator ' + name)
                value[:] = saved
        done, generation, worst = meta['blocks'], meta['generation'], meta['maximum_block_HVP_relative']
        if coordinate_frame is not None:
            coordinates = meta['current_coordinate_checks']
            require(coordinates['verified_blocks'] == done,
                    'Natural border checkpoint lost its current coordinate checks')
    resumed = done
    zero = np.zeros(n)
    bulk_probe = np.r_[np.sin(.63 * np.arange(1, nb + 1)), np.zeros(ne)]
    bulk_probe /= np.linalg.norm(bulk_probe)
    extra_probe = np.cos(.47 * np.arange(1, ne + 1))
    extra_probe /= np.linalg.norm(extra_probe)
    new_probe = np.r_[np.zeros(nb), extra_probe]

    def save():
        nonlocal previous, generation
        generation += 1
        data = folder / f'border_{generation:06d}.npz'
        sweeps.write_npz(data, **arrays)
        receipt = dict(contract=signature, blocks=done, generation=generation,
            file=data.name, sha256=radial.sha(data),
            payload_sha256={k: radial.digest(v) for k, v in arrays.items()},
            maximum_block_HVP_relative=worst, current_coordinate_checks=coordinates,
            complete=done == 328, reused_bulk_columns=nb, new_physical_columns=ne)
        # Commit the pointer only after its immutable archive is durable.
        radial.save(pointer, receipt)
        if previous is not None and previous != data:
            previous.unlink(missing_ok=True)
        previous = data

    if done < 328:
        if prepared is not None and prepared.cached is not None:
            require(prepared.shell is model and prepared.rule is rule,
                    'Different prepared physical natural quadrature')
            sequence = islice(prepared.blocks(), done, None)
        else:
            sequence = radial.SplitQuadrature(model, sweeps.bank.RemainingRule(rule, done), False).blocks()
        for block, _, _ in sequence:
            if time.monotonic() >= a.deadline:
                save()
                raise TimeoutError('Saved canonical natural border before the next source block')
            if coordinate_frame is not None:
                comparison = explicit_frame.compare_source_block(model, block)
                coordinates['maximum_relative_by_column_and_jet'] = np.maximum(
                    coordinates['maximum_relative_by_column_and_jet'],
                    comparison['maximum_relative_by_column_and_jet']).tolist()
                coordinates['natural_relative'] = max(coordinates['natural_relative'],
                                                       comparison['natural_relative'])
                coordinates['verified_blocks'] += 1
                coordinates['material_nodes'] += comparison['material_rows'] * comparison['angular_nodes']
            for short, label, cm, cb in (
                    ('m', 'membrane', E / (2 * (1 - NU**2)), 0.),
                    ('b', 'bending', 0., E / (24 * (1 - NU**2)))):
                physical = copy(block)
                physical.Cm, physical.Cb = cm, cb
                left, right = physical_border(physical, zero)
                direct = physical.hessian_action(zero)(new_probe)
                err = float(np.linalg.norm(left @ extra_probe - direct) / max(1., np.linalg.norm(direct)))
                require(np.isfinite(err) and err <= HVP_GATE,
                        'Canonical ' + label + ' border failed the original physical HVP')
                worst[label] = max(worst[label], err)
                arrays[short + '_left'] += left
                arrays[short + '_right'] += right
                arrays[short + '_bulk_action'] += physical.hessian_action(zero)(bulk_probe)
            done += 1
            require(done <= 328 and all(np.isfinite(v).all() for v in arrays.values()),
                    'Invalid original-source natural traversal')
            if done % 8 == 0 or done == 328 or time.monotonic() >= a.deadline:
                save()
    require(done == 328, 'Incomplete canonical physical natural support')
    require(coordinate_frame is None or coordinates['verified_blocks'] == done,
            'Current physical coordinates were not checked on every integrated block')
    components, skew, replay = [], {}, {}
    for short, label, accepted in (('m', 'membrane', accepted_m), ('b', 'bending', accepted_b)):
        predicted = np.r_[accepted[:nb, :nb] @ bulk_probe[:nb],
                          arrays[short + '_right'] @ bulk_probe[:nb]]
        direct = arrays[short + '_bulk_action']
        replay[label] = float(np.linalg.norm(predicted - direct) / max(1., np.linalg.norm(direct)))
        require(np.isfinite(replay[label]) and replay[label] <= HVP_GATE,
                'The accepted Cartesian bulk action changed in the canonical source space')
        tensor, skew[label] = component_matrix(accepted, arrays[short + '_left'], arrays[short + '_right'], nb)
        components.append(tensor)
    record = dict(contract=signature, identity=identity, source_blocks=done,
        resumed_source_blocks=resumed, new_physical_columns=ne, reused_bulk_columns=nb,
        accepted_legacy_extra_blocks_reused=False, complete_legacy_matrix_reassembled=False,
        component_sha256=[radial.digest(v) for v in components], component_skew=skew,
        maximum_block_HVP_relative=worst, complete_source_bulk_HVP_relative=replay,
        border_archive=str(previous.relative_to(a.out)), border_archive_sha256=radial.sha(previous),
        physical_natural_reference_constructed=True, deformed_stability_assessed=False,
        explicit_frame_diagnostics=coordinate_frame,
        accepted_input_restoration_diagnostics=origin.get('metric'),
        current_explicit_coordinate_checks=coordinates if coordinate_frame is not None else None,
        current_normalized_source_columns_pass=bool(coordinate_frame is None or
            coordinates['verified_blocks'] == 328))
    radial.save(a.out / 'canonical_natural_components.json', record)
    return components[0], components[1], record


def install_reference(shell, membrane, bending):
    """Install the actual natural matrix; report and reject nonpositive modes."""
    require(membrane.shape == bending.shape == (shell.size, shell.size),
            'Different physical natural component dimensions')
    H = shell.h * membrane + shell.h**3 * bending
    gauge = np.asarray(shell.gauge)
    Q = null_space(gauge / np.linalg.norm(gauge, axis=1)[:, None])
    require(Q.shape == (shell.size, shell.size - 6), 'The rigid gauge no longer has exactly six rows')
    reduced = Q.T @ H @ Q
    values, vectors = eigh((reduced + reduced.T) * .5, check_finite=True)
    record = dict(h_mm=shell.h, complete_natural_reference_sha256=radial.digest(H),
        rigid_gauge_rank=6, allowed_dimension=Q.shape[1],
        natural_eigenvalue_range=[float(values[0]), float(values[-1])],
        all_natural_eigenvalues_positive=bool(values[0] > 0), eigenvalues_clipped=False,
        eigenvalues_sha256=radial.digest(values), identified=False,
        deformed_stability_assessed=False)
    if values[0] <= 0:
        return None, record
    W = (Q @ vectors) / np.sqrt(values)
    # A positive rounded eigenvalue alone does not identify a new coordinate.
    # Reapply the assembled physical matrix in the actual delivered chart.
    # These are the existing one-F5 whitening and rigid-gauge gates.
    gram = W.T @ H @ W
    error = float(np.max(abs(gram - np.eye(len(values)))))
    gauge_error = float(np.max(abs(gauge @ W)))
    metric_values = eigh((gram + gram.T) * .5, eigvals_only=True, check_finite=True)
    record.update(maximum_entry_whitening_error=error, whitening_error_gate=1.e-5,
        whitened_rigid_gauge_inf=gauge_error, rigid_gauge_gate=1.e-8,
        actual_whitened_natural_eigenvalue_range=[float(metric_values[0]), float(metric_values[-1])],
        actual_whitening_sha256=radial.digest(W),
        identified=bool(np.isfinite(error) and error < 1.e-5 and
                        gauge_error < 1.e-8 and metric_values[0] > 0))
    if not record['identified']:
        return None, record
    shell._reference = H
    shell.whitening = W
    shell.whitening_min = float(metric_values[0])
    shell.last_whitened_min = shell.whitening_min
    return W, record
