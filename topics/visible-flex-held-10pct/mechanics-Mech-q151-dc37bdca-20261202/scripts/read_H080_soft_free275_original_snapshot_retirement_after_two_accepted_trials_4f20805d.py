"""Read the 519 free-275 field and verify the two accepted snapshots that retired its predecessor."""
import argparse
from hashlib import sha256
import importlib
import inspect
import json
import os
from pathlib import Path
from types import FunctionType

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-free275-519-signed-snapshot-retirement-readback-v1'
BASE_READER = ["scripts/read_H080_soft_free275_preserved_trials_and_live_decision_gradient_4f20805d.py","e5ef177edc3147dd75c27975f1986975f8acc3cbbecc68f304b97a52df3c3720"]
PHYSICAL_WORKER = ["scripts/contact_H080_soft_free275_preserve_registered_trials_and_use_the_live_decision_gradient_4f20805d.py","97a4d6c51c5d8c9ead99c62f073b248505afba168eb7360b19abc3da09d38314"]
SNAPSHOT_CHAIN = [["scripts/contact_F15_30deg_fine_4f20805d.py","98f2df37f7b7a23773708953c47c0be5d3e3b09c3a278818b0f5173a35821c73"],["scripts/contact_pressure_phase_stationary_4f20805d.py","bba808515d8b54a0c2eb4c6045017ab58975125c514c66f498a0584981be4c69"],["scripts/contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d.py","b4579b5744e82cf60c4d1790c5ff9199602f740c562b67a5335665fd951a8f8e"],["scripts/contact_H080_soft_free270_two_measured_membrane_windows_4f20805d.py","df097e8a6264d5dba89fbdab14dbe063990cbb4860428dd19d5e0fe39d663bef"],["scripts/contact_H080_soft_free270_curvature_at_two_measured_surface_extrema_4f20805d.py","aa27491419036ac108b9ab7aa0d1d89502f4e8a5003a3ca54f056ae283657657"],["scripts/contact_H080_soft_free_neighbour_control_from_the_source_checked_3023_field_4f20805d.py","2d16026663cf343eb88b81f3fd59ac8bedd7e1a2a5dd4f3a5ee75fe6e7afe74b"],["scripts/contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d.py","343c58985ea2511c843e3e77e2fe8f77e38931a83f8726e261b44f8573de647d"]]
PREVIOUS = ["results/runs/48189787898/extension-1-read-H080-soft-free275-after-the-510-candidate-identity-stop/output/actual_H080_soft_free_275_current_field_sources_and_trial_progress.json","ada86b298c3dbaa9729ffa1c973844d78e9087768a272993c8c9c239f47188b7"]
FAILED_RECEIPT = ["results/runs/48245721990/extension-1-receive-H080-soft275-original-537-failed-reader-JSON/output/original_537_reader/actual_H080_soft_free_275_current_field_sources_and_trial_progress.json","b0650a0fb5f2d4c9e07c0dbcc4bb6e3ced0bccec8afe476b510ef2b02381feb8"]
ARCHIVE = {"run_id":48198843510,"job_id":147945675989,"source_commit":"66fc37de9074d06872f1fcbb14426a014b9eadb2","archive_id":16253125197,"archive_name":"q151-extension-48198843510-1-H080-soft-free275-preserve-768-tiles-and-use-the-live-decision-gradient","archive_bytes":647335,"archive_sha256":"8579567510097bd18fe45f17c7e0523670511757774fdea93996166fd10e1ed7"}
OLD_STATE = ["peak_field/states/ada6e40c2c6f8261415fc779ed2073ae5e0714a2fde3c40a24f0ddc741910371.npz",28588,"ada6e40c2c6f8261415fc779ed2073ae5e0714a2fde3c40a24f0ddc741910371"]
MIDDLE_STATE = ["peak_field/states/d979dc3c2e50f87dfdff0ab35e1249530dd5e79cea348911039ac72d87036148.npz",28576,"d979dc3c2e50f87dfdff0ab35e1249530dd5e79cea348911039ac72d87036148"]
CURRENT_STATE = ["peak_field/states/8a70c75f081a51d0666c4becbfe5ff6886dc1d7d5f34ab0765ab50d966ae21de.npz",28591,"8a70c75f081a51d0666c4becbfe5ff6886dc1d7d5f34ab0765ab50d966ae21de"]
PHYSICAL_PLAN = ["parameters/contact_H080_soft_free275_preserve_registered_trials_and_use_the_live_decision_gradient_4f20805d.json","f85ca657f83f51f33bf3a790aea52d2512c3886dec065e61feab93198561cef8"]

def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def source(ref):
    path = (BASE / ref[0]).resolve()
    check(path.is_relative_to(BASE) and digest(path) == ref[1], 'Different signed source ' + ref[0])
    return path


def entry():
    return [HERE.relative_to(BASE).as_posix(), digest(HERE)]


def prior_snapshot_retirement(book, plan_ref, arc, prior, result, out, complete, raw):
    # Original inspect_replay has already verified the bank, the original 768
    # material tiles, the completed group, and the live root/child decisions.
    check(plan_ref == PHYSICAL_PLAN and arc == ARCHIVE and out['previous_readback'] == PREVIOUS and
          out['comparison']['non_gradient_fields_equal'] and out['points']['cursor_verified'] and
          out['complete_trial_results'] and out['points']['done'] == 768,
          'Different archived producer or candidate ancestry')
    old_state = prior['current']['state']
    current = result['current']
    check(old_state == OLD_STATE and OLD_STATE[0] not in book.names and
          prior['outputs'][OLD_STATE[0]] == dict(bytes=OLD_STATE[1], sha256=OLD_STATE[2]) and
          current['state'] == CURRENT_STATE and current['previous'] == MIDDLE_STATE[2] and
          len({OLD_STATE[2], MIDDLE_STATE[2], CURRENT_STATE[2]}) == 3,
          'Different registered two-generation state history')
    records = out['decisions']
    check([(r['candidate'], r['parent'], r['accepted']) for r in records] ==
          [(0, -1, True), (3, 0, True)], 'Different accepted decision sequence')
    pointer, pointer_ref = book.doc('peak_field/progress.json')
    check(list(pointer_ref[:3]) == list(current['pointer']),
          'Different final progress member')
    check(pointer['state_sha256'] == CURRENT_STATE[2] and pointer['previous'] == MIDDLE_STATE[2] and
          pointer['file'] == 'states/' + CURRENT_STATE[2] + '.npz', 'Different actual final snapshot pointer')
    chain = []
    predecessor = old_state
    basepoint = prior['current']['point']
    for decision, expected in zip(records, (MIDDLE_STATE, CURRENT_STATE), strict=True):
        doc, decision_ref = book.doc(decision['source'][0])
        check(list(decision_ref[:3]) == list(decision['source'][:3]) and doc['accepted'] is True and
              doc['candidate'] == decision['candidate'] and doc['parent'] == decision['parent'] and
              doc['base'] == basepoint and doc['point'] == decision['point'],
              'Different archived base or endpoint in accepted transition')
        meta, x, travel, state_ref = book.state(expected[0])
        field = complete[decision['candidate']][2]
        check(list(state_ref[:3]) == expected and expected[0] == 'peak_field/states/' + expected[2] + '.npz' and
              [raw(x), raw(travel)] == doc['point'] == [meta['x_sha256'],meta['d_sha256']] and
              meta['observed'] == field and [field['x_sha256'],field['d_sha256']] == doc['point'] and
              meta['origin'] == pointer['origin'] == result['origin'] and
              meta['model_contract'] == pointer['model_contract'] and
              meta['rule'] == pointer['rule'] == field['source_rule'] == 'g5t4096' and
              field['operator_identity'] == pointer['model_contract']['local_control'] and
              field['proper_pose'] and field['constraint_residual'] < 1e-7 and
              travel.tolist() == field['finger_travel_mm'],
              'Different accepted state arrays, observation, or physical owner')
        chain.append(dict(parent_state=predecessor, accepted_state=expected, decision=decision_ref,
                          base_point=basepoint, accepted_point=doc['point'], candidate=decision['candidate'],
                          parent_candidate=decision['parent'], trial_gradient=doc['trial_gradient']))
        predecessor = expected
        basepoint = doc['point']
    check(basepoint == current['point'] and current['actual'] == complete[3][2],
          'The second accepted trial did not produce the current field')
    return dict(reader=entry(), original_replay_reader=BASE_READER, checked_source_files=SNAPSHOT_CHAIN,
                archive=arc, historical_prior=PREVIOUS, retired_state=OLD_STATE,
                previous_pointer=prior['current']['pointer'], previous_pointer_predecessor=prior['current']['previous'],
                current_pointer=pointer_ref,
                actual_accepted_snapshots=chain, old_state_present_in_current_archive=False,
                old_state_added_to_restore_inventory=False,
                state_retention='snapshot keeps the current state and its direct predecessor; the next accepted write retires the grandparent.',
                source_of_prior_state_bytes='The signed prior receipt records the original archive and member digest.')


def with_retirement(reader):
    original = inspect.getsource(reader.inspect_replay)
    insertion = """        else:
            raise ValueError('Missing retained prior work '+name)"""
    checked = """        elif name == OLD_STATE[0]:
            check(spec == dict(bytes=OLD_STATE[1], sha256=OLD_STATE[2]), 'Different prior state registration')
            out['original_snapshot_retirement'] = prior_snapshot_retirement(
                b, plan_ref, arc, pri, result, out, complete, raw)
        else:
            raise ValueError('Missing retained prior work '+name)"""
    check(original.count(insertion) == 1, 'Different original missing-state validation')
    scope = dict(reader.inspect_replay.__globals__, OLD_STATE=OLD_STATE,
                 prior_snapshot_retirement=prior_snapshot_retirement)
    exec(compile(original.replace(insertion, checked), str(HERE) + '::original_replay_checks', 'exec'), scope)
    inspect_actual = scope['inspect_replay']

    def read(book, producer, plan, job, arc, result, raw):
        out = inspect_actual(book, producer, plan, job, arc, result, raw)
        check(out.get('original_snapshot_retirement') and out['prior_work_preserved'] and
              OLD_STATE[0] not in book.restore, 'Missing verified retirement or invalid recovery inventory')
        out['prior_work_preservation_scope'] = (
            'Registered candidate and material work retained under the original rules. '
            'Explicitly retired state and gradient members are outside the current archive inventory.')
        out['reader_sources'] = [entry(), BASE_READER]
        return out
    return read


def run(a):
    request_ref = [a.plan.resolve().relative_to(BASE).as_posix(), a.plan_sha256]
    q = json.loads(source(request_ref).read_bytes())
    reader = importlib.import_module(source(BASE_READER).stem)
    check(Path(reader.__file__).resolve() == source(BASE_READER), 'Different original physical readback')
    for item in SNAPSHOT_CHAIN:
        source(item)
    check(q['entry'] == entry() and q['schema'] == SCHEMA and q['base_reader'] == BASE_READER and
          q['failed_reader_receipt'] == FAILED_RECEIPT and q['physical_entry'] == PHYSICAL_WORKER and
          q['physical_plan'] == PHYSICAL_PLAN and q['archive'] == ARCHIVE and
          q['expected_execution'] == [ARCHIVE['run_id'], ARCHIVE['job_id'], ARCHIVE['source_commit']] and
          q['solver_step'] == 'failure' and q['reader_case'] == os.environ.get('CASE', q['reader_case']),
          'Different registered 519 execution or readback case')
    failed = reader.signed(FAILED_RECEIPT)
    missed = failed['material_identity_replay']
    check(failed['archive'] == ARCHIVE and failed['script_sha256'] == PHYSICAL_WORKER[1] and
          missed['previous_readback'] == PREVIOUS and missed['prior_work_preserved'] is False and
          missed['type'] == 'ValueError' and missed['error'] == 'Missing retained prior work ' + OLD_STATE[0] and
          failed['current']['state'] == CURRENT_STATE and failed['current']['previous'] == MIDDLE_STATE[2] and
          failed['outputs'][MIDDLE_STATE[0]] == dict(bytes=MIDDLE_STATE[1], sha256=MIDDLE_STATE[2]) and
          failed['outputs'][CURRENT_STATE[0]] == dict(bytes=CURRENT_STATE[1], sha256=CURRENT_STATE[2]),
          'Different observed retirement failure, physical archive, or state registrations')
    original = reader.run
    bound = FunctionType(original.__code__,
                         dict(original.__globals__, HERE=HERE, SCHEMA=SCHEMA, inspect_replay=with_retirement(reader)),
                         original.__name__, original.__defaults__, original.__closure__)
    bound.__kwdefaults__ = original.__kwdefaults__
    return bound(a)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'grid-dir', 'out'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    run(parser.parse_args())
