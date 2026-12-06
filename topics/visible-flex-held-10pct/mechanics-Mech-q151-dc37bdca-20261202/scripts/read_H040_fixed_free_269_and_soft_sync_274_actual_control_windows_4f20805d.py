"""Read the independently measured fixed/free and compliant/synchronous 0.4 mm paths."""
import argparse
from copy import copy
from hashlib import sha256
import inspect
import json
import traceback
from pathlib import Path

import read_H040_fixed_free_actual_269_grip_after_original_100_degree_candidate_4f20805d as fixed
import read_H060_soft_free_two_measured_controls_after_110_degrees_4f20805d as prior

reader=prior.reader
require=prior.require
CASES={'H040_soft_sync':(.4,'compliant','synchronous','compliant-sync',632,2,128,20)}


def prefix(z,cfg,physical,source,model,nodes):
    incoming,ref=reader.checked.recorded(z,'resolved_chronological_registration_from_two_measured_archives.json')
    counts,cs=reader.checked.recorded(z,'same_control_original_archive_stop_and_counts.json')
    window=source['requested_window']
    require(incoming['requested_window']==window and (window['first_accepted_index'],window['last_index'])==(19,23)
            and counts['archive_id']==source['archive_id'] and counts['archive_sha256']==source['archive_sha256']
            and counts['current_pointer_sha256']==window['source_pointer_sha256']==incoming['pointer_sha256']
            and counts['current_count']==incoming['accepted_count']==20 and 20<=len(nodes)<=24
            and incoming['physical_model']==source['physical_model']==model and model['fixture']=='compliant-sync'
            and model['h_mm']==physical['h_mm']==.4 and model['shell']==639 and model['allowed_shell']==632
            and model['spring_coordinates']==2 and model['contact']==[96,3072,128] and model['source_rule']=='g5t512'
            and physical['gap']=='compliant' and physical['initial_finger_travel_mm']==[0,0],
            'Different accepted 95-degree H040 parent or window')
    for key in ('archive_id','archive_sha256','run_id','source_commit','producer_entry','producer_request',
                'producer_job','source_registration_sha256','allowed_shell','spring_coordinates'):
        require(incoming[key]==source[key],'Different incoming registration field '+key)
    earlier=incoming['previous_nodes']
    require(0<counts['prior_count']==len(earlier)<=20 and all(nodes[k]==v for k,v in earlier.items()),
            'Different actual historical prefix')
    return 20,dict(registration=ref,counts=cs,checked_endpoint=window['first_endpoint'])


def soft_window(a):
    body=inspect.getsource(prior.accept)
    for old,new in [('len(pointer[\'nodes\'])<=25',"len(pointer['nodes'])<=24"),
                    ('range(22,len(pointer','range(19,len(pointer'),
                    ("'actual_110_115_120_response.json'","'actual_95_to_115_response.json'"),
                    ("==(.6,'compliant','free_yaw')","==(.4,'compliant','synchronous')")]:
        require(body.count(old)==1,'Different controlled-window receiver')
        body=body.replace(old,new)
    scope=dict(prior.accept.__globals__,CASES=CASES,prefix=prefix)
    exec(compile(body,str(Path(__file__).resolve())+'::held_H040_window','exec'),scope)
    scope['accept'](a)


def main(a):
    p=reader.previous.signed([str(a.plan),a.plan_sha256])
    for module,spec in ((fixed,p['fixed_reader']),(prior,p['window_reader'])):
        require(sha256(Path(module.__file__).read_bytes()).hexdigest()==spec[1],
                'Different original numerical history reader')
    errors={}
    for case,entry,key in (('fixed_free',fixed.run,'H040_fixed_free'),('soft_sync',soft_window,'H040_soft_sync')):
        try:
            child=copy(a)
            path,signature=p[case+'_request']
            reader.previous.signed([path,signature])
            child.plan=reader.previous.BASE/path
            child.plan_sha256=signature
            child.out=a.out/case
            child.grid_dir=a.grid_dir/case
            child.out.mkdir(exist_ok=True,parents=True)
            child.grid_dir.mkdir(exist_ok=True,parents=True)
            entry(child)
            doc=json.loads((child.out/'measured_grip_counts_and_stops.json').read_bytes())[key]
            print('MEASURED_040_GRIP',case,json.dumps(doc,separators=(',',':')),flush=True)
        except Exception as error:
            errors[case]=dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc())
            a.out.mkdir(parents=True,exist_ok=True)
            (a.out/(case+'_read_error.json')).write_text(json.dumps(errors[case],sort_keys=True)+'\n')
    if errors:
        raise RuntimeError('Original held archive reads failed: '+', '.join(errors))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())
