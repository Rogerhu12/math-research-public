"""Summarize the two complete material-source reads of the archived 225th iterate."""
from copy import copy
from types import SimpleNamespace
import hashlib
import json

import numpy as np

import amplitude_H010_first_phase_actual_chord_relaxation_4f20805d as original
from amplitude_archived_canonical_material_frame_4f20805d import bind, proxy

data, radial, require = original.data, original.radial, original.require
QUANTITIES = ('total_J', 'membrane_J', 'bending_J', 'C_mm', 'torque_Nm',
              'quadrature_mid_abs', 'quadrature_exterior_abs', 'quadrature_interior_abs',
              'maximum_surface_abs')


def complete_prefix(a, path, identity, rule, arrays, step):
    def unfinished(*args):
        raise ValueError('The archived material source ends before its last block')
    require(path.is_file(), 'Missing registered source prefix')
    proof = original.chord.durable(a, path, identity, rule, arrays, unfinished)
    require(proof['restored'] == proof['blocks'], 'Incomplete source prefix')
    return proof


def comparison(first, second):
    require(all(np.isfinite(first[k]) and np.isfinite(second[k]) for k in QUANTITIES),
            'Missing primary physical quantity')
    numeric_first = {k: v for k, v in first.items() if v is not None}
    numeric_second = {k: v for k, v in second.items() if v is not None}
    table = original.joint.comparisons(numeric_first, numeric_second)
    for key in ('C_reaction_N', 'S_mm', 'S_constraint_reaction_N'):
        if key not in table:
            table[key] = dict(first=first.get(key), second=second.get(key),
                              abs_difference=None, relative_to_second=None, passes_2pct=None)
    return table


def archived(a, p, tmp):
    run, attempt, case, _, _ = p['producer'].split('/')
    manifest = data.read(a.base, f'results/runs/{run}/extension-{attempt}-{case}/run.json',
                         p['manifest_sha256'])
    require(str(manifest['run_id']) == run and str(manifest['attempt']) == attempt and
            manifest['case'] == case and manifest['source_sha'] == p['commit'] and
            manifest['script_sha256'] == p['entry_sha256'] and manifest['solver_step'] == 'failure' and
            p['execution_plan_sha256'] in manifest['job']['args'], 'Different producer')
    names = list(p['members'])
    files, proof = data.archive.fetch_members(a, p['producer'], names, tmp)
    require(proof['receipt_sha256'] == p['manifest_sha256'] and proof['members'] == p['members'],
            'Different coefficient archive')
    for name in names:
        record = manifest['outputs'][name]
        require(record['sha256'] == proof['members'][name] and
                (files/name).stat().st_size == record['bytes'], 'Changed registered member')
        if name.endswith('.npz'):
            with np.load(files/name, allow_pickle=False) as ar:
                hashes = {k + '.npy': hashlib.sha256(ar[k].tobytes(order='A')).hexdigest() for k in ar.files}
            require(hashes == record['npy_raw_payload_sha256'], 'Changed array payload ' + name)
    return files, manifest


def run(a, p, tmp):
    require(all(radial.sha(a.base/n) == s for n, s in p['operators'].items()), 'Changed readback implementation')
    files, manifest = archived(a, p, tmp)
    load = lambda name: json.loads((files/name).read_bytes())
    progress = load('correction/progress.json')
    identity = load('identity.json')
    status = load('incomplete.json')
    node = identity['contract']
    field = progress['field']
    require(status == p['observed_failure'] and progress['contract'] == node == p['contract'] and
            progress['status'] == 'G3_assessed' and field == p['field'] and field['iteration'] == 225,
            'Different stopping state')
    physical_plan = data.read(a.base, *p['physical_plan'])
    endpoint_plan = data.read(a.base, *physical_plan['endpoint_plan'])
    for registry in (physical_plan['operators'], endpoint_plan['sources']):
        require(all(radial.sha(a.base/n) == s for n, s in registry.items()), 'Changed parent frame source')
    c = data.canonical(data.lane(a, tmp, 'canonical'), endpoint_plan, tmp)
    w = original.measured.restored_w2(data.lane(a, tmp, 'W2'), endpoint_plan, tmp)
    point, g3, work, old256 = original.actual_records(a, physical_plan, endpoint_plan, c, w, tmp)
    fix, controls = original.chord.feasible(c, w)
    shell, registration = original.column.build(c, w, fix, controls[0])
    coarse, fine = c['rules'][0], w['rules'][1]
    ident = dict(plan=p['physical_plan'][1], parent=point['field'], end=w['field'],
                 rules=[coarse.meta, fine.meta], chord_parent_work=physical_plan['signed_chord_result'],
                 canonical_reference=c['shell'].target_thickness_references['full']['contract'])
    require(identity['inputs'] == ident and original.signature(ident) == node and
            identity['actual_pose_correction_sha256'] == radial.digest(fix) and
            identity['phase_control'] == point['control'] and progress['actual_previous_parent'] == point['field'],
            'Different source, controls, correction, or physical parent')
    opts = SimpleNamespace(stationarity=radial.GATE, maxiter=0)
    parent = radial.PathSolver(c['shell'], opts)
    args = copy(a)
    args.out = files
    saved_chord = proxy(original.chord, durable=complete_prefix)
    read_reference = bind(original.column.reference, chord=saved_chord)
    H, _, border = read_reference(args, shell, c, g3, point, coarse, ident, work['fields'][0])
    historical = load('one_column_natural.json')['physical_border']
    require(border['retained_natural_sha256'] == historical['retained_natural_sha256'] and
            border['archive']['sha256'] == historical['archive']['sha256'], 'Different natural reference')
    frame = original.column.natural.extend(shell, H, parent)
    solver = radial.PathSolver(shell, opts)
    x = original.native.nested.checked_x(files/field['member'], field['x_sha256'], node)
    original.joint.corrector.verify_witness(args, progress, shell, point['control'], x)
    values = {}
    source = {}
    read_source = bind(original.column.Source.evaluate, chord=saved_chord)
    for label, rule in [('G3', coarse), ('G5_256', fine)]:
        q = original.column.Source(shell, rule, args, node)
        obs, gradient, _ = read_source(q, x)
        entry = manifest['outputs'][q.latest['member']]
        require(q.latest['sha256'] == entry['sha256'] and
                radial.digest(gradient) == entry['npy_raw_payload_sha256']['gradient.npy'],
                'Restored first variation differs')
        values[label] = original.assess(shell, solver, parent, point['control'], x, gradient, obs)
        source[label] = q.latest
    old = load('initial_field.json')['assessments']['G5_256']
    w2 = {k: v['W2_256'] for k, v in old256['crossed_quantities'].items()}
    result = dict(field=field, parent=point['field'], original_W2=w['field'], contract=node, h_mm=.1,
                  degree=5, C_control='free nonnegative', S_control_mm=0, allowed=3003, physical_dimension=3010,
                  source=values, gradient_archives=source, both_sources_stationary=all(
                      v['both_projections_and_controls_pass'] for v in values.values()),
                  natural_reference=border, recovered_frame=frame, six_jet_registration=registration,
                  witness_relative=progress['resume_six_jet_relative'],
                  original_producer=p['producer'], original_stop=status, field_iterations_added=0,
                  natural_integrals_added=0, material_source_blocks_integrated=0,
                  old_canonical_to_corrected_common_G5=comparison(old, values['G5_256']),
                  independent_W2_to_corrected_common_G5=comparison(w2, values['G5_256']),
                  source_G3_128_to_G5_256=comparison(values['G3'], values['G5_256']),
                  complete_join_of_both_endpoint_bases_assessed=False, deformed_stability_assessed=False)
    data.paired.scalar_atomic_json(a.out/'first_phase_chord_result.json', result)


if __name__ == '__main__':
    bind(original.joint.main, run=run)()
