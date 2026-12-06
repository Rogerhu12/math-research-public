"""Evaluate the final 50-degree source on positive shoulder subdomains in its original 1869-direction frame."""
from copy import copy
from io import BytesIO
import json
from pathlib import Path
from types import FunctionType,SimpleNamespace
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import contact_H080_fixed_free50_1869_directions_at_the_measured_512_and_1024_sources_4f20805d as producer
import contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d as physical

BASE,check,digest,raw=physical.BASE,physical.check,physical.digest,physical.raw


def measured(a,p):
    report=physical.signed(p['reported_source'])
    terminal=physical.signed(p['reported_terminal'])
    previous=physical.signed(p['previous_space'])
    first=physical.signed(p['first_windows'])
    check(report['stage']=='angular source and face comparisons received' and report['material_field_moved'] and
          report['initial_1024_allowed'] is False and report['current_512_allowed'] is False and
          terminal['stage']=='real source field' and terminal['full_allowed']==1869 and
          terminal['endpoint_sha256']==report['endpoint']==p['endpoint'] and terminal['operator']==report['operator']==p['operator']
          and terminal['final']==report['corrected'] and previous['endpoint']==report['parent']
          and previous['allowed_dimensions']==[1866,1869] and previous['physical_dimensions']==[1872,1875]
          and previous['source']=='g5t512' and previous['original_face']['grid']==report['faces']['512']['grid']==[48,512]
          and previous['current_face']['envelope']==report['initial_faces']['512']['envelope'],
          'Different completed 512/1024 fields or original 1866 peak')
    check(first['allowed_dimensions']==[1857,1863] and first['face_grid']==[48,512] and
          first['index']==10 and first['theta_deg']==50 and first['source_rule']=='g5t512',
          'Different source of the original opposite-shoulder directions')
    archive=a.grid_dir/'completed_512_and_1024.zip'
    physical.download(p['actual_archive'],archive)
    with ZipFile(archive) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate material member')
        for key,name in [('reported_source','actual_H080_fixed_free50_1869_source_and_faces.json'),
                         ('reported_terminal','peak_field/terminal.json')]:
            physical.extract(z,None,name,p[key][1])
        path='peak_field/'+terminal['endpoint']
        b=physical.extract(z,None,path,p['endpoint'])
        with np.load(BytesIO(b),allow_pickle=False) as f:
            x,d=f['x'].copy(),f['d'].copy();m=json.loads(f['metadata'].item())
        row=terminal['final'];contract=m['model_contract']
        check((raw(x),raw(d))==(row['x_sha256'],row['d_sha256'])==(p['x'],p['d']) and
              x.shape==(1875,) and d.shape==(2,) and np.all(d==0) and m['observed']==row and
              contract['source']=='g5t1024' and contract['original_endpoint']==report['parent'] and
              contract['rule_plan']==p['physical_plan'][1],'Different completed 1024 physical field')
        force={}
        for name,sp in terminal['gradient_arrays'].items():
            b=physical.extract(z,None,'peak_field/'+sp['path'],sp['npz_sha256'])
            with np.load(BytesIO(b),allow_pickle=False) as f:g=f['values'].copy()
            check(list(g.shape)==sp['shape'] and raw(g)==sp['raw_sha256'] and np.isfinite(g).all(),
                  'Different stored '+name)
            force[name]=g
        check({k:v.shape for k,v in force.items()}==dict(shell_gradient=(1875,),contact_gradient=(1875,),
              contact_travel_gradient=(2,),fixed_gap_travel=(2,),projected_total=(1869,)),'Different physical reaction dimensions')
    return report,terminal,previous,first,contract['material'],x,d,force


def run(a):
    p=physical.signed([str(a.plan),a.plan_sha256])
    check(digest(Path(producer.__file__))==p['producer'][1] and digest(Path(physical.__file__))==p['positive_worker'][1] and
          digest(Path(physical.panels.__file__))==p['positive_kernel'][1],'Different measured 50-degree operator or integration implementation')
    physical.signed(p['physical_plan'])
    for folder in (a.out,a.grid_dir):folder.mkdir(exist_ok=True,parents=True)
    report,t,previous,first,original_contract,x,d,force=measured(a,p)
    class Complete(Exception):pass
    def evaluate(ctrl,make,origin,contract,guard):
        check(origin==t['origin'] and origin['control']['index']==10 and origin['control']['theta_deg']==50 and
              contract==original_contract and ctrl.operator_identity==p['operator'] and ctrl.W.shape==(1875,1869)
              and raw(ctrl.W)==contract['W'] and raw(ctrl.A)==contract['A'] and raw(ctrl.shell._reference)==contract['H0']
              and not ctrl.soft and t['final']['source_rule']=='g5t1024','Different free-yaw field, original gauge or fixed pads')
        high=make(5,1024,32,0.)
        try:
            sites=high.stream.foot.patches
            check(high.name=='g5t1024' and len(sites)==4 and sites[2:]==[previous['sites']['wide'],previous['sites']['new_window']] and
                  [s['u0'] for s in sites[:2]]==first['window_sites']['window_centers'] and
                  all(s['source_peak']['chart']=='shoulder' and s['source_peak']['side']==-1 for s in sites[:2]) and
                  all(s['radius_to_equivalent_active_disk']==2.5 for s in sites[:2]) and
                  np.isclose(sites[2]['radius_mm'],sites[0]['radius_mm']/2,rtol=1e-12,atol=0.) and
                  np.isclose(sites[3]['radius_mm'],sites[2]['radius_mm']/2,rtol=1e-12,atol=0.),'Different wide, half or quarter-radius material supports')
            high.bind_signed(x,1000*t['final']['shell_J'],force['shell_gradient'],{k:t['final'][k] for k in producer.old.prior.owner.PARTS})
            _,proj,row=ctrl.read(high,x,d)
            check(ctrl.allowed(row) and row['x_sha256']==p['x'] and np.allclose(proj,force['projected_total'],rtol=2e-7,atol=2e-8)
                  and np.allclose(row['finger_N'],t['final']['finger_N'],rtol=2e-10,atol=2e-11),
                  'Different measured 1024 reaction or projected force')
        finally:high.stream.close()
        result=physical.after(a,dict(p,sites=sites),ctrl,make,x,d,row,force['shell_gradient'],origin,contract,guard,{})
        rec=dict(previous_space=previous['original_face'],previous_space_x=previous['parent']['x'],
                 previous_space_operator=previous['parent']['operator'],previous_space_rule='g5t512',
                 original_same_rule_space_change=previous['comparison']['middle_max_abs_strain'],
                 stationary_512_to_1024_change=report['faces']['stationary_fields_common_grid']['middle_max_abs_strain'],
                 original_1024_field=report['endpoint'],positive_field_x=result['endpoint_x'],
                 positive_stationarity=result['positive_source_stationarity'])
        if 'faces' in result:
            base=previous['original_face']['envelope'];narrow=result['faces']['48x512']['envelope']
            from contact_H040_strain_peak_material_windows_4f20805d import compare
            rec['same_face_grid']=[48,512]
            rec['measured_expanded_field_minus_stored_1866']={k:compare(base[k],narrow[k]) for k in
                ('middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain')}
            rec['comparison_scope']='The 1866-direction field was measured with uniform G5/512. The 1869-direction field uses the recorded positive material rule.'
        physical.save(a.out/'actual_1866_and_1869_face_peak_and_source_comparisons.json',rec)
        raise Complete()
    original_checks=producer.source_checks
    def source_checks():
        angular,corrector,faces,body=original_checks()
        anchor='    FunctionType(restore.__code__,dict(restore.__globals__,HERE=HERE))(a,p)'
        check(body.count(anchor)==1,'Different measured 1024 source entry')
        body=body.replace(anchor,'    evaluate_positive(ctrl,build,origin,contract,guard)\n'+anchor)
        function=angular.run
        loaded=FunctionType(function.__code__,dict(function.__globals__,evaluate_positive=evaluate),function.__name__,
                            function.__defaults__,function.__closure__)
        return SimpleNamespace(run=loaded),corrector,faces,body
    parent=copy(a);parent.out=a.grid_dir/'measured_1024_replay';parent.grid_dir=a.grid_dir/'original_frame'
    parent.plan=BASE/p['physical_plan'][0];parent.plan_sha256=p['physical_plan'][1]
    parent.resume=parent.resume_sha256=None;parent.kernel_cache_mib=0.
    try:
        with patch.object(producer,'source_checks',source_checks):producer.run(parent)
    except Complete:return 0
    raise ValueError('The retained 1869-direction shell was not reached')

if __name__=='__main__':
    import argparse
    import traceback
    parser=argparse.ArgumentParser(description=__doc__)
    for n in ('plan','out','grid-dir','cache'):parser.add_argument('--'+n,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--minutes',type=float,default=268.)
    parser.add_argument('--tile-rings',type=int,default=4);parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        physical.save(a.out/'stop_1869_positive_shoulder_sources.json',dict(type=type(exc).__name__,error=str(exc),
            trace=traceback.format_exc()[-4500:]))
        raise
