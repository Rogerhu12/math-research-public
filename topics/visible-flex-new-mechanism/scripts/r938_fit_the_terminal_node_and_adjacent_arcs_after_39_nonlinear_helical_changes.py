"""Change the full terminal shape and its neighboring nonlinear helical arcs from the actual 39-update field."""
import argparse
import hashlib
import json
import os
from fractions import Fraction
from pathlib import Path
import time
import numpy as np
from r938_continue_the_101_change_helical_sphere_by_nonlinear_time_arcs_and_shared_cartesian_nodes import receive,digest
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import (
    CartesianPath,REFERENCE_TIMES,bracket,interval_time,physical_time_for)
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import install
from r938_proper_tangent_rotations_and_independent_refinement_of_the_complete_helical_keyframes import install_pose_fields
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import (
    frames,choose_centers,TerminalArc,direction,weight)
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import (
    EndValues,Cover)


def fields(rows):
    funcs=(lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0],lambda r:-r['minimum'][1])
    vals=[max(rows,key=f) for f in funcs]
    return dict(values=[float(f(r)) for f,r in zip(funcs,vals,strict=True)],
        geometric_time=[r['geometric_time'] for r in vals],physical_time=[r['physical_time'] for r in vals],
        labels=[vals[0]['gram_peak'],vals[1]['curvature'][1],vals[2]['balls'][1:],vals[3]['minimum']])

def supports(rows):
    labels=set()
    for r in rows:
        if r['geometric_time']==1.:
            labels.update(map(tuple,r['chord_record']['labels']))
            labels.update(map(tuple,r['shortening_record']['labels']))
            labels.update(map(tuple,r['diameter']))
    return labels

def main():
    parser=argparse.ArgumentParser()
    for x in ('request','parent','old_grid','original_terminal','out'):parser.add_argument(x,type=Path)
    args=parser.parse_args();cfg=json.loads(args.request.read_bytes());args.out.mkdir(parents=True,exist_ok=True)
    donor,nodes=receive(args.parent,cfg['parent'])
    grid,old=receive(args.old_grid,cfg['grid_ancestor'])
    anchor,original=receive(args.original_terminal,cfg['nonlinear_endpoint_parent'])
    times=np.asarray(donor['time_nodes'])
    flow=np.asarray(donor['nonlinear_time_controls'])
    if (donor['parent']!=cfg['grid_ancestor'] or donor['nonlinear_endpoint_parent']!=cfg['nonlinear_endpoint_parent']
            or grid['time_nodes']!=donor['time_nodes'] or grid['physical_clock']!=donor['physical_clock']
            or flow.shape!=(len(times)-1,17) or digest(flow)!=cfg['parent']['edges']
            or donor['physical_edge_control_sha256']!=cfg['parent']['edges'] or donor['trials']!=263
            or donor['cursor']!=38 or np.any(nodes[0]) or np.any(nodes[:,-6:]) or np.any(np.diff(times)<=0.)
            or donor['radius']!=cfg['radius']):
        raise ValueError('wrong physical parent path, edge controls or selected terminal endpoint')
    tau=cfg['radius'];start=cfg['start_of_terminal_change'];cost={};administrative=0;stack=[]
    numerical=time.perf_counter_ns()
    probes=[];checks=[];history=[];stricts=[];centers=[];q=None;fresh=[];old_still=[]
    keep=trials=0;shape=None
    def io(fun):
        nonlocal administrative
        tick=time.perf_counter_ns()
        try:return fun()
        finally:
            elapsed=time.perf_counter_ns()-tick;administrative+=elapsed
            if stack:stack[-1]+=elapsed
    def pay(k,fun):
        tick=time.perf_counter_ns();stack.append(0)
        try:return fun()
        finally:
            elapsed=time.perf_counter_ns()-tick
            cost[k]=cost.get(k,0)+elapsed-stack.pop()
            if stack:stack[-1]+=elapsed
    def save(status):
        fee=dict(cost)
        fee['remaining_numerical_control']=max(0,time.perf_counter_ns()-numerical-administrative-sum(fee.values()))
        def write():
            rec=dict(identity=cfg['identity'],parent=cfg['parent'],grid_ancestor=cfg['grid_ancestor'],
                nonlinear_endpoint_parent=cfg['nonlinear_endpoint_parent'],initial_metric=donor['initial_metric'],
                time_nodes=times.tolist(),physical_clock=donor['physical_clock'],node_coefficients=nodes.tolist(),
                node_sha256=digest(nodes),nonlinear_time_controls=flow.tolist(),edge_sha256=digest(flow),
                frozen_edge_frames=donor['frozen_edge_frames'],registered_pose=donor['registered_pose'],
                phase_seed=donor['phase_seed'],angle_phases=donor['angle_phases'],
                localized_cartesian_jet_centers=donor['localized_cartesian_jet_centers'],
                jet_support_radius=donor['jet_support_radius'],new_cartesian_centers=centers,new_support_radius=cfg['new_radius'],
                start_of_terminal_change=start,terminal_cartesian_controls=None if q is None else q.tolist(),
                terminal_sha256=None if q is None else digest(q),report=probes,restored_checks=checks,
                changed_region_observations=fresh,unchanged_observations=old_still,strict_endpoints=stricts,
                history=history,status=status,working_retained=keep,trials=trials,cursor=len(history),
                cost_ns=fee,total_exclusive_ns=sum(fee.values()),continuous_solution=False)
            f=args.out/'state.tmp';f.write_text(json.dumps(rec,allow_nan=False)+'\n');os.replace(f,args.out/'state.json')
            return rec
        return io(write)
    try:
        centers=pay('select_measured_terminal_and_adjacent_material_centers',lambda:choose_centers(donor,cfg['centers']))
        if not centers:raise ArithmeticError('no distinct attained terminal center')
        end=original[len(REFERENCE_TIMES)-1];pose=donor['registered_pose']
        orig_centers=donor['localized_cartesian_jet_centers']
        hot=set(map(tuple,orig_centers))
        for r in grid['selected']+grid['independent']:
            for lab in (r['gram_peak'][0],r['minimum'][0],r['component'][0],r['curvature'][1],*r['balls'][1:3]):
                hot.add(tuple(lab))
        def shells():
            sh=[]
            for i,n in enumerate(cfg['grids']):
                m=CartesianPath(n,'helix',hot,independent=bool(i))
                m.receive_endpoint(end,tuple(donor['phase_seed']),tuple(donor['angle_phases']),tau)
                m.set_path(end,np.array(pose['rotation']),np.array(pose['translation']),times)
                install(m,orig_centers,donor['jet_support_radius']);install_pose_fields(m);m.select(0.)
                if m.nvar!=nodes.shape[1]:raise ValueError('different inherited basis width')
                x=TerminalArc(m,end,donor,nodes)
                x.configure(flow,donor['frozen_edge_frames'],centers,cfg['new_radius'])
                sh.append(x)
            return sh
        shell=pay('restore_full_nonlinear_path_and_exact_same_quadrature_materials',shells)
        checks.extend(pay('verify_inherited_grid_and_short_segment_node_fields',lambda:[s.check() for s in shell]))
        q=np.zeros((shell[0].B.shape[2],3))
        # The unchanged earlier observations are the actual archived observations on
        # the same two named grids, including the old hot set from the 101-change job.
        old_still=[r for r in donor['current_observations'] if r['physical_time']<=start]
        affected={(int(r['edge']),float(r['fraction'])) for r in donor['current_observations'] if r['physical_time']>start}
        for e in range(len(flow)):
            if physical_time_for(times,float(times[e+1]))<=start:continue
            for h in (0.,.18,.4,.65,.84,1.):
                geom=float(times[e] if h==0. else times[e+1] if h==1. else interval_time(times[e],times[e+1],h))
                if physical_time_for(times,geom)>start:affected.add((e,h))
        actual=sorted(affected)
        def inspect(c,diff):
            rows=[];cuts=[]
            for s in shell:
                for e,h in actual:
                    r,g=s.read(e,h,c,start,diff)
                    rows.append(r);cuts.extend(g)
            return rows,cuts
        fresh,cut=pay('two_complete_late_time_material_grids_all_affected_edges_and_tangent_rows',
                      lambda:inspect(q,True))
        before=fields(old_still+fresh);probes.append(dict(stage='received',**before));save('original 39-change parent')
        model=pay('construct_full_closed_endpoint_position_enclosures',
            lambda:EndValues(shell[0].mesh,donor,end,nodes[-1],frames(orig_centers),frames(centers),cfg['new_radius']))
        cover=pay('cover_both_complete_caps_and_every_circular_material_section',lambda:Cover(model,cfg['box_grids']))
        labels=supports(fresh)|supports(donor['current_observations'])
        def certificate(c,rows):
            return cover.endpoint(c,labels|supports(rows))
        cert=pay('bound_both_whole_diameters_and_reregistered_endpoint_material_chords',lambda:certificate(q,fresh))
        stricts.append(dict(stage='received',**cert))
        io(lambda:print('R938_NONLINEAR_ENDPOINT_BOUNDS',json.dumps(stricts[-1]),flush=True))
        save('archived whole-position enclosures for the starting field')
        run_start=time.monotonic()
        visited=set()
        for k in range(cfg['visits']):
            if time.monotonic()-run_start>cfg['search_seconds']:break
            key=(digest(q),k%3,cfg['trust'][k%len(cfg['trust'])])
            if key in visited:break
            visited.add(key)
            if cut is None:
                fresh,cut=pay('actual_geometry_and_first_variations_at_the_retained_terminal_field',lambda:inspect(q,True))
            before=fields(old_still+fresh);scales=np.maximum(np.asarray(before['values'][:3]),1.e-7)
            proposal,meta=pay('joint_cartesian_all_three_terminal_extrema_with_registered_chord_cut',
                lambda:direction(cut,scales,cfg['trust'][k%len(cfg['trust'])],k,cfg['material_working_floor']))
            rec=dict(visit=k,before=before,direction=meta,attempts=[])
            history.append(rec);taken=False
            if proposal is not None and np.any(proposal):
                for f in cfg['fractions']:
                    candidate=q+f*proposal;trials+=1
                    try:
                        new,_=pay('test_true_shared_terminal_and_all_affected_nonlinear_arcs',lambda:inspect(candidate,False))
                        after=fields(old_still+new);x=np.asarray(after['values'][:3])
                        # Peak metric must actually decrease on the complete monitor. Physical
                        # maxima must stay inside their original, separately recorded limits.
                        roof=np.array(probes[0]['values'][1:3])*1.02
                        possible=(x[0]<scales[0]-1.e-9 and all(x[1:]<=roof) and not any(r['coincidences'] for r in new)
                            and all(r['geometric_time']!=1. or r['registered_trial_lower_millionths']>=cfg['minimum_binary_material'] for r in new))
                        measured=None
                        if possible:
                            measured=pay('outward_whole_endpoint_and_both_amplitude_comparisons_on_this_candidate',
                                         lambda:certificate(candidate,new))
                            # Retain any established sufficient bound on the same new field.
                            possible=all(not cert[v] or measured[v] for v in ('material_proved','image_proved','radius_094_suffices'))
                        rec['attempts'].append(dict(fraction=f,after=after,retained=bool(possible),whole_bounds=measured))
                        if possible:
                            q=candidate;fresh=new;cut=None;keep+=1;taken=True;cert=measured;labels|=supports(new)
                            stricts.append(dict(stage='retained '+str(keep),**cert))
                            probes.append(dict(stage='retained '+str(keep),**after))
                            break
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                        rec['attempts'].append(dict(fraction=f,error=repr(exc),retained=False))
            rec['retained']=taken;save('complete attempt on the terminal region')
        out=save('complete returned horizon')
        io(lambda:print('R938_NONLINEAR_TERMINAL_RETURN',json.dumps(dict(accepted=keep,cursor=len(history),trials=trials,
            q=out['terminal_sha256'],exclusive_ns=out['total_exclusive_ns'],current=fields(old_still+fresh),certificate=cert)),flush=True))
    except BaseException as exc:
        save('actual exception '+repr(exc));raise

if __name__=='__main__':main()
