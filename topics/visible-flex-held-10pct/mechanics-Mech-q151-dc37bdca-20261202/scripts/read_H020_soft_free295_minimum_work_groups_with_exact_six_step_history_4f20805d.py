"""Read the real H020 selector with its scoped signed historical inputs.

The full historical proof is one small signed sidecar. The current scientific
receipt references it and retains the original current-field and selection checks.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import contact_H020_soft_free295_minimum_work_groups_with_exact_six_step_history_4f20805d as adapter

BASE = adapter.BASE
HERE = Path(__file__).resolve()
SCHEMA = 'q151-H020-minimum-work-signed-history-readback-v1'
OUT = adapter.ACTUAL
PROOF = 'H020_minimum_work_signed_history_readback.json'
check, signed, save = adapter.check, adapter.signed, adapter.save


def bound(ref):
    q = signed(ref)
    check(q['schema'] == SCHEMA and q['entry'] ==
          [str(HERE.relative_to(BASE)), adapter.digest(HERE)], 'Different outer epoch readback')
    check(q.get('physical_request') and q.get('physical_job') and q.get('archive'),
          'The actual selector job and archive are required')
    p, inner, core, c, value, previous = adapter.context(q['physical_request'])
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
            original_calls = adapter.received_history_calls(p, inner, c, previous)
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
            with adapter.ancestor_access(p, inner, c, path, donor, calls, history), \
                    patch.object(core, 'registered', registered):
                out = core.read_bound_archive(physical, ref, z)
            _, _, history_rows = adapter.history_context(p, inner, c)
            expected_read_calls = adapter.expected_history_calls(history_rows, book.names, c)
            check(out['archive_read_complete'] and
                  out['accepted_updates'][:len(previous['accepted_updates'])] == previous['accepted_updates'] and
                  calls == expected_read_calls and z.namelist() == names,
                  'Different received accepted prefix or explicit historical-member use')
            selector, identity, inherited_groups = adapter.selection_context(p, inner, core, c, previous)
            selector.audit(book, out, identity, inherited_groups, c['legacy'])
            out['original_six_step_prefix'] = out['prefix']
            out['prefix'] = dict(received=len(previous['accepted_updates']), received_bytes_match=True,
                                current=len(out['accepted_updates']),
                                additional_accepted=len(out['accepted_updates'])-len(previous['accepted_updates']))
            out['outer_source'] = dict(source=marker_ref, stored=marker)
            out['outer_restoration'] = dict(source=restored_ref, stored=restored)
            if adapter.STOP in book.names:
                stop, stop_ref = book.doc(adapter.STOP)
                check(out['producer_stop'][adapter.STOP]['source'] == stop_ref,
                      'Different original stop reference')
                out['outer_stop'] = dict(source=stop_ref, type=stop.get('type'), error=stop.get('error'),
                                        full_trace_in='producer_stop', key=adapter.STOP)
            out['readback_request'] = ref
            out['physical_request'] = q['physical_request']
            out['native_cycle_readback'] = native_cycle
            out['receipt_generators'] = [q['entry'], q['producer'], q['original_reader'], adapter.HISTORY_READER]
            proof.update(stage='current continuation read with explicitly signed ancestor evidence',
                         archive_read_complete=True, ancestor_member_verified=True,
                         current_zip_contains_ancestor_gradient=p['ancestor_gradient'][0] in book.names,
                         current_archive_member_names_modified=False, fallback_calls=calls,
                         source_scope='Only the original six-step inheritance check borrows explicitly signed absent history. The current field and work are read from the real outer physical ZIP.',
                         current_field_checks='Original accepted records, paired work, source rules, current field and face checks are unchanged.')
            save(a.out / PROOF, proof)
            proof_data = (a.out / PROOF).read_bytes()
            out['ancestry_readback'] = dict(proof_source=[PROOF, len(proof_data), sha256(proof_data).hexdigest()],
                archive_read_complete=True, current_archive_member_names_modified=False,
                current_zip_contains_ancestor_gradient=p['ancestor_gradient'][0] in book.names,
                borrowed_historical_members=[row['requested_as'] for row in calls],
                scope='Complete signed evidence is in the referenced small proof; current fields and work are not borrowed.')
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
