"""Measure the connection between each actual last positive-amplitude field and its own body's common zero."""
import argparse
import gc
import json
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace

import numpy as np
import amplitude_stepwise_positive_fixed_curves_4f20805d as path
import amplitude_H060_five_actual_i23_to_zero_4f20805d as legacy
import amplitude_original48_common_zero_field_4f20805d as anchors
from fold_K65_angular_deformed_border_4f20805d import bound

active,fields,source,release=legacy.active,legacy.fields,legacy.source,legacy.release
radial,require,common_at,compare=legacy.radial,legacy.require,legacy.common_at,legacy.compare


def run(a,p,tmp):
    require(p['relative_to_magnitude_of_incoming_registered_step']==.02 and
        all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Different terminal comparison or equation source')
    starter=path.geom.load_signed(a.base,p['positive_path_plan'],p['positive_path_plan_sha256'])
    family=path.geom.load_signed(a.base,starter['original_anchor_plan'],starter['original_anchor_plan_sha256'])
    _,_,prototype,basis=path.geom.hierarchy(a,family)
    cases={c['case_label']:c for c in family['cases']};c=cases[p['case_label']]
    require(prototype.size==2985 and (c['size']!='H150' or c['h_mm']!=.6),
        'Unexpected source space or an already completed H150/0.6 family')
    ordered=p['degrees']
    require(ordered==sorted(set(ordered)) and 1<=len(ordered)<=5 and set(ordered)<=set((0,30,45,60,90)) and
        set(p['incoming'])=={c['case_label']+f'-a{deg}-i23' for deg in ordered},'Wrong arrival controls')
    r3,r5=[radial.RadialRule(prototype._geom,*r) for r in radial.RULES]
    numeric,outline=path.previous.axes(prototype,basis,[r3,r5])
    q3=radial.SplitQuadrature(prototype,r3,not a.stream)
    hs=sorted(z['h_mm'] for z in family['cases'])
    cm,cb,proof=path.inputs.saved_metric(a,starter,starter['original_anchor_plan_sha256'],prototype,q3,numeric,outline,hs,tmp)
    model,solver,old=path.shared.make_solvers(prototype,c['h_mm'],cm,cb)
    zero,g0,doc,zproof=anchors.recover(a,starter,dict(p['common'],registered_cases=family['cases']),c,model,tmp)
    all_ends={}
    specs=[]
    for theta in ordered:
        name=c['case_label']+f'-a{theta}-i23'
        item=path.inputs.incoming(a,p,c,dict(degree=theta,indices=[24]),tmp,model)
        require(item['own_case']==name and item['field']==p['incoming'][name]['field'],'Different true i23 endpoint')
        run,att,case,_,_=p['incoming'][name]['producer'].split('/')
        root=tmp/(run+'-'+case)
        ptr='points/'+name+'/progress.json'
        path.previous.spectrum.fetch_members(a,p['incoming'][name]['producer'],[ptr],tmp)
        progress=json.loads((root/ptr).read_bytes())
        take=path.previous.spectrum.fetch_members(a,p['incoming'][name]['producer'],[progress['sample_witness']['file']],tmp)
        require(take[1]['members'][progress['sample_witness']['file']]==progress['sample_witness']['sha256'] and
            progress['field']==item['field'],'Different incoming physical transfer witness')
        path.corrector.verify_witness(SimpleNamespace(out=root),progress,model,
            dict(degree=theta,target_mm=model.natural_C/24),item['x'])
        all_ends[name]=item
        specs.append(dict(label=name,degree=theta,field=item['field']))
    q=active.RecordedRule(q3,model)
    a.current_G3_layout=numeric[0]
    sig=path.nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),signed_original_zero=doc['field'],
        signed_ends={s['label']:s['field']['x_sha256'] for s in specs},rules=outline))
    bound(legacy.restore,__file__=__file__)(a,sig,tmp)
    radial.save(a.out/'source.json',dict(contract=sig,h_mm=c['h_mm'],scale=c['scale'],size=c['size'],incoming=p['incoming'],
        source_metric=proof,actual_common=zproof,G3_common_fixed_section_l2_bound_available=True,
        new_accepted_common_zero_equilibrium_solves=0))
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
                        storage_contract=doc['node_contract'],storage_producer=zproof['producer'],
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
    radial.save(a.out/'terminal_connections.json',dict(contract=sig,degrees=list(states),size=c['size'],h_mm=c['h_mm'],cases=summary,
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
