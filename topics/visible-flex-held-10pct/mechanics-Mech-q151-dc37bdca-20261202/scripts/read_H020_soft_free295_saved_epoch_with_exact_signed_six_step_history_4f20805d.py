"""Read the actual H020 archive with separately verified six-step historical members.

Only the original inheritance check can borrow its explicitly registered history.
The current field, material work, accepted decisions and numerical gates are unchanged.
"""
import argparse
from contextlib import contextmanager
from io import BytesIO
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import contact_H020_soft_free295_saved_epoch_with_exact_native_cycle_and_ancestor_4f20805d as adapter

BASE = adapter.BASE
HERE = Path(__file__).resolve()
SCHEMA = 'q151-H020-signed-six-step-history-readback-v1'
OUT = adapter.ACTUAL
PROOF = 'H020_continued_epoch_signed_six_step_history_readback.json'
PREVIOUS_READER = ["scripts/read_H020_soft_free295_saved_epoch_with_exact_native_cycle_and_ancestor_4f20805d.py","8869199ad8fd14fdf896a83e9408dd007f76678dc223a14cd8cb610c674b1b5c"]
check, signed, save = adapter.check, adapter.signed, adapter.save


def bound(ref):
    q = signed(ref)
    check(q['schema'] == SCHEMA and q['entry'] ==
          [str(HERE.relative_to(BASE)), adapter.digest(HERE)], 'Different outer epoch readback')
    check(q['previous_reader'] == PREVIOUS_READER, 'Different original readback source')
    adapter.local(PREVIOUS_READER)
    p, inner, core, c, value, previous = adapter.context(q['physical_request'])
    historical_members(inner, c, q)
    jobref, task = adapter.job(q['physical_request'])
    check(q['producer'] == p['entry'] and q['physical_job'] == jobref and
          q['original_reader'] == p['inner_reader'], 'Different true outer producer or inner reader')
    arc = q['archive']
    check(isinstance(arc, dict) and q['expected_execution'] ==
          [arc['run_id'], arc['job_id'], arc['source_commit']], 'Unbound actual continuation archive')
    if q['original_manifest'] is not None:
        manifest = signed(q['original_manifest'])
        check(manifest['job'] == task and manifest['run_id'] == str(arc['run_id']) and
              manifest['source_sha'] == arc['source_commit'] and
              manifest['script_sha256'] == q['producer'][1] and
              manifest['solver_step'] == q['solver_step'], 'Different actual outer run receipt')
    transport = dict(archive=arc, physical_job_name=task['name'],
                     solver_step=q['solver_step'], original_manifest=q['original_manifest'])
    return q, p, inner, core, c, value, previous, transport



def historical_members(inner, c, q):
    """Only the unchanged original verify_inherited inputs may be borrowed."""
    expected = [dict(requested=ref[0], member=list(ref))
                for ref in inner.inherited_members(c)]
    pointer = c['received']['current_field']['pointer']
    expected.append(dict(requested=inner.OLD_PROGRESS, member=list(pointer)))
    check(q['history_receipt'] == c['plan']['received'] and
          q['historical_members'] == expected and len(expected) == 21,
          'Different exact six-step historical-member allowlist')
    check(len({row['requested'] for row in expected}) == len(expected) and
          all(len(row['member']) == 3 and row['member'][1] > 0 and
              not PurePosixPath(row['requested']).is_absolute() and
              '..' not in PurePosixPath(row['requested']).parts
              for row in expected), 'Invalid signed historical-member mapping')
    return expected


@contextmanager
def historical_access(inner, c, current, donor_path, calls, evidence, q):
    """Borrow signed history only while the original inheritance check runs."""
    mapping = historical_members(inner, c, q)
    names = list(current.z.namelist())
    unchanged_read = type(current).read
    unchanged_verify = inner.verify_inherited
    arc = c['received']['archive']
    check(donor_path.stat().st_size == arc['archive_bytes'] and
          adapter.digest(donor_path) == arc['archive_sha256'],
          'Different original six-step archive')
    evidence.update(allowlist=mapping, ancestor_archive=arc,
                    current_archive_member_names_modified=False,
                    borrowing_scope='Only original verify_inherited; current field and material readers use the current archive.',
                    membership=[dict(row, present_in_current=row['requested'] in current.names)
                                for row in mapping])
    missing = [row for row in mapping if row['requested'] not in current.names]
    evidence['missing_historical_members'] = missing
    available = {}
    active = []
    used = {}
    with ZipFile(donor_path) as donor_zip:
        donor = c['legacy'].prior.Members(donor_zip)
        for row in missing:
            data, actual = unchanged_read(donor, row['member'][0])
            check(actual == row['member'],
                  'Different signed historical ancestor member ' + row['member'][0])
            available[row['requested']] = (data, actual)
        # Retain the earlier adapter's independent gradient payload/owner check.
        gradient = c['received']['current_field']['gradient']
        data, actual = unchanged_read(donor, gradient[0])
        check(actual == gradient[:3], 'Different signed original gradient member')
        import numpy as np
        with np.load(BytesIO(data), allow_pickle=False) as archive:
            meta = json.loads(archive['metadata'].item())
            g = archive['gradient']
            check(g.shape == (1935,) and np.isfinite(g).all() and
                  c['legacy'].prior.raw(g) == meta['g'] == gradient[3] and
                  (meta['owner'], meta['x']) ==
                  (c['received']['material_frame']['original_operator'], inner.PARENT[0]),
                  'Different original gradient array or physical owner')
        by_name = {row['requested']: row for row in missing}

        def read(book, name):
            if (active and book is active[-1] and book.z is current.z and
                    name not in book.names and name in available):
                data, actual = available[name]
                if name not in used:
                    item = dict(requested_as=name, member=list(actual), archive=arc, reads=0)
                    used[name] = item
                    calls.append(item)
                used[name]['reads'] += 1
                return data, list(actual)
            return unchanged_read(book, name)

        def verify(book, context, copied_progress):
            if context is not c or book.z is not current.z:
                return unchanged_verify(book, context, copied_progress)
            check(copied_progress is True and not active and set(book.names) == set(names),
                  'Different original historical-check scope')
            active.append(book)
            try:
                return unchanged_verify(book, context, copied_progress)
            finally:
                active.pop()

        with patch.object(type(current), 'read', read), \
                patch.object(inner, 'verify_inherited', verify):
            yield
            check(type(current).read is read and inner.verify_inherited is verify,
                  'Historical read hooks changed during current-field reception')
        check(not active and current.z.namelist() == names and set(current.names) == set(names),
              'The physical archive member inventory changed')
    expected = [row['requested'] for row in missing]
    check([row['requested_as'] for row in calls] == expected and
          all(row['member'] == by_name[row['requested_as']]['member'] and row['reads'] >= 1
              for row in calls), 'Different use of the exact historical-member allowlist')
    evidence.update(ancestor_archive_bytes_and_sha256_verified=True,
                    all_missing_registered_members_verified=True, fallback_calls=calls)


def run(a):
    ref = [str(a.plan.resolve().relative_to(BASE)), a.plan_sha256]
    proof = dict(schema=SCHEMA, entry=[str(HERE.relative_to(BASE)), adapter.digest(HERE)],
                 adapter_request=ref, new_integrations=0, new_equilibria=0,
                 archive_read_complete=False, stage='checking the real outer producer')
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    try:
        q, p, inner, core, c, value, previous, transport = bound(ref)
        path = c['legacy'].official_archive(transport, a.grid_dir / 'current_epoch')
        proof.update(current_archive=q['archive'], current_archive_bytes_and_sha256_verified=True,
                     physical_request=q['physical_request'], physical_job=q['physical_job'],
                     ancestor_archive=c['received']['archive'], ancestor_receipt=p['ancestor_receipt'],
                     ancestor_gradient=p['ancestor_gradient'])
        save(a.out / PROOF, proof)
        with ZipFile(path) as z:
            names = z.namelist()
            check(len(names) == len(set(names)) and all(not PurePosixPath(n).is_absolute() and
                  '..' not in PurePosixPath(n).parts for n in names), 'Invalid physical archive members')
            book = c['legacy'].prior.Members(z)
            native_cycle = dict(receipt_present=False, supplied=False,
                                old_zip_recovered=False, old_zip_hash_verified=False)
            if adapter.CYCLE_RECEIPT in book.names:
                cycle, cycle_ref = book.doc(adapter.CYCLE_RECEIPT)
                native_cycle = dict(adapter.validate_cycle_receipt(cycle, p),
                                    receipt_present=True, member=cycle_ref, stored=cycle)
            proof['native_cycle_readback'] = native_cycle
            partial = dict(case=inner.CASE, archive=q['archive'], worker=q['producer'],
                           input_parameters=q['physical_request'], physical_job=q['physical_job'],
                           reader_request=ref, readback_request=ref, resume=p['received'],
                           archive_read_complete=False, new_integrations=0, new_equilibria=0,
                           producer_stop=c['legacy'].prior.stops(book),
                           native_cycle_readback=native_cycle)
            if adapter.ORIGIN not in book.names:
                partial['stage'] = 'outer continuation stopped before its verified parent origin'
                partial['ancestry_readback'] = dict(proof, stage=partial['stage'])
                core.write_receipt(a.out, partial, c['legacy'])
                save(a.out / PROOF, partial['ancestry_readback'])
                return
            marker, marker_ref = book.doc(adapter.ORIGIN)
            expected = adapter.origin(q['physical_request'], p, c, previous,
                                      q['archive']['run_id'], q['archive']['source_commit'],
                                      marker['run_attempt'])
            check(marker == expected and q['archive']['archive_name'] ==
                  'q151-extension-%d-%d-%s' % (marker['run_id'], marker['run_attempt'], marker['case']),
                  'Different actual wrapper origin or ZIP owner')
            if adapter.RESTORED not in book.names:
                partial.update(stage='verified parent without a completed saved-state restore',
                               outer_source=dict(source=marker_ref, stored=marker))
                partial['ancestry_readback'] = dict(proof, stage=partial['stage'])
                core.write_receipt(a.out, partial, c['legacy'])
                save(a.out / PROOF, partial['ancestry_readback'])
                return
            restored, restored_ref = book.doc(adapter.RESTORED)
            inherited = adapter.members(previous)
            borrowed = [dict(member=p['ancestor_gradient'][:3], archive=c['received']['archive'])]
            parent_has_gradient = previous['ancestry_readback']['current_zip_contains_ancestor_gradient']
            check(type(parent_has_gradient) is bool, 'Missing measured parent archive membership')
            original_calls = [] if parent_has_gradient else borrowed
            check(restored == adapter.restored_proof(p, c, previous, inherited, original_calls),
                  'Different verified material state, trial prefix or restoration provenance')
            donor = c['legacy'].official_archive(c['original'], a.grid_dir / 'six_step_ancestor')
            # Every field below describes the actual wrapper job, never a synthetic old job.
            physical = dict(case=inner.CASE, worker=q['producer'], parameters=q['physical_request'],
                            physical_job=q['physical_job'], archive=q['archive'], resume=p['received'],
                            solver_step=q['solver_step'], original_manifest=q['original_manifest'])

            def registered(actual):
                check(actual is physical, 'Unexpected delegated current-field registration')
                return c, previous

            calls = []
            history = {}
            proof['historical_access'] = history
            with historical_access(inner, c, book, donor, calls, history, q), \
                    patch.object(core, 'registered', registered):
                out = core.read_bound_archive(physical, ref, z)
            expected_read_names = [row['requested'] for row in history['missing_historical_members']]
            check(out['archive_read_complete'] and
                  out['accepted_updates'][:len(previous['accepted_updates'])] == previous['accepted_updates'] and
                  [row['requested_as'] for row in calls] == expected_read_names and z.namelist() == names,
                  'Different received accepted prefix or explicit historical-member use')
            out['original_six_step_prefix'] = out['prefix']
            out['prefix'] = dict(received=len(previous['accepted_updates']), received_bytes_match=True,
                                current=len(out['accepted_updates']),
                                additional_accepted=len(out['accepted_updates'])-len(previous['accepted_updates']))
            out['outer_source'] = dict(source=marker_ref, stored=marker)
            out['outer_restoration'] = dict(source=restored_ref, stored=restored)
            if adapter.STOP in book.names:
                stop, stop_ref = book.doc(adapter.STOP)
                out['outer_stop'] = dict(source=stop_ref, stored=stop)
            out['readback_request'] = ref
            out['physical_request'] = q['physical_request']
            out['native_cycle_readback'] = native_cycle
            out['receipt_generators'] = [q['entry'], q['producer'], q['original_reader'], q['previous_reader']]
            proof.update(stage='current continuation read with explicitly signed ancestor evidence',
                         archive_read_complete=True, ancestor_member_verified=True,
                         current_zip_contains_ancestor_gradient=p['ancestor_gradient'][0] in book.names,
                         current_archive_member_names_modified=False, fallback_calls=calls,
                         source_scope='The actual outer physical ZIP is unchanged. Only exact registered six-step history absent from it is borrowed from the separately signed original archive during the original inheritance check. No current field or work is supplied by the donor.',
                         current_field_checks='Original accepted records, paired work, source rules, current field and face checks are unchanged.')
            out['ancestry_readback'] = dict(proof)
        core.write_receipt(a.out, out, c['legacy'])
        save(a.out / PROOF, proof)
    except Exception as exc:
        proof.update(type=type(exc).__name__, error=str(exc), trace=traceback.format_exc(),
                     archive_read_complete=False)
        save(a.out / PROOF, proof)
        raise


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'grid-dir', 'out'):
        parser.add_argument('--' + key, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    run(parser.parse_args())
