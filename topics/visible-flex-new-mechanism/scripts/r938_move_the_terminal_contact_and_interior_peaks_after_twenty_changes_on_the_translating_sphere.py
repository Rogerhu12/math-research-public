"""Move the true rolling endpoint with bounded spatial coordinates and transfer both normalized contact moments."""
import argparse
import hashlib
import json
import os
import time
import zipfile
from pathlib import Path

import numpy as np
from r938_real_local_spatial_jets_at_the_three_extrema_of_the_translating_sphere import LocalRolling
from r938_two_jet_neighborhood_and_full_space_corrections_on_the_retained_translating_time_field import spatial_at
from r938_concentrated_principal_curvature_fields_with_broad_two_jet_transitions import transition_labels
from r938_interior_cartesian_tangent_corrections_for_the_global_translating_sphere_strain import (
    constraints, weights,
)
from r938_joint_metric_curvature_and_contact_columns_on_the_actual_twenty_four_change_rolling_path import joint
from r938_bounded_spatial_coordinates_and_two_normalized_short_chord_moments import (
    World,time_weights,position_receipt,clamp_terminal_step)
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
    for arg in ('request','actual20','child','earlier24','donor','grid_ancestor','support_ancestor','out'):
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
            rec=dict(identity=cfg['identity'],parent=expected,prior_14=pin,prior_24=cfg['prior_24'],prior_45=cp,
                inherited_20_sha256=digest(received),inherited_14_sha256=digest(prior),inherited_24_sha256=digest(prior24),
                inherited_45_sha256=digest(old),base_endpoint=end,endpoint_receipt=receipt,spatial_frames=frames,
                temporal_windows=windows,terminal_start=cfg['terminal_start'],radius=cfg['radius'],
                position_coefficients=None if q is None else q.tolist(),coefficient_sha256=None if q is None else digest(q),
                current_observations=groups,snapshots=snapshots,history=history,status=tag,working_retained=accepted,
                cursor=len(history),trials=trials,cost_ns=costs,total_exclusive_ns=sum(costs.values()),continuous_solution=False)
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
        if not stations:
            raise ArithmeticError('no measured interior metric peak')
        all_times=sorted(set(float(t) for t in cfg['times']+cfg['independent_times']+cfg['new_times']))
        all_times=sorted(set(all_times)|{float(r['time']) for r in previously+oldrows})
        meshes=[]
        for i,size in enumerate(cfg['monitor_sizes']):
            labels=hot|transition_labels(earlier,.5*i)|transition_labels(returned,.5*i)|transition_labels(previously,.5*i)
            labels|=transition_labels(grid24,.5*i)|transition_labels(oldrows,.5*i)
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
        frames.append(dict(center=[0.,0.,0.],scale=.5,source='whole world'))
        for name,records in [('all_times',oldrows),('terminal',[r for r in oldrows if r['time']==1.])]:
            for kind,r in enumerate(peaks(records)):
                label=(r['gram_peak'][0],r['curvature'][1],r['balls'][1])[kind]
                index=meshes[0].labels.index(tuple(label));center=reference[0][r['time']][0][index,0].tolist()
                scales=cfg['contact_scales'] if kind in (1,2) else cfg['strain_scales']
                for scale in scales:
                    if not any(abs(scale-v['scale'])<1.e-14 and np.linalg.norm(np.asarray(center)-v['center'])<.014 for v in frames):
                        frames.append(dict(center=center,scale=scale,source=name,physical_time=r['time'],label=label,family=kind))
        worlds=[World(m,r,frames) for m,r in zip(meshes,reference,strict=True)]
        q=np.zeros((len(windows)+1,9*len(frames),3))
        receipt=pay('outward_uniform_moving_endpoint_amplitudes',lambda:position_receipt(q[-1],end))
        def inspect(c,derivatives):
            monitored=[[],[]];cuts=[]
            for i,world in enumerate(worlds):
                for t in all_times:
                    w=time_weights(t,windows,cfg['terminal_start'])
                    z=np.einsum('i,ijk->jk',w,c)
                    row,delta=world.at(t,z,cfg['radius'],cfg['rows_per_family'] if derivatives and np.any(w) else 0)
                    monitored[i].append(row)
                    cuts.extend((w,k,h,J) for k,h,J in delta)
            return monitored,cuts
        groups,cuts=pay('both_complete_grids_on_the_new_physical_spatial_columns_and_all_inherited_times',lambda:inspect(q,True))
        first=summary(groups);snapshots.append(dict(stage='restored twenty-change shell',**first,
                material_integration_labels=count,frames=len(frames),terminal=receipt))
        save('restored real twenty-change shell')
        io(lambda:print('R938_REAL20_SPATIAL_INITIAL',json.dumps(snapshots[-1]),flush=True))
        start=time.monotonic()
        for k in range(cfg['visits']):
            if time.monotonic()-start>=cfg['search_seconds']:break
            if cuts is None:groups,cuts=pay('current_full_material_spatial_derivatives',lambda:inspect(q,True))
            before=summary(groups);scales=np.asarray(before['values'])
            step,meta=pay('simultaneous_true_metric_curvature_and_both_contact_sides_physical_step',
                lambda:joint(cuts,q.shape,cfg['trust'][k%len(cfg['trust'])],cfg['active_pairs'][k%len(cfg['active_pairs'])],k,scales))
            rec=dict(visit=k,before=before,direction=meta,attempts=[],retained=False);history.append(rec)
            if step is not None and np.any(step):
                step=pay('clip_only_the_moving_terminal_coefficients_to_the_continuous_amplitude_reserve',
                    lambda:clamp_terminal_step(q,step,end,position_receipt))
                for fraction in cfg['fractions']:
                    v=q+fraction*step;trials+=1
                    bound=pay('outward_endpoint_witnesses_for_the_actual_trial',lambda:position_receipt(v[-1],end))
                    if not (bound['allowed'] and bound['material_proved'] and bound['image_proved']):
                        rec['attempts'].append(dict(fraction=fraction,retained=False,endpoint=bound));continue
                    try:
                        result,_=pay('true_space_time_positions_and_integrated_contact_rows_at_this_trial',lambda:inspect(v,False))
                        after=summary(result);ratio=np.asarray(after['values'])/scales
                        good=(np.max(ratio)<=1.+2.e-13 and np.sum(ratio)<3.-1.e-8 and after['coincidences']==0)
                        rec['attempts'].append(dict(fraction=fraction,retained=bool(good),endpoint=bound,**after))
                        if good:
                            accepted+=1;q=v;receipt=bound;groups=result;cuts=None;rec['retained']=True
                            snapshots.append(dict(stage='working change '+str(accepted),endpoint=bound,**after));break
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                        rec['attempts'].append(dict(fraction=fraction,retained=False,error=repr(exc)))
            save('completed one two-grid full trajectory visit')
        out=save('completed horizon')
        io(lambda:print('R938_REAL20_SPATIAL_RETURN',json.dumps(dict(identity=cfg['identity'],q=out['coefficient_sha256'],
            accepted=accepted,cursor=len(history),trials=trials,exclusive_ns=out['total_exclusive_ns'],
            initial=first,current=summary(groups),terminal=receipt)),flush=True))
    except BaseException as exc:
        save('actual exception '+repr(exc));raise

if __name__=='__main__':main()
