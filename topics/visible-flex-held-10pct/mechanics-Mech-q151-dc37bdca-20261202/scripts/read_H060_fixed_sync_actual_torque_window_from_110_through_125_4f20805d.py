"""Receive the controls actually reached in the fixed-gap 0.6 mm torque window through 125 degrees."""
import argparse
import inspect
from pathlib import Path
from unittest.mock import patch

import read_H040_H060_H080_three_actual_249_grip_histories_4f20805d as old

reader=old.reader
require=old.require
CASES={'H060_fixed_sync':(.6,'fixed','synchronous','H060-fixed-sync',632,0,128,23)}


def request(cfg,jobs):
    physical=reader.previous.signed(cfg['registration'])
    plan=reader.previous.signed(cfg['producer_request'])
    job,=[item for item in jobs if item['name']==cfg['job']]
    args=job['args']
    require(job['script']==Path(cfg['producer'][0]).name and
            reader.source.checksum((reader.previous.BASE/cfg['producer'][0]).read_bytes())==cfg['producer'][1] and
            args[args.index('--plan')+1]=='{task}/'+cfg['producer_request'][0] and
            args[args.index('--plan-sha256')+1]==cfg['producer_request'][1] and
            [plan['physical_registration'],plan['physical_sha256']]==cfg['registration'] and
            plan['fixture']=='H060-fixed-sync' and
            plan['actual_archive']['source_registration_sha256']==cfg['registration'][1],
            'Different fixed-gap synchronous continuation')
    return physical,plan['actual_archive']


def prefix(z,cfg,physical,source,model,nodes):
    incoming,ref=reader.checked.recorded(z,'resolved_chronological_registration_from_two_measured_archives.json')
    counts,cs=reader.checked.recorded(z,'same_control_original_archive_stop_and_counts.json')
    r=incoming['actual_archive']
    window=source['requested_window']
    require(r['requested_window']==window and (window['first_index'],window['last_index'])==(22,25)
            and counts['archive_id']==source['archive_id'] and counts['archive_sha256']==source['archive_sha256']
            and counts['current_pointer_sha256']==window['pointer_sha256']==r['pointer_sha256']
            and counts['current_count']==r['accepted_count']==23 and len(nodes)<=26
            and r['physical_model']==source['physical_model']==model and model['fixture']=='H060-fixed-sync'
            and model['source_rule']=='g5t512' and model['shape_dimension']==639 and model['allowed_shell']==632
            and model['spring_coordinates']==0 and model['pad']==[96,3072,128,1]
            and physical['initial_spring_travel_mm']==[0,0]
            and incoming['parent']['last_accepted_index']==22 and incoming['parent']['physical_model']==model,
            'Different measured 110-degree parent, fixture or limited control interval')
    for name in ('archive_id','archive_sha256','run_id','source_commit','producer_entry','producer_request',
                 'producer_job','source_registration_sha256','allowed_shell','spring_coordinates'):
        require(r[name]==source[name],'Different retained archive field '+name)
    require(0<counts['prior_count']==len(r['previous_nodes'])<=23 and all(nodes[k]==v for k,v in r['previous_nodes'].items()),
            'Different original inherited held nodes')
    history,_=reader.checked.recorded(z,'source_path_progress.json')
    parent=history['candidates']['22/'+nodes['22']['selected']]
    require('path_objects/'+parent['state']==window['endpoint'] and
            parent['x_sha256']==window['x_sha256'] and parent['d_sha256']==window['d_sha256'],
            'Different 110-degree predecessor')
    return 23,dict(registration=ref,counts=cs,checked_endpoint=window['endpoint'])


def accept(a):
    template=inspect.getsource(reader.originals)
    begin="    reg = previous.signed(cfg['registration'])"
    after="    if 'source_path_progress.json' not in z.namelist():"
    case="    if key=='H020_soft_sync':"
    rest='    require(first<=incoming_count<=count,'
    previous="all(nodes.get(k)==r for k,r in resume['previous_nodes'].items())"
    selected="    for i in sorted(selected):"
    require(all(template.count(k)==1 for k in (begin,after,case,rest,previous,selected)),'Changed held history reader')
    template=template[:template.index(begin)]+'    reg,resume=request(cfg,jobs)\n'+template[template.index(after):]
    template=template.replace(previous,"all(nodes.get(k)==r for k,r in resume.get('previous_nodes',{}).items())")
    template=template[:template.index(case)]+'    incoming_count,incoming_reference=prefix(z,cfg,reg,resume,model,nodes)\n'+template[template.index(rest):]
    template=template.replace(selected,'    selected.update(range(first-1,count))\n'+selected)
    env=dict(reader.originals.__globals__,CASES=CASES,request=request,prefix=prefix)
    exec(compile(template,str(Path(__file__).resolve())+'::measured_window','exec'),env)
    def receive(z,cfg,jobs,baseline,folder):
        result=env['originals'](z,cfg,jobs,baseline,folder)
        if not (folder/'chronological_readback.json').exists():return result
        h=reader.checked.recorded
        pointer,_=h(z,'source_path_progress.json')
        require(len(pointer['nodes'])<=26,'Unexpected control outside the interval')
        states=[]
        for i in range(22,len(pointer['nodes'])):
            doc,ref=h(z,'source_step_%03d.json'%i)
            obs=doc['actual']
            states.append(dict(index=i,theta_deg=5*i,step=ref,observation=obs,
                selected_seed=doc.get('selected_seed'),signed_node=pointer['nodes'][str(i)]))
        reader.compact.compact(a.out/'actual_110_115_120_125_response.json',dict(
            original_archive=cfg['archive'],received=states,prior_bound=baseline['cases'][
              next(i for i,v in enumerate(baseline['cases']) if (v['thickness_mm'],v['waist'],v['lower_pole'])==(.6,'fixed','synchronous'))],
            new_equilibria=0,new_source_integrations=0))
        return result
    with patch.object(reader,'CASES',CASES),patch.object(reader,'originals',receive):reader.main(a)


if __name__=='__main__':
    pars=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):pars.add_argument('--'+key,type=Path,required=True)
    pars.add_argument('--plan-sha256',required=True)
    accept(pars.parse_args())
