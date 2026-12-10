"""Resume the saved third physical direction on prefix 0003 at previously untested dyadic gains."""
from pathlib import Path
import hashlib
import json
import numpy as np
from flint import arb, ctx
from joint_period_physical_torus_step import (
    Basis, Frozen, JointTarget, ND, Projector, SH, accepted, context_at, det_margin, digest,
    distances, load_actual, load_world, material, material_ticks, period_record, points,
    preserved, price, quadrature_weights, report, restore_selected_steps, sample_H,
    stats, ticks, unique_rows)


def main():
    ctx.prec=185
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    def read(name):return json.loads((p/name).read_text())
    prefix=[f'accepted_full_period_step_{i:04d}' for i in (1,2,3)]
    record=read(prefix[-1]+'_receipt.json')
    selected=record['trials'][record['chosen']]
    if (record['accepted_history']!=prefix[:2] or selected['gain']!=.125
            or abs(selected['held']['peak']-.3402792065681138)>1e-14):
        raise ArithmeticError('wrong accepted prefix 0003')
    seed,ts,g,old_times=load_world()
    old,_,_,_,_=accepted()
    (half,_,_,_),_,_=load_actual()
    A=Basis(points((97,109),.437),*SH,1)
    prior=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')['material_ticks']
    frozen=Frozen(p,seed,old,half,ts,g,prior)
    inputs=np.load(p/'new_physical_and_material_controls_of_the_integrable_torus_against_the_immutable_product_target.npz')
    quarter=read('the_joint_integrable_world_and_material_step_using_the_frozen_fourth_product_section_target.json')
    if quarter['selected']!=2:raise ArithmeticError('physical ancestor')
    proj=Projector();K=proj.world(half,inputs['selected_ticks'])
    layers=[prior,inputs['material_ticks']];proof=quarter['actual_new_endpoint']
    bridge=read('prices_of_the_genuinely_changed_cartesian_bridges_with_two_released_physical_endpoints.json')
    if bridge['physical_parent']!=digest(K):raise ArithmeticError('bridge source identity')
    if bridge['selected'] is not None:
        arr=np.load(p/'the_changed_torus_bridges_and_both_released_endpoints_with_the_complete_accepted_integer_world_if_any.npz')
        K=arr['selected_full_integer_world'];proof=bridge['accepted_endpoint']
        if digest(K)!=bridge['selected_sha']:raise ArithmeticError('accepted bridge identity')
    if frozen.sha!=bridge['frozen_target']:
        frozen=JointTarget(frozen,p/'full_positive_additive_static_tensor_on_the_accepted_registered_quarter_step.npz',g['astar'],bridge['candidate_joint_target_index'])
    if frozen.sha!=bridge['frozen_target']:raise ArithmeticError('fixed comparison target')
    K,proof,radii=restore_selected_steps(p,prefix,K,layers,proof,proj,frozen.sha,g['locks'].radius)
    original=np.load(p/(prefix[-1]+'_directions.npz'))
    direction=np.load(p/'the_saved_third_finite_period_direction_before_its_physical_line_search.npz')
    dx=direction['direction'];nodes=direction['nodes'];parent=digest(K)
    if (str(direction['physical_parent'])!=parent or str(direction['frozen_target'])!=frozen.sha
            or str(original['world_sha'])!=parent or dx.shape[0]!=len(nodes) or not np.isfinite(dx).all()
            or not 0<float(abs(dx).max())<=.00750001):
        raise ArithmeticError('saved post-0003 direction, world or tensor mismatch')
    q=original['held_material'];times=original['held_time'];gt=original['geometry_time']
    expected=np.unique(np.r_[ts,old_times,(np.arange(93)+.487)/93])
    if not np.array_equal(times,expected):raise ArithmeticError('held material and time grid changed')
    L=np.linalg.inv(np.linalg.cholesky(frozen.at(q)))
    g['BA']=A;g['proof']=proof;g['D']=float(arb(proof['initial_physical_diameter']).upper())
    g['held_quadrature_weights']=quadrature_weights(q,points((53,59),.613))
    gq=unique_rows(np.vstack((g['BG'].x,points((45,53),.591),inputs['actual_hotspots'][:,1:3])))
    wide=dict(g,BG=Basis(unique_rows(np.vstack((gq,points((61,67),.749)))),*SH,2),q=q,Hinv=L)
    hgrid=(39,45);bh=Basis(points(hgrid),*SH,1);H=frozen.period(hgrid)
    hb=selected['period'];base=selected['held']
    weights=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    chosen=None;endpoint=None;trials=[]
    def receipt():
        return dict(accepted_history=prefix,history_initial_diameter_bounds=radii,previous_world_sha=parent,
                    target_sha=frozen.sha,checkpoint_run=48466367215,checkpoint_artifact=16375823735,
                    direction_hash=hashlib.sha256(np.asarray(dx,dtype="<f8").tobytes()).hexdigest(),fixed_held_grid=[len(times),len(q)],period_and_geometry_times=len(gt),
                    base=base,baseline_H=hb,trials=trials,chosen=chosen,endpoint=endpoint)
    for gain in (3/16,3/32,3/64):
        C=ticks(ts,nodes,dx[:,:ND],gain);M=material_ticks(ts,nodes,dx[:,ND:],gain);Y=proj.world(K,C)
        margins=det_margin(M,g['locks'].radius)
        row=dict(gain=gain,margins=margins);trials.append(row)
        if np.min(margins)<=0:continue
        U=sample_H(Y,ts,gt,bh,hgrid)
        hh=[float(distances(U,H).max()),*period_record(U,gt,ts),float(distances(U[-1:],U[0])[0])]
        row['period']=hh
        if hh[0]>=hb[0] or hh[1]>=hb[1] or hh[-1]>hb[-1]+1e-7:
            print('new saved-direction period price',gain,hh,flush=True)
            continue
        next_layers=layers+[M];val=stats(Y,ts,g,next_layers,times,q,A,L)[0];row['held']=val
        print('new saved-direction held spectrum and period',gain,val,hh,flush=True)
        if val['peak']>=base['peak']-1e-7:continue
        end=preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],weights,proof)
        dd=float(arb(end['initial_physical_diameter']).upper())
        signed=[float(arb(a['lower']).lower()) for a in end['signed']]
        actual=dict(wide)
        actual['material_map']=lambda xy,t:material(xy,t,context_at(g,ts,t,next_layers))
        geom=price(Y,ts,gt,actual,())[0];maxgeo=float(geom[:,2:4].max()*dd/g['D'])
        row.update(geometry=maxgeo,diameter=dd,signed=signed,image=end['image_motion'])
        print('new saved-direction shape and macro price',gain,maxgeo,dd,signed,end['image_motion'],flush=True)
        if (np.isfinite(geom).all() and maxgeo<1 and min(signed)>.3 and arb(end['image_motion'])>0):
            chosen=len(trials)-1;endpoint=end
            newtag='accepted_full_period_step_0004'
            np.savez_compressed(o/(newtag+'_directions.npz'),previous_sha=parent,target_sha=frozen.sha,
                                world_sha=digest(Y),selected_ticks=C,material_ticks=M,selected_geometry=geom,
                                nodes=nodes,direction=dx,held_material=q,held_time=times,geometry_time=gt)
            report(o,newtag+'_receipt.json',receipt())
            break
    final=receipt()
    report(o,'new_finite_gains_of_the_saved_third_direction_on_the_two_completed_physical_prefixes.json',final)
    print('actual subsequent direction on the two saved complete prefixes',final,flush=True)


if __name__=='__main__':main()
