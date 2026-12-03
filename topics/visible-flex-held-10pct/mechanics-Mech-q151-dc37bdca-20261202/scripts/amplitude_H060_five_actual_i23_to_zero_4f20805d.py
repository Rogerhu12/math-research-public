"""Follow each signed last nonzero-amplitude field to its true zero section and compare with the accepted common field."""
import argparse
import gc
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace

import numpy as np
import amplitude_H060_actual_phase_release_from_135_4f20805d as release
import amplitude_H060_fixed_zero_meeting_fields_4f20805d as fields

active=fields.active
radial=active.radial
require=active.require
source=fields.meeting


def restore(a,sig,tmp):
    if not a.resume:
        return
    run,attempt,case,_,_=a.resume.split('/')
    f=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    mf=json.loads(f.read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Wrong zero-connection producer')
    names=[n for n in mf['outputs'] if n in ('source.json','five_zero_connections.json') or n.startswith(('points/','G5/'))]
    folder,proof=active.spectrum.fetch_members(a,a.resume,names,tmp)
    require(json.loads((folder/'source.json').read_bytes())['contract']==sig,'Different input fields or zero section')
    for n in names:
        dest=a.out/n
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(folder/n,dest)
    radial.save(a.out/'restoration.json',dict(receipt_sha256=proof['receipt_sha256'],members=len(names)))


def common_at(model,solv,old,theta,x,g,doc):
    row=dict(degree=theta,target_mm=0.)
    fine,ok=active.observed(model,solv,old,row,x,g,doc['G5'])
    co=dict(doc['G3'])
    ang=np.deg2rad(2.*theta)
    c,s=np.cos(ang),np.sin(ang)
    fc,fs=co['canonical_two_reactions_N']
    off,A=model.projected_equator(np.deg2rad(theta))
    C,S=off+A@x
    co.update(C_mm=float(C),S_mm=float(S),C_reaction_N=float(c*fc+s*fs),
        S_constraint_reaction_N=float(-s*fc+c*fs),maximum_surface_abs=max(co['quadrature_exterior_abs'],co['quadrature_interior_abs']))
    co['torque_Nm']=2.*(C*co['S_constraint_reaction_N']-S*co['C_reaction_N'])/1000.
    bound=float(co['projected_l2'])*1.0001
    require(ok and bound<=radial.GATE and max(abs(C),abs(S))<=1e-8 and co['constraint_pose_pass'],
            'The signed common fixed-section field is not stationary in rotated controls')
    for k in ('projected_inf','old_L1_reference_projected_inf','old_L1_affine_lift_reactions_N'):
        co.pop(k,None)
    co.update(rotated_full_and_retained_inf_bound=bound,raw_G3_vector_archived=False)
    return co,fine


def compare(row,common):
    keys=('total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs',
          'quadrature_interior_abs','C_reaction_N','S_constraint_reaction_N','torque_Nm')
    def difference(a,b):
        delta=float(abs(a-b))
        return dict(new=float(a),accepted_common=float(b),absolute_difference=delta,
                    relative_to_abs_common=None if b==0 else delta/abs(b))
    data={k:difference(row[k],common[k]) for k in keys}
    f=np.asarray(row['canonical_two_reactions_N'])
    old=np.asarray(common['canonical_two_reactions_N'])
    rn=float(np.linalg.norm(old))
    fn=float(np.linalg.norm(f-old))
    data['vector_reaction']=dict(absolute_N=fn,relative_to_common_norm=None if rn==0 else fn/rn)
    selected=keys[:6]
    matched=all(data[k]['relative_to_abs_common'] is not None and data[k]['relative_to_abs_common']<=.02 for k in selected)
    return data,bool(matched and rn>0 and fn<=.02*rn)


def run(a,p,tmp):
    params=active.geo.load_signed(a.base,p['basis_plan'],p['basis_plan_sha256'])
    _,low,model,_=active.geo.hierarchy(a,params)
    require(model.size==2985 and model.grid.q[model.rings].tolist()==params['ring_q'],'Wrong L2 material ring')
    all_ends=source.source(a,p,tmp,model)
    zero,g0,doc=fields.common(a,params,tmp)
    require(p['relative_to_magnitude_of_incoming_registered_step']==.02,'Changed practical path-connection threshold')
    specs=p['meetings'][0]['ends']
    require([v['degree'] for v in specs]==[0,30,45,60,90] and all(
        abs(v['C_mm']-model.natural_C/24)<=1e-8 for v in specs),'Wrong last nonzero endpoint')
    r3,r5=[radial.RadialRule(model._geom,*r) for r in radial.RULES]
    q3=radial.SplitQuadrature(model,r3,not a.stream)
    H,proof=source.saved_metric(a,p,model,q3,tmp)
    model._reference=H
    low._reference=H[np.ix_(model.parent_indices,model.parent_indices)].copy()
    options=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    solver,old=radial.PathSolver(model,options),radial.PathSolver(low,options)
    q=active.RecordedRule(q3,model)
    a.current_G3_layout=active.nested.signature(dict(rule=r3.meta,layout=active.sweep.bank.layout(model)))
    sig=active.nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),helpers={
        m.__name__:radial.sha(Path(m.__file__)) for m in (fields,source,release,active.corrector)},
        common=doc['field'],metric=proof['source_matrix_sha256']))
    restore(a,sig,tmp)
    radial.save(a.out/'source.json',dict(contract=sig,source_metric=proof,common=doc['field'],
        zero_G3_fields='original two canonical multipliers and fixed-section residual norm; original raw G3 vector was not archived',
        zero_G5_gradient_sha256=radial.digest(g0),new_common_zero_equilibrium_solves=0,
        zero_target_equations='same two material harmonics, canonical angle zero for the shared numerical section'))
    # Both harmonic rows span the same fixed-zero tangent for every azimuth.
    canonical=dict(degree=0.,target_mm=0.)
    zero_sha=radial.digest(zero)
    native=None
    states={}
    seeds={}
    zero_native=model.jets(zero)[0]
    common_data={}
    for s in specs:
        theta=s['degree']
        original=s['field']
        common_data[theta]=common_at(model,solver,old,theta,zero,g0,doc)
        x23=all_ends[s['label']]['x']
        y=active.corrector.seed(model,solver,canonical,x23)
        seed=radial.digest(y)
        node=active.nested.signature(dict(source=sig,angle=theta,previous=original['x_sha256']))
        folder=a.out/'points'/('a'+str(theta))
        folder.mkdir(parents=True,exist_ok=True)
        row=dict(degree=theta,target_mm=0.)
        item=dict(theta=theta,x23=x23,projected_seed_sha256=seed,previous=original,folder=folder,node=node,
            predictor_native_shape=source.shape(zero_native,model.jets(y)[0],model.s.weights),
            actual_i23_native_shape=source.shape(zero_native,model.jets(x23)[0],model.s.weights))
        if seed==zero_sha and not (folder/'progress.json').exists():
            item.update(x=zero,field=doc['field'],coarse=common_data[theta][0],g3_ok=True,
                        storage_contract=doc['field']['contract'],storage_producer=params['zero']['producer'],
                        original_G3_status='signed common field reused',source_G3_steps=0,method='actual predictor equals accepted field')
        else:
            if seed in seeds and not (folder/'progress.json').exists():
                other=seeds[seed]
                x,r,g=other['x'],other['rec'],other['g']
                method='identical projected physical seed on the same canonical section'
            else:
                if native is None:
                    from koiter_block_tangent_kernel_4f20805d import cartesian_tangent
                    native=cartesian_tangent(model,np.zeros(model.size))
                    native=(native+native.T)/2
                rec=dict(contract=node,original=original,actual_previous_parent=original,history=[],
                         predictor_sha256=seed,actual_history_angle_deg=theta)
                x,r=active.corrector.correct(a,folder,rec,y,canonical,solver,old,q,native,None)
                ptr=release.record_force(a,q,x,r,folder,None)
                with np.load(a.out/ptr['member'],allow_pickle=False) as z:
                    g=z['g'].copy()
                require(radial.digest(g)==ptr['g_payload_sha256'],'Wrong retained candidate G3 gradient')
                seeds[seed]=dict(x=x,rec=r,g=g)
                method='continued from actual i23'
            coarse,ok=active.observed(model,solver,old,row,x,g,r['G3'])
            item.update(x=x,field=r['field'],coarse=coarse,g3_ok=bool(r['G3_valid'] and ok),method=method,
                        original_G3_status=r['status'],source_G3_steps=r['field']['iteration'],
                        storage_contract=r['contract'],storage_producer='current signed run artifact')
        states[theta]=item
        radial.save(folder/'incoming.json',dict(degree=theta,parent=original,projected_seed_sha256=seed,
            corrected=item['field'],actual_state_storage_contract=item['storage_contract'],
            actual_state_producer=item['storage_producer'],source_G3_status=item['original_G3_status'],
            source_G3_steps=item['source_G3_steps'],canonical_corrector=item['method'],G3_valid=item['g3_ok'],
            native_predictor_to_common=item['predictor_native_shape'],actual_i23_native_to_common=item['actual_i23_native_shape']))
    del native,q,q3
    gc.collect()
    raw=fields.material(a,model,r5,sig,zero,[v['x23'] for v in states.values()],[v['x'] for v in states.values()])
    summary={}
    for theta,v in states.items():
        x=v['x']
        key=radial.digest(x)
        zco,zhi=common_data[theta]
        if key==zero_sha:
            high,hi_ok=zhi,True
        else:
            high,hi_ok=active.observed(model,solver,old,dict(degree=theta,target_mm=0.),x,raw[key]['g'],raw[key]['obs'])
        changes,values_ok=compare(high,zhi)
        shape=raw[key]['shape']
        incoming=raw[radial.digest(v['x23'])]['shape']
        rm,im=shape['registered_RMS_mm'],incoming['registered_RMS_mm']
        denom=im if im>0 else None
        ratio=None if denom is None else rm/denom
        exact=key==zero_sha
        order=active.paths.separate(v['coarse'],high,dict(degree=theta,target_mm=0.))
        dual=bool(v['g3_ok'] and hi_ok)
        spatial_meeting=bool(dual and (exact or (values_ok and ratio is not None and ratio<=.02)))
        own_gates=bool(order['energy_force_amplitude_2pct'] and order['membrane_and_cross_surface_peak_2pct'] and
                       all(bool(ok) for ok in order['each_physical_face_2pct'].values()))
        joined=spatial_meeting and own_gates
        result=dict(degree=theta,incoming_history_node=v['node'],state_storage_contract=v['storage_contract'],
            state_storage_producer=v['storage_producer'],source_G3_status=v['original_G3_status'],
            source_G3_steps=v['source_G3_steps'],original_i23=v['previous'],predictor_sha256=v['projected_seed_sha256'],
            actual_corrected_state=v['field'],method=v['method'],dual_source_stationarity=dual,source_G3=v['coarse'],source_G5=high,
            source_G3_G5=order,accepted_common=doc['field'],accepted_common_G3=zco,accepted_common_G5=zhi,
            G5_differences_from_common=changes,G5_common_to_corrected=shape,G5_common_to_i23=incoming,
            registered_RMS_fraction_of_actual_incoming_step=ratio,byte_identical_to_common=exact,
            field_and_observables_meet_common_at_sampled_resolution=spatial_meeting,source_observables_pass_2pct=own_gates,
            sampled_meeting_at_reported_engineering_resolution=joined,
            branch_uniqueness_proved=False,displacement_space_axis_closed=False)
        file=v['folder']/'connection.json'
        radial.save(file,result)
        summary[theta]=dict(file=str(file.relative_to(a.out)),sha256=radial.sha(file),dual_source_stationarity=dual,
            exact_same_x=exact,sampled_meeting=joined,source_G3_status=v['original_G3_status'],
            source_G3_steps=v['source_G3_steps'],state_storage_contract=v['storage_contract'],state_storage_producer=v['storage_producer'],registered_RMS_mm=rm,ratio_to_incoming=ratio,
            G5_physical_observables_match_common=values_ok,source_energy_reaction_within_2pct=order['energy_force_amplitude_2pct'])
    radial.save(a.out/'five_zero_connections.json',dict(contract=sig,degrees=list(states),cases=summary,
        common_zero_resolved_again=False,full_branch_uniqueness_claimed=False))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+n,required=True,type=Path)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--resume')
    p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--max-steps',type=int,default=65)
    p.add_argument('--stream',action='store_true')
    a=p.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and np.isfinite(a.minutes) and a.minutes>0 and a.max_steps>0,
            'Wrong real terminal sources or execution budget')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            run(a,json.loads(a.plan.read_bytes()),Path(tmp))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':
    main()
