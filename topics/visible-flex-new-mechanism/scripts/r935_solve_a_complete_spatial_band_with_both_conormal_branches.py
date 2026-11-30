"""Replay a naturally finished pair-coordinate shape and test complete spatial Cauchy bands on it."""
import argparse
from pathlib import Path
import json
import time

import numpy as np
from r885_complete_named_scientific_operands import put
from r935_actual_broad_shoulder_and_shared_closed_material import Material,A,B
from r935_continue_the_actual_broad_shoulder_with_full_latitude_motion import restore,boundary_and_sections
from r935_continue_the_broad_shoulder_with_curvature_and_image_restoration import pose_history
from r935_solve_the_normalized_full_rings_on_the_actual_broad_shoulder import replay,score
from r935_solve_the_same_metric_inside_the_complete_ring_projection import registered_parent,whole_grids,scene,json_ready
from r935_solve_for_the_same_radius_profile_transport_and_held_geometry import full_parent
from r935_solve_the_full_two_coordinate_and_cartesian_material_on_the_broad_shoulder import longitude_parent,chord_parent,raw_check
from r935_solve_the_full_broad_shoulder_with_internal_curvature_measure_matching import collect,admissible,restore_coordinates
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_finite_metric_cones_for_whole_latitudes import SupportedBasis
from r935_solve_the_whole_actual_broad_shoulder import FAIL,observe
from r935_postregistered_shell_and_clamped_spatial_jets import snapshot
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import CentralField
from r935_wide_turn_physical_restoration_on_the_same_complete_material import compact,improves
from r935_shared_cartesian_hermite_field_for_cauchy_circle_data import BandSurface,center_debits
from r935_route_real_latitudes_and_fit_one_clamped_spatial_band import candidates,actual_models,measured_turning
from r935_joint_positive_longitude_and_cartesian_metric_cones import RadialClock
from r937_positive_angular_registration_on_the_actual_annulus import AngularMap


def parent(cfg,args,book):
    F=Material(book,cfg['panels'])
    S,h0=restore(F,args.first,cfg);S,h1=pose_history(S,args.second,cfg);S,h2=replay(S,args.last,cfg)
    S,guard,h3=registered_parent(S,args.normalized,cfg['normalized']);S,h4=full_parent(S,args.projector,cfg['projector'])
    records=[h0,h1,h2,h3,h4]
    if cfg['predecessor_route'] in ('full curvature-measure fit on C42','actual calibrated C42'):
        S,h=chord_parent(S,args.previous,cfg['chord_parent']);records.append(h)
        chain=[S]
    elif cfg['predecessor_route']=='two-coordinate coframes on D40':
        chain=[S];S,h=longitude_parent(S,args.previous,cfg['longitude_parent'],chain);records.append(h)
    else:raise ValueError('unrecognized actual preceding shape')
    if cfg['predecessor_route']!='actual calibrated C42':
        S,h=restore_coordinates(S,chain,args.coordinates,cfg['coordinate_parent']);records.append(h)
    if scene(S)!=cfg['initial_scene'] or F.tag()[1]!=cfg['mathematical_material_sha256']:
        raise ValueError('restored state does not have the declared complete pose and fixed metric')
    if cfg['predecessor_route']=='actual calibrated C42':
        print('CAUCHY_BAND_PARENT',cfg['predecessor_route'],h['scene'],h['accepted'],
              sum(h['prior_calls'].values()),sum(h['prior_costs'].values()),flush=True)
    else:
        print('CAUCHY_BAND_PARENT',cfg['predecessor_route'],h['actual_terminal_scene'],h['accepted'],
              sum(h['calls'].values()),sum(h['exclusive_costs_ns'].values()),h['other_timer'],flush=True)
    return F,S,chain,records,guard


def run(cfg,args):
    out=Path(cfg['output']);out.mkdir(parents=True,exist_ok=True)
    book=PublicRun(cfg['seconds'],cfg['cache_mb'])
    F,S,chain,parents,guard=parent(cfg,args,book)
    final_limit=book.limit;book.limit=final_limit-cfg['final_verification_reserve'];current_verification=None
    state=dict(material=F.tag(),initial_scene=scene(S),parents=parents,operators=[],trials=[],accepted=[],
               levels=[],continuous=False,whole_qualification=False,other_timer={})
    def save():put(out/'summary.json',json_ready(state))
    def metered(tag,fn,*args):
        before=time.perf_counter_ns();covered=sum(book.work.values())
        try:return fn(*args)
        finally:
            r=state['other_timer'].setdefault(tag,dict(calls=0,inclusive_ns=0,nested_science_ns=0))
            r['calls']+=1;r['inclusive_ns']+=time.perf_counter_ns()-before;r['nested_science_ns']+=sum(book.work.values())-covered
    pending=None
    def adopt():
        nonlocal S,pending
        if pending is None:return
        _,S,record=pending;chain.append(S);state['accepted'].append(record);pending=None
        state.pop('best_replayed',None);save()
        print('ACTUAL_CAUCHY_BAND_ACCEPT',record['scene'],record['method'],record['factor'],record['actual'],flush=True)
    save()
    try:
        for level,lv in enumerate(cfg['levels']):
            rules=lv['cauchy_bands']
            basis=SupportedBasis(np.unique(np.r_[np.linspace(0.,1.,lv['radial_intervals']+1),A,B]),lv['angular_modes'],guard)
            rad=CentralField(*rules['radial_partition']);angle=AngularMap(RadialClock(basis),rules['angle_count'])
            nets,ph=whole_grids(book,lv,cfg,basis,F,False);sm,cp=whole_grids(book,lv,cfg,basis,F,True)
            for grids,phases in ((nets,ph),(sm,cp)):
                for grid in grids[:2]:
                    phases.extend(float(np.min(np.remainder(z-grid.p,2*np.pi))) for z in cfg['retained_longitude_curvature_angles'])
                phases[:]=sorted(set(z for z in phases if 0.<=z<=np.pi))
            hold=np.linspace(0.,np.pi,2*lv['phases']+1).tolist()
            current_verification=(level,nets,ph,hold,basis,rad,angle)
            for it in range(lv['iterations']):
                _,base,gates,old_clouds=collect(S,chain,nets[:2],ph)
                art,merit=observe(S,sm[:2],cp)
                row=dict(level=level,it=it,scene=scene(S),base=compact(base),models=[]);state['operators'].append(row);save()
                choice=candidates(S,art,merit,basis,rad,rules,guard)
                while True:
                    try:value,report=metered('complete Cauchy ring, both conormals and shared spatial coefficients',next,choice)
                    except StopIteration:break
                    row['models'].append(report);save()
                    if value is None:
                        print('SPATIAL_RING_NEEDS_OTHER_PROFILE',level,it,report['method'],report.get('profile',{}).get('minimum_margin'),flush=True)
                        continue
                    field,co,rq,aq,bank,goal,ids,diffs,jet_weights=value
                    print('ACTUAL_CAUCHY_RING_PROFILE',level,it,report['material']['mode'],report['profile']['profile'],
                          report['profile']['branch'],report['selected_latitudes'],report['full_amplitude_displacement_bound'],flush=True)
                    for factor in rules['replay_scales']:
                        try:
                            shape=factor*co;r=factor*rq;p=factor*aq
                            Y=BandSurface(S,field,shape,rad,angle.n,r,p)
                            debit=center_debits(field,bank,goal,co,factor,ids,jet_weights)
                            if max(debit)>rules['roundoff_tolerance']:raise ArithmeticError('shared finite circle two-jet mismatch: '+repr(debit))
                            cross=metered('independent forward and inverse six-jet replay',raw_check,Y,diffs)
                            _,m,g,now=collect(Y,chain+[Y],nets[:2],ph)
                            good=improves(g,gates) and admissible(old_clouds[-1],now[-1])
                            good=bool(good and all(admissible(o,n) for o,n in zip(old_clouds,now[:-1],strict=True)))
                            label=dict(level=level,it=it,method=report['method'],profile=report['profile']['profile'],
                                branch=report['profile']['branch'],factor=factor,raw_six_debit=debit,eligible=good,
                                **compact(m),all_historical_physical_clouds=now)
                            state['trials'].append(label);save()
                            print('CAUCHY_BAND_TRUE_TRIAL',level,it,label['profile'],label['branch'],factor,label['eta'],label['curvature'],
                                  label['ball_slack'],label['full_image'],good,flush=True)
                            if good and (pending is None or score(g)<pending[0]):
                                record=dict(parent=scene(S),scene=scene(Y),basis_descriptor=field.name,spatial=shape.tolist(),
                                    radial_partition=rad.name,nangle=angle.n,radial=r.tolist(),angular=p.tolist(),factor=factor,
                                    method=label['method'],profile=label['profile'],branch=label['branch'],shape_changed=bool(np.any(shape)),
                                    radial_changed=bool(np.any(r)),angle_changed=bool(np.any(p)),raw_fixed_label_six=cross,actual=compact(m))
                                pending=score(g),Y,record;state['best_replayed']=record;save()
                        except FAIL as exc:
                            state['trials'].append(dict(level=level,it=it,factor=factor,profile=report['profile']['profile'],
                                branch=report['profile']['branch'],error=str(exc)));save()
                if pending is None:break
                adopt()
                _,m,_,h=collect(S,chain,[nets[2]],hold);state.setdefault('held_out_after_acceptance',[]).append(dict(actual=compact(m),clouds=h));save()
            checks=[]
            for j,net in enumerate(nets):
                data,m,_,h=collect(S,chain,[net],hold if j==2 else ph)
                models=actual_models(S,data,m,basis,rad,angle)
                t=measured_turning(models,np.zeros((basis.size,3)),np.zeros(rad.shape),angle.q)[0]
                checks.append(dict(actual=compact(m),all_earlier_clouds=h,sections=boundary_and_sections(S,data[0]),physical=m['physical'][0],
                                   complete_raw_ring_turn=t))
                print('INDEPENDENT_CAUCHY_RING_AND_SHELL',level,j,compact(m),float(np.max(abs(np.asarray(t['difference'])))),flush=True)
            state['levels'].append(dict(scene=scene(S),level=level,checks=checks));state['exports']=write_meshes(S,nets[2],[0.,np.pi/2,np.pi],out,snapshot);save()
        state['status']='completed finite whole-curve spatial and material trials'
    except (Budget,*FAIL) as exc:
        if pending is not None:adopt()
        state['status']=('budget at ' if isinstance(exc,Budget) else 'unresolved ')+str(exc)
    except Exception as exc:
        state['status']='failed '+type(exc).__name__+' at '+str(exc)
        raise
    finally:
        book.limit=final_limit
        if current_verification is not None and not any(row['scene']==scene(S) and row['level']==current_verification[0] for row in state['levels']):
            level,nets,ph,hold,basis,rad,angle=current_verification;last=[]
            for j in (2,0,1):
                try:
                    data,m,_,h=collect(S,chain,[nets[j]],hold if j==2 else ph)
                    models=actual_models(S,data,m,basis,rad,angle)
                    t=measured_turning(models,np.zeros((basis.size,3)),np.zeros(rad.shape),angle.q)[0]
                    last.append(dict(grid=j,actual=compact(m),all_earlier_clouds=h,sections=boundary_and_sections(S,data[0]),
                                     complete_raw_ring_turn=t))
                    print('RESERVED_CAUCHY_RING_AND_SHELL',level,j,compact(m),float(np.max(abs(np.asarray(t['difference'])))),flush=True)
                except (Budget,*FAIL) as exc:
                    last.append(dict(grid=j,error=str(exc)));break
                finally:state['reserved_terminal_verification']=dict(scene=scene(S),level=level,checks=last);save()
        state['calls']=dict(book.calls);state['costs']=dict(book.work);save()
        print('R935_CAUCHY_RING_FINITE_FINAL',state['status'],len(state['accepted']),sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for k in ('first','second','last','normalized','projector','previous','config'):
        cli.add_argument('--'+k,required=True,type=Path)
    cli.add_argument('--coordinates',type=Path)
    args=cli.parse_args();run(json.loads(args.config.read_bytes()),args)
