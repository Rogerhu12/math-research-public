"""Change the attained compact initial spectrum by independently variable triangular material shears and actual physical XYZ fields."""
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
from r938_two_dimensional_registered_material_charts_and_both_tangent_jets_of_the_actual_strong_sphere import Recharted,descriptor
from r938_axial_material_registration_preserving_the_complete_sphere_and_its_locked_amplitude_supports import support_labels
from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import material_point
from r938_joint_positive_triangular_material_charts_and_cartesian_tangents_on_the_compact_strong_endpoint import CoupledCharts,cuts as joint_rows,solve as joint_direction
from collections import Counter

def main():
    p=argparse.ArgumentParser()
    for name in ('request','attained','partial','original','cover','previous','bands','registered','out'):p.add_argument(name,type=Path)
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
    bp=c['bands'];bands=archive(a.bands,bp,'state.json');Q=np.asarray(bands['appended_controls'],dtype=float)
    if (bands['identity']!=bp['identity'] or bands['previous']!=pp or bands['attained']!=pin
            or bands['frozen_metric_identity']!=pin['selected_metric_identity'] or bands['phase_knots']!=nodes.tolist()
            or Q.shape!=(len(nodes),sp0.shape[1],3) or np.any(Q[0]) or digest(Q)!=bp['q']
            or bands['coefficient_sha256']!=bp['q'] or bands['visits']!=bp['cursor']
            or len(bands['search_history'])!=bp['cursor'] or bands['endpoint_and_interior_changes']!=bp['accepted']
            or bands['trials']!=bp['trials'] or bands['exclusive_ns']!=bp['exclusive_ns']
            or sum(bands['cost_ns'].values())!=bp['exclusive_ns'] or not bands['strict_endpoint_supports']['qualified']
            or bands['spatial_patches']!=gp or bands['radius']!=c['radius']):
        raise ValueError('different returned material, time-dependent physical field, endpoint receipt or scientific account')
    rp=c['registered'];returned=archive(a.registered,rp,'state.json');registeredQ=np.asarray(returned['appended_controls'],dtype=float)
    if (returned['identity']!=rp['identity'] or returned['bands']!=bp or returned['previous']!=pp
        or returned['frozen_metric_identity']!=pin['selected_metric_identity'] or returned['phase_knots']!=nodes.tolist()
        or returned['coefficient_sha256']!=rp['q'] or digest(registeredQ)!=rp['q'] or np.any(registeredQ[0])
        or returned['visits']!=rp['cursor'] or len(returned['search_history'])!=rp['cursor']
        or returned['trials']!=rp['trials'] or returned['endpoint_and_interior_changes']!=rp['accepted']
        or returned['registration_changes']!=rp['registration_changes'] or returned['physical_changes']!=rp['physical_changes']
        or len(returned['material_changes'])!=rp['registration_changes']
        or returned['exclusive_ns']!=rp['exclusive_ns'] or sum(returned['cost_ns'].values())!=rp['exclusive_ns']
        or returned['radius']!=c['radius'] or not returned['strict_endpoint_supports']['qualified']):
        raise ValueError('different registered sphere, measured coefficients or saved costs')
    Q=registeredQ;gp=returned['spatial_patches']
    if Q.shape!=(len(nodes),10*len(gp),3):raise ValueError('different ten-change physical dictionary')
    retained_charts=list(returned['material_changes']);plans=[];transition_labels=set();chart_accepts=0;space_accepts=0
    parent_band_q=digest(Q);mixed_steps=0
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
            result=dict(registered=rp,coupled_updates=mixed_steps,identity=c['identity'],bands=bp,previous=pp,attained=pin,material_changes=retained_charts,received_band_sha256=parent_band_q,
                proposed_material_boxes=plans,transition_labels=[list(k) for k in sorted(transition_labels)],
                registration_changes=chart_accepts,accepted_material_steps=chart_accepts,physical_changes=space_accepts,
                received_material_map_count=len(returned['material_changes']),
                new_material_map_count=len(retained_charts)-len(returned['material_changes']),
                material_map_count=len(retained_charts),
                pure_material_steps=chart_accepts-mixed_steps,pure_physical_steps=space_accepts-mixed_steps,
                frozen_metric_identity=pin['selected_metric_identity'],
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
        def spatial_centers():
            field=list(gp);labels=[]
            for fn in (lambda r:r['curvature'][0],lambda r:r['balls'][0],lambda r:r['operator']):
                z=max(returned['observations'],key=fn)
                labels.extend((z['curvature'][1],*z['balls'][1:3],z['gram_peak'][0]))
            for z in returned['summaries'][::-1]:
                labels.extend((z['labels'][1],*z['labels'][2]))
            for lab in dict.fromkeys(map(tuple,labels)):
                _,p,err=material_point(lab);p=np.asarray(p,dtype=float)
                if any(np.linalg.norm((p-v['center'])/[.051,.026,.032])<.62 for v in field[len(gp):]):continue
                field.append(dict(label=list(lab),center=p.tolist(),radii=[.05078125,.02734375,.03125],
                                  ray_root_error=str(err),source='actual time-band curvature and ordered-contact extrema'))
                if len(field)>=len(gp)+c['new_spatial_patches']:break
            return field
        total_patches=pay('localized_cartesian_second_jets_at_the_real_seventeen_step_extrema',spatial_centers)
        Q=np.pad(Q,((0,0),(0,10*(len(total_patches)-len(gp))),(0,0)));gp=total_patches
        groups=pay('complete_material_support_overlaps',lambda:maximal_box_overlaps(gp))
        proof=pay('strict_initial_endpoint_bounds_in_the_new_radius_budget',lambda:whole_end(receipt,Q[-1],groups))
        if not proof['qualified']:raise ArithmeticError('restored endpoint inequalities are inconsistent')
        regs,loops,mobile,local=[list(map(tuple,source[k])) for k in ('registration_basis_labels',
            'normal_disk_centers','mobile_support_labels','localized_cartesian_jet_centers')]
        pair_labels=list(map(tuple,c['physical_contact_labels']));pair_time=c['physical_contact_geometric_time']
        hot=set(regs+loops+mobile+local+extrema(saved)+list(map(tuple,previous['locked_old_support_labels']))+pair_labels+stencil(*pair_labels))
        hot.update(tuple(row['label']) for row in gp)
        hot.update(map(tuple,returned['transition_labels']))
        for row in list(saved['observations'])+list(previous['observed'])+list(bands['observations'])+list(returned['observations']):
            hot.update(tuple(k) for k in (row['gram_peak'][0],row['minimum'][0],row['component'][0],row['curvature'][1],
                                              *row['balls'][1:3],*row['diameter']))
        def parent(t):return np.einsum('i,ijk->jk',temporal_weights(stamps,windows,float(t)),q,optimize=True)
        def setup():
            raw=TangentAmbient(source,f[len(stamps)-1],domain[2],np.asarray(saved['physical_material_centers']),
                float(Fraction(saved['compact_contraction'])),np.asarray(saved['first_jet_centers']),float(saved['first_jet_radius']))
            motion=CoupledCharts(raw,parent,C,gp,nodes);motion.q=Q;motion.changes=retained_charts
            locked=set(map(tuple,previous['locked_old_support_labels']))|set(support_labels(source))
            ranked=sorted(returned['observations'],key=lambda row:-row['operator'])
            first=tuple(returned['summaries'][-1]['labels'][0][0])
            proposed=[first]
            for row in ranked:
                if row['solver_geometric_time']>=.77:
                    proposed.extend((tuple(row['gram_peak'][0]),tuple(row['minimum'][0])))
            for center in list(dict.fromkeys(proposed))[:4]:
                k,sg,x,y=center
                for dx,dy in ((.06,0.),(-.06,0.),(0.,.06),(0.,-.06),(.048,.048),(-.048,-.048)):
                    if max(abs(x+dx),abs(y+dy))<.99:proposed.append((k,sg,x+dx,y+dy))
            selected=list(dict.fromkeys(proposed))
            # Preserve first access for the actual terminal collapse and enough neighbors on its face.
            around=[z for z in selected if z[:2]==first[:2] and max(abs(z[2]-first[2]),abs(z[3]-first[3]))<=.12]
            for lab in list(dict.fromkeys(around+selected)):
                site=motion.static(chart([lab]));G=motion.field(site,0.)[0];Y=motion.field(site,1.)[0]
                desc=descriptor(lab,G,Y,locked,c['chart_radius'])
                if desc is None:continue
                desc.update(node=len(nodes)-1,design_time=1.);plans.append(desc)
                A=np.asarray(desc['basis']);center=np.asarray(lab[2:]);transition_labels.add(lab)
                for u0 in (-.83,-.43,0.,.43,.83):
                    for v0 in (-.78,-.35,0.,.35,.78):
                        z=center+A@np.array([u0,v0]);transition_labels.add((*lab[:2],float(z[0]),float(z[1])))
                if len(plans)>=c['max_chart_plans']:break
            hot.update(transition_labels)
            nets=[]
            for i,n in enumerate(c['grids']):
                m=CoherentLoops(n,hot,chart(regs)[:,0],loops,independent=bool(i))
                install(m,mobile);install_jets(m,local,source['jet_radius']);m.rebuild(source)
                add_physical_modes(m,source,f[len(stamps)-1],domain[2])
                nets.append(Observed(TangentShell(m,raw,parent,c['radius']),motion))
            return motion,nets
        motion,nets=pay('construct_the_same_physical_parent_and_frozen_metric_on_both_full_grids',setup)
        times=sorted(set(returned['observed_times'])|set(bands['observed_times'])|{r['solver_geometric_time'] for r in previous['observed']}|set(map(float,nodes))|
                     {float((a+b)/2) for a,b in zip(nodes[:-1],nodes[1:])})
        def read(ts):
            ans={}
            for i,net in enumerate(nets):
                for t in ts:
                    r=net.observe(t)[0];ans[i,t]=dict(r,net=('working','independent')[i])
            return ans
        records=pay('whole_two_grid_baseline_at_all_old_times_plus_new_knots_and_midpoints',lambda:read(times))
        stamp('restored the time-banded field and added transition labels to both physical observers')
        initial=scores(records.values())
        stop=time.monotonic()+c['search_seconds']
        for j in range(c['visits']):
            if time.monotonic()>stop:break
            baseline=scores(records.values())
            if plans and j%3!=2:
                node=len(nodes)-1;affected=[t for t in times if motion.weights(t)[node]>0.]
                localbase=scores(r for (i,t),r in records.items() if t in affected)
                observed=sorted(set([float(nodes[node]),*localbase['geometric_times'],float((nodes[-1]+nodes[-2])/2)]))
                layout=np.arange(Q.shape[1]);peaks=np.maximum(1.e-9,np.asarray(localbase['values']))
                def solve_joint():
                    allrows=[]
                    for t in observed:
                        for net in nets:allrows.extend(joint_rows(net,t,plans,node,layout,c['rows_per_family']))
                    return joint_direction(allrows,peaks,c['chart_trust'][j%len(c['chart_trust'])],c['trust'][j%len(c['trust'])])
                d,meta=pay('both_signed_spectra_and_true_xyz_curvatures_and_balls_for_joint_positive_material_changes',solve_joint)
                event=dict(visit=j,strategy='joint independent tangent shears and actual compact XYZ',model=meta,
                           node=node,affected=affected,observed=observed,attempts=[]);hist.append(event)
                if d is None or not (np.any(d[0]) or np.any(d[1])):save('no supported compact change');continue
                for scale in c['fractions']:
                    step=scale*d[1];trial=Q.copy();trial[node,layout]+=step
                    new=[dict(p,node=node,matrix=(scale*a).tolist()) for p,a in zip(plans,d[0],strict=True) if np.any(a)]
                    line=dict(scale=scale,material_maps=len(new),largest_physical_change=float(np.max(abs(step))));trials+=1
                    event['attempts'].append(line)
                    cert=pay('whole_physical_initial_diameter_and_registered_and_unregistered_end_supports',
                             lambda:whole_end(receipt,trial[-1],groups))
                    line['strict_endpoint_bounds']=cert
                    if not cert['qualified']:continue
                    motion.q=trial;motion.changes=new+retained_charts
                    small=pay('two_complete_registered_grids_at_the_jacobian_design_times',
                              lambda:max(net.observe(t,only_gram=True)[0] for net in nets for t in observed))
                    line['active_gram']=small
                    if small>baseline['values'][0]+2.e-10:continue
                    changed=pay('both_actual_spectra_curvatures_and_all_ordered_partners_at_all_affected_times',lambda:read(affected))
                    combined=records|changed;post=scores(combined.values());local=scores(changed.values())
                    take,why=accept(baseline,post,localbase,local,initial,0)
                    line.update(full=post,local=local,retained=take,comparison=why)
                    if take:
                        Q=trial;retained_charts=new+retained_charts;proof=cert;records=combined;accepted+=1
                        chart_accepts+=bool(new);space_accepts+=int(np.any(step));mixed_steps+=int(bool(new) and np.any(step))
                        stamp('accepted a simultaneous marked-chart and compact physical proposal');break
                motion.q=Q;motion.changes=retained_charts;save('completed coupled compact visit');continue
            target=0 if (j//2)%4==0 else 1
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
                    Q=trial;records=trial_records;proof=cert;accepted+=1;space_accepts+=1;stamp('accepted a measured physical band');break
            motion.q=Q;save('completed physical band')
        stamp('final');result=save('finished')
        io(lambda:print('R938_REGISTERED_PHYSICAL_BANDS_FINAL',json.dumps({k:result[k] for k in
            ('identity','registered','previous','phase_knots','coefficient_sha256','coupled_updates','strict_endpoint_supports','endpoint_and_interior_changes','registration_changes','accepted_material_steps','physical_changes','received_material_map_count','new_material_map_count','material_map_count','pure_material_steps','pure_physical_steps',
             'trials','visits','exclusive_ns','continuous_solution')}),flush=True))
    except BaseException as exc:
        save('failed after recorded numerical work: '+repr(exc));raise
if __name__=='__main__':main()
