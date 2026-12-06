"""Read the measured H.6 common-zero state and signed source records in the original #238 archive."""
import json
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as source


CASE = 'H060-common-zero-joined-field-from-iteration-two-and-saved-real-inverse'
CONTRACT = 'e4c1bed7a609e8692da1eb8cc24e0428edd2744a9d9a41da4f41eb061a0a07d2'
NODE = 'eb220f331e503e133a9f5cb368dfa191d471dbb06a23a0a42181c8e9ca9a2954'
ORIGINAL_X = '35e1c784d64ab1ba6e7c35dc494be05d6a29feb8a45f1bdca3a9bad37059294c'
PLAN = '0771b673d4d82871a5b752da52efc5a13fd0074619dd6f20d1467226711c2a1b'
ANGLES = (0, 30, 45, 60, 90)
MEASURED = ('total_J', 'membrane_J', 'bending_J', 'C_mm', 'S_mm', 'C_reaction_N',
            'S_constraint_reaction_N', 'torque_Nm', 'quadrature_mid_abs', 'quadrature_exterior_abs',
            'quadrature_interior_abs', 'maximum_surface_abs')
RESIDUALS = ('projected_inf', 'legacy_L2_retained_projected_inf', 'canonical_fixed_projected_inf',
             'all_three_stationarity_pass', 'constraint_pose_pass', 'registration_min_eigen_mm2',
             'min_area_ratio')
OUTPUT = 'H060_common_zero_original_measured_state_and_source_progress.json'


def json_member(archive, name):
    raw = archive.read(name)
    return json.loads(raw), dict(member=name, bytes=len(raw), sha256=source.digest(raw))


def array_digest(value):
    return source.digest(np.ascontiguousarray(value).tobytes())


def check_field(archive, record):
    raw = archive.read(record['member'])
    source.require(source.digest(raw) == record['npz_sha256'], 'Wrong original saved coefficients')
    with np.load(BytesIO(raw), allow_pickle=False) as state:
        x = state['x']
        source.require(x.shape == (3009,) and np.isfinite(x).all() and array_digest(x) == record['x_sha256'],
                       'Different common-zero coefficient field')
    return record


def read_progress(archive, result):
    path = 'fields/i24/progress.json'
    if path not in archive.NameToInfo:
        return
    doc, owner = json_member(archive, path)
    source.require(doc['contract'] == NODE and doc['actual_previous_parent']['x_sha256'] == ORIGINAL_X,
                   'Different material field or original previous parent')
    state = check_field(archive, doc['field'])
    result['correction'] = dict(source=owner, status=doc['status'], field=state,
                                last_measured_iteration=doc['history'][-1] if doc['history'] else None,
                                history_count=len(doc['history']), G3=doc.get('G3'), G3_valid=doc.get('G3_valid'))
    result['source_prefixes'] = []
    for name in sorted(archive.NameToInfo):
        if not (name.startswith('fields/i24/source/') and name.endswith('/physical.npz')):
            continue
        raw = archive.read(name)
        with np.load(BytesIO(raw), allow_pickle=False) as packet:
            signature = str(packet['signature'])
            done = int(packet['done'])
            source.require(signature == Path(name).parent.name and 0 < done <= 556,
                           'Different original source prefix')
            result['source_prefixes'].append(dict(member=name, bytes=len(raw), sha256=source.digest(raw),
                signature=signature, completed_blocks=done, gradient_sha256=array_digest(packet['gradient']),
                canonical_gradient_sha256=array_digest(packet['canonical'])))
    meta_path = 'fields/i24/corrector_resume_cache.json'
    use_path = 'fields/i24/corrector_resume_cache_use.json'
    if use_path in archive.NameToInfo:
        use, evidence = json_member(archive, use_path)
        result['original_correction_cache_use'] = dict(source=evidence, record=use)
    if meta_path in archive.NameToInfo:
        meta, evidence = json_member(archive, meta_path)
        owner = meta['owner']
        spec = meta['array']
        source.require(owner['node_contract'] == NODE and owner['actual_previous_parent']['x_sha256'] == ORIGINAL_X
            and (owner['coefficient_count'], owner['reduced_dimension']) == (3009,3001)
            and spec['name'] == 'corrector_resume_cache.npz', 'Different cached material state')
        raw = archive.read('fields/i24/' + spec['name'])
        source.require(source.digest(raw) == spec['sha256'], 'Different original numerical resume packet')
        with np.load(BytesIO(raw), allow_pickle=False) as cache:
            source.require(cache['gradient'].shape == (3009,) and
                array_digest(cache['gradient']) == spec['gradient_sha256'], 'Different original saved G3 force')
            if meta['has_BFGS_inverse']:
                inverse = cache['inverse']
                source.require(inverse.shape == (3001,3001) and array_digest(inverse) == spec['inverse_sha256'],
                               'Different saved reduced inverse')
            result['original_correction_cache'] = dict(source=evidence, metadata=meta, bytes=len(raw),
                energy_N_mm=float(cache['energy_N_mm']), matches_latest_field=owner['physical_state_sha256']==state['x_sha256'])


def read_embedded(archive):
    records = {}
    for lab, total in (('G3', 328), ('G5', 556)):
        name = 'embedded_sources/' + lab + '.npz'
        if name not in archive.NameToInfo:
            continue
        raw = archive.read(name)
        spec = dict(member=name, bytes=len(raw), sha256=source.digest(raw))
        with np.load(BytesIO(raw), allow_pickle=False) as packet:
            done = int(packet['done'])
            contract = str(packet['contract'])
            source.require(0 < done <= total and packet['old_missing_g'].shape == (1,2985)
                and packet['canonical_shape_work'].shape == (1,39), 'Different embedded common-zero arrays')
        record = dict(source=spec, contract=contract, completed_blocks=done, total_blocks=total)
        receipt = 'embedded_sources/' + lab + '_received.json'
        if receipt in archive.NameToInfo:
            rec, ref = json_member(archive, receipt)
            row = rec['field_records']['24']
            source.require(rec['contract'] == contract and rec['completed_blocks'] == total == done
                and rec['source_npz_sha256'] == spec['sha256'] and row['field_sha256'] == ORIGINAL_X
                and row['actual_full_cartesian_new_directions'] == 24, 'Wrong embedded common-zero force receipt')
            record['received'] = dict(source=ref, original=rec)
        records[lab] = record
    return records


def checked_measurements(archive, doc):
    quantities = {}
    for label, total in (('G3', 328), ('G5', 556)):
        measured = doc['source'][label]
        owner = measured['archive']
        source.require(owner['field_sha256'] == doc['field']['x_sha256'], 'Force belongs to another field')
        if owner.get('inherited_original_field'):
            source.require(doc['same_original_x'] and owner['work_parent_contract'] == CONTRACT,
                           'Different inherited field')
        else:
            raw = archive.read(owner['file'])
            source.require(source.digest(raw) == owner['sha256'] and owner['blocks'] == total,
                           'Different final material force member')
            with np.load(BytesIO(raw), allow_pickle=False) as packet:
                source.require(int(packet['done']) == total and str(packet['signature']) == owner['source_sha256']
                    and packet['gradient'].shape == packet['canonical'].shape == (3009,)
                    and array_digest(packet['gradient']) == owner['joined_gradient_sha256']
                    and array_digest(packet['canonical']) == owner['canonical_gradient_sha256'],
                    'Final field lacks the two registered force arrays')
        quantities[label] = {k:measured[k] for k in (*MEASURED, *RESIDUALS) if k in measured}
        quantities[label]['force_source'] = owner
    return quantities


def read_endpoint(archive, result):
    path = 'fields/i24/result.json'
    family = 'H060_common_zero_joined_field_and_five_rotated_controls.json'
    if path not in archive.NameToInfo:
        source.require(family not in archive.NameToInfo, 'Missing final field for the reported five rotations')
        return
    doc, owner = json_member(archive, path)
    source.require(doc['contract'] == NODE and doc['controls'] == dict(degree=90, target_mm=0.)
        and doc['parent']['field']['x_sha256'] == ORIGINAL_X, 'Different fixed C,S endpoint')
    field = check_field(archive, doc['field'])
    quantities = checked_measurements(archive, doc)
    passed = all(quantities[lab]['all_three_stationarity_pass'] for lab in ('G3', 'G5'))
    source.require(passed == doc['source_stationarity_pass'], 'Inconsistent stationarity classification')
    result['assessed_field'] = dict(
        source=owner, field=field, original_x_unchanged=doc['same_original_x'],
        G3_correction_iterations=doc['G3_correction_iterations'], stationarity_pass=passed,
        measured=quantities, G3_to_G5=doc['source_rules_observables'], original_G5_to_joined_G5=doc['old_to_new_at_G5'])
    if family not in archive.NameToInfo:
        return
    final, evidence = json_member(archive, family)
    source.require(final['contract'] == CONTRACT and final['field'] == field and final['source_result'] == path
        and final['same_fixed_CS_field_for_all_five_material_orientations']
        and set(final['rows']) == {str(angle) for angle in ANGLES}, 'Different rotated common endpoint')
    for lab, measurement in quantities.items():
        origin = final['sources'][lab]
        force = measurement['force_source']
        source.require(origin['field'] == field['x_sha256'] and origin['full_g'] == force['joined_gradient_sha256']
            and origin['canonical_g'] == force['canonical_gradient_sha256'] and origin['source'] == force,
            'Rotated controls refer to different forces')
    rows = {}
    for angle in ANGLES:
        row = final['rows'][str(angle)]
        checks = {}
        for key in ('relative_to_original_G5', 'G3_to_G5'):
            source.require(set(row[key]) == set(MEASURED), 'Incomplete measured comparison at a rotated control')
            checks[key] = {k: [v['first'], v['second'], v['abs_difference'], v['relative_to_second'],
                               v['passes_2pct']] for k, v in row[key].items()}
        measured = {lab:{k:row['source'][lab][k] for k in RESIDUALS} for lab in ('G3', 'G5')}
        source.require(row['stationary'] == all(x['all_three_stationarity_pass'] for x in measured.values()),
                       'Different rotated stationarity flags')
        rows[angle] = dict(stationary=row['stationary'], source_stationarity=measured,
            original_connecting_i23=row['original_connecting_i23'], original_terminal=row['measured_original_terminal'],
            control_equivalence_error=row['control_equivalence_error'], **checks)
    result['five_rotated_controls'] = dict(source=evidence, comparisons_columns=[
        'first','second','absolute_difference','relative_to_second','passes_2pct'], rows=rows)


def run(a, p):
    source.require((p['run_id'], p['archive_id'], p['archive_bytes'], p['source_commit'], p['archive_sha256']) ==
        (47600992866, 15970508466, 284506456, 'dbd298dc41d2d578792275c73f1f95ddd4fd1dca',
         'cfb144b704c99fc2dddc4b8d7070abe99d72798acceb164363c7f9ae9aa24ef5'),
        'Wrong original common-zero archive')
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.out.mkdir(parents=True, exist_ok=True)
    result = dict(producer_archive={k:p[k] for k in ('run_id','source_commit','archive_id','archive_name',
        'archive_bytes','archive_sha256')}, case=CASE, source_job_id=145931187475, h_mm=.6,
        fixed_controls=dict(C_mm=0., S_mm=0.), assessed_field=None, five_rotated_controls=None,
        correction=None, new_equilibria=0, new_material_integrations=0, original_stopping_records={})
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path = Path(tmp) / 'original_common_zero.zip'
        source.archive_download(p, path)
        with ZipFile(path) as archive:
            source.require(len(archive.NameToInfo) == len(archive.infolist()), 'Duplicate original archive names')
            for name in sorted(archive.NameToInfo):
                if '/' not in name and name.endswith('.json') and name.startswith(('failure','incomplete')):
                    stop, evidence = json_member(archive, name)
                    result['original_stopping_records'][name] = dict(source=evidence, record=stop)
            if 'curve_identity.json' in archive.NameToInfo:
                identity, evidence = json_member(archive, 'curve_identity.json')
                inputs = identity['inputs']
                source.require(identity['contract'] == CONTRACT and inputs['original']['x_sha256'] == ORIGINAL_X
                    and inputs['plan'] == PLAN and inputs['connected_degrees'] == list(ANGLES) and inputs['h_mm'] == .6
                    and (inputs['physical_coefficients'], inputs['fixed_directions']) == (3009,3001),
                    'Changed common-zero physical source')
                result['material_identity'] = dict(source=evidence, contract=CONTRACT, inputs=inputs)
                result['original_embedded_sources'] = read_embedded(archive)
                read_progress(archive, result)
                read_endpoint(archive, result)
            else:
                source.require(result['original_stopping_records'] and not any(n.startswith('fields/i24/')
                    for n in archive.NameToInfo), 'Missing identity for archived field')
    source.save(a.out / OUTPUT, result)
    return result
