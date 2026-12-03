"""Add the true A-history and independently seeded low-well phase fields to an existing H060 material sweep."""
import json
from pathlib import Path
import numpy as np

import amplitude_H060_return_phase_material_pairs_4f20805d as pairs

active=pairs.active
radial=active.radial
require=active.require


def source(a,plan,model,tmp):
    require(plan['h_mm']==model.h==.6 and plan['physical_dimension']==model.size==2985 and
            plan['native_ring_q']==model.grid.q[model.rings].tolist() and model.M==plan['M']==5 and
            model.K==57 and plan['grid']==[48,128] and np.array_equal(model.angles,np.arange(15.,180.,15.)),
            'Different true phase material, original control ring or displacement space')
    states={}
    for group in plan['groups']:
        run,att,case,_,_=group['producer'].split('/')
        mf=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
        require(radial.sha(mf)==group['receipt_sha256'],'Changed actual path or anchor manifest')
        official=json.loads(mf.read_bytes())
        names=[n for r in group['fields'] for n in (r['document'],r['field']['member'])]
        root,p=active.spectrum.fetch_members(a,group['producer'],names,tmp)
        for row in group['fields']:
            key=row['id'];f=row['field'];n=row['document']
            require(p['members'][n]==row['document_sha256'] and p['members'][f['member']]==f['npz_sha256'] and
                    official['outputs'][f['member']]['npy_raw_payload_sha256']['x.npy']==f['x_sha256'] and key not in states,
                    'Different registered path member')
            d=json.loads((root/n).read_bytes())
            old=group['case']=='independent_well'
            if old:
                good=d['two_complete_space_gradient_gates']
                contract=d['source_local_contract']
            else:
                good=d['L2_source_qualified']
                contract=d['node_contract']
                require(d['degree']==row['degree'] and d['h_mm']==.6 and d['target_mm'] is None and
                        d['material_ring_q']==plan['native_ring_q'] and d['L2_dimension']==model.size,'Different physical control')
            require(good and d['field']==f,'Incorrect solved source field')
            x=active.nested.checked_x(root/f['member'],f['x_sha256'],contract)
            C,S=model.projected_equator(np.deg2rad(row['degree']))
            obs=C+S@x
            require(max(abs(model.gauge@x))<1e-8 and abs(obs[0]-d['G5']['C_mm'])<1e-8 and abs(obs[1])<1e-8 and
                    all(s['stationarity_pass'] and s['constraint_pose_pass'] and s['projected_inf']<=2e-5 and
                        s['old_L1_reference_projected_inf']<=2e-5 for s in (d['G3'],d['G5'])),
                    'Registered phase state no longer has the recorded physical frame or control')
            states[key]=dict(x=x,field=f,G3=d['G3'],G5=d['G5'],origin=group['producer'],doc_sha256=row['document_sha256'],
                             parent=None if old else d['actual_previous_parent']['x_sha256'])
    require(set(states)=={'A15','A20','A25','A30','L20','L25','L30'} and
            all(states['A'+str(k)]['parent']==states['A'+str(k-5)]['field']['x_sha256'] for k in (20,25,30)) and
            all(states['L'+str(k)]['parent']==states['L'+str(k+5)]['field']['x_sha256'] for k in (20,25)),
            'The two signed histories do not have the recorded directions or adjacent original parents')
    groups={}
    for k in (20,25,30):
        me,other,prev=(states[v] for v in ('A'+str(k),'L'+str(k),'A'+str(k-5)))
        groups['A_from_well_'+str(k)]=dict(x=me['x'],opposite=other['x'],previous=prev['x'],
            existing_fine=dict(observation=me['G5'],same_field_source_already_solved=True))
    return states,groups


def report(a,plan,states,material,plan_hash):
    keys=('C_mm','total_J','membrane_J','bending_J','torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')
    checks={}
    for i in (20,25,30):
        u,v,prev=(states[tag] for tag in ('A'+str(i),'L'+str(i),'A'+str(i-5)))
        rec=material['A_from_well_'+str(i)]
        same=rec['shapes']['versus_outgoing'];step=rec['shapes']['versus_incoming']
        width=step['registered_RMS_mm']
        frac=same['registered_RMS_mm']/width if width>0 else None
        physical={}
        for rule in ('G3','G5'):
            select={}
            for k in keys:
                x,y=u[rule][k],v[rule][k]
                diff=abs(x-y)
                select[k]=dict(from_A=x,from_low_well=y,absolute_difference=diff,
                               relative_to_abs_from_A=diff/abs(x) if x else None)
            physical[rule]=select
        scalar_ok=all(q['relative_to_abs_from_A'] is not None and q['relative_to_abs_from_A']<=plan['arithmetic_gate']
                      for d in physical.values() for q in d.values())
        meet=bool(rec['original_fine_reused'] and frac is not None and frac<=.02 and scalar_ok)
        checks[str(i)]=dict(from_A_field=u['field'],independent_low_field=v['field'],incoming_A_field=prev['field'],
            from_A_result_sha256=u['doc_sha256'],other_result_sha256=v['doc_sha256'],
            available_source_values=physical,same_angle_G5=same,incoming_step_G5=step,registered_gap_over_true_step=frac,
            same_signed_coefficients=u['field']['x_sha256']==v['field']['x_sha256'],sampled_engineering_meeting=meet)
    result=dict(signed_plan_sha256=plan_hash,actual_source_points=checks,real_material_G5_blocks=556,
                all_three_sampled_meetings=all(r['sampled_engineering_meeting'] for r in checks.values()),
                new_equilibria=0,new_gradients_or_potentials=0,whole_continuous_branch_uniqueness_claimed=False)
    radial.save(a.out/'outgoing_A_and_low_branch_actual_shape_meetings.json',result)
    return result
