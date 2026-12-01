"""Repair the actual terminal normal planes and the moving peak of the returned translating sphere."""
import argparse
import hashlib
import json
import os
import time
import zipfile
from fractions import Fraction
from pathlib import Path

import numpy as np
from r938_real_local_spatial_jets_at_the_three_extrema_of_the_translating_sphere import LocalRolling
from r938_two_jet_neighborhood_and_full_space_corrections_on_the_retained_translating_time_field import spatial_at
from r938_concentrated_principal_curvature_fields_with_broad_two_jet_transitions import transition_labels
from r938_interior_cartesian_tangent_corrections_for_the_global_translating_sphere_strain import (
    weights,
)
from r938_bounded_spatial_coordinates_and_two_normalized_short_chord_moments import (
    World,time_weights,position_receipt)
from r938_local_normal_compression_of_the_translating_sphere_and_its_two_short_chord_moments import axes,temporal,changed_table,observe,witness_budget
from r938_cartesian_shape_and_ordered_contact_columns_following_the_registered_translating_turn import choose_stations,additional_labels,install,select,install_integrals


def member(path, pin, name):
    data = path.read_bytes()
    if len(data) != pin['bytes'] or hashlib.sha256(data).hexdigest() != pin['sha256']:
        raise ValueError('wrong public archive for run ' + str(pin['run']))
    with zipfile.ZipFile(path) as archive:
        names = [x for x in archive.namelist() if Path(x).name == name]
        if len(names) != 1:
            raise ValueError('expected a unique archived ' + name)
        return json.loads(archive.read(names[0]))


def digest(array):
    return hashlib.sha256(np.ascontiguousarray(array).tobytes()).hexdigest()


def retained_labels(rows):
    labels = set()
    for r in rows:
        names = (r['curvature'][1],r['true_transverse_geodesic_error'][2],r['gram_peak'][0],
                 r['minimum'][0],r['component'][0],r['fixed_connection_tangent_hessian'][2],
                 *r['balls'][1:3],*r['diameter'])
        labels.update(map(tuple,names))
        if r['time'] == 1.:
            labels.update(map(tuple,r['current_strongest_chord_change']['labels']))
    return labels


def peaks(rows):
    return [max(rows,key=key) for key in (lambda x:x['operator'],lambda x:x['curvature'][0],lambda x:x['balls'][0])]


def summary(groups):
    m,k,b = peaks([r for group in groups for r in group])
    return dict(values=[float(m['operator']),float(k['curvature'][0]),float(b['balls'][0])],
                times=[m['time'],k['time'],b['time']],labels=[m['gram_peak'],k['curvature'][1],b['balls'][1:]],
                coincidences=sum(len(r['coincidences']) if isinstance(r['coincidences'],list) else int(r['coincidences'])
                                 for group in groups for r in group))


def main():
    p=argparse.ArgumentParser()
    for arg in ('request','latest','actual20','child','earlier24','donor','grid_ancestor','support_ancestor','out'):
        p.add_argument(arg,type=Path)
    args=p.parse_args()
    cfg=json.loads(args.request.read_bytes())
    args.out.mkdir(parents=True,exist_ok=True)
    cp=cfg['prior_45']
    child=member(args.child,cfg['prior_14'],'state.json')
    prior=np.asarray(child['interior_coefficients'],dtype=float)
    pin=cfg['prior_14']
    if (child['identity']!=pin['identity'] or digest(prior)!=pin['q'] or child['interior_sha256']!=pin['q']
            or child['parent']!=cfg['prior_24'] or child['prior_45']!=cp or child['cursor']!=pin['cursor'] or child['working_retained']!=pin['accepted']
            or child['trials']!=pin['trials'] or child['total_exclusive_ns']!=pin['exclusive_ns']):
        raise ValueError('wrong fourteen-change shape or its scientific account')
    prior24=np.asarray(child['received_24_coefficients'],dtype=float)
    if digest(prior24)!=cfg['prior_24']['q'] or child['received_interior_sha256']!=cfg['prior_24']['q']:
        raise ValueError('the retained 24-change parent basis does not match its array')
    earlier24=member(args.earlier24,cfg['prior_24'],'state.json')
    if (earlier24['identity']!=cfg['prior_24']['identity'] or earlier24['interior_sha256']!=digest(prior24)
            or not np.array_equal(prior24,earlier24['interior_coefficients'])
            or earlier24['total_exclusive_ns']!=cfg['prior_24']['exclusive_ns']
            or earlier24['new_spatial_centers']!=child['received_24_centers']
            or earlier24['new_temporal_windows']!=child['received_24_windows']
            or earlier24['new_spatial_radius']!=child['received_24_radius']):
        raise ValueError('the 24-change receipt, its active basis or its labels differ')
    donor=member(args.donor,cp,'state.json')
    previous=member(args.grid_ancestor,cfg['grid_ancestor'],'state.json')
    supports=member(args.support_ancestor,cfg['label_ancestor'],'summary.json')
    old=np.asarray(donor['node_coefficients'],dtype=float)
    if (donor['identity']!=cp['identity'] or digest(old)!=cp['q'] or donor['coefficient_sha256']!=cp['q']
            or donor['total_exclusive_ns']!=cp['exclusive_ns'] or donor['cursor']!=45
            or donor['trials']!=583 or donor['working_retained']!=45 or donor['radius']!=cfg['radius']
            or donor['parent']!=cfg['grid_ancestor'] or donor['paid_30_endpoint_return']!=cfg['label_ancestor']
            or previous['identity']!=cfg['grid_ancestor']['identity'] or supports['identity']!=cfg['label_ancestor']['identity']
            or donor['time_nodes']!=cfg['times']):
        raise ValueError('wrong 45-change physical state, its source grid or its reference')
    end=donor['exact_endpoint_supports'][-1]
    if child['endpoint_receipt']!=end or digest(old)!=child['retained_45_coefficients_sha256'] or not np.array_equal(old,child['retained_45_coefficients']):
        raise ValueError('endpoint receipt or full 45-array differs')
    if (end['stage']!='final actual shape' or not end['both_continuous_amplitudes'] or
            end['material_lower_1e8']!=21538749 or end['image_lower_1e8']!=8430253):
        raise ValueError('the actual 45-change endpoint receipt is missing')
    ts=np.asarray(cfg['times'])
    windows=cfg['new_temporal_windows']
    parent=member(args.actual20,cfg['parent'],'state.json')
    received=np.asarray(parent['interior_coefficients'],dtype=float);expected=cfg['parent']
    if (parent['identity']!=expected['identity'] or digest(received)!=expected['q']
        or parent['interior_sha256']!=expected['q'] or parent['parent']!=pin or parent['prior_24']!=cfg['prior_24']
        or parent['prior_45']!=cp or parent['working_retained']!=expected['accepted'] or parent['cursor']!=expected['cursor']
        or parent['trials']!=expected['trials'] or parent['total_exclusive_ns']!=expected['exclusive_ns']
        or parent['endpoint_receipt']!=end or parent['received_14_sha256']!=digest(prior)
        or not np.array_equal(parent['received_14_coefficients'],prior)
        or parent['received_24_sha256']!=digest(prior24) or not np.array_equal(parent['received_24_coefficients'],prior24)
        or parent['retained_45_coefficients_sha256']!=digest(old) or not np.array_equal(parent['retained_45_coefficients'],old)):
        raise ValueError('wrong twenty-change field, preceding positions, endpoint interval receipt or charges')
    latest=member(args.latest,cfg['latest'],'state.json');lp=cfg['latest']
    bounded=np.asarray(latest['position_coefficients'],dtype=float)
    if (latest['identity']!=lp['identity'] or digest(bounded)!=lp['q'] or latest['coefficient_sha256']!=lp['q']
        or latest['parent']!=expected or latest['inherited_20_sha256']!=digest(received) or latest['cursor']!=lp['cursor']
        or latest['working_retained']!=lp['accepted'] or latest['trials']!=lp['trials'] or latest['total_exclusive_ns']!=lp['exclusive_ns']
        or latest['temporal_windows']!=windows or latest['terminal_start']!=cfg['terminal_start']
        or latest['endpoint_receipt']!=position_receipt(bounded[-1],end)):
        raise ValueError('incorrect movable-end shape, its physical time fields, or its observed cost')
    frame_parent=latest['spatial_frames'];steps=[];global_changes=0
    clock=time.perf_counter_ns();io_ns=0;fees={};snapshots=[];history=[];groups=[];frames=[];q=None;receipt=None
    accepted=trials=0
    def io(fun):
        nonlocal io_ns
        t=time.perf_counter_ns()
        try:return fun()
        finally:io_ns+=time.perf_counter_ns()-t

    def pay(k,fun):
        t=time.perf_counter_ns()
        try:return fun()
        finally:fees[k]=fees.get(k,0)+time.perf_counter_ns()-t

    def save(tag):
        costs=dict(fees);costs['remaining_numerical_control']=max(0,time.perf_counter_ns()-clock-io_ns-sum(costs.values()))
        def write():
            text=json.dumps(steps,sort_keys=True,separators=(',',':'),allow_nan=False)
            rec=dict(identity=cfg['identity'],parent=lp,earlier_twenty=expected,prior_14=pin,prior_24=cfg['prior_24'],prior_45=cp,
                inherited_20_sha256=digest(received),parent_table_sha256=digest(bounded),new_physical_maps=steps,
                maps_sha256=hashlib.sha256(text.encode()).hexdigest(),base_endpoint=latest['endpoint_receipt'],
                endpoint_receipt=receipt,whole_peak_changes=global_changes,radius=cfg['radius'],current_observations=groups,
                snapshots=snapshots,history=history,status=tag,working_retained=accepted,cursor=len(history),
                trials=trials,cost_ns=costs,total_exclusive_ns=sum(costs.values()),continuous_solution=False)
            tmp=args.out/'state.tmp';tmp.write_text(json.dumps(rec,allow_nan=False)+'\n');os.replace(tmp,args.out/'state.json')
            return rec
        return io(write)
    try:
        # Use every material label in the two grids on which the principal run reported
        # its maxima, including archived narrow-core transition stencils.
        earlier=previous['selected']+previous['independent']
        returned=donor['selected']+donor['independent']
        previously=sum(child['actual_monitor'],[])
        hot=retained_labels(earlier)|retained_labels(returned)|retained_labels(previously)|set(map(tuple,donor['local_cartesian_centers']))|set(map(tuple,child['new_spatial_centers']))|set(map(tuple,child['received_24_centers']))
        grid24=sum(earlier24['actual_monitor'],[])
        hot|=retained_labels(grid24)
        for row in supports['records']:
            hot.update(map(tuple,row['labels']))
        strength=donor['material_clock_strength']
        radii=cfg['advected_radii']
        stations=parent['advected_stations']
        if parent['advected_radii']!=radii or parent['strength']!=strength:raise ValueError('wrong spatial transport')
        oldrows=sum(parent['actual_monitor'],[]);hot|=retained_labels(oldrows)
        latest_rows=sum(latest['current_observations'],[]);hot|=retained_labels(latest_rows)
        if not stations:
            raise ArithmeticError('no measured interior metric peak')
        all_times=sorted(set(float(t) for t in cfg['times']+cfg['independent_times']+cfg['new_times']))
        all_times=sorted(set(all_times)|{float(r['time']) for r in previously+oldrows+latest_rows})
        meshes=[]
        for i,size in enumerate(cfg['monitor_sizes']):
            labels=hot|transition_labels(earlier,.5*i)|transition_labels(returned,.5*i)|transition_labels(previously,.5*i)
            labels|=transition_labels(grid24,.5*i)|transition_labels(oldrows,.5*i)|transition_labels(latest_rows,.5*i)
            labels|=additional_labels(stations,cfg['tracking_times'],strength,radii,bool(i))
            m=pay('construct_complete_material_reference_and_grid',
                lambda:LocalRolling(size,labels,donor['original_centers'],donor['new_centers'],
                                    donor['peak_centers'],all_times,independent=bool(i)))
            old_width,middle_width,recent_width=pay('restore_both_physical_parents_and_install_the_translated_shape',
                lambda:install(m,donor,child,stations,radii))
            if (old_width!=old.shape[1] or prior24.shape!=(len(child['received_24_windows']),middle_width,3)
                    or prior.shape!=(len(child['new_temporal_windows']),recent_width,3)):
                raise ValueError('restored spatial basis has a different width')
            meshes.append(m)
        if old.shape[0]!=2*len(ts)-1+2*len(donor['additional_time_windows']):
            raise ValueError('incompatible returned temporal basis')
        count=pay('install_same_spatial_fields_on_short_contact_segments',
            lambda:install_integrals(meshes,donor,child,stations,radii))
        if received.shape!=(len(parent['new_temporal_windows']),meshes[0].nvar,3):
            raise ValueError('received translating-coordinate tensor width differs')
        def restore_positions():
            reference=[{},{}]
            for i,m in enumerate(meshes):
                for t in all_times:
                    base=np.zeros((m.nvar,3));v=spatial_at(ts,old,t);base[:len(v)]=v
                    base[:prior24.shape[1]]+=np.einsum('i,ijk->jk',weights(t,child['received_24_windows']),prior24)
                    base[:prior.shape[1]]+=np.einsum('i,ijk->jk',weights(t,child['new_temporal_windows']),prior)
                    base+=np.einsum('i,ijk->jk',weights(t,parent['new_temporal_windows']),received)
                    select(m,t)
                    Y=m.primitives[t]+m.b@base
                    ms=[np.stack(tab.moments(t,(),np.empty(0),base),axis=1) for tab in m.short.tables]
                    reference[i][t]=(Y,ms)
            return reference
        reference=pay('restore_real_twenty_change_spatial_positions_all_six_jets_and_both_parent_short_integrals',restore_positions)
        def restore_last():
            data=[{},{}]
            for i,m in enumerate(meshes):
                world=World(m,reference[i],frame_parent)
                for t in all_times:
                    w=time_weights(t,windows,cfg['terminal_start']);z=np.einsum('i,ijk->jk',w,bounded)
                    Y,B,mt=world.tables(t)
                    data[i][t]=(Y+B@z,[v.old+v.coeff@z for v in mt])
                    world.cache.clear()
            return data
        actual=pay('restore_the_actual_movable_endpoint_table_and_its_measured_two_weighted_chord_integrals',restore_last)
        del reference
        def read(i,t,item):return observe(meshes[i],t,*item,cfg['radius'])
        def all_rows():
            return [[read(i,t,actual[i][t])[0] for t in all_times] for i in range(2)]
        groups=pay('both_full_physical_grids_before_the_new_directional_normal_compressions',all_rows)
        receipt=witness_budget(latest['endpoint_receipt'],steps);starting=summary(groups);initial=np.asarray(starting['values'])
        snapshots.append(dict(stage='restored new twenty',**starting,endpoint=receipt));save('restored')
        io(lambda:print('R938_ROLLING_NORMAL_INITIAL',json.dumps(snapshots[-1]),flush=True))
        def proposal(k):
            kind=cfg['schedule'][k%len(cfg['schedule'])]
            fun=(lambda r:r['operator']) if kind=='metric' else (lambda r:r['curvature'][0]) if kind=='curvature' else (lambda r:r['balls'][0])
            net,row=max(((i,r) for i,data in enumerate(groups) for r in data),key=lambda v:fun(v[1]))
            t=row['time'];label=(row['gram_peak'][0] if kind=='metric' else row['curvature'][1] if kind=='curvature' else row['balls'][1])
            ix=meshes[net].labels.index(tuple(label));Y,normal,_,dirs,eig,*_=read(net,t,actual[net][t])[1]
            if kind=='metric':
                sid=int(np.argmax(abs(eig[ix]-1)));v=dirs[ix,:,sid]@Y[ix,1:3]
                gain=np.clip(1.-1./np.sqrt(eig[ix,sid]),-.84,.84)
            else:v=normal[ix];gain=np.clip(1.-1./max(fun(row),1.005),.05,.88)
            axis=axes(v);amp=float(np.clip(gain/(axis[2]@axis[2]),-.9,.9))
            widths=cfg['widths'][(k//len(cfg['schedule']))%len(cfg['widths'])]
            r=cfg['terminal_time_width'] if t==1. else min(cfg['interior_time_width'],.92*t,.92*(1.-t))
            if t==0. or r<=0.:return None
            return dict(source_label=list(label),source_net=int(net),source_kind=kind,phase=float(t),time_radius=float(r),
                center=Y[ix,0].tolist(),axes=axis.tolist(),normal_scale=widths[2],lateral=widths[:2],amplitude=amp)
        def target(record,spec):
            i=spec['source_net'];t=spec['phase'];j=all_times.index(t)
            r=record[i][j]
            return (r['operator'] if spec['source_kind']=='metric' else r['curvature'][0] if spec['source_kind']=='curvature' else r['balls'][0])
        stop=time.monotonic()+cfg['search_seconds']
        for k in range(cfg['visits']):
            if time.monotonic()>stop:break
            spec=pay('select_the_attained_true_tangent_or_principal_normal_and_freeze_a_dyadic_frame',lambda:proposal(k))
            before=summary(groups);b=np.asarray(before['values']);event=dict(visit=k,spec=spec,before=before,attempts=[])
            history.append(event)
            if spec is None:save('fixed initial phase');continue
            affected={t:temporal(t,spec) for t in all_times if temporal(t,spec)>0.}
            def design():
                return {(i,t):changed_table(meshes[i],*actual[i][t],spec) for i in range(2) for t in affected}
            delta=pay('single_position_six_jets_and_both_moments_of_the_new_monotone_spatial_map',design)
            for scale in cfg['fractions']:
                offer=dict(spec,amplitude=scale*spec['amplitude'])
                cert=witness_budget(latest['endpoint_receipt'],steps+[offer]);trials+=1
                line=dict(amplitude=offer['amplitude'],fraction=scale,endpoint=cert);event['attempts'].append(line)
                if not cert['material_proved'] or not cert['image_proved']:continue
                def trial_shape():
                    changed={};out=[lst.copy() for lst in groups]
                    for (i,t),(dY,dM) in delta.items():
                        z=affected[t]*offer['amplitude'];Y,M=actual[i][t]
                        val=Y+z*dY,[u+z*v for u,v in zip(M,dM,strict=True)]
                        changed[i,t]=val;out[i][all_times.index(t)]=read(i,t,val)[0]
                    return changed,out
                try:changed,test=pay('whole_material_gram_curvature_and_both_orders_on_every_changed_time',trial_shape)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
                    line['error']=repr(ex);continue
                after=summary(test);a=np.asarray(after['values']);good=np.all(a<=b+1.e-9) and np.sum((b-a)/initial)>1.e-8
                # A finite plateau may live on both nets or several times. A
                # local repair may proceed while the three global peaks stay fixed.
                local=(np.all(a<=b+1.e-9) and target(test,spec)<target(groups,spec)-1.e-7)
                line.update(actual=after,global_peak_drop=bool(good),local_peak_drop=bool(local),
                            selected_net_peak_before=target(groups,spec),selected_net_peak_after=target(test,spec))
                if not after['coincidences'] and (good or local):
                    for (i,t),val in changed.items():actual[i][t]=val
                    groups=test;receipt=cert;steps.append(offer);accepted+=1;global_changes+=int(good)
                    line['retained']=True;snapshots.append(dict(stage='physical change '+str(accepted),**after,endpoint=cert))
                    break
            save('completed physical map visit')
        result=save('completed')
        io(lambda:print('R938_ROLLING_NORMAL_RETURN',json.dumps(dict(identity=cfg['identity'],maps=result['maps_sha256'],
            accepted=accepted,global_peak_changes=global_changes,cursor=len(history),trials=trials,exclusive_ns=result['total_exclusive_ns'],
            initial=starting,current=summary(groups),terminal=receipt)),flush=True))
    except BaseException as exc:
        save('error after measured scientific work: '+repr(exc));raise

if __name__=='__main__':main()
