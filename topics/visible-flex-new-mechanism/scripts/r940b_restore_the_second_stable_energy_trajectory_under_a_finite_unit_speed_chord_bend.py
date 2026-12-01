"""Continue the second returned B11 energy trajectory by distributed, fixed-chord spatial restoration."""
import argparse
import json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull

from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import actual,Fields,ID
from r940b_continue_each_physical_quaternion_return_by_a_global_energy_preserving_angular_velocity import (
    source,checkpoint_io,MomentProjection,SCIENCE,listify,measured)
from r940b_restore_the_saved_exact_gradient_basis_and_the_actual_returned_orthogonal_trajectory import ReturnedModel,returned_path
from r940b_true_dirichlet_rescaling_and_free_initial_speed_on_both_quaternion_trajectories import TrueEnergy
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import (
    DeformedSurface,Labels,gather,key,label,endpoint_shape,reading,combined,merit)
from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import SpatialModes,solve,speed
from r940b_three_physical_fibre_translations_of_true_material_constellations import UnitSpeedBend
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import diameter
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import STACK


class MeasuredBody:
    def __init__(self,surface,path):
        self.surface=surface;self.path=path;self.cache={};self.change={}
    def donor(self,g,t):
        key0=(g,float(t))
        if key0 not in self.cache:
            self.cache[key0]=endpoint_shape(self.surface,g,self.path,float(t),(1.,0.,0.),0.)[0]
        return self.cache[key0]
    def measured(self,g,t,op,updates):
        y=self.donor(g,t)
        if op is not None:
            key0=(g,float(t),op)
            if key0 not in self.change:
                self.change[key0]=op.apply(y,t,[g.index[key(v)] for v in op.labels])
            y,checks=self.change[key0]
        else:checks={}
        for centres,width,degree,matrix,gain,slow in updates:
            mk=(g,centres.shape,centres.tobytes(),width,degree)
            if mk not in self.change:self.change[mk]=SpatialModes(g.sphere,centres,width,degree)
            m=self.change[mk];a=gain*((1.-(1.-speed(t))**8) if slow else 1.)
            y=y+a*m.delta(t,matrix)
        return y,checks


def witness(g):
    surf=g.Y[:,0];ids=ConvexHull(surf).vertices
    size,(a,b)=diameter(surf[ids])
    return [key(label(g,int(ids[i]))) for i in (a,b)],float(size)


def main(source_folder,energy_folder,out):
    out.mkdir(parents=True,exist_ok=True)
    file,state=source(energy_folder,'two-unitary-exact-position-arcs.npz')
    if (not state['complete'] or state['fixed_metric']!=ID or state['continued_partial_run']!=46561892234
        or state['branches'][1]['new_spatial']!=1 or state['inherited_completed_branch']!=0):
        raise ValueError('wrong complete second physical trajectory')
    raw=state['branches'][1]
    if raw['index']!=1 or state['source_run']!=46551835164:raise ValueError('wrong physical branch')
    with np.load(file,allow_pickle=False) as src:blob={k:src[k] for k in src.files}
    arrays={};timer={}
    result=dict(parent_run=46573662390,branch_index=1,fixed_metric=ID,source_had_one_new_physical_update=True,
        parent_new_science_ns=state['exclusive_scientific_ns'],parent_marked_noncongruence=raw['marked_noncongruence'],
        complete=False,accepted_physical_updates=0,material_updates=0,proposals=[],restoration=[],
        continuous_same_metric_verified=False,continuous_reach_verified=False,qualified=False)
    @checkpoint_io
    def save():
        outer=STACK[-1] if STACK else None
        running=max(0,perf_counter_ns()-timer['start']-outer[0]) if outer is not None and outer is timer.get('frame') else 0
        result['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())+running;result['science']=SCIENCE
        f=out/'summary.tmp';f.write_text(json.dumps(result,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        f=out/'body.tmp.npz';np.savez_compressed(f,**arrays);f.replace(out/'chord-constrained-restoration.npz')
    @measured('B11_second_actual_energy_trajectory_true_unit_speed_large_motion_and_iterated_complete_sphere_Gauss_bending')
    def run():
        timer.update(frame=STACK[-1],start=perf_counter_ns())
        w,_=actual(source_folder);fields=Fields();surface=DeformedSurface(w,fields,blob)
        m=ReturnedModel(MomentProjection(w,blob),blob,1);path=returned_path(m,blob,1,raw,TrueEnergy(m))
        current=MeasuredBody(surface,path)
        extra,pairs,aliases=gather(raw,{'held_out':raw['held_out']},{'initial_D_witness':{'sites':[]}})
        first=Labels(surface,fields,(31,48,.369),extra,pairs,[],budget=640)
        pair,d=witness(first);extra=sorted(set(extra+pair))
        grids=[Labels(surface,fields,rule,extra,pairs,[],budget) for rule,budget in (
            ((47,64,.287),780),((61,88,.718),1650),((81,104,.198),None))]
        hull=[g.Y[ConvexHull(g.Y[:,0]).vertices,0] for g in grids]
        D=max(float(state['sampled_D']),float(diameter(np.vstack(hull))[0]),d)
        for g in grids:g.large_pairs=[tuple(g.index[v] for v in pair)]
        result.update(sampled_initial_D=D,retained_actual_chord=d,requested_two_material_labels=pair,
            original_ordered_contacts=pairs,seam_aliases=aliases,all_stationary_samples=[g.n for g in grids])
        times=((.16,.36,.55,.77,1.),(0.,.095,.26,.49,.69,.87,1.),tuple(np.linspace(0,1,15)))
        def inspect(g,clock,op,updates):
            rows=[]
            for t in clock:
                y,checks=current.measured(g,float(t),op,updates)
                r=reading(g,y,D,float(t));r['world_graph']=checks;rows.append(r)
            return rows
        def compact(rows):
            return dict(union=combined(rows,D),phase_rows=[dict(time=r['time'],eta=r['eta'],metric_label=r['metric_label'],
                curvature=r['curvature'],curvature_label=r['curvature_label'],free_ball=r['free_ball'],
                material_lower=r['material_lower'],material_upper_on_labels=r['material_finite_upper'],
                target_chord=r['single_chord_certificates'][-1],world_graph=r['world_graph']) for r in rows])
        baseline=[inspect(g,tt,None,[]) for g,tt in zip(grids,times,strict=True)]
        original=combined(sum(baseline,[]),D);result['actual_previous_on_these_rules']=list(map(compact,baseline));save()
        proposals=[]
        # Both senses and different transverse axes vary the mixed metric at the actual B tangents.
        for c,width,angle,hand,slow in ((.30,.10,0.,1,True),(.30,.16,.5*np.pi,-1,True),
                (.30,.19,.25*np.pi,1,False),(.36,.13,.75*np.pi,-1,False),(.49,.17,.2*np.pi,1,False)):
            try:
                op=UnitSpeedBend(surface,path,pair,c,width,angle,hand,slow)
                rows=inspect(grids[0],times[0],op,[]);z=combined(rows,D)
                record=dict(carrier=op.info,coarse=compact(rows));idx=len(result['proposals'])
                proposals.append((merit(z,D),idx,op,rows))
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                record=dict(contraction=c,width=width,angle=angle,hand=hand,error=type(exc).__name__+': '+str(exc))
            result['proposals'].append(record);save()
        if not proposals:raise ArithmeticError('no regular measured unit-speed whole-body motion')
        # Give the large target its own continuation even when a small bend has a lower metric residual.
        large=[q for q in proposals if result['proposals'][q[1]]['carrier']['prescribed_label_lower_in_length_units']>=.3*D]
        chosen=min(large or proposals,key=lambda q:q[0])
        _,idx,op,rows=chosen;updates=[];working=rows;validation=inspect(grids[1],times[1],op,[])
        result['initial_exploratory_seed']=dict(index=idx,train=compact(rows),validation=compact(validation))
        save()
        for it in range(5):
            g=grids[0];samples=[(t,current.measured(g,t,op,updates)[0]) for t in times[0]]
            active=[]
            for ro in working:
                cp={(a,b) for a,b,sg in g.carry}
                cp.update((g.index[key(v['source'])],g.index[key(v['target'])])
                          for v in ro['all_eight_ordered_and_signed_contact_extrema'])
                active.append(sorted(cp))
            modes,proposed,diagnostics=solve(g.Y,g.h,g.sphere,samples,D,active,degree=(4,5,6,6,7)[it],
                     locked_pair=g.large_pairs[0],gauss_fit=True)
            options=[(k,c,h) for k,(c,h) in enumerate(proposed) if h.get('terminal_chord_locked')]
            if not options:
                result['restoration'].append(dict(iteration=it,reason='no nonzero independent chord constraint',fit=diagnostics));break
            previous=merit(combined(working+validation,D),D);best=None;record=dict(iteration=it,model=diagnostics,trials=[])
            for k,c,h in options:
                for slow in ((False,True) if it==0 and op.slow_start else (all(z[-1] for z in updates) and op.slow_start,)):
                    for gain in (1.,.60,.30,.125,.045):
                        step=(modes.centres,modes.width,modes.degree,c,gain,slow);trial=updates+[step]
                        r=inspect(g,times[0],op,trial);s=inspect(grids[1],times[1],op,trial)
                        m0=combined(r+s,D);cost=merit(m0,D)
                        record['trials'].append(dict(mode=k,gain=gain,slow=slow,union=m0,merit=cost))
                        # The actual two-point chord remains fixed at t=1 on both independently evaluated grids.
                        leak=max(abs(a[-1]['single_chord_certificates'][-1]['current_length']-op.ratio*op.L) for a in (r,s))
                        if leak>2.e-7*D:continue
                        if cost<previous-1.e-10 and (best is None or cost<best[0]):best=(cost,step,r,s,h,leak)
            result['restoration'].append(record)
            if best is None:
                record['accepted_exploratory_correction']=False;save();break
            cost,step,working,validation,h,leak=best;updates.append(step)
            centres,width,degree,c,gain,slow=step
            arrays['centres_'+str(it)]=centres;arrays['coefficients_'+str(it)]=c
            record.update(accepted_exploratory_correction=True,model_target=h,gain=gain,width=width,
                degree=degree,slow_release=slow,actual_terminal_chord_leak=leak,merit=cost,independent=compact(validation))
            save()
        fine=inspect(grids[2],times[2],op,updates);union=combined(working+validation+fine,D)
        retains=op.slow_start and all(s[-1] for s in updates)
        sampled_pass=union['curvature']<=1. and union['ball']<=3.e-8
        result.update(final_union=union,actual_fine=compact(fine),carrier=op.info,exploratory_restoration_steps=len(updates),
            fixed_initial_image=True,material_witness_is_an_absolute_chord_lower=True,
            retained_directed_marked_noncongruence_under_original_embedding_hypotheses=bool(retains and raw['marked_noncongruence']['strict_velocity']),
            all_reported_material_quotients_have_a_sampled_initial_denominator=True,
            sampled_geometry_passed=bool(sampled_pass),original_union=original,
            accepted_physical_updates=int(sampled_pass and (merit(union,D)<merit(original,D) or union['material_lower_over_sampled_D']>=.3)),
            accepted_as_recovered_large_motion=bool(sampled_pass and union['material_lower_over_sampled_D']>=.3),
            complete=True)
    try:run()
    except Exception as exc:result['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:result.get(k) for k in ('parent_run','branch_index','complete','error','exploratory_restoration_steps','accepted_physical_updates',
            'sampled_geometry_passed','final_union','exclusive_scientific_ns')},
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key0 in ('donor','energy','out'):p.add_argument(key0,type=Path)
    args=p.parse_args();main(args.donor,args.energy,args.out)
