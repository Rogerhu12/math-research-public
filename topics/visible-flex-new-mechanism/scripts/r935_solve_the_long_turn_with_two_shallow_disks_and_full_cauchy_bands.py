"""Replay a naturally finished pair-coordinate shape and test complete spatial Cauchy bands on it."""
import argparse
from pathlib import Path
import json
import time

import numpy as np
from r885_complete_named_scientific_operands import put
from r935_long_shoulder_and_shallow_cap_material_for_reach_one_tenth import Material,Initial,A,B
from r935_broad_shoulder_displacements_on_the_fixed_long_metric import BroadSeed
from r935_shallow_shell_full_diameter_and_both_ordered_ball_gates import observe,collect,snapshot,GRIP,RATIO
from r935_continue_the_actual_broad_shoulder_with_full_latitude_motion import restore,boundary_and_sections
from r935_continue_the_broad_shoulder_with_curvature_and_image_restoration import pose_history
from r935_solve_the_normalized_full_rings_on_the_actual_broad_shoulder import replay,score
from r935_solve_the_same_metric_inside_the_complete_ring_projection import registered_parent,whole_grids,scene,json_ready
from r935_solve_for_the_same_radius_profile_transport_and_held_geometry import full_parent
from r935_solve_the_full_two_coordinate_and_cartesian_material_on_the_broad_shoulder import longitude_parent,chord_parent,raw_check
from r935_solve_the_full_broad_shoulder_with_internal_curvature_measure_matching import admissible
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_finite_metric_cones_for_whole_latitudes import SupportedBasis
from r935_solve_the_whole_actual_broad_shoulder import FAIL,observer
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import CentralField
from r935_wide_turn_physical_restoration_on_the_same_complete_material import compact,improves
from r935_shared_cartesian_hermite_field_for_cauchy_circle_data import BandSurface
from r935_route_real_latitudes_and_fit_one_clamped_spatial_band import measured_turning
from r935_joint_positive_longitude_and_cartesian_metric_cones import RadialClock
from r937_positive_angular_registration_on_the_actual_annulus import AngularMap


from r935_solve_a_complete_spatial_band_with_both_conormal_branches import parent as restore_c42
from r935_shared_cartesian_hermite_field_for_cauchy_circle_data import ChainOfRings,RingBands
from r935_route_angular_circle_gains_on_the_current_and_earlier_labels import candidates, center_debits, actual_models


def restore_band_operation(S,row):
    descriptor=row['basis_descriptor']
    basis=SupportedBasis(*descriptor[1])
    if descriptor[0]=='R935 coupled complete-ring quintic chain v1':
        field=ChainOfRings(basis,descriptor[2],descriptor[3],descriptor[4])
    elif descriptor[0]=='R935 moving conormal ring strips v1':
        field=RingBands(basis,descriptor[2],descriptor[3],descriptor[4])
    else:
        raise ValueError('unknown complete physical band descriptor')
    return BandSurface(S,field,row['spatial'],CentralField(*row['radial_partition']),
                       row['nangle'],row['radial'],row['angular'])


def parent(cfg,args,book):
    import hashlib
    from zipfile import ZipFile
    F,S,chain,lineage,guard=restore_c42(cfg,args,book)
    donor=cfg.get('actual_band_donor')
    if donor is not None:
        if args.bands.stat().st_size!=donor['size']:raise ValueError('wrong complete G artifact size')
        with open(args.bands,'rb') as fh:
            got=hashlib.file_digest(fh,'sha256').hexdigest()
        if got!=donor['sha256']:
            raise ValueError('wrong completed Cauchy band artifact')
        with ZipFile(args.bands) as z:
            names=[x for x in z.namelist() if x.rsplit('/',1)[-1]=='summary.json']
            if len(names)!=1:raise ValueError('ambiguous previous scientific summary')
            raw=z.read(names[0]);record=json.loads(raw)
        if record['material']!=F.tag() or record['initial_scene']!=scene(S):
            raise ValueError('previous material or starting shape differs')
        for row in record['accepted']:
            if row['parent']!=scene(S):
                raise ValueError('previous ring operation is out of order')
            S=restore_band_operation(S,row)
            if row['scene']!=scene(S):
                raise ValueError('the recovered genuine spatial ring does not match')
            chain.append(S)
        if scene(S)!=donor['scene'] or len(record['accepted'])!=donor['accepted']:
            raise ValueError('the complete terminal pose or its operation count differs')
        paid=dict(new_prior_book_calls=record['calls'],prior_scientific_ns=record['costs'],
                  prior_other_timers=record.get('other_timer',{}))
        lineage.append(dict(archive=donor,previous_status=record['status'],summary_sha256=hashlib.sha256(raw).hexdigest(),
                            scene=scene(S),complete_trials=len(record['trials']),accepted=len(record['accepted']),**paid))
        print('SPATIAL_ANGULAR_GAIN_DONOR',donor,record['status'],len(record['trials']),
              sum(record['calls'].values()),sum(record['costs'].values()),flush=True)
        observed=[]
        for item in record['levels']+[record.get('reserved_terminal_verification',{})]:
            if item.get('scene')!=scene(S):continue
            for pullback in item.get('checks',[]):
                for region,sec in pullback.get('sections',{}).items():
                    m=sec['principal_curvatures'];e=sec['eigenvalues']
                    observed.extend([(max(abs(k) for k in m),*sec['k_location'],'curvature',region),
                                     (max(abs(k-1.) for k in e),sec['y'],sec['phi'],'metric',region)])
        retained=[]
        for family in ('curvature','metric'):
            done=set()
            for val,y,p,typ,region in sorted(observed,reverse=True):
                if typ!=family or (y,p) in done:continue
                done.add((y,p));retained.append((typ,region,y,p,val))
                if len(done)>=2:break
        for _,_,y,p,_ in retained:
            if y not in cfg['curvature_sites_y']:cfg['curvature_sites_y'].append(y)
            if p not in cfg['curvature_sites_p']:cfg['curvature_sites_p'].append(p)
        lineage[-1]['promoted_previous_finite_extrema']=retained
        print('PAID_EARLIER_EXTREMA_FOR_CURRENT_TRAINING',retained,flush=True)
        for group in record['operators']:
            for m in group.get('models',[]):
                profile=m.get('profile',{});raw=profile.get('minimum_margin',[])
                if raw:
                    print('PAID_EARLIER_FULL_RING_MEASURE',group['level'],group['it'],m['method'],
                          profile.get('profile'),profile.get('branch'),
                          sum(profile.get('strict_complete',[])),len(raw),min(raw),max(raw),
                          m.get('selected_latitudes'),flush=True)
        for t in record['trials']:
            print('PAID_EARLIER_RING_REPLAY',t['level'],t['it'],t.get('profile'),t.get('branch'),t.get('factor'),
                  t.get('eta'),t.get('curvature'),t.get('ball_slack'),t.get('eligible'),t.get('error'),flush=True)
    return F,S,chain,lineage,guard


def run(cfg,args):
    out=Path(cfg['output']);out.mkdir(parents=True,exist_ok=True)
    book=PublicRun(cfg['seconds'],cfg['cache_mb'])
    old,donor,_,parents,_=parent(cfg,args,book)
    F=Material(book,cfg['panels']);guard=False
    S=Initial(F,donor,0.);chain=[S]
    if old.tag()==F.tag():raise ValueError('new fixed material identity equals the excluded short turn')
    final_limit=book.limit;book.limit=final_limit-cfg['final_verification_reserve'];current_verification=None
    state=dict(material=F.tag(),descriptor=F.desc,reference_scope='core, both hard wings, shallow held disks',
               assembled_phase_zero_diameter='all vertices and both disk triangulations',reach_ratio=RATIO,
               former_material=old.tag(),geometry_warm_source=scene(donor),starting_seeds=[],initial_scene=scene(S),parents=parents,operators=[],trials=[],accepted=[],
               levels=[],continuous=False,whole_qualification=False,other_timer={})
    earlier=cfg.get('resume_first_new_shoulder')
    if earlier:
        import hashlib
        from zipfile import ZipFile
        archive=Path(args.prior_new).read_bytes()
        if len(archive)!=earlier['size'] or hashlib.sha256(archive).hexdigest()!=earlier['sha256']:
            raise ValueError('wrong whole first long-shoulder artifact')
        with ZipFile(args.prior_new) as z:
            match=[n for n in z.namelist() if n.rsplit('/',1)[-1]=='summary.json']
            if len(match)!=1:raise ValueError('missing first new-shoulder scientific summary')
            saved=json.loads(z.read(match[0]))
        if (saved['material']!=F.tag() or saved['initial_scene']!=earlier['scene']
            or saved['chosen_source_amplitude']!=earlier['source_amplitude']
            or len(saved['accepted'])!=earlier['accepted'] or earlier['accepted']!=0
            or sum(saved['calls'].values())!=earlier['charged_calls']
            or sum(saved['costs'].values())!=earlier['charged_scientific_ns']):
            raise ValueError('first new-shoulder scene or accounting differs')
        S=Initial(F,donor,saved['chosen_source_amplitude']);chain=[S]
        if scene(S)!=saved['initial_scene']:raise ValueError('restored starting long-shoulder shape differs')
        state.update(initial_scene=scene(S),starting_seeds=saved['starting_seeds'],
                     chosen_source_amplitude=saved['chosen_source_amplitude'],actual_prior=earlier,
                     paid_terminal=saved['reserved_terminal_verification'])
        print('RECOVERED_NEW_MATERIAL_WARM_TRIALS',scene(S),[v['amount'] for v in saved['starting_seeds']],
              saved['status'],earlier['charged_calls'],earlier['charged_scientific_ns'],flush=True)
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
            nets=[observer(book,lv,cfg,basis,F,j) for j in range(3)]
            ph=list(np.linspace(0.,np.pi,lv['phases']))
            for net in nets[:2]:
                net.y=np.unique(np.r_[net.y,cfg['curvature_sites_y']])
                hs=np.diff(net.y);net.wy=np.r_[hs[0],hs[:-1]+hs[1:],hs[-1]]/2
                net.id=['long-turn phase-zero frozen material',F.tag(),net.id,net.y.tolist()]
            for grid in nets[:2]:
                ph.extend(float(np.min(np.remainder(z-grid.p,2*np.pi))) for z in cfg['revised_active_angles'])
            ph=sorted(set(z for z in ph if 0.<=z<=np.pi))
            hold=np.linspace(0.,np.pi,2*lv['phases']+1).tolist()
            current_verification=(level,nets,ph,hold,basis,rad,angle)
            if level==0 and not cfg.get('resume_first_new_shoulder'):
                ranking=[]
                for amplitude in cfg['warm_amplitudes']:
                    Y=Initial(F,donor,amplitude)
                    try:
                        _,m=observe(Y,nets[:2],ph)
                        val=compact(m)
                        penalty=max(val['max_violation'])+max(r['max_seam'] for r in m['physical'])
                        item=dict(source=scene(donor),amount=amplitude,scene=scene(Y),penalty=penalty,**val)
                        state['starting_seeds'].append(item);save()
                        if any(p['unidentified_vertex_coincidences'] for p in m['physical']):continue
                        ranking.append((penalty+.25*max(val['eta']),amplitude,Y))
                        print('REVISED_DIAMETER_AND_HARD_DOMAINS',amplitude,val,flush=True)
                    except FAIL as exc:
                        state['starting_seeds'].append(dict(amount=amplitude,error=str(exc)));save()
                if not ranking:raise ArithmeticError('no regular closed seed on the new material')
                _,amount,S=min(ranking,key=lambda q:q[:2]);chain=[S]
                state['initial_scene']=scene(S);state['chosen_source_amplitude']=amount;save()
                print('NEW_LONG_RETURN_MATERIAL_AND_ACTUAL_SEED',F.tag(),F.desc,amount,scene(S),flush=True)
            if level==0 and cfg.get('broad_seed_search'):
                base=S;ranking=[]
                state['broad_trials']=[]
                for parameters in cfg['broad_seed_search']:
                    proposed=bool(any(parameters))
                    Y=BroadSeed(base,parameters) if proposed else base
                    try:
                        _,m=observe(Y,nets[:2],ph)
                        val=compact(m);geo=m['physical']
                        bad=max(val['max_violation'])+max(v['max_seam'] for v in geo)
                        macro=max((w['hold_required']-w['whole_body_hold_lower'])/w['hold_required'] for w in geo)
                        objective=bad+.30*max(val['eta'])+2*max(0.,macro)
                        row=dict(parameters=parameters,scene=scene(Y),objective=objective,**val)
                        state['broad_trials'].append(row);save()
                        print('FULL_BROAD_PHYSICAL_TRIAL',parameters,val,objective,flush=True)
                        if not any(w['unidentified_vertex_coincidences'] for w in geo):
                            ranking.append((objective,parameters,Y,row))
                    except FAIL as exc:
                        state['broad_trials'].append(dict(parameters=parameters,error=str(exc)));save()
                if not ranking:raise ValueError('all new broad shape measurements failed')
                cost,parameters,S,row=min(ranking,key=lambda r:(r[0],r[1]))
                state['selected_broad_shape']=row;state['complete_base_scene']=scene(S);chain=[S];save()
                print('SELECTED_BROAD_PHYSICAL_CENTER',parameters,scene(S),cost,flush=True)
            for it in range(lv['iterations']):
                full_data,base,gates,old_clouds=collect(S,chain,nets[:2],ph)
                art=full_data;merit=base
                row=dict(level=level,it=it,scene=scene(S),base=compact(base),models=[]);state['operators'].append(row);save()
                def checkpoint(raw):
                    state['last_unverified_linear_proposal']=dict(parent=scene(S),material=F.tag(),
                        level=level,iteration=it,**raw)
                    save()
                    print('UNVERIFIED_ANGULAR_PHYSICAL_LP',level,it,raw['profile'],raw['branch'],
                          raw['solver']['linear_slacks'],raw['solver']['total_rows'],flush=True)
                choice=candidates(S,chain,art,merit,basis,rad,rules,guard,checkpoint)
                while True:
                    try:value,report=metered('complete Cauchy ring, both conormals and shared spatial coefficients',next,choice)
                    except StopIteration:break
                    row['models'].append(report);save()
                    if value is None:
                        print('ANGULAR_GAIN_MODEL_STATUS',level,it,report['method'],report.get('error'),report.get('traceback'),flush=True)
                        continue
                    field,co,rq,aq,bank,goal,ids,diffs,jet_weights=value
                    print('ACTUAL_CAUCHY_RING_PROFILE',level,it,report['material']['mode'],report['profile']['profile'],
                          report['profile']['branch'],report['selected_latitudes'],report['full_amplitude_displacement_bound'],flush=True)
                    gains=report['angular_fit']
                    print('ACTUAL_ANGULAR_GAIN_MODEL',level,it,len(report['actual_spatial_gains']),
                          [a['eta'] for a in gains['rows_at_zero']],[a['eta'] for a in gains['chosen_actual_gram']],
                          [(v['tau_k'],v['worst_raw'],v['macro']['distance']) for v in gains['chosen_actual_physics']],
                          gains['offer_only'],flush=True)
                    saved=dict(field=field.name,spatial_unit=co.tolist(),radial_partition=rad.name,nangle=angle.n,
                         radial=rq.tolist(),angular=aq.tolist(),scene=scene(S),material=F.tag(),common_weight_model=True)
                    state['last_full_proposal']=saved;save()
                    for factor in rules['replay_scales']:
                        try:
                            shape=factor*co;r=rq;p=aq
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
                            import traceback
                            state['trials'].append(dict(level=level,it=it,factor=factor,profile=report['profile']['profile'],
                                branch=report['profile']['branch'],error=str(exc),traceback=traceback.format_exc()));save()
                            print('ANGULAR_GAIN_TRIAL_ERROR',level,it,factor,str(exc),flush=True)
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
        import traceback
        if not isinstance(exc,Budget):
            state['unexpected_traceback']=traceback.format_exc()
            print('ANGULAR_CAUCHY_UNRESOLVED',state['unexpected_traceback'],flush=True)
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
    cli.add_argument('--bands',type=Path)
    cli.add_argument('--prior-new',type=Path)
    args=cli.parse_args();run(json.loads(args.config.read_bytes()),args)
