"""Fit independently moving cubic controls against a full time Gram enclosure on the real six-update return."""
import argparse
from fractions import Fraction
import json
import os
from pathlib import Path
import time
import numpy as np
from r938_fit_the_77_change_helical_return_on_its_original_metric_at_multiple_real_times import receive,digest,marks
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import CartesianPath,REFERENCE_TIMES
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import install
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import frames
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import EndValues,Cover
from r938_real_cubic_helical_position_corrections_on_the_material_and_on_short_integral_paths import (
    Physical,choose,observation_times,signed_chords,summary)
from r938_simultaneous_upper_and_lower_gram_supports_for_four_cubic_cartesian_controls import ArcGram,gradient_step


def main():
    p=argparse.ArgumentParser()
    for x in ('request','parent','endpoint','out'):p.add_argument(x,type=Path)
    a=p.parse_args();c=json.loads(a.request.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    donor,old=receive(a.parent,c['parent'],'controls')
    anchor,endpoints=receive(a.endpoint,c['nonlinear_endpoint_parent'],'node_coefficients')
    nodes=np.asarray(donor['time_nodes']);tau=c['radius']
    if (donor['parent']!=c['prior_77'] or donor['nonlinear_endpoint_parent']!=c['nonlinear_endpoint_parent']
            or donor['cursor']!=c['parent']['cursor'] or donor['trials']!=c['parent']['trials']
            or donor['physical_clock']['physical_knots']!=donor['time_nodes'] or donor['radius']!=tau
            or np.any(old[0]) or np.any(old[:,-6:]) or old.shape[0]!=3*len(nodes)-2
            or tuple(anchor['time_nodes'])!=REFERENCE_TIMES):
        raise ValueError('parent clock, complete material field or scientific account does not match the actual return')
    numerical=time.perf_counter_ns();admin=0;fees={};stack=[];history=[];reports=[];ends=[];exact=[];rows=[];hulls=[]
    q=None;centers=[];nc=0;trials=accepted=0
    def io(fn):
        nonlocal admin
        t=time.perf_counter_ns()
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-t;admin+=dt
            if stack:stack[-1]+=dt
    def pay(k,fn):
        t=time.perf_counter_ns();stack.append(0)
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-t;fees[k]=fees.get(k,0)+dt-stack.pop()
            if stack:stack[-1]+=dt
    def save(status):
        fee=dict(fees);fee['remaining_numerical_control']=max(0,time.perf_counter_ns()-numerical-admin-sum(fee.values()))
        def write():
            state=dict(identity=c['identity'],status=status,parent=c['parent'],nonlinear_endpoint_parent=c['nonlinear_endpoint_parent'],
                initial_field=donor['initial_field'],registered_pose=donor['registered_pose'],phase_seed=donor['phase_seed'],
                angle_phases=donor['angle_phases'],original_centers=donor['localized_cartesian_jet_centers'],original_radius=donor['jet_support_radius'],
                nodes=nodes.tolist(),physical_clock=donor['physical_clock'],original_controls=old.tolist(),original_sha256=digest(old),
                new_centers=centers,new_radius=c['new_radius'],new_controls=None if q is None else q.tolist(),
                new_sha256=None if q is None else digest(q),current_observations=rows,whole_time_gram=hulls,
                reports=reports,history=history,material_endpoint_comparisons=ends,
                exact_binary_marked_curvature_and_spheres=exact,radius=tau,working_retained=accepted,trials=trials,cursor=len(history),
                total_exclusive_ns=sum(fee.values()),cost_ns=fee,continuous_solution=False)
            f=a.out/'state.tmp';f.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(f,a.out/'state.json')
            return state
        return io(write)
    try:
        centers=pay('choose_physical_supports_from_true_metric_curvature_contact_and_collapse_extrema',lambda:choose(donor,c['fresh_centers']))
        old_centers=donor['localized_cartesian_jet_centers'];end=endpoints[len(REFERENCE_TIMES)-1]
        pose=donor['registered_pose'];hot=set(map(tuple,old_centers))|set(centers)
        for row in sum(donor['measured'],[]):
            hot.update(tuple(v) for v in (row['gram_peak'][0],row['minimum'][0],row['component'][0],row['curvature'][1],*row['balls'][1:3]))
        def setup():
            shells=[]
            for i,n in enumerate(c['grids']):
                m=CartesianPath(n,'helix',hot,independent=bool(i))
                m.receive_endpoint(end,tuple(donor['phase_seed']),tuple(donor['angle_phases']),tau)
                m.set_path(end,np.asarray(pose['rotation']),np.asarray(pose['translation']),nodes)
                install(m,old_centers,donor['jet_support_radius'])
                if old.shape[1]!=m.nvar:raise ValueError('wrong received cubic spatial width')
                shells.append(Physical(m,nodes,old,centers,c['new_radius'],tau))
            return shells
        shells=pay('restore_received_shells_and_both_integral_rules_on_all_new_spatial_columns',setup)
        nc=shells[0].B.shape[2];q=np.zeros((len(old),nc,3))
        gram=pay('construct_whitened_physical_control_matrices_for_every_time_edge_and_material_point',
            lambda:[ArcGram(s.mesh,nodes,s.original,s.B,c['depth']) for s in shells])
        times=observation_times(nodes,donor)
        def observed(x,at,diff=False):
            values=[];grad=[]
            for s in shells:
                for t in at:
                    r,g=s.observe(t,x,diff);values.append(r);grad.extend(g)
            return values,grad
        def record(tag):
            reports.append(dict(stage=tag,working_retained=accepted,sampled=summary(rows),
                whole_box=[{k:v for k,v in z.items()} for z in hulls],upper_time_error=max(z['error'] for z in hulls)))
            io(lambda:print('R938_CUBIC_CONE_CHECK',json.dumps(reports[-1]),flush=True))
            save(tag)
        rows,_=pay('two_complete_grids_all_received_and_distinct_interior_times',lambda:observed(q,times))
        hulls=[a0.read(q,q,False)[0] for a0 in gram]
        record('original six-update state, expanded by zero spatial columns')
        # The nonlinear endpoint constructor has seven affine pose slots in another family.
        # This original cubic family has none, so the actual seven coefficients there are exactly zero.
        terminal=np.concatenate((old[-1,:-6],np.zeros((7,3)),old[-1,-6:]))
        model=pay('restore_finite_spine_quadrature_given_fourier_and_gaussian_spatial_fields_for_both_true_endpoints',
            lambda:EndValues(shells[0].mesh,donor,end,terminal,frames(old_centers),frames(centers),c['new_radius']))
        cover=pay('cover_complete_initial_and_terminal_tube_with_both_caps_and_all_spatial_controls',
                  lambda:Cover(model,c['box_grids']))
        labels=signed_chords(rows)
        def certified(x,rs):
            return pay('outward_complete_diameters_and_labelled_chords_for_this_exact_terminal_position',
                       lambda:cover.endpoint(x[-1],labels|signed_chords(rs)))
        ends.append(dict(tag='received six',bounds=certified(q,rows)))
        save('received two endpoint enclosures')
        clock=time.monotonic()
        for visit in range(c['visits']):
            if time.monotonic()-clock>c['search_seconds']:break
            b0=summary(rows);z=np.zeros_like(q)
            base_score=max(v['error'] for v in hulls)
            base_upper=max(v['actual_upper'] for v in hulls)-1.
            base_lower=min(v['actual_lower'] for v in hulls)
            peaks=np.maximum(1.e-6,[base_upper,b0['values'][1],b0['values'][2],1.-base_lower])
            active={0.,1.,*b0['geometric_times']}
            for key in (lambda r:r['curvature'][0],lambda r:r['balls'][0]):
                active.update(r['geometric_time'] for r in sorted(rows,key=key,reverse=True)[:6])
            _,physical=pay('differentiate_both_signed_curvatures_and_integrated_or_direct_ordered_contacts',
                           lambda:observed(q,sorted(active),True))
            record0=dict(visit=visit,geometric_times=sorted(active),cuts=[],trials=[]);history.append(record0)
            def separate(d):
                bounds=[];planes=[]
                for ar in gram:
                    checks,all_rows=ar.read(q,d,True);bounds.append(checks)
                    # Take the largest coefficient violations on each edge, and also the global maximum.
                    groups={}
                    for value,e,sign,J in all_rows:
                        bucket=groups.setdefault((e,sign),[])
                        if len(bucket)<c['per_edge']:bucket.append((value,e,sign,J,d[3*e:3*e+4].copy()))
                    for group in groups.values():planes.extend(group)
                return bounds,planes
            b,planes=pay('both_curved_quadratic_supports_on_every_material_and_entire_time_cell',lambda:separate(z))
            d=z.copy()
            for k in range(c['separations']):
                value,meta=pay('solve_the_joint_cubic_control_supporting_planes_with_independent_end_and_interior_controls',
                    lambda:gradient_step(q,planes,physical,peaks,d,c['trust'][visit%len(c['trust'])],1.06))
                record0['cuts'].append(meta)
                if value is None:break
                d=value
                b,added=pay('evaluate_real_finite_step_quadratic_supports_and_add_active_eigenvector_planes',lambda:separate(d))
                meta['full_curve_majorant']=[v['error'] for v in b]
                planes.extend(added)
                if max(x['error'] for x in b)<=base_score+1.e-7:break
            if not np.any(d):
                save('no nonzero direction');continue
            for f in c['fractions']:
                change=f*d;trial=q+change;trials+=1
                if np.any(trial[0]):raise ArithmeticError('the initial metric moved')
                limits=pay('compare_actual_quadratic_gram_bounds_on_both_complete_finite_grids_for_this_finite_step',
                           lambda:[ar.read(q,change,False)[0] for ar in gram])
                actual=max(max(v['actual_upper']-1.,1.-v['actual_lower']) for v in limits)
                cone=max(v['error'] for v in limits)
                line=dict(fraction=f,predicted_enclosure_error=cone,measured_bernstein_error=actual)
                record0['trials'].append(line)
                if cone>base_score+2.e-6 or min(v['lower'] for v in limits)<base_lower-1.e-4:
                    line['reason']='whole time quadratic support';continue
                trialrows,_=pay('complete_trial_positions_both_spectra_two_signed_curvatures_and_all_ordered_balls',
                                lambda:observed(trial,times))
                obs=summary(trialrows);line['peaks']=obs
                new=np.array([max(v['actual_upper'] for v in limits)-1.,obs['values'][1],obs['values'][2],1.-min(v['actual_lower'] for v in limits)])
                objective=np.array([1.,.42,.52,.38]);present=sum(objective*new/peaks)
                reference=sum(objective*np.array([base_upper,b0['values'][1],b0['values'][2],1.-base_lower])/peaks)
                if (obs['coincidences'] or obs['values'][0]>b0['values'][0]+2.e-6 or
                        np.any(new[1:3]>1.025*peaks[1:3]) or present>=reference-1.e-6):
                    line['reason']='actual space-time extrema';continue
                result=certified(trial,trialrows);line['endpoints']=result
                oldproof=ends[-1]['bounds']
                # Preserve every already-established endpoint condition. Unresolved
                # bounds are reported separately from a successful working update.
                if any(oldproof[k] and not result[k] for k in ('radius_094_suffices','material_proved','image_proved')):
                    line['reason']='lost an established whole endpoint bound';continue
                if min(r['registered_trial_lower_millionths'] for r in trialrows if r['geometric_time']==1.)<c['minimum_binary_material']:
                    line['reason']='terminal finite material trial';continue
                q=trial;rows=trialrows;accepted+=1
                hulls=[dict(v,finite_step_inner_lower=v['lower'],finite_step_inner_upper=v['upper'],
                    lower=v['actual_lower'],upper=v['actual_upper'],error=max(v['actual_upper']-1.,1.-v['actual_lower'])) for v in limits]
                ends.append(dict(tag='update '+str(accepted),bounds=result));line['kept']=True;record('retained');break
            save('visit complete')
        for sh in shells:
            base=sh.original.copy();base[:,sh.old_n:sh.old_n+nc]=q
            # Select marks only from this actual net, including its specific nearest partners.
            rr,_=pay('final_material_net_actual_samples_for_exact_mark_selection',
                     lambda:[list(v) for v in zip(*(sh.observe(t,q) for t in times),strict=True)])
            val=pay('exact_binary_time_and_projective_direction_polynomials_for_marked_curvature_and_ordered_balls',
                    lambda:marks(sh.mesh,nodes,base,rr,Fraction(str(tau)),c['signed_depth']))
            exact.append(val);save('exact marked time cells')
        final=save('finished')
        io(lambda:print('R938_CUBIC_CONE_FINAL',json.dumps({k:final[k] for k in ('identity','new_sha256','cursor','trials',
            'working_retained','total_exclusive_ns','continuous_solution')}),flush=True))
    except BaseException as exc:
        save('error with original inputs and every retained shape: '+repr(exc));raise

if __name__=='__main__':main()
