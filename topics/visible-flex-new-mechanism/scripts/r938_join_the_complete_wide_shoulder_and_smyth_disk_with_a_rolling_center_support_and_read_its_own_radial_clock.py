"""Read every ordered support pair on both hard circles and build complete wide positions from a convex rolling-center support."""
import argparse,hashlib,json,time,traceback
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import ctx
import r938_fit_the_actual_wide_sphere_to_its_repaired_metric_by_full_ball_diffeomorphisms_fixing_both_donors as parent
import r938_recover_one_cartesian_green_position_from_all_primary_fields_of_the_two_wide_hard_rims as green
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as bound
import r938_pull_the_physical_wide_cartesian_variations_back_to_the_actual_harmonic_latitudes as angular
import r938_enclose_the_area_and_radial_occupancy_of_a_complete_wide_world_before_any_material_relabeling as capacity
import r938_fit_the_physical_wide_tangent_planes_and_gauss_curvatures_with_their_registered_band_areas as project
import r938_extend_the_registered_smyth_disk_into_the_actual_thin_receiving_layer_and_measure_its_canonical_acceleration as seam
import r938_control_the_actual_short_paths_between_the_two_wide_rims_while_fixing_an_open_polar_collar as arc
import r938_shoot_every_native_wide_meridian_at_the_speed_of_its_actual_registered_target_tangent as shoot
import r938_rebuild_each_closed_wide_latitude_from_its_pulled_back_world_tangent_and_true_radial_jets as latitude
import r938_enclose_the_whole_cartesian_interpolation_while_solving_one_target_area_on_the_two_rim_annulus as path
import r938_match_the_two_wide_area_densities_by_positive_radial_and_angular_primitives_fixing_both_open_collars as mass
import r938_match_the_fermi_initial_metric_and_both_material_derivatives_of_the_full_wide_spatial_shoulder_rim as fermi
import r938_bound_access_to_both_rims_of_a_fixed_wide_annulus_through_its_intervening_closed_latitudes as separation
import r938_find_free_end_shortcuts_on_the_whole_wide_annulus_and_enclose_their_true_cartesian_lengths as shortcut
import r938_move_the_complete_wide_annulus_by_the_two_families_of_boundary_distances_and_a_whole_second_derivative_budget as distance_fit
import r938_build_the_full_wide_annulus_from_two_registered_families_of_rolling_ball_centers_and_a_smooth_convex_support as hull
import r938_check_all_pairs_of_rolling_centers_on_both_complete_finite_wide_rims_in_the_same_physical_pose as checker
import r938_recover_the_proper_radial_speed_and_curvature_of_the_area_and_circumference_clock_on_each_wide_world as clock
from scipy.interpolate import BPoly
core=angular.core;body=core.body;fit=parent.fit;sphere=parent.sphere
def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='enter',old_green_integrations=0,old_spatial_directions=0,old_world_amplitudes=0,old_height_programs=0,old_material_solves=0,old_disk_comparisons=0,old_path_steps=0,stages=[],area_checks=[],branches=[],old_closed_latitudes=0,old_meridian_roots=0,old_meridian_amplitudes=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;f=out/'partial.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    def read(group,key):
        p=cfg[group][key];f=a.input/group/p['name'];s=f.read_bytes()
        if len(s)!=p['bytes'] or hashlib.sha256(s).hexdigest()!=p['sha256']:raise ValueError('Changed input '+key)
        if f.suffix=='.json':return json.loads(s)
        with np.load(f,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def dump(name,state):
        f=out/name;f.write_text(json.dumps(state,separators=(',',':'),allow_nan=False)+'\n')
        v=f.read_bytes();return dict(name=name,bytes=len(v),sha256=hashlib.sha256(v).hexdigest())


    try:
        ctx.prec=144;save()
        net=read('wide_network','summary');state=read('wide_network','selected')
        seed=read('coupled','selected');previous=read('coupled','summary')
        metric=read('new_metric','selected');pr=read('new_metric','summary')
        edge=read('chart','definition');canonical=read('canonical','summary')
        if (net['status']!='complete' or net['new_lp']!=5 or net['new_trials']!=20 or
            net['accepted']!=5 or net['selected']!=cfg['wide_network']['selected'] or
            net['seed']!=cfg['coupled']['selected'] or previous['selected']!=net['seed']
            or net['metric']!=cfg['new_metric']['selected']
            or net['certificates'][-1]['opposite_rim_lower']['relative_error_lower']<.007):
            raise ValueError('Different paid complete physical objects')
        L=F(metric['length']);Rq=F(canonical['radius']);R=float(Rq);b=R/5;lam=float(F(str(seed['flow_lambda'])))
        hard,_,_=parent.endpoints(edge,canonical['pole_height'],o['boundary_samples'])
        low=bound.Position(seed['x'],L,seed['nodes']);old=bound.Position(state['x'],L,state['nodes'])
        if not np.array_equal(low.x,old.x) or not np.array_equal(low.nodes[[0,-1]],old.nodes[[0,-1]]):
            raise ValueError('Different registered finite hard boundary data')
        for i,side in ((0,'original_left'),(-1,'original_right')):
            q=edge[side]
            if np.max(abs(old.nodes[i,:,:q.shape[1]]-q))>1e-14:raise ValueError('Different wide source rim')
        cz=seed['labels']
        labelbase=bound.Position(seed['label_domain'],L,np.zeros((len(seed['label_domain']),3,1,3),complex))
        reg=core.Labels(body.Basis(labelbase,seed['label_knots'],int(seed['label_frequency'])),int(seed['label_modes']))
        if reg.guard(cz)!=previous['label_guard']:raise ValueError('Different fixed material labels')
        doc.update(status='running',old_network_programs=0,old_network_amplitudes=0,old_fermi_developments=0,
            old_rim_distance_enclosures=0,world_reference=net['selected'],
            low_contact=net['seed'],fixed_metric=net['metric'],radius_of_origin=str(Rq),
            measured_Gauss_boundary_data=net['actual_hard_gauss_charts'],rolling_support=[],world_trials=[],closed_worlds=[],
            new_Cauchy_steps=0,new_programs=0,old_label_fits=0,held=[])
        save()
        radii=[Rq/5,F(str(canonical['pole_height']))/5,F(o['smaller_radius'])]
        for radius in radii:
            rec=dict(radius=str(radius),rows=[]);doc['rolling_support'].append(rec);save()
            for n in o['support_resolutions']:
                z=checker.test(old,n,radius,o['separated_angle']);rec['rows'].append(z);save()
                if z['all_circle_supports_proved'] or z['actual_incompatible_centers']:break
        lay=[]
        common=distance_fit.space(old,o['broad_knots'],o['broad_frequency'])
        for i,(nx,nu,dx,du) in enumerate(o['grids']):
            x=arc.radial_watch(old.x,np.unique(np.r_[0.,1.,(np.arange(nx)+dx)/nx]),o['watch_levels'][i])
            if i==2:u=np.unique(np.r_[o['witness_u'],2*np.pi*(np.arange(nu)+du)/nu])
            else:u=np.unique(np.r_[0,np.pi/2,abs(np.pi-o['witness_u']),(np.arange(nu)+du)*np.pi/(2*nu)])
            lay.append((x,u,parent.model(metric,pr,x),angular.Registered(x,u,common,reg,cz)))
        def info(g):return dict(**fit.summary(g),azimuth=g['az'],flow=g['transverse'])
        def actual(Z,i):
            x,u,p,registration=lay[i];W=registration.field(Z);D=Z.field(x,u)
            return [info(angular.complete(fit.geometry(F,*p,hard,b),Z,R,lam)) for F in (W,D)],W,D
        def archive(Z,name):
            c=dict(state);c.update(nodes=Z.nodes,x=Z.x,rolling_support_parent=net['selected']['sha256'])
            return parent.save_npz(out,name+'.npz',**c)
        def canonical_clock(Z,n):
            x=np.unique(np.r_[Z.x,np.linspace(0,1,o['clock_radial']),
                *[Z.x[:-1]+f*np.diff(Z.x) for f in (.211324865405187,.5,.788675134594813)]])
            table,details=clock.read(Z,x,n)
            # Independent node-based area and width estimates; this defines a
            # rotating comparison on the open annulus, with endpoint matching reported.
            details['sampled_total_proper_width']=float(np.trapezoid(table[:,3],x)*float(L))
            details['sampled_total_area']=float(2*np.pi*np.trapezoid(table[:,0]*table[:,3],x)*float(L))
            return x,table,details
        for tag,Z in [('low_contact',low),('distance_world',old)]:
            _,_,z=canonical_clock(Z,o['clock_base_angles'])
            doc.setdefault('new_baseline_circumference_area_comparisons',[]).append(dict(tag=tag,clock=z));save()
        fine=bound.TrigTable(o['certificate_angles'][-1],len(old.modes))
        def trial(Z,record):
            doc['world_trials'].append(record);save()
            p=bound.proof(Z,fine,lam,Rq);record['complete_graph']=p
            record['endpoint_six_discrepancies']=[float(np.max(np.sum(abs(Z.nodes[[0,-1],i]-old.nodes[[0,-1],i])*
                                                    Z.modes[None,:,None]**j,axis=1))) for i,j in bound.ORD]
            try:
                g=[actual(Z,i)[0] for i in (0,1)]
                curvature=max(v['curvature'] for m in g for v in m)
                balls=[max(v['penetration'] for row in g for m in row for v in m['ball_witnesses'] if v['sign']==s) for s in (-1,1)]
                shape_error=max(a[0]['relative_metric'] for a in g)
                network=distance_fit.BoundaryDistances(Z,*o['hull_network']).values()
                width=float(network.max()-network.min())
                score=(b*curvature+8*sum(balls)+1.5*width+.18*shape_error)
                record.update(actual=g,curvature=curvature,balls=balls,relative_metric=shape_error,
                    polygonal_width_spread=width,score=score)
                save();return score
            except (ArithmeticError,ValueError,np.linalg.LinAlgError,FloatingPointError) as err:
                record['unresolved_actual_world']=repr(err);save();return None
        n=o['support_angles'];u=np.arange(n)*2*np.pi/n;previous_sources={}
        if n<2*len(old.modes)+2:raise ValueError('Unresolved original angular bandwidth')
        pure=[];admitted=[]
        for num,(radius_id,tau,width) in enumerate(o['support_recipes']):
            rq=radii[radius_id];r=float(rq);key=(r,tau)
            if key not in previous_sources:
                first=next((v for k,v in previous_sources.items() if k[0]==r),None)
                src=hull.ConvexSource(old,u,r,tau,o['entrance_turn'],o,first);previous_sources[key]=src
                if first is None:
                    src.center_file=parent.save_npz(out,'ordered-wide-support-centers-%d.npz'%radius_id,
                        C=src.centers,original_u=u,N=np.stack([q.normal for q in src.rims]),radius=r,turn=o['entrance_turn'])
                else:src.center_file=first.center_file
            else:src=previous_sources[key]
            Z=src.position(old,width,o['support_modes'],o)
            row=dict(kind='complete_support_source',index=num,auxiliary_radius=str(rq),temperature=tau,
                extension_width=width,support=dict(src.sr),center_data=src.center_file)
            score=trial(Z,row)
            if score is not None:
                pure.append((score,num,Z))
                if row['complete_graph']['graph'] and row['complete_graph']['within_ball']:admitted.append((score,num,Z))
        if pure:
            pure.sort(key=lambda z:z[0]);_,j,best=pure[0]
            doc['best_pure_for_comparison']=archive(best,'best-complete-direct-rolling-center-world')
            doc['best_pure_index']=j
            try:
                _,_,dk=canonical_clock(best,o['clock_base_angles']);doc['best_pure_clock']=dk
                zg,_,_=actual(best,2);doc['best_pure_independent']=zg
            except (ArithmeticError,ValueError,np.linalg.LinAlgError,FloatingPointError) as exc:
                doc['unresolved_pure_refinement']=repr(exc)
            save()
            for baseidx,rank,rate in o['hull_mix']:
                base=(low,old)[baseidx];_,number,raw=pure[min(rank,len(pure)-1)]
                Z=bound.Position(base.x,L,base.nodes+rate*(raw.nodes-base.nodes))
                if not np.array_equal(Z.nodes[[0,-1]],base.nodes[[0,-1]]):raise ValueError('Mixed hard traces changed')
                row=dict(kind='physical_interpolation',base=baseidx,pure_index=number,fraction=rate)
                score=trial(Z,row)
                if score is not None and row['complete_graph']['graph'] and row['complete_graph']['within_ball']:
                    admitted.append((score,len(doc['world_trials'])-1,Z))
        if not admitted:
            doc.update(status='complete_without_admitted_new_world',selected=None);save();return
        admitted.sort(key=lambda z:z[0]);_,num,Y=admitted[0];best=archive(Y,'selected-complete-hull-shoulder-smyth-position')
        doc.update(selected=best,selected_trial=num);save()
        for k,n in enumerate(o['final_clock_angles']):
            x,tab,details=canonical_clock(Y,n);f=parent.save_npz(out,'whole-window-clock-%d.npz'%n,x=x,
                    P=tab[:,0],Pt=tab[:,1],Ptt=tab[:,2],lapse=tab[:,3],lapse_t=tab[:,4],K=tab[:,5],error=tab[:,6])
            doc['closed_worlds'].append(dict(clock=details,file=f));save()
        doc['area_and_bands_frozen_target']=capacity.bounds(Y,metric,pr,F(o['area_epsilon']),o['directed_area']);save()
        P=shortcut.Paths(Y,o['free_breaks'],o['path_orders'][1]);v=P.locate(o['network_held_starts'],o['held_iterations'])
        up=shortcut.length_upper(Y,P.breaks,v[0]['angle'],o['path_subdivisions'])
        doc['new_actual_access']=dict(crossing=up,opposite=separation.audit(Y,o['separating_rings'],o['cut_angle_cells'][-1],up['upper']),
                lengths=[q['length'] for q in v])
        for i,(x,u,p,reg) in enumerate(lay):
            z,W,D=actual(Y,i);fp=parent.save_npz(out,'rolling-center-world-and-material-%d.npz'%i,
                x=x,u=u,registered=W,native=D,A=p[0],Q=p[1],K=p[2])
            doc['held'].append(dict(file=fp,registered=z[0],native=z[1]));save()
        doc.update(status='complete',scope='The support body before projection and end matching has radius tensor at least the chosen auxiliary rolling radius. The finite original-world positions, endpoint six jets, graph, both orders of physical normal contact, through distances, and both metric readings are measured separately. The adaptively selected free open-annulus clock uses its own P and proper lapse; no global extension on the two original fixed donors or fixed-metric refinement is asserted.');save()
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
