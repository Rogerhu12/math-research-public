"""Follow the moving bend from the fourteen-change interior state using its complete fixed material."""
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
    for arg in ('request','child','earlier24','donor','grid_ancestor','support_ancestor','out'):
        p.add_argument(arg,type=Path)
    args=p.parse_args()
    cfg=json.loads(args.request.read_bytes())
    args.out.mkdir(parents=True,exist_ok=True)
    cp=cfg['prior_45']
    child=member(args.child,cfg['parent'],'state.json')
    prior=np.asarray(child['interior_coefficients'],dtype=float)
    pin=cfg['parent']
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
    clock=time.perf_counter_ns()
    io_ns=0
    fees={}
    snapshots=[]
    history=[]
    groups=[]
    stations=[]
    q=None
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
        coefficient=None if q is None else digest(q)
        fees['remaining_numerical_control']=max(0,time.perf_counter_ns()-clock-io_ns-
            sum(v for k,v in fees.items() if k!='remaining_numerical_control'))
        state=dict(identity=cfg['identity'],parent=cfg['parent'],prior_45=cp,
            prior_24=cfg['prior_24'],received_14_sha256=digest(prior),received_14_coefficients=prior.tolist(),
            received_14_windows=child['new_temporal_windows'],received_14_centers=child['new_spatial_centers'],
            received_14_radius=child['new_spatial_radius'],received_24_sha256=digest(prior24),
            received_24_coefficients=prior24.tolist(),received_24_windows=child['received_24_windows'],
            received_24_centers=child['received_24_centers'],received_24_radius=child['received_24_radius'],
            retained_45_coefficients_sha256=digest(old),
            retained_45_coefficients=old.tolist(),endpoint_receipt=end,advected_stations=stations,
            advected_radii=cfg['advected_radii'],strength=donor['material_clock_strength'],new_temporal_windows=windows,time_nodes=ts.tolist(),
            interior_coefficients=None if q is None else q.tolist(),interior_sha256=coefficient,
            actual_monitor=groups,snapshots=snapshots,history=history,status=tag,cursor=len(history),
            working_retained=accepted,trials=trials,cost_ns=fees.copy(),total_exclusive_ns=sum(fees.values()),
            full_continuous_solution=False)
        def write():
            tmp=args.out/'state.tmp'
            tmp.write_text(json.dumps(state,allow_nan=False)+'\n')
            os.replace(tmp,args.out/'state.json')
        io(write)
        return state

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
        stations=pay('choose_translated_material_centers_from_the_actual_14_change_global_extrema',
            lambda:choose_stations(previously,strength,cfg['number_of_spatial_centers']))
        if not stations:
            raise ArithmeticError('no measured interior metric peak')
        all_times=sorted(set(float(t) for t in cfg['times']+cfg['independent_times']+cfg['new_times']))
        all_times=sorted(set(all_times)|{float(r['time']) for r in previously})
        meshes=[]
        for i,size in enumerate(cfg['monitor_sizes']):
            labels=hot|transition_labels(earlier,.5*i)|transition_labels(returned,.5*i)|transition_labels(previously,.5*i)
            labels|=transition_labels(grid24,.5*i)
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
        q=np.zeros((len(windows),meshes[0].nvar,3))
        for t in (0.,1.):
            if np.any(weights(t,windows)):
                raise ArithmeticError('a new shape mode changes a certified endpoint')
        bases={}
        for t in all_times:
            v=spatial_at(ts,old,t)
            base=np.zeros((meshes[0].nvar,3))
            base[:len(v)]=v
            base[:prior24.shape[1]]+=np.einsum('i,ijk->jk',weights(t,child['received_24_windows']),prior24)
            base[:prior.shape[1]]+=np.einsum('i,ijk->jk',weights(t,child['new_temporal_windows']),prior)
            bases[t]=base
        def inspect(c,with_cuts):
            monitored=[[],[]]
            cuts=[]
            for i,m in enumerate(meshes):
                for t in all_times:
                    w=weights(t,windows)
                    value=bases[t]+np.einsum('i,ijk->jk',w,c)
                    select(m,t)
                    r,packet=m.sample(np.stack((value,np.zeros_like(value))),1.,cfg['radius'])
                    monitored[i].append(dict(r))
                    if with_cuts:
                        cuts.extend((w,f,h,J) for f,h,J in constraints(m,packet,cfg['radius'],cfg['rows_per_family']))
            return monitored,cuts
        groups,cut_rows=pay('initial_complete_both_material_nets_all_times_and_true_first_derivatives',
                            lambda:inspect(q,True))
        initial=summary(groups)
        snapshots.append(dict(stage='restored actual 14-change field, all translating-position columns zero',**initial,contact_quadrature_labels=count))
        save('initial field and restored endpoint proofs')
        print('R938_REAL14_MOVING_PEAK',json.dumps(snapshots[-1]),flush=True)
        base_peaks=np.asarray(initial['values'])
        start=time.monotonic()
        for visit in range(cfg['visits']):
            if time.monotonic()-start>cfg['search_seconds']:
                break
            if cut_rows is None:
                groups,cut_rows=pay('current_global_physical_differentials',lambda:inspect(q,True))
            before=summary(groups)
            step,meta=pay('joint_minimax_epigraph_with_opposite_stretch_and_both_physical_bounds',
                lambda:joint(cut_rows,q.shape,cfg['trust'][visit%len(cfg['trust'])],
                               cfg['active_pairs'][visit%len(cfg['active_pairs'])],visit,np.asarray(before['values'])))
            rec=dict(visit=visit,before=before,direction=meta,attempts=[])
            history.append(rec)
            retained=False
            if step is not None and np.any(step):
                for fraction in cfg['fractions']:
                    candidate=q+fraction*step
                    trials+=1
                    try:
                        observed,_=pay('complete_candidate_at_all_times_on_both_full_material_nets',
                                      lambda:inspect(candidate,False))
                        after=summary(observed)
                        v=np.asarray(after['values'])
                        prior_peaks=np.asarray(before['values'])
                        old_geo=np.sum(prior_peaks[1:]/base_peaks[1:]);new_geo=np.sum(v[1:]/base_peaks[1:])
                        good=bool(v[0]<prior_peaks[0]-1.e-9 and np.all(v[1:]<=np.minimum(1.004*prior_peaks[1:],1.01*base_peaks[1:]))
                                  and new_geo<old_geo-1.e-8 and after['coincidences']==0)
                        rec['attempts'].append(dict(fraction=fraction,**after,retained=good))
                        if good:
                            q=candidate
                            groups=observed
                            accepted+=1
                            retained=True
                            cut_rows=None
                            snapshots.append(dict(stage='working change '+str(accepted),**after))
                            break
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                        rec['attempts'].append(dict(fraction=fraction,error=repr(exc),retained=False))
            rec['retained']=retained
            save('after a full two-grid minimax visit')
            io(lambda:print('R938_REAL14_MOVING_VISIT',json.dumps(dict(visit=visit,retained=retained,
                       best=summary(groups),trials=trials)),flush=True))
        out=save('end of global sampled-operator search')
        print('R938_REAL14_MOVING_RETURN',json.dumps(dict(identity=cfg['identity'],interior_sha256=out['interior_sha256'],
            peak=summary(groups),endpoint_bounds=[end['material_lower_1e8'],end['image_lower_1e8']],
            accepted=accepted,cursor=len(history),trials=trials,exclusive_ns=out['total_exclusive_ns'])),flush=True)
    except Exception as exc:
        save('observed exception')
        io(lambda:(args.out/'failure.txt').write_text(repr(exc)+'\n'))
        raise

if __name__=='__main__':
    main()
