"""Continue the returned physical sphere with independent compact-end and interior Cartesian corrections."""
import argparse
import json
import os
from fractions import Fraction
from pathlib import Path
import time
import numpy as np
from r938_fit_the_two_physical_tangent_planes_of_the_returned_coherent_sphere import archive,controls
from r938_solve_the_coherent_strong_sphere_from_the_full_image_and_material_return import digest,temporal_weights
from r938_a_common_convex_step_preserving_whole_image_and_material_supports import prior_cover
from r938_all_material_charts_and_cap_frames_of_the_coherent_reversed_strong_sphere import CoherentLoops
from r938_mobile_material_supports_and_rotation_cell_directions_on_the_complete_strong_sphere import install
from r938_local_spatial_jets_and_their_complete_position_on_the_strong_sphere import install_jets
from r938_actual_compact_initial_positions_and_whole_quadratic_material_modes import add_physical_modes
from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import chart
from r938_compact_tangent_corrections_at_the_actual_directional_metric_supports import TangentAmbient,TangentShell
from r938_axial_material_registration_preserving_the_complete_sphere_and_its_locked_amplitude_supports import extrema
from r938_registered_coherent_spatial_jets_and_curvature_and_ordered_contacts import Observed,rows


from r938_unregistered_whole_image_chords_for_the_true_strong_sphere_and_its_ellipsoidal_corrections import stencil
from r938_actual_compact_endpoint_tangent_frames_and_a_complete_bound_for_overlapping_physical_fields import maximal_box_overlaps


from r938_independent_temporal_bands_for_the_physical_extrema_of_the_selected_sphere import TimeBands,whole_end,scores,direction,accept
from collections import Counter

def main():
    p=argparse.ArgumentParser()
    for name in ('request','attained','partial','original','cover','previous','out'):p.add_argument(name,type=Path)
    a=p.parse_args();c=json.loads(a.request.read_bytes());a.out.mkdir(exist_ok=True,parents=True)
    pin=c['parent'];saved=archive(a.attained,pin,'state.json')
    C=np.asarray(saved['complete_design_coordinates']);fixed=np.asarray(saved['frozen_wide_coefficients'])
    if (saved['identity']!=pin['identity'] or saved['selected_metric_identity']!=pin['selected_metric_identity']
            or saved['coefficient_sha256']!=pin['q'] or digest(C)!=pin['q'] or not np.array_equal(fixed,C[0])
            or digest(fixed)!=pin['wide_q'] or saved['frozen_wide_coefficient_sha256']!=pin['wide_q']
            or saved['cursor']!=pin['cursor'] or saved['working_retained']!=pin['accepted'] or saved['trials']!=pin['trials']
            or saved['total_exclusive_ns']!=pin['exclusive_ns'] or saved['parent']!=c['partial'] or saved['underlying_92_geometry']!=c['original']):
        raise ValueError('incomplete 3-change material, positions or fee')
    partial=archive(a.partial,c['partial'],'state.json');q=controls(partial,c['partial'])
    source=archive(a.original,c['original'],'state.json');f=controls(source,c['original'])
    stamps=np.asarray(partial['time_nodes']);windows=partial['time_bubbles']
    if saved['original_control_sha256']!=digest(q) or saved['parent_compact_q_sha256']!=digest(q[len(stamps)-1]):
        raise ValueError('wrong original controls in the material-selected return')
    previous=archive(a.previous,c['previous'],'state.json');pp=c['previous']
    if (previous['identity']!=pp['identity'] or previous['parent']!=pin or previous['received_fifty']!=c['fifty']
            or previous['frozen_metric_identity']!=pin['selected_metric_identity']
            or previous['cursor']!=pp['cursor'] or previous['trials']!=pp['trials']
            or previous['working_retained']!=pp['accepted'] or previous['total_exclusive_ns']!=pp['exclusive_ns']
            or previous['retained_design_sha256']!=digest(C) or previous['wide_sha256']!=pin['wide_q']):
        raise ValueError('incorrect thirty-six visit state or material')
    reg0=np.asarray(previous['registration']);sp0=np.asarray(previous['cartesian'])
    if (digest(reg0)!=pp['registration_q'] or digest(sp0)!=pp['cartesian_q']
            or digest(reg0)!=previous['registration_sha256'] or digest(sp0)!=previous['cartesian_sha256']
            or np.any(reg0) or np.any(sp0)):
        raise ValueError('the band reconstruction expects the actual zero retained additions')
    reasons=Counter();models=Counter();unsupported=[]
    for event in previous['history']:
        model=event['model'];models[model.get('strategy',model.get('message','other'))]+=1
        unsupported.extend(model.get('unsupported_active',[]))
        for trial in event.get('attempts',[]):
            key=('whole endpoint bounds' if not trial['endpoints'] else 'unregistered partner'
                if 'active_spectrum' not in trial else 'active Gram' if 'all_measured' not in trial else 'whole comparison')
            reasons[key]+=1
    if sum(reasons.values())!=pp['trials']:raise ValueError('incomplete saved trial history')
    print('R938_TRUE_36_REJECTIONS',json.dumps(dict(reasons=dict(reasons),models=dict(models),
        unsupported_peak_labels=unsupported,fee=previous['total_exclusive_ns'])),flush=True)
    receipt=saved['newly_designed_physical_endpoints'];gp=previous['spatial_patches']
    if sp0.shape!=(4,10*len(gp),3) or not previous['complete_endpoint_bounds']['qualified_endpoints']:
        raise ValueError('invalid retained spatial basis or endpoint certificate')
    nodes=np.asarray(c['phase_knots']);Q=np.zeros((len(nodes),sp0.shape[1],3))
    numerical=time.perf_counter_ns();admin=0;fees={};stack=[]
    hist=[];progress=[];records={};trials=accepted=0;proof=None;times=[]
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
        cost={**fees,'numerical_control':max(0,time.perf_counter_ns()-numerical-admin-sum(fees.values()))}
        def write():
            result=dict(identity=c['identity'],previous=pp,attained=pin,frozen_metric_identity=pin['selected_metric_identity'],
                phase_knots=nodes.tolist(),appended_controls=Q.tolist(),coefficient_sha256=digest(Q),spatial_patches=gp,
                time_weights='adjacent quintic smoothstep on geometric knots; physical time is one minus geometric time',
                observed_times=times,observations=list(records.values()),strict_endpoint_supports=proof,previous_rejections=dict(reasons),
                search_history=hist,summaries=progress,endpoint_and_interior_changes=accepted,trials=trials,
                visits=len(hist),radius=c['radius'],exclusive_ns=sum(cost.values()),cost_ns=cost,status=status,continuous_solution=False)
            tmp=a.out/'state.tmp';tmp.write_text(json.dumps(result,allow_nan=False)+'\n');os.replace(tmp,a.out/'state.json')
            return result
        return io(write)
    def stamp(tag):
        summary=scores(records.values());progress.append(dict(tag=tag,accepted=accepted,visits=len(hist),**summary))
        io(lambda:print('R938_INDEPENDENT_TIME_BANDS',json.dumps(progress[-1]),flush=True));save(tag)
    try:
        domain=io(lambda:prior_cover(a.cover,c['material_cover']))
        groups=pay('complete_material_support_overlaps',lambda:maximal_box_overlaps(gp))
        proof=pay('strict_initial_endpoint_bounds_in_the_new_radius_budget',lambda:whole_end(receipt,Q[-1],groups))
        if not proof['qualified']:raise ArithmeticError('restored endpoint inequalities are inconsistent')
        regs,loops,mobile,local=[list(map(tuple,source[k])) for k in ('registration_basis_labels',
            'normal_disk_centers','mobile_support_labels','localized_cartesian_jet_centers')]
        pair_labels=list(map(tuple,c['physical_contact_labels']));pair_time=c['physical_contact_geometric_time']
        hot=set(regs+loops+mobile+local+extrema(saved)+list(map(tuple,previous['locked_old_support_labels']))+pair_labels+stencil(*pair_labels))
        hot.update(tuple(row['label']) for row in gp)
        for row in list(saved['observations'])+list(previous['observed']):
            hot.update(tuple(k) for k in (row['gram_peak'][0],row['minimum'][0],row['component'][0],row['curvature'][1],
                                              *row['balls'][1:3],*row['diameter']))
        def parent(t):return np.einsum('i,ijk->jk',temporal_weights(stamps,windows,float(t)),q,optimize=True)
        def setup():
            raw=TangentAmbient(source,f[len(stamps)-1],domain[2],np.asarray(saved['physical_material_centers']),
                float(Fraction(saved['compact_contraction'])),np.asarray(saved['first_jet_centers']),float(saved['first_jet_radius']))
            motion=TimeBands(raw,parent,C,gp,nodes);motion.q=Q
            nets=[]
            for i,n in enumerate(c['grids']):
                m=CoherentLoops(n,hot,chart(regs)[:,0],loops,independent=bool(i))
                install(m,mobile);install_jets(m,local,source['jet_radius']);m.rebuild(source)
                add_physical_modes(m,source,f[len(stamps)-1],domain[2])
                nets.append(Observed(TangentShell(m,raw,parent,c['radius']),motion))
            return motion,nets
        motion,nets=pay('construct_the_same_physical_parent_and_frozen_metric_on_both_full_grids',setup)
        times=sorted({r['solver_geometric_time'] for r in previous['observed']}|set(map(float,nodes))|
                     {float((a+b)/2) for a,b in zip(nodes[:-1],nodes[1:])})
        def read(ts):
            ans={}
            for i,net in enumerate(nets):
                for t in ts:
                    r=net.observe(t)[0];ans[i,t]=dict(r,net=('working','independent')[i])
            return ans
        records=pay('whole_two_grid_baseline_at_all_old_times_plus_new_knots_and_midpoints',lambda:read(times))
        stamp('restored same metric and true 36-visit field, radius 0.082')
        initial=scores(records.values())
        stop=time.monotonic()+c['search_seconds']
        for j in range(c['visits']):
            if time.monotonic()>stop:break
            baseline=scores(records.values());target=0 if j%3==0 else 1
            if target==0:
                tstar=baseline['geometric_times'][0]
            else:
                tstar=baseline['geometric_times'][1+j%2]
            # Alternate peak-directed bands with adjacent bands on which an
            # independently varying physical field can remove a plateau.
            if j%6==5:tstar=pair_time
            node=max(1,int(np.argmax(motion.weights(tstar))))
            if j%9==7:node=max(1,node-1)
            affected=[t for t in times if motion.weights(t)[node]>0]
            events=[r for (i,t),r in records.items() if t in affected]
            localbase=scores(events);pks=np.maximum(1.e-10,np.asarray(localbase['values']))
            key=lambda r:(r['operator'] if target==0 else max(r['curvature'][0]/pks[1],r['balls'][0]/pks[2]))
            active=sorted({float(nodes[node]),*localbase['geometric_times'],
                *(r['solver_geometric_time'] for r in sorted(events,key=key,reverse=True)[:6])})
            def build():
                cuts=[]
                for net in nets:
                    for t in active:
                        _,packet,gr=net.observe(t,True);w=motion.weights(t)[node]
                        for k,value,_,_,J in rows(net,t,packet,gr,c['rows_per_family']):
                            cuts.append((k,value,w,J))
                if pair_time in active:
                    for a0,b0 in (pair_labels,pair_labels[::-1]):
                        result=motion.pair(tuple(a0),tuple(b0),pair_time,None,c['radius'],8,True)
                        if result:
                            cuts.extend((2,float(y),motion.weights(pair_time)[node],J) for y,J in result[0])
                return direction(cuts,pks,c['trust'][j%len(c['trust'])],target)
            d,model=pay('actual_spatial_rows_and_local_minimax_at_the_selected_physical_band',build)
            event=dict(visit=j,node=node,geometric_knot=float(nodes[node]),target=target,affected=affected,
                       active=active,model=model,attempts=[]);hist.append(event)
            if d is None or not np.any(d):
                save('no supported change');continue
            for scale in c['fractions']:
                trial=Q.copy();trial[node]+=scale*d;trials+=1
                line=dict(scale=scale);event['attempts'].append(line)
                cert=pay('recompute_full_endpoint_diameter_and_both_amplitudes',lambda:whole_end(receipt,trial[-1],groups)) if node==len(nodes)-1 else proof
                line['strict_endpoint_bounds']=cert
                if not cert['qualified']:continue
                motion.q=trial
                def spectrum():
                    return max(net.observe(t,only_gram=True)[0] for net in nets for t in active)
                small=pay('actual_active_gram',spectrum);line['active_gram']=small
                if small>baseline['values'][0]+2.e-10:continue
                changed=pay('full_material_curvatures_spectrum_and_both_orders_on_every_changed_observation',lambda:read(affected))
                trial_records=records|changed;post=scores(trial_records.values());local=scores(changed.values())
                take,why=accept(baseline,post,localbase,local,initial,target)
                line.update(full=post,local=local,retained=take,comparison=why)
                if take:
                    Q=trial;records=trial_records;proof=cert;accepted+=1;stamp('accepted a measured physical band');break
            motion.q=Q;save('completed physical band')
        stamp('final');result=save('finished')
        io(lambda:print('R938_PHYSICAL_BANDS_FINAL',json.dumps({k:result[k] for k in
            ('identity','previous','phase_knots','coefficient_sha256','strict_endpoint_supports','endpoint_and_interior_changes',
             'trials','visits','exclusive_ns','continuous_solution')}),flush=True))
    except BaseException as exc:
        save('failed after recorded numerical work: '+repr(exc));raise
if __name__=='__main__':main()
