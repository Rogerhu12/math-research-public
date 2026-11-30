"""Solve three coupled finite fields on the fixed broad shoulder: true Cartesian, radial and angular material controls."""
import argparse
import hashlib
import json
import time
import zipfile
from pathlib import Path

import numpy as np
from r885_complete_named_scientific_operands import put,aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_actual_broad_shoulder_and_shared_closed_material import Material,A,B
from r935_continue_the_actual_broad_shoulder_with_full_latitude_motion import restore,boundary_and_sections
from r935_continue_the_broad_shoulder_with_curvature_and_image_restoration import pose_history
from r935_solve_the_normalized_full_rings_on_the_actual_broad_shoulder import replay,score
from r935_solve_the_same_metric_inside_the_complete_ring_projection import registered_parent,whole_grids,scene,json_ready
from r935_solve_for_the_same_radius_profile_transport_and_held_geometry import full_parent
from r935_solve_the_spatial_endpoint_bounds_on_the_complete_broad_shoulder import transport_parent
from r935_whole_core_sparse_cartesian_spline_differential import Surface
from r935_finite_metric_cones_for_whole_latitudes import SupportedBasis
from r935_solve_the_whole_actual_broad_shoulder import observe,FAIL
from r935_wide_turn_physical_restoration_on_the_same_complete_material import compact,improves
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_postregistered_shell_and_clamped_spatial_jets import snapshot
from r935_interior_calibrated_geodesics_and_multiscale_cartesian_rows import physical_rows,angular_registration_invariants
from r935_joint_positive_longitude_and_cartesian_metric_cones import Registered as LongitudeRegistered
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import (
    CentralField,FullRegistered,EarlierCloud,composition,factors,height,identity)
from r935_finite_cartesian_and_two_material_coordinate_coframe_bounds import proposals
from r935_disconnected_hard_grips_and_bidirectional_whole_image_separation import geometric


def chord_parent(S,path,pin):
    data=path.read_bytes()
    if len(data)!=pin['size'] or hashlib.sha256(data).hexdigest()!=pin['sha256']:
        raise ValueError('incorrect complete Cartesian and interior-distance scientific state')
    with zipfile.ZipFile(path) as archive:
        files=[s for s in archive.namelist() if s.split('/')[-1]=='summary.json']
        if len(files)!=1:raise ValueError('ambiguous complete Cartesian state')
        src=json.loads(archive.read(files[0]))
    if src['material']!=S.base.tag() or src['lineage'][-1]['scene']!=scene(S):
        raise ValueError('registered parent and material of the Cartesian bond state differ')
    for op in src['accepted']:
        if op['parent']!=scene(S):raise ValueError('Cartesian-parent input mismatch')
        S=Surface(S,SupportedBasis(*op['grid']),op['coefficients'])
        if op['scene']!=scene(S):raise ValueError('Cartesian-parent reconstruction mismatch')
    return S,dict(source=pin,status=src['status'],accepted=len(src['accepted']),scene=scene(S),
        prior_calls=src['calls'],prior_costs=src['costs'],prior_unbooked_operator_times=src.get('new_operator_times',{}))


def raw_check(Y,diffs):
    peak=np.zeros(6);metric_error=0.;spectrum_error=0.;chart_error=0.
    for d in diffs:
        ix=np.arange(0,len(d.grid.y),max(1,len(d.grid.y)//67))
        y=d.grid.y[ix];th=d.grid.p[ix]
        fwd=Y.chart.forward(y,th);yp,pp=fwd[:,0].T
        inv=Y.chart.inverse(yp,pp)
        ident=composition(fwd,inv)
        truth=np.zeros_like(ident);truth[:,0]=fwd[:,0];truth[:,1,0]=1.;truth[:,2,1]=1.
        chart_error=max(chart_error,float(np.max(abs(ident-truth))))
        ref=Y.base.reference(yp)['M'];raw=d.six[ix]+Y.basis.value(y,th,Y.shape)
        raw_target=fwd[:,1:3]@ref@fwd[:,1:3].swapaxes(1,2)
        A=np.linalg.solve(np.linalg.cholesky(raw_target),raw[:,1:3])
        eig=np.linalg.eigvalsh(A@A.swapaxes(1,2))
        for beta in (0.,np.pi*.413,np.pi):
            z=Y.orbit(yp,pp-beta,beta)['six']
            back=composition(z,fwd)
            peak=np.maximum(peak,np.max(abs(back-rotate(raw,beta)),axis=(0,2)))
            B=np.linalg.solve(np.linalg.cholesky(ref),z[:,1:3]);actual=B@B.swapaxes(1,2)
            spectrum_error=max(spectrum_error,float(np.max(abs(np.linalg.eigvalsh(actual)-eig))))
            target_check=fwd[:,1:3]@(z[:,1:3]@z[:,1:3].swapaxes(1,2))@fwd[:,1:3].swapaxes(1,2)
            metric_error=max(metric_error,float(np.max(abs(raw[:,1:3]@raw[:,1:3].swapaxes(1,2)-target_check))))
    if not np.isfinite(np.r_[peak,metric_error,spectrum_error,chart_error]).all() or peak.max()>4e-7 or max(metric_error,spectrum_error)>3e-8 or chart_error>2e-7:
        raise ArithmeticError('finite two-coordinate six-jet replay discrepancy: '+str((peak,metric_error,spectrum_error,chart_error)))
    return dict(forward_two_jet_errors=peak.tolist(),raw_Gram_error=metric_error,fixed_spectrum_error=spectrum_error,
                inverse_two_jet_error=chart_error)


def check_nonzero_material_map(S,basis,rad,rules,grids):
    """Check the two-jet at a small nonzero deformation, separately from model fitting and acceptance."""
    count=rules['angle_count'];q=np.zeros((basis.radial_count,count+1))
    q[len(q)//2,0]=.003
    q[len(q)//2,1:]=.026*np.cos(2*np.pi*np.arange(count)/count)
    r=np.zeros(rad.shape);r[len(r)//2]=.00015*np.sin(2*np.pi*np.arange(rad.shape[1])/rad.shape[1])
    shape=np.zeros((basis.size,3));shape[len(shape)//2,2]=.00003
    Y=FullRegistered(S,basis,shape,rad,count,r,q)
    cross=raw_check(Y,grids)
    y=np.array([.193509,.341287,.476291,.587919,.886331])
    p=np.array([.2147,1.8579,2.6723,4.1771,5.9013]);base=Y.orbit(y,p,0.)['six']
    fd=[]
    for k,v in enumerate(((.8,.37),(-.31,.95))):
        h=2.**-17
        plus=Y.orbit(y+h*v[0],p+h*v[1],0.)['six']
        minus=Y.orbit(y-h*v[0],p-h*v[1],0.)['six']
        actual=(plus[:,:3]-minus[:,:3])/(2*h)
        predicted=np.stack((v[0]*base[:,1]+v[1]*base[:,2],v[0]*base[:,3]+v[1]*base[:,4],
                            v[0]*base[:,4]+v[1]*base[:,5]),axis=1)
        fd.append(dict(direction=v,absolute=np.max(abs(actual-predicted),axis=(0,2)).tolist(),
                  relative=float(np.linalg.norm(actual-predicted)/max(1.,np.linalg.norm(predicted)))))
    ys=np.array([0.,A,1.]);ps=np.array([.6,4.3,2.7]);port=Y.chart.forward(ys,ps)
    radial_seam=float(np.max(abs(port[:,:,0]-identity(ys,ps)[:,:,0])))
    hard=float(np.max(abs(Y.orbit(ys[[0,2]],ps[[0,2]],.7)['six']-S.orbit(ys[[0,2]],ps[[0,2]],.7)['six'])))
    debits=[]
    for d in grids:
        raw,p=d.grid.y,d.grid.p
        width=Y.chart.radius*np.maximum(0.,np.asarray(rad.matrices(raw,p)[0].sum(axis=1)).ravel())
        al,ah,dl,dh=factors(S.base,raw,width)
        errors=[]
        for i in range(0,len(raw),192):
            t=raw[i:i+192];a=p[i:i+192];f=Y.chart.forward(t,a)[:,0,0]
            M=S.base.reference(f)['M'];av=np.sqrt(M[:,0,0])/height(S.base,f)[1];dr=np.sqrt(M[:,1,1])
            errors.append(float(np.max(np.stack((al[i:i+192]-av,av-ah[i:i+192],dl[i:i+192]-dr,dr-dh[i:i+192])))))
        debits.append(max(errors))
    if not np.isfinite(np.r_[hard,radial_seam,debits]).all() or max(hard,radial_seam,*debits)>2e-8:
        raise ArithmeticError('nonzero chart changed a hard jet or exceeded its coframe envelope')
    return dict(inverse=cross,finite_differences=fd,complete_hard_six=hard,
                actual_central_radial_seam=radial_seam,largest_envelope_excess=debits,
                global_chart_control_margins=Y.chart.degrees)


def longitude_parent(S,path,pin,states):
    data=path.read_bytes()
    if len(data)!=pin['size'] or hashlib.sha256(data).hexdigest()!=pin['sha256']:
        raise ValueError('incorrect joint sphere and longitude source')
    with zipfile.ZipFile(path) as archive:
        files=[n for n in archive.namelist() if n.split('/')[-1]=='summary.json']
        if len(files)!=1:raise ValueError('ambiguous joint source summary')
        src=json.loads(archive.read(files[0]))
    if src['material']!=S.base.tag() or src['initial_scene']!=scene(S):raise ValueError('joint input mismatch')
    for op in src['accepted']:
        if op['parent']!=scene(S):raise ValueError('joint source chain mismatch')
        S=LongitudeRegistered(S,SupportedBasis(*op['grid']),np.asarray(op['spatial']),op['nangle'],op['angular'])
        if op['scene']!=scene(S):raise ValueError('joint source field mismatch')
        states.append(S)
    return S,dict(source=pin,status=src['status'],accepted=len(src['accepted']),scene=scene(S),
                  costs=src['costs'],calls=src['calls'],operator_timing=src['operator_timing'])


def geom_compact(parts):
    return [(w['max_violation'],w['max_seam'],w['unidentified_vertex_coincidences'],
             min(b['squared_clearance'] for p in w['phases'] for b in p['both_ordered_balls']),
             max(p['curvature_radius_product'] for p in w['phases']),w['whole_body_hold_lower'],w['hold_required'])
            for w in parts]


def run(cfg,args):
    book=PublicRun(cfg['seconds'],cfg['cache_mb']);out=Path(cfg['output']);out.mkdir(parents=True,exist_ok=True)
    F=Material(book,cfg['panels']);S,h1=restore(F,args.first,cfg)
    S,h2=pose_history(S,args.second,cfg);S,h3=replay(S,args.last,cfg)
    S,guard,h4=registered_parent(S,args.normalized,cfg['normalized'])
    lineage=[h1,h2,h3,h4]
    if args.projector:
        S,h=full_parent(S,args.projector,cfg['projector']);lineage.append(h)
    if args.transport:
        S,h=transport_parent(S,args.transport,cfg['transport_parent'])
        with zipfile.ZipFile(args.transport) as archive:
            names=[p for p in archive.namelist() if p.split('/')[-1]=='summary.json']
            assert len(names)==1
            parent_summary=json.loads(archive.read(names[0]))
        h.update(prior_calls=parent_summary['calls'],prior_costs=parent_summary['costs'])
        h['operations']=[dict(method=m['direction']['method'],angle=m['angle'],scale=m['scale'],
            nonzero_controls_by_column=(np.abs(np.asarray(m['co'])).max(axis=0)>0).tolist())
            for m in parent_summary['accepted']]
        print('actual preceding five-field source',h['operations'],sum(h['prior_calls'].values()),
              sum(h['prior_costs'].values()),flush=True)
        lineage.append(h)
    if args.chords:
        S,h=chord_parent(S,args.chords,cfg['chord_parent']);lineage.append(h)
    states=[S]
    if args.longitude:
        S,h=longitude_parent(S,args.longitude,cfg['longitude_parent'],states);lineage.append(h)
    st=dict(material=F.tag(),lineage=lineage,initial_scene=scene(S),accepted=[],trials=[],operators=[],
        levels=[],continuous=False,whole_qualification=False,operator_timing={})
    save=lambda:put(out/'summary.json',json_ready(st))
    pending=None
    def timed(name,fn,*arguments):
        start=time.perf_counter_ns();booked=sum(book.work.values())
        try:return fn(*arguments)
        finally:
            rec=st['operator_timing'].setdefault(name,dict(calls=0,inclusive_ns=0,previously_booked_nested_ns=0))
            rec['calls']+=1;rec['inclusive_ns']+=time.perf_counter_ns()-start
            rec['previously_booked_nested_ns']+=sum(book.work.values())-booked
    def remember():
        if pending is not None:
            st['best_retained']=dict(operation=pending[2],metrics=compact(pending[3]))
        else:st.pop('best_retained',None)
        save()
    def commit():
        nonlocal S,pending
        if pending is None:return
        _,S,op,merit=pending;states.append(S);st['accepted'].append(op);pending=None;remember()
        print('accepted jointly tested entity',op['shape_changed'],op['chart_changed'],op['method'],compact(merit),flush=True)
    def previous_clouds(nets,phases,extra=None):
        chain=states if extra is None else states+[extra]
        return [geom_compact(geometric(EarlierCloud(x,chain[j+1:]),nets,phases))
                for j,x in enumerate(chain[:-1])]
    def selection(merit,clouds):
        rows=[]
        for j,old in enumerate(merit['physical']):
            allrows=[w[j] for w in clouds]
            rows.append(dict(old,max_violation=max([old['max_violation']]+[w[0] for w in allrows]),
                   max_seam=max([old['max_seam']]+[w[1] for w in allrows]),
                   unidentified_vertex_coincidences=bool(old['unidentified_vertex_coincidences'] or any(w[2] for w in allrows))))
        return dict(merit,physical=rows)
    save()
    try:
        for k,lv in enumerate(cfg['levels']):
            knots=np.unique(np.r_[np.linspace(0.,1.,lv['radial_intervals']+1),A,B])
            basis=SupportedBasis(knots,lv['angular_modes'],guard)
            full,ph=whole_grids(book,lv,cfg,basis,F,False);small,cp=whole_grids(book,lv,cfg,basis,F,True)
            # Preserve the curvature point measured outside the first work grid of the longitude run.
            # The independent holdout keeps its own radial and angular sample set.
            for nets,phases in ((small,cp),(full,ph)):
                for o in nets[:2]:
                    phases.extend(float(np.min(np.remainder(a-o.p,2*np.pi))) for a in cfg['retained_longitude_curvature_angles'])
                phases[:]=sorted(set(v for v in phases if 0.<=v<=np.pi))
            hold=np.linspace(0,np.pi,2*lv['phases']+1).tolist()
            rules=lv['three_fields'];rad=CentralField(*rules['radial_partition'])
            for it in range(lv['iterations']):
                baseline,old=observe(S,full[:2],ph);short,orig=observe(S,small[:2],cp)
                print('complete coupled parent',k,it,scene(S),compact(old),flush=True)
                gprev=geom_compact(old['physical'])
                ancestor_geometry=previous_clouds(full[:2],ph)
                original_clouds=ancestor_geometry+[gprev]
                old_gate=selection(old,ancestor_geometry)
                phys,grids,ds=timed('physical geometry and true six-jet spatial columns',physical_rows,S,short,orig['physical'],basis,rules)
                if 'nonzero_two_coordinate_validation' not in st:
                    smoke=timed('nonzero coupled map both signed finite directions and hard-jet check',
                                check_nonzero_material_map,S,basis,rad,rules,grids)
                    st['nonzero_two_coordinate_validation']=smoke;save()
                    print('actual nonzero two-coordinate and physical chart check',smoke,flush=True)
                operator=dict(level=k,it=it,scene=scene(S),metrics=compact(old),models=[],
                    spatial_columns=3*basis.size,angular_columns=basis.radial_count*(rules['angle_count']+1),
                    radial_columns=rad.size,physical_constraints=phys[0].shape[0],all_original_physical_clouds=original_clouds,
                    necessary=[angular_registration_invariants(v,j.six) for v,j in zip(short,grids,strict=True)])
                st['operators'].append(operator);save()
                models=proposals(S,grids,ds,basis,rad,rules['angle_count'],phys,rules)
                i=-1
                while True:
                    try:
                        candidate,method=timed('separate next finite two-coordinate coframe and curvature model',next,models)
                    except StopIteration:break
                    i+=1;operator['models'].append(method);save()
                    print('two-coordinate central material model',k,it,i,method['control_margins'],method['iterations'][-1],flush=True)
                    if candidate is None:continue
                    shape,rq,q=candidate
                    cases=[('spatial and both material coordinates',factor,shape,rq,q) for factor in rules['scales']]
                    if i==0:
                        cases.extend((('both coordinates alone',1.,np.zeros_like(shape),rq,q),
                                      ('spatial field alone',1.,shape,np.zeros_like(rq),np.zeros_like(q))))
                    for kind,factor,spatial,radial,angular in cases:
                        try:
                            co=factor*spatial;cr=factor*radial;ca=factor*angular
                            shape_changed=bool(np.any(co!=0));radial_changed=bool(np.any(cr!=0))
                            chart_changed=radial_changed or bool(np.any(ca!=0))
                            if not(shape_changed or chart_changed):continue
                            Y=FullRegistered(S,basis,co,rad,rules['angle_count'],cr,ca)
                            checked=timed('independent composed raw and material two-jet check',raw_check,Y,grids)
                            # Both old raw-label geometry and independently re-inverted fixed-label geometry are measured.
                            # Old lists of named contact and curvature points survive an otherwise pure registration.
                            _,merit=observe(Y,full[:2],ph);fixed=geom_compact(merit['physical'])
                            if shape_changed:
                                if not chart_changed and len(states)==1:raw_clouds=[fixed]
                                else:raw_clouds=previous_clouds(full[:2],ph,Y)
                            else:raw_clouds=original_clouds
                            new_gate=selection(merit,raw_clouds)
                            # Compare the worse of the two coordinate samplings to the original geometric gates.
                            def robust(old,new):
                                return all(np.isfinite([*n[:2],*n[3:]]).all() and
                                   n[0]<=max(1e-7,o[0]+1e-8) and n[1]<=max(1e-7,o[1]+1e-9) and not n[2] and
                                   n[3]>=min(-1e-7,o[3]-1e-8) and n[4]<=max(1.+1e-7,o[4]+1e-8) and
                                   n[5]-n[6]>=min(-1e-7,o[5]-o[6]-1e-8) for o,n in zip(old,new,strict=True))
                            eligible=bool(improves(new_gate,old_gate) and robust(gprev,fixed) and
                                all(robust(a,b) for a,b in zip(original_clouds,raw_clouds,strict=True)))
                            ev=dict(level=k,it=it,index=i,scale=factor,method=method['method'],eligible=eligible,
                                shape_changed=shape_changed,chart_changed=chart_changed,radial_changed=radial_changed,
                                field_test=kind,positive_margins=Y.chart.degrees,
                                history_of_physical_clouds=raw_clouds,fixed_material_geometry=fixed,**checked,**compact(merit))
                            st['trials'].append(ev);remember()
                            print('coupled finite physical trial',k,it,i,factor,method['method'],ev['eta'],ev['curvature'],
                                  ev['ball_slack'],ev['full_image'],raw_clouds,eligible,flush=True)
                            if eligible:
                                op=dict(parent=scene(S),scene=scene(Y),grid=basis.name,nangle=rules['angle_count'],
                                    spatial=co.tolist(),radial_partition=rad.name,radial=cr.tolist(),angular=ca.tolist(),
                                    factor=factor,field_test=kind,method=method,shape_changed=shape_changed,radial_changed=radial_changed,
                                    chart_changed=chart_changed,registered_two_jet_replay=checked)
                                val=score(new_gate)
                                if pending is None or val<pending[0]:
                                    first=pending is None;pending=(val,Y,op,merit);remember()
                                    if first:
                                        _,third=observe(Y,[full[2]],hold)
                                        st.setdefault('holdout_after_independent_two_grid_decision',[]).append(
                                            dict(scene=scene(Y),metrics=compact(third),closed=third['physical'][0],
                                                 earlier_labels=previous_clouds([full[2]],hold,Y)))
                                        remember()
                        except FAIL as ex:
                            st['trials'].append(dict(level=k,it=it,index=i,scale=factor,method=method['method'],field_test=kind,error=str(ex)))
                            print('coupled unresolved trial',k,it,i,factor,str(ex),flush=True);remember()
                if pending is None:break
                commit()
            report=[]
            for j,o in enumerate(full):
                g,v=observe(S,[o],ph if j<2 else hold)
                sec=boundary_and_sections(S,g[0]);summary=compact(v)
                report.append(dict(metrics=summary,closed=v['physical'][0],sections=sec,
                    earlier_labels=previous_clouds([o],ph if j<2 else hold),
                    latitude=angular_registration_invariants(g[0],S.orbit(g[0].y,g[0].p,0.)['six'])))
                print('complete coupled material and shell verification',k,j,summary,sec['entire'],flush=True)
            st['levels'].append(report);st['exports']=write_meshes(S,full[2],[0.,np.pi/2,np.pi],out,snapshot);save()
        st['status']='complete finite Cartesian, radial and longitude search'
    except (Budget,*FAIL) as exc:
        st['status']=('budget at ' if isinstance(exc,Budget) else 'unresolved ')+str(exc)
        if pending is not None:commit()
    finally:
        st['calls']=dict(book.calls);st['costs']=dict(book.work);save()
        print('coupled final',st.get('status'),len(st['accepted']),sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for key in ('config','first','second','last','normalized'):cli.add_argument('--'+key,required=True,type=Path)
    for key in ('projector','transport','chords','longitude'):cli.add_argument('--'+key,type=Path)
    args=cli.parse_args();run(json.loads(args.config.read_bytes()),args)
