"""Read the four actual held paths, their saved candidates and their recorded stops from run 47623333369."""
import argparse
from pathlib import Path
from unittest.mock import patch

import read_H040_H060_H080_three_actual_249_grip_histories_4f20805d as previous


reader = previous.reader
require = reader.require
CASES = {
    'H040_soft_free': (.4, 'compliant', 'free_yaw', 'H040-compliant-free', 633, 2, 128, 20),
    'H020_fixed_sync': (.2, 'fixed', 'synchronous', 'fixed-sync', 632, 0, 128, 8),
    'H040_fixed_sync': (.4, 'fixed', 'synchronous', 'fixed-sync', 632, 0, 128, 11),
    'H060_fixed_sync': (.6, 'fixed', 'synchronous', 'H060-fixed-sync', 632, 0, 128, 14),
}


def request(cfg, jobs):
    physical = reader.previous.signed(cfg['registration'])
    plan = reader.previous.signed(cfg['producer_request'])
    job, = [item for item in jobs if item['name'] == cfg['job']]
    args = job['args']
    nested = cfg['key'] == 'H060_fixed_sync'
    flag = '--plan' if nested else '--resume'
    require(job['script']==Path(cfg['producer'][0]).name and
            reader.source.checksum((reader.previous.BASE/cfg['producer'][0]).read_bytes())==cfg['producer'][1] and
            args[args.index(flag)+1]=='{task}/'+cfg['producer_request'][0] and
            args[args.index(flag+'-sha256')+1]==cfg['producer_request'][1],
            'Different original numerical job or archived continuation')
    if nested:
        require([plan['physical_registration'],plan['physical_sha256']]==cfg['registration'] and
                plan['fixture']=='H060-fixed-sync','Different 0.6 mm fixed synchronous selector')
        source = plan['actual_archive']
    else:
        require(args[args.index('--registration')+1]=='{task}/'+cfg['registration'][0] and
                args[args.index('--registration-sha256')+1]==cfg['registration'][1] and
                args[args.index('--through-index')+1]=='144','Different original physical request')
        source = plan
    require(source['source_registration_sha256']==cfg['registration'][1], 'Different original boundary conditions')
    return physical, source


def input_prefix(z, cfg, physical, source, model, nodes):
    key = cfg['key']
    h,_,_,fixture,allowed,springs,penalty,first = CASES[key]
    doc, ref = reader.checked.recorded(z, 'resolved_chronological_registration_from_two_measured_archives.json')
    audit, audit_ref = reader.checked.recorded(z, 'same_control_original_archive_stop_and_counts.json')
    if key == 'H060_fixed_sync':
        incoming = doc['actual_archive']
        require(doc['fixture']==fixture and [doc['physical_registration'],doc['physical_sha256']]==cfg['registration'] and
                doc['parent']['last_accepted_index']+1==incoming['accepted_count'] and
                model['shape_dimension']==639 and model['allowed_shell']==632 and model['pad']==[96,3072,128,1] and
                physical['initial_spring_travel_mm']==[0,0], 'Different captured 0.6 mm fixed-gap parent')
    else:
        incoming = doc
        if key == 'H040_soft_free':
            require(physical['gap']=='compliant' and physical['target_penalty']==penalty and
                    model['pad']==[96,3072,penalty],
                    'Different compliant free-pole source')
        else:
            require(physical['gap']=='fixed' and physical['h_mm']==model['h_mm']==h and
                    model['shell']==639 and model['contact']==[96,3072,penalty] and
                    physical['initial_finger_travel_mm']==[0,0],'Different fixed synchronous source')
    for item in ('archive_id','archive_sha256','run_id','source_commit','producer_entry','producer_job',
                 'producer_request','source_registration_sha256','allowed_shell','spring_coordinates'):
        require(incoming[item]==source[item], 'Different inherited registration member '+item)
    prior = incoming['previous_nodes']
    n = incoming['accepted_count']
    require(incoming['physical_model']==source['physical_model']==model and model['fixture']==fixture and
            model['spring_coordinates']==springs and incoming['allowed_shell']==allowed and
            audit['archive_id']==incoming['archive_id'] and audit['archive_sha256']==incoming['archive_sha256'] and
            audit['current_count']==n and audit['current_pointer_sha256']==incoming['pointer_sha256'] and
            audit['prior_count']==len(prior) and audit['prior_pointer_sha256']==incoming['previous_actual_pointer_sha256'] and
            0<len(prior)<=n and sorted(map(int,prior))==list(range(len(prior))) and
            all(nodes.get(i)==value for i,value in prior.items()), 'Different chronological ancestor or source pointer')
    return n, dict(registration=ref, original_counts=audit_ref)


def run(a):
    with patch.object(previous,'CASES',CASES), patch.object(previous,'request',request), \
         patch.object(previous,'input_prefix',input_prefix):
        return previous.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('grid-dir','out','plan'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
