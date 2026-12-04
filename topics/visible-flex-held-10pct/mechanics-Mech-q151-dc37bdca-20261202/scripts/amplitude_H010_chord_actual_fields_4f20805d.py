"""Recover the two signed 0.1 mm, five-degree fields and their complete G5/256 forces."""
from copy import copy
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

import amplitude_H010_first_phase_common_angular_grid_4f20805d as paired
import amplitude_H010_W2_actual_equator_and_shoulder_4f20805d as wide

history, radial, require = paired.history, paired.radial, paired.require
archive = wide.inputs.loader.archives
read = wide.prior.signed


def lane(a, tmp, label):
    out = copy(a)
    out.out = tmp / (label + '_verified_frame')
    out.grid_dir = tmp / (label + '_grid')
    out.out.mkdir(exist_ok=True)
    out.grid_dir.mkdir(exist_ok=True)
    return out


def canonical(a, p, tmp):
    previous = read(a.base, *p['odd_plan'])
    published = read(a.base, *p['combined_registration'])['angular']
    root = a.base / published['directory']
    receipt = read(root, 'run.json', published['run_sha256'])
    measurement = read(root / 'output', 'common_angular_read.json', published['inputs']['common_angular_read.json'])
    case = receipt['case']
    producer = '/'.join(map(str, (receipt['run_id'], 1, case, published['artifact'], published['zip_sha256'])))
    saved = measurement['gradient_archive']
    require(receipt['solver_step'] == 'success' and receipt['source_sha'] == published['source'] and
            receipt['outputs'][saved['member']]['sha256'] == saved['sha256'], 'Different combined canonical force')
    files, proof = archive.fetch_members(a, producer, [saved['member']], tmp)
    require(proof['receipt_sha256'] == published['run_sha256'], 'Different paired-angle calculation')
    with np.load(files / saved['member'], allow_pickle=False) as f:
        force = f['combined'].copy()
    require(radial.digest(force) == saved['combined'], 'Changed canonical force payload')
    _, point, source, progress, fields, witness, refs = paired.parent(a, previous, tmp)
    hplan = read(a.base, *previous['history_plan'])
    paired.frame.native.install(a, previous['archived_frame'], tmp, hplan['first_point'])
    base, docs, _, _, _ = history.incoming(a, hplan, tmp)
    for member in refs:
        history.copy_member(fields, a, member, witness['members'][member])
    shell, solver, lower, rules, _, _, _ = paired.frame.prepare(a, base, docs, tmp, .1)
    field = point['field']
    x = history.nested.checked_x(fields / field['member'], field['x_sha256'], point['node_contract'])
    history.corrector.verify_witness(SimpleNamespace(out=fields), progress, shell, point['control'], x)
    require(measurement['original_field'] == field and measurement['identity']['x'] == published['x'] and
            source['physical_rules'] == [r.meta for r in rules] and rules[1].meta == measurement['rule'] and
            shell.target_thickness_references == measurement['target_references'] and shell.size == force.size == 3009,
            'Wrong canonical field, rule or natural coordinates')
    obs = measurement['union_observables']
    values, ok = paired.assessed(shell, lower, solver, point, x, force, {'min_area_ratio': obs['min_area_ratio']})
    require(ok and not values['active_C_nonnegative'] and abs(values['projected_l2'] -
            measurement['combined_phase_projection']['projected_l2']) < 1e-8, 'Changed canonical G5 projection')
    return dict(shell=shell, x=x, force=force, rules=rules, projected_l2=values['projected_l2'],
                gram_min=measurement['target_references']['full']['assessment']['actual_whitened_natural_eigenvalue_range'][0],
                energy=np.array([obs['membrane_J'], obs['bending_J']]), field=field,
                source=producer, control=point['control'])


def w2(a, p, tmp):
    cfg = read(a.base, *p['w2_solver_plan'])
    spec = read(a.base, *p['w2_registration'])
    src = spec['folder']
    receipt = read(a.base / src, 'run.json', spec['manifest_sha256'])
    result = read(a.base / src / 'output', 'W2_result.json', spec['documents']['W2_result.json'])
    identity = read(a.base / src / 'output', 'W2_identity.json', spec['documents']['W2_identity.json'])
    require(receipt['source_sha'] == spec['producer'] and receipt['script_sha256'] == spec['script_sha256'] and
            receipt['solver_step'] == 'success' and identity['contract'] == result['contract'] and
            result['source_stationary_all_rules'] and result['h_mm'] == .1, 'Different W2 field')
    pp = read(a.base, *cfg['W1_locator_request'])
    loader = wide.inputs.loader
    class ArchivedTable:
        def __new__(cls, *args, **kwargs):
            import json
            proof = json.loads((a.out / 'native_material_environment.json').read_bytes())
            return loader.native.signed_table_class(proof, a.out)(*args, **kwargs)
    with patch.object(loader.native.production, 'MaterialTable', ArchivedTable):
        old, (even, half), actual = loader.w1_fields(a, pp, tmp)
    v = actual['H150_h010_a5']
    shell, _, transfer = wide.border.build(old, v['xs'][1], even, cfg)
    ref = result['representation']
    for key in ('parent_dimension','new_dimension','signed_source_supports','actual_ring_q',
                'retained_indices_sha256','embedded_x_sha256'):
        require(transfer[key] == ref[key], 'Different W2 representation ' + key)
    registered = identity['source']['registered_rules']
    g3 = radial.RadialRule(shell._geom, 3, 256, 16)
    if g3.meta != registered[0]:
        sci = read(a.base, *pp['W1_scientific_plan'])
        loc = read(a.base, sci['locator_plan'], sci['locator_plan_sha256'])
        kdoc = read(a.base, *cfg['previous_K57_result'])
        rec = loc['signed_G5_progress'][1]
        seal = read(a.base, rec['path'], rec['sha256'])
        (g3, replay), _ = wide.W1.located.source_rules(old, seal, v['source'][0], kdoc['contract'])
        require(replay.meta == even.meta, 'W2 source Gauss recovery changed G5')
    require([g3.meta, even.meta, half.meta] == registered and g3.meta == result['measured_G3_natural']['source_rule'],
            'Different W2 source rules')
    producer = '/'.join(map(str, (spec['run'], 1, spec['case'], spec['artifact'], spec['zip_sha256'])))
    members = receipt['outputs']
    # All member names follow the original signed manifest. Progress can be absent from the Git receipt subset.
    names = ['correction/progress.json', result['actual_field']['member'], 'G5/states/g5_readback_partial.npz']
    candidates = [k for k in members if k.startswith('correction/states/') and
                  k.endswith(result['actual_field']['x_sha256'] + '-witness.npz')]
    require(len(candidates) == 1, 'Missing signed W2 witness')
    names += candidates
    files, proof = archive.fetch_members(a, producer, names, tmp)
    progress = read(files, names[0], members[names[0]]['sha256'])
    field = result['actual_field']
    require(proof['receipt_sha256'] == spec['manifest_sha256'] and progress['field'] == field and
            progress['contract'] == identity['contract'] and progress['sample_witness']['file'] == candidates[0],
            'Wrong W2 field or evidence')
    x = history.nested.checked_x(files / field['member'], field['x_sha256'], progress['contract'])
    wide.corrector.verify_witness(SimpleNamespace(out=files), progress, shell, result['control'], x)
    token = history.nested.signature(dict(state=radial.digest(x), rule=even.meta, contract=result['contract'], chunk=32))
    obs, force = wide.W1.raw(files / names[2], token, shell.size)
    wide.W1.checked_obs(result['G5'], obs)
    require(proof['members'][names[2]] == result['G5']['full_g_npz_sha256'] and
            radial.digest(force) == members[names[2]]['npy_raw_payload_sha256']['gradient.npy'] and
            result['G5']['stationarity_pass'] and not result['G5']['active_C_nonnegative'] and
            result['W2_whitening']['complete_reference_gram_inf'] < 1e-5, 'Incomplete W2 field force')
    return dict(shell=shell, x=x, force=force, rules=(g3, even), projected_l2=result['G5']['projected_l2'],
                gram_min=1-result['W2_whitening']['complete_reference_gram_inf'],
                energy=np.array([obs['membrane_J'],obs['bending_J']]), field=field,
                source=producer, control=result['control'])
