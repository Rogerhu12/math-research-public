"""Continue the measured 4131-coordinate fixed-gap branch in its 95 to 120 degree window."""
import inspect
import json
from pathlib import Path

import contact_H060_4131_continue_from_signed_latest_measured_history_4f20805d as measured

HERE = Path(__file__).resolve()
ORIGINAL = '7adca8b451e02afd7bff17489e0ff3ca7c5cac0cbd19c21d25eb5cd09cf37aaf'
single = measured.previous.single
check = measured.check


def verify_window(a, req, restored):
    formal_path, formal_digest = req['measured_90_and_pending_95']
    source = measured.previous.source.owner.BASE / formal_path
    check(measured.digest(source) == formal_digest and a.through_index == req['through_index'] == 24,
          'Different 4131 measured path or requested control window')
    case = json.loads(source.read_bytes())['cases'][0]
    last = case['accepted'][-1]
    first_trial = case['next_candidates']['19/source_predecessor']
    parent = req['actual_parent']
    pending = req['pending_chronological_candidate']
    check(req['physical_model'] == case['physical_model'] and 19 <= req['accepted_count'] <= 25,
          'Different fixed gap material history')
    if req['source_archive'] == case['original_archive']:
        check(req['last_completed_index'] == last['index'] == 18 and parent['x_sha256'] == last['x'] and
              parent['d_sha256'] == last['d'] and parent['endpoint'] == last['endpoint'] and
              req['pointer_sha256'] == case['original_pointer']['sha256'] and
              parent['raw_material_g'] == last['material_gradient'], 'Different measured 90 degree predecessor')
        check(pending and not pending['completed'] and pending['index'] == first_trial['index'] == 19 and
              all(pending[k] == first_trial[k] for k in ('state','seed_x','seed_d','x_sha256',
                  'd_sha256','operator_identity','rule')) and
              req['pending_material']['member'] == first_trial['actual_material']['member'] and
              req['pending_material']['raw_gradient'] == first_trial['actual_material']['gradient_sha256'],
              'Different 95 degree candidate or full material force')
        bank = case['existing_search']
        for name in ('last_shell_H.json','selected_endpoint.json'):
            member = 'previous_material_H/' + name
            check(restored['outputs'][member]['sha256'] == bank[member]['sha256'] and
                  restored['outputs'][member]['bytes'] == bank[member]['bytes'],
                  'Different retained matrix or selected endpoint ' + member)
    else:
        check(req['producer']['entry'] == ['scripts/'+HERE.name, measured.digest(HERE)] and
              req['source_archive']['archive_id'] != case['archive_id'],
              'Different subsequent producer for this fixed-gap window')
    measured.previous.source.owner.save(a.out/'measured_4131_window_restart.json', dict(
        through_index=a.through_index, archive=req['source_archive'], accepted_count=req['accepted_count'],
        previous_endpoint=parent['endpoint'], material_gradient=parent['raw_material_g'], pending=pending,
        pending_material=req.get('pending_material'), selected_search=req.get('optional_material_search'),
        eligible_same_control_matrix=req.get('matrix_source')))


def main():
    check(measured.digest(measured.__file__) == ORIGINAL, 'Different original full-archive solver')
    source = inspect.getsource(measured.main)
    source = single(source, '    body=inspect.getsource(fn)', '''    body=inspect.getsource(fn)
    body=previous.single(body,"args[args.index('--through-index')+1] == '144'",
                              "args[args.index('--through-index')+1] == ('24' if entry.name==bounded_entry else '144')")''')
    source = single(source, 'actual_parent_name=Path(previous.__file__).name,actual_parent_sha=PARENT',
                    'actual_parent_name=Path(measured.__file__).name,actual_parent_sha=ORIGINAL,bounded_entry=HERE.name')
    source = single(source, '        out=original_read(a,req)',
                    '        out=original_read(a,req)\n        verify_window(a,req,out)')
    scope = dict(measured.main.__globals__, HERE=HERE, measured=measured, ORIGINAL=ORIGINAL, verify_window=verify_window)
    exec(compile(source, str(HERE)+'::bounded_4131_window', 'exec'), scope)
    return scope['main']()


if __name__ == '__main__':
    main()
