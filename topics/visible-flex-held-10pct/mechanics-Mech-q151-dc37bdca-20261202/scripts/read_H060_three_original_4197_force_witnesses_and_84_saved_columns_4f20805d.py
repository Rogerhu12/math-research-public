"""Read three original 4197 force witnesses and project them onto the 84 surviving columns.

This Actions reader uses complete recorded material gradients, the original
contact at the common point, and the saved pressure and phase columns.
"""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from types import FunctionType
from zipfile import ZipFile

for variable in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'BLIS_NUM_THREADS'):
    os.environ[variable] = '1'

import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-H060-three-original-4197-force-witnesses-v1'
CASE = 'read-H060-three-original-4197-forces-and-84-saved-columns'
RESULT = 'H060_three_original_4197_forces_and_84_saved_projections.json'
BANK = 'H060_three_original_4197_physical_force_witnesses.npz'
RULES = ('g5t8192', 'g5t4096', 'g3t4096')
I = np.r_[np.arange(4131), np.arange(4155, 4227)]
J = np.arange(4131, 4155)


def raw(v):
    return sha256(np.ascontiguousarray(v).tobytes()).hexdigest()


def check_vector(x, n):
    io.require(x.shape == (n,) and x.dtype == np.dtype('<f8') and np.isfinite(x).all(),
               'Different saved finite float64 physical vector')


def source_row(item):
    return [item['member'], item['bytes'], item['sha256']]


def checked_zip(archive):
    names = archive.namelist()
    io.require(len(names) == len(set(names)), 'Duplicate original ZIP member')
    return archive


def recorded_member(archive, item):
    return io.signed_member(archive, source_row(item))


def literal_array(archive, rec, prefix=''):
    values = io.array(archive, [prefix + rec['path'], None, rec['npz_sha256']])
    io.require(list(values.shape) == rec['shape'] and raw(values) == rec['raw_sha256']
               and values.dtype == np.dtype('<f8') and np.isfinite(values).all(),
               'Different recorded pressure or phase array')
    return values


def registered_inputs(p, physical, work):
    transport = io.module(physical['transport'])
    io.require(physical['archives'] == p['archives'] and physical['preserved'] == p['preserved'],
               'Different actual 615 physical inputs or their backup registrations')
    field, delivery, waited = transport.backup_file(physical['archives']['field'], work)
    paths = {'field': field}
    origins = {'field': dict(source=p['archives']['field'], delivery=delivery,
                             actual_rate_wait_seconds=waited)}
    for name in ('pressure', 'phases'):
        original = io.spec(physical['archives'][name])
        binding = physical['preserved'][name]

        def select(plan_ref, received):
            io.require(plan_ref == physical['inventory'] and received == original,
                       'Different saved coordinate input registration')
            return binding

        selected_record = FunctionType(transport.selected_record.__code__,
                                       dict(transport.selected_record.__globals__, signed=io.doc))
        materialize = FunctionType(transport.materialize.__code__,
                                   dict(transport.materialize.__globals__, original_identity=io.spec,
                                        settings=select, selected_record=selected_record))
        path = work / ('original_%d.zip' % original['archive_id'])
        result = materialize(physical['inventory'], original, path, work)
        io.require(result['original_zip_bytes_verified'], 'Missing verified original coordinate ZIP')
        paths[name] = path
        origins[name] = dict(source=original, delivery=result['delivery'], backup=binding['backup'],
                             receipt=binding['receipt'])
    for name, path in paths.items():
        spec = physical['archives'][name]
        io.require(path.stat().st_size == spec['archive_bytes'] and io.digest(path) == spec['archive_sha256'],
                   'Different whole signed ZIP for ' + name)
    return paths, origins


def surviving_columns(paths, physical):
    old_frame = io.doc(physical['old_frame'])
    registered = io.doc(physical['registered_4197'])
    with ZipFile(paths['phases']) as outer:
        pack = checked_zip(outer)

        def document(name):
            return json.loads(io.signed_member(pack, [name, None, registered['members'][name]]))

        frame = document('reference/frame.json')
        io.require(frame == old_frame, 'Different original 4203-row frame')
        pressure = document('reference/retained_pressure.json')
        top = literal_array(pack, pressure['stored_cross'], 'reference/')
        phase = literal_array(pack, frame['arrays']['phase_modes'], 'reference/')
    with ZipFile(paths['pressure']) as outer:
        pack = checked_zip(outer)
        nested = json.loads(pack.read('nested_reference.json'))
        bottom = literal_array(pack, nested['arrays']['B'])
    io.require(top.shape == (4119, 72) and bottom.shape == (72, 72) and phase.shape == (4203, 12)
               and raw(bottom) == pressure['owner']['B'], 'Different original 84 columns')
    # The original F51 embedding inserts 24 physical rows after original row 4130.
    # The 72 pressure rows at expanded 4155:4227 have original row indices 4131:4203.
    columns = np.zeros((4203, 84))
    columns[:4119, :72] = top
    columns[4131:, :72] = bottom
    columns[:, 72:] = phase
    proof = dict(top=pressure['stored_cross'], bottom=nested['arrays']['B'],
                 phases=frame['arrays']['phase_modes'], rows='old 4203 in their original order',
                 shape=list(columns.shape), raw=raw(columns), pressure_columns=[0, 72], phase_columns=[72, 84])
    return columns, proof


def independent_source(pack, old, tag, x, d, owner):
    cursor = old['cursors'][tag]
    current = old['current_sources'][tag]
    detail = json.loads(recorded_member(pack, current['source']))['source_results'][tag]
    observed = detail['observed']
    io.require(detail['checkpoint_sha256'] == cursor['member']['sha256']
               and observed == current['observed'] and observed['proper_pose']
               and observed['constraint_residual'] < 1.e-7
               and (observed['x_sha256'], observed['d_sha256'], observed['operator_identity'],
                    observed['source_rule']) == (x, d, owner['operator'], tag),
               'Different historical observed force at the independent source')
    with np.load(BytesIO(recorded_member(pack, cursor['member'])), allow_pickle=False) as archive:
        meta = json.loads(archive['metadata'].item())
        G = archive['G'].copy()
        io.require(set(archive.files) == {'metadata', *meta['payload']}
                   and meta['payload'] == cursor['payload'] == {k: raw(archive[k]) for k in meta['payload']}
                   and meta['identity'] == cursor['identity']
                   and meta['identity']['group'] == dict(root=owner, accepted=x, check=tag)
                   and meta['identity']['state_sha256'] == [x]
                   and meta['done'] == cursor['done'] == cursor['total'] == meta['identity']['schedule_length']
                   and G.shape == (1, 4203), 'Different completed independent accumulator')
    g = G[0].copy()
    check_vector(g, 4203)
    io.require(raw(g) == cursor['payload']['G'], 'Different independent G row')
    return g, observed, dict(gradient_member=cursor['member'], completed_tiles=cursor['done'],
                             observed_member=current['source'], payload=cursor['payload'])


def measured_forces(path, old, recorded, actual, stage_request):
    primary = recorded['report']['sources']['g5t8192']
    saved = recorded['saved_inventory']
    with ZipFile(path) as outer:
        pack = checked_zip(outer)
        io.require(json.loads(recorded_member(pack, recorded['measured_member'])) == recorded['report']
                   and recorded['verified_archive_read'] and recorded['archive']['archive_sha256'] == io.digest(path)
                   and primary['retained_total_action_verified'] and primary['physical_response_verified'],
                   'Different 545 source, original primary force or historical readback')
        inventory = json.loads(recorded_member(pack, saved))
        capsules = [r for r in inventory if r['member'] == 'point_inputs/completed_4197_original_zip.npz']
        io.require(len(capsules) == 1, 'Missing original 4197 ZIP capsule')
        with np.load(BytesIO(recorded_member(pack, capsules[0])), allow_pickle=False) as capsule:
            enc = capsule['data']
            io.require(capsule.files == ['data'] and enc.dtype == np.uint8
                       and enc.shape == (old['archive']['archive_bytes'],), 'Different 4197 original ZIP container')
            inner = enc.tobytes()
        io.require(stage_request['archive'] == old['archive'] and old['verified_archive_read']
                   and sha256(inner).hexdigest() == old['archive']['archive_sha256'], 'Different original 4197 ZIP')
        with np.load(BytesIO(recorded_member(pack, primary['forces'])), allow_pickle=False) as f:
            full_shell = f['full_shell'].copy()
            full_contact = f['full_contact'].copy()
            added = f['added_projected'].copy()
    for v in (full_shell, full_contact):
        check_vector(v, 4227)
    check_vector(added, 24)
    full = full_shell + full_contact
    retained = full[I]
    gc = full_contact[I]
    state = actual['current']['actual']
    history = primary['contact_history']
    io.require([v['point'] for v in history] == ['z', 'x0', 'x1']
               and history[-1]['retained_contact_raw'] == history[-1]['original_contact_raw'] == raw(gc)
               and raw(full) == state['physical_total'] == primary['raw_total']
               and raw(full_shell) == state['shell_gradient'] == primary['raw_full_shell']
               and raw(full_contact) == state['contact_gradient'] == primary['raw_full_contact']
               and raw(added) == primary['raw_added'] and raw(retained) == primary['raw_retained_total']
               and primary['point'] == state['x_sha256'] and primary['travel'] == state['d_sha256'],
               'Different recorded retained force, point or primary contact history')

    with ZipFile(BytesIO(inner)) as outer:
        pack = checked_zip(outer)
        ref = old['verified_primary']['source']
        first = json.loads(recorded_member(pack, ref))
        io.require(first == old['verified_primary']['receipt'] and first['original_primary_check_passed']
                   and first['new_8192_material_tiles'] == 0 and first['primary_source'] == RULES[0],
                   'Different verified original primary')
        owner = first['identity']
        accepted = old['accepted']
        member = dict(member='source434/accepted.npz', **accepted['member'])
        with np.load(BytesIO(recorded_member(pack, member)), allow_pickle=False) as f:
            meta = json.loads(f['metadata'].item())
            x, d, g = (f[k].copy() for k in ('x', 'd', 'gradient'))
        check_vector(x, 4203)
        check_vector(d, 2)
        check_vector(g, 4203)
        io.require([raw(x),raw(d),raw(g)] == first['current'] == [accepted[k] for k in ('x','d','g')]
                   and primary['retained_x'] == raw(x) and primary['travel'] == raw(d)
                   and meta['identity'] == owner and meta['field'] == accepted['field'] == primary['signed_field_observables']
                   and first['raw_projected'] == accepted['projected_total']
                   and first['orthogonal_residual'] == accepted['field']['projected_inf'] == primary['original_parent_projected_inf']
                   and raw(g) == raw(full_shell[I]) and raw(g + gc) == raw(retained), 'Different original primary witness')
        shell = {RULES[0]: g}
        measured = {RULES[0]: accepted['field']}
        members = {RULES[0]: dict(gradient_member=member, original_projection_receipt=ref,
                                  original_projected_raw=first['raw_projected'])}
        for tag in RULES[1:]:
            shell[tag],measured[tag],members[tag] = independent_source(pack, old, tag, raw(x), raw(d), owner)
    return (x, d, gc, shell, measured, members, owner,
            dict(field_member=primary['forces'], capsule=capsules[0], internal_archive=old['archive'],
                 full_x=state['x_sha256'], full_TOTAL=raw(full), retained_TOTAL=raw(retained),
                 contact_history=history, contact_raw=raw(gc), added_raw=raw(added), added_inf=float(max(abs(added)))))


def run(a):
    plan_ref = [a.plan.resolve().relative_to(BASE).as_posix(), a.plan_sha256]
    p = io.doc(plan_ref)
    jobpath = a.plan.with_name(a.plan.stem + '_job.json')
    jr = [jobpath.resolve().relative_to(BASE).as_posix(), io.digest(jobpath)]
    io.require(p['schema'] == SCHEMA and os.environ['CASE'] == p['case'] == CASE
               and p['entry'] == [HERE.relative_to(BASE).as_posix(), io.digest(HERE)]
               and io.doc(jr) == dict(name=CASE, script=HERE.name, args=['--plan','{task}/'+plan_ref[0],
                     '--plan-sha256',plan_ref[1],'--grid-dir','{grid}','--out','{out}']),
               'Different actual witness reader registration')
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.out.mkdir(parents=True, exist_ok=True)
    io.CACHE = a.grid_dir / 'registered_small_inputs'
    io.CACHE.mkdir(parents=True, exist_ok=True)
    io.FIXED = {r['path']:r for r in p['fixed_sources']}
    numerical = io.doc(p['physical'])
    io.FIXED.update({r['path']:r for r in numerical['fixed_sources']})
    recorded, old, actual, stage = [io.doc(p[k]) for k in ('force_receipt','independent_receipt','physical_receipt','stage')]
    io.require(io.digest(Path(io.__file__)) == p['input_helper'][1] and numerical['current'] == p['force_receipt']
               and actual['old_field'] == p['force_receipt'] and actual['archive_read_complete']
               and actual['physical'] == p['physical'] and actual['current']['accepted_new_steps'] == 0
               and actual['original_545_primary'] == recorded['report']['sources'][RULES[0]]['forces']
               and stage['completed_4197_receipt'] == p['independent_receipt']
               and stage['archive'] == old['archive'], 'Different historical force and physical measurement chain')
    freeze = io.doc(p['freeze'])
    io.require(freeze['source_commit'] == p['contact_implementation']['commit']
               and freeze['source_files_sha256'][p['contact_implementation']['path']] == p['contact_implementation']['sha256']
               and old['producer']['selection'] == 'z_x0_x1' and old['producer']['entry'] == p['independent_worker']
               and old['producer']['core'] == p['independent_core'], 'Different historical contact evaluation order')
    for item in (p['independent_worker'],p['independent_core'],p['embedding'],p['stage_implementation'],
                 [p['contact_implementation']['path'],p['contact_implementation']['sha256']]):
        io.signed(item)
    with TemporaryDirectory(prefix='H060_witnesses_',dir=a.grid_dir) as work:
        paths, deliveries = registered_inputs(p, numerical, Path(work))
        W, columns = surviving_columns(paths, numerical)
        x,d,gc,shell,observed,members,owner,primary = measured_forces(paths['field'],old,recorded,actual,stage)
    saved_known = actual['current']['actual']['original_scale']['details']['known_actual_projection']
    io.require(len(saved_known) == 108 and np.isfinite(saved_known).all(), 'Missing the original 108 component measurements')
    absW = np.abs(W)
    eps = np.finfo(np.float64).eps
    vectors = dict(x=x, d=d, shared_contact=gc)
    rows = {}
    primary_contact = observed[RULES[0]]
    comparison_keys = ('contact_J','finger_N','finger_travel_mm','finger_J','upper_drive_torque_Nm')
    for tag in RULES:
        g = shell[tag]
        total = g + gc
        projected = W.T @ total
        check_vector(projected,84)
        obs = observed[tag]
        same = all(obs.get(k) == primary_contact.get(k) for k in comparison_keys)
        io.require(all(k in obs and k in primary_contact for k in comparison_keys) and
                   np.isfinite(obs['projected_inf']) and obs['projected_inf'] >= 0, 'Missing historical force components')
        allowance = (4 * 4227 * eps) * (absW.T @ np.abs(total))
        r = float(obs['projected_inf'])
        excess = np.abs(projected) - r
        checked = dict(original_infinity_norm=r, margin_to_original_tolerance=2.e-5-r,
                       pressure_inf=float(max(abs(projected[:72]))), phase_inf=float(max(abs(projected[72:]))),
                       original_r_minus_abs_component=(r-np.abs(projected)).tolist(),
                       exceed_original_r_beyond_dot_allowance=np.flatnonzero(excess>allowance).tolist(),
                       primary_84_observation=None, historical_independent_contact_raw=None)
        if tag == RULES[0]:
            prior = np.asarray(saved_known[:84], dtype=np.float64)
            difference = projected-prior
            checked['primary_84_observation'] = dict(raw=raw(prior), values=prior.tolist(),
                difference=difference.tolist(), within_dot_allowance=bool(np.all(np.abs(difference)<=allowance)))
            checked['historical_independent_contact_raw'] = primary['contact_raw']
        vectors[tag+'_shell'] = g
        vectors[tag+'_total'] = total
        vectors[tag+'_known84'] = projected
        rows[tag] = dict(source=members[tag], x=raw(x), d=raw(d), operator=owner['operator'],
            shell_raw=raw(g), total_raw=raw(total), known84_raw=raw(projected),
            known84_values=projected.tolist(), dot_roundoff_estimate=allowance.tolist(),
            recorded_source_rule=obs['source_rule'], signed_contact_scalars_equal_to_primary=same,
            projection_checks=checked)
    file = a.out / BANK
    temp = file.with_suffix('.partial')
    with temp.open('wb') as stream:
        np.savez_compressed(stream, **vectors)
    with np.load(temp,allow_pickle=False) as bank:
        hashes = {k:raw(v) for k,v in vectors.items()}
        io.require(set(bank.files) == set(hashes) and {k:raw(bank[k]) for k in bank.files} == hashes,
                   'Different written force witness bank')
    temp.replace(file)
    result = dict(schema=SCHEMA, reader=plan_ref, job=jr, entry=p['entry'],
        execution=dict(case=CASE,run_id=int(os.environ['GITHUB_RUN_ID']),attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),
                       source_commit=os.environ['GITHUB_SHA']), previous_measurements={k:p[k] for k in
                       ('force_receipt','independent_receipt','physical_receipt')}, acquired=deliveries,
        primary=primary, original_operator=owner['operator'], original_W_raw=owner['W'], columns=columns,
        physical_x=raw(x), travel=raw(d), retained_indices_raw=raw(I), added_indices=J.tolist(), rules=rows,
        contact_provenance=dict(worker=p['independent_worker'], core=p['independent_core'],
            band_source=p['contact_implementation'], embedding=p['embedding'],
            recorded_sequence=['z','x0','x1','x1','x1'],
            basis='Each independent read used the same controller and x1. A refreshed band anchor sets its bound to zero on the first x1 and keeps zero on the next. An unrefreshed anchor stays unchanged. Both branches repeat the same candidate rows and arithmetic. The two independent totals are newly formed from the signed shell vectors and the verified primary contact slice.'),
        bank=[BANK,file.stat().st_size,io.digest(file)], payload=hashes,
        units='Original physical force and allowed-coordinate work derivatives in the registered solver convention.',
        integrations=0, new_contact_evaluations=0, equilibria=0, new_accepted_steps=0,
        full_M28_projection_recovered=False, new_stationarity_decision=None)
    io.save(a.out/RESULT,result)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args = parser.parse_args()
    try:
        run(args)
    except Exception as exc:
        io.save(args.out/'H060_three_force_witness_read_failure.json',
                dict(type=type(exc).__name__,message=str(exc),integrations=0,equilibria=0))
        raise
