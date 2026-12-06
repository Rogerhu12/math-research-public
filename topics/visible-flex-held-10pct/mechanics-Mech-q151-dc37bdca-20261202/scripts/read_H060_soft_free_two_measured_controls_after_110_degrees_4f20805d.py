"""Receive the controls actually reached in the 0.6 mm 110-to-120 degree interval."""
import argparse
import inspect
from pathlib import Path
from unittest.mock import patch

import read_H040_H060_H080_three_actual_249_grip_histories_4f20805d as old

reader=old.reader
require=old.require
CASES={'H060_soft_free':(.6,'compliant','free_yaw','H060-compliant-free',633,2,128,23)}


def prefix(z,cfg,physical,source,model,nodes):
    incoming,ref=reader.checked.recorded(z,'resolved_chronological_registration_from_two_measured_archives.json')
    counts,cs=reader.checked.recorded(z,'same_control_original_archive_stop_and_counts.json')
    r=incoming['actual_archive']
    window=source['requested_window']
    require(r['requested_window']==window and (window['first_accepted_index'],window['last_index'])==(22,24)
            and counts['archive_id']==source['archive_id'] and counts['archive_sha256']==source['archive_sha256']
            and counts['current_pointer_sha256']==window['source_pointer_sha256']==r['pointer_sha256']
            and counts['current_count']==r['accepted_count']==23 and len(nodes)<=25
            and r['physical_model']==source['physical_model']==model and model['fixture']=='H060-compliant-free'
            and model['source_rule']=='g5t512' and model['shape_dimension']==639 and model['allowed_shell']==633
            and model['spring_coordinates']==2 and model['pad']==[96,3072,128,1]
            and physical['initial_spring_travel_mm']==[0,0]
            and incoming['parent']['last_accepted_index']==22 and incoming['parent']['physical_model']==model,
            'Different measured 110-degree parent, fixture or limited control interval')
    for name in ('archive_id','archive_sha256','run_id','source_commit','producer_entry','producer_request',
                 'producer_job','source_registration_sha256','allowed_shell','spring_coordinates'):
        require(r[name]==source[name],'Different retained archive field '+name)
    require(0<counts['prior_count']==len(r['previous_nodes'])<=23 and all(nodes[k]==v for k,v in r['previous_nodes'].items()),
            'Different original inherited held nodes')
    return 23,dict(registration=ref,counts=cs,checked_endpoint=window['first_endpoint'])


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
    env=dict(reader.originals.__globals__,CASES=CASES,request=old.request,prefix=prefix)
    exec(compile(template,str(Path(__file__).resolve())+'::measured_window','exec'),env)
    def receive(z,cfg,jobs,baseline,folder):
        result=env['originals'](z,cfg,jobs,baseline,folder)
        if not (folder/'chronological_readback.json').exists():return result
        h=reader.checked.recorded
        pointer,_=h(z,'source_path_progress.json')
        require(len(pointer['nodes'])<=25,'Unexpected control outside the interval')
        states=[]
        for i in range(22,len(pointer['nodes'])):
            doc,ref=h(z,'source_step_%03d.json'%i)
            obs=doc['actual']
            states.append(dict(index=i,theta_deg=5*i,step=ref,observation=obs,
                selected_seed=doc.get('selected_seed'),signed_node=pointer['nodes'][str(i)]))
        reader.compact.compact(a.out/'actual_110_115_120_response.json',dict(
            original_archive=cfg['archive'],received=states,prior_bound=baseline['cases'][
              next(i for i,v in enumerate(baseline['cases']) if (v['thickness_mm'],v['waist'],v['lower_pole'])==(.6,'compliant','free_yaw'))],
            new_equilibria=0,new_source_integrations=0))
        return result
    with patch.object(reader,'CASES',CASES),patch.object(reader,'originals',receive):reader.main(a)


if __name__=='__main__':
    pars=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):pars.add_argument('--'+key,type=Path,required=True)
    pars.add_argument('--plan-sha256',required=True)
    accept(pars.parse_args())
