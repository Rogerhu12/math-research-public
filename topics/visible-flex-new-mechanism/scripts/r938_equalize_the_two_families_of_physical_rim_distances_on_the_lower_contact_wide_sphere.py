"""Restore the actual low-contact sphere and fit its world position to two complete directed distance families."""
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
        earlier=read('wide_fermi','summary')
        seed=read('coupled','selected');coupled=read('coupled','summary')
        metric=read('new_metric','selected');pr=read('new_metric','summary')
        edge=read('chart','definition');canonical=read('canonical','summary')
        if (earlier['status']!='complete' or earlier['selected']!=cfg['wide_fermi']['chosen_identity']
                or earlier['low_contact']!=cfg['coupled']['selected'] or
                earlier['selected_rim_access']['relative_error_lower']<=.09 or
                coupled['selected']!=cfg['coupled']['selected'] or coupled['metric']!=cfg['new_metric']['selected']):
            raise ValueError('Changed rejected Fermi world or low-contact donor')
        L=F(metric['length']);Rq=F(canonical['radius']);R=float(Rq);b=R/5;lam=float(F(str(seed['flow_lambda'])))
        hard,_,_=parent.endpoints(edge,canonical['pole_height'],o['boundary_samples'])
        Y=bound.Position(seed['x'],L,seed['nodes']);original=Y
        for i,side in ((0,'original_left'),(-1,'original_right')):
            r=edge[side]
            if np.max(abs(Y.nodes[i,:,:r.shape[1]]-r))>1e-14:raise ValueError('Different hard ring')
        cz=seed['labels']
        labelbase=bound.Position(seed['label_domain'],L,np.zeros((len(seed['label_domain']),3,1,3),complex))
        reg=core.Labels(body.Basis(labelbase,seed['label_knots'],int(seed['label_frequency'])),int(seed['label_modes']))
        if reg.guard(cz)!=coupled['label_guard']:raise ValueError('Changed harmonic registration')
        doc.update(status='running',old_fermi_developments=0,old_cauchy_joins=0,old_area_directions=0,
            old_equal_area_iterations=0,prior_world_exclusions_recomputed=0,seed=cfg['coupled']['selected'],
            metric=cfg['new_metric']['selected'],reference_diameter_radius=b,stages=[],held=[],certificates=[],
            new_lp=0,new_trials=0,accepted=0)
        def gauss_rings(n):
            u=np.arange(n)*2*np.pi/n;X,T,U,A,M,D=Y.field([0.,1.],u)
            cross=np.cross(U,T);ar=np.linalg.norm(cross,axis=-1);N=cross/ar[...,None]
            B=np.cross(D,T)+np.cross(U,M)
            Nu=(B-np.sum(B*N,axis=-1)[...,None]*N)/ar[...,None]
            hor2=np.sum(N[...,:2]**2,axis=-1)
            if min(hor2.ravel())<1e-12:return dict(samples=n,minimum_horizontal_squared=float(hor2.min()))
            az=(N[...,0]*Nu[...,1]-N[...,1]*Nu[...,0])/hor2
            theta=np.unwrap(np.arctan2(N[...,1],N[...,0]),axis=1)
            winding=[int(round((theta[i,-1]-theta[i,0])/(2*np.pi))) for i in range(2)]
            d=dict(samples=n,minimum_horizontal_squared=float(hor2.min()),minimum_azimuth_derivative=az.min(axis=1).tolist(),
                maximum_azimuth_derivative=az.max(axis=1).tolist(),winding=winding,
                spherical_means=(N[...,2]*az).mean(axis=1).tolist(),maximum_normal_angular_speed=np.linalg.norm(Nu,axis=-1).max(axis=1).tolist(),
                normal_z_range=np.column_stack([N[...,2].min(axis=1),N[...,2].max(axis=1)]).tolist())
            if min(az.ravel())>0 and winding==[1,1]:
                z=[]
                for i in range(2):
                    a0=theta[i,0];v=(u-a0)%(2*np.pi)+a0
                    z.append(np.interp(v,np.r_[theta[i],a0+2*np.pi],np.r_[N[i,:,2],N[i,0,2]]))
                dz=z[1]-z[0]
                d['matched_longitude_height_gap']=[float(dz.min()),float(dz.max())]
                d['minimum_gap_longitude']=float(u[dz.argmin()])
            return d
        doc['actual_hard_gauss_charts']=[gauss_rings(n) for n in o['hard_gauss_counts']];save()
        lay=[]
        for i,(nx,nu,dx,du) in enumerate(o['grids']):
            x=arc.radial_watch(Y.x,np.unique(np.r_[0.,1.,(np.arange(nx)+dx)/nx]),o['watch_levels'][i])
            if i==2:u=np.unique(np.r_[o['witness_u'],2*np.pi*(np.arange(nu)+du)/nu])
            else:u=np.unique(np.r_[0,np.pi/2,abs(np.pi-o['witness_u']),(np.arange(nu)+du)*np.pi/(2*nu)])
            lay.append((x,u,parent.model(metric,pr,x)))
        def sp(Z):return distance_fit.space(Z,o['broad_knots'],o['broad_frequency'])
        registers=[angular.Registered(x,u,sp(Y),reg,cz) for x,u,_ in lay]
        def geometry(Z,i,regflag):
            x,u,p=lay[i];W=registers[i].field(Z) if regflag else Z.field(x,u)
            return angular.complete(fit.geometry(W,*p,hard,b),Z,R,lam)
        def compact(g):return dict(**fit.summary(g),azimuth=g['az'],flow=g['transverse'])
        def complete(Z,ids):
            return [[geometry(Z,i,r) for r in (True,False)] for i in ids]
        def measures(geom,net):
            v=net.values()
            allg=[z for row in geom for z in row]
            return np.array([(v.max()-v.min())/(2*o['distance_unit']),
                b*max(g['curvature'].max() for g in allg)-1,*
                [max(p['penetration'] for g in allg for p in g['balls'] if p['sign']==sg)/o['ball_scale'] for sg in (-1,1)],
                max(p[0]['metric'].max() for p in geom)])
        def cert(Z):return bound.proof(Z,bound.TrigTable(o['certificate_angles'][-1],len(Y.modes)),lam,Rq)
        def archive(Z,name):
            c=dict(seed);c.update(nodes=Z.nodes,network_parent=cfg['coupled']['selected']['sha256'])
            return parent.save_npz(out,name+'.npz',**c)
        def true_access(Z,tag):
            P=shortcut.Paths(Z,o['free_breaks'],o['path_orders'][1])
            rr=P.locate(o['network_held_starts'],o['held_iterations'])
            upper=shortcut.length_upper(Z,P.breaks,rr[0]['angle'],o['path_subdivisions'])
            info=dict(branch=tag,searches=rr,path_certificate=upper,breaks=P.breaks.tolist(),
                      opposite_rim_lower=separation.audit(Z,o['separating_rings'],o['cut_angle_cells'][-1],upper['upper']))
            doc['certificates'].append(info);save()
        true_access(original,'original_low_contact')
        basecap=cert(Y);doc['original_graph_certificate']=basecap
        if not (basecap['graph'] and basecap['within_ball']):raise ValueError('Original spatial graph guard failed')
        for k,weight in enumerate(o['network_weights']):
            S=sp(Y);network=distance_fit.BoundaryDistances(Y,*o['work_network']);G=complete(Y,(0,1))
            baseline=measures(G,network);read=network.summary();systems=[]
            for i in (0,1):
                x,u,_=lay[i]
                systems.append(body.active(G[i][1],x,u,hard,R,b,lam,S,o))
                systems.append(body.active(G[i][0],x,u,hard,R,b,lam,registers[i],o))
            delta,report=distance_fit.propose(S,network,systems,o['continuous_trust'],weight,o)
            doc['new_lp']+=1
            info=dict(step=k,chosen=False,model=report,initial=baseline.tolist(),weights=weight,
                two_directed_distance_families=read,trials=[])
            doc['stages'].append(info);save()
            if delta is None:continue
            info['direction']=parent.save_npz(out,'rim-distance-direction-%02d.npz'%k,delta=delta,
                base_nodes=Y.nodes,base_x=Y.x,knots=np.unique(S.R.t));save()
            directionscore=lambda m:float(np.dot(weight,m))
            best=None
            for rate in o['network_rates']:
                V=S.field(rate*delta)
                if not np.array_equal(V.nodes[[0,-1]],original.nodes[[0,-1]]):raise ValueError('Moved a hard primary jet')
                test=distance_fit.BoundaryDistances(V,*o['work_network']);g=complete(V,(0,1))
                v=measures(g,test);score=directionscore(v);doc['new_trials']+=1
                row=dict(rate=rate,metrics=v.tolist(),score=score,physical=[[compact(q) for q in a] for a in g],
                    left_right_ranges=[[float(q.min()),float(q.max())] for q,_ in test.records])
                info['trials'].append(row)
                if score<directionscore(baseline)-o['gain'] and (best is None or score<best[0]):
                    p=cert(V);row['certificate']=p
                    if p['graph'] and p['within_ball']:best=score,V,row
                save()
            if best is not None:
                _,Y,row=best;doc['accepted']+=1;info.update(chosen=True,rate=row['rate'],
                    state=archive(Y,'whole-wide-distance-state-%02d'%k))
            save()
        doc['selected']=(archive(Y,'selected-complete-rim-distance-world') if doc['accepted'] else cfg['coupled']['selected'])
        doc['whole_graph']=cert(Y);save()
        if doc['accepted']:true_access(Y,'selected')
        finer=distance_fit.BoundaryDistances(Y,*o['fine_network']);doc['fine_distance_ranges']=finer.summary()
        doc['endpoint_primary_differences']=[float(np.max(np.sum(abs(Y.nodes[[0,-1],i]-original.nodes[[0,-1],i])*
            Y.modes[None,:,None]**j,axis=1))) for i,j in bound.ORD]
        doc['bands_and_area']=capacity.bounds(Y,metric,pr,F(o['area_epsilon']),o['directed_area']);save()
        for i,(x,u,p) in enumerate(lay):
            g=complete(Y,(i,))[0]
            f=parent.save_npz(out,'wide-network-material-world-%d.npz'%i,x=x,u=u,
                material=registers[i].field(Y),world=Y.field(x,u),A=p[0],Q=p[1],K=p[2])
            doc['held'].append(dict(file=f,material=compact(g[0]),world=compact(g[1])));save()
        doc.update(status='complete',scope='The two graph distance families are polygonal design objectives, separately sampled from both hard boundaries. The rigorously enclosed far-boundary lower and the true free-end path upper measure the metric-independent obstruction. The optional midpoint proper width in the LP is a scalar design variable, without changing the frozen comparison in the physical Gram output. The two radii of the induced tangent columns, both contacts and the final registered comparisons are measured on the same clamped spatial field. The Fourier-Bernstein physical trust constraint is computed in ordinary arithmetic, separately from the outward graph and path certificates.');save()
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
