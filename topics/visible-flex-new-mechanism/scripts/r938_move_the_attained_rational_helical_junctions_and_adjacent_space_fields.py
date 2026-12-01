"""Move the shared interior helical positions of the received two-clock history and its adjacent rational arcs."""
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
    for k in ('request','parent','endpoint','two_clock_parent','two_update_parent','out'):parser.add_argument(k,type=Path)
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
    invariant=saved['attained_endpoints'][-1]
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
        out=dict(identity=c['identity'],status=status,parent=c['returned_two'],received_clock_sha256=tag_bytes(old_clock),
            received_cartesian_sha256=tag_bytes(old_shape),received_rational_parent=c['parent'],two_clock_parent=c['clock_parent'],
            nodes=nodes.tolist(),physical_clock=donor['physical_clock'],fixed_metric=saved['fixed_initial'],radius=tau,
            active_edges=active,variable_slots=slots,sites=sites,site_radius=c['join_radius'],
            joint_controls=None if q is None else q.tolist(),joint_sha256=None if q is None else tag_bytes(q),
            position_rule='received two-update rational position plus common fixed material columns times the three controls (1-z)C_e + 4z(1-z)V_e + z C_(e+1), z=2h^2/(1+h^2); even slots are shared nodes',
            frozen_endpoint_certificate=invariant,observed_fractions={str(e):sorted(v) for e,v in observed.items()},
            finite_time_scope='Exact two-sided enlarged rational tangents on indicated frozen input labels; native grids use floating arithmetic; full material, reach, and evaluation transfer remain open.',
            current_observations=observations,reports=reports,exact_time_exchange=exchanges,
            retained=accepted,trials=trials,history=history,cost_ns=costs,total_exclusive_ns=sum(costs.values()),complete_continuous_solution=False)
        def write():
            f=a.out/'state.tmp';f.write_text(json.dumps(out,allow_nan=False)+'\n');os.replace(f,a.out/'state.json')
        admin(write)
        return out
    def log(key,row):admin(lambda:print(key,json.dumps(row,allow_nan=False),flush=True))
    try:
        prior=saved['current_observations'];lastedge=len(nodes)-2
        centers=saved['new_clock_sites'];columns=saved['new_spatial_columns'];old_sites=donor['new_centers']
        sites=list(map(list,choose_centers(saved,c['join_sites'])))
        selectors=(lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0],lambda r:-r['minimum'][1])
        for k,f in enumerate(selectors):
            rr=max(prior,key=f);loc=([rr['gram_peak'][0]],[rr['curvature'][1]],rr['balls'][1:3],[rr['minimum'][0]])[k]
            sites.extend(list(l) for l in loc if list(l) not in sites)
        hot=set(map(tuple,centers))|set(map(tuple,sites))|set(map(tuple,invariant['material_pair']))
        for k in ('original','received_adjacent','received_affine','received_final','new'):hot.update(map(tuple,donor[k+'_centers']))
        for r in prior:hot.update(tuple(v) for v in (r['gram_peak'][0],r['minimum'][0],r['curvature'][1],*r['balls'][1:3],r['component'][0]))
        active=set(saved['active_edges'])
        for f in selectors:
            rr=max(prior,key=f);e,_=bracket(nodes,rr['geometric_time'])
            active.update(x for x in (e-1,e,e+1) if 0<=x<=lastedge)
        active=sorted(active);slots=sorted([2*e+1 for e in active]+[2*e for e in active if e-1 in active])
        observed={e:{0.,.25,.5,.75,1.} for e in active};targets={e:set() for e in active}
        for ex in saved['exact_time_exchange']:
            for es,v in ex.get('all_times_by_edge',{}).items():observed[int(es)].update(v)
            for m in ex['marked']:
                label=tuple(m['label']);hot.add(label)
                for row in m['extrema']:
                    h=float(Q(row['actual_time']));e=int(m['edge']);observed[e].add(h)
                    targets[e].add((int(m['grid']),label,h))
        for r in prior:
            e=r['edge']
            if e in observed:observed[e].add(float(r['fraction']))
        log('R938_SHARED_INHERITED_EXCHANGE',dict(prior_cost=saved['total_exclusive_ns'],prior_marks=saved['exact_time_exchange'][-1],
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
                common=None
                for e in active:
                    raw=EdgeData(world,e,centers,c['clock_radius'],columns)
                    rec=saved['translating_frames'].get(str(e))
                    if rec is not None:raw.boost=np.asarray(rec['moving_frame'])
                    clk=old_clock[prior_slot[e]] if e in prior_slot else np.zeros_like(old_clock[0])
                    shape=old_shape[prior_slot[e]] if e in prior_slot else np.zeros_like(old_shape[0])
                    if common is None:common=JoinedBasis(raw,sites,c['join_radius'])
                    blocks[e]=Joined(raw,common,clk,shape)
                matches.append((shell,blocks))
            return matches
        models=paid('native_eight_control_history_both_raw_short_orders_and_shared_cartesian_two_jets',setup)
        dim=models[0][1][active[0]].basis.full.shape[2]
        q=np.zeros((2*len(nodes)-1,dim,3))
        zero_c=np.zeros(3*dim);zero_z=np.zeros((7,0,3))
        timing=sorted(set(saved['geometric_observation_times'])|set(float(r['geometric_time']) for r in prior))
        for t in timing:
            e,h=bracket(nodes,t)
            if e in observed:observed[e].add(float(h))
        outside=paid('unchanged_edges_at_all_new_working_and_independent_material_labels',
            lambda:[dict(shell.observe(t,native,False)[0],grid=j) for j,(shell,_) in enumerate(models) for t in timing if bracket(nodes,t)[0] not in active])
        def read(z,fractions,der=False):
            rows=[];cuts=[]
            for j,(_,blocks) in enumerate(models):
                for e,block in blocks.items():
                    block.q=z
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
                    rr=max(input_rows,key=choose);e=rr['edge'];label=tuple(rr[field][0]);block=blocks[e];block.q=z
                    result=block.marked(label,c['time_tolerance'],c['time_splits'])
                    goods.append(dict(grid=j,edge=e,label=label,selection=tag,extrema=result))
                    for o in result:
                        h=float(Q(o['actual_time']));observed[e].add(h);targets[e].add((j,label,h))
            return goods
        started=time.monotonic()
        observations=paid('reference_after_restoring_two_changes_and_free_shared_knot_columns',lambda:read(q,observed)[0])+outside
        reports.append(summary(observations));save('received zero additional shared-node field')
        log('R938_SHARED_INPUT',reports[-1])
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
            weights=c['objectives'][visit%len(c['objectives'])]
            dz,meta=paid('sparse_joint_xyz_minimax_with_one_shared_physical_node',
                          lambda:direction(cuts,slots,q,peaks,c['trust'][visit%len(c['trust'])],weights))
            rec=dict(visit=visit,direction=meta,trials=[]);history.append(rec)
            if dz is None or not np.any(dz):save('no finite descent');continue
            for f in c['fractions']:
                tz=q+f*dz;trials+=1;reason=dict(scale=f);rec['trials'].append(reason)
                try:
                    new=paid('complete_moving_shell_on_all_training_independent_and_exchanged_times',lambda:read(tz,observed)[0])+outside
                    stat=summary(new);v=np.asarray(stat['values'])
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    reason['invalid_candidate']=repr(exc);continue
                reason['physical']=stat
                newval=np.r_[v[:3],1+v[3]]
                if (stat['coincidences'] or np.any(v[:3]>1.012*curr[:3]) or v[3]>.988*curr[3] or
                    v[0]>curr[0]+2.e-6 or (np.array(weights)@((newval-np.r_[curr[:3],1+curr[3]])/peaks))>=-1.e-6):
                    reason['reason']='comparison with both current grids over all saved and new witnessed times';continue
                if np.any(tz[[0,-1]]):raise ValueError('the complete endpoint field moved')
                q=tz;observations=new;reports.append(stat);accepted+=1;reason['retained']=True
                log('R938_MOVED_JUNCTION',dict(visit=visit,physical=stat,shared_node_amplitude=float(np.max(abs(q[::2])))));break
            save('completed shared-node visit')
        ext=paid('final_two_sided_marked_whole_time_spectra',lambda:exchange(q));exchanges.append(dict(final=True,marked=ext))
        observations=paid('final_working_and_independent_grids_at_remaining_new_witnesses',lambda:read(q,observed)[0])+outside
        reports.append(summary(observations));out=save('finished');log('R938_JOINED_RESULT',dict(measured=reports[-1],endpoint=invariant,
            retained=accepted,trials=trials,q=tag_bytes(q),exclusive_ns=out['total_exclusive_ns'],whole_solution=False))
    except BaseException as exc:
        save('failed with the saved physical state: '+repr(exc));raise


if __name__=='__main__':main()
