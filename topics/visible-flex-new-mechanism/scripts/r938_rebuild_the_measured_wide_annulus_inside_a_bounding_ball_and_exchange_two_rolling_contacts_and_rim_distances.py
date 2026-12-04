"""Measure bounded wide surfaces from the last material and physical controls, then move the whole graph."""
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
        oldctl=load('diameter','controls');previous=load('diameter','summary')
        if previous['status']!='complete':raise ValueError('Missing the measured diameter response')
        h=float(oldctl['h']);params=oldctl['parameters'];labels=oldctl['labels']
        space0=tangent.Interior(factory.family(h),o['additional_knots'],o['additional_degree'])
        world=tangent.World(space0,params);z=load('registered','clock');ref=z['reference']
        chart=relabel.restore(world,o,z);lab=relabel.Labels(o['label_knots'],o['label_degree'])
        c=load('diameter','physical');x=c['x'][::18];phi=c['phi'][::24]
        replay=np.max(abs(world.evaluate(x,phi)[0]-c['six'][:,::18,::24]),axis=(1,2,3));assert max(replay)<1e-8
        m0=load('diameter','material');ii=np.arange(0,len(m0['t']),10);jj=np.arange(0,len(m0['u']),20)
        refsite=relabel.Registered(chart,lab,ref,m0['t'][ii],m0['u'][jj])
        oldmm=refsite.read(world,labels,archive=True)[3][0].transpose(1,0,2,3)
        merr=np.max(abs(oldmm-m0['six'][:,ii][:,:,jj]),axis=(1,2,3));assert max(merr)<1e-6
        d.update(parent_spatial_replay=replay.tolist(),parent_material_replay=merr.tolist(),recipes=[],status='measuring new bounded spatial fields');save()
        ox=np.linspace(0,cut,43);oldring=np.stack((cc['rim'][0],old.parent.pose.sphere_co(H,S,np.array([cut]),modes=cc['rim'].shape[2])[0]))
        Xn,Nn=old.geom.cloud(dict(rim=oldring,arc=S*ox,disk_nodes=old.parent.pose.sphere_co(H,S,ox,False),height=H),o['hard_angles']);mask=np.abs(Xn[:,2])<.325
        hardpoints=joint.Experiment(factory,left,Xn[mask],Nn[mask],o['linear_spatial_check'],o).ports(h)[0]
        controls=shape.Controls(o['bounded_knots'],o['bounded_degree']);zero=np.zeros(controls.size)
        tab=joint.Physical(world,o['metric_step_angles'])
        def native(spec):
            nx,nu,sh=spec
            return np.unique(np.r_[np.linspace(0,1,nx),world.B.knots,space0.knots,world.end_width,1-world.end_width,controls.knots]),np.unique(np.r_[2*np.pi*(np.arange(nu)+sh)/nu,0,np.pi/2,np.pi,1.5*np.pi])
        def material(spec):
            nx,nu,sh=spec
            return lo+(hi-lo)*(1-np.cos(np.linspace(0,np.pi,nx)))/2,2*np.pi*(np.arange(nu)+sh)/nu
        def sites(space,g,m,f):
            return (solve.Native(space,*native(g)),solve.Material(space,chart,lab,labels,ref,*material(m),tab),path.PathRows(space,f))
        def read(grid,p,r,diff=False):
            geo,sp=solve.geometry(grid[0],p,hardpoints,r,diff,o);met,v,J,_=grid[1].read(p,diff)
            pt,P=grid[2].read(p,r,diff)
            return dict(geometry=geo,material=met,paths=pt),(sp,v,J,pt,P)
        def merit(d,r,w):return solve.score(d['geometry'],d['material'],d['paths'],r,w,o)
        enclosed=shape.hard_bounds(left,(S,H,cut,h,axis,L),lo,hi,o['bounded_balls']);d['directed_end_domains']=enclosed;save()
        choice=None;weights=np.array(o['bounded_selection_weight'])
        for j,spec in enumerate(o['bounded_balls']):
            if not enclosed['recipes'][j]['passed']:
                d['recipes'].append(dict(index=j,spec=spec,skip='Open hard trace or global radial interval not enclosed by these sufficient bounds'));save();continue
            space=shape.Shape(world,controls,spec);r=space.cap/5
            small=sites(space,o['bounded_seed_grid'],o['bounded_seed_metric'],o['bounded_seed_paths'])
            data,_=read(small,zero,r);cost=merit(data,r,weights)
            d['recipes'].append(dict(index=j,spec=spec,design_radius=r,field=data,score=cost));save()
            if choice is None or cost<choice[0]:choice=(cost,j)
            del small
        if choice is None:raise ValueError('None of the tested scalar bounds certifies both complete open ends')
        j=choice[1];spec=o['bounded_balls'][j];space=shape.Shape(world,controls,spec);r=space.cap/5;p=zero.copy()
        d['selected']=[j,spec];work=sites(space,o['bounded_work_grid'],o['bounded_work_metric'],o['bounded_work_paths'])
        held=sites(space,o['bounded_check_grid'],o['bounded_check_metric'],o['bounded_check_paths'])
        for i,stage_spec in enumerate(o['bounded_steps']):
            step=stage_spec[0];weights=np.array(stage_spec[1:]);w0,lin=read(work,p,r,True);h0,_=read(held,p,r)
            prop,info=solve.propose(p,*lin,weights,step,o)
            rec=dict(index=i,work_start=w0,check_start=h0,proposal=info,accepted=False,trials=[]);d['stages'].append(rec)
            rec['direction']=file('bounded-wide-world-direction-%d.npz'%i,old=p,delta=prop);save()
            win=None
            for amp in o['bounded_amplitudes']:
                v=p+amp*prop;wr,_=read(work,v,r);hr,_=read(held,v,r)
                g0=merit(w0,r,weights)-merit(wr,r,weights);g1=merit(h0,r,weights)-merit(hr,r,weights)
                rec['trials'].append(dict(amplitude=amp,work=wr,check=hr,gains=[g0,g1]))
                if g0>1e-6 and g1>=-.0002 and g0+g1>1e-5 and (win is None or g0+g1>win[0]):win=(g0+g1,amp)
            if win:p+=win[1]*prop;rec.update(accepted=True,amplitude=win[1])
            rec['file']=file('bounded-wide-world-controls-%d.npz'%i,shape=p,recipe=spec,parameters=params,labels=labels,h=h);save()
        d.update(files=[],physical=[],materials=[],ray_reads=[],distance_screens=[],max_control=float(abs(p).max()));save()
        fields=[]
        for j,g in enumerate(o['bounded_final_grids']):
            x,phi=native(g);raw,_=world.evaluate(x,phi);outrows=[]
            for start in range(0,len(x),6):
                xs=x[start:start+6];A,B=np.meshgrid(xs,phi,indexing='ij');a0,b0=A.ravel(),B.ravel()
                geom=space.base(raw[:,start:start+6].reshape(6,-1,3),a0,b0),controls.columns(a0,b0)
                outrows.append(space.apply(geom,p).reshape(6,len(xs),len(phi),3))
            F=np.concatenate(outrows,axis=1);fields.append(F.reshape(6,-1,3));xx,uu=np.meshgrid(x,phi,indexing='ij')
            info,_=old.table(F,xx.ravel(),uu.ravel(),r,len(phi));d['physical'].append(info)
            d['files'].append(file('bounded-wide-physical-%d.npz'%j,x=x,phi=phi,six=F));save()
        allf=np.concatenate(fields,axis=1);bud=budget.Budget(allf,None,hardpoints,H/5);d['diameter']=bud.identity()
        d['balls']=[dict(radius=rv,ordered=bud.balls(rv)[0]) for rv in (bud.r,r,.30049,.29)]
        d['hard_bound']=dict(lower_floor=.24,lower_width=.047,maximum_upper_smoothing=spec[2]+spec[3],
                            minimum_possible_radius=float(min(.24,np.sqrt(spec[1]**2-H**2))-(3/16)*(spec[2]+spec[3])),
                            assumes_absolute_height_at_most=H,maximum_possible_origin_radius=spec[0])
        for j,m in enumerate(o['bounded_final_material']):
            ts,u=material(m);site=solve.Material(space,chart,lab,labels,ref,ts,u)
            report,v,_,F=site.read(p,archive=True);td=G.const(np.full_like(u,ts[-1]));td[1,0]=1.;ud=G.const(u);ud[0,1]=1.;b=world.Q.raw(td,ud)
            right=np.stack([b[0,0],b[1,0],b[0,1],2*b[2,0],b[1,1],2*b[0,2]])
            left0=left(np.full_like(u,ts[0]),u)
            report.update(first_six=np.max(abs(F[:,0]-left0),axis=(1,2)).tolist(),last_six=np.max(abs(F[:,-1]-right),axis=(1,2)).tolist())
            d['materials'].append(report);d['files'].append(file('bounded-wide-material-%d.npz'%j,t=ts,u=u,six=F,metric_defects=v));save()
        for i,(nr,nu,nlayers,sh) in enumerate(o['bounded_screens']):
            u=(np.arange(nu)+sh)*2*np.pi/nu;l=world.P.material(u)[0][0,0];right=world.Q.material(u)[0][0,0]
            xs=np.linspace(0,1,nr);rows=[]
            for x in xs:
                phi=l+x*np.angle(np.exp(1j*(right-l)))
                rows.append(space.field(np.full_like(phi,x),phi,p,tab)[0])
            X=np.array(rows);mo=np.sqrt(ref[[0,-1],2]);test=path.screen(X,bud.r,*mo,H,nlayers,1.e-6)
            test['positions']=file('bounded-wide-distance-mesh-%d.npz'%i,x=xs,u=u,X=X);d['distance_screens'].append(test);save()
        for i,(n,steps,count,sh) in enumerate(o['bounded_rays']):
            reader=CapRays(space,p,count);res,states=geo.shoot(reader,n,steps,o['ray_arclength_limit'],sh)
            u=(np.arange(91)+.379)*2*np.pi/91
            errs=[]
            for x in (0.,.02,.075,.17,.32,.49,.68,.84,.97,1.):
                xx=np.full_like(u,x);errs.append(np.max(abs(reader.field(xx,u)-space.field(xx,u,p)),axis=(1,2)))
            res['table_vs_direct_six']=np.max(errs,axis=0).tolist();d['ray_reads'].append(res);save()
        d.update(status='complete',scope='The fixed 71-row annular metric and the last two material coordinates are the measured parent definitions. The bounding balls alter the actual spatial image, including mirror lengths. All global size and positivity implications use the explicit height and width hypotheses. The two complete measured hard six-trace comparisons include the mapped end parameters. The transverse source is a finite shoulder realization. The two static upper and lower distance calculations assume the radius supplied by the actual sampled diameter. Their floating-point vertex fields and min-plus arithmetic do not provide a directed exclusion. A physical positive ball penetration or excessive curvature on the held layouts defeats the sampled geometry.');save()
    except BaseException as ex:d.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
