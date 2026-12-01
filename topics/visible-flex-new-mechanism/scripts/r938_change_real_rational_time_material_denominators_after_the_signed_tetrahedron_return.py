"""Change the actual returned cubic shell by positive rational time poles varying over material."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
import os
from pathlib import Path
from time import monotonic,perf_counter_ns

import numpy as np

from r938_fit_both_metric_and_unlabelled_image_after_eighteen_rejected_cubic_area_steps import receive_state
from r938_fit_the_77_change_helical_return_on_its_original_metric_at_multiple_real_times import receive,digest
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import CartesianPath,REFERENCE_TIMES
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import install
from r938_real_cubic_helical_position_corrections_on_the_material_and_on_short_integral_paths import Physical,summary
from r938_complete_endpoint_matrix_differentials_for_the_cubic_helical_coordinate_fields import AffineControls
from r938_two_true_curvature_integrals_and_their_cartesian_differentials_on_the_helical_cubed_sphere import EndCurvature,quadrature
from r938_an_entire_time_chord_axis_area_field_and_its_native_cubic_helical_motion import AllTimeArea
from r938_two_measured_grid_spectra_and_strict_implicit_endpoints_after_the_906_facet_return import new_envelopes
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import frames
from r938_real_material_time_poles_on_the_entire_previous_cubic_sphere import RealPosition,FiniteTimeCover,change,endpoint_drift


def design(rows,maximum):
    # A clock and site are chosen together from actual limits of the received
    # position. The two ordered ends of a reported contact remain eligible.
    rules=[(lambda row:row['operator'],lambda row:[row['gram_peak'][0]]),
           (lambda row:row['curvature'][0],lambda row:[row['curvature'][1]]),
           (lambda row:row['balls'][0],lambda row:row['balls'][1:3]),
           (lambda row:-row['minimum'][1],lambda row:[row['minimum'][0]])]
    ranked=[sorted((r for r in rows if r['geometric_time']>0.),key=f,reverse=True) for f,_ in rules]
    sites=[]
    for rank in range(len(ranked[0])):
        for j,(_,labels) in enumerate(rules):
            row=ranked[j][rank]
            for label in labels(row):
                t=row['geometric_time']
                if any(z['label']==label and abs(z['time']-t)<.075 for z in sites):continue
                sites.append(dict(label=label,time=t,width=(.105,.19,.145)[len(sites)%3]))
                if len(sites)==maximum:return sites
    if not sites:raise ValueError('no material points at positive time')
    return sites


def peaks(rows):
    v=summary(rows)['values']
    return np.asarray([v[0],v[1],v[2],1.+v[3]])


def exact_receipt(bounds,sites,A):
    movement=endpoint_drift(sites,A);D=Q(bounds['initial_diameter_upper'])
    mat=max(Q(0),Q(bounds['registered_material_lower'])-movement)
    image=max(Q(0),Q(bounds['image_lower'])-movement)
    return dict(initial_diameter_upper=str(D),terminal_position_error_upper=str(movement),
        registered_material_lower=str(mat),image_lower=str(image),material_proved=mat>3*D/10,
        image_proved=image>0,radius_097_suffices=bounds['radius_097_suffices'],
        source='received actual material and unregistered image inequalities minus the new entire terminal field bound')


def main():
    parser=argparse.ArgumentParser()
    for name in ('request','signed','endpoint','out'):parser.add_argument(name,type=Path)
    args=parser.parse_args();cfg=json.loads(args.request.read_bytes());args.out.mkdir(parents=True,exist_ok=True)
    state,q=receive_state(args.signed,cfg['signed']);pin=cfg['signed']
    prior=cfg['lineage'];bound=state['material_endpoint_comparisons'][-1]['bounds']
    expected=[('original_controls','original_sha256',prior['prior_six']['q']),
              ('received_changes','received_change_sha256',prior['prior_24']['q']),
              ('received_affine','received_affine_sha256',prior['prior_19']['q']),
              ('received_final_layer','received_final_sha256',prior['prior_14']['q']),
              ('received_outer_layer','received_outer_sha256',prior['parent']['q'])]
    arrays={}
    for name,stamp,h in expected:
        v=np.asarray(state[name])
        if digest(v)!=state[stamp] or digest(v)!=h or np.any(v[0]):raise ValueError('different received spatial layer '+name)
        arrays[name]=v
    if (state['status']!='finished' or state['received_five']!=prior['five'] or state['previous_five_end']!=prior['five_applied_end']
        or state['received_nine']!=prior['nine'] or state['received_zero_update_solver']!=prior['unchanged']
        or state['received_three']!=prior['faceted'] or state['received_twenty_three']!=prior['achieved']
        or state['parent']!=prior['parent'] or state['nonlinear_endpoint_parent']!=prior['nonlinear_endpoint_parent']
        or state['endpoint_area_corrected_sha256']!=cfg['outer'] or digest(np.asarray(state['endpoint_area_corrected_controls']))!=cfg['outer']
        or not state['current_facet_chain'] or state['current_terminal_polytope']['coefficient_sha256']!=digest(q)
        or state['area_gain']!=cfg['gain'] or state['radius']!=.097 or np.any(q[0])
        or not all(bound[k] for k in ('material_proved','image_proved','radius_097_suffices'))):
        raise ValueError('different actual signed-graph history, corrected endpoint, or physical guards')
    ledger=[[dict(fraction=z['fraction'],kept=z.get('kept',False),reason=z.get('reason')) for z in row['trials']] for row in state['history']]
    if sum(map(len,ledger))!=pin['trials'] or sum(z['kept'] for row in ledger for z in row)!=pin['accepted']:
        raise ValueError('incomplete received state ledger')
    anchor,base_end=receive(args.endpoint,prior['nonlinear_endpoint_parent'],'node_coefficients')
    if tuple(anchor['time_nodes'])!=REFERENCE_TIMES:raise ValueError('different nonlinear base endpoint clock')
    end=base_end[len(REFERENCE_TIMES)-1];nodes=np.asarray(state['nodes'])
    if list(nodes)!=state['physical_clock']['physical_knots']:raise ValueError('different common physical clock')
    history=[];fees={};admin=0;start=perf_counter_ns();stack=[]
    seen=state['current_observations'];sites=design(seen,cfg['max_poles'])
    times=sorted({*(r['geometric_time'] for r in seen),*cfg['extra_times'],0.,1.})
    hot=set()
    for k in ('original_centers','received_adjacent_centers','received_affine_centers','received_final_centers',
              'received_outer_centers','new_centers','unregistered_landmarks','axis_labels'):
        hot.update(map(tuple,state[k]))
    hot.update(map(tuple,bound['material_pair']))
    hot.update(map(tuple,state['current_facet_chain']['labels']))
    hot.update(map(tuple,state['terminal_depth_material_fan']['partner_labels']))
    for r in seen:hot.update(map(tuple,[r['gram_peak'][0],r['minimum'][0],r['component'][0],r['curvature'][1],*r['balls'][1:3]]))
    A=np.zeros((len(sites),6,3));st=dict(identity=cfg['identity'],received=pin,received_q=pin['q'],received_outer=cfg['outer'],
        received_gain=cfg['gain'],received_scientific_ns=pin['exclusive_ns'],received_trial_outcomes=ledger,
        reference=state['initial_field'],physical_clock=state['physical_clock'],sites=sites,radius=cfg['width'],
        old_terminal_proof=bound,history=history,retained=0,trials=0,solution=False)
    def pay(name,fn):
        begin=perf_counter_ns();stack.append(0)
        try:return fn()
        finally:
            dt=perf_counter_ns()-begin;fees[name]=fees.get(name,0)+dt-stack.pop()
            if stack:stack[-1]+=dt
    def persist(status):
        nonlocal admin
        now=perf_counter_ns()
        f=dict(fees);f['other_scientific_control']=max(0,now-start-admin-sum(fees.values()))
        st.update(status=status,new_amplitudes=A.tolist(),new_sha256=digest(A),exclusive_scientific_ns=sum(f.values()),cost_ns=f)
        try:
            tmp=args.out/'state.tmp';tmp.write_text(json.dumps(st,allow_nan=False)+'\n');os.replace(tmp,args.out/'state.json')
        finally:admin+=perf_counter_ns()-now
    def setup():
        obs=[];measures=[]
        for j,(n,cubature) in enumerate(zip(cfg['grids'],cfg['cubatures'],strict=True)):
            quad=quadrature(cubature);m=CartesianPath(n,'helix',hot|set(quad[0]),independent=bool(j))
            m.receive_endpoint(end,tuple(state['phase_seed']),tuple(state['angle_phases']),state['radius'])
            pose=state['registered_pose'];m.set_path(end,np.asarray(pose['rotation']),np.asarray(pose['translation']),nodes)
            install(m,state['original_centers'],state['original_radius'])
            sh=Physical(m,nodes,arrays['original_controls'],state['received_adjacent_centers'],state['received_adjacent_radius'],state['radius'])
            for key,where in (('received_changes','received_affine'),('received_affine','received_final'),
                              ('received_final_layer','received_outer'),('received_outer_layer','new')):
                sh=AffineControls(sh,arrays[key],state[where+'_centers'],state[where+'_radius'],state['radius'])
            if sh.B.shape[2]!=q.shape[1]:raise ValueError('received outer cubic coordinates do not match the restored basis')
            obs.append(sh);measures.append(EndCurvature(sh,quad,len(nodes)-1,state['radius'],1.e-6))
        return obs,measures
    try:
        shells,measure=pay('restore_the_signed_tetrahedron_return_in_two_full_material_observers',setup)
        op=pay('restore_the_same_whole_time_area_rule_and_true_chord',lambda:AllTimeArea(shells[0],measure[0],q,state['axis_labels'],cfg['gain']))
        readers=pay('construct_positive_material_time_denominators_on_both_true_material_and_Gauss_rules',
                    lambda:[RealPosition(sh,op,sites,cfg['width']) for sh in shells])
        st['binary_spatial_frames']=[[a.tolist() for a in fr] for fr in frames([u['label'] for u in sites])]
        base_cover=pay('actual_implicit_root_and_relative_spectra_on_new_finite_observer_labels',
                       lambda:new_envelopes(op,shells,q,cfg['depth']))
        if not all(x['all_time_finite_material_covered'] for x in base_cover):raise ArithmeticError('restored root has an uncovered time cell')
        coverage=pay('prepare_signed_cross_terms_on_each_covered_area_root_cell',
            lambda:[FiniteTimeCover(rd,q,old,cfg['depth']) for rd,old in zip(readers,base_cover,strict=True)])
        def observations(a,times):return [rd.read(t,a) for rd in readers for t in times]
        def bounds(a):return [cv.read(a) for cv in coverage]
        def end_areas(a):
            return [rd.area(a,z,1.) for rd,z in zip(readers,measure,strict=True)]
        rows=pay('true_new_zero_observer_on_both_grids_all_parameters_and_two_ordered_moment_rules',lambda:observations(A,times))
        baseline=peaks(rows);env=pay('complete_time_on_each_finite_material_at_the_unmodified_position',lambda:bounds(A))
        st.update(initial=summary(rows),current=summary(rows),initial_companion=env,companion=env,
                  endpoint=exact_receipt(bound,sites,A),areas=pay('two_initial_endpoint_area_rules',lambda:end_areas(A)))
        persist('restored');tic=monotonic()
        for visit in range(cfg['visits']):
            if monotonic()-tic>cfg['seconds']:break
            old=peaks(rows);choice=summary(rows)
            active=sorted({1.,*choice['geometric_times'],*cfg['active_times'][visit%len(cfg['active_times'])]})
            active=[t for t in active if t>0.]
            trust=cfg['trust'][visit%len(cfg['trust'])]
            d,meta=pay('actual_all_six_jet_and_both_quadrature_Weingarten_position_derivatives',
                       lambda:change(readers,A,active,np.maximum(old,1.e-7),trust))
            record=dict(visit=visit,trust=trust,model=meta,trials=[]);history.append(record)
            if d is None or not np.any(d):
                persist('no direction on this visit');continue
            for f in cfg['fractions']:
                trial=A+f*d
                if np.array_equal(trial,A):continue
                st['trials']+=1;line=dict(fraction=f);record['trials'].append(line)
                receipt=exact_receipt(bound,sites,trial);line['endpoint']=receipt
                if not (receipt['material_proved'] and receipt['image_proved']):
                    line['reason']='charged entire terminal material or image amplitude';continue
                early=pay('reread_each_physical_extremum_after_real_nonpolynomial_addition',lambda:observations(trial,active))
                ev=peaks(early)
                if summary(early)['coincidences'] or np.any(ev>1.004*old):
                    line.update(reason='true active observer',peaks=ev.tolist());continue
                rr=pay('both_complete_grids_all_times_both_curvatures_and_both_orders_of_both_Gauss_rules',
                       lambda:observations(trial,times))
                actual=peaks(rr);line['physical_peaks']=actual.tolist()
                gain=old-actual
                if (summary(rr)['coincidences'] or not (max(gain[:3])>1.e-6)
                    or np.any(actual>1.002*old) or np.any(actual>1.008*baseline)
                    or gain[0]+.10*gain[1]+.15*gain[2]+.04*gain[3]<=1.e-7):
                    line['reason']='complete multi-time physical measurements';continue
                cc=pay('all_time_both_new_rational_material_tangents_and_actual_old_implicit_root',lambda:bounds(trial))
                if any(y['lower']<.985*x['lower'] or y['upper']>1.012*x['upper'] or y['lower']<=0
                       for x,y in zip(st['initial_companion'],cc,strict=True)):
                    line.update(reason='finite full-time rational Gram enclosure',companion=cc);continue
                A=trial;rows=rr;env=cc;st['retained']+=1
                st.update(current=summary(rows),companion=env,endpoint=receipt,
                          areas=pay('actual_endpoint_areas_of_the_nonpolynomial_position',lambda:end_areas(A)))
                line.update(kept=True,actual=st['current']);break
            persist('visit complete')
        persist('finished')
        print('R938_MATERIAL_TIME_POLES_FINAL',json.dumps({k:st[k] for k in ('status','received_q','new_sha256','retained','trials','current','companion','endpoint','areas','exclusive_scientific_ns')}),flush=True)
    except BaseException as ex:
        persist('error: '+repr(ex));raise


if __name__=='__main__':main()
