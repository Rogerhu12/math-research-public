"""Start an explicit scaled-gradient search epoch at the six accepted H020/295 states."""
import argparse
from copy import copy
from hashlib import sha256
import importlib
import inspect
import json
from pathlib import Path
import traceback
from unittest.mock import patch
from zipfile import ZipFile

BASE = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve()
CASE = 'H020_free295'
SCHEMA = 'q151-H020-six-step-scaled-gradient-epoch-v1'
EPOCH = 'peak_field/paired_295_scaled_gradient_epoch'
EPOCH_GROUP_BASE = 80
MARK = 'H020_paired_scaled_gradient_epoch_source.json'
RESTORED = 'H020_paired_scaled_gradient_epoch_restore.json'
ENTERED = 'H020_paired_scaled_gradient_epoch_entry.json'
STOP = 'H020_paired_scaled_gradient_epoch_stop.json'
OLD_PROGRESS = EPOCH + '/origin/progress_at_six.json'
INNER = 'contact_H020_soft_free295_paired_material_work_and_measured_projected_residual_directions_4f20805d'
READER = 'read_H020_soft_free295_accepted_field_and_paired_work_4f20805d'
EPOCH_READER = 'read_H020_soft_free295_scaled_gradient_epoch_field_and_paired_work_4f20805d'
KEYS = ('original_worker', 'original_reader', 'continuation_worker', 'paired_work_source',
        'readback_kernel', 'short_step_source', 'epoch_reader')
PINS = {
    'original_worker': '3867619f6faa00c34432fa9c00d5593217248a6e8088d895fd00849830c1d6d6',
    'original_reader': 'be99bb0bf352ef080af5c5199f9944aa91394b638e20fecd6714882b3ab1d8e3',
    'continuation_worker': 'ab27f4b180111cee50eedac8d433f72e7fbb514bcb7505b89fbeb3fd784884f4',
    'paired_work_source': '9012c6ed0871d467670c2100ae6b7cf89d668409588bd79196f0e4d63300f2b8',
    'readback_kernel': '2b19621eba8e850bc44769ebf22fe771cb15458382df051931f80d948b1acef2',
    'short_step_source': '849ec61786478ee8affb9a80a836eed0868b27481a6db38d84769cc2989a8d38'}
PARENT = ['1e78d780efe84b279ef2511474bd31f4342cb9a107d3400a68b6722133b89a8c',
          '05076e91e3463b3aff7bb848ed5aa75b26893c31d231dacf6be28e619d74fc39']
DELTA = 'e94de32c5dc0853ed223979378a48f3cc956f141e35dad155979122ea62115fb'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def encoded(value):
    return (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode()


def save(path, value):
    data = encoded(value)
    check(len(data) < 100000, 'Epoch receipt exceeds the small-file limit')
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix('.tmp')
    tmp.write_bytes(data)
    tmp.replace(path)


def signed(ref):
    data = (BASE / ref[0]).read_bytes()
    check(digest(data) == ref[1], 'Changed signed epoch input ' + ref[0])
    return json.loads(data)


def read_plan(ref):
    p = signed(ref)
    check(p['schema'] == SCHEMA and p['case'] == CASE and p['epoch'] == EPOCH,
          'Different held-shell optimizer epoch')
    for key in KEYS:
        item = p[key]
        check(digest((BASE / item[0]).read_bytes()) == item[1] and
              (key not in PINS or item[1] == PINS[key]), 'Different epoch source ' + key)
    check(Path(p['original_worker'][0]).stem == INNER and
          Path(p['original_reader'][0]).stem == READER and
          Path(p['epoch_reader'][0]).stem == EPOCH_READER, 'Different epoch entry modules')
    legacy = importlib.import_module(READER)
    original = signed(p['original_reader_plan'])
    regs, first, paired, underlying = legacy.parameters(original)
    received = signed(p['received'])
    check(original['worker'] == p['original_worker'] and received['worker'] == original['worker'] and
          received['input_parameters'] == original['parameters'] and
          received['physical_job'] == original['physical_job'] and
          received['starting_measurement'] == original['starting_measurement'] and
          received['archive'] == original['archive'] and received['case'] == CASE and
          received['archive_read_complete'] and received['prefix'] ==
          dict(received=4, received_bytes_match=True, current=6, additional_accepted=2) and
          len(received['accepted_updates']) == 6 and received['current_x_d'] == PARENT and
          received['accepted_updates'][-1]['endpoint'] == PARENT and
          received['current_field']['actual']['projected_inf'] == 2.0697196333312162e-5,
          'Different six-step source field')
    rows = [r for r in received['paired_search'] if r['iteration'] == 6]
    check(len(rows) == 1 and rows[0]['parent'] == PARENT and rows[0]['delta'] == DELTA and
          len(rows[0]['trials']) == 1, 'Different unfinished original i6 direction')
    active = rows[0]
    trial = active['trials'][0]
    check(trial['alphas'] == [1, .5] and trial['source']['done'] == 10 and
          trial['source']['total'] == 2218 and trial['source']['remaining'] == 2208 and
          not trial.get('decisions') and 'completed_material_group' not in trial,
          'Original i6 is no longer the registered unfinished group')
    members = [active['direction'], active['choice']['source'], trial['points_member'], trial['source']['member']]
    return dict(plan=p, reference=ref, legacy=legacy, original=original, regs=regs, first=first,
                paired=paired, underlying=underlying, received=received, active=active,
                abandoned_members=members)


def expected_marker(c):
    p = c['plan']
    return dict(schema=SCHEMA, case=CASE, producer_plan=c['reference'],
                producer_worker=['scripts/' + HERE.name, digest(HERE.read_bytes())],
                original_worker=p['original_worker'], original_reader_plan=p['original_reader_plan'],
                received=p['received'], source_archive=c['received']['archive'], epoch=EPOCH,
                standard_group_base=EPOCH_GROUP_BASE,
                boundary=dict(accepted=6, x_d=PARENT, iteration=6),
                old_search=dict(status='abandoned_unfinished', iteration=6, delta=DELTA,
                                done=10, total=2218, remaining=2208, members=c['abandoned_members']),
                preserved_progress=dict(original=c['received']['current_field']['pointer'], copy=OLD_PROGRESS),
                selection=dict(method='original diagonal(matrix,g,2.)', radius=2.,
                               accepted_secants='original last four measured s/y updates',
                               status='optimizer heuristic; no LP error bound or equilibrium claim'),
                acceptance=dict(projected_inf=2.e-5, armijo_factor=1.e-4,
                                source='original paired 4096 material work and original pose/contact rules'))


def checked_member(book, ref, name=None):
    data, actual = book.read(ref[0] if name is None else name)
    check(actual[1:] == list(ref[1:3]), 'Different retained original member ' + ref[0])
    return data


def inherited_members(c):
    received = c['received']
    result = [received['paired_marker'], received['original_restart_marker'], *c['abandoned_members']]
    for row in received['accepted_updates']:
        result.extend((row['record'], row['vector']))
    state = received['current_field']['state']
    result.append([state['member'], state['bytes'], state['sha256']])
    result.append(received['current_field']['gradient'][:3])
    return result


def verify_inherited(book, c, copied_progress):
    for item in inherited_members(c):
        checked_member(book, item)
    pointer = c['received']['current_field']['pointer']
    progress = checked_member(book, pointer, OLD_PROGRESS if copied_progress else pointer[0])
    meta, arrays, hashes, _ = c['legacy'].array_file(book, c['abandoned_members'][-1][0])
    trial = c['active']['trials'][0]
    check(meta['done'] == 10 and meta['identity']['schedule_length'] == 2218 and
          hashes['work'] == trial['source']['compensated_work_sha256'],
          'Changed abandoned original material cursor')
    return progress


def original_document(c):
    p = c['original']
    return dict(case=CASE, archive=p['archive'], worker=p['worker'], input_parameters=p['parameters'],
                physical_job=p['physical_job'], starting_measurement=p['starting_measurement'],
                solver_step=p['solver_step'], original_manifest=p['original_manifest'],
                archive_bytes_verified=True, archive_read_complete=False, new_integrations=0, new_equilibria=0)


def download_parent(c, args):
    legacy = c['legacy']
    resume = [str(args.resume.resolve().relative_to(BASE)), args.resume_sha256] if args.resume else None
    if resume:
        helper = importlib.import_module(EPOCH_READER)
        received = signed(resume)
        registration = signed(received['reader_request'])
        path = legacy.official_archive(registration, args.grid_dir / 'continued_epoch')
        with ZipFile(path) as z:
            actual = helper.read_bound_archive(registration, received['reader_request'], z)
        check(actual == helper.expand_receipt(resume, received) and
              received['epoch_source']['stored'] == expected_marker(c),
              'Different measured continuation of this optimizer epoch')
        return path, resume, received
    path = legacy.official_archive(c['original'], args.grid_dir / 'six_step_parent')
    with ZipFile(path) as z:
        book = legacy.prior.Members(z)
        actual = original_document(c)
        legacy.read_archive(book, c['original'], c['regs'], c['first'], c['paired'], c['underlying'], actual)
        check(actual == c['received'], 'Source archive differs from the complete 458 pure read')
        verify_inherited(book, c, False)
    return path, None, c['received']


def run(args):
    reference = [str(args.plan.resolve().relative_to(BASE)), args.plan_sha256]
    c = read_plan(reference)
    marker = expected_marker(c)
    inner = importlib.import_module(INNER)
    args.out.mkdir(parents=True, exist_ok=True)
    args.grid_dir.mkdir(parents=True, exist_ok=True)
    path, resume, received = download_parent(c, args)
    original_receive, original_search = inner.previous.receive, inner.search
    child = copy(args)
    child.plan, child.plan_sha256 = BASE / c['original']['parameters'][0], c['original']['parameters'][1]

    def receive(a, request):
        old, parameters, restore = original_receive(a, request)
        def restore_epoch():
            restore()
            with ZipFile(path) as z:
                book = c['legacy'].prior.Members(z)
                progress = verify_inherited(book, c, resume is not None)
                inner.previous.archive_files(z, a.out, CASE, True)
                destination = a.out / OLD_PROGRESS
                destination.parent.mkdir(parents=True, exist_ok=True)
                if destination.exists():
                    check(destination.read_bytes() == progress, 'Different preserved six-step progress')
                else:
                    destination.write_bytes(progress)
            save(a.out / MARK, marker)
            save(a.out / RESTORED, dict(epoch=EPOCH, received=resume or c['plan']['received'],
                 archive=received['archive'], original_six_steps_and_abandoned_i6_verified=True,
                 two_spring_coordinates_restored_from_saved_arrays=True,
                 old_i6_status='abandoned_unfinished', old_done=10, old_total=2218))
        return old, parameters, restore_epoch

    def scaled_gradient(g, moves, work, unpack, extra, multipliers, matrix):
        delta = inner.previous.diagonal(matrix, g, 2.)
        return delta, dict(mode='scaled_gradient', epoch=EPOCH,
                           producer=marker['producer_worker'], source=c['plan']['received'],
                           matrix_sha256=inner.raw(matrix), projected_sha256=inner.raw(g),
                           accepted_secants=min(4, len(moves)), radius=2.,
                           selection='optimizer heuristic; acceptance requires original measured paired work')

    code = inspect.getsource(original_search)
    old = "group_file=work/('trials_%03d_%02d.npz'%(i,64+j))"
    check(code.count(old) == 1, 'Changed original paired material group filename')
    code = code.replace(old, "group_file=work/('trials_%03d_%02d.npz'%(i,EPOCH_GROUP_BASE+j))")
    scope = dict(original_search.__globals__, SPECIAL=EPOCH,
                 select_basis=scaled_gradient, EPOCH_GROUP_BASE=EPOCH_GROUP_BASE)
    exec(compile(code, str(HERE) + '::epoch_group_numbers', 'exec'), scope)
    original_search = scope['search']

    def enter(a, proof, tools, folder, ctrl, high, x, d, state, keep, event, guard,
              frame, work, moves, current_g, packed, unpack, sweep):
        check(len(moves) >= 6 and ctrl.W.shape == (1935, 1929) and d.shape == (2,) and
              ctrl.stiffness == 1 and high.name == 'g5t4096', 'Different physical held space or springs')
        for row in c['received']['accepted_updates']:
            for ref in (row['record'], row['vector']):
                data = (a.out / ref[0]).read_bytes()
                check([len(data), digest(data)] == ref[1:], 'Changed accepted six-step prefix')
        owner = inner.metadata(a.out / c['active']['direction'][0])['owner']
        check(frame == owner['frame'], 'Different original physical material frame')
        if len(moves) == 6:
            check([inner.raw(x), inner.raw(d)] == PARENT and inner.raw(state[1]) == owner['projected'] and
                  current_g == owner['material'], 'Different actual six-step state or force')
        a.measured = c['plan']['received']
        a.paired_entry = marker['producer_worker'][1]
        save(a.out / ENTERED, dict(epoch=EPOCH, received=resume or c['plan']['received'],
             accepted=len(moves), x_d=[inner.raw(x), inner.raw(d)], projected=inner.raw(state[1]),
             material_gradient=current_g, frame=frame, old_i6_status='abandoned_unfinished'))
        return original_search(a, proof, tools, folder, ctrl, high, x, d, state, keep, event, guard,
                               frame, work, moves, current_g, packed, unpack, sweep)

    with patch.object(inner.previous, 'receive', receive), patch.object(inner, 'SPECIAL', EPOCH), \
            patch.object(inner, 'select_basis', scaled_gradient), patch.object(inner, 'search', enter):
        return inner.run(child)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'cache', 'grid-dir', 'out'):
        parser.add_argument('--' + key, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--resume', type=Path)
    parser.add_argument('--resume-sha256')
    parser.add_argument('--minutes', type=float, default=270.)
    parser.add_argument('--tile-rings', type=int, default=4)
    parser.add_argument('--kernel-cache-mib', type=float, default=0.)
    args = parser.parse_args()
    check(bool(args.resume) == bool(args.resume_sha256), 'Incomplete epoch continuation input')
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        save(args.out / STOP, dict(type=type(exc).__name__, error=str(exc), trace=traceback.format_exc()[-4000:]))
        raise
