"""Recover the actual signed 64-ring K65/G5 center tangent and wall sensitivity for its two physical sides."""
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.linalg import cho_factor, cho_solve, eigvalsh

import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as radial
import fold_source_center_4f20805d as fold
import fold_source_checkpoint_4f20805d as cp
from fold_source_K33_from_G5_4f20805d import portable

require=fold.require


def restore(a,request,tmp):
    parent=request['parent']
    run,attempt,case,_,_=parent['producer'].split('/')
    official=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    require(radial.sha(official)==parent['receipt_sha256'],'Original source-fold run manifest differs')
    manifest=json.loads(official.read_bytes())
    prefix='G5/'
    state_name=prefix+'states/'+parent['npz_sha256']+'.npz'
    require(state_name==parent['state_member'] and manifest['outputs'][state_name]['npy_raw_payload_sha256']['x.npy']==parent['x_sha256'],
            'Different true K65 coefficient member')
    names=[prefix+'progress.json',state_name,'rule_pair.json',prefix+'states/blocks/full_section/index.json']
    names.extend(n for n in manifest['outputs'] if n.startswith(prefix+'states/blocks/full_section/') and n.endswith('.npz'))
    folder,proof=spectrum.fetch_members(a,parent['producer'],names,tmp)
    require(proof['receipt_sha256']==parent['receipt_sha256'] and
            proof['members'][prefix+'progress.json']==parent['document_sha256'] and
            proof['members']['rule_pair.json']==parent['rule_pair_sha256'] and
            proof['members'][state_name]==parent['npz_sha256'],'Original saved field identity differs')
    path=folder/state_name
    x,m,e=cp.load_state(path,parent['npz_sha256'],fold.SCHEMA,a.plan_sha)
    progress=json.loads((folder/(prefix+'progress.json')).read_bytes())
    pair=json.loads((folder/'rule_pair.json').read_bytes())
    require(pair['critical_thickness_spatial_adjacent_2pct'] and pair['source_rule_center_qualified'] and
            pair['centers']['G5']['checkpoint_file']==state_name and pair['centers']['G5']['x_sha256']==m['x_sha256'],
            'Parent center has not passed the actual adjacent thickness and radial source tests')
    require(progress['checkpoint_sha256']==parent['npz_sha256'] and prefix+progress['checkpoint_file']==state_name
            and progress['x_sha256']==m['x_sha256']==parent['x_sha256'] and
            m['K']==parent['K']==65 and m['order']==5 and m['mode']=='fold' and m['angle_deg']==90 and
            m['h_mm']==parent['h_mm'] and m['C_mm']==parent['C_mm'],'Saved center or progress pointer differs')
    fold.trusted_parent(m)
    index=folder/(prefix+'states/blocks/full_section/index.json')
    record=json.loads(index.read_bytes())
    coverage=m['source_block_coverage']['full_section']
    require(record['phase']=='full_section' and record['completed']==record['total']==556 and
            record['contract_sha256']==coverage['contract_sha256'] and
            radial.sha(index)==coverage['index_sha256'] and coverage['completed_blocks']==556,
            'Full source tangent is incomplete or belongs to a different final field')
    dim=len(x)
    shapes={'H':(dim,dim),'force':(dim,),'force_bend':(dim,),'totals':(4,),
            'strain':(3,),'probe_fd':(dim,2)}
    require(set(record['members'])==set(shapes),'Saved full-section arrays differ')
    arrays={}
    for key,shape in shapes.items():
        flat=np.zeros(int(np.prod(shape)),dtype=np.float64)
        cursor=0
        for part in record['members'][key]:
            name=part['file']
            require(name==part['sha256']+'.npz' and Path(name).name==name and
                    part['start']==cursor and cursor<part['stop']<=flat.size,'Invalid saved shard layout')
            shard=index.parent/name
            require(radial.sha(shard)==part['sha256'],'Saved source tangent shard digest differs')
            with np.load(shard,allow_pickle=False) as f:
                values=f['values']
                require(values.shape==(part['stop']-cursor,) and values.dtype==flat.dtype and
                        np.isfinite(values).all(),'Invalid tangent shard payload')
                flat[cursor:part['stop']]=values
            cursor=part['stop']
        require(cursor==len(flat),'Incomplete saved physical tangent')
        arrays[key]=flat.reshape(shape)
    saved=(path,x,m,e,proof)
    a.from_state,a.from_sha=portable(a,a.fold_plan,saved,'K65_G5',True)
    model,q,off,rows,lift,D,recovered,h,C,meta=fold.prepare(a,a.fold_plan)
    require(radial.digest(recovered)==m['x_sha256'],'Physical coefficient array changed')
    fold.wall(model,h)
    rawH=arrays['H']
    skew=float(np.linalg.norm(rawH-rawH.T)/max(1.,np.linalg.norm(rawH)))
    require(skew<1e-7,'Recovered full Hessian is not symmetric')
    H=(rawH+rawH.T)/2
    g,gb=arrays['force'],arrays['force_bend']
    reduced=D.T@H@D
    reduced=(reduced+reduced.T)/2
    values=eigvalsh(reduced)
    require(values[0]>1e-7,'Stored fixed-amplitude section is not positive')
    factor=cho_factor(reduced,lower=True)
    direction=lift[:,0]-D@cho_solve(factor,D.T@H@lift[:,0])
    gh=(g+2*gb)/h
    wall_direction=-D@cho_solve(factor,D.T@gh)
    calc=dict(energy_J=float(arrays['totals'][0]/1000),
        membrane_J=float((arrays['totals'][0]-arrays['totals'][1])/1000),
        bending_J=float(arrays['totals'][1]/1000),mid_abs=float(arrays['strain'][0]),
        exterior_abs=float(arrays['strain'][1]),interior_abs=float(arrays['strain'][2]),
        projected_inf=float(np.max(abs(D.T@g))),force_N=float(lift[:,0]@g),
        relaxed_radial_force_N=float(direction@g),k_N_per_mm=float(direction@H@direction),
        dr_dh_N_per_mm=float(direction@gh),fixed_section_lambda_min=float(values[0]),
        fixed_section_lambda_max=float(values[-1]))
    comparisons={}
    old=m['latest_observation']
    for key,value in calc.items():
        limit=1e-9 if key in ('projected_inf','force_N','relaxed_radial_force_N','k_N_per_mm') else 1e-7*max(abs(old[key]),1e-12)
        error=abs(value-old[key])
        require(np.isfinite(value) and error<=limit,'Recovered source observable changed: '+key)
        comparisons[key]=dict(value=value,stored=old[key],absolute_difference=error,allowed_replay_difference=limit)
    control=rows@direction
    require(np.max(abs(control-[1.,0.]))<=1e-8 and np.max(abs(model.gauge@direction))<=1e-8 and
            np.max(abs(D.T@H@direction))<=1e-8,'Recovered radial tangent violates its physical section')
    wall_control=rows@wall_direction
    test_dh=.01*h
    require(test_dh*np.max(abs(wall_control))<=1e-8 and test_dh*np.max(abs(model.gauge@wall_direction))<=1e-8,
            'Saved wall predictor left the original fixed material section')
    return model,off,rows,lift,x,direction,wall_direction,m,dict(
        parent=parent,source_proof=proof,complete_blocks=556,physical_dimension=dim,
        reduced_dimension=D.shape[1],matrix_sha256=radial.digest(arrays['H']),
        radial_direction_sha256=radial.digest(direction),wall_direction_sha256=radial.digest(wall_direction),
        full_H_reassembled=False,new_equilibrium=False,replayed_observables=comparisons,
        original_reference_K=65,original_reference_h_mm=a.fold_plan['seed_h_mm'],
        radial_tangent_C_S=control.tolist(),
        fixed_section_tangent_residual=float(np.max(abs(D.T@H@direction))));
