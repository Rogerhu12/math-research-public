"""Continue the returned 45-change sphere by minimizing its worst sampled metric error."""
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
    attach_physical_segments, constraints, controls, install, propose, weights,
)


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
    for arg in ('request','donor','grid_ancestor','support_ancestor','out'):
        p.add_argument(arg,type=Path)
    args=p.parse_args()
    cfg=json.loads(args.request.read_bytes())
    args.out.mkdir(parents=True,exist_ok=True)
    cp=cfg['parent']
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
    new_centers=[]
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
        fees['remaining_numerical_control']=max(0,time.perf_counter_ns()-clock-io_ns-
            sum(v for k,v in fees.items() if k!='remaining_numerical_control'))
        def write():
            coefficient=None if q is None else digest(q)
            state=dict(identity=cfg['identity'],parent=cp,retained_45_coefficients_sha256=cp['q'],
            retained_45_coefficients=old.tolist(),endpoint_receipt=end,new_spatial_centers=new_centers,
            new_spatial_radius=cfg['support_radius'],new_temporal_windows=windows,time_nodes=ts.tolist(),
            interior_coefficients=None if q is None else q.tolist(),interior_sha256=coefficient,
            actual_monitor=groups,snapshots=snapshots,history=history,status=tag,cursor=len(history),
            working_retained=accepted,trials=trials,cost_ns=fees.copy(),total_exclusive_ns=sum(fees.values()),
            full_continuous_solution=False)
            tmp=args.out/'state.tmp'
            tmp.write_text(json.dumps(state,allow_nan=False)+'\n')
            os.replace(tmp,args.out/'state.json')
            return state
        return io(write)

    try:
        # Use every material label in the two grids on which the principal run reported
        # its maxima, including archived narrow-core transition stencils.
        earlier=previous['selected']+previous['independent']
        returned=donor['selected']+donor['independent']
        hot=retained_labels(earlier)|retained_labels(returned)|set(map(tuple,donor['local_cartesian_centers']))
        for row in supports['records']:
            hot.update(map(tuple,row['labels']))
        new_centers=pay('choose_distinct_material_tangent_supports_from_the_actual_45_rows',
            lambda:controls(donor,cfg['number_of_spatial_centers']))
        if not new_centers:
            raise ArithmeticError('no measured interior metric peak')
        all_times=sorted(set(float(t) for t in cfg['times']+cfg['independent_times']+cfg['new_times']))
        meshes=[]
        for i,size in enumerate(cfg['monitor_sizes']):
            labels=hot|transition_labels(earlier,.5*i)|transition_labels(returned,.5*i)
            m=pay('construct_complete_material_reference_and_grid',
                lambda:LocalRolling(size,labels,donor['original_centers'],donor['new_centers'],
                                    donor['peak_centers'],all_times,independent=bool(i)))
            old_width=pay('restore_actual_45_fields_and_install_true_tangent_fields',
                lambda:install(m,donor,new_centers,cfg['support_radius']))
            if old_width!=old.shape[1]:
                raise ValueError('restored spatial basis has a different width')
            meshes.append(m)
        if old.shape[0]!=2*len(ts)-1+2*len(donor['additional_time_windows']):
            raise ValueError('incompatible returned temporal basis')
        count=pay('install_same_spatial_fields_on_short_contact_segments',
            lambda:attach_physical_segments(meshes,donor,new_centers,cfg['support_radius']))
        q=np.zeros((len(windows),meshes[0].nvar,3))
        for t in (0.,1.):
            if np.any(weights(t,windows)):
                raise ArithmeticError('a new shape mode changes a certified endpoint')
        bases={}
        for t in all_times:
            v=spatial_at(ts,old,t)
            base=np.zeros((meshes[0].nvar,3))
            base[:len(v)]=v
            bases[t]=base
        cached_values={}
        def inspect(c,with_cuts):
            monitored=[[],[]]
            cuts=[]
            for i,m in enumerate(meshes):
                for t in all_times:
                    w=weights(t,windows)
                    value=bases[t]+np.einsum('i,ijk->jk',w,c)
                    key=(i,t)
                    cached=cached_values.get(key)
                    if not with_cuts and cached is not None and np.array_equal(cached[0],value):
                        monitored[i].append(cached[1])
                        continue
                    m.select(t)
                    r,packet=m.sample(np.stack((value,np.zeros_like(value))),1.,cfg['radius'])
                    r=dict(r)
                    cached_values[key]=(value.copy(),r)
                    monitored[i].append(r)
                    if with_cuts:
                        cuts.extend((w,f,h,J) for f,h,J in constraints(m,packet,cfg['radius'],cfg['rows_per_family']))
            return monitored,cuts
        groups,cut_rows=pay('initial_complete_both_material_nets_all_times_and_true_first_derivatives',
                            lambda:inspect(q,True))
        initial=summary(groups)
        snapshots.append(dict(stage='from actual 45 coefficient array',**initial,contact_quadrature_labels=count))
        save('initial field and restored endpoint proofs')
        print('R938_REAL45_GLOBAL_PEAK',json.dumps(snapshots[-1]),flush=True)
        base_peaks=np.asarray(initial['values'])
        start=time.monotonic()
        signatures=set()
        for visit in range(cfg['visits']):
            if time.monotonic()-start>cfg['search_seconds']:
                break
            if cut_rows is None:
                groups,cut_rows=pay('current_global_physical_differentials',lambda:inspect(q,True))
            before=summary(groups)
            signature=(digest(q), cfg['trust'][visit%len(cfg['trust'])],cfg['active_pairs'][visit%len(cfg['active_pairs'])])
            if signature in signatures:
                break
            signatures.add(signature)
            step,meta=pay('joint_minimax_epigraph_with_opposite_stretch_and_both_physical_bounds',
                lambda:propose(cut_rows,q.shape,cfg['trust'][visit%len(cfg['trust'])],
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
                        initial_guard=1.035*base_peaks[1:]
                        good=bool(v[0]<before['values'][0]-1.e-9 and np.all(v[1:]<=initial_guard)
                                  and after['coincidences']==0)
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
            io(lambda:print('R938_REAL45_GLOBAL_VISIT',json.dumps(dict(visit=visit,retained=retained,
                       best=summary(groups),trials=trials)),flush=True))
        out=save('end of global sampled-operator search')
        print('R938_REAL45_GLOBAL_RETURN',json.dumps(dict(identity=cfg['identity'],interior_sha256=out['interior_sha256'],
            peak=summary(groups),endpoint_bounds=[end['material_lower_1e8'],end['image_lower_1e8']],
            accepted=accepted,cursor=len(history),trials=trials,exclusive_ns=out['total_exclusive_ns'])),flush=True)
    except Exception as exc:
        save('observed exception')
        io(lambda:(args.out/'failure.txt').write_text(repr(exc)+'\n'))
        raise

if __name__=='__main__':
    main()
