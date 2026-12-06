"""Read the three held paths produced by their original batch 249 continuations."""
import argparse
import inspect
from pathlib import Path
from unittest.mock import patch

import read_H020_H060_H080_registered_grip_paths_from_244_actual_archives_4f20805d as reader


CASES = {
    'H040_soft_sync': (.4, 'compliant', 'synchronous', 'compliant-sync', 632, 2, 128, 17),
    'H060_soft_free': (.6, 'compliant', 'free_yaw', 'H060-compliant-free', 633, 2, 128, 19),
    'H080_fixed_sync': (.8, 'fixed', 'synchronous', [.8, 'fixed', 'sync'], 632, 0, 256, 22),
}
require = reader.require


def request(cfg, jobs):
    physical = reader.previous.signed(cfg['registration'])
    plan = reader.previous.signed(cfg['producer_request'])
    job, = [item for item in jobs if item['name'] == cfg['job']]
    args = job['args']
    nested = cfg['key'] == 'H060_soft_free'
    flag = '--plan' if nested else '--resume'
    require(job['script'] == Path(cfg['producer'][0]).name and
            reader.source.checksum((reader.previous.BASE / cfg['producer'][0]).read_bytes()) == cfg['producer'][1] and
            args[args.index(flag) + 1] == '{task}/' + cfg['producer_request'][0] and
            args[args.index(flag + '-sha256') + 1] == cfg['producer_request'][1], 'Different original continuation')
    if nested:
        require([plan['physical_registration'], plan['physical_sha256']] == cfg['registration'] and
                plan['fixture'] == 'H060-compliant-free', 'Different H060 selector or physical registration')
        source = plan['actual_archive']
    else:
        require(args[args.index('--registration') + 1] == '{task}/' + cfg['registration'][0] and
                args[args.index('--registration-sha256') + 1] == cfg['registration'][1] and
                args[args.index('--through-index') + 1] == '144', 'Different held cycle')
        source = plan
    require(source['source_registration_sha256'] == cfg['registration'][1], 'Different physical source')
    return physical, source


def input_prefix(z, cfg, physical, source, model, nodes):
    key = cfg['key']
    _, _, _, fixture, allowed, springs, penalty, first = CASES[key]
    if key == 'H080_fixed_sync':
        require(physical['fixture'] == fixture and physical['finger_rule'] == [96,3072] and
                physical['penalty'] == penalty and physical['full_allowed'] == allowed and model['pad'] == [96,3072,penalty],
                'Different fixed-gap synchronous grip')
        incoming, ref = reader.checked.recorded(z, 'resolved_original_held_registration.json')
        require(incoming['original_archive_request_sha256'] == cfg['producer_request'][1],
                'Different original fixed-gap history')
    else:
        plan, ref = reader.checked.recorded(z, 'resolved_223_original_chronological_registration.json')
        if key == 'H060_soft_free':
            incoming = plan['actual_archive']
            require([plan['physical_registration'], plan['physical_sha256']] == cfg['registration'] and
                    plan['parent']['last_accepted_index'] + 1 == incoming['accepted_count'] and
                    physical['initial_spring_travel_mm'] == [0,0] and model['shape_dimension'] == 639 and
                    model['allowed_shell'] == allowed and model['pad'] == [96,3072,penalty,1], 'Different free-yaw soft grip')
        else:
            incoming = plan
            require(physical['h_mm'] == model['h_mm'] == .4 and physical['gap'] == 'compliant' and
                    physical['initial_finger_travel_mm'] == [0,0] and physical['pad'] == [96,3072] and
                    model['shell'] == 639 and model['contact'] == [96,3072,penalty], 'Different synchronous soft grip')
    for field in ('archive_id','archive_sha256','run_id','source_commit','producer_entry','producer_request',
                  'producer_job','source_registration_sha256','allowed_shell','spring_coordinates'):
        require(incoming[field] == source[field], 'Different inherited archive field: ' + field)
    previous = incoming['previous_nodes']
    require(incoming['physical_model'] == source['physical_model'] == model and model['spring_coordinates'] == springs and
            incoming['accepted_count'] == first and 0 < len(previous) <= first and
            sorted(map(int,previous)) == list(range(len(previous))) and all(nodes.get(k) == v for k,v in previous.items()),
            'Different original accepted prefix')
    return first, ref


def run(a):
    body = inspect.getsource(reader.originals)
    begin = "    reg = previous.signed(cfg['registration'])"
    next_block = "    if 'source_path_progress.json' not in z.namelist():"
    old_prefix = "all(nodes.get(k)==r for k,r in resume['previous_nodes'].items())"
    case = "    if key=='H020_soft_sync':"
    end = '    require(first<=incoming_count<=count,'
    require(all(body.count(txt) == 1 for txt in (begin,next_block,old_prefix,case,end)), 'Changed original held path reader')
    body = body[:body.index(begin)] + '    reg,resume=request(cfg,jobs)\n' + body[body.index(next_block):]
    body = body.replace(old_prefix, "all(nodes.get(k)==r for k,r in resume.get('previous_nodes',{}).items())")
    body = body[:body.index(case)] + '    incoming_count,incoming_reference=input_prefix(z,cfg,reg,resume,model,nodes)\n' + body[body.index(end):]
    env = dict(reader.originals.__globals__,CASES=CASES,request=request,input_prefix=input_prefix)
    exec(compile(body, str(Path(__file__).resolve()) + '::actual_249_paths', 'exec'), env)
    with patch.object(reader,'CASES',CASES), patch.object(reader,'originals',env['originals']):
        reader.main(a)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
