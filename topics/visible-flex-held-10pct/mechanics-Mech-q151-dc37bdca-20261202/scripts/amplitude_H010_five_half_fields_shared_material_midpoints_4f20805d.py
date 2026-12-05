"""Read five measured H010 fields on one material midpoint chart, with their own physical equator."""
import inspect
import json

import numpy as np

import amplitude_half_fields_shared_material_midpoint_sources_4f20805d as shared
import amplitude_H060_half0_actual_equator_rows_and_material_phase_midpoints_4f20805d as rings

require = shared.require
bind = shared.held.native.bind


def native_equator(a, plan, shell):
    """Recontract both native rings and compare all archived material seeds on their original chart."""
    geometry = plan['original_geometric_registration']
    stage_name = 'archived_frame_replay.json'
    view_name = 'explicit_native_coordinate_frame.json'
    old = rings.read_record(a, geometry[stage_name])
    new = json.loads((a.out / stage_name).read_bytes())
    for stage in (old, new):
        require(stage['transport']['archive_raw_members_checked'] == 53
                and stage['all_original_natural_component_and_whitening_gates_returned']
                and stage['independent_native_and_source_audit']['passed']
                and stage['current_restorer_sha256'] == old['current_restorer_sha256']
                and all(stage['transport'][k] == old['transport'][k] for k in
                        ('producer', 'manifest_sha256', 'capture_sha256', 'npz_sha256', 'grid_sha256')),
                'The native geometry and its source have different original arrays')
    prior = rings.read_record(a, geometry[view_name])
    current = json.loads((a.out / view_name).read_bytes())
    degrees = list(range(0, 181, 5))
    require(prior['complete_raw_labels_deg'] == current['complete_raw_labels_deg'] == degrees
            and all(prior[k] == current[k] for k in
                    ('bulk_columns', 'geometry_contract', 'fixed_chart_sha256', 'frozen_parameter')),
            'Different original material angles or coordinate chart')
    original_rows, original_offset = rings.physical_rows(shell.canonical)
    rows, offset = rings.physical_rows(shell)
    row_error = max(np.max(abs(rows - shell.observables)),
                    np.max(abs(original_rows - shell.canonical.observables)))
    offset_error = max(np.max(abs(offset - shell.natural_observables)),
                       np.max(abs(original_offset - shell.canonical.natural_observables)))
    seed_error = []
    for degree, old_seed, new_seed in zip(degrees, prior['actual_native_seed_controls'],
                                          current['actual_native_seed_controls'], strict=True):
        require(degree == old_seed['degree'] == new_seed['degree'], 'Different seed phase')
        theta = np.deg2rad(2 * degree)
        rotation = np.array([[np.cos(theta), np.sin(theta)], [-np.sin(theta), np.cos(theta)]])
        physical = rotation @ (original_offset + original_rows @ shell.canonical.phase_seed(degree))
        seed_error.append(max(np.max(abs(physical - old_seed['C_S_mm'])),
                              np.max(abs(np.asarray(new_seed['C_S_mm']) - old_seed['C_S_mm'])),
                              np.max(abs(np.asarray(new_seed['gauge_rows']) - old_seed['gauge_rows']))))
    record = dict(h_mm=shell.h, joint_rows_sha256=shared.radial.digest(rows),
                  canonical_rows_sha256=shared.radial.digest(original_rows),
                  source_arrays=53, seed_degrees=degrees, maximum_seed_error=float(max(seed_error)),
                  maximum_row_error=float(row_error), maximum_offset_error=float(offset_error),
                  original_stage=geometry[stage_name], original_native_frame=geometry[view_name])
    shared.radial.save(a.out / 'midpoint_joint_equator.json', record)
    require(max(row_error, offset_error, max(seed_error)) < 1.e-8,
            'The material amplitude or the two native equator rows changed')
    return record


def own_model(a, p, tmp):
    shell, solver, rules, reference = shared.old_model(a, p, tmp)
    reference['native_equator'] = native_equator(a, p, shell)
    return shell, solver, rules, reference


def work(a, p, tmp):
    require(p['degrees'] == [0, 30, 45, 60, 90] and p['h_mm'] == .1,
            'Different fixed-half fields or thickness')
    receipt = rings.read_record(a, p['original_five_fields'])
    require(receipt['all_five_stationary'] and not receipt['pending']
            and receipt['joint_contract'] == p['original_contract']
            and receipt['joint_matrix_sha256'] == p['accepted_joint_matrix_sha256']
            and receipt['physical_plan'] == p['half_physical_plan'] and len(p['groups']) == 1
            and receipt['archive'] == p['groups'][0]['archive'], 'Different measured H010 fields')
    for element in p['groups'][0]['fields']:
        row = receipt['fields'][str(element['degree'])]
        require(row['original_document_sha256'] == element['document_sha256']
                and row['field']['x_sha256'] == element['x_sha256']
                and row['parent']['field']['x_sha256'] == element['previous_x_sha256']
                and all(row['source'][tag]['archive']['joined_gradient_sha256']
                        == element['gradient_sha256'][tag] for tag in ('G3', 'G5')),
                'The half-field sources or their measured predecessor changed')
    original = inspect.getsource(shared.work)
    owner = "p['h_mm'] in (.2,.8)"
    require(original.count(owner) == 1, 'Changed shared material measurement entry')
    namespace = dict(shared.work.__globals__, old_model=own_model,
                     restore=bind(shared.restore, __file__=__file__))
    exec(compile(original.replace(owner, "p['h_mm'] == .1"), shared.__file__, 'exec'), namespace)
    return namespace['work'](a, p, tmp)


if __name__ == '__main__':
    bind(shared.held.joint.main, run=work)()
