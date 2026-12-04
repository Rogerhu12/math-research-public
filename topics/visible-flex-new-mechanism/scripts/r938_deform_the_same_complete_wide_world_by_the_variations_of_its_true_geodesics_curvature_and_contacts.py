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

import r938_differentiate_the_entire_registered_wide_normal_geodesic_and_its_jacobi_field_under_a_physical_shape_change as tangent
import r938_exchange_the_true_focal_width_against_curvature_and_two_moving_ball_contacts_of_the_wide_surface as exchange
import r938_vary_the_actual_nonround_wide_polar_disk_and_the_full_nonconvex_annulus_with_one_common_mirror_clock as joint
from scipy.optimize import lsq_linear

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    d=dict(status='restoring the moving disk and nonconvex annulus',stages=[],old_LPs=0,old_line_trials=0)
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
        pin=load('moving','summary');ctrl=load('moving','controls');assert pin['status']=='complete'
        prior=np.asarray(ctrl['parameters']);h=float(prior[-1]);assert h==pin['final_h']
        space=tangent.Interior(factory.family(h),o['additional_knots'],o['additional_degree'])
        params=np.r_[prior[:-1],np.zeros(np.prod(space.extra_shape,dtype=int))]
        cached=load('moving','physical');xx=cached['x'][::13];uu=cached['phi'][::21];world=tangent.World(space,params)
        replay=np.max(abs(world.evaluate(xx,uu)[0]-cached['six'][:,::13,::21]),axis=(1,2,3))
        assert max(replay)<1e-7;d.update(parent_replay=replay.tolist(),initial_h=h,scope='The original cap, both hard strips and both true mirror lengths are kept on their registered branches. New angular interior modes vanish with their first angular derivative on the two mirrors.');save()
        ox=np.linspace(0,cut,43);oldring=np.stack((cc['rim'][0],old.parent.pose.sphere_co(H,S,np.array([cut]),modes=cc['rim'].shape[2])[0]))
        Xn,Nn=old.geom.cloud(dict(rim=oldring,arc=S*ox,disk_nodes=old.parent.pose.sphere_co(H,S,ox,False),height=H),o['hard_angles']);mask=Xn[:,2]<.325
        work=joint.Experiment(factory,left,Xn[mask],Nn[mask],o['linear_spatial_work'],o)
        check=joint.Experiment(factory,left,Xn[mask],Nn[mask],o['linear_spatial_check'],o)
        def grid(e):
            hard,le,ri,need=e.ports(h)
            return fit.Grid(world,e.x,e.ph,hard,(e.sx,e.pnet,le,ri,need),o)
        train,held=grid(work),grid(check);workray=o['linear_work_rays'];monitor=o['linear_check_rays'];dist=o['linear_equal_arcs']
        assert min(dist)>0 and np.all(np.diff(dist)>0)
        for i,pay in enumerate(o['linear_steps']):
            limits,weight=pay[0],np.asarray(pay[1:])
            world=tangent.World(space,params);wr,v,J,data=exchange.measurements(world,train,workray,dist,True)
            hr,_,_,_=exchange.measurements(world,held,monitor,dist,False)
            stage=dict(index=i,work_start=wr,held_start=hr,accepted=False,attempts=[]);d['stages'].append(stage);save()
            if i==0:
                rng=np.random.default_rng(472622);probe=rng.standard_normal(len(params));probe/=np.linalg.norm(probe)
                eps=o['tangent_fd'];pred=J@probe
                def ray(x):
                    t=tangent.Physical(tangent.World(space,x),workray[2])
                    return exchange.residual(t,workray[0],workray[1],workray[3],dist)[0]
                near=(ray(params+eps*probe)-ray(params-eps*probe))/(2*eps)
                stage['derivative_check']=dict(maximum_error=float(np.max(abs(near-pred))),rms_error=float(np.linalg.norm(near-pred)/np.sqrt(len(v))),measured_maximum=float(np.max(abs(near))),step=eps,base_residual_discrepancy=float(np.max(abs(ray(params)-v))))
                assert stage['derivative_check']['maximum_error']<.02*max(1.,stage['derivative_check']['measured_maximum'])
            direction,lp=exchange.direction(world,data,v,J,limits,weight,o);stage['direction']=lp
            stage['proposal_file']=file('wide-real-fan-variation-and-geometry-step-%d.npz'%i,parameters=params,direction=direction,fan_residual=v,fan_jacobian=J)
            save();oldw=exchange.merit(wr,weight);oldh=exchange.merit(hr,weight);best=None
            for amp in o['linear_amplitudes']:
                row=dict(amplitude=amp);stage['attempts'].append(row)
                try:
                    trial=tangent.World(space,params+amp*direction)
                    delta=trial.evaluate(train.x,train.phi)[0].reshape(6,-1,3)-data[0]
                    jet,tau=fit.trust(data[0],delta,o['tangent_trust']);row.update(actual_six_jet=jet,admissible_scale=tau)
                    if tau<.99999:continue
                    wv,*_=exchange.measurements(trial,train,workray,dist,False);row['work']=wv
                    gain=oldw-exchange.merit(wv,weight)
                    if gain<=.00002:continue
                    hv,*_=exchange.measurements(trial,held,monitor,dist,False);row['held']=hv
                    second=oldh-exchange.merit(hv,weight);row['merit_change']=[gain,second]
                    if second>=-.0004 and gain+second>.0001 and (best is None or gain+second>best[0]):best=(gain+second,amp)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row['issue']=repr(e)
            if best:
                params=params+best[1]*direction;stage.update(accepted=True,amplitude=best[1])
            stage['file']=file('wide-new-physical-jacobi-controls-%d.npz'%i,parameters=params,h=h);save()
        world=tangent.World(space,params);fam=space;Q=world.Q
        fixed=check.ports(h)[0]
        d.update(final_h=float(h),final_controls=params.tolist(),physical=[],materials=[],files=[],ray_reads=[])
        d['mirror_lengths']=meridians(world,np.array([0.,np.pi/2]),o['two_mirror_independent_order']).tolist();fparts=[]
        for j,(nx,nu,shift) in enumerate(o['moving_physical_held']):
            phi=2*np.pi*(np.arange(nu)+shift)/nu
            x=np.unique(np.r_[np.linspace(0,1,nx),world.B.knots,fam.knots,seed.end_width,1-seed.end_width,.061224489795918366])
            F,R=world.evaluate(x,phi);xx,uu=np.meshgrid(x,phi,indexing='ij');score,_=old.table(F,xx.ravel(),uu.ravel(),r,nu)
            lengths=meridians(world,phi,o['two_mirror_independent_order']);score.update(section_length_range=[float(min(lengths)),float(max(lengths))],minimum_radius=float(R.min()))
            d['physical'].append(score);fparts.append(F.reshape(6,-1,3));d['files'].append(file('wide-linearized-fan-physical-%d.npz'%j,x=x,phi=phi,six=F,section_lengths=lengths));save()
        n=o['moving_final_marks'];ph=(np.arange(n)+.291)*2*np.pi/n
        le,ri,need=old.last.registered_points(left,H,S,cut,h,axis,n,.291,o)
        points=world.evaluate(np.linspace(.008,.992,27),ph)[0][0].reshape(-1,3)
        d['held_paths']=old.last.chain(np.vstack((le,points,ri)),n,need,H/5)
        W=np.concatenate(fparts,axis=1);N=old.geometry(W)[0];d['physical_balls']=old.paid.old.paid.probe.test_contacts(W[0],N,fixed,[r,H/5]);save()
        for m,(nr,na,shift) in enumerate(o['moving_material_held']):
            ts=np.linspace(lo,hi,nr);u=(np.arange(na)+shift)*2*np.pi/na
            tt,uu=np.meshgrid(ts,u,indexing='ij');fields=[];checks=[]
            for tr,ur in zip(tt,uu):
                F,read=mat.evaluate(world,tr,ur);fields.append(F);checks.append(read)
            Fm=np.stack(fields,axis=1);score,_=old.table(Fm,tt.ravel(),uu.ravel(),r,na)
            score.update(minimum_material_jacobian=min(q['minimum_material_jacobian'] for q in checks),minimum_phi_u=min(q['minimum_phi_u'] for q in checks))
            source=left(tt[0],uu[0]);td=G.const(tt[-1]);td[1,0]=1.;ud=G.const(uu[-1]);ud[0,1]=1.;b=Q.raw(td,ud)
            right=np.stack([b[0,0],b[1,0],b[0,1],2*b[2,0],b[1,1],2*b[0,2]])
            score.update(first_join_six=np.max(abs(Fm[:,0]-source),axis=(1,2)).tolist(),last_join_six=np.max(abs(Fm[:,-1]-right),axis=(1,2)).tolist())
            d['materials'].append(score);d['files'].append(file('wide-linearized-fan-material-%d.npz'%m,t=ts,u=u,six=Fm));save()
        for i,opt in enumerate(o['moving_independent_fans']):
            n,count,na,shift=opt;table=joint.Physical(world,na);shot,vec,hist=table.fan(n,count,shift,o['fit_equal_arcs'])
            full,states=geo.shoot(table,n,count,o['ray_arclength_limit'],shift)
            newpaths=joint.Paths(world,o['moving_final_paths'][i]);pr,br,pcoef=newpaths.fit(table,None,o['path_iterations'])
            shot.update(table_six_error=table.compare_direct(117),first_event=full,boundary_paths=pr,archive=file('wide-deformed-physical-rays-and-paths-%d.npz'%i,**hist,first_event=states['flag'],first_arclength=states['hit'],path_controls=pcoef))
            d['ray_reads'].append(shot);save()
        d.update(status='complete',scope='The physical receiving disk is frozen at the returned h. All new physical surfaces are single Cartesian fields. The full shape derivative transports the true trajectory, physical arclength and signed Jacobi field. Complete curvature, chord chains and both moving contact directions are re-evaluated on each measured layout. The monotone-height normal rays continue past first focus to form a signed optimization residual. Independent arclength integration stops at first events. Each fixed-end path is a feasible graph curve from a stationary-search calculation; shortestness or a unique global branch has not been certified.');save()
    except BaseException as ex:d.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
