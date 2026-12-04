"""Use the actual compatible left Cauchy annulus, complete both hard rims and bound the distance through physical separating circles."""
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
        receipt=read('band','summary');root=read('area_root','selected');r0=read('area_root','summary')
        seed=read('coupled','selected');coupled=read('coupled','summary')
        metric=read('new_metric','selected');pr=read('new_metric','summary');edge=read('chart','definition');canonical=read('canonical','summary')
        if (receipt['status']!='complete' or receipt['physical_seed']!=cfg['area_root']['selected']
                or receipt['new_directions']!=3 or receipt['new_candidates']!=9 or any(v['accepted'] for v in receipt['stages'])
                or r0['selected']!=cfg['area_root']['selected'] or r0['chosen_density_fraction']!=0
                or cfg['coupled']['selected']!=coupled['selected'] or coupled['metric']!=cfg['new_metric']['selected']):
            raise ValueError('Changed two physical inputs or their actual shortest competitor')
        U=min(v['upper'] for v in receipt['paths'][0]['certificates'])
        L=F(metric['length']);Rq=F(canonical['radius']);R=float(Rq);b=R/5;lam=float(F(str(seed['flow_lambda'])))
        ref=green.Metric(metric,pr);hard,_,_=parent.endpoints(edge,canonical['pole_height'],o['boundary_samples'])
        originals=[bound.Position(root['x'],L,root['nodes']),bound.Position(seed['x'],L,seed['nodes'])]
        Y=originals[0]
        if not np.array_equal(Y.x,originals[1].x) or not np.array_equal(Y.nodes[[0,-1]],originals[1].nodes[[0,-1]]):
            raise ValueError('Different two actual hard circles')
        for i,side in ((0,'original_left'),(-1,'original_right')):
            r=edge[side];err=np.max(abs(Y.nodes[i,:,:r.shape[1]]-r))
            if err>1e-14:raise ValueError('The full rim primary traces changed')
        if not np.array_equal(root['labels'],seed['labels']):raise ValueError('Different inherited harmonic registrations')
        labelbase=bound.Position(seed['label_domain'],L,np.zeros((len(seed['label_domain']),3,1,3),complex))
        layer=body.Basis(labelbase,seed['label_knots'],int(seed['label_frequency']));reg=core.Labels(layer,int(seed['label_modes']));cz=seed['labels']
        if reg.guard(cz)!=coupled['label_guard']:raise ValueError('Different harmonic material chart')
        doc.update(metric=cfg['new_metric']['selected'],area_root=cfg['area_root']['selected'],low_contact=cfg['coupled']['selected'],
            fixed_world_access=[],developments=[],new_positions=[],held=[],old_band_directions=0,old_band_trials=0,old_free_path_optimizations=0,
            prior_actual_path_upper=U,normal_ball_radius=b);save()
        resume=read('interrupted','summary')
        if (resume['area_root']!=cfg['area_root']['selected'] or resume['status']!='partial'
                or 'Even grid resolving all finite rim harmonics' not in resume.get('error','')
                or resume['developments'] or resume['new_positions']
                or [v['angle_cells_per_quarter'] for v in resume['fixed_world_access']]!=o['cut_angle_cells']
                or any(v['path_upper']!=U for v in resume['fixed_world_access'])):
            raise ValueError('Wrong paid access-to-rim checkpoint')
        doc.update(fixed_world_access=resume['fixed_world_access'],reused_hard_rim_enclosures=2,
                   new_initial_access_to_rim_enclosures=0,retained_complex_modes=len(Y.modes))
        save()
        deg=len(Y.modes);raw=[];forms=[];raw_extent=[];metadata=[]
        smallest=1<<(2*len(Y.modes)+1).bit_length()
        for multiple,ratio,h in o['cauchy_resolutions']:
            ngrid=smallest*multiple
            kernel=fermi.Compatible(Y,ref,ngrid,o);end=kernel.negative_extent(o['cauchy_limit'])
            doc['developments'].append(dict(ngrid=ngrid,negative_numerical_extent=end,hard=kernel.hard));save()
            if end<=o['minimum_extent']:doc.update(status='complete_without_a_negative_open_circle',selected=None);save();return
            # The angularly varying Fermi change may shift a point slightly in physical time.
            nodes=np.unique(np.r_[0.,Y.x[(Y.x>0)&(Y.x<end)],np.linspace(0,end*(1-2e-9),o['cauchy_nodes']),end])
            # Avoid ratios from near-duplicate radial nodes in the actual built position.
            xs=[0.]
            for a0 in nodes[1:]:
                if a0-xs[-1]>=max(1.5e-4,end/(6*o['cauchy_nodes'])):xs.append(float(a0))
            if xs[-1]<end-1e-10 and len(xs)>1:xs[-1]=end
            xx=np.array(xs);values,report=kernel.develop(xx,ratio,h)
            info=doc['developments'][-1];info.update(report)
            if len(values)<3:doc.update(status='complete_without_resolved_negative_band',selected=None);save();return
            t=xx[:len(values)];data=np.zeros((len(t)+1,3,deg,3),complex);data[:-1]=values
            pre=bound.Position(np.r_[t,1.],L,data)
            info['state']=parent.save_npz(out,'compatible-shoulder-%d.npz'%ngrid,x=t,nodes=values,radial_label=kernel.tc,
                  angular_label=kernel.uc,fermi_radius=kernel.Pcorr,material_angles=kernel.u)
            raw.append(pre);raw_extent.append(float(t[-1]));forms.append(kernel);save()
        end=min(raw_extent)
        permitted=.88*end
        if permitted<=o['minimum_extent']:doc.update(status='complete_without_a_common_resolved_band',selected=None);save();return
        # Output the same physical material t,u for both independent developments.
        xs0=np.linspace(0.,permitted,17);comparisons=[]
        for a0 in xs0:
            ja,da=forms[0].relabel(raw[0],a0,raw_extent[0]);jb,db=forms[1].relabel(raw[1],a0,raw_extent[1])
            bb=[]
            for i,j in bound.ORD:bb.append(float(np.linalg.norm(np.sum(abs(ja[i]-jb[i])*Y.modes[:,None]**j,axis=0))))
            comparisons.append(dict(x=float(a0),six_discrepancies=bb,coarse=da,fine=db))
        doc['independent_material_comparisons']=comparisons;save()
        def primary(Z,xx):
            rows=np.stack([(Z.re(xx,nu=i)+1j*Z.im(xx,nu=i))/float(L)**i for i in range(3)],axis=1)
            for i,t in enumerate(xx):
                ix=np.searchsorted(Z.x,t)
                if ix<len(Z.x) and t==Z.x[ix]:rows[i]=Z.nodes[ix]
            return rows
        def field(which,frac,width):
            Z=originals[which];e=float(frac*permitted);win=float(width);stop=min(.972,e+win)
            # Preserve the original radial knots everywhere; introduce only well-separated
            # new ones on the Cauchy piece and at the end of its clamped extension.
            old=Z.x;cut=[v for v in old if v>0 and v<=e]
            if cut and cut[-1]>=.75*e:e=float(cut[-1])
            elif np.min(abs(old-e))<.0003:e=float(old[np.argmin(abs(old-e))])
            if e<o['minimum_extent']:return None
            extra=[e]
            if np.min(abs(old-stop))<.0003:stop=float(old[np.argmin(abs(old-stop))])
            extra.append(stop)
            for v in np.linspace(0,e,10)[1:-1]:
                if min(np.min(abs(old-v)),np.min(abs(np.array(extra)-v)))>.00035:extra.append(float(v))
            grid=np.unique(np.r_[old,extra]);pgrid=grid[grid<=e];rr=primary(Z,grid);maxerr=0.;minjac=1.;dn=0.
            for j,t in enumerate(pgrid):
                v,stats=forms[1].relabel(raw[1],t,raw_extent[1]);rr[j]=v
                maxerr=max(maxerr,stats['relative_intrinsic_collar_error']);minjac=min(minjac,stats['minimum_material_jacobian'])
                if t==0:
                    dn=float(np.max(abs(v-Z.nodes[0])));rr[j]=Z.nodes[0]
            idx=len(pgrid)-1;u=rr[idx]-primary(Z,np.array([e]))[0]
            # Three physical derivative traces at e decay to zero over a long radial
            # interval. The exterior field is the original complete actual position.
            right=grid[(grid>e)&(grid<stop)]
            if len(right):
                c=BPoly.from_derivatives([0.,float(L)*(stop-e)],[u,np.zeros_like(u)])
                t=float(L)*(right-e);a=np.stack([c(t,nu=i) for i in range(3)],axis=1)
                rr[(grid>e)&(grid<stop)]+=a
            H=bound.Position(grid,L,rr);info=dict(base=which,physical_cauchy_extent=float(L)*e,normalized_cauchy_extent=e,
                normalized_extension_end=stop,clamped_first_primary_adjustment=dn,minimum_measured_label_jacobian=minjac,
                sampled_nonrotational_intrinsic_error=maxerr,full_end_differences=np.max(abs(H.nodes[[0,-1]]-Y.nodes[[0,-1]])).item())
            if info['full_end_differences']!=0:raise ValueError('Hard boundary changed')
            return H,info
        lay=[]
        for i,(nx,nu,dx,du) in enumerate(o['grids']):
            x=arc.radial_watch(Y.x,np.unique(np.r_[0.,1.,(np.arange(nx)+dx)/nx]),o['watch_levels'][i])
            x=np.unique(np.r_[x,xs0,xs0/2])
            if i==2:u=np.unique(np.r_[o['witness_u'],2*np.pi*(np.arange(nu)+du)/nu])
            else:u=np.unique(np.r_[0,np.pi/2,abs(np.pi-o['witness_u']),(np.arange(nu)+du)*np.pi/(2*nu)])
            lay.append((x,u,parent.model(metric,pr,x)))
        ctl=arc.Shape(Y,o['joint_shape_knots'],o['joint_frequency'],int(seed['shape_stop']))
        rr=[angular.Registered(x,u,ctl,reg,cz) for x,u,_ in lay]
        def actual(Z,i):
            x,u,p=lay[i];W=rr[i].field(Z);N=Z.field(x,u)
            gg=[angular.complete(fit.geometry(J,*p,hard,b),Z,R,lam) for J in (W,N)]
            return [dict(**fit.summary(g),azimuth=g['az'],flow=g['transverse']) for g in gg],W,N
        def proof(Z):return bound.proof(Z,bound.TrigTable(o['certificate_angles'][-1],deg),lam,Rq)
        def archive(Z,tag):
            c=dict(root);c.update(x=Z.x,nodes=Z.nodes,negative_cauchy_parent=cfg['coupled']['selected']['sha256'],
                original_shape_domain=Y.x,shape_stop=int(np.argmin(abs(Z.x-Y.x[int(seed['shape_stop'])]))))
            return parent.save_npz(out,tag+'.npz',**c)
        best=None
        for j,(which,frac,width) in enumerate(o['negative_joins']):
            candidate=field(which,frac,width)
            if candidate is None:continue
            H,z=candidate;doc['new_positions'].append(z)
            re=[actual(H,i)[0] for i in (0,1)]
            z['actual_two_layouts']=re
            g=max(p[0]['relative_metric'] for p in re);cur=max(q['curvature'] for row in re for q in row)
            balls=[max(v['penetration'] for row in re for q in row for v in q['ball_witnesses'] if v['sign']==s) for s in (-1,1)]
            score=g+.9*(b*cur-1)+6*sum(balls)
            z.update(score=score,maximum_curvature=cur,maximum_penetrations=balls)
            if best is None or score<best[0]:
                pv=proof(H);z['graph_certificate']=pv
                if pv['graph'] and pv['within_ball']:
                    pos=archive(H,'admitted-complete-cauchy-%d'%j);z['file']=pos
                    best=(score,H,j,pos);doc['selected_so_far']=pos
            save()
        if best is None:doc.update(status='complete_without_admitted_clamped_world',selected=None);save();return
        _,H,j,pos=best;doc.update(selected=pos,selected_index=j);save()
        doc['directed_area']=capacity.bounds(H,metric,pr,F(o['area_epsilon']),o['directed_area'])
        P=shortcut.Paths(H,o['free_breaks'],o['path_orders'][1]);vv=P.locate(o['held_starts'],o['held_iterations'])
        a=vv[0];upper=shortcut.length_upper(H,P.breaks,a['angle'],o['path_subdivisions'])
        doc['new_shortcut']=dict(searches=vv,breaks=P.breaks.tolist(),certificate=upper)
        doc['selected_rim_access']=separation.audit(H,o['separating_rings'],o['cut_angle_cells'][-1],upper['upper']);save()
        for i,(x,u,p) in enumerate(lay):
            z,W,N=actual(H,i);f=parent.save_npz(out,'complete-cauchy-material-and-world-%d.npz'%i,x=x,u=u,registered=W,physical=N,A=p[0],Q=p[1],K=p[2])
            doc['held'].append(dict(file=f,material=z[0],world=z[1]));save()
        doc.update(status='complete',scope='The finite fields use the one returned wide shoulder and the repaired metric. The compact Fermi correction has its own angularly dependent metric and original material map. Outside its support the Cauchy law is the rotational one only where the developed solution reaches. Both rim jets of every finite assembled position were restored; the two spatial refinements, the actual Gram and curvature, the complete directed area and both sampled normal balls are independent checks.');save()
    except Exception as e:doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
