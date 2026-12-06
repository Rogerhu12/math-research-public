"""Read the original 0.4 mm compliant synchronous grip at 105, 110 and 115 degrees."""
import argparse
import inspect
from pathlib import Path

import read_H060_soft_free_two_measured_controls_after_110_degrees_4f20805d as prior

reader=prior.reader
require=prior.require
CASES={'H040_soft_sync':(.4,'compliant','synchronous','compliant-sync',632,2,128,22)}


def prefix(z,cfg,physical,source,model,nodes):
    incoming,ref=reader.checked.recorded(z,'resolved_chronological_registration_from_two_measured_archives.json')
    counts,cs=reader.checked.recorded(z,'same_control_original_archive_stop_and_counts.json')
    accepted=reader.previous.signed(cfg['previous_received'])
    old=accepted['last_accepted']
    require(accepted['accepted_count']==22 and old['index']==21 and abs(old['theta_deg']-105)<1e-10 and
            accepted['physical_archive']['archive_id']==source['archive_id'] and
            accepted['physical_archive']['archive_sha256']==source['archive_sha256'],
            'Different previously measured 105-degree held state')
    window=source['requested_window']
    require(incoming['requested_window']==window and (window['first_accepted_index'],window['last_index'])==(19,23)
            and counts['archive_id']==source['archive_id'] and counts['archive_sha256']==source['archive_sha256']
            and counts['current_pointer_sha256']==accepted['original_pointer']['sha256']==incoming['pointer_sha256']
            and counts['current_count']==incoming['accepted_count']==22 and 22<=len(nodes)<=24
            and incoming['physical_model']==source['physical_model']==model and model['fixture']=='compliant-sync'
            and model['h_mm']==physical['h_mm']==.4 and model['shell']==639 and model['allowed_shell']==632
            and model['spring_coordinates']==2 and model['contact']==[96,3072,128] and model['source_rule']=='g5t512'
            and physical['gap']=='compliant' and physical['initial_finger_travel_mm']==[0,0],
            'Different accepted 105-degree H040 parent or window')
    for key in ('archive_id','archive_sha256','run_id','source_commit','producer_entry','producer_request',
                'producer_job','source_registration_sha256','allowed_shell','spring_coordinates'):
        require(incoming[key]==source[key],'Different incoming registration field '+key)
    earlier=incoming['previous_nodes']
    require(0<counts['prior_count']==len(earlier)<=22 and all(nodes[k]==v for k,v in earlier.items()),
            'Different actual historical prefix')
    history,_=reader.checked.recorded(z,'source_path_progress.json')
    selected=history['candidates']['21/'+nodes['21']['selected']]
    require('path_objects/'+selected['state']==old['endpoint'] and selected['x_sha256']==old['x'] and
            selected['d_sha256']==old['d'],'Different real 105-degree endpoint')
    return 22,dict(registration=ref,counts=cs,checked_endpoint=old['endpoint'])


def main(a):
    p=reader.previous.signed([str(a.plan),a.plan_sha256])
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    body=inspect.getsource(prior.accept)
    for old,new in [('len(pointer[\'nodes\'])<=25',"len(pointer['nodes'])<=24"),
                    ('range(22,len(pointer','range(21,len(pointer'),
                    ("'actual_110_115_120_response.json'","'actual_H040_soft_sync_105_110_115_response.json'"),
                    ("==(.6,'compliant','free_yaw')","==(.4,'compliant','synchronous')")]:
        require(body.count(old)==1,'Different controlled-window receiver')
        body=body.replace(old,new)
    scope=dict(prior.accept.__globals__,CASES=CASES,prefix=prefix)
    exec(compile(body,str(Path(__file__).resolve())+'::held_H040_window','exec'),scope)
    scope['accept'](a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())
