"""Complete the physical checks missing from the actual 255-minute C24 checkpoint."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter_ns
import numpy as np
from r940c_restore_the_seventeen_fields_and_their_common_reported_diameters import receive,World,kernel
from r940c_continue_the_actual_strong_force_return_with_timed_cartesian_hermite_corrections import (
    RULES,NEW,SCIENCE,STACK,measured,listify,small_with_windings,observe_floor,keeps_earned,MODES,union_view,
    metric_and_material_union,useful,score,held_material_record,conditional_material)


def rowkey(row):
    return (int(row['index']),float(row['gain']))


def main(orig,child,screw,disk,shoulder,boost,green,force,strong,partial,earlier,out,task):
    out.mkdir(parents=True,exist_ok=True)
    base,arrays=receive(partial)
    if (base['physical_parent_count']!=24 or len(base['proposals'])!=17 or len(base['shortlist'])!=5
        or len(base['initial_pooled_diameters'])!=6):
        raise ValueError('the official checkpoint does not contain the returned seventeen fields and six pooled diameters')
    prior=[json.loads(f.read_text()) for f in sorted(earlier.rglob('stage.json'))]
    part=dict(task=task,partial_run=46584717945,prior_saved_ns=base['exclusive_scientific_ns'],complete=False,rows=[])
    pending_arrays=False;timer={};decision={}
    def save():
        nonlocal pending_arrays
        start=perf_counter_ns();fr=STACK[-1] if STACK else None
        try:
            extra=max(0,start-timer['begin']-fr[0]) if fr is not None and fr is timer.get('frame') else 0
            part.update(new_exclusive_scientific_ns=sum(v['exclusive_ns'] for v in SCIENCE.values())+extra,science=SCIENCE)
            f=out/'stage.tmp';f.write_text(json.dumps(part,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'stage.json')
            if decision:
                decision['new_stage_costs']={str(v['task']):v['new_exclusive_scientific_ns'] for v in [*prior,part]}
                decision['exclusive_scientific_ns']=sum(decision['new_stage_costs'].values())
                f=out/'summary.tmp';f.write_text(json.dumps(decision,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
                if pending_arrays:
                    f=out/'field.tmp.npz';np.savez_compressed(f,**arrays);f.replace(out/'timed-hermite-positions.npz');pending_arrays=False
        finally:
            if fr is not None:fr[0]+=perf_counter_ns()-start
    @measured('C24_only_unmeasured_returned_candidate_grid_cells_and_the_fresh_final_spatial_rule')
    def compute(scratch):
        nonlocal pending_arrays
        timer.update(begin=perf_counter_ns(),frame=STACK[-1])
        selected=[(int(a),float(b)) for a,b in base['shortlist']]
        common={None if d['choice'] is None else (int(d['choice'][0]),float(d['choice'][1])):float(d['D'])
                for d in base['initial_pooled_diameters']}
        parent={int(i):data for i,data in base['measured_parent_on_augmented_grids']}
        oldrows=list(base['full'])
        for r in prior:
            if not r['complete'] or r['partial_run']!=46584717945:raise ValueError('the previous recovery block is incomplete')
            j=int(r['task'])
            if 'new_parent' in r:
                if j in parent:raise ValueError('a previously measured parent rule would be counted twice')
                parent[j]=r['new_parent']
            oldrows.extend(r['rows'])
        observed={(int(r['grid']),rowkey(r)):r for r in oldrows}
        if len(observed)!=len(oldrows):raise ValueError('a scored candidate and material rule occurred twice')
        actual=[k for k in selected if all(r['kept_earned_physical_bounds'] for r in oldrows if rowkey(r)==k)]
        world=World(orig,child,screw,disk,shoulder,boost,green,force,strong,base,scratch)
        if task!='final':
            j=int(task);rule=RULES[j];d=world.mesh(rule)
            if j not in parent:
                parent[j]=small_with_windings(observe_floor(d,np.zeros(1),rule[3],True,common[None]))
                part['new_parent']=parent[j];save()
            for i,gain in actual:
                if (j,(i,gain)) in observed:continue
                op,co=kernel(i,base,arrays);d.set(op,co)
                obj=small_with_windings(observe_floor(d,np.array([gain]),rule[3],True,common[i,gain]))
                part['rows'].append(dict(index=i,gain=gain,grid=j,measure=obj,
                                         kept_earned_physical_bounds=bool(keeps_earned(obj,parent[j]))));save()
            part['comparison']=d.kernel_comparisons;d.discard_tables();part['complete']=True
            return
        if set(parent)!=set(range(len(RULES))):raise ValueError('one of the seven required parent measurements is missing')
        for k in actual:
            if any((j,k) not in observed for j in parent):raise ValueError('a retained position lacks a full material rule')
        state=dict(base)
        state.update(timed_out_run=46584717945,previous_resumed_checkpoint_science_ns=base['exclusive_scientific_ns'],
                     cost_of_unsaved_tail_after_previous_checkpoint=None,complete=False,updates=[],full=oldrows,
                     measured_parent_on_augmented_grids=sorted(parent.items()),sampled_unions=[],geometric_parent_count=24)
        orig_union=union_view(parent.values(),common[None]);best=None;winding=0
        for k in [None,*actual]:
            rows=list(parent.values()) if k is None else [observed[j,k]['measure'] for j in sorted(parent)]
            for m in (0,*MODES):
                if k is None and m==0:continue
                z=metric_and_material_union(rows,common[k],m);delta=score(z)-score(orig_union)
                ok=useful(z,orig_union) and keeps_earned(z,orig_union)
                state['sampled_unions'].append(dict(choice=k,winding=m,measure=z,passed=bool(ok)))
                if ok and (best is None or delta<best[0]):best=delta,k;winding=m
        k=None if best is None else best[1];held=world.mesh(NEW);q=np.zeros(1)
        if k is not None:
            i,gain=k;op,co=kernel(i,base,arrays);held.set(op,co);q=np.array([gain]);arrays['accepted']=co
            info=next(v['interpolation'] for v in base['proposals'] if v['index']==i)
            state['updates']=[dict(index=i,gain=gain,spatial=True,material=False,fixed_initial_shape=op.fixed_initial,
                physical_kernel_width=op.width,periodic_kernel_width=op.clock,field_definition=info,
                accepted_basis_sphere_key=f'kernel_sphere_{i}',accepted_basis_time_key=f'kernel_phase_{i}',
                broad_repair_for_reference=f'broad_repair_for_reference_{i}' if hasattr(op,'recovery') else None,
                bulk_reference_keys=(['reference_pose_angles','reference_pose_rotations','reference_pose_translations','reference_pose_log_increments',
                                     f'broad_repair_for_reference_{i}'] if hasattr(op,'recovery') else []),
                transverse_world_layer_key=f'transverse_world_layers_{i}' if getattr(op,'finite_composition',False) else None,
                observations=[observed[j,k]['measure'] for j in sorted(parent)])]
        nr=observe_floor(held,q,NEW[3],True,common[k]);hr=held_material_record(held,q,nr,winding)
        hs=small_with_windings(nr);state['held_out_before_material_rotation']=dict(hs)
        if winding:
            w=hr['selected_winding_held_out']
            hs.update(eta=w['eta'],metric_location=w['eta_storage_label'],metric_material_label=w['eta_label'],metric_winding=winding,
                      lower=w['lower'],upper=w['finite_upper_on_same_labels'],ratio=w['lower']/nr['D'])
        state.update(held_out=hs,parent_union=orig_union,chosen_material_winding=int(winding),accepted_material_updates=int(winding!=0),
                     selected_material_family='physical_state(beta, radial, azimuth + winding * beta)',
                     positive_unlabelled_rigid_gap_verified=False,held_kernel_comparisons=held.kernel_comparisons,
                     reference_meridian_conditional_material_witness=conditional_material(held,q,hr))
        state['reference_meridian_conditional_material_witness']['winding']=winding
        held.discard_tables();state['stage']='all seven true position rules and the independent rule completed'
        state['complete']=True;part['complete']=True;decision.update(state);pending_arrays=True
    try:
        with TemporaryDirectory(prefix='r940c-one-physical-rule-') as scratch:compute(scratch)
    except Exception as error:part['error']=type(error).__name__+': '+str(error);raise
    finally:
        save()
        print(json.dumps({k:part.get(k) for k in ('task','complete','error','new_exclusive_scientific_ns')},separators=(',',':')),flush=True)
        if decision:
            print(json.dumps({k:decision.get(k) for k in ('physical_parent_count','complete','updates','chosen_material_winding','held_out','exclusive_scientific_ns')},
                             default=listify,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('orig','child','screw','disk','shoulder','boost','green','force','strong','partial','earlier','out'):p.add_argument(k,type=Path)
    p.add_argument('task');main(**vars(p.parse_args()))
