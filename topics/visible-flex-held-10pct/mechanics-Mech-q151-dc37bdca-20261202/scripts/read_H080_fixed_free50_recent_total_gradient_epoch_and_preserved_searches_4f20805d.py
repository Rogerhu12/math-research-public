"""Read a true free50 recent-total-gradient epoch and both preserved searches.

The signed original field, source, trial and Armijo parsers still perform the
physical checks. This adapter distinguishes the real outer producer and the
two real search namespaces, and verifies saved optimizer-input provenance.
"""
import argparse
from hashlib import sha256
from io import BytesIO
import gzip
import importlib
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import FunctionType
from zipfile import ZipFile

import numpy as np
import read_H080_fixed_free50_scaled_gradient_epoch_and_retained_441_material_search_4f20805d as legacy_reader

OLD_READER = ['scripts/read_H080_fixed_free50_scaled_gradient_epoch_and_retained_441_material_search_4f20805d.py',
              'c0739b5244f5662c6e1adc08e00c3264b1ea929382a9967c1ae6aa811098817d']
PRODUCER = ["scripts/contact_H080_fixed_free50_new_directions_from_recent_positive_total_gradient_pairs_4f20805d.py","f0bf2436645a28c2764ee8f0b15d241fdcd7f4a48e90bab48b0983e3d618418c"]
BASELINE_READER = ['scripts/read_fixed_free_total_gradient_material_fields_and_searches_from_their_signed_archives_4f20805d.py',
                   '4e844319fc2df9b090c4a3cbdedfadc9e16eb9a51ce6580db2f624ad81b3fd87']
BASELINE_PLAN = ['parameters/read_H080_fixed_free50_total_gradient_field_from_the_completed_441_archive_4f20805d.json',
                 'bbfae8fb170be2c7dc8a7daa1d01a96a0284dd3933a539b8c440879c8805bd0c']
old = legacy_reader.old
BASE, check = old.BASE, old.check
RESULT = 'current_H080_free50_recent_total_gradient_field_and_preserved_searches.json'
FAILURE = 'H080_free50_recent_total_gradient_read_failure.json'


def signed_module(module, ref):
    old.signed_module(module, ref)


def sources():
    signed_module(legacy_reader, OLD_READER)
    signed_module(old, BASELINE_READER)
    p = old.compact.signed(BASELINE_PLAN)
    signed_module(old.fields, p['field_reader'])
    signed_module(old.compact, p['compact_reader'])
    return p


def read_namespaces(b, key, physical, old_epoch, parent, out, w, epoch):
    fields = old.fields
    collected = []
    iterations = []
    for folder, owner in ((w.module(w.LEGACY).EPOCH, old_epoch), (w.EPOCH, epoch)):
        branch = {}
        reader = FunctionType(fields.search_records.__code__,
                              dict(fields.search_records.__globals__, POSITIVE=folder))
        reader(b, key, dict(physical=physical, epoch=owner), parent, branch)
        collected.append(branch)
        iterations.append({r['iteration'] for r in branch['saved_directions']})
    check(not (iterations[0] & iterations[1]), 'Two registered direction namespaces at one accepted iteration')
    for key0 in ('saved_directions', 'saved_trial_coordinates', 'measured_trial_decisions'):
        out[key0] = sorted(collected[0][key0]+collected[1][key0],
                           key=lambda r:(r['iteration'], r['source'][0]))


def active_policy(row, legacy, w, helper, first):
    check(row['iteration'] >= 17 and row['projected_work_Nmm'] < 0,
          'Different actual free50 descent')
    if row['source'][0].startswith(legacy.EPOCH+'/'):
        check(row['mode'] == 'new diagonal descent', 'Changed original diagonal policy')
    else:
        check(row['source'][0].startswith(w.EPOCH+'/') and row['iteration'] >= first and
              row['mode'] in (helper.MODE, 'new diagonal descent'),
              'Different actual recent-total-gradient policy or namespace')


def original_parser(w, helper, epoch, first):
    source = inspect.getsource(legacy_reader.inspect_archive)
    before = """    epoch_search=FunctionType(fields.search_records.__code__,dict(fields.search_records.__globals__,POSITIVE=w.EPOCH))
    def read_epoch(members,key0,physical,parent,out):
        check(physical==marker,'Different inner search owner')
        epoch_search(members,key0,dict(physical=marker,epoch=epoch),parent,out)
"""
    after = """    def read_epoch(members,key0,physical,parent,out):
        check(physical==marker,'Different inner search owner')
        both_namespaces(members,key0,physical,epoch,parent,out)
"""
    guard = """        check(v['iteration']>=17 and v['mode']=='new diagonal descent' and v['projected_work_Nmm']<0 and
              v['source'][0].startswith(w.EPOCH+'/'),'Different active policy or namespace')
"""
    check(source.count(before) == source.count(guard) == 1, 'Different signed search-parser boundaries')
    def both(b, key, physical, old_epoch, parent, out):
        return read_namespaces(b, key, physical, old_epoch, parent, out, w, epoch)
    def policy(row, legacy):
        return active_policy(row, legacy, w, helper, first)
    scope = dict(legacy_reader.inspect_archive.__globals__, both_namespaces=both, check_policy=policy)
    changed = source.replace(before, after).replace(guard, '        check_policy(v,w)\n')
    exec(compile(changed, str(Path(__file__))+'::signed_original_field_readback', 'exec'), scope)
    return scope['inspect_archive']


def current_arrays(b, state):
    data, ref = b.read('accepted_material_field.npz')
    check(ref == state['state']['source'], 'Different current accepted array member')
    with np.load(BytesIO(data), allow_pickle=False) as z:
        a = {k:z[k].copy() for k in ('x', 'd', 'secant_s', 'secant_y')}
        m = json.loads(z['metadata'].item())
    payload = [old.fields.raw(a[k]) for k in ('x', 'd', 'secant_s', 'secant_y')]
    check(payload == state['state']['payload'] == m['payload'] and m['history'] == state['history'] and
          all(np.isfinite(v).all() for v in a.values()), 'Different accepted field or shell-secant payload')
    return a


def endpoint(b, point, operator, size):
    root = 'material_fields/'+'_'.join(point)+'/g5t1024'
    doc, document = b.doc(root+'_measured.json')
    section = doc['orders']['8']
    obs, ref = section['actual'], section['arrays']['projected_total']
    check([obs[k] for k in ('x_sha256', 'd_sha256', 'operator_identity', 'source_rule')] ==
          [*point, operator, 'g5t1024_rect8'], 'Different measured total-gradient endpoint')
    name = root+'/order_8/'+ref['path']
    data, member = b.read(name)
    check(sha256(data).hexdigest() == ref['npz_sha256'], 'Different archived endpoint force')
    with np.load(BytesIO(data), allow_pickle=False) as z:
        values = z['values'].copy()
    check(old.fields.raw(values) == ref['raw_sha256'] and tuple(ref['shape']) == values.shape == (size,) and
          np.isfinite(values).all(), 'Different total force component')
    return values, dict(point=point, measurement=document, force=member, raw=ref['raw_sha256'])


def models(b, result, arrays, w, helper, epoch, policy):
    records, used = [], set()
    history = result['accepted_field']['history']
    operator = result['material_frame']['operator']
    cache = {}
    for direction in old.compact.records(result.get('_all_recent_directions', [])):
        if not direction['source'][0].startswith(w.EPOCH+'/'):
            continue
        owner, hashes, vectors, ref = old.fields.search_arrays(b, direction['source'][0])
        check(owner['origin']['epoch'] == epoch and ref == direction['source'] and
              owner['i'] == direction['iteration'] and owner['delta'] == hashes['delta'],
              'Different actual new-epoch direction')
        if direction['mode'] == 'new diagonal descent':
            records.append(dict(i=owner['i'], mode=direction['mode'], direction=ref,
                                source='the complete signed original diagonal fallback'))
            continue
        choice = owner['choice']
        check(direction['mode'] == helper.MODE and owner['selector'] == PRODUCER and
              choice['policy'] == w.POLICY and choice['helper'] == w.HELPER,
              'Different proposal source')
        name = w.MODELS+'/'+str(owner['i'])+'/model.npz'
        check(choice['model'][0] == name, 'Different optimizer-input namespace')
        model_owner, payload, inputs, model_ref = old.fields.search_arrays(b, name)
        used.add(name)
        check(model_ref == choice['model'] and model_owner['schema'] == w.SCHEMA and
              model_owner['operator'] == operator and model_owner['policy'] == w.POLICY and
              model_owner['helper'] == w.HELPER and
              all(model_owner['parent'][k] == owner[k] for k in model_owner['parent']) and
              set(inputs) == {'seed_diagonal', 'steps', 'total_differences'},
              'Different saved inverse-BFGS input owner')
        record = model_owner['record']
        selected = [r for r in record['pair_checks'] if r['selected']]
        n = len(selected)
        size = len(vectors['gradient'])
        check(1 <= n <= policy['history_window'] and record['selected_pairs'] == n and
              inputs['seed_diagonal'].shape == (size,) and (inputs['seed_diagonal'] > 0).all() and
              inputs['steps'].shape == inputs['total_differences'].shape == (n, size) and
              payload['seed_diagonal'] == record['seed_diagonal'] and
              payload['steps'] == record['steps'] and payload['total_differences'] == record['total_differences'] and
              record['gradient'] == hashes['gradient'] and record['delta'] == hashes['delta'] and
              np.isfinite([record['radius'], record['scale'], record['actual_slope_Nmm']]).all() and
              record['radius'] == owner['radius'] and 0 < record['scale'] <= 1 and
              record['actual_slope_Nmm'] < 0 and record['stored_secant_y_used'] is False and
              record['new_integrations'] == 0 and
              record['selected_sources'] == [r['source'] for r in selected],
              'Different positive-total-gradient proposal inputs')
        evidence = []
        seen = []
        for k, row in enumerate(selected):
            sample = row['source']
            j = sample['i']
            check(max(policy['first_transition'], owner['i']-policy['history_window']) <= j < owner['i'] and
                  j < len(history) and history[j]['i'] == j, 'Different recent accepted secant')
            start = [history[j-1]['x'], history[j-1]['d']]
            end = [history[j]['x'], history[j]['d']]
            check(sample['parent'] == start and sample['endpoint'] == end and
                  start[1] == end[1] == owner['d'], 'Different fixed-travel secant endpoints')
            for point in (start, end):
                key = tuple(point)
                if key not in cache:
                    cache[key] = endpoint(b, point, operator, size)
            before, before_ref = cache[tuple(start)]
            after, after_ref = cache[tuple(end)]
            expected_y = after-before
            check(sample['g'] == [old.fields.raw(before), old.fields.raw(after)] and
                  row['s'] == old.fields.raw(arrays['secant_s'][j]) == old.fields.raw(inputs['steps'][k]) and
                  row['total_y'] == old.fields.raw(expected_y) == old.fields.raw(inputs['total_differences'][k]),
                  'Different actual accepted step or measured total-gradient difference')
            values = [row[v] for v in ('s_norm', 'total_y_norm', 's_total_y', 'selection_bound')]
            check(np.isfinite(values).all() and row['s_norm'] > 0 and row['total_y_norm'] > 0 and
                  row['selection_bound'] == policy['positive_curvature_relative']*row['s_norm']*row['total_y_norm'] and
                  row['s_total_y'] > row['selection_bound'], 'Different recorded positive-curvature selection')
            seen.append(j)
            evidence.append(dict(i=j, s=row['s'], total_y=row['total_y'],
                                 parent=before_ref, endpoint=after_ref))
        check(seen == sorted(set(seen)), 'Repeated or reordered L-BFGS input pair')
        records.append(dict(i=owner['i'], mode=direction['mode'], direction=ref, inputs=model_ref,
                            total_gradient_pairs=evidence, stored_shell_secants_unchanged=True))
    orphaned = []
    for name in sorted(b.names):
        path = Path(name)
        if path.parts[:1] == (w.MODELS,) and path.suffix == '.npz' and name not in used:
            check(path.as_posix() == name and '..' not in path.parts and
                  len(path.parts) == 3 and path.parts[1].isdigit() and path.name == 'model.npz',
                  'Different uncommitted optimizer-input member')
            orphaned.append(dict(source=b.read(name)[1],
                                 status='saved optimizer inputs not referenced by a committed direction'))
    return records, orphaned


def read_case(p, a):
    check(p['producer'] == PRODUCER and p['original_reader'] == OLD_READER and
          p['baseline_reader'] == BASELINE_READER and p['baseline_reader_plan'] == BASELINE_PLAN and
          p['producer_request'] and p['producer_job'] and p['archive'],
          'A real completed outer producer is required')
    contract = sources()
    w = importlib.import_module(Path(PRODUCER[0]).stem)
    signed_module(w, PRODUCER)
    q, inner, root, previous, frozen, old_epoch, epoch = w.read_plan(p['producer_request'])
    reg, job = w.job_registration(p['producer_request'])
    check(reg == p['producer_job'], 'Different actual physical job')
    old.check_archive(p['archive'], p['expected_execution'], job)
    register = w.marker(p['producer_request'], q, epoch, p['archive']['run_id'], p['archive']['source_commit'])
    legacy, helper = w.module(w.LEGACY), w.module(w.HELPER)
    check(contract['producer'] == frozen['producer'] and len(contract['cases']) == 1 and
          contract['cases'][0]['archive'] == frozen['archive'], 'Different original field-reading contract')
    native = legacy.signed(inner['original_request'])
    start = legacy.signed(native['received'])
    old.signed_module(old.fields.prior, native['receipt_reader'])
    inner_row = dict(key='H080_free50', worker=inner['original_worker'])
    transport = importlib.import_module('receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d').recover
    actual_job = transport.metadata('/actions/jobs/'+str(p['archive']['job_id']))
    check(actual_job['id'] == p['archive']['job_id'] and actual_job['name'] == job['name'] and
          actual_job['run_id'] == p['archive']['run_id'] and actual_job['head_sha'] == p['archive']['source_commit'],
          'Different physical Actions execution')
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path = Path(tmp)/'physical.zip'
        old.fields.prior.archive_download(p['archive'], path)
        check(path.stat().st_size == p['archive']['archive_bytes'] and
              sha256(path.read_bytes()).hexdigest() == p['archive']['archive_sha256'],
              'Different actual physical ZIP')
        with ZipFile(path) as z:
            names = z.namelist()
            check(len(names) == len(set(names)), 'Duplicate physical member')
            b = old.fields.prior.Members(z)
            actual, actual_ref = b.doc(w.ORIGIN)
            restored, restored_ref = b.doc(w.RESTORED)
            check(actual == register and restored['received'] == q['received'] and
                  restored['archive'] == previous['archive'] and
                  restored['accepted_source'] == previous['accepted_field']['state']['source'] and
                  restored['accepted_steps'] == len(previous['accepted_field']['history']),
                  'Different outer producer or restored accepted field')
            parse = original_parser(w, helper, epoch, len(root['accepted_field']['history']))
            out = parse(legacy, old.fields, old.compact, z, p, inner, frozen, old_epoch,
                        root['epoch_origin'], native, start, inner_row)
            current = out['accepted_field']
            arrays = current_arrays(b, current)
            n = len(previous['accepted_field']['history'])
            check(current['history'][:n] == previous['accepted_field']['history'] and
                  [old.fields.raw(arrays[k][:n]) for k in ('secant_s', 'secant_y')] ==
                  previous['accepted_field']['state']['payload'][2:] and
                  (len(current['history']) > n or out['current_x_d'] == previous['current_x_d']),
                  'Changed prior accepted displacement or shell-secant prefix')
            inherited = old.previous_search(b, previous)
            cursors = old.inherited_cursors(b, previous, out['search']['current_or_pending_material'])
            # Parse both namespaces again into small local tables for complete
            # optimizer provenance; there is no material integration here.
            tables = {}
            marker, _ = old.fields.registered_restart(b, inner_row, native, start, native['received'])
            read_namespaces(b, 'H080_free50', marker, old_epoch, start, tables, w, epoch)
            out['_all_recent_directions'] = tables['saved_directions']
            model_rows, orphaned = models(b, out, arrays, w, helper, epoch, w.signed(w.POLICY))
            out.pop('_all_recent_directions')
            out.update(recent_total_gradient_origin=actual, recent_total_gradient_origin_member=actual_ref,
                restored_input_receipt=restored_ref, original_scaled_gradient_epoch=out['epoch_origin'],
                previous_measurement=q['received'], previous_search_members=inherited,
                inherited_active_material_cursors=cursors, recent_total_gradient_models=model_rows,
                uncommitted_optimizer_inputs=orphaned,
                document_generators=[['scripts/'+Path(__file__).name, sha256(Path(__file__).read_bytes()).hexdigest()],
                                     OLD_READER, BASELINE_READER, contract['field_reader'], contract['compact_reader']],
                continuation_of_received_field=dict(prior_updates=n, current_updates=len(current['history']),
                    received_history_prefix_matches=True, additional_accepted_updates=len(current['history'])-n),
                new_integrations=0, new_equilibria=0)
            return out


def publish(out, folder):
    folder.mkdir(parents=True, exist_ok=True)
    data = old.compact.encoded(out)
    if len(data) >= 100000:
        full = gzip.compress(data, mtime=0)
        name = 'complete_H080_free50_recent_total_gradient_readback.json.gz'
        check(len(full) < 5000000, 'Complete readback exceeds the repository artifact limit')
        (folder/name).write_bytes(full)
        ref = old.compact.identity(name, full)
        out['recent_total_gradient_models'] = dict(entries=len(out['recent_total_gradient_models']),
                                                    complete_readback=ref)
        out['abandoned_unfinished'] = dict(status='abandoned_unfinished',
                                            complete_readback=ref,
                                            original_signed_member=out['abandoned_source'])
        out['complete_readback'] = dict(source=ref, uncompressed_bytes=len(data),
                                       uncompressed_sha256=sha256(data).hexdigest())
        data = old.compact.encoded(out)
    check(len(data) < 100000, 'Compact current-field receipt exceeds its file limit')
    (folder/RESULT).write_bytes(data)


def run(a):
    p = old.compact.signed([str(a.plan), a.plan_sha256])
    check(p['entry'] == ['scripts/'+Path(__file__).name, sha256(Path(__file__).read_bytes()).hexdigest()],
          'Different registered pure reader')
    try:
        out = read_case(p, a)
        publish(out, a.out)
    except Exception as exc:
        import traceback
        a.out.mkdir(parents=True, exist_ok=True)
        failure = dict(archive=p.get('archive'), archive_read_complete=False, type=type(exc).__name__,
                       error=str(exc), trace=traceback.format_exc()[-6000:],
                       new_integrations=0, new_equilibria=0)
        (a.out/FAILURE).write_bytes(old.compact.encoded(failure))
        raise


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'out', 'grid-dir'):
        parser.add_argument('--'+key, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    run(parser.parse_args())
