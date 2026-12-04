"""Fit bounded wide surfaces, both material labels and a new radial metric at the two physical donors."""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
import r938_join_both_actual_wide_donors_by_new_nonconvex_fixed_height_meridians_and_test_the_full_material_and_world_charts as old
import r938_preserve_the_two_registered_mirror_lengths_while_releasing_the_other_nonconvex_wide_sections as model
import r938_exchange_physical_curvature_short_registered_paths_and_two_moving_balls_on_the_mirror_length_manifold as fit
G=old.G;mat=old.mat

import r938_confine_the_high_angular_components_of_the_two_true_wide_rim_jets_to_short_physical_collars as cuttail
import r938_follow_the_true_perpendicular_meridians_and_their_jacobi_fields_between_both_wide_material_rims as geo
from r938_fit_the_actual_nonconvex_wide_world_with_just_two_equal_mirror_meridians_and_test_all_registered_offsets import meridians

import r938_register_the_wide_world_by_the_two_opposed_normal_fans_and_a_positive_physical_arclength_clock as dual
import r938_vary_the_true_cartesian_wide_surface_at_the_two_fan_labels_and_their_frozen_rotational_metric as metric
import r938_transport_both_wide_material_coordinates_and_the_world_tangents_on_the_frozen_two_fan_metric as relabel
import r938_differentiate_the_actual_reflected_wide_diameter_inside_the_curvature_and_both_rolling_ball_budgets as budget
import r938_differentiate_the_entire_registered_wide_normal_geodesic_and_its_jacobi_field_under_a_physical_shape_change as tangent
import r938_exchange_the_true_focal_width_against_curvature_and_two_moving_ball_contacts_of_the_wide_surface as exchange
import r938_vary_the_actual_nonround_wide_polar_disk_and_the_full_nonconvex_annulus_with_one_common_mirror_clock as joint

import r938_bound_the_complete_wide_surface_by_an_origin_ball_with_a_positive_horizontal_radius_and_two_unchanged_hard_rims as shape
import r938_optimize_the_curvature_and_two_rolling_ball_contacts_of_a_bounded_wide_surface_on_the_registered_metric as solve
import r938_bound_wide_distances_to_an_entire_hard_rim_through_ordered_world_heights_and_actual_short_chord_chains as path

import r938_choose_the_inverse_radial_lapse_and_material_radius_under_two_separate_full_bernstein_gauss_cones as clocks
import r938_move_the_complete_wide_surface_inward_and_outward_independently_while_changing_its_two_material_labels as new

class CapRays(joint.Physical):
    def __init__(self,space,p,n):
        self.space=space;self.coef=p;self.world=space.world;self.base_reader=joint.Physical(space.world,n)
    def field(self,x,phi):
        return self.space.field(x,phi,self.coef,self.base_reader)
    def single(self,x,phi):
        return self.field(np.full_like(phi,x),phi)

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    d=dict(status='restoring the moving disk and nonconvex annulus',stages=[],charts=[],old_LPs=0,old_line_trials=0)
    def save():
        d['inner_ns']=time.perf_counter_ns()-start;old.geom.write_json(out/'summary.json',d)
    def load(g,k):
        q=cfg[g][k];p=a.input/g/q['name'];b=p.read_bytes()
        assert len(b)==q['bytes'] and hashlib.sha256(b).hexdigest()==q['sha256']
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def file(name,**arrays):
        p=out/name;np.savez_compressed(p,**arrays);b=p.read_bytes();return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        prev=load('equal_sections','summary');rec=prev['worlds'][2];assert rec['status']=='complete' and rec['proposal']['bump']==1
        D=load('port','selected')
        _,hard=old.parent.physical.setup(o,load('prior','physical'),load('prior','coordinates'),D,load('left','field'),load('left','summary'),load('disk','state'))
        left=hard[0].hard;cc=load('shape','rim');S,H,cut=[float(cc[k]) for k in ('S','H','cut')];L=o['material_length'];r=o['design_reach'];o['necessary_reach']=H/5
        pick=rec['proposal'];h,axis=o['radial_graph_poles'][pick['port']]
        cap=(S,H,cut,h,int(axis),L);lo=o['true_material_strips'];hi=1-lo;P=G.Port(left,lo);Q=G.Port(None,hi,cap)
        b,w=np.polynomial.legendre.leggauss(o['hard_collar_order']);t=lo*(1+b)/2;w=lo*w/2
        edges=[(G.Port(left,x),a) for x,a in zip(t,w)]+[(G.Port(None,1-x,cap),a) for x,a in zip(t,w)]
        seed=G.World(P,Q,G.Bump(*o['controlled_accelerations'][pick['bump']]),False,pick['length'],o['section_order'],edges,pick['end_width'])
        prevnew=load('rim_tail','summary');assert prevnew['status']=='complete' and len(prevnew['stages'])==6
        sc=prevnew['selected_collar'];recipe=(sc['degree'],sc['width'],sc['amplitude_release'])
        factory=joint.Donors(seed,(S,H,cut,axis,L,lo),recipe,o)
        physctl=load('registered','controls');newlabel=load('diameter','controls')
        assert load('registered','summary')['status']=='complete' and load('diameter','summary')['status']=='complete'
        h=float(physctl['h']);params=physctl['parameters'];labels=newlabel['labels'].copy()
        assert float(newlabel['h'])==h
        space0=tangent.Interior(factory.family(h),o['additional_knots'],o['additional_degree'])
        world=tangent.World(space0,params);z=load('registered','clock');ref=z['reference']
        chart=relabel.restore(world,o,z);lab=relabel.Labels(o['label_knots'],o['label_degree'])
        c=load('registered','physical');x=c['x'][::16];phi=c['phi'][::22]
        replay=np.max(abs(world.evaluate(x,phi)[0]-c['six'][:,::16,::22]),axis=(1,2,3))
        assert max(replay)<1e-8 and lab.bound(labels)[0]<o['label_operator_bound']
        d.update(parent_spatial_replay=replay.tolist(),initial_label_domain=lab.bound(labels),recipes=[],
                 parent_spatial_run=cfg['registered']['run'],parent_label_run=cfg['diameter']['run']);save()
        edges=clocks.Edges(load('analytic_metric','selected'),load('analytic_metric','summary'),L,S,cut)
        profile=clocks.Profiles(edges,o['new_clock_knots'],o['new_clock_curvature'])
        if not (lo<profile.x[0]<profile.x[-1]<hi):raise ValueError('The two nonempty open donor collars are required')
        ox=np.linspace(0,cut,43);oldring=np.stack((cc['rim'][0],old.parent.pose.sphere_co(H,S,np.array([cut]),modes=cc['rim'].shape[2])[0]))
        Xn,Nn=old.geom.cloud(dict(rim=oldring,arc=S*ox,disk_nodes=old.parent.pose.sphere_co(H,S,ox,False),height=H),o['hard_angles']);mask=np.abs(Xn[:,2])<.325
        hardpoints=joint.Experiment(factory,left,Xn[mask],Nn[mask],o['linear_spatial_check'],o).ports(h)[0]
        controls=shape.Controls(o['bounded_knots'],o['bounded_degree']);zero=np.zeros(2*controls.size)
        tab=joint.Physical(world,o['metric_step_angles'])
        def native(spec):
            nx,nu,sh=spec
            return np.unique(np.r_[np.linspace(0,1,nx),world.B.knots,space0.knots,world.end_width,1-world.end_width,controls.knots]),np.unique(np.r_[2*np.pi*(np.arange(nu)+sh)/nu,0,np.pi/2,np.pi,1.5*np.pi])
        def material(spec):
            nx,nu,sh=spec
            return lo+(hi-lo)*(1-np.cos(np.linspace(0,np.pi,nx)))/2,2*np.pi*(np.arange(nu)+sh)/nu
        enclosed=shape.hard_bounds(left,(S,H,cut,h,axis,L),lo,hi,o['bounded_balls'])
        d['directed_end_domains']=enclosed
        def sites(space,g,m,f):
            return solve.Native(space,*native(g)),new.Material(space,chart,lab,*material(m),tab),path.PathRows(space,f)
        def read(grid,p,labels,state,r,diff=False):
            geom,sp=solve.geometry(grid[0],p,hardpoints,r,diff,o)
            reg,v,J,F,_=grid[1].read(p,labels,profile,state,diff)
            paths,P=grid[2].read(p,r,diff)
            return dict(geometry=geom,material=reg,paths=paths),(sp,v,J,paths,P),F
        def merit(rep,r,weights):return solve.score(rep['geometry'],rep['material'],rep['paths'],r,weights,o)
        def clock_fit(site,F,state):
            I=clocks.form(F);log=[];v=state.copy()
            for k in o['clock_blocks']:
                v,rp=profile.update(k,v,site.t,I,o['clock_bisections'])
                log.append(dict(coefficient='radius' if k else 'inverse_lapse',**rp))
            return v,log,profile.certify(v)
        best=None
        for j,spec in enumerate(o['bounded_balls']):
            if not enclosed['recipes'][j]['passed']:continue
            space=new.Surface(world,controls,spec);r=space.cap/5
            small=sites(space,o['bounded_seed_grid'],o['bounded_seed_metric'],o['bounded_seed_paths'])
            for width in o['broad_inward']:
                p=zero.copy();p[:controls.size]=width
                F=small[1].fields(p,labels)[0];v0=profile.starting_field(small[1].t,clocks.form(F))
                v,report,cert=clock_fit(small[1],F,v0)
                info,_,_=read(small,p,labels,v,r)
                cost=merit(info,r,np.array(o['bounded_selection_weight']))
                row=dict(index=j,spec=spec,inward=width,initial_programs=profile.initial_lp,metric=report,certificate=cert,field=info,score=cost)
                d['recipes'].append(row);save()
                if cert['passed'] and (best is None or cost<best[0]):best=(cost,j,width,v.copy(),p.copy())
            del small
        if best is None:raise ArithmeticError('No proposed initial metric passed the full two-ended curvature check')
        _,j,width,state,p=best;spec=o['bounded_balls'][j];space=new.Surface(world,controls,spec);r=space.cap/5
        work=sites(space,o['bounded_work_grid'],o['bounded_work_metric'],o['bounded_work_paths'])
        held=sites(space,o['bounded_check_grid'],o['bounded_check_metric'],o['bounded_check_paths'])
        d.update(selected=[j,spec,width],status='moving the two spatial radius fields, material coordinates, and the clamped common metric');save()
        for i,stage in enumerate(o['codesign_steps']):
            weights=np.array(stage[2:]);F=work[1].fields(p,labels)[0]
            old_state=state.copy()
            proposed,clog,ccert=clock_fit(work[1],F,state)
            m0=work[1].read(p,labels,profile,state)[0];m1=work[1].read(p,labels,profile,proposed)[0]
            hm0=held[1].read(p,labels,profile,state)[0];hm1=held[1].read(p,labels,profile,proposed)[0]
            def err(y):return y['maximum']+.15*y['rms']
            elect=ccert['passed'] and err(m1)<err(m0)-1.e-7 and err(hm1)<=err(hm0)+.001
            if elect:state=proposed
            w0,lin,_=read(work,p,labels,state,r,True);h0,_,_=read(held,p,labels,state,r)
            ds,dl,diag=new.propose(p,labels,lab,*lin,weights,stage[0],stage[1],o)
            rec=dict(index=i,clock_proposals=clog,clock_accepted=bool(elect),clock_certificate=ccert,
                     before_clock=[m0,hm0],proposed_clock=[m1,hm1],work_start=w0,check_start=h0,
                     proposed_change=diag,trials=[],accepted=False)
            d['stages'].append(rec)
            rec['direction_file']=file('wide-codesign-direction-%d.npz'%i,shape=p.copy(),label=labels.copy(),ds=ds,dl=dl,
                                       prior_metric=old_state,proposed_metric=proposed,metric=state)
            save();winner=None
            for amp in o['bounded_amplitudes']:
                sh=np.clip(p+amp*ds,0.,.9);ll=labels+amp*dl
                if lab.bound(ll)[0]>o['label_operator_bound']+1e-12:raise ArithmeticError('The updated label bound failed')
                wr,_,_=read(work,sh,ll,state,r);hr,_,_=read(held,sh,ll,state,r)
                g0=merit(w0,r,weights)-merit(wr,r,weights);g1=merit(h0,r,weights)-merit(hr,r,weights)
                rec['trials'].append(dict(amplitude=amp,work=wr,check=hr,gains=[g0,g1]))
                if g0>1e-7 and g1>=-.00015 and g0+g1>1e-6 and (winner is None or g0+g1>winner[0]):
                    winner=(g0+g1,amp,sh,ll)
            if winner:
                _,amp,p,labels=winner;rec.update(accepted=True,amplitude=amp)
            rec['file']=file('wide-codesign-accepted-%d.npz'%i,shape=p,labels=labels,metric=state,knots=profile.x,
                             from_physical=params,h=h,recipe=np.array(spec))
            save()
        d.update(files=[],physical=[],materials=[],ray_reads=[],distance_screens=[],maximum_shape_control=float(p.max()),
                 minimum_shape_control=float(p.min()),label_domain=lab.bound(labels),selected_metric_certificate=profile.certify(state));save()
        if not d['selected_metric_certificate']['passed']:raise ArithmeticError('The frozen metric failed its final directed certificate')
        fields=[]
        for j,g in enumerate(o['bounded_final_grids']):
            x,phi=native(g);raw,_=world.evaluate(x,phi);outrows=[]
            for block in range(0,len(x),6):
                xs=x[block:block+6];A,B=np.meshgrid(xs,phi,indexing='ij');a0,b0=A.ravel(),B.ravel()
                geom=space.base(raw[:,block:block+6].reshape(6,-1,3),a0,b0),controls.columns(a0,b0)
                outrows.append(space.apply(geom,p).reshape(6,len(xs),len(phi),3))
            F=np.concatenate(outrows,axis=1);fields.append(F.reshape(6,-1,3));xx,uu=np.meshgrid(x,phi,indexing='ij')
            info,_=old.table(F,xx.ravel(),uu.ravel(),r,len(phi));d['physical'].append(info)
            d['files'].append(file('codesigned-wide-physical-%d.npz'%j,x=x,phi=phi,six=F));save()
        allf=np.concatenate(fields,axis=1);bud=budget.Budget(allf,None,hardpoints,H/5);d['diameter']=bud.identity()
        d['balls']=[dict(radius=rv,ordered=bud.balls(rv)[0]) for rv in (bud.r,r,.30049,.29)]
        d['hard_bound']=dict(lower_floor=.24,lower_width=.047,maximum_upper_smoothing=spec[2]+spec[3],
                            minimum_possible_radius=float(.1*(min(.24,np.sqrt(spec[1]**2-H**2))-(3/16)*(spec[2]+spec[3]))),
                            assumes_absolute_height_at_most=H,maximum_possible_origin_radius=spec[0])
        for j,m in enumerate(o['bounded_final_material']):
            ts,u=material(m);site=new.Material(space,chart,lab,ts,u,None)
            report,v,_,F,maps=site.read(p,labels,profile,state);alpha,pr=profile.read(ts,state)
            td=G.const(np.full_like(u,ts[-1]));td[1,0]=1.;ud=G.const(u);ud[0,1]=1.;b=world.Q.raw(td,ud)
            right=np.stack([b[0,0],b[1,0],b[0,1],2*b[2,0],b[1,1],2*b[0,2]])
            left0=left(np.full_like(u,ts[0]),u);I=clocks.form(F);target=np.stack((1/alpha,np.zeros(len(pr)),pr*pr))
            report.update(first_six=np.max(abs(F[:,0]-left0),axis=(1,2)).tolist(),
                          last_six=np.max(abs(F[:,-1]-right),axis=(1,2)).tolist(),
                          absolute_terminal_metric_component_errors=np.max(abs(I[:,[0,-1]]-target[:,[0,-1],None]),axis=2).tolist())
            d['materials'].append(report);d['files'].append(file('codesigned-wide-material-%d.npz'%j,t=ts,u=u,six=F,
                    metric_defects=v,alpha=alpha,radius=pr,maps=maps));save()
        for i,(nr,nu,nlayers,sh) in enumerate(o['bounded_screens']):
            u=(np.arange(nu)+sh)*2*np.pi/nu;l=world.P.material(u)[0][0,0];right=world.Q.material(u)[0][0,0]
            xs=np.linspace(0,1,nr);rows=[]
            for x in xs:
                phi=l+x*np.angle(np.exp(1j*(right-l)))
                rows.append(space.field(np.full_like(phi,x),phi,p,tab)[0])
            X=np.array(rows);mo=profile.read(np.array([lo,hi]),state)[1];test=path.screen(X,bud.r,*mo,H,nlayers,1.e-6)
            test['positions']=file('codesigned-wide-distance-mesh-%d.npz'%i,x=xs,u=u,X=X);d['distance_screens'].append(test);save()
        for i,(n,steps,count,sh) in enumerate(o['bounded_rays']):
            reader=CapRays(space,p,count);res,states=geo.shoot(reader,n,steps,o['ray_arclength_limit'],sh)
            u=(np.arange(91)+.379)*2*np.pi/91
            errs=[]
            for x in (0.,.02,.075,.17,.32,.49,.68,.84,.97,1.):
                xx=np.full_like(u,x);errs.append(np.max(abs(reader.field(xx,u)-space.field(xx,u,p)),axis=(1,2)))
            res['table_vs_direct_six']=np.max(errs,axis=0).tolist();d['ray_reads'].append(res);save()
        d.update(status='complete',scope='The annular material metric is new. Its left open interval uses the previously certified rotational shoulder reference, evaluated at the true physical distance L*t, and the right open interval uses the current nonround spindle intrinsic radius. The continuous polynomial middle retains both endpoints and their first two derivatives. Enclosures cover its positive lapse, radius and Gaussian curvature, not the extrinsic immersion. The working shoulder is a finite transverse realization. The original world and both free label fields come from two different official parents. Every spatial trial within a stage uses its single frozen metric. Both final physical grids and material layouts use the same selected field and same metric. Global origin and radial bounds use the stated height condition and the nonnegative spline coefficients. Curvature, two directed normal-ball deficits, registered paths, rays and the distance comparison are finite numerical measurements.');save()
    except BaseException as ex:d.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
