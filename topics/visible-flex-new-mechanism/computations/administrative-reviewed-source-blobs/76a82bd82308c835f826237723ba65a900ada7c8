"""Repair the four-change physical trajectory with finite spectral and ordered-contact cuts."""
import zipfile
from r938_actual_metric_polar_frames_and_both_principal_rates_on_the_joined_sphere import physical_frames
from r938_finite_step_spectral_and_short_chord_contact_cuts_on_the_joined_helical_and_cubic_motion import separation_observations,separate
from r938_whole_cartesian_grafting_of_the_returned_shared_helical_junctions_and_cubic_endpoint import common_material,CubicMaterial,Graft,full_direction
from r938_renewing_the_two_macro_bounds_and_chord_axis_area_as_the_joint_helical_endpoint_moves import CubicEnd,MovingHull,read_end,load_rows,area_move,area_observations
from r938_two_true_curvature_integrals_and_their_cartesian_differentials_on_the_helical_cubed_sphere import quadrature
from r938_attained_rational_time_witnesses_and_the_spatial_derivatives_of_both_gram_extrema import receive_clock
import argparse
import hashlib
import json
import os
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r938_restore_the_fourteen_update_cubic_body_in_an_eight_control_rational_helical_motion import (
    receive_state,receive,digest,CartesianPath,REFERENCE_TIMES,install,Physical,AffineControls,RationalShell,
    summary)
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import bracket
from r938_independent_bounded_rational_cartesian_fields_and_the_three_received_polynomial_tails import TAIL_TEMPLATE_NS
from r938_raw_rational_helical_controls_on_both_orders_of_every_short_material_segment import ReceivedField,EdgeData
from r938_physical_rows_for_material_time_clocks_and_moving_cartesian_helical_fields import sample
from r938_shared_rational_junction_positions_and_the_two_actual_control_time_extrema import Joined,JoinedBasis,direction
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import choose_centers


def tag_bytes(value):
    return hashlib.sha256(np.ascontiguousarray(value).view(np.uint8)).hexdigest()


def main():
    parser=argparse.ArgumentParser()
    for k in ('request','parent','endpoint','two_clock_parent','two_update_parent','joined','cubic','four','finite','out'):parser.add_argument(k,type=Path)
    a=parser.parse_args();c=json.loads(a.request.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    donor,native=receive_state(a.parent,c['parent']);latest=donor['material_endpoint_comparisons'][-1]['bounds']
    saved,old_clock,old_shape=receive_clock(a.two_clock_parent,c['clock_parent'])
    if (saved['parent']!=c['parent'] or saved['received_q_sha256']!=digest(native)
        or saved['new_clock_radius']!=c['clock_radius'] or not saved['attained_endpoints'][-1]['material_proved']):raise ValueError('different raw path inside the two-clock parent')
    prior3=saved
    saved,old_clock,old_shape=receive_clock(a.two_update_parent,c['returned_two'])
    if (saved['two_clock_parent']!=c['clock_parent'] or saved['parent']!=c['parent']
        or saved['received_q_sha256']!=digest(native) or saved['new_clock_radius']!=c['clock_radius']
        or not saved['attained_endpoints'][-1]['material_proved'] or saved['nodes']!=donor['nodes']
        or saved['physical_clock']!=donor['physical_clock']
        or saved['new_clock_sites']!=prior3['new_clock_sites'] or saved['new_spatial_columns']!=prior3['new_spatial_columns']):
        raise ValueError('different actual two-update history, frozen endpoints or raw position dictionary')
    pin=c['joined']
    if a.joined.stat().st_size!=pin['bytes'] or hashlib.sha256(a.joined.read_bytes()).hexdigest()!=pin['sha256']:
        raise ValueError('different official shared-junction archive')
    with zipfile.ZipFile(a.joined) as archive:
        keys=[n for n in archive.namelist() if Path(n).name=='state.json']
        if len(keys)!=1:raise ValueError('one attained junction state required')
        joined=json.loads(archive.read(keys[0]))
    jq=np.asarray(joined['joint_controls']);cubic,cq=receive_state(a.cubic,c['cubic'])
    common_material(donor,cubic)
    receipt=cubic['material_endpoint_comparisons'][-1]['bounds']
    if (joined['identity']!=pin['identity'] or joined['status']!='finished' or tag_bytes(jq)!=pin['q']
        or joined['joint_sha256']!=pin['q'] or joined['retained']!=pin['accepted'] or joined['trials']!=pin['trials']
        or not (1<=len(joined['history'])<=pin['maximum_visits'])
        or sum(len(r['trials']) for r in joined['history'])!=pin['trials']
        or sum(bool(s.get('retained')) for r in joined['history'] for s in r['trials'])!=pin['accepted']
        or joined['total_exclusive_ns']!=pin['exclusive_ns']
        or sum(joined['cost_ns'].values())!=pin['exclusive_ns'] or joined['parent']!=c['returned_two']
        or joined['received_clock_sha256']!=tag_bytes(old_clock) or joined['received_cartesian_sha256']!=tag_bytes(old_shape)
        or joined['fixed_metric']!=saved['fixed_initial'] or joined['physical_clock']!=saved['physical_clock'] or joined['nodes']!=saved['nodes'] or np.any(jq[[0,-1]])
        or not receipt['image_proved'] or not receipt['material_proved'] or not receipt['radius_097_suffices']
        or not cubic['current_facet_chain'] or not cubic['received_outer_sha256']==digest(np.asarray(cubic['received_outer_layer']))):
        raise ValueError('wrong physical parents, endpoint, ancestor coefficients or attained accounting')
    pin4=c['four']
    if a.four.stat().st_size!=pin4['bytes'] or hashlib.sha256(a.four.read_bytes()).hexdigest()!=pin4['sha256']:
        raise ValueError('different official four-change graft archive')
    with zipfile.ZipFile(a.four) as zf:
        keys=[k for k in zf.namelist() if Path(k).name=='state.json']
        if len(keys)!=1:raise ValueError('expected a unique four-change state')
        four=json.loads(zf.read(keys[0]))
    q4=np.asarray(four['joint_controls'])
    if (four['identity']!=pin4['identity'] or four['status']!='finished' or four['parent']!=c['joined']
        or four['cubic_parent']!=c['cubic'] or four['received_junction_sha256']!=tag_bytes(jq)
        or tag_bytes(q4)!=pin4['q'] or four['joint_sha256']!=pin4['q'] or four['retained']!=pin4['accepted']
        or len(four['history'])!=pin4['cursor'] or four['trials']!=pin4['trials']
        or sum(len(r['trials']) for r in four['history'])!=pin4['trials']
        or four['total_exclusive_ns']!=pin4['exclusive_ns'] or sum(four['cost_ns'].values())!=pin4['exclusive_ns']
        or four['fixed_metric']!=saved['fixed_initial'] or four['nodes']!=saved['nodes']
        or four['physical_clock']!=saved['physical_clock'] or four['site_radius']!=c['graft_radius']
        or four['radius']!=c['radius'] or not four['current_endpoint']['material_proved']
        or not four['current_endpoint']['image_proved'] or np.any(q4[0])):
        raise ValueError('different physical four-change path, endpoint receipts, marked times or charge')
    latest_pin=c['finite_four']
    if a.finite.stat().st_size!=latest_pin['bytes'] or hashlib.sha256(a.finite.read_bytes()).hexdigest()!=latest_pin['sha256']:
        raise ValueError('different second four-change archive')
    with zipfile.ZipFile(a.finite) as zf:
        members=[p for p in zf.namelist() if Path(p).name=='state.json']
        if len(members)!=1:raise ValueError('the actual second four-change state is missing')
        reached=json.loads(zf.read(members[0]))
    reached_q=np.asarray(reached['joint_controls']);reached_proof=reached['current_endpoint']
    if (reached['identity']!=latest_pin['identity'] or reached['status']!='finished' or
        reached['four_parent']!=pin4 or reached['parent']!=c['joined'] or reached['cubic_parent']!=c['cubic'] or
        reached['received_four_sha256']!=tag_bytes(q4) or reached['joint_sha256']!=latest_pin['q'] or
        tag_bytes(reached_q)!=latest_pin['q'] or np.any(reached_q[0]) or
        reached['sites'][:len(four['sites'])]!=four['sites'] or reached['site_radius']!=four['site_radius'] or
        reached['fixed_metric']!=four['fixed_metric'] or reached['nodes']!=four['nodes'] or
        reached['physical_clock']!=four['physical_clock'] or reached['active_edges']!=four['active_edges'] or
        reached['variable_slots']!=four['variable_slots'] or reached['radius']!=four['radius'] or
        (reached['retained'],reached['trials'],reached['total_exclusive_ns'])!=(4,22,latest_pin['exclusive_ns']) or
        sum(reached['cost_ns'].values())!=latest_pin['exclusive_ns'] or
        sum(len(r['trials']) for r in reached['history'])!=22 or
        not reached_proof['material_proved'] or not reached_proof['image_proved'] or not reached['current_facet_chain']):
        raise ValueError('different attained eight-change family, metric, actual endpoint, dictionary or fee')
    bound=donor['received_bounds'];nodes=np.asarray(donor['nodes']);tau=c['radius']
    old=np.asarray(donor['original_controls']);adj=np.asarray(donor['received_changes'])
    affine=np.asarray(donor['received_affine']);last=np.asarray(donor['received_final_layer'])
    if (donor['parent']!=c['parent_input'] or donor['radius']!=tau or not latest['material_proved']
        or not latest['radius_097_suffices'] or donor['rational_control_stride']!=7 or donor['denominator']!='(1+s^2)^2'
        or digest(old)!=c['prior_six']['q'] or digest(adj)!=c['prior_24']['q']
        or digest(affine)!=c['prior_19']['q'] or digest(last)!=c['prior_14']['q']
        or donor['nonlinear_endpoint_parent']!=c['nonlinear_endpoint_parent']
        or any(np.any(q[0]) for q in (old,adj,affine,last,native))):
        raise ValueError('different full path ancestry, clock, radius, frozen initial input or endpoint proofs')
    anchor,endpoints=receive(a.endpoint,c['nonlinear_endpoint_parent'],'node_coefficients')
    if list(nodes)!=donor['physical_clock']['physical_knots'] or tuple(anchor['time_nodes'])!=REFERENCE_TIMES:
        raise ValueError('the actual received physical clock changed')
    endpoint=endpoints[len(REFERENCE_TIMES)-1];pose=donor['registered_pose'];prior=donor['current_observations']
    start=time.perf_counter_ns()-TAIL_TEMPLATE_NS;io_ns=0;fees={'exact_imported_tail_templates':TAIL_TEMPLATE_NS}
    history=[];reports=[];observations=[];exchanges=[];accepted=trials=0;active=[];slots=[];sites=[];q=None;observed={}
    invariant=reached_proof;hull=None;end_proof=None;beta=[];endpoint_reads=[];area_reads=[];rules=[];chain=None
    def admin(fn):
        nonlocal io_ns
        begin=time.perf_counter_ns()
        try:return fn()
        finally:io_ns+=time.perf_counter_ns()-begin
    def paid(name,fn):
        begin=time.perf_counter_ns()
        try:return fn()
        finally:fees[name]=fees.get(name,0)+time.perf_counter_ns()-begin
    def save(status):
        costs=dict(fees)
        costs['other_numeric_control']=max(0,time.perf_counter_ns()-start-io_ns-sum(costs.values()))
        out=dict(identity=c['identity'],status=status,finite_four=latest_pin,received_latest_xyz=tag_bytes(reached_q),four_parent=pin4,received_four_sha256=tag_bytes(q4),parent=c['joined'],cubic_parent=c['cubic'],received_junction_sha256=tag_bytes(jq),received_clock_sha256=tag_bytes(old_clock),
            received_cartesian_sha256=tag_bytes(old_shape),received_rational_parent=c['parent'],two_clock_parent=c['clock_parent'],
            nodes=nodes.tolist(),physical_clock=donor['physical_clock'],fixed_metric=saved['fixed_initial'],radius=tau,
            active_edges=active,variable_slots=slots,sites=sites,site_radius=c['graft_radius'],
            joint_controls=None if q is None else q.tolist(),joint_sha256=None if q is None else tag_bytes(q),
            position_rule='complete position (1-beta)Y+beta Z, beta a scalar quintic per original edge; common material columns include Z_terminal in all three coordinates, a translation and the local functions; the terminal even slot is free',blend_nodes=beta,endpoint_reads=endpoint_reads,area_reads=area_reads,current_facet_chain=chain,
            cubic_parent_endpoint=receipt,current_endpoint=invariant,observed_fractions={str(e):sorted(v) for e,v in observed.items()},
            finite_time_scope='Exact two-sided enlarged rational tangents on indicated frozen input labels; native grids use floating arithmetic; full material, reach, and evaluation transfer remain open.',
            current_observations=observations,reports=reports,exact_time_exchange=exchanges,
            retained=accepted,trials=trials,history=history,cost_ns=costs,total_exclusive_ns=sum(costs.values()),complete_continuous_solution=False)
        def write():
            f=a.out/'state.tmp';f.write_text(json.dumps(out,allow_nan=False)+'\n');os.replace(f,a.out/'state.json')
        admin(write)
        return out
    def log(key,row):admin(lambda:print(key,json.dumps(row,allow_nan=False),flush=True))
    try:
        prior=joined['current_observations'];lastedge=len(nodes)-2
        centers=saved['new_clock_sites'];columns=saved['new_spatial_columns'];old_sites=donor['new_centers']
        sites=[list(x) for x in reached['sites']]
        selectors=(lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0],lambda r:-r['minimum'][1])
        new_rows=reached['current_observations']
        for k,selector in enumerate(selectors):
            for j in (0,1):
                rr=max((r for r in new_rows if r['grid']==j),key=selector)
                ls=([rr['gram_peak'][0]],[rr['curvature'][1]],rr['balls'][1:3],[rr['minimum'][0]])[k]
                for label in ls:
                    if list(label) not in sites:sites.append(list(label))
                    axis,side,u,v=label
                    # Overlay shared XYZ supports on both sides of the measured
                    # tangent/curvature or contact witness in its true face chart.
                    shift=c['material_neighbor_spacing']
                    for x,y in ((-shift,0.),(shift,0.),(0.,-shift),(0.,shift)):
                        loc=[axis,side,u+x,v+y]
                        if abs(loc[2])<1 and abs(loc[3])<1 and loc not in sites:sites.append(loc)
        rules=[quadrature(n) for n in c['area_orders']]
        hot=set(map(tuple,centers))|set(map(tuple,sites))|set(map(tuple,joined['sites']))|set(map(tuple,invariant['material_pair']))|set(rules[0][0])|set(rules[1][0])
        for k in ('original','received_adjacent','received_affine','received_final','new'):hot.update(map(tuple,donor[k+'_centers']))
        for r in new_rows+prior+cubic['current_observations']:hot.update(tuple(v) for v in (r['gram_peak'][0],r['minimum'][0],r['curvature'][1],*r['balls'][1:3],r['component'][0]))
        active=set(saved['active_edges'])|set(joined['active_edges'])
        start_edge=max(0,lastedge+1-c['graft_tail_edges']);active.update(range(start_edge,lastedge+1))
        beta=[min(1.,max(0.,(k-start_edge)/(lastedge+1-start_edge))) for k in range(len(nodes))]
        for f in selectors:
            rr=max(prior,key=f);e,_=bracket(nodes,rr['geometric_time'])
            active.update(x for x in (e-1,e,e+1) if 0<=x<=lastedge)
        active=sorted(active);slots=sorted([2*e+1 for e in active]+[2*e for e in active if e-1 in active]+[2*(lastedge+1)])
        if active!=four['active_edges'] or slots!=four['variable_slots']:raise ValueError('different interface constraints at the graft junctions')
        beta=list(reached['blend_nodes'])
        observed={e:{0.,.25,.5,.75,1.} for e in active};targets={e:set() for e in active}
        for ex in saved['exact_time_exchange']:
            for es,v in ex.get('all_times_by_edge',{}).items():observed[int(es)].update(v)
            for m in ex['marked']:
                label=tuple(m['label']);hot.add(label)
                for row in m['extrema']:
                    h=float(Q(row['actual_time']));e=int(m['edge']);observed[e].add(h)
                    targets[e].add((int(m['grid']),label,h))
        for es,hs in joined['observed_fractions'].items():observed[int(es)].update(hs)
        for ex in joined['exact_time_exchange']:
            for row in ex.get('marked',[]):
                e=row['edge'];l=tuple(row['label']);hot.add(l)
                for v in row['extrema']:
                    h=float(Q(v['actual_time']));observed[e].add(h);targets[e].add((int(row['grid']),l,h))
        for es,hs in four['observed_fractions'].items():observed[int(es)].update(hs)
        for ex in four['exact_time_exchange']:
            for row in ex.get('marked',[]):
                e=row['edge'];l=tuple(row['label']);hot.add(l)
                for v in row['extrema']:
                    h=float(Q(v['actual_time']));observed[e].add(h);targets[e].add((int(row['grid']),l,h))
        for es,hs in reached['observed_fractions'].items():observed[int(es)].update(hs)
        for exchange_record in reached['exact_time_exchange']:
            for row in exchange_record.get('marked',[]):
                e=row['edge'];lab=tuple(row['label']);hot.add(lab)
                for v in row['extrema']:
                    h=float(Q(v['actual_time']));observed[e].add(h);targets[e].add((int(row['grid']),lab,h))
        for r in prior+new_rows:
            e=r['edge']
            if e in observed:observed[e].add(float(r['fraction']))
        log('R938_RECEIVED_FOUR_GRAFT_HISTORY',dict(shared_parent_visits=len(joined['history']),shared_parent_trials=joined['trials'],
                shared_parent_exclusive_ns=joined['total_exclusive_ns'],prior_cost=saved['total_exclusive_ns'],prior_marks=saved['exact_time_exchange'][-1],
                endpoint=invariant,variable_slots=slots,active_edges=active))
        prior_slot={e:i for i,e in enumerate(saved['active_edges'])}
        def setup():
            matches=[]
            for j,n in enumerate(c['grids']):
                m=CartesianPath(n,'helix',hot,independent=bool(j))
                m.receive_endpoint(endpoint,tuple(donor['phase_seed']),tuple(donor['angle_phases']),tau)
                m.set_path(endpoint,np.asarray(pose['rotation']),np.asarray(pose['translation']),nodes)
                install(m,donor['original_centers'],donor['original_radius'])
                l0=Physical(m,nodes,old,donor['received_adjacent_centers'],donor['received_adjacent_radius'],tau)
                l1=AffineControls(l0,adj,donor['received_affine_centers'],donor['received_affine_radius'],tau)
                l2=AffineControls(l1,affine,donor['received_final_centers'],donor['received_final_radius'],tau)
                shell=RationalShell(l2,last,old_sites,donor['new_radius'],tau)
                if shell.B.shape[2]!=native.shape[1] or columns[-1]>=native.shape[1]:raise ValueError('wrong spatial basis order')
                world=ReceivedField(shell,endpoint,donor,native)
                blocks={}
                common=None;cubic_table=None
                for e in active:
                    raw=EdgeData(world,e,centers,c['clock_radius'],columns)
                    rec=saved['translating_frames'].get(str(e))
                    if rec is not None:raw.boost=np.asarray(rec['moving_frame'])
                    clk=old_clock[prior_slot[e]] if e in prior_slot else np.zeros_like(old_clock[0])
                    shape=old_shape[prior_slot[e]] if e in prior_slot else np.zeros_like(old_shape[0])
                    if common is None:
                        common=JoinedBasis(raw,joined['sites'],joined['site_radius'])
                        cubic_table=CubicMaterial(raw,cubic,sites,c['graft_radius'])
                    member=Joined(raw,common,clk,shape);member.q=jq
                    blocks[e]=Graft(member,cubic_table,beta[e:e+2])
                matches.append((shell,blocks))
            return matches
        models=paid('native_eight_control_history_both_raw_short_orders_and_shared_cartesian_two_jets',setup)
        end_proof=paid('reconstruct_actual_cubic_endpoint_expression',lambda:CubicEnd(models[0][0].mesh,endpoint,cubic,sites,c['graft_radius']))
        hull=paid('restore_actual_inner_lattice_with_source_and_facet_errors',lambda:MovingHull(cubic,sites,c['graft_radius']))
        dim=models[0][1][active[0]].basis.full.shape[2]
        q=np.zeros((2*len(nodes)-1,dim,3))
        if reached_q.shape[0]!=len(q) or reached_q.shape[1]>dim:raise ValueError('unexpected eight-change basis expansion')
        q[:,:reached_q.shape[1]]=reached_q
        zero_c=np.zeros(3*dim+1);zero_z=np.zeros((7,0,3))
        timing=sorted(set(saved['geometric_observation_times'])|set(float(r['geometric_time']) for r in prior))
        timing=sorted(set(timing)|set(float(r['geometric_time']) for r in cubic['current_observations']))
        for t in timing:
            e,h=bracket(nodes,t)
            if e in observed:observed[e].add(float(h))
        outside=paid('unchanged_edges_at_all_new_working_and_independent_material_labels',
            lambda:[dict(shell.observe(t,native,False)[0],grid=j) for j,(shell,_) in enumerate(models) for t in timing if bracket(nodes,t)[0] not in active])
        def read(z,fractions,der=False,blend=None):
            if blend is None:blend=beta
            rows=[];cuts=[]
            for j,(_,blocks) in enumerate(models):
                for e,block in blocks.items():
                    block.q=z;block.coefficients=blend[e:e+2]
                    for h in sorted(fractions[e]):
                        r,cc=sample(block,h,zero_c,zero_z,tau,der)
                        rows.append(dict(r,grid=j));cuts.extend((k,v,e,x,h) for k,v,_,x,_ in cc)
                        if der:
                            # Return a lower and upper tangent row at each previously paid marked label,
                            # even if a competing grid label is currently a little worse.
                            ids=[block.index[L] for j0,L,time0 in targets[e] if j0==j and time0==h]
                            if ids:
                                Y,_=block.evaluate(h,zero_c,zero_z);T=Y[ids,1:3]
                                U=block.mesh.W[ids]@T;vals,V=np.linalg.eigh(U@U.swapaxes(1,2))
                                D=block.grid_columns(np.asarray(ids),h,zero_c,zero_z)[0]
                                for ix,mid in enumerate(ids):
                                    for ax,k,s in ((0,3,-1.),(1,0,1.)):
                                        a=V[ix,:,ax]@block.mesh.W[mid]
                                        grad=2*s*(np.einsum('i,ikd->kd',a,D[ix,1:3])@(a@T[ix]))
                                        cuts.append((k,float(s*(vals[ix,ax]-1)),e,grad,h))
            return rows,cuts
        def exchange(z):
            goods=[]
            for j,(_,blocks) in enumerate(models):
                input_rows=[r for r in observations if r.get('grid')==j and r['edge'] in blocks]
                for field,choose,tag in (('gram_peak',selectors[0],'largest relative error'),('minimum',selectors[3],'least eigenvalue')):
                    rr=max(input_rows,key=choose);e=rr['edge'];label=tuple(rr[field][0]);block=blocks[e];block.q=z;block.coefficients=beta[e:e+2]
                    result=block.marked(label,c['time_tolerance'],c['time_splits'])
                    goods.append(dict(grid=j,edge=e,label=label,selection=tag,extrema=result))
                    for o in result:
                        h=float(Q(o['actual_time']));observed[e].add(h);targets[e].add((j,label,h))
            return goods
        started=time.monotonic()
        observations=paid('reference_after_restoring_two_changes_and_free_shared_knot_columns',lambda:read(q,observed)[0])+outside
        def pairs(rr):
            return [r['both_parities']['pair'] for r in rr if r.get('both_parities') and
                    isinstance(r['both_parities'],dict) and isinstance(r['both_parities'].get('pair'),(list,tuple)) and len(r['both_parities']['pair'])==2
                    and all(isinstance(z,(list,tuple)) and len(z)==4 for z in r['both_parities']['pair'])]
        invariant,_=paid('strict_moved_endpoint_on_the_augmented_four_change_material_dictionary',lambda:read_end(end_proof,hull,q[-1],reached_proof,pairs(observations)))
        chain=hull.chain;endpoint_reads.append(invariant)
        area_reads.append(dict(at_start=paid('both_terminal_area_cubatures_after_grafting',lambda:area_observations(models,rules,q))))
        if not (invariant['material_proved'] and invariant['image_proved']):raise ArithmeticError('the independently recomputed graft endpoint lost one inherited strict gap')
        reports.append(summary(observations));save('received physical hybrid with free terminal controls')
        log('R938_SECOND_GRAFT_POLAR_RESTORED',dict(finite_four=latest_pin,expanded_sites=len(sites)-len(reached['sites']),current=reports[-1],endpoint=invariant))
        for visit in range(c['visits']):
            if time.monotonic()-started>c['search_seconds']:break
            if visit%c['exchange_period']==0:
                before=sum(map(len,observed.values()))
                ext=paid('both_full_time_spectral_extrema_of_current_movable_junctions_on_marked_frozen_controls',lambda:exchange(q))
                exchanges.append(dict(visit=visit,marked=ext))
                if sum(map(len,observed.values()))!=before:
                    observations=paid('whole_grid_at_new_true_dyadic_witnesses',lambda:read(q,observed)[0])+outside
                    reports.append(summary(observations))
                save('whole-time marked exchange')
            curr=np.asarray(reports[-1]['values']);peaks=np.maximum(1.e-6,[curr[0],curr[1],curr[2],1+curr[3]])
            chosen={e:{0.,.5,1.}|{t for _,_,t in targets[e]} for e in active}
            for e in active:
                local=[r for r in observations if r['edge']==e]
                for fn in selectors:chosen[e].add(float(max(local,key=fn)['fraction']))
            cuts=paid('differentiate_both_shared_sides_each_raw_order_and_each_actual_worst_spectrum',lambda:read(q,chosen,True)[1])
            cuts.extend([(0,v,e,x,h) for k,v,e,x,h in cuts if k==3])
            polar_sites=list(separation_observations(observations,active,c['polar_times_per_grid']))
            polar,frame_meta=paid('actual_polar_tangents_and_two_projected_Weingarten_differentials_at_each_partner',
                lambda:physical_frames(models,polar_sites,q,beta,tau,c['polar_material_per_time']))
            cuts.extend(polar)
            faces=paid('current_macro_depth_and_registered_chord_search_directions',lambda:load_rows(end_proof,hull,q[-1],invariant,c['depth_target']))
            cuts.extend((k,v,lastedge,np.r_[x,0.],1.) for k,v,x in faces)
            weights=c['objectives'][visit%len(c['objectives'])]
            free_beta=list(range(start_edge+1,lastedge+1))
            dz,db,meta=paid('sparse_joint_xyz_minimax_with_one_shared_physical_node',
                          lambda:full_direction(cuts,slots,q,np.r_[peaks,1.,1.,1.,1.],c['trust'][visit%len(c['trust'])],weights,beta,free_beta))
            separated=[]
            if dz is not None and (np.any(dz) or np.any(db)):
                probes=list(separation_observations(observations,active,c['probe_times']))
                for cut_index in range(c['finite_rounds']):
                    extra,info=paid('both_finite_spectral_slabs_and_two_ordered_contact_cones_on_the_actual_step',
                        lambda:separate(models,q,beta,dz,db,probes,curr,tau,c['probe_rows']))
                    separated.append(info)
                    cuts.extend(extra)
                    alt,be,more=paid('shared_cartesian_position_step_in_the_new_finite_supports',lambda:
                        full_direction(cuts,slots,q,np.r_[peaks,1.,1.,1.,1.],c['trust'][visit%len(c['trust'])],weights,beta,free_beta))
                    info['direction']=more
                    if alt is None or not (np.any(alt) or np.any(be)):break
                    dz,db=alt,be
            rec=dict(visit=visit,direction=meta,physical_frame_model=frame_meta,finite_separations=separated,trials=[]);history.append(rec)
            if dz is None or not (np.any(dz) or np.any(db)):save('no finite descent');continue
            variants=[(f,a) for f in c['fractions'] for a in c['area_gains']]
            for f,area_gain in variants:
                tz=q+f*dz;blend=np.clip(np.asarray(beta)+f*db,0.,1.).tolist();trials+=1;reason=dict(scale=f,area_gain=area_gain);rec['trials'].append(reason)
                try:
                    if area_gain:
                        area_block=models[0][1][lastedge];selected=invariant['material_pair']
                        if any(tuple(l) not in area_block.index for l in selected):selected=receipt['material_pair']
                        tz,ans=paid('actual_terminal_chord_preserving_area_root',lambda:area_move(area_block,rules[0],tz,selected,area_gain))
                        area_reads.append(dict(visit=visit,trial=trials,**ans))
                    new=paid('complete_moving_shell_on_all_training_independent_and_exchanged_times',lambda:read(tz,observed,blend=blend)[0])+outside
                    stat=summary(new);v=np.asarray(stat['values'])
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    reason['invalid_candidate']=repr(exc);continue
                reason['physical']=stat
                newval=np.r_[v[:3],1+v[3]]
                if (stat['coincidences'] or np.any(v[:3]>1.006*curr[:3]) or v[3]>.992*curr[3] or
                    v[0]>=curr[0] or (np.array(weights[:4])@((newval-np.r_[curr[:3],1+curr[3]])/peaks))>=-1.e-6):
                    reason['reason']='comparison with both current grids over all saved and new witnessed times';continue
                if np.any(tz[0]):raise ValueError('the fixed metric source moved')
                strict,_=paid('renew_actual_chord_and_closed_inner_hull_at_the_moved_endpoint',lambda:read_end(end_proof,hull,tz[-1],invariant,pairs(new)))
                reason['endpoint']=strict
                if not (strict['material_proved'] and strict['image_proved']):
                    reason['reason']='current endpoint has no positive certificate for both requested amplitudes';continue
                invariant=strict;chain=hull.chain;endpoint_reads.append(strict)
                area_reads.append(dict(accepted=accepted+1,by_grid=paid('both_area_rules_after_every_attained_terminal_change',lambda:area_observations(models,rules,tz))))
                q=tz;beta=blend;observations=new;reports.append(stat);accepted+=1;reason['retained']=True
                log('R938_SECOND_GRAFT_POLAR_CHANGE',dict(visit=visit,physical=stat,shared_node_amplitude=float(np.max(abs(q[::2])))));break
            save('completed shared-node visit')
        ext=paid('final_two_sided_marked_whole_time_spectra',lambda:exchange(q));exchanges.append(dict(final=True,marked=ext))
        observations=paid('final_working_and_independent_grids_at_remaining_new_witnesses',lambda:read(q,observed)[0])+outside
        reports.append(summary(observations));out=save('finished');log('R938_SECOND_GRAFT_POLAR_RESULT',dict(measured=reports[-1],endpoint=invariant,
            retained=accepted,trials=trials,q=tag_bytes(q),exclusive_ns=out['total_exclusive_ns'],whole_solution=False))
    except BaseException as exc:
        save('failed with the saved physical state: '+repr(exc));raise


if __name__=='__main__':main()
