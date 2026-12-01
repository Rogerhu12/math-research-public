"""Restore the ten retained groups and fit both bounded principal forms and contacts in one spatial step."""
import argparse
from r938_positive_spatial_matrix_knots_and_two_transported_ordered_moments_on_the_helical_sphere import PhysicalPath,PhysicalEndpoint,positive,blend,direction as matrix_direction
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import time
import zipfile
import numpy as np
from r938_continue_the_101_change_helical_sphere_by_nonlinear_time_arcs_and_shared_cartesian_nodes import receive,digest
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import CartesianPath,REFERENCE_TIMES,interval_time,physical_time_for
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import install
from r938_proper_tangent_rotations_and_independent_refinement_of_the_complete_helical_keyframes import install_pose_fields
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import frames
from r938_fit_the_terminal_node_and_adjacent_arcs_after_39_nonlinear_helical_changes import fields
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import EndValues
from r938_shared_cartesian_jets_at_the_three_attained_times_of_the_nonlinear_helical_shell import select_centers
from r938_directional_slabs_on_the_full_helical_image_and_strict_moving_material_pairs import EndProof
from r938_continue_the_twenty_terminal_updates_at_the_physical_contact_curvature_and_metric_maxima import receiver
from r938_time_local_affine_spatial_coordinates_and_independent_material_disks_of_the_nonlinear_helical_shell import (
    weights)
from r938_releasing_the_actual_terminal_spatial_field_of_the_nonlinear_helical_two import ReleasedPath,ReleasedEnd,endpoint_material
from r938_uniform_binary_position_error_of_the_whole_initial_helical_reference import transfer
from r938_free_normal_slabs_against_every_rigid_copy_of_the_thick_initial_shape import free_normal


from r938_free_the_terminal_gram_and_ordered_contact_of_the_actual_two_change_nonlinear_helix import receive_two,receive15
from r938_quadratic_transverse_ambient_shears_of_the_attained_seven_update_helical_field import (
    physical_weight)


def main():
    parser=argparse.ArgumentParser()
    for name in ('request','aborted','seven','parent','prior15','prior20','grid','endpoint','eleven','fourteen','ten','nine','forty','out'):parser.add_argument(name,type=Path)
    a=parser.parse_args();cfg=json.loads(a.request.read_bytes());a.out.mkdir(exist_ok=True,parents=True)
    donor,old20=receiver(a.prior20,cfg['prior20']);donor15,old15=receive15(a.prior15,cfg['prior15'],donor,old20)
    donor2,old2=receive_two(a.parent,cfg['parent'],cfg['prior15'],cfg['prior20'])
    grid,_=receive(a.grid,cfg['grid_ancestor']);_,original=receive(a.endpoint,cfg['nonlinear_endpoint_parent'])
    tau=cfg['radius'];cert=donor['strict_endpoints'][-1];pair=donor15['strict_material']
    frontier=donor2['full_terminal']
    if (donor15['parent']!=cfg['prior20'] or donor15['radius']!=tau or donor15['initial_metric']!=donor['initial_metric']
        or cfg['grids']!=donor15['grids'] or donor['grid_ancestor']!=cfg['grid_ancestor']
        or donor['nonlinear_endpoint_parent']!=cfg['nonlinear_endpoint_parent'] or donor['parent']!=cfg['nonlinear_39']
        or pair['registered_material_lower']!=cfg['paid_material_lower'] or pair['initial_upper']!=cfg['paid_initial_upper']
        or cert['material_pair']!=pair['material_pair'] or not pair['material_proved']
        or (frontier['visited'],frontier['contained'],frontier['pending'],frontier['depth'])!=(175000,46986,102336,22)
        or frontier['target']!='9/10' or Fraction(str(tau))<Fraction(cfg['paid_initial_upper'])/10):
        raise ValueError('different fixed initial metric, target radius, endpoint or pending directional cover')
    if (donor2['inherited_20_terminal_sha256']!=digest(old20) or donor2['inherited_15_controls_sha256']!=digest(old15)
        or donor2['inherited_node_sha256']!=donor['node_sha256'] or donor2['inherited_edge_sha256']!=donor['edge_sha256']
        or donor2['strict_material']!=pair or donor2['grids']!=cfg['grids'] or donor2['radius']!=tau
        or frontier['pending_wider']!=55812):
        raise ValueError('incompatible endpoint or inherited nonlinear data')
    seven,old7=receive_two(a.seven,cfg['seven'],cfg['parent'],cfg['prior20'])
    if (seven['inherited_two_sha256']!=digest(old2) or seven['prior15']!=cfg['prior15']
        or seven['initial_metric']!=donor['initial_metric'] or seven['physical_clock']!=donor['physical_clock']
        or seven['radius']!=tau or seven['grids']!=cfg['grids'] or seven['strict_material']!=cfg['seven_material']
        or seven['free_normal_comparisons'][-1]['lower']!=cfg['seven_delta_E']
        or seven['initial_companion']['position_upper']!=cfg['initial_error']):
        raise ValueError('different seven-update shape, clock, registered pair, companion or unregistered image comparison')
    pin=cfg['recovered_setup']
    if a.aborted.stat().st_size!=pin['bytes'] or hashlib.sha256(a.aborted.read_bytes()).hexdigest()!=pin['sha256']:
        raise ValueError('wrong official saved setup archive')
    with zipfile.ZipFile(a.aborted) as z:
        names=[n for n in z.namelist() if Path(n).name=='state.json']
        if len(names)!=1:raise ValueError('one aborted state required')
        raw_saved=z.read(names[0]);saved=json.loads(raw_saved)
    if (saved['identity']!=pin['identity'] or saved['seven']!=cfg['seven'] or saved['inherited_seven_sha256']!=digest(old7)
        or saved['working_retained'] or saved['trials'] or saved['cursor'] or saved['transformations'] or saved['reports']
        or 'unhashable' not in saved['status'] or sum(saved['cost_ns'].values())!=saved['total_exclusive_ns']):
        raise ValueError('different original unhashable-centre failure or paid scientific state')
    prior_setup=dict(status=saved['status'],previous_exclusive_ns=saved['total_exclusive_ns'],old_cost_ns=saved['cost_ns'],
                     archived_state_sha256=hashlib.sha256(raw_saved).hexdigest())
    print('R938_PRIOR_SHEAR_SETUP',json.dumps(prior_setup),flush=True)
    parent11=cfg['eleven']
    if a.eleven.stat().st_size!=parent11['bytes'] or hashlib.sha256(a.eleven.read_bytes()).hexdigest()!=parent11['sha256']:
        raise ValueError('different official eleven-change archive')
    with zipfile.ZipFile(a.eleven) as z:
        members=[n for n in z.namelist() if Path(n).name=='state.json']
        if len(members)!=1:raise ValueError('one attained helical state required')
        eleven=json.loads(z.read(members[0]))
    old_shears=eleven['transformations']
    transform_id=hashlib.sha256(json.dumps(old_shears,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if (transform_id!=parent11['q'] or transform_id!=eleven['transformations_sha256']
        or eleven['identity']!=parent11['identity'] or eleven['seven']!=cfg['seven'] or eleven['prior_two']!=cfg['parent']
        or eleven['physical_clock']!=seven['physical_clock'] or eleven['initial_metric']!=seven['initial_metric']
        or eleven['initial_companion']!=seven['initial_companion'] or eleven['radius']!=tau or eleven['grids']!=cfg['grids']
        or eleven['cursor']!=parent11['cursor'] or len(eleven['history'])!=parent11['cursor']
        or eleven['trials']!=parent11['trials'] or eleven['working_retained']!=parent11['accepted']
        or len(old_shears)!=parent11['accepted'] or eleven['strict_material']!=cfg['eleven_material']
        or eleven['free_normal_comparisons'][-1]['lower']!=cfg['eleven_image']
        or eleven['total_exclusive_ns']!=parent11['exclusive_ns'] or sum(eleven['cost_ns'].values())!=parent11['exclusive_ns']):
        raise ValueError('different actual eleven physical changes, metric, curvature radius, endpoint or saved cost')
    pin14=cfg['fourteen']
    if a.fourteen.stat().st_size!=pin14['bytes'] or hashlib.sha256(a.fourteen.read_bytes()).hexdigest()!=pin14['sha256']:
        raise ValueError('different official fourteen-change projective archive')
    with zipfile.ZipFile(a.fourteen) as z:
        items=[n for n in z.namelist() if Path(n).name=='state.json']
        if len(items)!=1:raise ValueError('one attained fourteen-change state required')
        fourteen=json.loads(z.read(items[0]))
    old_slabs=fourteen['transformations']
    slab_hash=hashlib.sha256(json.dumps(old_slabs,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if (fourteen['identity']!=pin14['identity'] or fourteen['eleven']!=parent11 or fourteen['initial_metric']!=donor['initial_metric']
        or fourteen['physical_clock']!=donor['physical_clock'] or fourteen['radius']!=tau or fourteen['grids']!=cfg['grids']
        or fourteen['inherited_transformation_sha256']!=transform_id or len(old_slabs)!=pin14['accepted']
        or fourteen['working_retained']!=pin14['accepted'] or fourteen['trials']!=pin14['trials']
        or fourteen['cursor']!=pin14['cursor'] or len(fourteen['history'])!=pin14['cursor']
        or fourteen['transformations_sha256']!=slab_hash or slab_hash!=pin14['q']
        or fourteen['total_exclusive_ns']!=pin14['exclusive_ns'] or sum(fourteen['cost_ns'].values())!=pin14['exclusive_ns']
        or fourteen['strict_material']['registered_material_lower']!=pin14['material_lower']
        or fourteen['free_normal_comparisons'][-1]['lower']!=pin14['image_lower']):
        raise ValueError('different actual finite projective changes, saved fee or endpoint proofs')
    pin10=cfg['ten']
    if a.ten.stat().st_size!=pin10['bytes'] or hashlib.sha256(a.ten.read_bytes()).hexdigest()!=pin10['sha256']:
        raise ValueError('different official ten-group archive')
    with zipfile.ZipFile(a.ten) as archive:
        items=[v for v in archive.namelist() if Path(v).name=='state.json']
        if len(items)!=1:raise ValueError('one complete ten-group state required')
        ten=json.loads(archive.read(items[0]))
    base_groups=ten['patch_groups']
    patches_sha=hashlib.sha256(json.dumps(base_groups,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if (ten['identity']!=pin10['identity'] or ten['fourteen']!=pin14 or ten['received_projective_sha256']!=slab_hash
        or patches_sha!=pin10['q'] or ten['patch_groups_sha256']!=patches_sha or len(base_groups)!=pin10['accepted']
        or ten['working_retained']!=pin10['accepted'] or ten['cursor']!=pin10['cursor']
        or len(ten['history'])!=pin10['cursor'] or ten['trials']!=pin10['trials']
        or ten['scalar_shear_count']!=sum(map(len,base_groups)) or ten['scalar_shear_count']!=pin10['scalar_count']
        or ten['total_exclusive_ns']!=pin10['exclusive_ns'] or sum(ten['cost_ns'].values())!=pin10['exclusive_ns']
        or ten['initial_metric']!=seven['initial_metric'] or ten['initial_companion']!=seven['initial_companion']
        or ten['physical_clock']!=seven['physical_clock'] or ten['grids']!=cfg['grids'] or ten['radius']!=tau
        or ten['strict_material']!=pin10['material'] or ten['free_normal_comparisons'][-1]['lower']!=pin10['image_lower']):
        raise ValueError('different actual coefficient groups, fixed first form, endpoint or fee')
    pin9=cfg['nine']
    if a.nine.stat().st_size!=pin9['bytes'] or hashlib.sha256(a.nine.read_bytes()).hexdigest()!=pin9['sha256']:
        raise ValueError('different nine-update official archive')
    with zipfile.ZipFile(a.nine) as archive:
        members=[n for n in archive.namelist() if Path(n).name=='state.json']
        if len(members)!=1:raise ValueError('one actual nine-update field required')
        nine=json.loads(archive.read(members[0]))
    registered=nine['patch_groups']
    nine_sha=hashlib.sha256(json.dumps(registered,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if (nine['identity']!=pin9['identity'] or nine['ten']!=pin10 or nine['received_patch_groups_sha256']!=patches_sha
        or nine_sha!=pin9['q'] or nine['patch_groups_sha256']!=nine_sha or len(registered)!=pin9['accepted']
        or (nine['working_retained'],nine['trials'],nine['cursor'])!=(pin9['accepted'],pin9['trials'],pin9['cursor'])
        or len(nine['history'])!=pin9['cursor'] or sum(map(len,registered))!=pin9['scalar_count']
        or nine['total_scalar_shear_count']!=126 or sum(nine['cost_ns'].values())!=pin9['exclusive_ns']
        or nine['total_exclusive_ns']!=pin9['exclusive_ns'] or nine['strict_material']!=pin9['material']
        or nine['free_normal_comparisons'][-1]['lower']!=pin9['image_lower'] or not nine['last_image_proof_matches_current_endpoint']
        or nine['initial_metric']!=seven['initial_metric'] or nine['physical_clock']!=seven['physical_clock']
        or nine['radius']!=tau or nine['grids']!=cfg['grids']):raise ValueError('incompatible retained nine-group state')
    zp=cfg['forty']
    if a.forty.stat().st_size!=zp['bytes'] or hashlib.sha256(a.forty.read_bytes()).hexdigest()!=zp['sha256']:
        raise ValueError('different forty-trial official archive')
    with zipfile.ZipFile(a.forty) as archive:
        members=[n for n in archive.namelist() if Path(n).name=='state.json']
        if len(members)!=1:raise ValueError('the full-line state is missing')
        forty=json.loads(archive.read(members[0]))
    if (forty['identity']!=zp['identity'] or forty['status']!='completed horizon' or
        forty['nine']!=pin9 or forty['initial_metric']!=nine['initial_metric'] or
        forty['physical_clock']!=nine['physical_clock'] or forty['grids']!=cfg['grids'] or forty['radius']!=tau or
        forty['initial_companion']!=nine['initial_companion'] or forty['received_parallel_parent_sha256']!=nine_sha or
        forty['parallel_groups'] or forty['patch_groups'] or forty['patch_groups_sha256']!=zp['q'] or
        (forty['working_retained'],forty['trials'],forty['cursor'])!=(0,40,4) or
        len(forty['history'])!=4 or sum(len(v['attempts']) for v in forty['history'])!=40 or
        forty['total_scalar_shear_count']!=126 or forty['strict_material']!=nine['strict_material'] or
        not forty['last_image_proof_matches_current_endpoint'] or
        forty['free_normal_comparisons'][-1]['lower']!=pin9['image_lower'] or
        forty['total_exclusive_ns']!=zp['exclusive_ns'] or sum(forty['cost_ns'].values())!=zp['exclusive_ns']):
        raise ValueError('inconsistent last physical helical state, coefficients, image receipt or prior cost')
    base_groups=base_groups+registered
    knots=np.array(cfg['matrix_knots'])
    if knots[0]!=0 or knots[-1]!=1 or np.any(np.diff(knots)<=0):raise ValueError('invalid physical matrix knots')
    matrices=np.repeat(np.eye(3)[None],len(knots),axis=0)
    stamp=time.perf_counter_ns();admin=0;fees={};stack=[]
    geomnodes=np.asarray(donor['time_nodes']);nodes=np.asarray(donor['node_coefficients']);flow=np.asarray(donor['nonlinear_time_controls'])
    if tuple(grid['time_nodes'])!=tuple(geomnodes) or digest(nodes)!=donor['node_sha256'] or digest(flow)!=donor['edge_sha256']:
        raise ValueError('different nonlinear helical time expression')
    rows15=fourteen['current_observations'];windows=np.asarray(seven['time_supports'])
    centers=seven['fresh_centers'];history=[];reports=[];observed={};accepted=trials=0;companion=seven['initial_companion'];slabs=[nine['free_normal_comparisons'][-1]];strict=nine['strict_material']
    tested_terminal_moves=0;final_contact_tests=[]
    def io(fn):
        nonlocal admin
        t=time.perf_counter_ns()
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-t;admin+=dt
            if stack:stack[-1]+=dt
    def pay(key,fn):
        t=time.perf_counter_ns();stack.append(0)
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-t;fees[key]=fees.get(key,0)+dt-stack.pop()
            if stack:stack[-1]+=dt
    def save(status):
        costs=dict(fees);costs['remaining_numerical_control']=max(0,time.perf_counter_ns()-stamp-admin-sum(costs.values()))
        def write():
            rec=dict(identity=cfg['identity'],forty=zp,nine=pin9,received_nine_sha=nine_sha,
                initial_metric=seven['initial_metric'],physical_clock=seven['physical_clock'],radius=tau,grids=cfg['grids'],
                physical_knots=knots.tolist(),positive_matrices=matrices.tolist(),matrix_sha256=digest(matrices),
                inherited_scalar_count=forty['total_scalar_shear_count'],accepted_matrix_changes=accepted,
                working_retained=accepted,trials=trials,cursor=len(history),history=history,reports=reports,
                current_observations=list(observed.values()),strict_material=strict,free_normal_comparisons=slabs,
                changed_terminal_matrices=tested_terminal_moves,new_terminal_image_tests=final_contact_tests,
                initial_companion=companion,total_exclusive_ns=sum(costs.values()),cost_ns=costs,status=status,continuous_solution=False)
            tmp=a.out/'state.tmp';tmp.write_text(json.dumps(rec,allow_nan=False)+'\n');os.replace(tmp,a.out/'state.json');return rec
        return io(write)
    try:
        hot=set(map(tuple,donor['localized_cartesian_jet_centers']))|set(map(tuple,donor15['fresh_centers']))|set(map(tuple,donor2['fresh_centers']))|set(map(tuple,centers))
        hot.update(map(tuple,pair['material_pair']));hot.update(map(tuple,strict['material_pair']))
        for row in list(seven['current_observations'])+list(eleven['current_observations'])+list(rows15)+list(ten['current_observations'])+list(nine['current_observations'])+forty['current_observations']:
            hot.update(tuple(label) for label in (row['gram_peak'][0],row['minimum'][0],row['curvature'][1],*row['balls'][1:3]))
        for r in grid['selected']+grid['independent']:
            for lab in (r['gram_peak'][0],r['minimum'][0],r['component'][0],r['curvature'][1],*r['balls'][1:3]):
                hot.add(tuple(lab))
        end=original[len(REFERENCE_TIMES)-1];pose=donor['registered_pose']
        def create():
            shells=[]
            for i,n in enumerate(cfg['grids']):
                m=CartesianPath(n,'helix',hot,independent=bool(i))
                m.receive_endpoint(end,tuple(donor['phase_seed']),tuple(donor['angle_phases']),tau)
                m.set_path(end,np.asarray(pose['rotation']),np.asarray(pose['translation']),geomnodes)
                install(m,donor['localized_cartesian_jet_centers'],donor['jet_support_radius']);install_pose_fields(m);m.select(0.)
                if m.nvar!=nodes.shape[1]:raise ValueError('different inherited material columns')
                shell=ReleasedPath(m,end,dict(donor,radius=tau),nodes)
                shell.restore(donor,old20,donor15['fresh_centers'],donor15['support_radius'],donor15['time_supports'],tau,pair['material_pair'])
                shell.install_spatial(old15,donor2['fresh_centers'],donor2['support_radius'],donor2['time_supports'])
                shell.add_terminal_and_curvature(old2,centers,seven['support_radius'],windows);shells.append(PhysicalPath(shell,old7,old_shears,old_slabs))
            return shells
        shells=pay('restore_both_full_material_grids_and_current_spatial_cartesian_columns',create)
        for sh in shells:sh.groups=base_groups;sh.knots=knots;sh.frames=matrices
        keys={(int(r['edge']),float(r['fraction'])) for r in list(rows15)+list(ten['current_observations'])+list(nine['current_observations'])+forty['current_observations']}
        def add_physical(target):
            node_times=np.asarray([physical_time_for(geomnodes,v) for v in geomnodes])
            e=int(np.clip(np.searchsorted(node_times,target,side='right')-1,0,len(node_times)-2))
            lo,hi=0.,1.
            for _ in range(46):
                h=(lo+hi)/2.
                t=physical_time_for(geomnodes,interval_time(geomnodes[e],geomnodes[e+1],h))
                if t<target:lo=h
                else:hi=h
            keys.add((e,(lo+hi)/2))
        for c,r in cfg['shear_windows']:
            for t in (c-.47*r,c,c+.47*r):
                if 0.<t<1.:add_physical(t)
        for x,y in zip(knots[:-1],knots[1:],strict=True):
            add_physical((x+y)/2)
            if x>0.:add_physical(x)
        allkeys=[(i,e,h) for i in range(len(shells)) for e,h in sorted(keys)]
        def measure(selected,proposal=None):
            out={};cuts=[]
            for i,e,h in selected:
                row,der=shells[i].observe(e,h,proposal);out[i,e,h]=dict(row,grid_index=i);cuts.extend(der)
            return out,cuts
        observed,_=pay('two_complete_material_grids_and_all_old_and_new_physical_times',lambda:measure(allkeys))
        def build_end():
            from r938_outward_binary_intervals_for_the_actual_registered_strip import negative_exponential
            negative_exponential.fine=True
            mother=EndValues(shells[0].mesh,donor,end,nodes[-1],frames(donor['localized_cartesian_jet_centers']),
                             frames(donor['new_cartesian_centers']),donor['new_support_radius'])
            parent_end=EndProof(mother,old20,frames(donor15['fresh_centers']),donor15['support_radius'],cert)
            released=ReleasedEnd(parent_end,old15[-1],centers,seven['support_radius'])
            return PhysicalEndpoint(released,np.einsum('i,ijk->jk',weights(1.,windows),old7),old_shears,old_slabs)
        model=pay('bind_complete_actual_endpoint_to_the_two_update_motion_and_new_spatial_fields',build_end)
        model.groups=base_groups;model.final_frame=matrices[-1]
        D0=Fraction(strict['initial_upper'])
        def material(table):
            pairs={tuple(map(tuple,strict['material_pair'])),tuple(map(tuple,pair['material_pair']))}
            for row in table.values():
                if row['physical_time']==1.:
                    for name in ('shortening_record','chord_record'):
                        if name in row:pairs.add(tuple(map(tuple,row[name]['labels'])))
            return endpoint_material(model,None,pairs,D0)
        reports.append(fields(list(observed.values())));save('restored the actual 126 inherited shears and both current strict endpoint bounds on augmented grids')
        norms=(lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0],lambda r:1.-r['minimum'][1])
        def scalar_scores(before):
            v=before['values']
            return np.maximum(1.e-12,np.asarray([v[0],v[1],v[2],1.+v[3]]))
        start=time.monotonic()
        for k in range(cfg['visits']):
            if time.monotonic()-start>cfg['search_seconds']:break
            before=fields(list(observed.values()));scales=scalar_scores(before)
            family=cfg['family_order'][k%len(cfg['family_order'])];release=(k%3!=0)
            train=set()
            for i in range(len(shells)):
                local=[key for key in observed if key[0]==i]
                for fn in norms:
                    train.update(sorted(local,key=lambda u:fn(observed[u]),reverse=True)[:cfg['time_peaks']])
                for target in knots[1:]:
                    train.add(min(local,key=lambda u:abs(observed[u]['physical_time']-target)))
            rec=dict(visit=k,family=family,terminal_free=release,attempts=[]);history.append(rec)
            try:
                step,meta=pay('differentiate_two_spectra_both_principal_rates_and_both_orders_of_each_partner',
                    lambda:matrix_direction(shells,observed,sorted(train),knots,matrices,scales,tau,family,
                        cfg['matrix_trust'][k%len(cfg['matrix_trust'])],release,cfg['matrix_extrema']))
                rec['direction']=meta
            except (ArithmeticError,np.linalg.LinAlgError,ValueError) as exc:
                rec['direction_error']=repr(exc);save('singular direction');continue
            if step is None or not np.any(step):save('zero physical matrix direction');continue
            for gain in cfg['matrix_gains']:
                proposal=matrices+gain*step;trials+=1;line=dict(gain=gain);rec['attempts'].append(line)
                if not all(positive(L) for L in proposal) or not np.array_equal(proposal[0],np.eye(3)):
                    line['reason']='a physical matrix failed exact positive definiteness or the initial lock';continue
                changed=np.any(proposal!=matrices,axis=(1,2))
                if not np.any(changed):
                    line['reason']='no changed binary knot';continue
                moved=bool(changed[-1])
                active={p for p,r in observed.items() if np.any(blend(knots,r['physical_time'])[changed]!=0.)}
                for sh in shells:sh.frames=proposal
                model.final_frame=proposal[-1]
                try:
                    first,_=pay('complete_native_physical_frames_on_the_two_extreme_sets',lambda:measure(sorted(active&train)))
                    if any(r['coincidences'] for r in first.values()) or any(
                        fn(r)>1.012*scales[i] for r in first.values() for i,fn in enumerate(norms)):
                        line['reason']='the two true pilot grids';continue
                    rest,_=pay('all_remaining_real_slices_with_ordered_GL4_GL8_and_far_pairs',lambda:measure(sorted(active-train)))
                    fresh=observed|first|rest;after=fields(list(fresh.values()));now=scalar_scores(after);line['scores']=after
                    if (any(r['coincidences'] for r in rest.values()) or np.max(now/scales)>1.012 or
                        now[0]>scales[0]+1.e-5 or now[family]>=scales[family]*(1.-1.e-7) or
                        np.dot(cfg['selection_weights'],now/scales-1.)>=-1.e-5):
                        line['reason']='complete fixed-metric, curvature, contact and minimum-eigenvalue observation';continue
                    certificate=pay('the_changed_wide_end_with_both_material_orientations',lambda:material(fresh)) if moved else strict
                    if not certificate['material_proved']:line['reason']='whole material amplitude';continue
                    if moved:
                        terminal=max((r for r in fresh.values() if r['physical_time']==1.),key=norms[2])
                        targets=[(slabs[-1]['source'],slabs[-1]['partner']),terminal['balls'][1:3]];images=[]
                        for u,v in dict.fromkeys((tuple(u),tuple(v)) for u,v in targets):
                            images.append(pay('new_wide_matrix_image_against_the_complete_original_initial_body',
                                lambda:free_normal(lambda lab:model.values(lab)[1],list(u),list(v),Fraction(companion['position_upper']))))
                        current=max(images,key=lambda row:Fraction(row['lower']))
                        line['image_lower']=current['lower']
                        if Fraction(current['lower'])<=0:line['reason']='complete image gap unresolved';continue
                        final_contact_tests.extend(images);slabs.append(current);tested_terminal_moves+=1
                    matrices=proposal;observed=fresh;strict=certificate;reports.append(after);accepted+=1
                    line['accepted']=True
                    logrow=dict(visit=k,scores=after,changed_knots=np.flatnonzero(changed).tolist(),actual_end_changed=moved)
                    io(lambda:print('R938_HELICAL_POSITIVE_MATRIX_CHANGE',json.dumps(logrow),flush=True));break
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:line['error']=repr(exc)
                finally:
                    for sh in shells:sh.frames=matrices
                    model.final_frame=matrices[-1]
            save('completed physical matrix visit')
        done=save('finished')
        io(lambda:print('R938_TRUE_HELICAL_MATRICES_AFTER_FORTY_FINAL',json.dumps(dict(working=accepted,trials=trials,
            cursor=len(history),q=done['matrix_sha256'],exclusive_ns=done['total_exclusive_ns'],
            changed_terminal_matrices=tested_terminal_moves,initial=reports[0],current=reports[-1],
            material=strict,image=slabs[-1],whole_solution=False)),flush=True))
    except BaseException as exc:
        save('aborted after actual recorded work '+repr(exc));raise

if __name__=='__main__':main()
