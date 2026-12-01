"""Repair the returned stable and wider bodies with three genuine physical differences and free global XYZ controls."""
import argparse
import json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from r940c_restore_the_actual_two_wide_spatial_bodies_and_their_native_contact_labels import ID
from r940c_restore_every_kept_and_measured_wider_position_after_the_material_plane_sweeps import returned
from r940c_fit_the_actual_cartesian_second_jet_at_tangency_to_a_moving_material_plane import near_tangency_offers
from r940c_three_independent_physical_differences_at_the_two_ordered_contact_neighborhoods import fit as atlas_fit
from r940c_finite_physical_repairs_with_both_material_endpoints_and_the_whole_initial_diameter import directions as protected
from r940c_coupled_macroscopic_positions_and_physical_two_jets_on_the_returned_marker_spheres import Family
from r940c_cover_the_three_marker_curves_of_the_same_coupled_macroscopic_spatial_position import Rims
from r940c_observe_the_two_macro_positions_on_all_original_material_sites_and_actual_phase_partners import Rule,audit
from r940c_coupled_cartesian_control_of_macro_bends_curvature_and_unlabelled_chords import records,operators,preview
from r940c_continue_the_actual_strong_force_return_with_timed_cartesian_hermite_corrections import SCIENCE,STACK,measured,listify


TRAIN=(37,96,.693,12)
CHECK=(59,120,.557,15)
HELD=(85,168,.379,21)


def loss(z):
    h=z['analytic_D_upper'];x=z['full_image_chord_lower']/h
    return (np.log1p(z['eta'])+1.3*np.log1p(max(0.,z['curvature']-1.))
            +12.*np.log1p(100*max(0.,z['ball'])/z['D']**2)
            +5.*max(0.,.3-z['material_lower_over_D_upper'])+4.*max(0.,.02-x))


def improvement(a,b):
    if a['material_lower_over_D_upper']>=.3 and b['material_lower_over_D_upper']<.3:return False
    if a['full_image_chord_lower']>0. and b['full_image_chord_lower']<=0.:return False
    if a['curvature']<=1.+1.e-10 and b['curvature']>1.+1.e-10:return False
    if a['ball']<=1.e-10 and b['ball']>1.e-10:return False
    return loss(b)<loss(a)-1.e-10


def solve(args):
    folder=args.output;folder.mkdir(parents=True,exist_ok=True)
    phase=dict(fixed_metric=ID,parent_run=args.parent_run,parent_artifact=args.parent_artifact,
               parent_sha256=args.parent_digest,complete=False,continuous_solution=False,branches=[],
               same_physical_field_for_all_quantities=True,new_material_maps=0)
    arrays={};timer={};dirty=False
    def save():
        nonlocal dirty
        frame=STACK[-1] if STACK else None;now=perf_counter_ns()
        try:
            tail=max(0,now-timer['at']-frame[0]) if frame is not None and frame is timer.get('frame') else 0
            phase['science']=SCIENCE
            phase['new_exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())+tail
            if dirty:
                tmp=folder/'coeff.tmp.npz';np.savez_compressed(tmp,**arrays);tmp.replace(folder/'three-physical-differences-and-free-cartesian-fields.npz');dirty=False
            f=folder/'summary.tmp';f.write_text(json.dumps(phase,default=listify,allow_nan=False,separators=(',',':'))+'\n')
            f.replace(folder/'summary.json')
        finally:
            if frame is not None:frame[0]+=perf_counter_ns()-now
    @measured('C_actual_three_independent_physical_differences_common_weights_and_material_retaining_whole_body_step')
    def work():
        nonlocal dirty
        timer.update(at=perf_counter_ns(),frame=STACK[-1])
        P,old,branches,family,sites,bodies=returned(args.sweep,args.coupled,args.marker,args.older,args.reference,Family)
        phase.update(parent_new_exclusive_ns=old['new_exclusive_scientific_ns'],
                     donor_histories=[dict(index=b['index'],marker_updates=b['updates_on_this_branch'],
                         coupled_updates=len(next(r for r in old['branches'] if r['parent_index']==b['index'])['accepted']),
                         received_array=bodies[i]['kept_array'],wider_array=bodies[i]['wider_array']) for i,b in enumerate(branches)],
                     geometry=family.spec(),number_of_affine_position_columns=family.size,previous_phases=len(sites.frames),
                     fitting_rules=(TRAIN,CHECK),held_rule=HELD)
        def rims(k):
            a=Rims(P,family,0.,k)
            return [(a,Rims(P,family,t,k)) for t in (np.pi,.6*np.pi,1.4*np.pi,.32*np.pi)]
        small=rims(96);dense=rims(208)
        readers=[]
        try:
            readers.extend((Rule(P,TRAIN),Rule(P,CHECK)))
            jobs=[]
            for i,body in enumerate(bodies):
                jobs.append((i,'stable',body['kept_array'],body['c']))
                if not np.array_equal(body['c'],body['wider']):
                    jobs.append((i,'wider',body['wider_array'],body['wider']))
            for i,role,received_key,c0 in jobs:
                branch=branches[i];tag=str(branch['index'])+'_'+role
                other=bodies[1-i]['c'];wide=bodies[i]['wider']
                arrays[tag+'_source']=c0;dirty=True
                rec=dict(parent_index=branch['index'],physical_lineage=role,received_physical_array=received_key,complete=False,accepted=[],candidates=[],previews=[])
                phase['branches'].append(rec)
                base=audit(readers,sites,family,c0,small);rec['base']=base;save()
                model=records(readers[0],sites,family,c0)
                # The unrestricted joint Cartesian direction is paid on this new physical field and grid.
                cones,ls=operators(model[1],model[0],len(c0));del cones
                limit=np.r_[np.ones(family.cut),np.full(180,.12)]
                ls=ls/max(1.,np.max(abs(ls)/limit))
                choices=[('joint_tangent_and_curvature',ls),('larger_physical_field',wide-c0),
                         ('other_true_macroscopic_body',other-c0)]
                fold,fold_report=near_tangency_offers(family,c0,model[1],model[0],i)
                atlas,atlas_report=atlas_fit(family,c0,model[1],model[0],i,wide)
                choices.extend(fold);choices.extend(atlas)
                # The constant weights give an exact received finite bend; varying weights
                # and the 180 Cartesian columns move the entire position in subsequent offers.
                for v,(source,_) in enumerate(family.variants):
                    d=np.zeros_like(c0)
                    d[:family.cut].reshape(family.count,3,10)[len(branches)+v,0]=1.
                    choices.append(('finite_bend_variant_'+str(v),d))
                constrained,report=protected(family,c0,choices,model)
                choices.extend(constrained)
                rec.update(tangencies=fold_report,three_difference_targets=atlas_report,
                           material_retaining_finite_physical_steps=report)
                save()
                trials=[]
                for name,v in choices:
                    if not np.all(np.isfinite(v)) or not np.any(v):continue
                    if name=='joint_tangent_and_curvature':
                        maximum=np.r_[np.full(family.cut,1.),np.full(180,.10)]
                        v=v/max(1.,np.max(abs(v)/maximum))
                    for w in (.07,.27,.62,1.):
                        try:r=preview(family,c0,w*v,model)
                        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                            rec['previews'].append(dict(name=name,gain=w,error=str(err)));continue
                        k=len(trials);trials.append((name,w,c0+w*v,r))
                        rec['previews'].append(dict(index=k,name=name,gain=w,observed=r))
                del model
                if not trials:
                    rec['complete']=True;save();continue
                # Each offer comes from one entire position. A separated image from one
                # candidate is never transferred to the material amplitudes of another.
                chosen=list(dict.fromkeys((min(range(len(trials)),key=lambda k:loss(trials[k][3])),
                    min(range(len(trials)),key=lambda k:(loss(trials[k][3])
                        -2.*min(.3,trials[k][3]['material_lower_over_D_upper'])
                        -4.*min(.08,trials[k][3]['full_image_chord_lower']/trials[k][3]['analytic_D_upper']))))))
                def wide_order(item):
                    r=item[3];m=r['material_lower_over_D_upper']
                    return (m<.3,max(0.,.3-m),loss(r))
                chosen=list(dict.fromkeys([*chosen,min(range(len(trials)),key=lambda k:wide_order(trials[k]))]))
                rec['shortlist']=chosen;save()
                for k in chosen:
                    name,w,c,r=trials[k]
                    try:z=audit(readers,sites,family,c,small)
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                        rec['candidates'].append(dict(index=k,error=str(err)));save();continue
                    key=tag+'_candidate_'+str(k);arrays[key]=c;dirty=True
                    rec['candidates'].append(dict(index=k,name=name,gain=w,array=key,measurement=z,
                                                 finite_improvement=improvement(base,z)))
                    save()
                valid=[v for v in rec['candidates'] if 'measurement' in v]
                if valid:
                    best=min(valid,key=lambda v:(not v['finite_improvement'],loss(v['measurement'])))
                    held=Rule(P,HELD)
                    try:
                        rules=[*readers,held]
                        previous=audit(rules,sites,family,c0,dense);rec['held_source']=previous;save()
                        z=audit(rules,sites,family,arrays[best['array']],dense)
                        rec['held']=dict(array=best['array'],index=best['index'],measurement=z,
                                        finite_improvement=improvement(previous,z))
                        if improvement(previous,z):
                            rec['accepted'].append(dict(index=best['index'],array=best['array']))
                        save()
                        wide=min(valid,key=lambda v:wide_order((None,None,None,v['measurement'])))
                        if wide['array']==best['array']:
                            measured=z
                        else:
                            measured=audit(rules,sites,family,arrays[wide['array']],dense)
                        rec['independent_larger_motion_proposal']=dict(array=wide['array'],index=wide['index'],
                            measurement=measured,accepted_as_stable=any(v['array']==wide['array'] for v in rec['accepted']),
                            directed_image_or_complete_reach=False)
                        save()
                    finally:held.close()
                rec['complete']=True;save()
            phase['complete']=True
        finally:
            for reader in readers:reader.close()
    try:work()
    except Exception as err:phase['error']=type(err).__name__+' '+str(err);raise
    finally:
        save()
        print(json.dumps(dict(complete=phase['complete'],new_exclusive_ns=phase['new_exclusive_scientific_ns'],
            branches=[dict(donor=r['parent_index'],role=r['physical_lineage'],accepted=r['accepted'],larger_motion={k:r.get('independent_larger_motion_proposal',{}).get('measurement',{}).get(k)
                for k in ('eta','curvature','ball','material_lower_over_D_upper','full_image_chord_lower','named_rim_gap')},
            returned={k:r.get('held',{}).get('measurement',{}).get(k)
                for k in ('eta','curvature','ball','D','material_lower_over_D_upper','full_image_chord_lower','named_rim_gap')})
                for r in phase['branches']]),default=listify,allow_nan=False,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('sweep','coupled','marker','older','reference','output'):p.add_argument(key,type=Path)
    p.add_argument('--parent-run',type=int,required=True);p.add_argument('--parent-artifact',type=int,required=True)
    p.add_argument('--parent-digest',required=True);solve(p.parse_args())
