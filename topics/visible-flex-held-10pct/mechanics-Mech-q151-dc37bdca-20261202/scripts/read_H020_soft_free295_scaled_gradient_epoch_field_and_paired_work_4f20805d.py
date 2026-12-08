"""Read the real outer H020 optimizer epoch and its unchanged six-step predecessor."""
import argparse
import inspect
import json
from pathlib import Path, PurePosixPath
from types import FunctionType
from zipfile import ZipFile

import contact_H020_soft_free295_scaled_gradient_epoch_from_the_six_accepted_material_steps_4f20805d as epoch

BASE = epoch.BASE
OUT = 'actual_H020_soft_free295_scaled_gradient_epoch_field_and_work.json'
check, signed, digest = epoch.check, epoch.signed, epoch.digest


def job_arguments(parameters, resume):
    args = ['--plan', '{task}/' + parameters[0], '--plan-sha256', parameters[1],
            '--cache', '{cache}', '--grid-dir', '{grid}', '--out', '{out}',
            '--minutes', '270', '--tile-rings', '4', '--kernel-cache-mib', '0']
    if resume:
        args += ['--resume', '{task}/' + resume[0], '--resume-sha256', resume[1]]
    return args


def registered(plan):
    check(plan['case'] == epoch.CASE and plan['worker'][0] == 'scripts/' + epoch.HERE.name and
          plan['worker'][1] == digest(epoch.HERE.read_bytes()), 'Different actual outer epoch worker')
    c = epoch.read_plan(plan['parameters'])
    job = signed(plan['physical_job'])
    check(job['name'] == plan['physical_job_name'] and job['script'] == Path(plan['worker'][0]).name and
          job['args'] == job_arguments(plan['parameters'], plan['resume']),
          'Different actual outer job or continuation arguments')
    previous = signed(plan['resume']) if plan['resume'] else c['received']
    if plan['resume']:
        check(previous['archive_read_complete'] and
              previous['epoch_source']['stored'] == epoch.expected_marker(c),
              'Different prior epoch source')
    arc = plan['archive']
    check(isinstance(arc, dict) and plan['expected_execution'] ==
          [arc['run_id'], arc['job_id'], arc['source_commit']], 'Unbound actual outer execution')
    if plan['original_manifest'] is not None:
        manifest = signed(plan['original_manifest'])
        check(manifest['job'] == job and manifest['run_id'] == str(arc['run_id']) and
              manifest['source_sha'] == arc['source_commit'] and
              manifest['script_sha256'] == plan['worker'][1] and
              manifest['solver_step'] == plan['solver_step'], 'Different published outer run receipt')
    return c, previous


def epoch_functions(legacy, c):
    """Retain all original array/Armijo checks; select the real decision namespace."""
    code = inspect.getsource(legacy.accepted_records)
    old = "decision = PAIRED + '%d/%02d/decision_%d.json' % (i, index, row['index'])"
    check(code.count(old) == 1, 'Changed original accepted-decision reader')
    code = code.replace(old, "decision = decision_root(i) + '%d/%02d/decision_%d.json' % (i, index, row['index'])")
    group = "index = int(Path(row['group_file']).stem.rsplit('_', 1)[1]) - 64"
    check(code.count(group) == 1, 'Changed original accepted group-number reader')
    code = code.replace(group, "index = int(Path(row['group_file']).stem.rsplit('_', 1)[1]) - (64 if i < 6 else epoch_group_base)")
    scope = dict(legacy.__dict__, decision_root=lambda i: legacy.PAIRED if i < 6 else epoch.EPOCH + '/',
                 epoch_group_base=epoch.EPOCH_GROUP_BASE)
    exec(compile(code, str(Path(legacy.__file__)) + '::explicit_epoch_decisions', 'exec'), scope)
    accepted = scope['accepted_records']
    original_search = legacy.paired_search
    source = inspect.getsource(original_search)
    group = "step_file = WORK + 'trials_%03d_%02d.npz' % (i, 64 + index)"
    check(source.count(group) == 1, 'Changed original paired group-number reader')
    source = source.replace(group, "step_file = WORK + 'trials_%03d_%02d.npz' % (i, epoch_group_base + index)")
    scope = dict(original_search.__globals__, PAIRED=epoch.EPOCH + '/',
                 epoch_group_base=epoch.EPOCH_GROUP_BASE)
    exec(compile(source, str(Path(legacy.__file__)) + '::epoch_group_numbers', 'exec'), scope)
    current_search = scope['paired_search']
    new_owner = dict(c['paired'], entry=digest(epoch.HERE.read_bytes()), measurement=c['plan']['received'])

    def searches(book, marker, rows, short_sha, operator):
        old_rows = original_search(book, marker, rows, short_sha, operator)
        new_rows = current_search(book, new_owner, rows, short_sha, operator)
        for row in old_rows:
            row['namespace'] = legacy.PAIRED.rstrip('/')
            if row['iteration'] == 6:
                row['status'] = 'abandoned_unfinished'
                check(row['delta'] == epoch.DELTA and len(row['trials']) == 1 and
                      row['trials'][0]['source']['done'] == 10 and
                      not row['trials'][0].get('decisions'), 'Original abandoned i6 changed')
        for row in new_rows:
            check(row['iteration'] >= 6, 'Epoch search predates its accepted predecessor')
            row['namespace'] = epoch.EPOCH
            row['status'] = 'new_optimizer_epoch'
            choice = row.get('choice', {}).get('stored', {})
            check(choice.get('mode') == 'scaled_gradient' and choice.get('epoch') == epoch.EPOCH and
                  choice.get('producer') == ['scripts/' + epoch.HERE.name, digest(epoch.HERE.read_bytes())] and
                  choice.get('source') == c['plan']['received'], 'Different epoch direction-selection provenance')
        return old_rows + new_rows

    read = FunctionType(legacy.read_archive.__code__, dict(legacy.read_archive.__globals__,
                        accepted_records=accepted, paired_search=searches), legacy.read_archive.__name__)
    return read


def read_bound_archive(plan, registration, archive):
    c, previous = registered(plan)
    legacy = c['legacy']
    names = archive.namelist()
    check(len(names) == len(set(names)) and all(not PurePosixPath(n).is_absolute()
          and '..' not in PurePosixPath(n).parts for n in names), 'Invalid epoch archive member')
    book = legacy.prior.Members(archive)
    out = dict(case=epoch.CASE, archive=plan['archive'], worker=plan['worker'],
               input_parameters=plan['parameters'], physical_job=plan['physical_job'],
               reader_request=registration, resume=plan['resume'],
               original_four_step_measurement=c['original']['starting_measurement'],
               starting_measurement=c['plan']['received'], solver_step=plan['solver_step'],
               original_manifest=plan['original_manifest'], archive_bytes_verified=True,
               archive_read_complete=False, new_integrations=0, new_equilibria=0,
               producer_stop=legacy.prior.stops(book))
    if epoch.MARK not in book.names:
        out['stage'] = 'archive stopped before the verified optimizer epoch source was saved'
        return out
    marker, marker_ref = book.doc(epoch.MARK)
    check(marker == epoch.expected_marker(c), 'Different real outer optimizer epoch source')
    out['epoch_source'] = dict(source=marker_ref, stored=marker)
    out['original_inner_contract'] = dict(worker=c['original']['worker'],
        parameters=c['original']['parameters'], physical_job=c['original']['physical_job'])
    epoch.verify_inherited(book, c, True)
    restored, restored_ref = book.doc(epoch.RESTORED)
    check(restored == dict(epoch=epoch.EPOCH, received=plan['resume'] or c['plan']['received'],
          archive=previous['archive'], original_six_steps_and_abandoned_i6_verified=True,
          two_spring_coordinates_restored_from_saved_arrays=True,
          old_i6_status='abandoned_unfinished', old_done=10, old_total=2218),
          'Different actual restored source')
    out['epoch_restoration'] = dict(source=restored_ref, stored=restored)
    if epoch.ENTERED in book.names:
        entry, entry_ref = book.doc(epoch.ENTERED)
        dm, _, _, _ = legacy.array_file(book, c['active']['direction'][0])
        check(entry['epoch'] == epoch.EPOCH and entry['received'] == restored['received'] and
              entry['accepted'] >= 6 and entry['frame'] == dm['owner']['frame'] and
              entry['old_i6_status'] == 'abandoned_unfinished', 'Different physical epoch entry')
        if entry['accepted'] == 6:
            check(entry['x_d'] == epoch.PARENT and entry['projected'] == dm['owner']['projected'] and
                  entry['material_gradient'] == dm['owner']['material'], 'Different six-step physical entry')
        out['epoch_entry'] = dict(source=entry_ref, stored=entry)
    else:
        out['epoch_entry'] = None
    read = epoch_functions(legacy, c)
    read(book, plan, c['regs'], c['first'], c['paired'], c['underlying'], out)
    check(out['archive_read_complete'] and len(out['accepted_updates']) >= 6,
          'Incomplete original six-step material prefix')
    out['original_four_step_prefix'] = out['prefix']
    out['prefix'] = dict(received=6, received_bytes_match=True, current=len(out['accepted_updates']),
                        additional_accepted=len(out['accepted_updates'])-6)
    out['abandoned_original_i6'] = marker['old_search']
    if out['epoch_entry'] is None:
        check(len(out['accepted_updates']) == 6 and not any(r['namespace'] == epoch.EPOCH
              for r in out['paired_search']), 'Epoch numerical work without its physical-entry receipt')
    return out


def write_receipt(directory, out, legacy):
    code = inspect.getsource(legacy.write_receipt)
    old = "'actual_H020_soft_free295_accepted_field_and_paired_work.json'"
    check(code.count(old) == 1, 'Changed original small-receipt writer')
    code = code.replace(old, repr(OUT))
    scope = dict(legacy.__dict__)
    exec(compile(code, str(Path(legacy.__file__)) + '::epoch_receipt_name', 'exec'), scope)
    scope['write_receipt'](directory, out)


def expand_receipt(ref, value):
    """Recover only signed small tables if the existing writer split a long receipt."""
    result = dict(value)
    parent = Path(ref[0]).parent
    for key in ('paired_search', 'accepted_updates', 'scalar_source_cursors', 'postprocessing',
                'independent_sources', 'face_grids'):
        item = result.get(key)
        if not isinstance(item, dict) or 'tables' not in item or 'record_type' not in item:
            continue
        rows = []
        for name, size, sha in item['tables']:
            data = (BASE / parent / name).read_bytes()
            check(len(data) == size and digest(data) == sha, 'Different published epoch table')
            table = json.loads(data)
            check(table['case'] == epoch.CASE and table['category'] == key and table['first'] == len(rows),
                  'Different epoch table order')
            rows.extend(table['rows'])
        check(len(rows) == item['entries'], 'Incomplete epoch tables')
        result[key] = dict(rows) if item['record_type'] == 'mapping' else rows
    return result


def run(args):
    registration = [str(args.plan.resolve().relative_to(BASE)), args.plan_sha256]
    plan = signed(registration)
    c, _ = registered(plan)
    path = c['legacy'].official_archive(plan, args.grid_dir)
    with ZipFile(path) as archive:
        out = read_bound_archive(plan, registration, archive)
    write_receipt(args.out, out, c['legacy'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'out', 'grid-dir'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    run(parser.parse_args())
