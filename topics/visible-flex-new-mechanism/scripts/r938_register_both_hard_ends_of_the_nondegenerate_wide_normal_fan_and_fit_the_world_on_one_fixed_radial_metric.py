"""Move a complete analytic polar donor and the adjoining nonconvex wide surface on their original material rims."""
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
import r938_differentiate_the_entire_registered_wide_normal_geodesic_and_its_jacobi_field_under_a_physical_shape_change as tangent
import r938_exchange_the_true_focal_width_against_curvature_and_two_moving_ball_contacts_of_the_wide_surface as exchange
import r938_vary_the_actual_nonround_wide_polar_disk_and_the_full_nonconvex_annulus_with_one_common_mirror_clock as joint
from scipy.optimize import lsq_linear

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
        prevfan=load('fan','summary');saved=load('fan','controls');assert prevfan['status']=='complete' and prevfan['ray_reads'][-1]['focal']==0
        h=float(saved['h']);params=saved['parameters'];space=tangent.Interior(factory.family(h),o['additional_knots'],o['additional_degree'])
        world=tangent.World(space,params);cached=load('fan','physical');xx=cached['x'][::14];uu=cached['phi'][::20]
        replay=np.max(abs(world.evaluate(xx,uu)[0]-cached['six'][:,::14,::20]),axis=(1,2,3))
        assert max(replay)<2e-7;d['parent_replay']=replay.tolist()
        inherited=load('fan','material');old_values=np.array([metric.one_metric(row) for row in inherited['six'].transpose(1,0,2,3)])
        d['old_sampled_best_diagonal']=dict(maximum=float(old_values[:,2].max()),median=float(np.median(old_values[:,2])));save()
        ox=np.linspace(0,cut,43);oldring=np.stack((cc['rim'][0],old.parent.pose.sphere_co(H,S,np.array([cut]),modes=cc['rim'].shape[2])[0]))
        Xn,Nn=old.geom.cloud(dict(rim=oldring,arc=S*ox,disk_nodes=old.parent.pose.sphere_co(H,S,ox,False),height=H),o['hard_angles']);mask=Xn[:,2]<.325
        work=joint.Experiment(factory,left,Xn[mask],Nn[mask],o['linear_spatial_work'],o)
        check=joint.Experiment(factory,left,Xn[mask],Nn[mask],o['linear_spatial_check'],o)
        def grid(e):
            hard,le,ri,need=e.ports(h)
            return fit.Grid(world,e.x,e.ph,hard,(e.sx,e.pnet,le,ri,need),o)
        train,held=grid(work),grid(check)
        shots=dual.Shoots(world,*o['registration_shoot'])
        def layout(spec):
            nr,na,shift=spec;t=lo+(hi-lo)*(1-np.cos(np.linspace(0,np.pi,nr)))/2
            u=(np.arange(na)+shift)*2*np.pi/na
            return t,u
        table=joint.Physical(world,o['registration_field_angles']);best=None
        for choice in o['two_fan_layouts']:
            info=dict(transition=choice[:2],degree=choice[2],density=choice[3]);d['charts'].append(info)
            try:
                chart=dual.Registration(shots,choice[:2],choice[2],choice[3],o['chart_edge'])
                score=[]
                for spec in (o['chart_work'],o['chart_select_check']):
                    t,u=layout(spec);stations=metric.Stations(chart,t,u);rows=stations.reference(world,table)
                    score.append(dict(maximum=float(rows[:,2].max()),rms=float(np.sqrt(np.mean(rows[:,2]**2))),median=float(np.median(rows[:,2])),minimum_jacobian=min(q[2]['minimum_chart_jacobian'] for q in stations.rows)))
                info.update(grids=score,angular_control_derivative_lower=chart.angle.control_minimum(o['full_angle_control_read']),pinned_mass_upper=chart.clock.pinned_mass_upper)
                loss=max(r['maximum']+.3*r['rms'] for r in score)
                if best is None or loss<best[0]:best=(loss,chart,choice)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:info['issue']=repr(ex)
            save()
        if best is None:raise ValueError('No two-fan chart has positive measured material Jacobians')
        _,chart,choice=best;ref_t,ref_u=layout(o['reference_layout']);refs=metric.Stations(chart,ref_t,ref_u)
        fitref=refs.reference(world,table);clock=np.column_stack((ref_t,fitref[:,:2]))
        d['selected_chart']=choice;d['clock_file']=file('wide-two-fan-clock-and-angles.npz',x=shots.x,u=shots.u,density_coeff=chart.clock.c,
                    density_knots=chart.clock.t,angular_bernstein=chart.angle.poly.c,angular_breaks=chart.angle.poly.x,reference=clock,starting_optimal_error=fitref[:,2])
        d['rays_file']=file('wide-opposed-physical-geodesic-angles.npz',x=shots.x,u=shots.u,left=shots.banks[0],right=shots.banks[1]);save()
        tr=metric.Stations(chart,*layout(o['metric_train']));hr=metric.Stations(chart,*layout(o['metric_check']))
        def measure(w,stations,gr,der=False):
            if der:sp,lin=gr.read(w,True)
            else:sp,lin=gr.read(w,False),None
            mt,val,J,_=stations.evaluate(w,clock,der,joint.Physical(w,o['metric_step_angles']))
            return dict(physical=sp,material=mt),lin,val,J
        def merit(rep,weight):
            return float(weight@np.r_[rep['material']['maximum']+.16*rep['material']['rms'],rep['physical']['terms']])
        for i,weight in enumerate(o['material_step_weights']):
            weight=np.asarray(weight);world=tangent.World(space,params);wr,linear,v,J=measure(world,tr,train,True)
            priorheld,*_=measure(world,hr,held);rep=dict(index=i,work_start=wr,held_start=priorheld,accepted=False,trials=[]);d['stages'].append(rep)
            if i==0:
                rng=np.random.default_rng(473774);dr=rng.standard_normal(len(params));dr/=np.linalg.norm(dr);eps=1.2e-5
                vals=[]
                for sg in (-1,1):
                    w=tangent.World(space,params+sg*eps*dr)
                    vals.append(tr.evaluate(w,clock,False,joint.Physical(w,o['metric_step_angles']))[1])
                basegrad=J@dr;fd=(vals[1]-vals[0])/(2*eps)
                # Repeated relative eigenvalues may exchange branches under symmetric differences.
                simple=np.abs(v[:,:,0]-v[:,:,1])>1e-5
                rep['metric_row_difference']=dict(simple_rows=int(simple.sum()),maximum=float(abs((fd-basegrad)[simple]).max()),derivative_maximum=float(abs(fd[simple]).max()))
            delta,diag=metric.weighted_shape(world,linear,v,J,weight,o);rep['proposal']=diag;rep['proposal_file']=file('wide-two-fan-physical-direction-%d.npz'%i,parameters=params,direction=delta,reference=clock);save()
            a0,b0=merit(wr,weight),merit(priorheld,weight);best0=None
            for amp in o['material_amplitudes']:
                z=dict(amplitude=amp);rep['trials'].append(z)
                try:
                    w=tangent.World(space,params+amp*delta);diff=w.evaluate(train.x,train.phi)[0].reshape(6,-1,3)-linear[0]
                    z['six_trust'],z['scale']=fit.trust(linear[0],diff,o['pullback_trust'])
                    if z['scale']<.99999:continue
                    rr,*_=measure(w,tr,train);z['work']=rr;gain=a0-merit(rr,weight)
                    if gain<=1e-5:continue
                    hh,*_=measure(w,hr,held);z['held']=hh;g2=b0-merit(hh,weight)
                    if g2>=-.0005 and gain+g2>1e-4 and (best0 is None or gain+g2>best0[0]):best0=(gain+g2,amp)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:z['issue']=repr(e)
            if best0:
                params=params+best0[1]*delta;rep.update(accepted=True,amplitude=best0[1])
            rep['file']=file('wide-two-fan-physical-controls-%d.npz'%i,parameters=params,h=h);save()
        world=tangent.World(space,params);fam=space;Q=world.Q
        fixed=check.ports(h)[0]
        d.update(final_h=float(h),final_controls=params.tolist(),physical=[],materials=[],files=[],ray_reads=[])
        d['mirror_lengths']=meridians(world,np.array([0.,np.pi/2]),o['two_mirror_independent_order']).tolist();fparts=[]
        for j,(nx,nu,shift) in enumerate(o['moving_physical_held']):
            phi=2*np.pi*(np.arange(nu)+shift)/nu
            x=np.unique(np.r_[np.linspace(0,1,nx),world.B.knots,fam.knots,seed.end_width,1-seed.end_width,.061224489795918366])
            F,R=world.evaluate(x,phi);xx,uu=np.meshgrid(x,phi,indexing='ij');score,_=old.table(F,xx.ravel(),uu.ravel(),r,nu)
            lengths=meridians(world,phi,o['two_mirror_independent_order']);score.update(section_length_range=[float(min(lengths)),float(max(lengths))],minimum_radius=float(R.min()))
            d['physical'].append(score);fparts.append(F.reshape(6,-1,3));d['files'].append(file('wide-two-fan-physical-%d.npz'%j,x=x,phi=phi,six=F,section_lengths=lengths));save()
        n=o['moving_final_marks'];ph=(np.arange(n)+.291)*2*np.pi/n
        le,ri,need=old.last.registered_points(left,H,S,cut,h,axis,n,.291,o)
        points=world.evaluate(np.linspace(.008,.992,27),ph)[0][0].reshape(-1,3)
        d['held_paths']=old.last.chain(np.vstack((le,points,ri)),n,need,H/5)
        W=np.concatenate(fparts,axis=1);N=old.geometry(W)[0];d['physical_balls']=old.paid.old.paid.probe.test_contacts(W[0],N,fixed,[r,H/5]);save()
        for m,spec in enumerate(o['moving_material_held']):
            ts,u=layout(spec);stations=metric.Stations(chart,ts,u)
            report,v,_,field=stations.evaluate(world,clock,False)
            Fm=field.transpose(1,0,2,3);tt,uu=np.meshgrid(ts,u,indexing='ij')
            stats,_=old.table(Fm,tt.ravel(),uu.ravel(),r,len(u))
            source=left(tt[0],uu[0]);td=G.const(tt[-1]);td[1,0]=1.;ud=G.const(uu[-1]);ud[0,1]=1.;b=Q.raw(td,ud)
            right=np.stack([b[0,0],b[1,0],b[0,1],2*b[2,0],b[1,1],2*b[0,2]])
            stats.update(relative_metric=report,first_join_six=np.max(abs(Fm[:,0]-source),axis=(1,2)).tolist(),last_join_six=np.max(abs(Fm[:,-1]-right),axis=(1,2)).tolist(),
                         maximum_clock_inverse_error=max(q[2]['maximum_clock_inverse_residual'] for q in stations.rows))
            d['materials'].append(stats);d['files'].append(file('wide-two-fan-material-%d.npz'%m,t=ts,u=u,six=Fm,relative_eigenvalue_defects=v,
                x=np.stack([q[0] for q in stations.rows]),phi=np.stack([q[1] for q in stations.rows])));save()
        for i,opt in enumerate(o['moving_independent_fans']):
            n,count,na,shift=opt;table=joint.Physical(world,na);shot,vec,hist=table.fan(n,count,shift,o['fit_equal_arcs'])
            full,states=geo.shoot(table,n,count,o['ray_arclength_limit'],shift)
            newpaths=joint.Paths(world,o['moving_final_paths'][i]);pr,br,pcoef=newpaths.fit(table,None,o['path_iterations'])
            shot.update(table_six_error=table.compare_direct(117),first_event=full,boundary_paths=pr,archive=file('wide-final-two-fan-rays-and-paths-%d.npz'%i,**hist,first_event=states['flag'],first_arclength=states['hit'],path_controls=pcoef))
            d['ray_reads'].append(shot);save()
        d.update(status='complete',scope='The material chart and positive radial metric on this annulus are frozen before the new physical steps. The radial metric is the natural cubic spline of the logarithms of the two positive sampled coefficients. Exact matching of the entire rotational reference to the analytic outer hard metrics has not been certified. The physical receiving disk is frozen at the returned h. All new physical surfaces are single Cartesian fields. The full shape derivative transports the true trajectory, physical arclength and signed Jacobi field. Complete curvature, chord chains and both moving contact directions are re-evaluated on each measured layout. The monotone-height normal rays continue past first focus to form a signed optimization residual. Independent arclength integration stops at first events. Each fixed-end path is a feasible graph curve from a stationary-search calculation; shortestness or a unique global branch has not been certified.');save()
    except BaseException as ex:d.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
