"""Repeat nonlinear co-moving Gram and curvature-measure fits, then replay complete finite shell trials."""
import argparse
import hashlib
import json
import time
import traceback
import zipfile
from pathlib import Path

import numpy as np
from r885_complete_named_scientific_operands import put
from r935_actual_broad_shoulder_and_shared_closed_material import Material,A,B
from r935_continue_the_actual_broad_shoulder_with_full_latitude_motion import restore,boundary_and_sections
from r935_continue_the_broad_shoulder_with_curvature_and_image_restoration import pose_history
from r935_solve_the_normalized_full_rings_on_the_actual_broad_shoulder import replay,score
from r935_solve_the_same_metric_inside_the_complete_ring_projection import registered_parent,whole_grids,scene,json_ready
from r935_solve_for_the_same_radius_profile_transport_and_held_geometry import full_parent
from r935_solve_the_full_two_coordinate_and_cartesian_material_on_the_broad_shoulder import (
    longitude_parent,chord_parent,geom_compact,raw_check,check_nonzero_material_map)
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_whole_core_sparse_cartesian_spline_differential import Differential
from r935_finite_metric_cones_for_whole_latitudes import SupportedBasis
from r935_solve_the_whole_actual_broad_shoulder import observe,FAIL
from r935_postregistered_shell_and_clamped_spatial_jets import snapshot
from r935_disconnected_hard_grips_and_bidirectional_whole_image_separation import geometric
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import CentralField,FullRegistered,EarlierCloud
from r935_wide_turn_physical_restoration_on_the_same_complete_material import compact,improves
from r935_interior_calibrated_geodesics_and_multiscale_cartesian_rows import physical_rows
from r935_iterate_material_and_physical_curvature_constraints_at_nonzero_centers import proposal
from r935_true_nonlinear_response_of_both_material_coordinates_and_the_physical_gram import FiniteGrid
from r935_weak_gauss_measures_on_the_actual_two_coordinate_physical_shell import GaussTests
from r935_joint_positive_longitude_and_cartesian_metric_cones import RadialClock
from r937_positive_angular_registration_on_the_actual_annulus import AngularMap


def restore_coordinates(S,chain,path,pin):
    data=path.read_bytes()
    if len(data)!=pin['size'] or hashlib.sha256(data).hexdigest()!=pin['sha256']:
        raise ValueError('the complete two-coordinate parent artifact does not match its identity')
    with zipfile.ZipFile(path) as z:
        names=[m for m in z.namelist() if m.rsplit('/',1)[-1]=='summary.json']
        if len(names)!=1:raise ValueError('ambiguous two-coordinate summary')
        raw=z.read(names[0]);s=json.loads(raw)
    if s['initial_scene']!=scene(S) or s['material']!=S.base.tag():
        raise ValueError('two-coordinate parent starts from another scene or fixed material')
    for op in s['accepted']:
        if op['parent']!=scene(S):raise ValueError('two-coordinate predecessor mismatch')
        S=FullRegistered(S,SupportedBasis(*op['grid']),op['spatial'],CentralField(*op['radial_partition']),
                         op['nangle'],op['radial'],op['angular'])
        if scene(S)!=op['scene']:raise ValueError('nonlinear replay of the previous exact finite coefficients failed')
        chain.append(S)
    return S,dict(archive=pin,summary_bytes=len(raw),summary_sha256=hashlib.sha256(raw).hexdigest(),status=s['status'],
            calls=s['calls'],exclusive_costs_ns=s['costs'],other_timer=s.get('operator_timing',{}),
            accepted=len(s['accepted']),previous_scene=s['initial_scene'],actual_terminal_scene=scene(S))


def admissible(a,b):
    return all(np.isfinite([*n[:2],*n[3:]]).all() and not n[2] and
               n[0]<=max(1e-7,o[0]+1e-8) and n[1]<=max(1e-7,o[1]+1e-9) and
               n[3]>=min(-1e-7,o[3]-1e-8) and n[4]<=max(1.+1e-7,o[4]+1e-8) and
               n[5]-n[6]>=min(-1e-7,o[5]-o[6]-1e-8) for o,n in zip(a,b,strict=True))


def collect(S,chain,nets,ph):
    data,merit=observe(S,nets,ph)
    fixed=geom_compact(merit['physical'])
    earlier=[geom_compact(geometric(EarlierCloud(z,chain[i+1:]),nets,ph)) for i,z in enumerate(chain[:-1])]
    physical=[]
    for j,old in enumerate(merit['physical']):
        rows=[fixed[j]]+[v[j] for v in earlier]
        physical.append(dict(old,max_violation=max(v[0] for v in rows),max_seam=max(v[1] for v in rows),
                        unidentified_vertex_coincidences=bool(any(v[2] for v in rows))))
    return data,merit,dict(merit,physical=physical),earlier+[fixed]


def run(cfg,args):
    out=Path(cfg['output']);out.mkdir(parents=True,exist_ok=True)
    book=PublicRun(cfg['seconds'],cfg['cache_mb']);F=Material(book,cfg['panels'])
    S,h0=restore(F,args.first,cfg);S,h1=pose_history(S,args.second,cfg);S,h2=replay(S,args.last,cfg)
    S,guard,h3=registered_parent(S,args.normalized,cfg['normalized']);S,h4=full_parent(S,args.projector,cfg['projector'])
    lineage=[h0,h1,h2,h3,h4]
    if args.chords:
        S,h=chord_parent(S,args.chords,cfg['chord_parent']);lineage.append(h)
        if scene(S)!=cfg['initial_scene']:raise ValueError('incorrect terminal calibrated secant state')
        print('ACTUAL_CARTESIAN_SECANT_PARENT',h['source'],h['accepted'],h['scene'],sum(h['prior_calls'].values()),
              sum(h['prior_costs'].values()),flush=True)
    chain=[S]
    if args.coordinates:
        S,h=longitude_parent(S,args.longitude,cfg['longitude_parent'],chain);lineage.append(h)
        S,h=restore_coordinates(S,chain,args.coordinates,cfg['coordinate_parent']);lineage.append(h)
        print('ACTUAL_TWO_COORDINATE_PARENT',h['archive'],h['accepted'],h['actual_terminal_scene'],
              sum(h['calls'].values()),sum(h['exclusive_costs_ns'].values()),h['other_timer'],flush=True)
    if not args.chords and not args.coordinates:raise ValueError('a real terminal predecessor is required')
    state=dict(initial_scene=scene(S),material=F.tag(),lineage=lineage,operators=[],trials=[],
               accepted=[],levels=[],continuous=False,whole_qualification=False,operator_timing={})
    def save():put(out/'summary.json',json_ready(state))
    def measured(name,f,*args):
        start=time.perf_counter_ns();already=sum(book.work.values())
        try:return f(*args)
        finally:
            row=state['operator_timing'].setdefault(name,dict(calls=0,inclusive_ns=0,booked_nested_ns=0))
            row['calls']+=1;row['inclusive_ns']+=time.perf_counter_ns()-start
            row['booked_nested_ns']+=sum(book.work.values())-already
    save();pending=None
    def commit():
        nonlocal pending,S
        if pending is None:return
        _,S,op=pending;chain.append(S);state['accepted'].append(op);pending=None
        state.pop('best_saved_candidate',None);save()
        print('ACCEPTED_NONLINEAR_TWO_COORDINATE_STATE',op['scene'],op['mode'],op['factor'],
            op['shape_changed'],op['radial_changed'],op['angle_changed'],op['actual'],flush=True)
    try:
        for level,lv in enumerate(cfg['levels']):
            basis=SupportedBasis(np.unique(np.r_[np.linspace(0.,1.,lv['radial_intervals']+1),A,B]),lv['angular_modes'],guard)
            rules=lv['nonlinear_material'];rad=CentralField(*rules['radial_partition'])
            full,ph=whole_grids(book,lv,cfg,basis,F,False);small,cp=whole_grids(book,lv,cfg,basis,F,True)
            for nets,phases in ((full,ph),(small,cp)):
                for net in nets[:2]:
                    phases.extend(float(np.min(np.remainder(a-net.p,2*np.pi))) for a in cfg['retained_longitude_curvature_angles'])
                phases[:]=sorted(set(a for a in phases if 0.<=a<=np.pi))
            hold=np.linspace(0.,np.pi,2*lv['phases']+1).tolist()
            for it in range(lv['iterations']):
                _,base,base_score,previous=collect(S,chain,full[:2],ph)
                short,sm=observe(S,small[:2],cp)
                phys,diffs,diameters=measured('fixed two-grid spatial and signed partner matrices',
                    physical_rows,S,short,sm['physical'],basis,rules)
                if not state['operators']:
                    state['finite_validation']=check_nonzero_material_map(S,basis,rad,rules,diffs)
                oprec=dict(level=level,it=it,scene=scene(S),base=compact(base),models=[])
                state['operators'].append(oprec);save()
                model=proposal(S,diffs,diameters,basis,rad,rules['angle_count'],phys,rules)
                while True:
                    try:candidate,information=measured('nonlinear raw finite updates and signed derivative checks',next,model)
                    except StopIteration:break
                    oprec['models'].append(information)
                    if candidate is not None:
                        shape,rq,aq=candidate
                        oprec['models'][-1]['proposed_coefficients']=dict(grid=basis.name,radial_partition=rad.name,
                            nangle=rules['angle_count'],spatial=shape.tolist(),radial=rq.tolist(),angular=aq.tolist())
                    save()
                    print('RAW_NONLINEAR_PROPOSAL',level,it,information['method'],information['original'],information['selected'],
                          information['nonzero_weak_gauss_derivative'],flush=True)
                    if candidate is None:continue
                    shape,rr,pp=candidate
                    for factor in rules['replay_scales']:
                        try:
                            a,b,c=factor*shape,factor*rr,factor*pp
                            Y=FullRegistered(S,basis,a,rad,rules['angle_count'],b,c)
                            cross=raw_check(Y,diffs)
                            _,merit,gate,clouds=collect(Y,chain+[Y],full[:2],ph)
                            # The old current cloud is measured inside the new chain and separately at the new fixed labels.
                            good=improves(gate,base_score) and admissible(previous[-1],clouds[-1])
                            good=bool(good and all(admissible(o,n) for o,n in zip(previous,clouds[:-1],strict=True)))
                            label=dict(level=level,it=it,mode=information['method'],factor=factor,eligible=good,
                                       **compact(merit),all_historical_physical_clouds=clouds)
                            state['trials'].append(label)
                            print('TRUE_NONLINEAR_REPLAY',level,it,label['mode'],factor,label['eta'],label['curvature'],
                                  label['ball_slack'],label['full_image'],good,flush=True)
                            if good and (pending is None or score(gate)<pending[0]):
                                op=dict(parent=scene(S),scene=scene(Y),grid=basis.name,radial_partition=rad.name,nangle=rules['angle_count'],
                                    spatial=a.tolist(),radial=b.tolist(),angular=c.tolist(),shape_changed=bool(np.any(a)),
                                    radial_changed=bool(np.any(b)),angle_changed=bool(np.any(c)),method=information['method'],
                                    mode=information['method'],factor=factor,angles_and_positions=cross,actual=compact(merit))
                                pending=score(gate),Y,op;state['best_saved_candidate']=op
                            save()
                        except FAIL as exc:
                            state['trials'].append(dict(level=level,it=it,mode=information['method'],factor=factor,error=str(exc)));save()
                if pending is None:break
                commit()
                _,third,_,history=collect(S,chain,[full[2]],hold)
                state.setdefault('held_out_after_committing',[]).append(dict(scene=scene(S),actual=compact(third),earlier=history));save()
            report=[]
            for j,net in enumerate(full):
                data,merit,_,history=collect(S,chain,[net],hold if j==2 else ph)
                sec=boundary_and_sections(S,data[0])
                # New tests at fresh material/angle labels are integrals in those fixed raw coordinates.
                # For charted S they compare its actual local Gauss measure to the unchanged target there.
                J=Differential(data[0],S.orbit(data[0].y,data[0].p,0.)['six'],basis)
                ang=AngularMap(RadialClock(basis),rules['angle_count'])
                f=FiniteGrid(S,J,rad,ang,merit['physical'][0]['phases'][0]['diameter'],rules['curvature_on'])
                t=GaussTests(f,rules['gauss_patches'],rules['gauss_modes'])
                z=np.zeros((basis.size,3));r0=np.zeros(rad.shape)
                e=t.read(f,z,r0,ang.q,False)
                report.append(dict(metrics=compact(merit),closed=merit['physical'][0],sections=sec,earlier=history,
                              weak_gauss_tests=t.tags,weak_gauss_differences=e.tolist()))
                print('INDEPENDENT_NONLINEAR_FULL_SHELL',level,j,compact(merit),sec['entire'],float(np.max(abs(e))),flush=True)
            state['levels'].append(report);state['exports']=write_meshes(S,full[2],[0.,np.pi/2,np.pi],out,snapshot);save()
        state['status']='completed nonlinear two-coordinate and full Cartesian finite search'
    except (Budget,*FAIL) as exc:
        if pending is not None:commit()
        state['status']=('budget at ' if isinstance(exc,Budget) else 'unresolved ')+str(exc)
        if not isinstance(exc,Budget):
            state['unresolved_traceback']=traceback.format_exc()
            print('R935_NONLINEAR_UNRESOLVED',state['unresolved_traceback'],flush=True)
    except Exception as exc:
        state['status']='failed '+type(exc).__name__+' at '+str(exc)
        raise
    finally:
        state['costs']=dict(book.work);state['calls']=dict(book.calls);save()
        print('R935_NONLINEAR_FINITE_FINAL',state.get('status'),len(state['accepted']),sum(book.calls.values()),
              sum(book.work.values()),flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for key in ('config','first','second','last','normalized','projector'):
        cli.add_argument('--'+key,required=True,type=Path)
    for key in ('longitude','coordinates','chords'):cli.add_argument('--'+key,type=Path)
    args=cli.parse_args()
    run(json.loads(args.config.read_bytes()),args)
