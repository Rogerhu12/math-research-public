"""Recover an attained two-clock motion and feed both all-time spectral witnesses to the physical Cartesian solve."""
from r938_attained_rational_time_witnesses_and_the_spatial_derivatives_of_both_gram_extrema import receive_clock,MarkedField,attained_witnesses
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
    EndValues,ValueLayer,MovingEnds,frames,summary)
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import bracket
from r938_independent_bounded_rational_cartesian_fields_and_the_three_received_polynomial_tails import TAIL_TEMPLATE_NS
from r938_raw_rational_helical_controls_on_both_orders_of_every_short_material_segment import ReceivedField,EdgeData
from r938_physical_rows_for_material_time_clocks_and_moving_cartesian_helical_fields import sample,direction
from r938_a_material_dependent_clock_and_the_spatial_two_jets_of_the_complete_rational_history import clock_slope_lower


def tag_bytes(value):
    return hashlib.sha256(np.ascontiguousarray(value).view(np.uint8)).hexdigest()


def main():
    parser=argparse.ArgumentParser()
    for k in ('request','parent','endpoint','two_clock_parent','out'):parser.add_argument(k,type=Path)
    a=parser.parse_args();c=json.loads(a.request.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    donor,native=receive_state(a.parent,c['parent']);latest=donor['material_endpoint_comparisons'][-1]['bounds']
    saved,old_clock,old_shape=receive_clock(a.two_clock_parent,c['clock_parent'])
    if (saved['parent']!=c['parent'] or saved['received_q_sha256']!=digest(native)
        or saved['new_clock_radius']!=c['clock_radius'] or not saved['attained_endpoints'][-1]['material_proved']):raise ValueError('different raw path inside the two-clock parent')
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
    tstart=time.perf_counter_ns()-TAIL_TEMPLATE_NS;io_ns=0;fees={'exact_received_tail_templates':TAIL_TEMPLATE_NS};history=[];observations=[];accept=0;trial_count=0;proof_rows=[]
    boosts={};clocks=cart=None;active=[];centers=[];columns=[];reports=[];timing=[];unmoved=[];exchanges=[];targets=[];extras={}
    def administration(fn):
        nonlocal io_ns
        start=time.perf_counter_ns()
        try:return fn()
        finally:io_ns+=time.perf_counter_ns()-start
    def paid(name,fn):
        start=time.perf_counter_ns()
        try:return fn()
        finally:fees[name]=fees.get(name,0)+time.perf_counter_ns()-start
    def state(status):
        costs=dict(fees);costs['remaining_numeric_control']=max(0,time.perf_counter_ns()-tstart-io_ns-sum(costs.values()))
        dataout=dict(identity=c['identity'],status=status,parent=c['parent'],parent_input=c['parent_input'],fixed_initial=donor['initial_field'],
            received_q_sha256=digest(native),received_complete_trajectory=donor['identity'],nodes=nodes.tolist(),
            physical_clock=donor['physical_clock'],active_edges=active,two_clock_parent=c['clock_parent'],
            exact_time_exchange=exchanges,strict_time_scope='marked rational companion on frozen material data; physical rows and costs are reported separately',secondary_rate='1/2+(1+delta/2)*m[edge mod 3]/8',
            shape_clock_layout='all material clock coefficients, exact null-principal-part Cartesian amplitude, secondary rate delta, and three received tail corrections',new_clock_sites=centers,new_clock_radius=c['clock_radius'],
            new_spatial_columns=columns,spatial_weights='seven degree-seven Bernstein numerators; B0 fixed zero, B7 times four terminal only, all over (1+v^2)^2',
            material_clocks=None if clocks is None else clocks.tolist(),real_cartesian_changes=None if cart is None else cart.tolist(),
            clock_sha256=None if clocks is None else tag_bytes(clocks),cartesian_sha256=None if cart is None else tag_bytes(cart),
            translating_frames=boosts,received_endpoint=latest,attained_endpoints=proof_rows,
            geometric_observation_times=timing,
            unchanged_observations=len(unmoved),current_observations=observations,retained=accept,trials=trial_count,
            history=history,reports=reports,cost_ns=costs,total_exclusive_ns=sum(costs.values()),
            complete_continuous_solution=False)
        def write():
            f=a.out/'state.tmp';f.write_text(json.dumps(dataout,allow_nan=False)+'\n');os.replace(f,a.out/'state.json')
        administration(write)
        return dataout
    def log(tag,values):administration(lambda:print(tag,json.dumps(values,allow_nan=False),flush=True))
    try:
        centers=saved['new_clock_sites'];columns=saved['new_spatial_columns'];old_sites=donor['new_centers']
        active=list(saved['active_edges']);prior=saved['current_observations']
        for r in sorted(prior,key=lambda z:-z['operator']):
            edge=int(bracket(nodes,r['geometric_time'])[0])
            if edge not in active:
                active.append(edge);break
        active=sorted(active);extras={e:set() for e in active}
        hot=set(map(tuple,centers))|set(map(tuple,latest['material_pair']))
        for k in ('original','received_adjacent','received_affine','received_final','new'):hot.update(map(tuple,donor[k+'_centers']))
        for r in prior:hot.update(tuple(v) for v in (r['gram_peak'][0],r['minimum'][0],r['curvature'][1],*r['balls'][1:3],r['component'][0]))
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
                blocks={e:EdgeData(world,e,centers,c['clock_radius'],columns) for e in active}
                matches.append((shell,blocks))
            return matches
        models=paid('rebuild_the_actual_rational_positions_at_all_mesh_and_raw_short_segment_points',setup)
        slot={e:j for j,e in enumerate(active)}
        clocks=np.zeros((len(active),old_clock.shape[1]));cart=np.zeros((len(active),*old_shape.shape[1:]))
        for e,rec in saved['translating_frames'].items():
            for _,blocks in models:blocks[int(e)].boost=np.asarray(rec['moving_frame'])
            boosts[e]=rec
        for e in active:
            if str(e) not in boosts:boosts[str(e)]=dict(moving_frame=[0.,0.,0.],scope='newly free physical time edge')
        for k,e in enumerate(saved['active_edges']):clocks[slot[e]]=old_clock[k];cart[slot[e]]=old_shape[k]
        if cart.shape[2]!=len(columns) or clocks.shape[1]!=models[0][1][active[0]].b.shape[2]+5:
            raise ValueError('the unchanged real spatial and clock dictionaries differ')
        timing=sorted(set(saved['geometric_observation_times'])|set(float(t) for t in c['additional_times'])|set(map(float,nodes)))
        observed_fractions={e:set() for e in active}
        for t in timing:
            e,h=bracket(nodes,t)
            if e in observed_fractions:observed_fractions[e].add(float(h))
        makers=[{e:MarkedField(shell,e,b,native) for e,b in blocks.items()} for shell,blocks in models]
        def read_world(cq,zq,derivatives=False):
            rows=[];cuts=[]
            for j,(shell,blocks) in enumerate(models):
                for e,block in blocks.items():
                    for h in sorted(observed_fractions[e]|extras[e]):
                        r,z=sample(block,h,cq[slot[e]],zq[slot[e]],tau,derivatives)
                        rows.append(dict(r,grid=j));cuts.extend(z)
            return rows,cuts
        def outside():
            return [shell.observe(t,native,False)[0] for shell,blocks in models for t in timing if bracket(nodes,t)[0] not in blocks]
        unmoved=paid('measure_the_fixed_material_labels_on_every_unchanged_time_edge_once',outside)
        initial,_=paid('actual_whole_shell_on_the_saved_clock_and_cartesian_updates_with_the_newly_free_time_edge',lambda:read_world(clocks,cart))
        observations=initial+unmoved
        def make_proof():
            shell=models[0][0];parameters=dict(donor,jet_support_radius=donor['original_radius'])
            terminal=np.concatenate((old[-1,:-6],np.zeros((7,3)),old[-1,-6:]))
            base=EndValues(shell.mesh,parameters,endpoint,terminal,frames(donor['original_centers']),
                          frames(donor['received_adjacent_centers']),donor['received_adjacent_radius'])
            received=ValueLayer(base,adj[-1],donor['received_affine_centers'],donor['received_affine_radius'])
            end=ValueLayer(received,affine[-1],donor['received_final_centers'],donor['received_final_radius'])
            return MovingEnds(end,last[-1],frames(old_sites),donor['new_radius'],bound)
        proof=paid('assemble_the_same_complete_cubic_and_rational_terminal_position',make_proof)
        def osc(d):
            return (proof.d0*sum(abs(a) for a in d[:3].flat)+(proof.d0+proof.d1)*sum(abs(a) for a in d[3:6].flat)
                    +2*sum(abs(a) for a in d[7:].flat))
        def endpoints_at(z,rows):
            desired=np.full(native[-1].shape,Q(0),dtype=object)
            desired[columns]=np.vectorize(lambda a:Q(float(a)),otypes=[object])(z[slot[len(nodes)-2],-1])
            base=np.vectorize(lambda a:Q(float(a)),otypes=[object])(native[-1]);mathematical=base+desired
            received=mathematical.astype(float);err=osc(mathematical-np.vectorize(lambda a:Q(float(a)),otypes=[object])(received))
            pairs={tuple(map(tuple,latest['material_pair']))}
            for r in rows:
                if r['geometric_time']==1.:
                    for key in ('chord_record','shortening_record'):pairs.add(tuple(map(tuple,r[key]['labels'])))
            test=proof.certificate(received,sorted(pairs));drift=osc(desired)
            lower0=Q(test['registered_material_lower'])-err/2;lower1=Q(latest['registered_material_lower'])-drift/2
            true=max(lower0,lower1);image=max(Q(0),Q(test['image_lower'])-err,Q(latest['image_lower'])-drift)
            return dict(initial_D=str(proof.d0),terminal_D_upper=str(Q(test['terminal_diameter_upper'])+err),
                 material_lower=str(true),material_proved=10*true>=3*proof.d0,material_pair=latest['material_pair'] if lower1>lower0 else test['material_pair'],
                 image_lower=str(image),image_proved=image>0,coefficient_rounding_oscillation=str(err),endpoint_added_oscillation=str(drift))
        proof_rows.append(paid('calculate_both_actual_endpoint_bounds_on_the_restored_two_clock_position',lambda:endpoints_at(cart,observations)))
        reports.append(summary(observations));log('R938_CLOCKED_INPUT',dict(physical=reports[-1],endpoint=proof_rows[-1],edges=active));state('restored')
        clock_start=time.monotonic()
        # Reuse the saved directions and field. New attained interior times become coupled real spatial rows.
        for visit in range(c['visits']):
            if time.monotonic()-clock_start>=c['search_seconds']:break
            if visit%c['exchange_period']==0:
                picked,when,where=paid('both_outward_time_extrema_and_attained_dyadic_times_of_the_actual_current_controls',
                        lambda:attained_witnesses(observations,makers,slot,clocks,cart,c['time_tolerance'],c['time_splits'],c['labels_per_side']))
                prior_extras=sum(map(len,extras.values()))
                for e in active:extras[e].update(when[e])
                targets=sorted(set(targets)|set(where))
                fresh=sum(map(len,extras.values()))-prior_extras
                exchanges.append(dict(visit=visit,marked=picked,independent_labels=len(targets),added_real_times=fresh,
                    all_times_by_edge={str(e):sorted(s) for e,s in extras.items()}))
                if fresh:
                    same,_=paid('baseline_on_the_enlarged_actual_grids_at_each_new_exactly_attained_local_time',lambda:read_world(clocks,cart))
                    observations=same+unmoved
                    reports.append(summary(observations))
                state('exchanged the marked times into the whole-shell shape observations')
            current=np.asarray(reports[-1]['values']);peaks=np.maximum(1.e-6,[current[0],current[1],current[2],1.+current[3]])
            chosen={e:set((.18,.46,.79))|extras[e] for e in active}
            for fn in (lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0],lambda r:-r['minimum'][1]):
                for e in active:
                    local=[r for r in observations if r['edge']==e]
                    chosen[e].update(float(r['fraction']) for r in sorted(local,key=fn,reverse=True)[:4])
            chosen[len(nodes)-2].add(1.)
            def gradients():
                rr=[]
                for shell,blocks in models:
                    for e in active:
                        j=slot[e]
                        for h in sorted(chosen[e]):
                            _,v=sample(blocks[e],h,clocks[j],cart[j],tau,True)
                            rr.extend(v)
                for j,e,label,h in targets:
                    rr.extend(makers[j][e].physical_rows(label,h,clocks[slot[e]],cart[slot[e]]))
                return rr
            cuts=paid('differentiate_the_same_timed_physical_position_both_spectra_principal_curvatures_and_ordered_balls',gradients)
            # The primary epigraph bounds both sides of the true operator norm. Keep the
            # separate lower-spectrum rows too, so a favorable upper value cannot hide rank loss.
            cuts=cuts+[(0,value,edge,crow,zrow) for kind,value,edge,crow,zrow in cuts if kind==3]
            ds,meta=paid('joint_clock_and_independent_xyz_minimax_with_positive_clocks_and_real_terminal_fields',
                lambda:direction(cuts,clocks,cart,peaks,c['trust'][visit%len(c['trust'])],c['clock_guard'],active))
            rec=dict(visit=visit,whole_and_marked_rows=len(cuts),attained_time_label_rows=2*len(targets),solution=meta,trials=[]);history.append(rec)
            if ds is None or (not np.any(ds[0]) and not np.any(ds[1])):state('no available finite direction');continue
            for f in c['fractions']:
                tc=clocks+f*ds[0];tz=cart+f*ds[1];trial_count+=1
                sign=min(clock_slope_lower(q[:-5],[1]*(len(q)-5)) for q in tc)
                note=dict(fraction=f,minimum_clock_slope_lower=str(sign));rec['trials'].append(note)
                if sign<=0 or np.max(abs(tc[:,-4]))>1.:
                    note['failed']='first clock monotonicity or the bounded secondary denominator rate';continue
                changed,_=paid('reread_all_moved_control_times_on_both_material_grids_and_all_short_contacts',lambda:read_world(tc,tz))
                trial=changed+unmoved;measure=summary(trial);v=np.asarray(measure['values']);note['physical']=measure
                if measure['coincidences'] or np.any(v[:3]>1.012*current[:3]) or v[3]>.988*current[3]:
                    note['failed']='the physical parent on the same enlarged material and time grids';continue
                score=np.array([v[0],v[1],v[2],1.+v[3]])/peaks
                previous=np.array([current[0],current[1],current[2],1.+current[3]])/peaks
                if v[0]>current[0]+2.e-6 or np.dot([1.,.50,.65,.45],score-previous)>=-1.e-6:
                    note['failed']='fixed material worst Gram and full physical improvement';continue
                bound_new=paid('recompute_true_endpoint_chords_and_complete_diameter_and_image_motion',lambda:endpoints_at(tz,trial))
                note['endpoint']=bound_new
                if not bound_new['material_proved']:
                    note['failed']='complete initial diameter and labelled endpoint amplitude';continue
                clocks=tc;cart=tz;observations=trial;accept+=1;proof_rows.append(bound_new);reports.append(measure)
                note['retained']=True
                log('R938_CLOCKED_RETAINED',dict(visit=visit,physical=measure,endpoint=bound_new));break
            state('completed physical visit')
        final_exchange,_,_=paid('both_complete_time_gram_extrema_after_the_last_actual_spatial_step',
            lambda:attained_witnesses(observations,makers,slot,clocks,cart,c['time_tolerance'],c['time_splits'],c['labels_per_side']))
        exchanges.append(dict(final=True,marked=final_exchange))
        final=state('finished')
        log('R938_CLOCKED_RESULT',{k:final[k] for k in ('identity','retained','trials','clock_sha256','cartesian_sha256','total_exclusive_ns','complete_continuous_solution')})
    except BaseException as error:
        state('failed after the recorded physical work: '+repr(error));raise


if __name__=='__main__':main()
