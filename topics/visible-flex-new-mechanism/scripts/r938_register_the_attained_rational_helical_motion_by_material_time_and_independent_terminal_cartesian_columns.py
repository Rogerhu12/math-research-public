"""Register the complete received rational helical history and move Cartesian fields on its actual worst time edges."""
import argparse
import hashlib
import json
import os
import time
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import numpy as np
from r938_restore_the_fourteen_update_cubic_body_in_an_eight_control_rational_helical_motion import (
    receive_state,receive,digest,CartesianPath,REFERENCE_TIMES,install,Physical,AffineControls,RationalShell,
    EndValues,ValueLayer,MovingEnds,frames,summary,choose)
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import bracket
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import chart
from r938_independent_bounded_rational_cartesian_fields_and_the_three_received_polynomial_tails import QUOTIENT,TAILS,TAIL_TEMPLATE_NS,envelope
from r938_translating_frames_and_two_axis_interpolation_on_the_moving_material_time_edges import select_frame,circle_mode,mix
from r938_raw_rational_helical_controls_on_both_orders_of_every_short_material_segment import ReceivedField,EdgeData
from r938_physical_rows_for_material_time_clocks_and_moving_cartesian_helical_fields import sample,direction
from r938_a_material_dependent_clock_and_the_spatial_two_jets_of_the_complete_rational_history import transverse_error,clock_slope_lower
from r938_exact_gram_curvature_and_ordered_ball_time_polynomials_after_material_clock_registration import (
    scalar_field,data,gram,curvature,ordered)


from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import lookup
from r938_positive_rational_time_controls_and_fourteen_degree_relative_grams_of_the_full_helical_sphere import rational_lookup,W,LIFT
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import interval_time
from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import world


def tag_bytes(value):
    return hashlib.sha256(np.ascontiguousarray(value).view(np.uint8)).hexdigest()


def main():
    parser=argparse.ArgumentParser()
    for k in ('request','parent','endpoint','out'):parser.add_argument(k,type=Path)
    a=parser.parse_args();c=json.loads(a.request.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    donor,native=receive_state(a.parent,c['parent']);latest=donor['material_endpoint_comparisons'][-1]['bounds']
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
    tstart=time.perf_counter_ns()-TAIL_TEMPLATE_NS;io_ns=0;fees={'exact_received_tail_templates':TAIL_TEMPLATE_NS};history=[];observations=[];accept=0;trial_count=0;proof_rows=[];polys=[]
    boosts={};coframes=[];clocks=cart=None;active=[];centers=[];columns=[];reports=[];timing=[];unmoved=[];lower=[];identity_check=[]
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
            physical_clock=donor['physical_clock'],active_edges=active,secondary_rate='1/2+(1+delta/2)*m[edge mod 3]/8',
            shape_clock_layout='all material clock coefficients, exact null-principal-part Cartesian amplitude, secondary rate delta, and three received tail corrections',new_clock_sites=centers,new_clock_radius=c['clock_radius'],
            new_spatial_columns=columns,spatial_weights='seven degree-seven Bernstein numerators; B0 fixed zero, B7 times four terminal only, all over (1+v^2)^2',
            material_clocks=None if clocks is None else clocks.tolist(),real_cartesian_changes=None if cart is None else cart.tolist(),
            clock_sha256=None if clocks is None else tag_bytes(clocks),cartesian_sha256=None if cart is None else tag_bytes(cart),
            translating_frames=boosts,projected_two_axis_coframes=coframes,received_endpoint=latest,attained_endpoints=proof_rows,clock_independent_sampled_lower=lower,
            numerical_restoration_comparison=identity_check,geometric_observation_times=timing,
            unchanged_observations=len(unmoved),current_observations=observations,retained=accept,trials=trial_count,
            history=history,reports=reports,exact_time_markers=polys,cost_ns=costs,total_exclusive_ns=sum(costs.values()),
            complete_continuous_solution=False)
        def write():
            f=a.out/'state.tmp';f.write_text(json.dumps(dataout,allow_nan=False)+'\n');os.replace(f,a.out/'state.json')
        administration(write)
        return dataout
    def log(tag,values):administration(lambda:print(tag,json.dumps(values,allow_nan=False),flush=True))
    try:
        h=len(prior)//2;seed=dict(measured=[prior[:h],prior[h:]])
        centers=paid('carry_attained_peak_and_partner_material_centers',lambda:choose(seed,c['clock_sites']))
        ranked=[len(nodes)-2]
        for key in (lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0],lambda r:-r['minimum'][1]):
            for r in sorted(prior,key=lambda r:-key(r)):
                e,h0=bracket(nodes,r['geometric_time'])
                if e not in ranked and 0.<h0<1.:
                    ranked.append(e);break
        active=sorted(ranked[:c['edge_count']])
        if not active or len(nodes)-2 not in active:raise ValueError('the real terminal edge must be free')
        old_sites=donor['new_centers'];site_xyz=chart(old_sites)[:,0];wanted=chart(centers)[:,0]
        nearest=list(dict.fromkeys(int(np.argmin(np.linalg.norm(site_xyz-p,axis=1))) for p in wanted))
        columns=sorted(set(range(10))|{10+6*i+j for i in nearest[:c['spatial_sites']] for j in range(6)})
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
        circle=[]
        for e in active:
            true_blocks=[entries[e] for _,entries in models]
            V,rec=paid('select_one_translating_frame_on_both_real_material_grids_and_all_requested_times',
                lambda:select_frame(true_blocks,c['transverse_fractions'],c['translation_limit'],c['cone_sites']))
            boosts[str(e)]=rec
            for block in true_blocks:block.boost=V.copy()
            mode,note=paid('project_the_full_two_axis_frame_proposal_to_real_cartesian_time_fields',
                lambda:circle_mode(true_blocks,c['circle_fractions'],c['circle_trust'],c['circle_sites']))
            circle.append(mode);coframes.append(dict(edge=e,grids=note))
        circle=np.stack(circle)
        clocks=np.zeros((len(active),models[0][1][active[0]].b.shape[2]+5))
        cart=np.zeros((len(active),7,len(columns),3))
        slot={e:j for j,e in enumerate(active)}
        timing=sorted(set(float(r['geometric_time']) for r in prior)|set(float(t) for t in c['additional_times'])|set(map(float,nodes)))
        def read_world(cq,zq,derivatives=False):
            rows=[];cuts=[]
            for j,(shell,blocks) in enumerate(models):
                for t in timing:
                    e,h=bracket(nodes,t)
                    if e not in blocks:continue
                    r,z=sample(blocks[e],h,cq[slot[e]],zq[slot[e]],tau,derivatives)
                    rows.append(r);cuts.extend(z)
            return rows,cuts
        def outside():
            return [shell.observe(t,native,False)[0] for shell,blocks in models for t in timing if bracket(nodes,t)[0] not in blocks]
        unmoved=paid('measure_the_fixed_material_labels_on_every_unchanged_time_edge_once',outside)
        initial,_=paid('actual_whole_shell_on_new_active_temporal_edges_with_zero_clock_and_cartesian_updates',lambda:read_world(clocks,cart))
        observations=initial+unmoved
        def calibrate():
            result=[]
            for j,(shell,blocks) in enumerate(models):
                for e,block in blocks.items():
                    for t in (.0,.5,1.):
                        oldtime=float(nodes[e] if t==0 else nodes[e+1] if t==1 else interval_time(nodes[e],nodes[e+1],t))
                        oldrow=shell.observe(oldtime,native,False)[0]
                        old_coeff=lookup(nodes,shell.old,oldtime)
                        rational_coeff=rational_lookup(nodes,native,oldtime)
                        complete_coeff=np.vstack((old_coeff[:-6],rational_coeff))
                        oldM=[np.stack(s.moments(oldtime,shell.mesh.seed,np.zeros(18),complete_coeff),axis=1)
                              for s in shell.mesh.short.tables]
                        field,mm=block.evaluate(t,clocks[slot[e]],np.zeros_like(cart[slot[e],0]))
                        direct=sample(block,t,clocks[slot[e]],cart[slot[e]],tau,False)[0]
                        result.append(dict(grid=j,edge=e,time=t,max_raw_to_received_integral_slot_difference=[
                           np.max(abs(a-b),axis=(0,2)).tolist() for a,b in zip(oldM,mm,strict=True)],
                           gram_difference=direct['operator']-oldrow['operator'],
                           curvature_difference=direct['curvature'][0]-oldrow['curvature'][0],
                           contact_difference=direct['balls'][0]-oldrow['balls'][0]))
            return result
        identity_check=paid('read_both_orders_of_the_actual_integrals_against_the_original_rational_position_at_zero',calibrate)
        def independent():
            return [dict(grid=j,edge=e,sampled=transverse_error(block.grid,c['transverse_fractions'],shell.mesh.W,
                         lambda h:envelope(block.rate,h)[:,0,None]*block.boost))
                    for j,(shell,entries) in enumerate(models) for e,block in entries.items()]
        lower=paid('transverse_gram_lower_at_actual_material_time_sites_before_adding_the_new_cartesian_field',independent)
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
        proof_rows.append(paid('calculate_both_actual_endpoint_bounds_on_the_restored_rational_path',lambda:endpoints_at(cart,observations)))
        reports.append(summary(observations));log('R938_CLOCKED_INPUT',dict(physical=reports[-1],endpoint=proof_rows[-1],edges=active));state('restored')
        start_peak=np.asarray(reports[0]['values']);clock_start=time.monotonic()
        # One genuine shape proposal can remove every spatially varying positive polynomial quotient
        # of the received raw edge. The other denominator has its own positive material clock.
        flat=np.array(clocks,copy=True);flat[:,-3:]=1.
        trial_count+=1
        try:
            flattened,_=paid('try_complete_cancellation_of_the_three_received_time_tails_on_both_shell_grids',
                             lambda:read_world(flat,cart))
            trial=flattened+unmoved;measured=summary(trial);v=np.asarray(measured['values'])
            note=dict(candidate='all three positive polynomial tails removed',physical=measured,retained=False)
            history.append(note)
            targets=np.maximum(1.e-6,[start_peak[0],start_peak[1],start_peak[2],1.+start_peak[3]])
            if (not measured['coincidences'] and np.all(v[:3]<=1.012*start_peak[:3]) and v[3]<=.985*start_peak[3]
                and v[0]<=start_peak[0]+2.e-6 and np.dot([1.,.50,.65,.45],(v-start_peak)/targets)<-1.e-6):
                cert=paid('read_unchanged_endpoints_of_the_all_tail_shape',lambda:endpoints_at(cart,trial))
                note['endpoint']=cert
                if cert['material_proved']:
                    clocks=flat;observations=trial;accept+=1;reports.append(measured);proof_rows.append(cert);note['retained']=True
        except np.linalg.LinAlgError as err:
            history.append(dict(candidate='all three positive polynomial tails removed',singular=True,message=str(err),retained=False))
        state('full tail cancellation trial')
        for visit in range(c['visits']):
            if time.monotonic()-clock_start>=c['search_seconds']:break
            current=np.asarray(reports[-1]['values']);peaks=np.maximum(1.e-6,[current[0],current[1],current[2],1.+current[3]])
            chosen={e:set((.18,.46,.79)) for e in active}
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
                return rr
            cuts=paid('differentiate_the_same_timed_physical_position_both_spectra_principal_curvatures_and_ordered_balls',gradients)
            ds,meta=paid('joint_clock_and_independent_xyz_minimax_with_positive_clocks_and_real_terminal_fields',
                lambda:direction(cuts,clocks,cart,peaks,c['trust'][visit%len(c['trust'])],c['clock_guard'],active))
            ds,choice=paid('mix_the_received_circle_projection_and_current_clock_and_xyz_physical_directions',
                lambda:mix(ds,circle,cuts,clocks,peaks,active,c['clock_guard']))
            rec=dict(visit=visit,directions=len(cuts),solution=meta,mode_weights=choice,trials=[]);history.append(rec)
            if ds is None or (not np.any(ds[0]) and not np.any(ds[1])):state('no available finite direction');continue
            for f in c['fractions']:
                tc=clocks+f*ds[0];tz=cart+f*ds[1];trial_count+=1
                sign=min(clock_slope_lower(q[:-5],[1]*(len(q)-5)) for q in tc)
                note=dict(fraction=f,minimum_clock_slope_lower=str(sign));rec['trials'].append(note)
                if sign<=0 or np.max(abs(tc[:,-4]))>1.:
                    note['failed']='first clock monotonicity or the bounded secondary denominator rate';continue
                changed,_=paid('reread_all_moved_control_times_on_both_material_grids_and_all_short_contacts',lambda:read_world(tc,tz))
                trial=changed+unmoved;measure=summary(trial);v=np.asarray(measure['values']);note['physical']=measure
                if measure['coincidences'] or np.any(v[:3]>1.012*start_peak[:3]) or v[3]>.985*start_peak[3]:
                    note['failed']='the attained initial whole physical envelope';continue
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
        # Read marked time polynomials only on the genuinely changed time edges. For these frozen
        # inputs all additions and material/clock coefficients enter the exact rational companion.
        def exact_array(a):
            return np.vectorize(lambda x: x if isinstance(x,Q) else Q(float(x)),otypes=[object])(a)
        def marked(j,shell,blocks):
            ix={tuple(v):i for i,v in enumerate(shell.mesh.labels)};marks=[]
            for e in active:
                rr=[r for r in observations if r['edge']==e]
                if not rr:continue
                curve=max(rr,key=lambda r:r['curvature'][0]);ball=max(rr,key=lambda r:r['balls'][0])
                if not all(tuple(v) in ix for v in (curve['curvature'][1],ball['balls'][1],ball['balls'][2])):continue
                marks.append((max(curve['curvature'][0],ball['balls'][0]),e,curve,ball))
            if not marks:return dict(grid=j,observed='no common marked partner')
            _,e,curve,ball=max(marks,key=lambda z:z[0]);block=blocks[e];indices={}
            received=world(shell.mesh,nodes,shell.original,e);step=slot[e]
            def point(label):
                key=tuple(label);i=ix[key]
                if key in indices:return indices[key]
                # LIFT itself is rational. The native cubic six-jet table is reported as frozen binary input.
                controls=np.tensordot(LIFT,exact_array(received[:,i]),axes=(1,0))
                controls+=exact_array(shell.B[i])[None]@exact_array(native[7*e:7*e+8])
                nonlinear=exact_array(clocks[step,-3:])
                controls=controls+np.tensordot((TAILS.T*nonlinear)@QUOTIENT,controls,axes=(1,0))
                B=exact_array(block.spatial[i]);shape=np.stack([B@exact_array(z) for z in cart[step]])
                if e!=len(nodes)-2:shape[-1]*=0
                p=np.full((8,6,3),Q(0),dtype=object)
                for i0 in range(1,8):
                    for k in range(i0,8):
                        p[k]+=(4 if i0==7 else 1)*comb(7,i0)*comb(7-i0,k-i0)*(-1)**(k-i0)*shape[i0-1]
                rate=scalar_field(block.b[i],clocks[step,:-5])
                shift=np.asarray(rate,dtype=object)[:,None]*exact_array(block.boost)[None,:]
                p[1]+=shift;p[2]-=shift
                c0=exact_array(block.rate[i]);dc=c0/2;dc[0]-=Q(1,4)
                secondary=c0+Q(float(clocks[step,-4]))*dc
                ret=data(controls,rate,secondary,p,Q(float(clocks[step,-5])),block.den_axis)
                indices[key]=ret;return ret
            location=curve['curvature'][1];sx,sy=ball['balls'][1:3]
            sr=point(location);T=exact_array(shell.mesh.f[ix[tuple(location)],1:3]);G=T@T.T
            result=dict(grid=j,edge=e,curvature_label=location,source=sx,partner=sy,
                     scope="The marked certificates cover all times for the algebraic companion assembled by exact rational lifts, tail cancellation and denominator operations on the listed frozen binary six-jets. The physical grid evaluates the same formulas using rounded floating-point intermediates. These certificates give no outward error bound for floating position and derivative evaluations, short-segment quadrature, or spatial discretization.")
            result['gram']=gram(sr,G,Q(1,1000000),c['signed_depth'])
            result['principal']=curvature(sr,Q(str(tau)),c['signed_depth'])
            result['both_orders']=[ordered(point(a),point(b),Q(str(tau)),c['signed_depth']) for a,b in ((sx,sy),(sy,sx))]
            return result
        for j,(shell,blocks) in enumerate(models):
            polys.append(paid('exact_time_gram_and_real_marked_polynomials_through_degree_272',
                              lambda:marked(j,shell,blocks)))
            state('completed one grid of exact marked time polynomials')
            state('marked whole time and principal directions')
        final=state('finished')
        log('R938_CLOCKED_RESULT',{k:final[k] for k in ('identity','retained','trials','clock_sha256','cartesian_sha256','total_exclusive_ns','complete_continuous_solution')})
    except BaseException as error:
        state('failed after the recorded physical work: '+repr(error));raise


if __name__=='__main__':main()
