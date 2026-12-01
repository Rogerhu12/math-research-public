"""Continue the retained helical terminal field at its actual full-time contact, curvature and metric peaks."""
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
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import frames,direction
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import EndValues
from r938_fit_the_terminal_node_and_adjacent_arcs_after_39_nonlinear_helical_changes import fields
from r938_shared_cartesian_jets_at_the_three_attained_times_of_the_nonlinear_helical_shell import WholePath,select_centers,time_weights
from r938_directional_slabs_on_the_full_helical_image_and_strict_moving_material_pairs import EndProof


def receiver(path,pin):
    if path.stat().st_size!=pin['bytes']:raise ValueError('different parent archive size')
    with path.open('rb') as stream:
        if hashlib.file_digest(stream,'sha256').hexdigest()!=pin['sha256']:raise ValueError('different official parent ZIP')
    with zipfile.ZipFile(path) as archive:
        names=[n for n in archive.namelist() if Path(n).name=='state.json']
        if len(names)!=1:raise ValueError('expected one full terminal state')
        rec=json.loads(archive.read(names[0]))
    q=np.asarray(rec['terminal_cartesian_controls'])
    if (rec['identity']!=pin['identity'] or rec['terminal_sha256']!=digest(q) or digest(q)!=pin['q']
        or rec['working_retained']!=pin['accepted'] or rec['total_exclusive_ns']!=pin['exclusive_ns']
        or rec['trials']!=pin['trials'] or rec['cursor']!=pin['cursor']):
        raise ValueError('different terminal shape, parent history or scientific receipt')
    return rec,q


def main():
    p=argparse.ArgumentParser()
    for name in ('request','parent','grid','endpoint','out'):p.add_argument(name,type=Path)
    a=p.parse_args();cfg=json.loads(a.request.read_bytes());a.out.mkdir(exist_ok=True,parents=True)
    donor,old=receiver(a.parent,cfg['parent'])
    grid,_=receive(a.grid,cfg['grid_ancestor'])
    _,original=receive(a.endpoint,cfg['nonlinear_endpoint_parent'])
    cert=donor['strict_endpoints'][-1]
    if (donor['grid_ancestor']!=cfg['grid_ancestor'] or donor['nonlinear_endpoint_parent']!=cfg['nonlinear_endpoint_parent']
        or donor['parent']!=cfg['nonlinear_39'] or donor['edge_sha256']!=cfg['nonlinear_39']['edges']
        or donor['node_sha256']!=cfg['nonlinear_39']['q'] or cert['registered_material_lower']!=cfg['paid_material_lower']
        or cert['initial_diameter_upper']!=cfg['paid_initial_upper'] or not cert['material_proved']):
        raise ValueError('different underlying nonlinear path, initial material or endpoint certificate')
    stamp=time.perf_counter_ns();admin=0;fees={};stack=[];history=[];reports=[]
    oldrows=donor['unchanged_observations']+donor['changed_region_observations'];observed={}
    trial_count=accepted=0;centers=[];q=None;cover=None;pair=None
    geomnodes=np.asarray(donor['time_nodes']);nodes=np.asarray(donor['node_coefficients'])
    flow=np.asarray(donor['nonlinear_time_controls']);windows=cfg['time_supports'];tau=cfg['radius']
    if (tuple(grid['time_nodes'])!=tuple(geomnodes) or digest(nodes)!=donor['node_sha256']
        or digest(flow)!=donor['edge_sha256'] or np.any(nodes[0]) or np.any(nodes[:,-6:])
        or Fraction(str(tau))<Fraction(cfg['paid_initial_upper'])/10):
        raise ValueError('reference data, physical position path or sufficient reach radius changed')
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
            rec=dict(identity=cfg['identity'],parent=cfg['parent'],status=status,radius=tau,
                     inherited_node_sha256=donor['node_sha256'],inherited_edges_sha256=donor['edge_sha256'],
                     inherited_terminal_sha256=digest(old),time_nodes=geomnodes.tolist(),physical_clock=donor['physical_clock'],
                     initial_metric=donor['initial_metric'],grids=cfg['grids'],fresh_centers=centers,
                     time_supports=windows,support_radius=cfg['support_radius'],controls=None if q is None else q.tolist(),
                     coefficient_sha256=None if q is None else digest(q),history=history,reports=reports,
                     current_observations=list(observed.values()),strict_material=pair,full_terminal=cover,
                     working_retained=accepted,trials=trial_count,cursor=len(history),cost_ns=costs,
                     total_exclusive_ns=sum(costs.values()),continuous_solution=False)
            path=a.out/'state.tmp';path.write_text(json.dumps(rec,allow_nan=False)+'\n');os.replace(path,a.out/'state.json');return rec
        return io(write)
    try:
        centers=pay('infer_support_centers_from_both_returned_grids_at_three_different_physical_times',
                    lambda:select_centers(oldrows,cfg['centers']))
        pair_labels=cert['material_pair'];hot=set(map(tuple,donor['localized_cartesian_jet_centers']))|set(centers)|set(map(tuple,pair_labels))
        for row in grid['selected']+grid['independent']:
            for lab in (row['gram_peak'][0],row['minimum'][0],row['component'][0],row['curvature'][1],*row['balls'][1:3]):
                hot.add(tuple(lab))
        end=original[len(REFERENCE_TIMES)-1];pose=donor['registered_pose']
        def create_shells():
            out=[]
            for i,n in enumerate(cfg['grids']):
                m=CartesianPath(n,'helix',hot,independent=bool(i))
                m.receive_endpoint(end,tuple(donor['phase_seed']),tuple(donor['angle_phases']),tau)
                m.set_path(end,np.asarray(pose['rotation']),np.asarray(pose['translation']),geomnodes)
                install(m,donor['localized_cartesian_jet_centers'],donor['jet_support_radius'])
                install_pose_fields(m);m.select(0.)
                if m.nvar!=nodes.shape[1]:raise ValueError('retained Cartesian field width differs')
                s=WholePath(m,end,dict(donor,radius=tau),nodes)
                s.restore(donor,old,centers,cfg['support_radius'],windows,tau,pair_labels);out.append(s)
            return out
        shells=pay('material_grids_fixed_initial_metric_and_all_inherited_nonlinear_nodes_edges_and_terminal_shape',create_shells)
        q=np.zeros((len(windows),shells[0].B.shape[2],3))
        keys={(int(r['edge']),float(r['fraction'])) for r in oldrows}
        for e in range(len(flow)):
            for h in (.3,.7):
                t=float(physical_time_for(geomnodes,interval_time(geomnodes[e],geomnodes[e+1],h)))
                if np.any(time_weights(t,windows)):keys.add((e,h))
        allkeys=[(i,e,h) for i in range(len(shells)) for e,h in sorted(keys)]
        def observe(c,selection,active=None):
            out={};cuts=[]
            for i,e,h in selection:
                row,terms=shells[i].observe(e,h,c,active);out[i,e,h]=dict(row,grid_index=i);cuts.extend(terms)
            return out,cuts
        observed,_=pay('both_complete_material_grids_at_all_inherited_times_and_new_independent_interior_times',
                       lambda:observe(q,allkeys))
        def endmodel():
            model=EndValues(shells[0].mesh,donor,end,nodes[-1],frames(donor['localized_cartesian_jet_centers']),
                            frames(donor['new_cartesian_centers']),donor['new_support_radius'])
            return EndProof(model,old,frames(centers),cfg['support_radius'],cert)
        proof=pay('recover_actual_finite_endpoint_position_expression_and_the_two_strict_chord_labels',endmodel)
        pair=pay('outward_achieved_material_chord_at_initial_shape',lambda:proof.amplitudes(q[-1]))
        if not pair['material_proved']:raise ArithmeticError('strict material amplitude was not recovered')
        baseline=fields(list(observed.values()));reports.append(baseline);save('restored both grids and original material chord')
        affected=[[k for k,r in observed.items() if time_weights(r['physical_time'],windows)[j]>0.] for j in range(len(windows))]
        first=np.maximum(np.asarray(baseline['values'][:3]),1.e-9)
        start=time.monotonic()
        for k in range(cfg['visits']):
            if time.monotonic()-start>=cfg['search_seconds']:break
            j=k%len(windows);active=affected[j]
            before=fields(list(observed.values()));near=fields([observed[v] for v in active])
            scales=np.maximum(np.asarray(near['values'][:3]),1.e-8)
            _,cuts=pay('actual_cartesian_principal_contact_and_metric_derivatives_in_one_full_spacetime_support',
                       lambda:observe(q,active,j))
            family=(2,1,0)[j]
            proposal,info=pay('balanced_affine_cartesian_direction_at_the_actual_moving_time_and_both_ball_orders',
                lambda:direction(cuts,scales,cfg['trust'][(k//len(windows))%len(cfg['trust'])],family,
                                 .3*float(proof.d0)))
            event=dict(visit=k,active=j,target_family=family,direction=info,attempts=[])
            history.append(event);taken=False
            if proposal is not None and np.any(proposal):
                for f in cfg['fractions']:
                    trial_count+=1;v=q.copy();v[j]+=f*proposal
                    try:
                        # Earlier compact changes vanish at both endpoints. At a moving endpoint
                        # the exact same pair is reevaluated before the expensive shell observer.
                        receipt=pair if j!=len(windows)-1 else pay('outward_trial_material_pair',lambda:proof.amplitudes(v[-1]))
                        if not receipt['material_proved']:
                            event['attempts'].append(dict(fraction=f,retained=False,material=receipt));continue
                        changed,_=pay('true_shape_retest_on_both_grids_throughout_affected_time_support',
                                      lambda:observe(v,active))
                        joined={**observed,**changed};after=fields(list(joined.values()))
                        local=fields(list(changed.values()));goal=np.array(local['values'][:3])/scales
                        globalvalues=np.array(after['values'][:3]);beforevalues=np.array(before['values'][:3])
                        valid=(goal[family]<1.-1.e-8 and np.sum(goal)<3. and np.all(globalvalues<=1.015*first)
                              and np.max(globalvalues/first)<=np.max(beforevalues/first)+.001
                              and not any(r['coincidences'] for r in changed.values()))
                        event['attempts'].append(dict(fraction=f,retained=bool(valid),actual=after,local=local,material=receipt))
                        if valid:
                            q=v;pair=receipt;observed=joined;reports.append(after)
                            accepted+=1;taken=True;break
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                        event['attempts'].append(dict(fraction=f,retained=False,error=repr(exc)))
            event['retained']=taken;save('full finite attempt and changed material/time rows saved')
        def final_cover():
            s=shells[0];_,_,Y,_=s.at(len(flow)-1,1.)
            points=Y[:,0]+s.B[:,0]@q[-1]
            return proof.endpoint_cover(q[-1],points,cfg['diameter_slab_target'],cfg['maximum_boxes'],cfg['cover_seconds'])
        cover=pay('whole_terminal_material_directional_slab_cover_and_pending_frontier',final_cover)
        out=save('completed horizon')
        io(lambda:print('R938_HELIX_THREE_TIMES',json.dumps(dict(working=accepted,cursor=len(history),trials=trial_count,
            q=out['coefficient_sha256'],exclusive_ns=out['total_exclusive_ns'],current=reports[-1],material=pair,
            image={k:v for k,v in cover.items() if k not in ('frontier','slab_centers')})),flush=True))
    except BaseException as exc:
        save('actual exception '+repr(exc));raise

if __name__=='__main__':main()
