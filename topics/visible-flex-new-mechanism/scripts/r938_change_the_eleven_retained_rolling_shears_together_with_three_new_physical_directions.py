"""Fit a common physical Fourier shear at the true spectral and geometric peaks of the returned rolling sphere."""
from r938_three_true_principal_directions_for_the_returned_translating_sphere import plan
from r938_tangent_plane_quadratic_lifts_on_the_true_translating_surface_and_its_two_short_chord_moments import spec,apply
from r938_positive_space_matrices_on_the_whole_rolling_sphere_and_exact_finite_ordered_contact_supports import operands,solve,weights as matrix_weights,transform,directed_receipt,matrix
from r938_transverse_physical_fourier_shears_and_their_two_entire_short_chord_moments import frequency_frame,wave_tables,change,strict_ends,spatial_rows,joint
from r938_spatial_and_short_chord_derivatives_through_all_retained_transverse_fourier_shears import rows as whole_rows,changed_maps,motion as wave_motion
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
    for arg in ('request','eleven','nine','zero','attained','normal','latest','actual20','child','earlier24','donor','grid_ancestor','support_ancestor','out'):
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
    normal=member(args.normal,cfg['normal_parent'],'state.json');npin=cfg['normal_parent']
    inherited=normal['new_physical_maps']
    encoded=json.dumps(inherited,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
    if (normal['identity']!=npin['identity'] or normal['parent']!=lp or normal['parent_table_sha256']!=digest(bounded)
            or hashlib.sha256(encoded).hexdigest()!=npin['maps'] or normal['maps_sha256']!=npin['maps']
            or len(inherited)!=npin['accepted'] or normal['working_retained']!=npin['accepted']
            or normal['whole_peak_changes']!=npin['global_changes'] or normal['trials']!=npin['trials']
            or normal['cursor']!=npin['cursor'] or normal['total_exclusive_ns']!=npin['exclusive_ns']
            or sum(normal['cost_ns'].values())!=npin['exclusive_ns'] or normal['radius']!=cfg['radius']
            or normal['endpoint_receipt']!=witness_budget(latest['endpoint_receipt'],inherited)
            or not normal['endpoint_receipt']['material_proved'] or not normal['endpoint_receipt']['image_proved']):
        raise ValueError('the actual fifteen-map tensor, endpoint support or its scientific account differs')
    qpin=cfg['five_parent'];five=member(args.attained,qpin,'state.json');prior_maps=five['new_physical_maps']
    enc=json.dumps(prior_maps,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
    if (five['identity']!=qpin['identity'] or five['normal_parent']!=npin or five['received_maps']!=inherited or
        five['received_maps_sha256']!=npin['maps'] or five['maps_sha256']!=qpin['maps'] or
        hashlib.sha256(enc).hexdigest()!=qpin['maps'] or len(prior_maps)!=qpin['map_count'] or
        five['physical_map_count']!=len(prior_maps) or five['working_retained']!=qpin['accepted'] or
        five['whole_peak_changes']!=qpin['global_changes'] or five['cursor']!=qpin['cursor'] or
        five['trials']!=qpin['trials'] or five['total_exclusive_ns']!=qpin['exclusive_ns'] or
        sum(five['cost_ns'].values())!=qpin['exclusive_ns'] or five['radius']!=cfg['radius'] or
        five['base_endpoint']!=normal['endpoint_receipt'] or five['endpoint_receipt']!=witness_budget(normal['endpoint_receipt'],prior_maps)):
        raise ValueError('wrong actual twenty-four added maps, their two endpoint bounds or paid clock')
    zpin=cfg['zero_parent'];zero=member(args.zero,zpin,'state.json')
    if (zero['identity']!=zpin['identity'] or zero['prior_five']!=qpin or zero['normal_parent']!=npin
            or zero['received_after_fifteen']!=prior_maps or zero['received_maps']!=inherited or zero['new_physical_maps']
            or zero['maps_sha256']!=zpin['maps'] or zero['working_retained']!=0 or zero['cursor']!=zpin['cursor']
            or len(zero['history'])!=zpin['cursor'] or zero['trials']!=zpin['trials']
            or zero['total_exclusive_ns']!=zpin['exclusive_ns'] or sum(zero['cost_ns'].values())!=zpin['exclusive_ns']
            or zero['radius']!=cfg['radius'] or zero['endpoint_receipt']!=witness_budget(five['endpoint_receipt'],[])):
        raise ValueError('different ninety-trial archive, old physical maps, endpoint receipt or fee')
    pp=cfg['nine'];nine=member(args.nine,pp,'state.json');matrices=nine['new_bounded_positive_matrices']
    encoded=json.dumps(matrices,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
    if (nine['identity']!=pp['identity'] or nine['zero_parent']!=zpin or nine['normal_parent']!=npin or nine['prior_five']!=qpin
            or nine['received_maps']!=inherited or nine['received_after_fifteen']!=prior_maps or nine['radius']!=cfg['radius']
            or hashlib.sha256(encoded).hexdigest()!=pp['maps'] or nine['maps_sha256']!=pp['maps']
            or len(matrices)!=pp['accepted'] or nine['working_retained']!=pp['accepted'] or nine['whole_peak_changes']!=pp['global_changes']
            or nine['trials']!=pp['trials'] or nine['cursor']!=pp['cursor'] or len(nine['history'])!=pp['cursor']
            or nine['total_exclusive_ns']!=pp['exclusive_ns'] or sum(nine['cost_ns'].values())!=pp['exclusive_ns']
            or nine['endpoint_receipt']!=directed_receipt(five['endpoint_receipt'],matrices) or not nine['endpoint_receipt']['material_proved']
            or not nine['endpoint_receipt']['image_proved']):
        raise ValueError('different nine-matrix sphere, positions, endpoint support or actual charges')
    rejection=nine['paid_rejections']
    print('R938_RECEIVED_NINE_MATRIX_MAPS',json.dumps(dict(maps=pp['maps'],paid=pp['exclusive_ns'],actual=nine['snapshots'][-1])),flush=True)
    ep=cfg['eleven'];eleven=member(args.eleven,ep,'state.json');oldwaves=eleven['new_transverse_fourier_shears']
    encoded=json.dumps(oldwaves,separators=(',',':'),sort_keys=True,allow_nan=False).encode()
    if (eleven['identity']!=ep['identity'] or eleven['nine_parent']!=pp or eleven['received_positive_matrices']!=matrices or
        eleven['maps_sha256']!=ep['maps'] or hashlib.sha256(encoded).hexdigest()!=ep['maps'] or
        eleven['physical_map_count']!=ep['accepted'] or len(oldwaves)!=ep['accepted'] or
        eleven['working_retained']!=ep['accepted'] or eleven['whole_peak_changes']!=ep['global_changes'] or
        eleven['cursor']!=ep['cursor'] or len(eleven['history'])!=ep['cursor'] or eleven['trials']!=ep['trials'] or
        eleven['total_exclusive_ns']!=ep['exclusive_ns'] or sum(eleven['cost_ns'].values())!=ep['exclusive_ns'] or
        eleven['radius']!=cfg['radius'] or eleven['endpoint_receipt']!=strict_ends(nine['endpoint_receipt'],oldwaves)):
        raise ValueError('different eleven complete spatial maps, measured receipt or exclusive scientific account')
    print('R938_RESTORED_ELEVEN_WAVE_LEDGER',json.dumps(dict(archive=ep,prior=pp,endpoint=eleven['endpoint_receipt'],
          previous_visits=[(r['visit'],len(r['attempts'])) for r in eleven['history']],old_summary=eleven['snapshots'][-1])),flush=True)
    frame_parent=latest['spatial_frames'];steps=[dict(s) for s in oldwaves];global_changes=0
    clock=time.perf_counter_ns();io_ns=0;fees={};snapshots=[];history=[];groups=[];frames=[];q=None;receipt=None
    accepted=trials=0;receipt=eleven['endpoint_receipt'];groups=[list(g) for g in eleven['current_observations']]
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
            rec=dict(identity=cfg['identity'],eleven_parent=ep,received_wave_map_count=len(oldwaves),nine_parent=pp,received_positive_matrices=matrices,zero_parent=zpin,paid_rejections=rejection,normal_parent=npin,prior_five=qpin,received_maps=inherited,
                received_maps_sha256=npin['maps'],received_after_fifteen=prior_maps,received_after_fifteen_sha256=qpin['maps'],physical_map_count=len(steps),parent=lp,earlier_twenty=expected,prior_14=pin,prior_24=cfg['prior_24'],prior_45=cp,
                inherited_20_sha256=digest(received),parent_table_sha256=digest(bounded),new_transverse_fourier_shears=steps,
                maps_sha256=hashlib.sha256(text.encode()).hexdigest(),base_endpoint=nine['endpoint_receipt'],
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
        received_rows=sum(normal['current_observations'],[]);hot|=retained_labels(received_rows)
        five_rows=sum(five['current_observations'],[]);hot|=retained_labels(five_rows)
        if not stations:
            raise ArithmeticError('no measured interior metric peak')
        all_times=sorted(set(float(t) for t in cfg['times']+cfg['independent_times']+cfg['new_times']))
        all_times=sorted(set(all_times)|{float(r['time']) for r in previously+oldrows+latest_rows+received_rows+five_rows})
        meshes=[]
        for i,size in enumerate(cfg['monitor_sizes']):
            labels=hot|transition_labels(earlier,.5*i)|transition_labels(returned,.5*i)|transition_labels(previously,.5*i)
            labels|=transition_labels(grid24,.5*i)|transition_labels(oldrows,.5*i)|transition_labels(latest_rows,.5*i)
            labels|=transition_labels(received_rows,.5*i)|transition_labels(five_rows,.5*i)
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
        def restore_deformations():
            for i,m in enumerate(meshes):
                for t in all_times:
                    actual[i][t]=apply(m,t,actual[i][t],inherited+prior_maps)
        pay('restore_the_complete_fifteen_and_twenty_four_recorded_maps_on_the_new_observers',restore_deformations)
        def read(i,t,item):return observe(meshes[i],t,*item,cfg['radius'])
        def restore_nine():
            for i,m in enumerate(meshes):
                for t in all_times:
                    for spec0 in matrices:actual[i][t]=transform(m,t,actual[i][t],spec0)
        pay('reconstitute_nine_physical_matrix_changes_and_both_actual_short_orders',restore_nine)
        if any([r['time'] for r in group]!=all_times for group in groups):raise ValueError('different paid observer time list')
        start=summary(groups)
        if any(start[key]!=eleven['snapshots'][-1][key] for key in start):raise ValueError('different paid eleven-wave return')
        snapshots.append(dict(stage='restored eleven actual waves',**start,endpoint=receipt))
        baseline=actual
        def restore_chain():
            return [{t:wave_motion(meshes[i],t,baseline[i][t],steps) for t in all_times} for i in range(2)]
        actual=pay('restore_the_eleven_maps_once_on_the_same_six_traces_and_two_distinct_integrals',restore_chain)
        scal=np.maximum(1.e-8,start['values']);stop=time.monotonic()+cfg['search_seconds']
        io(lambda:print('R938_RETURNED_WAVE_CHAIN',json.dumps(start),flush=True))
        fn=(lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0])
        for k in range(cfg['visits']):
            if time.monotonic()>stop:break
            before=summary(groups);b=np.array(before['values'])
            def make_frames():
                result=[]
                for kind in range(3):
                    i,r=max(((i,r) for i,g in enumerate(groups) for r in g if r['time']>0),key=lambda a:fn[kind](a[1]))
                    t=float(r['time']);_,p=read(i,t,actual[i][t])
                    result.append(frequency_frame(meshes[i],p,r,kind,i,3*k+kind,cfg))
                return result
            frames=pay('three_actual_metric_curvature_and_near_contact_frames_on_the_current_chain',make_frames)
            phases=sorted(set(s['phase'] for s in frames));active=set(phases)
            for s in frames:
                for a0 in (-.52,.52):
                    active.add(min(all_times,key=lambda t:abs(t-s['phase']-a0*s['time_radius'])))
            active=sorted(active)
            eligible=[j for j,s in enumerate(steps) if max(abs(np.asarray(s['coefficients'])))>0. and
                      any(temporal(t,s) for t in active)]
            # Reopen inherited maps at both ends of the ordered composition, including
            # early maps whose entire derivative must cross all later nonlinear shears.
            ordered=list(dict.fromkeys([*eligible[::2],*eligible[::-1],*eligible[1::2]]))
            selected=sorted(np.roll(ordered,-3*k)[:cfg['max_reopened_maps']].astype(int).tolist()) if ordered else []
            event=dict(visit=k,before=before,active=active,old_indices=selected,frames=frames,attempts=[])
            history.append(event)
            def local(gg):
                r=peaks([v for g in gg for v in g if v['time'] in active])
                return np.array([r[0]['operator'],r[1]['curvature'][0],r[2]['balls'][0]])
            loc=local(groups)
            def build():
                equations=[]
                for i,m in enumerate(meshes):
                    for t in active:
                        _,p=read(i,t,actual[i][t])
                        equations.extend(whole_rows(m,t,baseline[i][t],p,steps,selected,frames,cfg['radius'],cfg['wave_rows']))
                return joint(equations,np.maximum(loc,1.e-8),cfg['wave_trust'][k%len(cfg['wave_trust'])],
                             cfg['matrix_objectives'][k%len(cfg['matrix_objectives'])])
            step,model=pay('analytic_derivatives_of_all_original_later_shears_and_current_three_new_axes',build)
            event['model']=model
            if step is None or not np.any(step):save('no supported complete-chain change');continue
            for f in cfg['fractions']:
                trial=changed_maps(steps,selected,frames,f*step);trials+=1
                changed=[j for j in selected if steps[j]['coefficients']!=trial[j]['coefficients']]
                affected=sorted(t for t in all_times if any(temporal(t,trial[j]) for j in changed) or
                                any(temporal(t,s) for s in trial[len(steps):]))
                cert=pay('complete_endpoint_budget_of_the_actually_replaced_and_added_wave_coefficients',
                         lambda:strict_ends(nine['endpoint_receipt'],trial))
                ev=dict(fraction=f,original_map_indices_actually_changed=changed,added=len(trial)-len(steps),
                        endpoint=cert,affected=affected);event['attempts'].append(ev)
                if not (cert['material_proved'] and cert['image_proved']) or not affected:continue
                out=[g.copy() for g in groups];new={}
                def evaluate(times):
                    for i,m in enumerate(meshes):
                        for t in times:
                            z=wave_motion(m,t,baseline[i][t],trial);new[i,t]=z
                            out[i][all_times.index(t)]=read(i,t,z)[0]
                try:
                    pay('full_position_and_both_true_orders_at_coincident_active_extrema_and_window_sides',
                        lambda:evaluate(set(active)&set(affected)))
                    av=local(out);ev['active']=av.tolist()
                    if np.any(av>b+1.e-9):continue
                    pay('all_other_changed_times_on_both_physical_observation_grids',
                        lambda:evaluate(set(affected)-set(active)))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    ev['error']=repr(exc);continue
                after=summary(out);v=np.asarray(after['values'])
                take=bool(not after['coincidences'] and np.all(v<=b+1.e-10) and np.sum((b-v)/scal)>1.e-8)
                ev.update(actual=after,retained=take)
                if take:
                    accepted+=1;global_changes+=1;steps=trial;receipt=cert;groups=out
                    for (i,t),z in new.items():actual[i][t]=z
                    snapshots.append(dict(stage='changed the complete ordered wave chain',**after,endpoint=receipt))
                    io(lambda:print('R938_REOPENED_CHAIN_CHANGE',json.dumps(snapshots[-1]),flush=True));break
            save('completed global physical chain replacement visit')
        result=save('completed')
        io(lambda:print('R938_REOPENED_ROLLING_CHAIN_RETURN',json.dumps(dict(identity=cfg['identity'],maps=result['maps_sha256'],
            received_map_count=len(oldwaves),final_map_count=len(steps),accepted=accepted,global_peak_changes=global_changes,cursor=len(history),trials=trials,exclusive_ns=result['total_exclusive_ns'],
            paid_ninety_rejections=rejection,initial=start,current=summary(groups),terminal=receipt)),flush=True))
    except BaseException as exc:
        save('error after measured scientific work: '+repr(exc));raise

if __name__=='__main__':main()
