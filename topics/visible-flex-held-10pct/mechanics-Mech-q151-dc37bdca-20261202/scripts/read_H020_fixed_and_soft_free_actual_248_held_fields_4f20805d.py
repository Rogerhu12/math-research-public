"""Read the two H020 free-yaw histories, their accepted fields, and the actual next candidates."""
import argparse
import inspect
from pathlib import Path
from unittest.mock import patch

import read_H020_H060_H080_registered_grip_paths_from_244_actual_archives_4f20805d as original


expected = {
    'H020_fixed_free': (.2, 'fixed', 'free_yaw', [.2,'fixed','free'], 633, 0, 256, 17),
    'H020_soft_free': (.2, 'compliant', 'free_yaw', [.2,'compliant','free'], 633, 2, 128, 16),
}
require = original.require


def thin_registration(z, cfg, reg, resume, model, nodes):
    _, _, _, fixture, allowed, springs, penalty, first = expected[cfg['key']]
    require(model['pad'] == [96,3072,penalty] and reg['fixture'] == model['fixture'] == fixture and
            reg['finger_rule'] == [96,3072] and reg['penalty'] == penalty and
            reg['full_allowed'] == allowed + springs and resume['allowed_shell'] == allowed and
            model['spring_coordinates'] == springs, 'Different original H020 grip and material frame')
    incoming, ref = original.checked.recorded(z, 'resolved_original_held_registration.json')
    previous = incoming['previous_nodes']
    require(incoming['original_archive_request_sha256'] == cfg['producer_request'][1] and
            incoming['physical_model'] == resume['physical_model'] == model and
            incoming['archive_id'] == resume['archive_id'] and incoming['archive_sha256'] == resume['archive_sha256'] and
            incoming['source_registration_sha256'] == cfg['registration'][1] and
            incoming['accepted_count'] == first and
            sorted(map(int, previous)) == list(range(len(previous))) and 0 < len(previous) <= first and
            all(nodes.get(k) == v for k, v in previous.items()) and
            all(previous.get(k) == v for k, v in resume['previous_nodes'].items()),
            'Different actual incoming registration or predecessor in this free-yaw history')
    return incoming['accepted_count'], ref


def run(a):
    source = inspect.getsource(original.originals)
    start = "    if key=='H020_soft_sync':"
    end = "    require(first<=incoming_count<=count,"
    require(source.count(start) == source.count(end) == 1, 'Different archive receiver')
    begin, finish = source.index(start), source.index(end)
    require(begin < finish, 'Different fixture readback')
    body = source[:begin] + '    incoming_count,incoming_reference=thin_registration(z,cfg,reg,resume,model,nodes)\n' + source[finish:]
    env = dict(original.originals.__globals__, CASES=expected, thin_registration=thin_registration)
    exec(compile(body, str(Path(__file__).resolve()) + '::original_history', 'exec'), env)
    with patch.object(original, 'originals', env['originals']), patch.object(original, 'CASES', expected):
        original.main(a)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
