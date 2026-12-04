"""Freeze a measured coordinate frame for the accepted analytic material F5 span.

The initial geometry producer did not save its triangular coefficients. Its
column hashes are not relabelled as those of this frame. The physical raw
dictionary is unchanged; all current extra natural columns are evaluated anew.
"""
from copy import copy
from pathlib import Path

import numpy as np

import amplitude_multithickness_source_geometry_4f20805d as geom
import amplitude_canonical_material_F15_4f20805d as canonical
import amplitude_L2_fixed_material_F5_grid_4f20805d as full
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps
import json

radial = geom.radial
require = geom.require


def restore_hierarchy(a, anchor, geometry_docs, spec):
    frozen = geom.load_signed(a.base, spec['path'], spec['sha256'])
    measured = geom.load_signed(a.base, frozen['source']['path'], frozen['source']['sha256'])
    actual = measured['attempts'][0]
    require(frozen['schema'] == 'q151-explicit-canonical-native-frame-v1' and
            frozen['qualified_analytic_geometry_contract'] == geometry_docs['source.json']['contract'] ==
                measured['geometry_contract'] and
            frozen['labels'] == list(canonical.LABELS) and
            not frozen['coordinate_identity_with_initial_geometry_producer'] and
            frozen['triangular_values'] == actual['triangular_values'] and
            frozen['centroid_mm'] == actual['centroid_mm'] and
            frozen['native_canonical_extra_sha256'] == actual['native_canonical_extra_sha256'] and
            frozen['triangular_rows_sha256'] == actual['triangular_rows_sha256'] and
            frozen['native_grid_payload_sha256'] ==
                {k: v['sha256'] for k, v in actual['native_grid'].items()},
            'Changed measured explicit coordinate frame')
    _, _, old0, basis = geom.hierarchy(a, anchor)
    old = geom.material(old0, .6)
    require(old.size == 2985 and old.scale == 1. and old.h == .6,
            'Different canonical H150 bulk hierarchy')
    require(all(radial.digest(getattr(old.grid, k)) == v
                for k, v in frozen['native_grid_payload_sha256'].items()),
            'The material grid differs from the measured explicit frame')
    prototype = copy(old)
    prototype.centroid = np.asarray(frozen['centroid_mm'], dtype=float)
    prototype.centered = old.grid.y0[0] - prototype.centroid
    prototype.enrichment_coeff = {
        k: np.asarray(frozen['triangular_values'][k], dtype=float) for k in canonical.LABELS}
    C = np.zeros((15, 15))
    for i, label in enumerate(canonical.LABELS):
        values = prototype.enrichment_coeff[label]
        require(values.shape == (i+1,) and np.isfinite(values).all() and values[-1] > 0 and
                radial.digest(values) == frozen['triangular_rows_sha256'][i],
                'Invalid frozen triangular coordinate row')
        C[i, :i+1] = values
    # Y_00 and its three Cartesian copies represent every constant translation.
    # Thus changing the centring of the three raw rotation fields preserves the
    # whole raw span. This check concerns the existing bulk, not extra modes.
    b0 = old.basis.B[0][:, 0, 0]
    c0 = float(b0[0])
    constant_error = max(float(np.max(abs(b0-c0))),
        float(np.max(abs(old.basis.B[1][:, 0, 0]))),
        float(np.max(abs(old.basis.B[2][:, 0, 0]))),
        float(np.max(abs(old.basis.H[0][:, 0]-1))),
        float(np.max(abs(old.basis.H[1][:, 0]))),
        float(np.max(abs(old.basis.H[2][:, 0]))))
    require(c0 != 0 and np.isfinite(c0) and constant_error <= canonical.SAMPLER_GATE,
            'The common Cartesian bulk lost its constant translations')
    retained = canonical.build(prototype)
    actual_columns = [radial.digest(v) for v in retained.basis.extra]
    require(actual_columns == frozen['native_canonical_extra_sha256'],
            'Frozen coordinates did not reproduce their own measured native columns')
    record = dict(schema='q151-explicit-canonical-frame-restoration-v1',
        frozen_parameter=spec, measured_source=frozen['source'],
        geometry_contract=geometry_docs['source.json']['contract'],
        helper_sha256=radial.sha(Path(__file__)),
        native_canonical_extra_sha256=actual_columns,
        triangular_rows_sha256=frozen['triangular_rows_sha256'],
        centroid_mm=frozen['centroid_mm'],
        original_geometry_native_columns=geometry_docs['canonical_F15_geometry.json']['native_canonical_extra_sha256'],
        original_byte_coordinate_identity=False,
        same_analytic_raw_material_span=True, bulk_columns=2970,
        triangular_diagonal=C.diagonal().tolist(), triangular_condition_number=float(np.linalg.cond(C)),
        constant_translation_coefficient=1./c0, constant_translation_native_error=constant_error,
        accepted_geometry_source_groups_repeated=0,
        accepted_bulk_natural_block_reused=True,
        old_extra_natural_blocks_reused=False, old_equilibrium_coordinates_reused=False,
        candidate_origin='Direct analytic F5 seed from natural A in this explicit fixed frame',
        current_normalized_source_columns_require_measurement=True)
    radial.save(a.out/'explicit_native_coordinate_frame.json', record)
    return old0, basis, old, retained, record


def attach_chart(a, model, proof, record):
    require(proof['identified'] and proof['representation_rank'] == 24 and
            proof['inverse_max_error'] <= 1.e-8 and proof['full_chart_restored'] and
            model.size == 3009 and model.parent.size == 2985,
            'The common analytic F5 chart is incomplete')
    controls = []
    for degree in range(0, 181, 5):
        x = model.phase_seed(float(degree))
        controls.append(dict(degree=degree, **canonical.physical_rows(model, x, float(degree))))
    error = max(max(abs(row['C_S_mm'][1]), max(abs(v) for v in row['gauge_rows'])) for row in controls)
    require(error <= 1.e-8 and min(row['C_S_mm'][0] for row in controls) > 0,
            'Direct material F5 labels lost their actual phase section or rigid frame')
    record.update(fixed_chart_sha256=proof['chart_sha256'],
        phase_chart_inverse_max_error=proof['inverse_max_error'],
        complete_raw_labels_deg=list(range(0, 181, 5)),
        actual_native_seed_controls=controls, maximum_native_constraint_error=error)
    radial.save(a.out/'explicit_native_coordinate_frame.json', record)


def compare_source_block(model, block):
    """Read the current 39 normalized columns against independent raw fields.

    This is called during the required natural-border integration. It neither
    repeats the prior sixteen source traversals nor changes any physical column.
    """
    g = block.grid
    side = int(g.side[0])
    shoulder = bool(g.dq[0] < 0)
    chart = 'shoulder' if shoulder else 'cap'
    require(np.all(g.side == side) and np.all((g.dq < 0) == shoulder),
            'A physical source block mixes material charts')
    new, raw_old, natural = full.independent_columns(model, chart, g.q, g.u, side)
    weights = full.raw_canonical_weights(model.parent, np.eye(15))
    old = np.asarray(weights.T @ raw_old.reshape(15, -1), dtype=float).reshape(raw_old.shape)
    wanted = np.concatenate((old, new), axis=0)
    actual = np.stack(block.basis.extra)
    require(actual.shape == wanted.shape and len(actual) == 39,
            'Incomplete current physical source dictionary')
    relative = np.max(abs(np.asarray(actual, dtype=np.longdouble)-wanted), axis=(2, 3, 4))
    relative /= np.maximum(1., np.max(abs(wanted), axis=(2, 3, 4)))
    natural_relative = float(np.max(abs(np.asarray(g.y0, dtype=np.longdouble)-natural)) /
                             max(1., float(np.max(abs(natural)))))
    largest = max(float(np.max(relative)), natural_relative)
    require(np.isfinite(relative).all() and largest <= canonical.SAMPLER_GATE,
            'Current explicit source columns differ from their raw analytic fields')
    return dict(maximum_relative_by_column_and_jet=np.asarray(relative, dtype=float).tolist(),
                natural_relative=natural_relative, largest_relative=largest,
                material_rows=len(g.q), angular_nodes=len(g.u), side=side, chart=chart)


def accepted_bulk_components(a, plan, anchor_sha, model, numeric, structure, tmp):
    """Restore signed matrices; verify their only reused block in the new border.

    No legacy-extra portability action is needed: all thirty-nine current extra
    blocks are new, and source_components checks the full physical Cartesian
    action on its required traversal before either matrix can be installed.
    """
    spec = plan['actual_natural_metric']
    run, attempt, case, _, _ = spec['producer'].split('/')
    receipt = a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    require(radial.sha(receipt) == spec['manifest_sha256'], 'Different accepted bulk matrix manifest')
    manifest = json.loads(receipt.read_bytes())
    prefix = 'reference_matrices/'+spec['identity']+'/'
    names = [n for n in manifest['outputs'] if n.startswith(prefix)]
    root, proof = spectrum.fetch_members(a, spec['producer'], ['source.json', 'natural_metric.json']+names, tmp)
    require(all(proof['members'][n] == value for n, value in spec['documents'].items()) and
            all(proof['members'][n] == manifest['outputs'][n]['sha256'] for n in names),
            'Changed accepted bulk matrix archive')
    source = json.loads((root/'source.json').read_bytes())
    require(source['physical_rule_structure'] == structure and source['scale'] == model.scale and
            source['material_ring_q'] == model.grid.q[model.rings].tolist() and
            source['plan_sha256'] == anchor_sha and
            all(radial.sha(Path(__file__).with_name(n)) == value for n, value in source['operators'].items()),
            'Different accepted bulk material, physical source rule, or implementation')
    packed = sweeps.take_metric(root, spec['identity'], model.size)
    require(packed is not None, 'Incomplete accepted matrix shards')
    matrices, audit = packed
    require(audit == json.loads((root/'natural_metric.json').read_bytes()) and audit['source_blocks'] == 328 and
            'membrane' in matrices and 'bending' in matrices, 'Expected complete thickness-separated components')
    cm, cb = matrices['membrane'], matrices['bending']
    require(cm.shape == cb.shape == (2985, 2985) and
            audit['component_sha256'] == [radial.digest(cm), radial.digest(cb)],
            'Wrong signed physical membrane or bending matrix')
    return cm, cb, dict(producer=spec['producer'], manifest_sha256=spec['manifest_sha256'],
        document_sha256=spec['documents'], identity=spec['identity'],
        square_matrix_sha256={k: radial.digest(v) for k, v in matrices.items()},
        original_numerical_axes=source['numerical_axes'], current_numerical_axes=numeric,
        recovered_source_blocks=328, new_complete_natural_matrices_assembled=0,
        reused_physical_columns=2970, legacy_extra_rows_and_columns_discarded=15,
        full_legacy_coordinate_identity_inferred=False,
        complete_source_bulk_HVP_required_in_new_border=True)


def coordinate_identity(record):
    """Only immutable inputs and physical arrays identify a resumed frame.

    Recomputed diagnostics such as a condition number or a zero control reading
    remain in the receipt; their low bits do not create a different task.
    """
    names = ('schema', 'frozen_parameter', 'measured_source', 'geometry_contract',
             'helper_sha256', 'native_canonical_extra_sha256', 'triangular_rows_sha256',
             'centroid_mm', 'original_geometry_native_columns', 'bulk_columns',
             'fixed_chart_sha256', 'complete_raw_labels_deg')
    return {name: record[name] for name in names}
