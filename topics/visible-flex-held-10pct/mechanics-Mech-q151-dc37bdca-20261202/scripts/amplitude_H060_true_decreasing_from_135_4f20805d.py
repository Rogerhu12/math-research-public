"""Continue the real decreasing H060 L2 history, using archived forces while the same zero shape remains feasible."""
import argparse
import gc
import json
import shutil
import tempfile
import time
from pathlib import Path
import numpy as np

import amplitude_H060_actual_cycle_work_4f20805d as cycle
import amplitude_H060_three_phase_shape_meetings_4f20805d as meetings
import amplitude_H060_return_terminal_sources_4f20805d as inputs
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

oldrun=inputs.descending
forward=oldrun.forward
arc=forward.arc
measured=oldrun.measured
active=oldrun.active
radial=oldrun.radial
require=oldrun.require


def restore(a,sig,tmp):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    p=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    m=json.loads(p.read_bytes())
    require(m['script_sha256']==radial.sha(Path(__file__)),'Different decreasing history entry')
    names=[n for n in m['outputs'] if n in ('source.json','phase_summary.json') or n.startswith(('points/','G5/'))]
    src,proof=active.spectrum.fetch_members(a,a.resume,names,tmp)
    require(json.loads((src/'source.json').read_bytes())['contract']==sig,'Different historical physical parent')
    for n in names:
        dest=a.out/n
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(src/n,dest)
    radial.save(a.out/'restoration.json',dict(contract=sig,manifest=proof['receipt_sha256'],members=len(names)))


def rotation(state,model,solver,old,degree,prior):
    if 'g' not in state:
        return None
    off,rows=model.projected_equator(0.)
    if np.linalg.norm(off+rows@state['x'])>1e-8:
        return None
    exact={}
    for rule in ('G3','G5'):
        obs,ok=active.observed(model,solver,old,dict(degree=degree,target_mm=None),state['x'],state['g'][rule],state[rule])
        if not ok or not obs['active_C_nonnegative']:
            return None
        exact[rule]=obs
    if 'rotation_dual' not in state:
        state['rotation_dual']={l:dict(full=arc.dual(solver,g),retained=arc.dual(old,g[model.parent_indices]))
                                for l,g in state['g'].items()}
    bounds={l:{k:arc.bounds(u,degree,prior) for k,u in z.items()} for l,z in state['rotation_dual'].items()}
    all_bounds=[v for row in bounds.values() for v in row.values()]
    return dict(observed=exact,interval=bounds,whole_interval_first_order_sufficient=all(
          b['active_projected_l2_upper']<=radial.GATE for b in all_bounds),
          strict_margin_N=min(b['min_force_minus_roundoff_N'] for b in all_bounds))


def solve_coarse(a,p,sig,model,solver,old,rules,source,incoming,known):
    stages={}
    q=native=None
    for degree in p['decreasing_degrees']:
        row=dict(degree=degree,target_mm=None)
        prior=degree+5
        folder=a.out/'points'/f'return_a{degree}'
        folder.mkdir(parents=True,exist_ok=True)
        opposite=source[degree]
        same=rotation(incoming,model,solver,old,degree,prior)
        if same is not None:
            obs=same['observed']
            existing=dict(g=incoming['g']['G5'],obs=obs['G5'])
            stages[degree]=dict(x=incoming['x'],field=incoming['field'],node=incoming['node'],incoming=incoming['field'],
                 previous=incoming['x'],opposite=opposite['x'],outward=opposite,existing_fine=existing,row=row,
                 G3=obs['G3'],G3_valid=True,G3_status='signed_same_physical_field',G3_force=incoming['G3_force'],
                 G5_force=incoming['G5_force'],owner=incoming['owner'],history_kind='same_zero_field',rotation=same)
            continue
        if q is None:
            coarse=radial.SplitQuadrature(model,rules[0],not a.stream)
            q=active.RecordedRule(coarse,model)
            H=cartesian_tangent(model,np.zeros(model.size));native=(H+H.T)/2
            del H
        y=forward.next_seed(model,solver,degree,incoming['x'])
        step=active.nested.signature(dict(contract=sig,previous=incoming['field']['x_sha256'],degree=degree))
        rec=dict(contract=step,original=p['return_parent']['field'],actual_previous_parent=incoming['field'],history=[])
        prefield=known.get(radial.digest(y))
        pre=None if prefield is None else dict(identity=radial.digest(y),gradient=prefield['g']['G3'],observables=prefield['G3'])
        x,r=active.corrector.correct(a,folder,rec,y,row,solver,old,q,native,pre)
        g3=forward.record_force(a,q,x,r,folder,pre)
        checked=known.get(radial.digest(x))
        fine=None if checked is None else dict(g=checked['g']['G5'],obs=checked['G5'])
        stages[degree]=dict(x=x,field=r['field'],node=step,incoming=incoming['field'],previous=incoming['x'],
            opposite=opposite['x'],outward=opposite,existing_fine=fine,row=row,G3=r['G3'],G3_valid=r['G3_valid'],
            G3_status=r['status'],G3_force=g3,owner='current_output',history_kind='corrected_from_actual_previous',rotation=None)
        if not r['G3_valid']:
            break
        incoming=dict(x=x,field=r['field'],node=step,G3=r['G3'],G3_force=g3,owner='current_output')
        if checked is not None:
            # A corrected field may coincide with signed old gradients whose NPZ belongs to another producer.
            # The next stage can reuse that physical gradient without changing the current field's storage identity.
            incoming.update(g=checked['g'],G5=checked['G5'])
            incoming['G5_force']=None
    return stages


def physical_groups(stages):
    groups={}
    keys={}
    for degree,s in stages.items():
        key=active.nested.signature(dict(x=s['field']['x_sha256'],opposite=radial.digest(s['opposite']),
            previous=radial.digest(s['previous']),energetic=s['existing_fine'] is None))
        keys[degree]=key
        groups.setdefault(key,s)
    return groups,keys


def run(a,p,tmp):
    require(p['decreasing_degrees']==list(range(130,-1,-5)) and p['G']==radial.GATE,'Wrong direction, nodes or residual gate')
    parent,earlier=inputs.preceding(a,p,tmp)
    parent.update(owner=p['return_parent']['producer'],**{k:p['return_parent'][k] for k in ('G3_force','G5_force')})
    pp=active.geo.load_signed(a.base,p['signed_arc_plan'],p['signed_arc_plan_sha256'])
    outgoing,og,model,solver,old,ref=arc.source(a,pp,tmp)
    arc_doc=active.geo.load_signed(a.base,p['verified_arc'],p['verified_arc_sha256'])
    require(arc_doc['consecutive_grid_last_deg']==135 and arc_doc['original_field']==ref['field'] and
            ref['field']==pp['field'],'Different signed outward interval')
    inputs.replay(parent,model,solver,old,135)
    opposite=inputs.outward(a,p,model,tmp)
    for degree in range(45,136,5):
        outward={}
        for rule in ('G3','G5'):
            obs,ok=active.observed(model,solver,old,dict(degree=degree,target_mm=None),outgoing,og[rule],ref[rule])
            require(ok,'Original outward same-field history no longer passes its recorded gate')
            outward[rule]=obs
        opposite[degree]=dict(x=outgoing,field=pp['field'],node=ref['contract'],g=og,**outward)
    a0=opposite[0]
    for rule in ('G3','G5'):
        a0[rule],ok=active.observed(model,solver,old,dict(degree=0,target_mm=None),a0['x'],a0['g'][rule],a0[rule])
        require(ok,'Analytic natural A failed the original section')
    known={v['field']['x_sha256']:v for v in opposite.values() if 'g' in v}
    known[parent['field']['x_sha256']]=parent
    rules=[radial.RadialRule(model._geom,*r) for r in radial.RULES]
    a.current_G3_layout=active.nested.signature(dict(rule=rules[0].meta,layout=active.sweep.bank.layout(model)))
    same=active.geo.load_signed(a.base,p['meeting_plan'],p['meeting_plan_sha256'])
    sig=active.nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),
        operators={mod.__name__:radial.sha(Path(mod.__file__)) for mod in (inputs,meetings,cycle,measured,arc,oldrun,forward,active,active.corrector)},
        parent=parent['field'],H0=ref['source_natural_metric']['physical_matrix_sha256']))
    restore(a,sig,tmp)
    radial.save(a.out/'source.json',dict(contract=sig,request_sha256=a.plan_sha,source=p['return_parent'],
       signed_180=p['signed_180'],starting_degree=135,decreasing_degrees=p['decreasing_degrees'],
       retained_metric=ref['source_natural_metric']['physical_matrix_sha256'],returning_135_stationary=True,
       returning_135_relative_observables=earlier['relative_source_observables_through_135']))
    stages=solve_coarse(a,p,sig,model,solver,old,rules,opposite,parent,known)
    gc.collect()
    groups,keys=physical_groups(stages)
    inspected,extra=meetings.source(a,same,model,tmp)
    groups.update(extra)
    measured_data=measured.process(a,model,rules[1],sig,groups)
    meeting=meetings.report(a,same,inspected,measured_data,p['meeting_plan_sha256'])
    record(a,p,model,solver,old,stages,keys,measured_data,earlier,meeting,opposite)


def record(a,p,model,solver,old,stages,keys,raw,earlier,meeting,opposite):
    docs=[]
    stationary=True
    relative=earlier['relative_source_observables_through_135']
    reusable={}
    for degree,s in stages.items():
        r=raw[keys[degree]]
        f=r['fine']
        g5,ok=active.observed(model,solver,old,s['row'],s['x'],f['g'],f['obs'])
        compare=active.paths.separate(s['G3'],g5,s['row'])
        local=bool(compare['energy_force_amplitude_2pct'] and compare['membrane_and_cross_surface_peak_2pct'] and
                   all(compare['each_physical_face_2pct'].values()))
        stationary=bool(stationary and s['G3_valid'] and ok)
        relative=bool(stationary and relative and local)
        folder=a.out/'points'/f'return_a{degree}'
        forces=s.get('G5_force')
        force_owner=s['owner']
        if not forces:
            digest=radial.digest(f['g'])
            forces=reusable.get((s['field']['x_sha256'],digest))
            if forces is None:
                path=folder/'G5_force.npz'
                active.sweep.write_npz(path,g=f['g'])
                forces=dict(member=str(path.relative_to(a.out)),npz_sha256=radial.sha(path),g_payload_sha256=digest)
                reusable[s['field']['x_sha256'],digest]=forces
            force_owner='current_output'
        source=s['outward']['G5']
        names=('C_mm','S_mm','total_J','membrane_J','bending_J','torque_Nm','quadrature_mid_abs',
               'quadrature_exterior_abs','quadrature_interior_abs')
        differences={k:dict(outward=source[k],returning=g5[k],signed_return_minus_outward=g5[k]-source[k]) for k in names}
        # All material shape comparisons use common original-A area weights and the same body frame.
        doc=dict(degree=degree,field=s['field'],field_storage=s['owner'],node_contract=s['node'],
            incoming=s['incoming'],signed_true_135=p['return_parent']['field'],outward=s['outward']['field'],
            kind=s['history_kind'],G3_status=s['G3_status'],G3=s['G3'],G5=g5,
            G3_force=s['G3_force'],G3_force_storage=s['owner'],G5_force=forces,G5_force_storage=force_owner,
            G3_G5=compare,source_stationarity=bool(s['G3_valid'] and ok),source_relative_observables=local,
            same_angle_outward_differences=differences,material_shape_G5=r['shapes'],
            interval_KKT=None if s['rotation'] is None else {k:v for k,v in s['rotation'].items() if k!='observed'},
            actual_fine_gradient_reused=r['original_fine_reused'],complete_deformed_tangent_verified=False)
        out=folder/'point.json'
        radial.save(out,doc)
        docs.append(dict(degree=degree,x_sha256=s['field']['x_sha256'],incoming_x_sha256=s['incoming']['x_sha256'],
            owner=s['owner'],source_result=str(out.relative_to(a.out)),sha256=radial.sha(out),kind=s['history_kind'],
            G3_status=s['G3_status'],source_stationarity=doc['source_stationarity'],stationary_prefix=stationary,
            relative_observables_prefix=relative,C_mm=g5['C_mm'],torque_Nm=g5['torque_Nm'],U_J=g5['total_J'],
            registered_vs_outward_mm=r['shapes']['versus_outgoing']['registered_RMS_mm']))
        radial.save(a.out/'phase_summary.json',dict(states=docs,true_return_starts_from_180=True,
            history_on_sampled_grid_reached_zero=bool(stationary and degree==0),
            cumulative_source_observables_through_zero=bool(relative and degree==0),
            outgoing_sampled_shape_meetings=meeting['all_three_sampled_meetings'],
            deformation_space_and_angular_step_convergence_verified=False))

    cycle.emit(a,p,earlier,opposite,docs,meeting,bool(docs and docs[-1]['degree']==0 and stationary))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        p.add_argument('--'+name,required=True,type=Path)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--base',default=Path(__file__).resolve().parents[1],type=Path)
    p.add_argument('--resume')
    p.add_argument('--stream',action='store_true')
    p.add_argument('--minutes',type=float,default=274.)
    p.add_argument('--max-steps',type=int,default=65)
    a=p.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and np.isfinite(a.minutes) and a.minutes>0 and a.max_steps>0,
            'Wrong decreasing history request or computing budget')
    a.deadline=time.monotonic()+60*a.minutes
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            run(a,json.loads(a.plan.read_bytes()),Path(tmp))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',reason=str(exc),exception=type(exc).__name__))
        raise


if __name__=='__main__':
    main()
