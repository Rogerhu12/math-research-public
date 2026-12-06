"""Check the original spherical-pad half turn, including the current contact at archived H.8 fields."""
import argparse
from functools import partial
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

BASE = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def signed(spec):
    path = BASE / spec['path']
    data = path.read_bytes() if path.is_file() else b''
    if sha256(data).hexdigest() != spec['sha256']:
        data = subprocess.check_output(['git','-C',str(BASE),'show',spec['commit']+':./'+spec['path']])
    require(sha256(data).hexdigest()==spec['sha256'], 'Different source '+spec['path'])
    return data


def document(spec):
    return json.loads(signed(spec))


def registry(plan):
    for binding in plan['original_sources'].values():
        signed(binding)
    lookup = {}
    for row in plan['centers']:
        coords = np.asarray(row['centers_mm'], dtype='<f8')
        key = sha256(coords.tobytes()).hexdigest()
        require(coords.shape==(2,3) and key==row['float64_le_sha256'], 'Different physical centers')
        gap = float(np.max(abs(coords[0]*[-1,-1,1]-coords[1])))
        require(gap==row['center_swap_error_mm'], 'Different half-turn center calculation')
        lookup[key]=row['h_mm']
    for binding in plan['raw_centers']:
        grids=document(binding)['grids']
        for row in grids.values():
            c=np.asarray(row['centers'],dtype='<f8')
            require(sha256(c.tobytes()).hexdigest()==row['centers_sha256'] in lookup, 'Different sampled centers')
    high=document(plan['high_source'])
    fixed=sha256(np.asarray(high['operator']['rest_centers'],dtype='<f8').tobytes()).hexdigest()
    require(high['operator']['h_mm']==lookup[fixed]==.6, 'Different high-dimensional fixed/free chart')
    cases={}
    for owner in plan['control_owners']:
        record=document(owner['source'])
        model=record.get('actual_archive',record)['physical_model']
        if isinstance(model,dict):
            centers=model['centers']
        else:
            require(model=='e06f47a5ead3c9c23dd7ffb2bee8abc5a63885ae44e4521177cfdc40d8154d1c' and
                    '4131' in owner['case_name'], 'Unexpected history identity')
            centers=fixed
        h=lookup[centers]
        name=owner['case_name']
        require(name.startswith('contact-H%03d-'%round(100*h)), 'Different wall thickness at '+name)
        cases[name]=dict(h_mm=h,centers_sha256=centers,source=owner['source'])
    require(len(cases)==16 and all(sum(v['h_mm']==h for v in cases.values())==4 for h in (.2,.4,.6,.8)),
            'Incomplete registered hands')
    return cases


def actual_contacts(a, inherited, history, shell, experiment, pads, parameters, identity, model, W, frame,
                    low, high, rule, bind, read_physics, advance, correct, guard, event, *, plan):
    from contact_F15_30deg_fine_4f20805d import raw,save
    from contact_source_predict_correct_4f20805d import LoadedControl
    from contact_loaded_tangent_4f20805d import assemble_loaded,signature
    formal=document(plan['fixture']['formal'])
    require(len(formal['accepted'])==len(history.doc['nodes'])==19 and
            history.doc['physical_model']==model==formal['physical_model'] and
            model['fixture']=='H080-compliant-sync' and model['pad']==[96,3072,128.,1.] and
            raw(W)==model['W'] and raw(experiment.constraint_rows)==model['A'] and raw(frame['H0'])==model['H0'] and
            model['reference_weights']==[raw(b.weights) for b in pads.bands] and
            model['centers']==raw(pads.rest_centers) and W.shape==(639,632) and high.name=='g5t512',
            'Different frozen physical chart or source grid')
    import ast
    import inspect
    from textwrap import dedent
    def function_ast(text, name):
        return ast.dump(next(node for node in ast.walk(ast.parse(text)) if
                             isinstance(node,ast.FunctionDef) and node.name==name),include_attributes=False)
    bindings=plan['original_sources']
    require(sha256(Path(inspect.getfile(type(pads))).read_bytes()).hexdigest()==bindings['sphere']['sha256'] and
            sha256(Path(inspect.getfile(LoadedControl)).read_bytes()).hexdigest()==bindings['loaded_control']['sha256'] and
            sha256(Path(inspect.getfile(assemble_loaded)).read_bytes()).hexdigest()==bindings['contact_tangent']['sha256'] and
            function_ast(signed(bindings['measured_pose']).decode(),'pose_branch')==
            function_ast(dedent(inspect.getsource(experiment.pose_branch)),'pose_branch'),
            'Different active contact or pose implementation')
    result=dict(model=identity,source=plan['fixture'],fields=[],new_equilibria=0,new_history_nodes=0,
                new_material_integrations=0)
    for i in plan['fixture']['measured_indices']:
        guard()
        anchor=formal['accepted'][i]
        x,d,row=history.restore(i)
        require(i==row['index']==anchor['index'] and row['theta_deg']==anchor['theta_deg'] and
                row['endpoint']==anchor['endpoint'] and row['source_predecessor']==formal['accepted'][i-1]['endpoint']
                and raw(x)==anchor['x'] and raw(d)==anchor['d'] and row['stationary_on_fine_rule'],
                'Different actual source state or predecessor')
        start=high.traversals
        bind(x)
        require(high.traversals==start and raw(x) in high.values,
                'The original full material gradient is unavailable')
        entry=high.values[raw(x)]
        require(raw(entry[1])==anchor['stored']['shell_gradient_raw'], 'Different original material gradient')

        class SavedRule:
            name=high.name
            def __call__(self, trial):
                require(np.array_equal(trial,x),'Requested another shell field')
                return entry

        observed=[]
        angles=(np.deg2rad(row['theta_deg']),np.deg2rad(row['theta_deg']+180.))
        for theta,travel in zip(angles,(d,d[::-1].copy()),strict=True):
            control=LoadedControl(shell,experiment,pads,W,parameters,theta,identity)
            E,g,ob=control.read(SavedRule(),x,travel)
            h,_,active,meta=assemble_loaded(pads,x,theta,travel,parameters.penalty,W,
                                         spring_stiffness=control.stiffness,guard=guard)
            observed.append((E,g,ob,h,active,meta,control.allowed(ob)))
        E,g,first,H,active,info,ok=observed[0]
        EE,gg,second,HH,mapped,detail,ok2=observed[1]
        require(first['operator_identity']==row['operator_identity'] and ok and high.traversals==start and
                all(np.allclose(first[k],row['actual'][k],atol=2e-8,rtol=2e-7) for k in
                    ('finger_N','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm',
                     'projected_inf','membrane_J','bending_J','total_potential_J')),
                'Different original accepted equilibrium')
        swapped={(1-k[0],*k[1:]) for k in active}
        P=np.r_[np.arange(W.shape[1]),W.shape[1]+1,W.shape[1]]
        differences={}
        for key in ('finger_N','finger_area_mm2','finger_travel_mm'):
            differences[key]=float(np.max(abs(np.asarray(first[key])[::-1]-second[key])))
        for key in ('upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','contact_J','finger_J',
                    'total_potential_J','projected_inf','constraint_residual','upper_pose_min_correlation',
                    'lower_yaw_correlation'):
            differences[key]=float(abs(first[key]-second[key]))
        mismatch=swapped.symmetric_difference(mapped)
        result['fields'].append(dict(index=i,source_endpoint=row['endpoint'],source_parent=row['source_predecessor'],
            original_theta_deg=row['theta_deg'],half_turn_theta_deg=row['theta_deg']+180.,x=raw(x),
            original_d=raw(d),exchanged_d=raw(d[::-1].copy()),original_material_gradient=raw(entry[1]),
            original_operator=first['operator_identity'],mapped_operator=second['operator_identity'],
            original_stationary=ok,mapped_stationary=ok2,original_projected_inf=first['projected_inf'],
            mapped_projected_inf=second['projected_inf'],absolute_differences=differences,
            total_energy_difference_Nmm=float(EE-E),full_gradient_difference_inf=float(np.max(abs(g-gg[P]))),
            contact_and_springs_H_relative=float(np.linalg.norm(H-HH[np.ix_(P,P)])/max(1.,np.linalg.norm(H))),
            active_symmetric_difference=len(mismatch),first_mismatches=[list(k) for k in sorted(mismatch)[:8]],
            before_exchange=info,expected_exchanged_active_sha256=signature(swapped),after_exchange=detail))
        save(a.out/'actual_half_turn_contact_replay.json',result)
    return 0


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--audit',type=Path,required=True)
    parser.add_argument('--audit-sha256',required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--cache',type=Path)
    parser.add_argument('--grid-dir',type=Path)
    parser.add_argument('--sources-only',action='store_true')
    parser.add_argument('--minutes',type=float,default=60.)
    opt=parser.parse_args()
    data=opt.audit.read_bytes()
    require(sha256(data).hexdigest()==opt.audit_sha256,'Different audit registration')
    plan=json.loads(data)
    owners=registry(plan)
    opt.out.mkdir(exist_ok=True,parents=True)
    report=dict(owners=owners,centers=plan['centers'],new_history_nodes=0)
    (opt.out/'held_half_turn_registered_sources.json').write_text(json.dumps(report,indent=2)+'\n')
    if opt.sources_only:
        return 0
    require(opt.cache is not None and opt.grid_dir is not None,'The physical reader needs its input cache and grid directory')
    import contact_H080_soft_sync_actual70_to90_step2p5_4f20805d as source
    original=document(plan['fixture']['original_job'])
    args=original['args']
    a=SimpleNamespace(cache=opt.cache,grid_dir=opt.grid_dir,out=opt.out,through_index=144,kernel_cache_mib=-1.,
                      tile_rings=4,minutes=opt.minutes,segment_resume=None,segment_resume_sha256=None)
    for key in ('registration','resume','segment'):
        spec=plan['fixture'][key]
        require(args[args.index('--'+key)+1]=='{task}/'+spec['path'] and
                args[args.index('--'+key+'-sha256')+1]==spec['sha256'],'Different source path')
        signed(spec)
        setattr(a,key,BASE/spec['path'])
        setattr(a,key+'_sha256',spec['sha256'])
    with patch.object(source,'segment',partial(actual_contacts,plan=plan)):
        return source.run(a)


if __name__=='__main__':
    raise SystemExit(main())
