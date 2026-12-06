"""Receive the real H040 fixed-gap first-return prefix and its unfinished original candidate."""
import argparse
import inspect
from pathlib import Path
from unittest.mock import patch

import read_H020_H060_H080_registered_grip_paths_from_244_actual_archives_4f20805d as original


CASE = 'H040_fixed_free'
expected = {CASE: (.4, 'fixed', 'free_yaw', 'H040-fixed-free', 633, 0, 256, 20)}
require = original.require


def fixed_registration(z, cfg, reg, resume, model, nodes):
    require(model['pad'] == [96,3072,256] and reg['gap'] == 'fixed' and reg['target_penalty'] == 256 and
            resume['allowed_shell'] == 633 and model['spring_coordinates'] == 0,
            'Different original fixed-gap control, reference pressure or penalty')
    incoming, ref = original.checked.recorded(z, 'resolved_original_held_registration.json')
    supplied=original.previous.signed(resume['producer_request'])
    require(supplied['physical_model']==model and supplied['source_registration_sha256']==cfg['registration'][1] and
            resume['accepted_count']==20 and resume['last_endpoint']==cfg['last_published_endpoint'] and
            resume['verified_candidate']['index']==20 and not resume['verified_candidate']['completed'] and
            len(resume['verified_candidate']['x_sha256'])==64,
            'Different original 95 degree predecessor or first 100 degree trial')
    proof, original_stop = original.checked.recorded(z,'actual_incomplete_100_source.json')
    require(proof['pointer']==resume['pointer_sha256'] and proof['archive']==resume['archive_sha256'] and
            proof['pending']==resume['verified_candidate'] and proof['accepted_count']==20 and
            proof['last_endpoint']==resume['last_endpoint'] and proof['observed_failure_documents']==[] and
            proof['numerical_stop_reason'] is None,'Different previously measured 100 degree candidate')
    require(incoming['original_archive_request_sha256'] == cfg['producer_request'][1] and
            incoming['physical_model'] == resume['physical_model'] == model and
            incoming['archive_id'] == resume['archive_id'] and incoming['archive_sha256'] == resume['archive_sha256'] and
            incoming['pointer_sha256'] == resume['pointer_sha256'] and
            incoming['accepted_count'] == resume['accepted_count'] == 20 and
            all(nodes.get(k) == v for k, v in incoming['previous_nodes'].items()) and
            set(map(int,incoming['previous_nodes']))==set(range(supplied['accepted_count'])) and
            all(incoming['previous_nodes'].get(k)==v for k,v in resume['previous_nodes'].items()),
            'Different signed numerical predecessor for the original H040 grip')
    return incoming['accepted_count'], dict(resolved=ref,original_100_trial=original_stop)


def run(a):
    source = inspect.getsource(original.originals)
    start = "    if key=='H020_soft_sync':"
    end = "    require(first<=incoming_count<=count,"
    require(source.count(start) == source.count(end) == 1, 'Different archive receiver')
    begin, finish = source.index(start), source.index(end)
    require(begin < finish, 'Different fixture readback')
    body = source[:begin] + '    incoming_count,incoming_reference=fixed_registration(z,cfg,reg,resume,model,nodes)\n' + source[finish:]
    marker='    for i in sorted(selected):'
    require(body.count(marker)==1,'Different actual-physics readback')
    body=body.replace(marker,'    selected.update(range(first,count))\n'+marker)
    env = dict(original.originals.__globals__, CASES=expected, fixed_registration=fixed_registration)
    exec(compile(body, str(Path(__file__).resolve()) + '::original_history', 'exec'), env)
    with patch.object(original, 'originals', env['originals']), patch.object(original, 'CASES', expected):
        original.main(a)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
