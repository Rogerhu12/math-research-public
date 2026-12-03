"""Follow the true increasing-angle phase path from the verified 135 degree zero-amplitude state."""
import argparse
import csv
import gc
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

import numpy as np
import amplitude_H060_phase_release_G5_fields_4f20805d as fieldbank
import amplitude_H060_actual_zero_arc_from_phase45_4f20805d as arc
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

active=arc.active
radial=active.radial
require=active.require


def restore(a,sig,tmp):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/('extension-'+att+'-'+case)/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different release entry')
    names=[n for n in mf['outputs'] if n in ('source.json','phase_summary.json') or n.startswith(('points/','G5/'))]
    folder,proof=active.spectrum.fetch_members(a,a.resume,names,tmp)
    require(json.loads((folder/'source.json').read_bytes())['contract']==sig,'Changed actual release parent')
    for n in names:
        dest=a.out/n
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(folder/n,dest)
    radial.save(a.out/'resume.json',dict(receipt_sha256=proof['receipt_sha256'],members=len(names)))


def record_force(a,q,x,rec,folder,pre):
    sha=radial.digest(x)
    doc=folder/'G3_force.json'
    file=folder/'G3_force.npz'
    if doc.is_file():
        r=json.loads(doc.read_bytes())
        if r['x_sha256']==sha:
            require(r['contract']==rec['contract'] and radial.sha(file)==r['npz_sha256'],'Changed saved physical G3 force')
            return r
    if hasattr(q,'last') and q.last[0]==sha:
        g=q.last[1]
    elif pre is not None and pre['identity']==sha:
        g=pre['gradient']
    else:
        _,g,_=q.evaluate(x)
    active.sweep.write_npz(file,g=g)
    r=dict(contract=rec['contract'],x_sha256=sha,member=str(file.relative_to(a.out)),npz_sha256=radial.sha(file),
           g_payload_sha256=radial.digest(g))
    radial.save(doc,r)
    return r


def next_seed(model,solver,theta,x):
    row=dict(degree=theta,target_mm=None)
    off,J=model.projected_equator(np.deg2rad(theta))
    c,s=off+J@x
    if abs(s)<=1e-12 and c>=-1e-12 and np.max(abs(model.gauge@x))<=1e-8:
        return x.copy()
    return active.corrector.seed(model,solver,row,x)


def run(a,p,tmp):
    require(p['G']==radial.GATE and p['starting_angle_deg']==135 and
            p['forward_degrees']==list(range(140,181,5)),'Different release direction or angular increments')
    pp=active.geo.load_signed(a.base,p['signed_parent_plan'],p['signed_parent_plan_sha256'])
    signed=active.geo.load_signed(a.base,p['arc_document'],p['arc_sha256'])
    mf=active.geo.load_signed(a.base,p['arc_manifest'],p['arc_manifest_sha256'])
    tab=a.base/p['arc_csv']
    require(p['arc_producer'].split('/')[0]==str(mf['run_id']) and mf['case']==p['arc_producer'].split('/')[2] and
            mf['outputs']['actual_zero_arc.json']['sha256']==p['arc_sha256'] and
            radial.sha(tab)==signed['table_sha256']==p['arc_csv_sha256'] and signed['original_field']==p['actual_parent'] and
            signed['consecutive_grid_last_deg']==135 and signed['exact_grid_first_order_pass_deg']==list(range(45,136,5)) and
            all(r['entire_interval_first_order_sufficient'] for r in signed['continuous_intervals'] if r['degrees'][1]<=135),
            'The incoming actual phase history is not verified')
    with tab.open(newline='') as f:
        rows=list(csv.DictReader(f))
    rejected=[r for r in rows if float(r['degree'])==140.]
    require(len(rejected)==2 and {r['rule'] for r in rejected}=={'G3','G5'} and all(
        r['KKT']=='False' and float(r['radial_reaction_N'])<0 and float(r['full_inf'])>radial.GATE and
        r['x_sha256']==p['actual_parent']['x_sha256'] for r in rejected),'The actual field has no measured outward release')
    parent,grad,model,solver,old,old_doc=arc.source(a,pp,tmp)
    require(radial.digest(parent)==p['actual_parent']['x_sha256'],'Wrong positive-angle release seed')
    rules=[radial.RadialRule(model._geom,*t) for t in radial.RULES]
    sig=active.nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),parent=p['actual_parent'],
        fieldbank_sha256=radial.sha(Path(fieldbank.__file__)),matrix=old_doc['source_natural_metric']['physical_matrix_sha256'],source_arc=p['arc_sha256'],
        approved_numerical_gate=radial.GATE))
    restore(a,sig,tmp)
    a.current_G3_layout=active.nested.signature(dict(rule=rules[0].meta,layout=active.sweep.bank.layout(model)))
    radial.save(a.out/'source.json',dict(contract=sig,original_45_field=p['actual_parent'],incoming_true_arc=[45,135],
        first_failed_angle=140,original_arc_producer=p['arc_producer'],actual_gradient_forces=rejected,
        retained_original_metric_SHA256=old_doc['source_natural_metric']['physical_matrix_sha256'],
        natural_matrix_is_deformed_stability=False))
    pool=radial.SplitQuadrature(model,rules[0],not a.stream)
    q=active.RecordedRule(pool,model)
    native=cartesian_tangent(model,np.zeros(model.size))
    native=(native+native.T)/2
    previous=dict(x=parent,field=p['actual_parent'],degree=135)
    pending={}
    chain=[]
    for theta in p['forward_degrees']:
        folder=a.out/'points'/f'forward_a{theta}'
        folder.mkdir(parents=True,exist_ok=True)
        row=dict(degree=theta,target_mm=None)
        seed=next_seed(model,solver,theta,previous['x'])
        step=active.nested.signature(dict(origin=sig,theta=theta,actual_previous=previous['field']['x_sha256']))
        rec=dict(contract=step,original=p['actual_parent'],actual_previous_parent=previous['field'],history=[],
                 original_previous_angle=previous['degree'],projected_seed_sha256=radial.digest(seed))
        pre=None
        if np.array_equal(seed,parent):
            pre=dict(identity=radial.digest(parent),gradient=grad['G3'],observables=old_doc['G3'])
        x,r=active.corrector.correct(a,folder,rec,seed,row,solver,old,q,native,pre)
        gptr=record_force(a,q,x,r,folder,pre)
        pending[theta]=dict(x=x,field=r['field'],force=gptr,rec=r,row=row,folder=folder,previous=previous['field'])
        chain.append(dict(degree=theta,field=r['field'],previous=r['actual_previous_parent'],G3=r['status']))
        radial.save(a.out/'phase_summary.json',dict(contract=sig,source_arc=[45,135],states=chain,
            independent_G5_stationarity_prefix_deg=135,all_planned_angles_have_stationary_history=False))
        if not r['G3_valid']:
            break
        previous=dict(x=x,field=r['field'],degree=theta)
    del pool,q,native
    gc.collect()
    require(pending,'No actual release point was assessed')
    # Actual G5 readbacks are field-keyed so new or corrected points never invalidate earlier complete sweeps.
    remaining={}
    finished={}
    for theta,state in pending.items():
        file=state['folder']/'source_result.json'
        if file.is_file():
            before=json.loads(file.read_bytes())
            if before['node_contract']==state['rec']['contract'] and before['field']==state['field']:
                finished[theta]=before
                continue
        remaining[theta]=state
    if remaining:
        parent_digest=p['actual_parent']['x_sha256']
        moving={t:s for t,s in remaining.items() if s['field']['x_sha256']!=parent_digest}
        raw=fieldbank.fields(a,model,rules[1],sig,moving)
        if any(s['field']['x_sha256']==parent_digest for s in remaining.values()):
            keys=('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs',
                  'quadrature_interior_abs','min_area_ratio')
            raw[parent_digest]=dict(gradient=grad['G5'],observables={k:old_doc['G5'][k] for k in keys},
                readback=dict(original=p['actual_parent'],verified_blocks=556,new_blocks=0,
                    sealed_G5_payload_sha256=pp['G5_payload_sha256']))
        for theta,s in remaining.items():
            fine=raw[s['field']['x_sha256']]
            g=fine['gradient']
            high,tangent=active.observed(model,solver,old,s['row'],s['x'],g,fine['observables'])
            f=s['folder']/'G5_force.npz'
            active.sweep.write_npz(f,g=g)
            order=active.paths.separate(s['rec']['G3'],high,s['row'])
            hi=dict(schema='q151-H060-positive-angle-source-phase-point-v1',h_mm=.6,L2_dimension=model.size,
                material_ring_q=model.grid.q[model.rings].tolist(),degree=theta,target_mm=None,node_contract=s['rec']['contract'],
                field=s['field'],actual_previous_parent=s['previous'],original_arc_field=p['actual_parent'],
                G3=s['rec']['G3'],G5=high,G3_force=s['force'],G5_force=dict(member=str(f.relative_to(a.out)),
                    npz_sha256=radial.sha(f),g_payload_sha256=radial.digest(g)),
                G5_field_readback=fine['readback'],source_quadrature=order,L2_source_qualified=bool(s['rec']['G3_valid'] and tangent),
                fixed_section_deformed_stability_computed=False,actual_return_sweep_claimed=False)
            radial.save(s['folder']/'source_result.json',hi)
            finished[theta]=hi
    last=135
    last_observables=135
    valid_prefix=True
    observables_prefix=True
    for item in chain:
        theta=item['degree']
        v=finished[theta]
        valid_prefix=bool(valid_prefix and v['L2_source_qualified'])
        if valid_prefix:
            last=theta
        gates=v['source_quadrature']
        obs_ok=bool(gates['energy_force_amplitude_2pct'] and gates['membrane_and_cross_surface_peak_2pct'] and
                    all(bool(ok) for ok in gates['each_physical_face_2pct'].values()))
        observables_prefix=bool(observables_prefix and valid_prefix and obs_ok)
        if observables_prefix:
            last_observables=theta
        item.update(G5_dual_rule_stationarity=v['L2_source_qualified'],continuous_stationary_prefix=valid_prefix,
            all_reported_relative_source_gates=obs_ok,continuous_relative_observables_prefix=observables_prefix,
            C_mm=v['G5']['C_mm'],torque_Nm=v['G5']['torque_Nm'],total_J=v['G5']['total_J'],
            source_G3_G5=v['source_quadrature'],source_result_SHA256=radial.sha(pending[theta]['folder']/'source_result.json'))
    radial.save(a.out/'phase_summary.json',dict(contract=sig,true_original_arc=[45,135],states=chain,
        independent_G5_stationarity_prefix_deg=last,all_planned_angles_have_stationary_history=bool(last==180),
        relative_source_observables_prefix_after_135_deg=last_observables,all_new_angles_pass_relative_source_gates=bool(last_observables==180),
        zero_denominators='Each raw adjacent table records the absolute difference and undefined relative comparison.',
        full_cycle_or_return_claimed=False,new_equilibrium_cases=len(pending),previous_45_to_135_states_resolved_again=0))


def figure(a,spec):
    paths=[a.base/spec[k] for k in ('script','table','summary')]
    require(all(radial.sha(v)==spec[k+'_sha256'] for k,v in zip(('script','table','summary'),paths,strict=True)),
            'The signed five-panel figure input changed')
    out=a.out/'fixed125_figure'
    cmd=[sys.executable,str(paths[0]),'--table',str(paths[1]),'--summary',str(paths[2]),
         '--summary-sha',spec['summary_sha256'],'--out',str(out)]
    subprocess.run(cmd,check=True)
    record=json.loads((out/'H060_L2_figure_source.json').read_bytes())
    file=out/'H060_L2_five_fixed_amplitude_energies.png'
    require(record['figure_sha256']==radial.sha(file) and record['points']==125,'Invalid five-panel rendering')
    return record


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--max-steps',type=int,default=65)
    parser.add_argument('--resume')
    parser.add_argument('--stream',action='store_true')
    a=parser.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and np.isfinite(a.minutes) and a.minutes>0 and a.max_steps>0,'Wrong phase release plan')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60
    plan=json.loads(a.plan.read_bytes())
    plot_error=None
    try:
        figure(a,plan['fixed125_figure'])
    except Exception as exc:
        plot_error=exc
        radial.save(a.out/'figure_failure.json',dict(exception=type(exc).__name__,reason=str(exc)))
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            run(a,plan,Path(tmp))
    except TimeoutError as e:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='incomplete',exception=type(e).__name__,reason=str(e)))
        raise
    if plot_error is not None:
        raise RuntimeError('Five-angle figure failed; preserve the independent physical outputs') from plot_error


if __name__=='__main__':
    main()
