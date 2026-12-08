"""Continue actual H020 groups with exact historical inputs and the registered selector.

This derives the published new-group selector without changing its optimizer,
physics, accepted history or unfinished work. Only its input/readback contract
now uses the executed signed six-step history adapter.
"""
import argparse
import builtins
from contextlib import contextmanager
from copy import copy
from hashlib import sha1, sha256
from importlib import import_module
from io import BytesIO
import json
import os
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace
import traceback
from unittest.mock import patch
from zipfile import ZipFile

BASE = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve()
SCHEMA = 'q151-H020-minimum-work-with-signed-six-step-history-v1'
ORIGIN = 'H020_minimum_work_signed_history_origin.json'
RESTORED = 'H020_minimum_work_signed_history_restored.json'
STOP = 'H020_minimum_work_signed_history_stop.json'
ACTUAL = 'actual_H020_soft_free295_scaled_gradient_epoch_field_and_work.json'
PARENT_READERS = (
    'read_H020_soft_free295_saved_epoch_with_exact_signed_six_step_history_4f20805d',
    'read_H020_soft_free295_minimum_work_groups_with_exact_six_step_history_4f20805d')


ROOT = BASE.parents[2]
PREVIOUS_WRAPPER = [
    'scripts/contact_H020_soft_free295_saved_epoch_with_exact_native_cycle_and_ancestor_4f20805d.py',
    '80ce9e31064ef3d2f8f55df173b10a06e67bfc294a1caf95244370c95e9cd355']
LOADER = ['scripts/contact_measured_finer_pad_field_4f20805d.py',
          'a6abc1f00d4c2716b803d5faa2406ad0a34490c7e3b5054d57d6efaf2a949817']
SOURCE_READER = ['scripts/contact_source_path_inputs_4f20805d.py',
                 '04032c60877504d2e6661f46707563b93b7eaae929a7fc927cbc115ddfcfe3e7']
NATIVE_PLAN = ['parameters/contact_H020_true_phase_out295_K16_same_space_fine_pads_4f20805d.json',
               '3c5f5bc2708cb39f0fea0aaccd9f07e94fbd5f68eaa82a2045ebb0a539783ed4']
CYCLE = dict(ref='faae9a4bc7dc1fb6b368711ca0eb79b81b1d8c3f',
             path='results/runs/47044728558/extension-1-resume-contact-h020-compliant-free-L2/output/cycle.json',
             bytes=586577, git_blob='76b1ea614a7ea9876bfa14f153e711d5ddc076b9',
             sha256='f818d163556ad62630000a5d60b9d5c2e6557f51f6f69652a53976813d8c249d')
NATIVE_RECEIPT = dict(ref='c23ee3a79b34353470cb7570c8b8494120f6877d',
             path='results/runs/47044728558/extension-1-resume-contact-h020-compliant-free-L2/run.json',
             bytes=3466, git_blob='1b90543e0aa314ffc5e37ea287ebbb7e95ad862a',
             sha256='b0013d63cbdf7f9245988b58db512e5db54e9c991abc5f683f42dc4bc9f13f34')
CYCLE_RECEIPT = 'H020_verified_original_cycle_from_fixed_git.json'
TARGET = Path(LOADER[0]).stem
SELECTOR = ["scripts/select_H020_complete_paired_groups_by_measured_work_4f20805d.py","f73c3912b2aea36cc286632512c29d14b36884b2b1e2cf53cef12cd78f9386dd"]
HISTORY_READER = ["scripts/read_H020_soft_free295_saved_epoch_with_exact_signed_six_step_history_4f20805d.py","5b641b09205e98991764da2513cf11c16ae4bae7868940d9fec1782b2b45cc61"]
HISTORY_CONTRACT = ["parameters/read_H020_soft_free295_saved_epoch_with_exact_signed_six_step_history_4f20805d.json","7ddbcf45ed4e1241ccd021d0f801dac00a0a8c4c9d76971b8ace62eb95f0d062"]
PREVIOUS_SELECTOR = ["scripts/contact_H020_soft_free295_new_groups_choose_minimum_measured_paired_work_4f20805d.py","4c400fc11e42edae83e57630116c4b49ea13f1d02472d3d6a59808fa6ed3eb95"]


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def encoded(value):
    return (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode()


def save(path, value):
    data = encoded(value)
    check(len(data) < 100000, 'Continuation evidence exceeds the small-file limit')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def local(ref):
    path = (BASE / ref[0]).resolve()
    check(path.is_relative_to(BASE) and digest(path) == ref[1],
          'Different signed continuation source ' + ref[0])
    return path


def signed(ref):
    return json.loads(local(ref).read_bytes())


def module(ref):
    path = local(ref)
    result = import_module(path.stem)
    check(Path(result.__file__).resolve() == path, 'Different imported continuation source')
    return result


def expand_received(ref, value, core):
    result = core.expand_receipt(ref, value)
    item = result.get('ancestry_readback', {})
    if 'proof_source' in item:
        name, size, signature = item['proof_source']
        check(Path(name).name == name and isinstance(size, int) and 0 < size < 100000,
              'Invalid small historical proof reference')
        data = (BASE / Path(ref[0]).parent / name).read_bytes()
        check(len(data) == size and sha256(data).hexdigest() == signature,
              'Different signed historical proof sidecar')
        proof = json.loads(data)
        check(proof['archive_read_complete'] is True and proof['current_archive'] == result['archive'] and
              proof['entry'] == result['receipt_generators'][0] and
              proof['adapter_request'] == result['readback_request'] and
              item['archive_read_complete'] == proof['archive_read_complete'],
              'Different current receipt and complete historical proof')
        result['ancestry_readback'] = proof
    return result


def context(ref):
    p = signed(ref)
    check(p['schema'] == SCHEMA and p['entry'] ==
          [str(HERE.relative_to(BASE)), digest(HERE)], 'Different explicit ancestry continuation')
    check(p.get('received') and p.get('parent_reader') and p.get('parent_reader_request') and
          p.get('selector_origin') and p.get('group_selector') == SELECTOR,
          'An actual received field and explicit selector boundary are required')
    local(SELECTOR)
    cycle_contract(p)
    inner, core = module(p['inner_worker']), module(p['inner_reader'])
    check(core.epoch is inner, 'Different original epoch and material reader')
    c = inner.read_plan(p['inner_request'])
    value = signed(p['received'])
    previous = expand_received(p['received'], value, core)
    reader_request = value.get('readback_request', value.get('ancestry_readback', {}).get('adapter_request'))
    check(previous['archive_read_complete'] is True and previous['case'] == inner.CASE and
          previous['epoch_source']['stored'] == inner.expected_marker(c) and
          previous['accepted_updates'][:6] == c['received']['accepted_updates'] and
          len(previous['accepted_updates']) >= 7 and
          previous['accepted_updates'][-1]['endpoint'] == previous['current_x_d'] and
          value['receipt_generators'][0] == p['parent_reader'] and
          reader_request == p['parent_reader_request'] and
          Path(p['parent_reader'][0]).stem in PARENT_READERS and
          p['ancestor_receipt'] == c['plan']['received'] and
          p['ancestor_gradient'] == c['received']['current_field']['gradient'],
          'Different received physical epoch, prefix or explicit ancestry source')
    local(p['parent_reader'])
    local(p['parent_reader_request'])
    selection_context(p, inner, core, c, previous)
    history_context(p, inner, c)
    received_history_calls(p, inner, c, previous)
    return p, inner, core, c, value, previous


def job(ref):
    path = Path(ref[0]).with_name(Path(ref[0]).stem + '_job.json')
    data = (BASE / path).read_bytes()
    value = json.loads(data)
    expected = ['--plan', '{task}/' + ref[0], '--plan-sha256', ref[1],
                '--cache', '{cache}', '--grid-dir', '{grid}', '--out', '{out}',
                '--minutes', '270', '--tile-rings', '4', '--kernel-cache-mib', '0']
    check(value['script'] == HERE.name and value['args'] == expected and
          1 <= len(value['name']) <= 80, 'Different actual outer continuation job')
    return [str(path), sha256(data).hexdigest()], value


def origin(ref, p, c, previous, run_id, source, attempt):
    jobref, task = job(ref)
    check(isinstance(run_id, int) and run_id > 0 and isinstance(attempt, int) and attempt > 0 and
          isinstance(source, str) and len(source) == 40, 'Missing actual execution identity')
    return dict(schema=SCHEMA, entry=p['entry'], request=ref, job=jobref, case=task['name'],
                run_id=run_id, source_commit=source, run_attempt=attempt,
                inner_worker=p['inner_worker'], inner_request=p['inner_request'],
                received=p['received'], parent_archive=previous['archive'],
                parent_reader=p['parent_reader'], parent_reader_request=p['parent_reader_request'],
                ancestor_receipt=p['ancestor_receipt'], ancestor_archive=c['received']['archive'],
                ancestor_gradient=p['ancestor_gradient'], epoch=inner_epoch(c),
                native_cycle_source=cycle_contract(p),
                group_selector=selection_context(p, module(p['inner_worker']), module(p['inner_reader']), c, previous)[1],
                previous_selector=PREVIOUS_SELECTOR, history_reader=HISTORY_READER,
                history_contract=HISTORY_CONTRACT,
                history_scope='Only original six-step inheritance checks; current field and work stay in the physical ZIP.')


def inner_epoch(c):
    return c['plan']['epoch']


def members(previous):
    refs = []
    for row in previous['accepted_updates']:
        refs.extend((row['record'], row['vector']))
    field = previous['current_field']
    refs.append(field['pointer'])
    state = field['state']
    refs.append([state['member'], state['bytes'], state['sha256']])
    if field.get('gradient'):
        refs.append(field['gradient'][:3])
    for row in previous['paired_search']:
        refs.append(row['direction'])
        if row.get('choice'):
            refs.append(row['choice']['source'])
        for trial in row['trials']:
            refs.extend((trial['points_member'], trial['source']['member']))
            if trial.get('completed_material_group'):
                refs.append(trial['completed_material_group'])
            refs.extend(item['member'] for item in trial.get('decisions', []))
            for key in ('selection_policy', 'selection_result'):
                if trial.get(key):
                    refs.append(trial[key]['source'])
    unique = {}
    for ref in refs:
        check(len(ref) == 3 and isinstance(ref[1], int) and ref[1] > 0,
              'Different received retained-member reference')
        check(ref[0] not in unique or unique[ref[0]] == ref, 'Contradictory retained-member reference')
        unique[ref[0]] = ref
    return list(unique.values())


def restored_proof(p, c, previous, refs, fallback_calls):
    return dict(schema=SCHEMA, received=p['received'], archive=previous['archive'],
                accepted_steps=len(previous['accepted_updates']), current_x_d=previous['current_x_d'],
                members=refs, members_sha256=sha256(encoded(refs)).hexdigest(),
                copied_members_verified=True, original_six_step_prefix_verified=True,
                two_spring_coordinates_from_received_state=True,
                historical_gradient=p['ancestor_gradient'], historical_archive=c['received']['archive'],
                historical_fallback_calls=fallback_calls, current_archive_member_names_modified=False,
                history_reader=HISTORY_READER, history_contract=HISTORY_CONTRACT)



def history_context(p, inner, c):
    check(p['history_reader'] == HISTORY_READER and p['history_contract'] == HISTORY_CONTRACT and
          p['previous_selector'] == PREVIOUS_SELECTOR, 'Different signed historical-read implementation')
    local(PREVIOUS_SELECTOR)
    helper = module(HISTORY_READER)
    q = signed(HISTORY_CONTRACT)
    check(q['entry'] == HISTORY_READER and q['history_receipt'] == p['ancestor_receipt'],
          'Different original six-step history receipt')
    rows = helper.historical_members(inner, c, q)
    return helper, q, rows


def expected_history_calls(rows, names, c):
    # The unchanged verify_inherited reads each item once, then reads this work again.
    repeated = c['abandoned_members'][-1][0]
    return [dict(requested_as=row['requested'], member=row['member'],
                 archive=c['received']['archive'], reads=2 if row['requested'] == repeated else 1)
            for row in rows if row['requested'] not in names]


def received_history_calls(p, inner, c, previous):
    _, _, rows = history_context(p, inner, c)
    proof = previous['ancestry_readback']
    actual = proof['historical_access']
    inventory = actual['membership']
    check(proof['archive_read_complete'] and proof['current_archive'] == previous['archive'] and
          proof['current_archive_member_names_modified'] is False and actual['allowlist'] == rows and
          len(inventory) == len(rows) and
          all(dict(requested=item['requested'], member=item['member']) == row and
              type(item['present_in_current']) is bool for row, item in zip(rows, inventory)),
          'Different measured historical-member inventory')
    present = {item['requested'] for item in inventory if item['present_in_current']}
    wanted = expected_history_calls(rows, present, c)
    check(actual['missing_historical_members'] == [row for row in rows if row['requested'] not in present]
          and actual['ancestor_archive_bytes_and_sha256_verified'] is True and
          actual['all_missing_registered_members_verified'] is True and
          proof['fallback_calls'] == actual['fallback_calls'] == wanted,
          'Different already measured historical-member use')
    return wanted


@contextmanager
def ancestor_access(p, inner, c, current_path, donor_path, calls, evidence):
    """Reuse the executed pure helper at the actual restore's newly opened ZIP."""
    helper, q, rows = history_context(p, inner, c)
    current_path = current_path.resolve()
    unchanged = inner.verify_inherited
    completed = []

    def verify(book, context, copied_progress):
        filename = getattr(book.z, 'filename', None)
        if not filename or Path(filename).resolve() != current_path:
            return unchanged(book, context, copied_progress)
        check(context['reference'] == c['reference'] == p['inner_request'] and
              context['received'] == c['received'] and
              inner.expected_marker(context) == inner.expected_marker(c) and copied_progress is True,
              'Different signed restore context for historical-member access')
        local_calls, actual = [], {}
        # The helper must capture the original verifier, not this dispatch callback.
        with patch.object(inner, 'verify_inherited', unchanged):
            with helper.historical_access(inner, context, book, donor_path, local_calls, actual, q):
                result = inner.verify_inherited(book, context, copied_progress)
        check(local_calls == expected_history_calls(rows, book.names, context),
              'Different original historical reads during restore')
        calls.extend(local_calls)
        evidence.update(actual)
        completed.append(True)
        return result

    with patch.object(inner, 'verify_inherited', verify):
        yield
        check(inner.verify_inherited is verify and completed == [True],
              'The exact original inheritance check was not completed once')



def selection_context(p, inner, core, c, previous):
    helper = module(SELECTOR)
    initial = core.expand_receipt(p['selector_origin'], signed(p['selector_origin']))
    identity, inherited = helper.registration(p, initial, previous, inner.EPOCH, inner.expected_marker(c))
    return helper, identity, inherited


def cycle_contract(p):
    check(p['previous_wrapper'] == PREVIOUS_WRAPPER and p['transport_loader'] == LOADER and
          p['source_reader'] == SOURCE_READER and p['native_source_plan'] == NATIVE_PLAN and
          p['cycle_git'] == CYCLE and p['native_receipt_git'] == NATIVE_RECEIPT,
          'Different registered native-cycle transport')
    for ref in (PREVIOUS_WRAPPER, LOADER, SOURCE_READER):
        local(ref)
    native = signed(NATIVE_PLAN)['native_archive']
    check(native == p['native_source'] and native['artifact_id'] == 15699112427 and
          native['run'] == '47044728558' and native['case'] == 'resume-contact-h020-compliant-free-L2' and
          native['receipt_path'] == NATIVE_RECEIPT['path'] and
          native['receipt_sha256'] == NATIVE_RECEIPT['sha256'],
          'Different original native history registration')
    return dict(derived_from=PREVIOUS_WRAPPER, transport_loader=LOADER, source_reader=SOURCE_READER,
                native_source_plan=NATIVE_PLAN, native_source=native,
                cycle_git=CYCLE, native_receipt_git=NATIVE_RECEIPT,
                scope='Only cycle.json is supplied from its fixed Git member; the original ZIP is not reconstructed.')


def git_blob(data):
    return sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def exact_git_member(spec):
    def matches(data):
        return (len(data) == spec['bytes'] and sha256(data).hexdigest() == spec['sha256'] and
                git_blob(data) == spec['git_blob'])
    path = BASE / spec['path']
    if path.is_file() and path.stat().st_size == spec['bytes']:
        data = path.read_bytes()
        if matches(data):
            return data, 'working_tree_matching_the_fixed_git_blob'
    name = (BASE.relative_to(ROOT) / spec['path']).as_posix()
    command = ['git', '-C', str(ROOT), 'show', spec['ref'] + ':' + name]
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode:
        fetched = subprocess.run(['git', '-C', str(ROOT), 'fetch', '--no-tags', '--filter=blob:none',
                                  'origin', spec['ref']], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        check(fetched.returncode == 0, 'Unable to fetch the fixed native-history commit')
        result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    check(result.returncode == 0 and matches(result.stdout), 'Different or unavailable fixed Git member')
    return result.stdout, 'git_show_fixed_commit'


class SingleCycleMember:
    """Supply only the signed cycle member, without claiming to be the old ZIP."""

    def __init__(self, data, record, path):
        self.data, self.record, self.path = data, record, path
        self.closed = False

    def __enter__(self):
        check(not self.closed, 'Cycle member already closed')
        return self

    def __exit__(self, exc_type, exc, tb):
        self.closed = True
        return False

    def read(self, name):
        check(not self.closed and name == 'cycle.json', 'Only the original cycle member is available')
        self.record['member_read_count'] += 1
        self.record['delivered_members'] = ['cycle.json']
        save(self.path, self.record)
        return self.data


@contextmanager
def original_cycle_access(p, out):
    registration = cycle_contract(p)
    installed = []

    def install(loader):
        if installed:
            check(loader is installed[0][0], 'Different repeated fine-pad loader')
            return
        check(Path(loader.__file__).resolve() == local(LOADER) and
              digest(BASE / SOURCE_READER[0]) == SOURCE_READER[1],
              'Different original native-history loader')
        old_archive = loader.archive
        check(Path(old_archive.__code__.co_filename).resolve() == local(SOURCE_READER) and
              old_archive.__name__ == 'archive', 'Different original archive callback')

        def archived_cycle(rec, folder):
            if rec.get('artifact_id') != p['native_source']['artifact_id']:
                return old_archive(rec, folder)
            check(rec == p['native_source'], 'Changed original native archive registration')
            receipt_bytes, receipt_from = exact_git_member(NATIVE_RECEIPT)
            info = json.loads(receipt_bytes)
            check(info['run_id'] == str(rec['run']) and info['case'] == rec['case'] and
                  info['source_sha'] == rec['source_sha'] and info['solver_step'] == 'success',
                  'Different original native producer or unsuccessful result')
            data, read_from = exact_git_member(CYCLE)
            spec = info['outputs']['cycle.json']
            check(spec == dict(bytes=CYCLE['bytes'], sha256=CYCLE['sha256']),
                  'Fixed Git cycle differs from the original signed output')
            record = dict(schema='q151-H020-exact-original-cycle-from-git-v1',
                registration_sha256=sha256(encoded(registration)).hexdigest(),
                native_source=rec, original_manifest=NATIVE_RECEIPT,
                original_output_spec=spec, immutable_member=CYCLE, read_from=read_from,
                manifest_read_from=receipt_from, delivered_members=[], member_read_count=0,
                old_zip_recovered=False, old_zip_hash_verified=False,
                new_integrations_in_transport=0, new_equilibria_in_transport=0)
            save(out / CYCLE_RECEIPT, record)
            return info, SingleCycleMember(data, record, out / CYCLE_RECEIPT)

        loader.archive = archived_cycle
        installed.append((loader, old_archive, archived_cycle))

    old_import = builtins.__import__

    def delayed_import(name, globals=None, locals=None, fromlist=(), level=0):
        result = old_import(name, globals, locals, fromlist, level)
        if level == 0 and name == TARGET:
            install(sys.modules[TARGET])
        return result

    try:
        with patch.object(builtins, '__import__', delayed_import):
            if TARGET in sys.modules:
                install(sys.modules[TARGET])
            yield
    finally:
        if installed:
            loader, old_archive, replacement = installed[0]
            check(loader.archive is replacement, 'Native-cycle callback changed during execution')
            loader.archive = old_archive


def validate_cycle_receipt(record, p):
    registration = cycle_contract(p)
    check(record['schema'] == 'q151-H020-exact-original-cycle-from-git-v1' and
          record['registration_sha256'] == sha256(encoded(registration)).hexdigest() and
          record['native_source'] == p['native_source'] and record['original_manifest'] == NATIVE_RECEIPT and
          record['immutable_member'] == CYCLE and
          record['original_output_spec'] == dict(bytes=CYCLE['bytes'], sha256=CYCLE['sha256']) and
          record['old_zip_recovered'] is False and record['old_zip_hash_verified'] is False and
          record['new_integrations_in_transport'] == record['new_equilibria_in_transport'] == 0,
          'Different real native-cycle recovery receipt')
    methods = ('working_tree_matching_the_fixed_git_blob', 'git_show_fixed_commit')
    count = record['member_read_count']
    check(type(count) is int and count >= 0 and record['read_from'] in methods and
          record['manifest_read_from'] in methods and
          record['delivered_members'] == (['cycle.json'] if count else []),
          'Different delivered native-cycle member')
    return dict(source=registration, supplied=bool(count), member_read_count=count,
                old_zip_recovered=False, old_zip_hash_verified=False)


def run(a):
    ref = [str(a.plan.resolve().relative_to(BASE)), a.plan_sha256]
    p, inner, core, c, value, previous = context(ref)
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    reader = module(p['parent_reader'])
    read_args = SimpleNamespace(plan=local(p['parent_reader_request']),
        plan_sha256=p['parent_reader_request'][1], out=a.grid_dir / 'verified_parent',
        grid_dir=a.grid_dir / 'parent_readback', cache=a.cache)
    reader.run(read_args)
    reproduced = json.loads((read_args.out / ACTUAL).read_bytes())
    check(reproduced == value, 'Original pure read does not reproduce the complete received parent')
    # Both signed readers use these explicit archive locations.
    path = read_args.grid_dir / 'current_epoch' / 'actual_h020_paired_work.zip'
    donor = read_args.grid_dir / 'six_step_ancestor' / 'actual_h020_paired_work.zip'
    arc = previous['archive']
    check(path.stat().st_size == arc['archive_bytes'] and digest(path) == arc['archive_sha256'],
          'Different completely received physical archive')
    marker = origin(ref, p, c, previous, int(os.environ['GITHUB_RUN_ID']),
                    os.environ['GITHUB_SHA'], int(os.environ.get('GITHUB_RUN_ATTEMPT', '1')))
    save(a.out / ORIGIN, marker)
    refs, calls = members(previous), []
    history_evidence = {}
    native = import_module(inner.INNER)
    original_copy = native.previous.archive_files
    selector, selection_identity, inherited_groups = selection_context(p, inner, core, c, previous)
    selection = selector.Selector(a.out, selection_identity, inherited_groups)
    copied = []

    def parent(context, args):
        actual_ref = [str(args.resume.resolve().relative_to(BASE)), args.resume_sha256] if args.resume else None
        check(context['reference'] == p['inner_request'] and actual_ref == p['received'] and
              context['received'] == c['received'] and
              previous['epoch_source']['stored'] == inner.expected_marker(context),
              'Different original continuation restore request')
        return path, p['received'], value

    def copy_received(z, out, case, extension):
        result = original_copy(z, out, case, extension)
        filename = getattr(z, 'filename', None)
        if filename and Path(filename).resolve() == path.resolve():
            check(case == inner.CASE and extension is True, 'Different current material restore')
            for member, size, signature in refs:
                target = Path(out) / member
                check(target.stat().st_size == size and digest(target) == signature,
                      'Different retained physical member ' + member)
            _, _, history_rows = history_context(p, inner, c)
            expected_calls = expected_history_calls(history_rows, z.namelist(), c)
            check(calls == expected_calls == received_history_calls(p, inner, c, previous),
                  'Different signed historical-member use during restoration')
            save(Path(out) / RESTORED, restored_proof(p, c, previous, refs, calls))
            copied.append(True)
        return result

    child = copy(a)
    child.plan, child.plan_sha256 = local(p['inner_request']), p['inner_request'][1]
    child.resume, child.resume_sha256 = local(p['received']), p['received'][1]
    with selector.installed(native, selection), original_cycle_access(p, a.out), \
            ancestor_access(p, inner, c, path, donor, calls, history_evidence), \
            patch.object(inner, 'download_parent', parent), \
            patch.object(native.previous, 'archive_files', copy_received):
        result = inner.run(child)
    check(copied, 'The verified current archive was not restored')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'cache', 'grid-dir', 'out'):
        parser.add_argument('--' + key, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--minutes', type=float, default=270.)
    parser.add_argument('--tile-rings', type=int, default=4)
    parser.add_argument('--kernel-cache-mib', type=float, default=0.)
    args = parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        save(args.out / STOP, dict(type=type(exc).__name__, error=str(exc), trace=traceback.format_exc()))
        raise
