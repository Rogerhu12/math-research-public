"""Continue the saved H020 epoch with explicit, signed historical-gradient evidence.

The original optimizer, physical model, acceptance rules and material cursors are
unchanged. A complete pure read reproduces the received parent before restoration.
Only its already-pruned six-step gradient is borrowed from its original archive.
"""
import argparse
from contextlib import contextmanager
from copy import copy
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
import os
from pathlib import Path
from types import SimpleNamespace
import traceback
from unittest.mock import patch
from zipfile import ZipFile

BASE = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve()
SCHEMA = 'q151-H020-signed-ancestor-material-continuation-v1'
ORIGIN = 'H020_signed_ancestor_continuation_origin.json'
RESTORED = 'H020_signed_ancestor_continuation_restored.json'
STOP = 'H020_signed_ancestor_continuation_stop.json'
ACTUAL = 'actual_H020_soft_free295_scaled_gradient_epoch_field_and_work.json'
PARENT_READERS = (
    'read_H020_soft_free295_epoch_with_the_pruned_six_step_gradient_from_its_signed_ancestor_4f20805d',
    'read_H020_soft_free295_continued_epoch_with_explicit_signed_ancestor_4f20805d')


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


def context(ref):
    p = signed(ref)
    check(p['schema'] == SCHEMA and p['entry'] ==
          [str(HERE.relative_to(BASE)), digest(HERE)], 'Different explicit ancestry continuation')
    inner, core = module(p['inner_worker']), module(p['inner_reader'])
    check(core.epoch is inner, 'Different original epoch and material reader')
    c = inner.read_plan(p['inner_request'])
    value = signed(p['received'])
    previous = core.expand_receipt(p['received'], value)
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
                ancestor_gradient=p['ancestor_gradient'], epoch=inner_epoch(c))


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
                historical_fallback_calls=fallback_calls, current_archive_member_names_modified=False)


@contextmanager
def ancestor_access(inner, c, current_path, donor_path, calls):
    current_path = current_path.resolve()
    donor_arc = c['received']['archive']
    check(donor_path.stat().st_size == donor_arc['archive_bytes'] and
          digest(donor_path) == donor_arc['archive_sha256'], 'Different signed ancestor archive')
    gradient = c['received']['current_field']['gradient']
    unchanged = inner.checked_member
    with ZipFile(donor_path) as donor_zip:
        donor = c['legacy'].prior.Members(donor_zip)
        data = unchanged(donor, gradient[:3])
        import numpy as np
        with np.load(BytesIO(data), allow_pickle=False) as archive:
            meta = json.loads(archive['metadata'].item())
            g = archive['gradient']
            check(g.shape == (1935,) and np.isfinite(g).all() and
                  c['legacy'].prior.raw(g) == meta['g'] == gradient[3] and
                  (meta['owner'], meta['x']) ==
                  (c['received']['material_frame']['original_operator'], inner.PARENT[0]),
                  'Different original gradient array or physical owner')

        def retained(book, ref, name=None):
            effective = ref[0] if name is None else name
            if effective in book.names:
                return unchanged(book, ref, name)
            filename = getattr(book.z, 'filename', None)
            if (filename and Path(filename).resolve() == current_path and name is None and
                    list(ref) == gradient[:3]):
                value = unchanged(donor, ref)
                calls.append(dict(member=list(ref), archive=donor_arc))
                return value
            return unchanged(book, ref, name)

        with patch.object(inner, 'checked_member', retained):
            yield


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
    native = import_module(inner.INNER)
    original_copy = native.previous.archive_files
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
            expected_calls = ([] if p['ancestor_gradient'][0] in z.namelist() else
                              [dict(member=p['ancestor_gradient'][:3], archive=c['received']['archive'])])
            check(calls == expected_calls,
                  'Different use of the signed historical gradient during restoration')
            save(Path(out) / RESTORED, restored_proof(p, c, previous, refs, calls))
            copied.append(True)
        return result

    child = copy(a)
    child.plan, child.plan_sha256 = local(p['inner_request']), p['inner_request'][1]
    child.resume, child.resume_sha256 = local(p['received']), p['received'][1]
    with ancestor_access(inner, c, path, donor, calls), \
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
