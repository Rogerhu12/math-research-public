"""Continue one true R940B finite shell with free nonplanar-ring velocities and full Cartesian acceleration fields."""
import argparse
import json
from pathlib import Path
import numpy as np

import r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve as old
import r940b_tilted_blind_cap_and_curved_tube_physical_two_jets as base
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import (
    Surface,assess,jet_check,actual_jet_usable,pocket)
from r940b_exact_screw_frames_and_full_circle_Gaussian_acceleration import Screw,Moved
from r940b_actual_folded_end_caps_and_independent_tube_shoulder_traces import (
    seeds,cap_read,port_fields,geometry_all_angles as geometry)
from r940b_forced_transverse_Frenet_ring_fields import frenet_data,make_field,Applied
from r940b_coupled_ring_velocities_and_accelerations_on_true_Cartesian_steps import prepare,offers,check
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured,SCIENCE,listify


@measured('global_Fourier_Cartesian_Frenet_velocity_and_acceleration_modes')
def build(surf,tau):
    configurations=((0.,base.L,18,.12),(.30,5.35,21,.16),(3.70,5.05,19,.18))
    bank=[];diagnostics=[]
    for l,h,n,window in configurations:
        knots=np.linspace(l,h,n+1)
        # The six actual material rows around the earlier missed peak become explicit
        # donor circles in the interior band, not duplicate knots at its endpoints.
        if l>3:knots=np.unique(np.r_[knots,4.25,4.391891891891892,4.397058823529411,4.403225806451613,4.72675,4.75])
        data,diag=frenet_data(surf,knots,65,tau)
        cost=[float(np.sum(data[s][2])) for s in (-1,1)]
        sign=-1 if cost[0]<=cost[1] else 1
        diagnostics.append(dict(span=[l,h],preferred_sign=sign,angular_order=65,observations=diag))
        for signed,integrate,acc in ((sign,True,0.),(sign,True,1.),(sign,False,1.),(-sign,True,1.)):
            bank.append(make_field(knots,data,window,signed,integrate,acc))
    return bank,diagnostics


def worst(rows):
    # Last row deliberately oversamples the curvature pocket and has its own cost.
    return max(z['eta'] for z in rows[:-1])


def quality(rows,geo):
    peak=worst(rows)
    return dict(eta=peak,max_radial_ratio=geo['ratio'],ordered_ball_defect=geo['ball_defect'],
        held=geo['held'],D=geo['sampled_D'],partner_margin=geo['partner_margin'],
        grip=geo['fixed_grip'],finite_geometry_passed=geo['passed'])


def acceptance(z,oldz):
    # A partial restoration is explicitly distinguished from a feasible shape step.
    if z['held']<=.3*z['D'] or z['grip']<.2*z['D'] or z['partner_margin']<0:return None
    if z['finite_geometry_passed']:
        if not oldz['finite_geometry_passed'] and z['eta']<=oldz['eta']+.006:return 'restored-measured-geometry'
        if z['eta']<oldz['eta']-2e-6:return 'full-sampled-metric-and-geometry'
    elif not oldz['finite_geometry_passed']:
        if (z['max_radial_ratio']<oldz['max_radial_ratio']-.02 and
            z['ordered_ball_defect']<=max(2e-8,.94*oldz['ordered_ball_defect']) and z['eta']<=oldz['eta']+.002):
            return 'partial-spatial-restoration'
    return None


def main(src,out,run,artifact):
    out.mkdir(parents=True,exist_ok=True)
    current=next(src.rglob('r940b-canonical-hoops-and-screw.npz'))
    summary=json.loads(current.with_name('summary.json').read_text())
    if not summary['complete'] or summary['material']!=base.MATERIAL:
        raise ValueError('requires the actual complete newest screw outcome')
    with np.load(current,allow_pickle=False) as saved:
        q=saved['q'].copy();c=saved['projection_center_and_shape'].copy()
        width=float(saved['width']);cuts=saved['cuts'].copy();screw=saved['control'].copy()
        order=int(saved['order']);radial=int(saved['radial_count'])
        if order!=97 or radial!=94 or str(saved['material'])!=base.MATERIAL:raise ValueError('finite hoop identity mismatch')
    parent_q=q.copy();source=Moved(Surface(q,c,width),Screw(cuts,screw))
    state=dict(material=base.MATERIAL,source_run=run,source_artifact=artifact,
        source_physical_steps=sum(bool(a['spatial']) for a in summary['accepted']),
        source_width=width,source_screw_cuts=cuts,source_screw_controls=screw,source_order=order,source_radial_count=radial,
        accepted=[],rounds=[],complete=False,continuous_metric=False,continuous_reach=False)
    bank=[];co=np.empty(0)
    def save():
        state['exclusive_scientific_ns']=sum(x['exclusive_ns'] for x in SCIENCE.values())
        state['scientific_costs']=SCIENCE
        temp=out/'summary.tmp';temp.write_text(json.dumps(state,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        temp.replace(out/'summary.json')
        data=dict(q=q,parent_q=parent_q,projection_center_and_shape=c,width=width,cuts=cuts,screw=screw,order=order,
                  radial_count=radial,material=base.MATERIAL,coeff=co)
        for i,field in enumerate(bank):
            if field.tag.get('kind') in ('upper-rim','full-shoulder'):
                data['analytic_port_'+str(i)]=json.dumps(field.tag,sort_keys=True)
            else:
                data['radial_'+str(i)]=field.knots;data['Bernstein_Fourier_'+str(i)]=field.controls
                data['tail_'+str(i)]=field.tail;data['order_'+str(i)]=field.n
        np.savez_compressed(out/'r940b-actual-transverse-ring-Cartesian-state.npz',**data)
    try:
        grids=[old.parent.Rule(a,b,c).blocks for a,b,c in ((21,32,.28),(27,48,.15),(32,73,.56),
            (35,89,.31),(38,103,.43),(43,127,.71))]
        t,p=pocket();groups=grids+[[('tube',t,p,base.target(t))]]
        state['inherited_terminal_cap_evidence']=cap_read(source,parent_q)
        state['cap_trials']=[];options=[]
        for name,cq in seeds(parent_q):
            try:
                newbody=Moved(Surface(cq,c,width),Screw(cuts,screw))
                ends=cap_read(newbody,cq);rows=assess(newbody,groups);gcap=geometry(newbody,rows)
                record=dict(name=name,folds=[ends[k]['fold'] for k in ('upper','lower')],caps=ends,
                    rows=rows,geometry=gcap)
                state['cap_trials'].append(record)
                if not all(z['same_terminal_second_form_sign'] for z in ends.values()):continue
                # Prefer the orientation seen in the actual positive-curvature shoulder.
                # The exact sign test concerns the terminal circle; an observed central
                # sign is just a geometry comparison on the candidate being tried.
                contrary=sum(not z['observed_shoulder_sign_compatible'] for z in ends.values())
                merit=max(z['maximum_cap_Gram'] for z in ends.values())
                options.append(((not gcap['passed'],contrary,merit,worst(rows)),name,cq,newbody,record))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                state['cap_trials'].append(dict(name=name,rejected=str(exc)))
        if not options:raise ArithmeticError('no regular reconstructed compatible upper face')
        _,name,q,source,caps=min(options,key=lambda x:x[0])
        state['accepted'].append(dict(name=name,reason=('compatible-terminal-data-and-sampled-geometry'
            if caps['geometry']['passed'] else 'new-terminal-data-measured-geometry-still-open'),
            whole_upper_lower_caps_reconstructed=True,spatial=True,new_material_map=False,
            actual_fold_amplitudes=caps['folds'],actual=quality(caps['rows'],caps['geometry'])))
        save()
        bank,diag=build(source,caps['geometry']['tau']);bank.extend(port_fields());co=np.zeros(len(bank))
        state['ring_observations']=diag;state['space_columns']=[b.tag for b in bank]
        data=prepare(source,bank,groups,caps['geometry']['tau'])
        before=caps['rows'];geom=caps['geometry'];z0=quality(before,geom)
        transport=data.transport.residual(co,True)
        state['initial']=dict(rows=before,geometry=geom,summary=z0,adjacent_ring_displacements=transport)
        save()
        for iteration in range(3):
            diag=check(data,co);rec=dict(iteration=iteration,signed_derivatives=diag,trials=[])
            state['rounds'].append(rec)
            if not any(x['Gram_relative']<2e-4 and x['curvature_relative']<2e-4 for x in diag):
                rec['exit']='signed derivative gate';save();break
            directions,rec['linear_models']=offers(data,co,geom['tau'])
            for j,f in enumerate(bank):
                if f.tag.get('sign')==-1 and f.tag['integrate']:
                    single=np.zeros(len(co));single[j]=.45
                    directions.append(('actual-transverse-field-'+str(j),single))
            shortlist=[]
            for name,d in directions:
                for step in (1.,.5,.25,.125,.0625):
                    trial=co+step*d
                    if not np.all(np.isfinite(trial)) or np.max(abs(trial))>1.6:continue
                    try:
                        actual_transport=data.transport.residual(trial,True)
                    except ArithmeticError as exc:
                        rec['trials'].append(dict(name=name,scale=step,coeff=trial,rejected=str(exc)));continue
                    rows=data.rows(trial);peak=worst(rows);trialcur=geom['tau']*max(r['max_principal'] for r in rows)
                    row=dict(name=name,scale=step,coeff=trial,eta=[r['eta'] for r in rows],old_radius_times_true_curvature=trialcur,
                        adjacent_ring_displacements=actual_transport)
                    rec['trials'].append(row)
                    if peak>z0['eta']+.006:continue
                    if any(actual_transport[k]>transport[k]*1.03+.001 for k in ('Hermite_RMS','Simpson_RMS')):continue
                    shortlist.append((max(0.,trialcur-.985),peak,trial,row,rows))
            ranked=sorted(shortlist,key=lambda a:(a[0],a[1]))[:8]
            ranked+=sorted(shortlist,key=lambda a:(a[1],a[0]))[:4]
            successes=[];seen=set()
            for _,peak,trial,row,rows in ranked:
                key=trial.tobytes()
                if key in seen:continue
                seen.add(key)
                actual=Applied(source,bank,trial);trialgeo=geometry(actual,rows)
                z=quality(rows,trialgeo);row['true_geometry']=trialgeo
                reason=acceptance(z,z0)
                if reason is None:continue
                diffs=jet_check(actual);row['same_field_position_differences']=diffs
                if actual_jet_usable(diffs):
                    priority=0 if z['finite_geometry_passed'] else 1
                    successes.append(((priority,z['eta'] if priority==0 else z['max_radial_ratio']),
                                      trial,row,rows,trialgeo,z,reason))
            if not successes:
                rec['exit']='full physical replay did not accept';save();break
            _,co,row,before,geom,z0,reason=min(successes,key=lambda x:x[0])
            transport=row['adjacent_ring_displacements']
            state['accepted'].append(dict(adjacent_ring_displacements=transport,name=row['name'],scale=row['scale'],coeff=co.copy(),reason=reason,
                spatial=True,new_material_map=False,actual=z0))
            save()
        state.update(final=before,final_geometry=geom,final_adjacent_ring_displacements=transport,complete=True)
    except Exception as exc:
        state['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save()
        print(json.dumps(dict(complete=state['complete'],error=state.get('error'),accepted=state['accepted'],
            initial=state.get('initial',{}).get('summary'),final=state.get('final'),
            final_adjacent_ring_displacements=state.get('final_adjacent_ring_displacements'),final_geometry=state.get('final_geometry'),
            exclusive_scientific_ns=state['exclusive_scientific_ns']),default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('parent',type=Path);parser.add_argument('out',type=Path)
    parser.add_argument('--run',type=int,required=True);parser.add_argument('--artifact',type=int,required=True)
    args=parser.parse_args();main(args.parent,args.out,args.run,args.artifact)
