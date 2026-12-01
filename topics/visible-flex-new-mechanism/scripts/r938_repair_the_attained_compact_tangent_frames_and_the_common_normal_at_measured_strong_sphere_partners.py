"""Continue the attained three-change coherent sphere on its frozen material using registration and true shape changes."""
import argparse
import hashlib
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
from r938_registered_coherent_spatial_jets_and_curvature_and_ordered_contacts import Motion,Observed,rows
from r938_coupled_cartesian_shape_and_both_registered_material_tangents_on_the_attained_strong_sphere import schur


from r938_repair_the_certified_physical_ball_pair_before_any_axial_material_registration import physical_pair
from r938_unregistered_whole_image_chords_for_the_true_strong_sphere_and_its_ellipsoidal_corrections import RawWorld,certificate,stencil
from r938_free_normal_spatial_directions_for_a_common_source_and_multiple_measured_chords import append_overlapping_sites,measurement,fit
from r938_actual_compact_endpoint_tangent_frames_and_a_complete_bound_for_overlapping_physical_fields import (
    setup_endpoint_patches,maximal_box_overlaps,endpoint_bounds,repair_compact_tangent)


def main():
    p=argparse.ArgumentParser()
    for name in ('request','attained','partial','original','cover','previous','transfer','out'):p.add_argument(name,type=Path)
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
    previous=archive(a.previous,c['fifty'],'state.json')
    fifty=c['fifty']
    if (previous['identity']!=fifty['identity'] or previous['parent']!=pin
        or previous['frozen_metric_identity']!=pin['selected_metric_identity']
        or previous['registration_sha256']!=fifty['registration_q'] or previous['cartesian_sha256']!=fifty['cartesian_q']
        or previous['cursor']!=fifty['cursor'] or previous['working_retained']!=fifty['accepted']
        or previous['trials']!=fifty['trials'] or previous['total_exclusive_ns']!=fifty['exclusive_ns']
        or previous['retained_design_sha256']!=digest(C)):
        raise ValueError('wrong original fifty-visit state')
    from collections import Counter
    rejection=Counter()
    for event in previous['history']:
        for line in event.get('attempts',[]):
            stage=('endpoints and chart' if not line['endpoints'] else 'the original physical ball partner' if 'active_spectrum' not in line
                   else 'active material-spectrum comparison' if 'all_measured' not in line else 'whole sampled comparison')
            rejection[stage]+=1
    print('R938_FIFTY_ORIGINAL_ATTEMPTS',json.dumps(dict(trials=sum(rejection.values()),reasons=dict(rejection),
          cost_ns=previous['cost_ns'],exclusive_ns=previous['total_exclusive_ns'])),flush=True)
    transfer=archive(a.transfer,c['spine_transfer'],'summary.json')
    if transfer['identity']!=c['spine_transfer']['identity']:
        raise ValueError('wrong public P40 integral error bound')
    receipt=saved['newly_designed_physical_endpoints']
    if (not receipt['both_amplitudes'] or not receipt['wide_geometry']['embedded_immersion_on_all_material']
            or Fraction(receipt['required_radius_upper'])>Fraction(2,25)):
        raise ValueError('the complete attained endpoint comparison differs')
    print('R938_PAID_THREE_ORDERED_AND_SIGNED_COMPARISONS',json.dumps(dict(stresses=saved['strict_material_stresses'],
        endpoint_and_ordered=saved['strict_geometry_at_actual_material_pairs'])),flush=True)
    # Print the first failing restriction exactly as recorded in the previous 55 visits.
    def digest_event(record):
        trials=[]
        for cut in record.get('attempts',[]):
            b=cut.get('bounds',{})
            trials.append({k:cut[k] for k in ('fraction','retained','peak_gram','peak_curvature','peak_ball',
                  'full_sample_before','full_sample_after') if k in cut}
                  |dict(endpoints=b.get('both_amplitudes'),wide=b.get('wide_geometry',{}).get('embedded_immersion_on_all_material')))
        return dict(visit=record['visit'],selecting_material=record.get('selecting_material'),error=record.get('error'),trials=trials)
    print('R938_PAID_THREE_ATTEMPTS',json.dumps([digest_event(r) for r in saved['history']]),flush=True)
    numerical=time.perf_counter_ns();admin=0;fees={};stack=[];hist=[];progress=[];checks=[];schurs=[];observed=[]
    v=g=None;vp=[];gp=[];anchors=[];proof=None;accepted=trials=0;strict=[];free=[];old_width=interior_start=0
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
        fee={**fees,'numerical_control':max(0,time.perf_counter_ns()-numerical-admin-sum(fees.values()))}
        def write():
            item=dict(identity=c['identity'],frozen_metric_identity=pin['selected_metric_identity'],parent=pin,
                source_92=c['original'],partial=c['partial'],wide_sha256=pin['wide_q'],retained_design_sha256=digest(C),
                received_fifty=c['fifty'],original_rejections=dict(rejection),cost_of_earlier_setup=previous['previous_setup_exclusive_ns'],
                strict_free_normal_results=strict,free_normal_working_rows=free,received_spatial_width=old_width,interior_start=interior_start,
                locked_old_support_labels=anchors,registration_patches=vp,spatial_patches=gp,
                registration=None if v is None else v.tolist(),registration_sha256=None if v is None else digest(v),
                cartesian=None if g is None else g.tolist(),cartesian_sha256=None if g is None else digest(g),
                geometric_time='physical time equals one minus geometric time',frozen_wide_geometry=saved['newly_designed_physical_endpoints']['wide_geometry'],
                complete_endpoint_bounds=proof,observed=observed,history=hist,summaries=progress,pointwise_transverse_schur=schurs,
                true_first_direction_checks=checks,status=status,cursor=len(hist),trials=trials,working_retained=accepted,
                cost_ns=fee,total_exclusive_ns=sum(fee.values()),continuous_solution=False)
            tmp=a.out/'state.tmp';tmp.write_text(json.dumps(item,allow_nan=False)+'\n');os.replace(tmp,a.out/'state.json');return item
        return io(write)
    try:
        domain=io(lambda:prior_cover(a.cover,c['material_cover']))
        anchors=list(map(tuple,previous['locked_old_support_labels']))
        vp=previous['registration_patches'];old_gp=previous['spatial_patches'];labs=extrema(saved)
        v=np.asarray(previous['registration']);old_g=np.asarray(previous['cartesian'])
        if (digest(v)!=fifty['registration_q'] or digest(old_g)!=fifty['cartesian_q']
            or old_g.shape!=(4,10*len(old_gp),3) or v.shape!=(4,4*len(vp)) or np.any(v) or np.any(old_g)):
            raise ValueError('the returned fifty-visit state is not the actually retained zero increment')
        pair_labels=c['physical_contact_labels'];t_pair=c['physical_contact_geometric_time']
        near=stencil(*pair_labels)
        new_end=pay('place_independent_true_tangent_directions_at_the_actual_compact_endpoint_material_peaks',
                    lambda:setup_endpoint_patches(previous['observed'],c['new_end_sites']))
        if not new_end:raise ArithmeticError('no received actual compact endpoint peaks')
        past=old_gp+new_end;old_width=10*len(old_gp);interior_start=10*len(past)
        shape_keys=list(pair_labels)
        hot_curv=max(previous['observed'],key=lambda r:r['curvature'][0])
        hot_ball=max(previous['observed'],key=lambda r:r['balls'][0])
        shape_keys.extend((hot_curv['curvature'][1],*hot_ball['balls'][1:3]))
        gp=pay('overlapping_interior_only_ellipsoids_on_the_failed_physical_partner_and_current_full_net_peaks',
            lambda:append_overlapping_sites(past,shape_keys,c['interior_radii']))
        g=np.concatenate((old_g,np.zeros((4,10*(len(gp)-len(old_gp)),3))),axis=1)
        clique=pay('exact_overlaps_and_endpoint_displacement_bounds',lambda:maximal_box_overlaps(past))
        proof=endpoint_bounds(receipt,v,g,clique)
        if not proof['qualified_endpoints'] or proof['true_xyz_displacement_budget']!='0':
            raise ArithmeticError('the actual restored complete endpoint comparison differs')
        save('restored the fifty-visit field and its fifty recorded directions')
        reg,loops,mobile,local=[list(map(tuple,source[k])) for k in ('registration_basis_labels',
            'normal_disk_centers','mobile_support_labels','localized_cartesian_jet_centers')]
        hot=set(reg+loops+mobile+local+labs+anchors+list(map(tuple,pair_labels))+near+[tuple(row['label']) for row in new_end])
        for r in saved['observations']:
            hot.update(tuple(z) for z in (r['gram_peak'][0],r['minimum'][0],r['component'][0],r['curvature'][1],*r['balls'][1:3],*r['diameter']))
        def parent(t):return np.einsum('i,ijk->jk',temporal_weights(stamps,windows,float(t)),q,optimize=True)
        def setup():
            old=TangentAmbient(source,f[len(stamps)-1],domain[2],np.asarray(saved['physical_material_centers']),
                float(Fraction(saved['compact_contraction'])),np.asarray(saved['first_jet_centers']),float(saved['first_jet_radius']))
            motion=Motion(old,parent,C,vp,gp);motion.select(v,g,0.)
            result=[]
            for i,n in enumerate(c['grids']):
                m=CoherentLoops(n,hot,chart(reg)[:,0],loops,independent=bool(i))
                install(m,mobile);install_jets(m,local,source['jet_radius']);m.rebuild(source)
                add_physical_modes(m,source,f[len(stamps)-1],domain[2])
                result.append(Observed(TangentShell(m,old,parent,.080),motion))
            return result,motion
        nets,motion=pay('rebuild_both_actual_material_grids_every_old_control_and_their_integrated_chords',setup)
        times=sorted({r['solver_geometric_time'] for r in saved['observations']}|set(c['new_times'])|{t_pair})
        def observed_at(ts,derivatives=False):
            output=[];cuts=[]
            for name,net in zip(('working','independent'),nets,strict=True):
                for t in ts:
                    r,packet,gr=net.observe(t,derivatives)
                    output.append(dict(r,net=name))
                    if derivatives:cuts.extend(rows(net,t,packet,gr,c['rows_per_family']))
            return output,cuts
        def summary(records):
            best=[max(records,key=f) for f in (lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0])]
            return dict(values=[best[0]['operator'],best[1]['curvature'][0],best[2]['balls'][0]],
                physical_times=[r['physical_time'] for r in best],solver_geometric_times=[r['solver_geometric_time'] for r in best],
                labels=[best[0]['gram_peak'],best[1]['curvature'][1],best[2]['balls'][1:3]],
                minimum=min(r['minimum'][1] for r in records),coincidences=sum(len(r['coincidences']) for r in records))
        def stamp(tag):
            val=summary(observed);progress.append(dict(tag=tag,accepted=accepted,cursor=len(hist),**val))
            io(lambda:print('R938_SLAB_AND_TERMINAL_TANGENT_CHECK',json.dumps(progress[-1]),flush=True));save(tag)
        observed,_=pay('complete_current_gram_curvature_and_both_orders_on_the_two_material_grids',lambda:observed_at(times))
        stamp('the actual selected material and its original three working changes')
        if vp:
            r0=np.zeros_like(v);r0[-1,1]=1.;eps=2.**-15
            def derivative_test():
                t=1.;net=nets[0];_,dv,_=net.geometry(t,True);pred=np.einsum('nikd,k->nid',dv,r0[-1])
                motion.select(eps*r0,g,0.);plus=net.geometry(t,False)
                motion.select(-eps*r0,g,0.);minus=net.geometry(t,False);motion.select(v,g,0.)
                fd=(plus[:,1:3]-minus[:,1:3])/(2*eps)
                return dict(step=eps,analytic_absolute_maximum=float(abs(pred).max()),
                            centered_absolute_error=float(abs(pred-fd).max()))
            checks.append(pay('two_true_registered_positions_for_the_centered_first_jet_direction',derivative_test))
        def inspect_schur():
            peak=summary(observed);r=[]
            for net in nets:
                for t in sorted({*peak['solver_geometric_times'],.25,1.}):r.extend(schur(net,t,net.observe(t)[1]))
            return r
        schurs.append(pay('pointwise_transverse_schur_measurements_from_the_actual_registered_material',inspect_schur))
        world_args=(source,f[len(stamps)-1],domain[2],stamps,windows,q,Fraction(transfer['transfers']['beta_total_upper']))
        world_options=dict(additional_labels=(),additional_radius=.106,design=C,
            quadratic_centers=saved['physical_material_centers'],contraction=Fraction(saved['compact_contraction']),
            linear_centers=saved['first_jet_centers'],linear_radius=float(saved['first_jet_radius']))
        def directed(tag):
            try:
                image=RawWorld(world_args,world_options,gp,g,Fraction(proof['extra_uniform_contraction']))
                result=pay('true_new_position_boxes_and_free_normal_vertices_for_the_returned_physical_partners',
                    lambda:certificate(image,pair_labels,t_pair,c['strict_halfwidth'],c['integration_panels'],c['distance_tests']))
                strict.append(dict(tag=tag,result=result,cartesian_sha256=digest(g)))
            except (ValueError,ArithmeticError,OverflowError) as ex:
                strict.append(dict(tag=tag,unresolved=repr(ex),cartesian_sha256=digest(g)))
            io(lambda:print('R938_MEASURED_FREE_NORMAL',json.dumps({k:v for k,v in strict[-1].items() if k!='result'}
                 |({'distance':strict[-1]['result']['proved_directed_distance_lower']} if 'result' in strict[-1] else {})),flush=True))
            save(tag)
        directed('outward physical chords and a free source normal at the received field')
        start=time.monotonic()
        for j in range(c['visits']):
            if time.monotonic()-start>c['search_seconds']:break
            base=summary(observed);peak=np.array(base['values'])
            active=set(base['solver_geometric_times'])|{1.,.25,t_pair}
            for key in (lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0]):
                active.update(r['solver_geometric_time'] for r in sorted(observed,key=key,reverse=True)[:5])
            active.add(times[(3*j+1)%len(times)])
            _,cut=pay('physical_spectrum_curvature_and_ordered_ball_rows_with_registered_tangent_product_differentials',
                      lambda:observed_at(sorted(active),True))
            oldpair,pairdata,pairrows=pay('actual_pre_registration_image_pair_both_orders_and_shape_derivatives',
                lambda:physical_pair(motion,v,g,Fraction(proof['extra_uniform_contraction']),pair_labels,t_pair,True))
            cut.extend(pairrows)
            station,srows=pay('multiple_independent_physical_chords_and_a_jointly_selected_free_source_normal',
                lambda:measurement(motion,v,g,Fraction(proof['extra_uniform_contraction']),pair_labels,t_pair,.080,True))
            free.append(station);cut.extend(srows)
            peak4=np.r_[peak,max(station['sampled_minimax'],.2)]
            if j%3==0:
                dv,dg,meta=pay('direct_recovery_of_the_collapsed_real_endpoint_tangent_frames',
                    lambda:repair_compact_tangent(nets,v,g,old_width,interior_start,c['endpoint_trust'][j%len(c['endpoint_trust'])]))
            else:
                dv,dg,meta=pay('joint_minimax_for_both_metrics_and_both_physical_rows_with_a_free_spatial_normal',
                    lambda:fit(cut,v,g,interior_start,peak4,c['registration_trust'][j%len(c['registration_trust'])],
                        c['xyz_trust'][j%len(c['xyz_trust'])],j))
            event=dict(visit=j,active=sorted(active),model=meta,actual_pre_registration_pair=pairdata,attempts=[]);hist.append(event)
            if dv is None or (not np.any(dv) and not np.any(dg)):
                save('no supported nonzero direction');continue
            save('coupled material and spatial direction computed')
            for scale in c['fractions']:
                vv=v+scale*dv;gg=g+scale*dg;trials+=1
                if np.any(gg[-1,interior_start:]):raise ArithmeticError('an interior-only shape changed the compact endpoint')
                if np.any(vv[0]) or np.any(gg[0]):raise ArithmeticError('wide initial metric changed')
                pr=pay('full_time_material_monotonicity_and_preserved_whole_endpoint_bounds',lambda:endpoint_bounds(receipt,vv,gg,clique))
                line=dict(fraction=scale,lower_axial_jacobian=pr['axial_jacobian_lower'],endpoints=pr['qualified_endpoints'])
                event['attempts'].append(line)
                if not pr['qualified_endpoints']:continue
                motion.select(vv,gg,Fraction(pr['extra_uniform_contraction']))
                trialpair,pairdata,_=pay('remeasure_the_same_two_physical_image_points_before_registration',
                    lambda:physical_pair(motion,vv,gg,Fraction(pr['extra_uniform_contraction']),pair_labels,t_pair,False))
                line['unregistered_ball_ratio']=trialpair
                if trialpair>oldpair*(1.+.005):continue
                def cheap():
                    out=[]
                    for net in nets:
                        for t in sorted(active):out.append(net.observe(t,only_gram=True))
                    return [float(max(x[0] for x in out)),float(min(x[1] for x in out))]
                quick=pay('registered_first_forms_at_actual_active_labels_and_times',cheap);line['active_spectrum']=quick
                if quick[0]>peak[0]-5.e-9:continue
                newrows,_=pay('complete_physical_trial_with_every_registered_label_and_both_ordered_short_pairs',lambda:observed_at(times))
                post=summary(newrows);line['all_measured']=post;new=np.asarray(post['values'])
                keep=bool(new[0]<peak[0]-1.e-8 and np.all(new[1:]<=1.012*peak[1:]) and not post['coincidences']
                    and (np.any(gg!=g) or new[0]<peak[0]-2.e-5))
                line['kept']=keep
                if keep:
                    v,g,proof,observed=vv,gg,pr,newrows;accepted+=1;stamp('accepted physical sample reduction');break
            motion.select(v,g,Fraction(proof['extra_uniform_contraction']))
            save('visit evaluated and current state restored')
        schurs.append(pay('final_registered_transverse_measurements',inspect_schur));stamp('final')
        if accepted:directed('outward physical chords and a free source normal after actual shape changes')
        result=save('finished')
        io(lambda:print('R938_SLAB_AND_TERMINAL_TANGENT_FINAL',json.dumps({k:result[k] for k in
            ('identity','frozen_metric_identity','registration_sha256','cartesian_sha256','working_retained','cursor','trials',
             'total_exclusive_ns','complete_endpoint_bounds','continuous_solution')}),flush=True))
    except BaseException as exc:
        save('failed with recorded numerical work: '+repr(exc));raise
if __name__=='__main__':main()
