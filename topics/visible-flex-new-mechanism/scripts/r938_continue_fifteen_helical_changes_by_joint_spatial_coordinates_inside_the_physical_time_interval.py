"""Fit joint spatial and material columns strictly between two retained helical endpoint fields."""
import argparse
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import time
import zipfile
import numpy as np
from r938_continue_the_101_change_helical_sphere_by_nonlinear_time_arcs_and_shared_cartesian_nodes import receive,digest
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import CartesianPath,REFERENCE_TIMES,interval_time,physical_time_for
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import install
from r938_proper_tangent_rotations_and_independent_refinement_of_the_complete_helical_keyframes import install_pose_fields
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import frames
from r938_fit_the_terminal_node_and_adjacent_arcs_after_39_nonlinear_helical_changes import fields
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import EndValues
from r938_shared_cartesian_jets_at_the_three_attained_times_of_the_nonlinear_helical_shell import select_centers
from r938_directional_slabs_on_the_full_helical_image_and_strict_moving_material_pairs import EndProof
from r938_continue_the_twenty_terminal_updates_at_the_physical_contact_curvature_and_metric_maxima import receiver
from r938_time_local_affine_spatial_coordinates_and_independent_material_disks_of_the_nonlinear_helical_shell import (
    SpatialPath,weights,choose_direction)
from r938_continued_outward_directional_widths_on_the_unchanged_complete_helical_endpoint import continue_cover


def receive15(path,pin,previous,old20):
    if path.stat().st_size!=pin['bytes']:raise ValueError('different 15-change archive size')
    with path.open('rb') as stream:
        if hashlib.file_digest(stream,'sha256').hexdigest()!=pin['sha256']:raise ValueError('different official parent ZIP')
    with zipfile.ZipFile(path) as archive:
        names=[n for n in archive.namelist() if Path(n).name=='state.json']
        if len(names)!=1:raise ValueError('expected one full terminal state')
        rec=json.loads(archive.read(names[0]))
    q=np.asarray(rec['controls'])
    if (rec['identity']!=pin['identity'] or digest(q)!=pin['q'] or rec['coefficient_sha256']!=pin['q']
        or rec['working_retained']!=pin['accepted'] or len(rec['history'])!=pin['cursor']
        or rec['cursor']!=pin['cursor'] or rec['trials']!=pin['trials']
        or rec['total_exclusive_ns']!=pin['exclusive_ns'] or sum(rec['cost_ns'].values())!=pin['exclusive_ns']
        or rec['inherited_node_sha256']!=previous['node_sha256'] or rec['inherited_edges_sha256']!=previous['edge_sha256']
        or rec['inherited_terminal_sha256']!=digest(old20) or len(rec['reports'])!=pin['accepted']+1):
        raise ValueError('different state, coefficients, complete nonlinear parent or scientific receipt')
    return rec,q


def report_paid(donor):
    hist=donor['history'];groups=[]
    for j,window in enumerate(donor['time_supports']):
        rows=[r for r in hist if r['active']==j]
        groups.append(dict(window=window,visits=len(rows),trials=sum(len(r['attempts']) for r in rows),
                           working=sum(bool(r['retained']) for r in rows)))
    print('R938_PAID_FIFTEEN_WINDOW_BASELINE',json.dumps(dict(
        same_radius=donor['radius'],same_grids=donor['grids'],initial=donor['reports'][0],
        final=donor['reports'][-1],windows=groups,original_operation_costs_ns=donor['cost_ns'],
        per_window_exclusive_ns=None,original_total_ns=donor['total_exclusive_ns'])),flush=True)


def main():
    parser=argparse.ArgumentParser()
    for name in ('request','parent','prior20','grid','endpoint','out'):parser.add_argument(name,type=Path)
    a=parser.parse_args();cfg=json.loads(a.request.read_bytes());a.out.mkdir(exist_ok=True,parents=True)
    donor,old20=receiver(a.prior20,cfg['prior20']);donor15,old15=receive15(a.parent,cfg['parent'],donor,old20)
    grid,_=receive(a.grid,cfg['grid_ancestor']);_,original=receive(a.endpoint,cfg['nonlinear_endpoint_parent'])
    tau=cfg['radius'];cert=donor['strict_endpoints'][-1];pair=donor15['strict_material']
    frontier=donor15['full_terminal']
    if (donor15['parent']!=cfg['prior20'] or donor15['radius']!=tau or donor15['initial_metric']!=donor['initial_metric']
        or cfg['grids']!=donor15['grids'] or donor['grid_ancestor']!=cfg['grid_ancestor']
        or donor['nonlinear_endpoint_parent']!=cfg['nonlinear_endpoint_parent'] or donor['parent']!=cfg['nonlinear_39']
        or pair['registered_material_lower']!=cfg['paid_material_lower'] or pair['initial_upper']!=cfg['paid_initial_upper']
        or cert['material_pair']!=pair['material_pair'] or not pair['material_proved']
        or (frontier['visited'],frontier['contained'],frontier['pending'],frontier['depth'])!=(68000,24882,21308,17)
        or frontier['target']!='9/10' or Fraction(str(tau))<Fraction(cfg['paid_initial_upper'])/10):
        raise ValueError('different fixed initial metric, target radius, endpoint or pending directional cover')
    report_paid(donor15)
    stamp=time.perf_counter_ns();admin=0;fees={};stack=[]
    geomnodes=np.asarray(donor['time_nodes']);nodes=np.asarray(donor['node_coefficients']);flow=np.asarray(donor['nonlinear_time_controls'])
    if tuple(grid['time_nodes'])!=tuple(geomnodes) or digest(nodes)!=donor['node_sha256'] or digest(flow)!=donor['edge_sha256']:
        raise ValueError('different nonlinear helical time expression')
    rows15=donor15['current_observations'];windows=np.asarray(cfg['time_supports'])
    centers=[];q=None;history=[];reports=[];observed={};accepted=trials=0;cover=None
    def io(fn):
        nonlocal admin
        t=time.perf_counter_ns()
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-t;admin+=dt
            if stack:stack[-1]+=dt
    def pay(key,fn):
        t=time.perf_counter_ns();stack.append(0)
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-t;fees[key]=fees.get(key,0)+dt-stack.pop()
            if stack:stack[-1]+=dt
    def save(status):
        costs=dict(fees);costs['remaining_numerical_control']=max(0,time.perf_counter_ns()-stamp-admin-sum(costs.values()))
        def write():
            rec=dict(identity=cfg['identity'],parent=cfg['parent'],prior20=cfg['prior20'],status=status,
                     initial_metric=donor['initial_metric'],physical_clock=donor['physical_clock'],radius=tau,
                     inherited_node_sha256=donor['node_sha256'],inherited_edge_sha256=donor['edge_sha256'],
                     inherited_20_terminal_sha256=digest(old20),inherited_15_controls_sha256=digest(old15),
                     time_supports=windows.tolist(),support_radius=cfg['support_radius'],fresh_centers=centers,
                     grids=cfg['grids'],controls=None if q is None else q.tolist(),coefficient_sha256=None if q is None else digest(q),
                     reports=reports,history=history,current_observations=list(observed.values()),working_retained=accepted,
                     trials=trials,cursor=len(history),total_exclusive_ns=sum(costs.values()),cost_ns=costs,
                     strict_material=pair,full_terminal=cover,continuous_solution=False)
            tmp=a.out/'state.tmp';tmp.write_text(json.dumps(rec,allow_nan=False)+'\n');os.replace(tmp,a.out/'state.json');return rec
        return io(write)
    try:
        centers=pay('collect_actual_fifteen_change_labels_from_both_grids',lambda:select_centers(rows15,cfg['centers']))
        hot=set(map(tuple,donor['localized_cartesian_jet_centers']))|set(map(tuple,donor15['fresh_centers']))|set(centers)
        hot.update(map(tuple,pair['material_pair']))
        for r in grid['selected']+grid['independent']:
            for lab in (r['gram_peak'][0],r['minimum'][0],r['component'][0],r['curvature'][1],*r['balls'][1:3]):
                hot.add(tuple(lab))
        end=original[len(REFERENCE_TIMES)-1];pose=donor['registered_pose']
        def create():
            shells=[]
            for i,n in enumerate(cfg['grids']):
                m=CartesianPath(n,'helix',hot,independent=bool(i))
                m.receive_endpoint(end,tuple(donor['phase_seed']),tuple(donor['angle_phases']),tau)
                m.set_path(end,np.asarray(pose['rotation']),np.asarray(pose['translation']),geomnodes)
                install(m,donor['localized_cartesian_jet_centers'],donor['jet_support_radius']);install_pose_fields(m);m.select(0.)
                if m.nvar!=nodes.shape[1]:raise ValueError('different inherited material columns')
                shell=SpatialPath(m,end,dict(donor,radius=tau),nodes)
                shell.restore(donor,old20,donor15['fresh_centers'],donor15['support_radius'],donor15['time_supports'],tau,pair['material_pair'])
                shell.install_spatial(old15,centers,cfg['support_radius'],windows);shells.append(shell)
            return shells
        shells=pay('restore_both_full_material_grids_and_current_spatial_cartesian_columns',create)
        q=np.zeros((len(windows),shells[0].width,3))
        keys={(int(r['edge']),float(r['fraction'])) for r in rows15}
        def add_physical(target):
            node_times=np.asarray([physical_time_for(geomnodes,v) for v in geomnodes])
            e=int(np.clip(np.searchsorted(node_times,target,side='right')-1,0,len(node_times)-2))
            lo,hi=0.,1.
            for _ in range(46):
                h=(lo+hi)/2.
                t=physical_time_for(geomnodes,interval_time(geomnodes[e],geomnodes[e+1],h))
                if t<target:lo=h
                else:hi=h
            keys.add((e,(lo+hi)/2))
        for c,r in windows:
            for t in (c-.47*r,c,c+.47*r):add_physical(t)
        allkeys=[(i,e,h) for i in range(len(shells)) for e,h in sorted(keys)]
        def measure(value,selected,derivatives=False):
            out={};cuts=[]
            for i,e,h in selected:
                row,delta=shells[i].observe(e,h,value,derivatives);out[i,e,h]=dict(row,grid_index=i);cuts.extend(delta)
            return out,cuts
        observed,_=pay('two_full_grids_all_attained_parent_times_and_new_physical_sections',lambda:measure(q,allkeys))
        reports.append(fields(list(observed.values())));save('initially restored real nonlinear field')
        active=[key for key,row in observed.items() if np.any(weights(row['physical_time'],windows))]
        start=time.monotonic()
        for k in range(cfg['visits']):
            if time.monotonic()-start>cfg['search_seconds']:break
            family=(0,2,1)[k%3]
            before=fields(list(observed.values()));scales=np.maximum(np.asarray(before['values'][:3]),1.e-10)
            norm=(lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0])
            # Different physical times/grid points contribute to each peak. Keep
            # all observations for every true full-field acceptance below.
            train=set()
            for i in range(len(shells)):
                for f in norm:
                    ranked=sorted((x for x in active if x[0]==i),key=lambda x:f(observed[x]),reverse=True)
                    train.update(ranked[:cfg['time_peaks']])
            _,cuts=pay('current_complete_spatial_coordinate_and_material_disk_differentials',lambda:measure(q,sorted(train),True))
            step,info=pay('joint_multitime_spatial_affine_and_independent_local_shape_minimax',
                lambda:choose_direction(cuts,scales,cfg['trust'][(k//3)%len(cfg['trust'])],family,cfg['column_limit']))
            event=dict(visit=k,family=family,direction=info,attempts=[],retained=False)
            history.append(event)
            if step is not None and np.any(step):
                for fraction in cfg['fractions']:
                    trials+=1;trial=q+fraction*step
                    try:
                        updates,_=pay('nonlinear_full_shape_all_affected_sections_both_grids_and_true_integrated_contacts',
                                      lambda:measure(trial,active))
                        joined={**observed,**updates};after=fields(list(joined.values()))
                        ratio=np.array(after['values'][:3])/scales
                        ok=(np.max(ratio)<=1.+2.e-13 and ratio[family]<1.-1.e-9
                            and not any(r['coincidences'] for r in updates.values()))
                        event['attempts'].append(dict(fraction=fraction,retained=bool(ok),full=after))
                        if ok:
                            q=trial;observed=joined;reports.append(after);accepted+=1;event['retained']=True;break
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                        event['attempts'].append(dict(fraction=fraction,retained=False,error=repr(exc)))
            save('three global peaks retested and joint physical step saved')
        def run_cover():
            model=EndValues(shells[0].mesh,donor,end,nodes[-1],frames(donor['localized_cartesian_jet_centers']),
                            frames(donor['new_cartesian_centers']),donor['new_support_radius'])
            proof=EndProof(model,old20,frames(donor15['fresh_centers']),donor15['support_radius'],cert)
            if proof.amplitudes(old15[-1])!=pair:raise ValueError('unchanged endpoint has a different witness')
            return continue_cover(proof,old15[-1],frontier,cfg['maximum_boxes'],cfg['cover_seconds'],
                                  cfg['fallback_width'],checkpoint)
        def checkpoint(value):
            nonlocal cover
            cover=value;save('continued terminal material frontier')
        cover=pay('new_width_bounds_only_on_the_inherited_unresolved_endpoint_boxes',run_cover)
        result=save('completed horizon')
        io(lambda:print('R938_HELIX_FIFTEEN_CONTINUED',json.dumps(dict(working=accepted,cursor=len(history),trials=trials,
            q=result['coefficient_sha256'],exclusive_ns=result['total_exclusive_ns'],initial=reports[0],current=reports[-1],
            material=pair,image={k:v for k,v in cover.items() if k not in ('slab_centers','frontier','fallback_certified_on_frontier')})),flush=True))
    except BaseException as exc:
        save('actual exception '+repr(exc));raise

if __name__=='__main__':main()
