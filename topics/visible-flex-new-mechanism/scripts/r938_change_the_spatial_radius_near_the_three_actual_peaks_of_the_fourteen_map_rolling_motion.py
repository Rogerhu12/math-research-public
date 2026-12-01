"""Fit a common physical Fourier shear at the true spectral and geometric peaks of the returned rolling sphere."""
from r938_three_true_principal_directions_for_the_returned_translating_sphere import plan
from r938_tangent_plane_quadratic_lifts_on_the_true_translating_surface_and_its_two_short_chord_moments import spec,apply
from r938_positive_space_matrices_on_the_whole_rolling_sphere_and_exact_finite_ordered_contact_supports import operands,solve,weights as matrix_weights,transform,directed_receipt,matrix
from r938_transverse_physical_fourier_shears_and_their_two_entire_short_chord_moments import frequency_frame,wave_tables,change,strict_ends,spatial_rows,joint
from r938_spatial_and_short_chord_derivatives_through_all_retained_transverse_fourier_shears import rows as whole_rows,changed_maps,motion as wave_motion
from r938_rational_radial_space_deformations_and_two_directional_chord_remainders_on_the_rolling_sphere import descriptors,rows as radial_rows,applied,proof as radial_proof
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
    for arg in ('request','reopened','eleven','nine','zero','attained','normal','latest','actual20','child','earlier24','donor','grid_ancestor','support_ancestor','out'):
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
    rp=cfg['reopened'];reopened=member(args.reopened,rp,'state.json')
    waves=reopened['new_transverse_fourier_shears']
    key=hashlib.sha256(json.dumps(waves,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
    if (reopened['identity']!=rp['identity'] or reopened['eleven_parent']!=ep or reopened['nine_parent']!=pp or
        reopened['status']!='completed' or reopened['received_wave_map_count']!=11 or len(waves)!=14 or
        reopened['received_positive_matrices']!=matrices or reopened['radius']!=cfg['radius'] or
        key!=rp['maps'] or reopened['maps_sha256']!=key or reopened['base_endpoint']!=nine['endpoint_receipt'] or
        (reopened['working_retained'],reopened['whole_peak_changes'],reopened['trials'],reopened['cursor'])!=(1,1,90,15) or
        len(reopened['history'])!=15 or sum(len(v['attempts']) for v in reopened['history'])!=90 or
        reopened['total_exclusive_ns']!=rp['exclusive_ns'] or sum(reopened['cost_ns'].values())!=rp['exclusive_ns'] or
        reopened['endpoint_receipt']!=strict_ends(nine['endpoint_receipt'],waves) or
        not reopened['endpoint_receipt']['material_proved'] or not reopened['endpoint_receipt']['image_proved']):
        raise ValueError('different complete fourteen-wave field, endpoint, inner nine matrices or charged history')
    frame_parent=latest['spatial_frames'];steps=[];global_changes=0
    clock=time.perf_counter_ns();io_ns=0;fees={};snapshots=[];history=[];groups=[];frames=[];q=None;receipt=None
    accepted=trials=0;receipt=radial_proof(reopened['endpoint_receipt'],[]);groups=[]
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
            rec=dict(identity=cfg['identity'],reopened=rp,eleven_parent=ep,nine_parent=pp,
                received_fourteen_map_sha256=key,received_fourteen_map_count=len(waves),
                retained_radial_groups=steps,maps_sha256=hashlib.sha256(text.encode()).hexdigest(),physical_map_count=len(steps),
                base_endpoint=reopened['endpoint_receipt'],endpoint_receipt=receipt,whole_peak_changes=global_changes,
                radius=cfg['radius'],current_observations=groups,snapshots=snapshots,history=history,status=tag,
                working_retained=accepted,cursor=len(history),trials=trials,cost_ns=costs,total_exclusive_ns=sum(costs.values()),
                continuous_solution=False)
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
        current_rows=sum(reopened['current_observations'],[]);hot|=retained_labels(current_rows)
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
        all_times=sorted(set(all_times)|{r['time'] for r in current_rows}|set(cfg['additional_radial_times']))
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
        def restore_chain():
            return [{t:wave_motion(meshes[i],t,actual[i][t],waves) for t in all_times} for i in range(2)]
        actual=pay('restore_the_true_fourteen_physical_maps_on_the_new_material_and_time_observers',restore_chain)
        groups=pay('read_the_actual_parent_after_adding_its_true_contact_partner_and_transition_times',
            lambda:[[read(i,t,actual[i][t])[0] for t in all_times] for i in range(2)])
        start=summary(groups);snapshots.append(dict(stage='true fourteen waves on the current observer sets',**start,endpoint=receipt))
        save('restored the current fourteen-wave physical parent')
        scal=np.maximum(1.e-8,start['values']);stop=time.monotonic()+cfg['search_seconds']
        fn=(lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0])
        def minimum(table):return min(r['minimum'][1] for g in table for r in g)
        for visit in range(cfg['visits']):
            if time.monotonic()>stop:break
            before=summary(groups);b=np.asarray(before['values'])
            def choose():
                out=[]
                for family in range(3):
                    net,r=max(((i,r) for i,g in enumerate(groups) for r in g if r['time']>0),key=lambda x:fn[family](x[1]))
                    t=float(r['time']);_,packet=read(net,t,actual[net][t])
                    out.extend(descriptors(meshes[net],t,actual[net][t][0],packet,r,family,visit,cfg['radial_scales'],
                        cfg['radial_time_widths'][visit%len(cfg['radial_time_widths'])]))
                if visit%3==1:
                    net,r=max(((i,r) for i,g in enumerate(groups) for r in g if r['time']==1.),key=lambda x:fn[0](x[1]))
                    _,packet=read(net,1.,actual[net][1.])
                    out.extend(descriptors(meshes[net],1.,actual[net][1.][0],packet,r,0,visit,cfg['radial_scales'],.12))
                return out
            group=pay('isotropic_physical_scales_and_oppositely_offset_centers_on_each_actual_extreme',choose)
            active={s['phase'] for s in group}
            for s in group:
                for side in (-.58,.58):
                    active.add(min(all_times,key=lambda t:abs(t-s['phase']-side*s['time_radius'])))
            rec=dict(visit=visit,active=sorted(active),proposed_centers=group,attempts=[]);history.append(rec)
            if not group:save('no physical center on the active material');continue
            def build():
                eq=[]
                for i,m in enumerate(meshes):
                    for t in sorted(active):
                        _,pkt=read(i,t,actual[i][t])
                        eq.extend(radial_rows(m,t,actual[i][t],pkt,group,cfg['radius'],cfg['wave_rows']))
                return joint(eq,np.maximum(b,1.e-8),cfg['radial_trust'][visit%len(cfg['radial_trust'])],
                    cfg['matrix_objectives'][visit%len(cfg['matrix_objectives'])])
            try:
                step,diag=pay('true_cartesian_radial_columns_at_both_rates_and_both_ordered_remainders',build)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                rec['invalid_proposal']=repr(exc);save('singular physical proposal');continue
            rec['model']=diag
            if step is None or not np.any(step):save('zero radial direction');continue
            for f in cfg['fractions']:
                trial=[dict(s,coefficient=float(f*a)) for s,a in zip(group,step,strict=True) if f*a]
                if not trial:continue
                cert=radial_proof(reopened['endpoint_receipt'],steps+[trial])
                trials+=1;line=dict(fraction=f,endpoint=cert);rec['attempts'].append(line)
                if not (cert['all_new_ambient_maps_globally_bilipschitz'] and cert['material_proved'] and cert['image_proved']):continue
                affected={t for t in all_times if any(temporal(t,s)!=0 for s in trial)}
                out=[g.copy() for g in groups];updated={}
                def measure(ts0):
                    for i,m in enumerate(meshes):
                        for t in sorted(ts0):
                            z=applied(m,t,actual[i][t],trial);updated[i,t]=z
                            out[i][all_times.index(t)]=read(i,t,z)[0]
                try:
                    pay('actual_geometry_for_all_three_peak_sections_and_their_transition_sides',lambda:measure(affected&active))
                    if np.any(np.array(summary(out)['values'])>b+1.e-9):continue
                    pay('both_complete_grids_at_every_remaining_changed_material_time',lambda:measure(affected-active))
                    after=summary(out);v=np.asarray(after['values'])
                    ok=bool(not after['coincidences'] and np.all(v<=b+1.e-10) and np.sum((b-v)/scal)>1.e-8
                        and minimum(out)>=.995*minimum(groups))
                    line.update(actual=after,least_eigenvalue=minimum(out),retained=ok)
                    if ok:
                        accepted+=1;global_changes+=int(np.any(v!=b));steps.append(trial);receipt=cert;groups=out
                        for (i,t),z in updated.items():actual[i][t]=z
                        snapshots.append(dict(stage='retained a simultaneous whole-space radial deformation',**after,endpoint=receipt))
                        io(lambda:print('R938_ROLLING_RADIAL_CHANGE',json.dumps(snapshots[-1]),flush=True));break
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:line['error']=repr(exc)
            save('completed real radial trial group')
        result=save('finished')
        io(lambda:print('R938_ROLLING_FOURTEEN_AND_TRUE_RADIAL_RETURNS',json.dumps(dict(
            identity=cfg['identity'],maps=result['maps_sha256'],reopened=rp,accepted=accepted,global_peak_changes=global_changes,
            cursor=len(history),trials=trials,exclusive_ns=result['total_exclusive_ns'],
            initial=start,current=summary(groups),least_eigenvalue=minimum(groups),terminal=receipt)),flush=True))
    except BaseException as exc:
        save('error after measured scientific work: '+repr(exc));raise

if __name__=='__main__':main()
