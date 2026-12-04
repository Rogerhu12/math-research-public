"""Vary both material coordinates and the complete wide annulus at a radius set by its measured hard and moving diameter."""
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
        same=load('registered','summary');oldctl=load('registered','controls');assert same['status']=='complete'
        h=float(oldctl['h']);params=oldctl['parameters'];space=tangent.Interior(factory.family(h),o['additional_knots'],o['additional_degree'])
        world=tangent.World(space,params);z=load('registered','clock');clock=z['reference']
        chart=relabel.restore(world,o,z);lab=relabel.Labels(o['label_knots'],o['label_degree']);p=np.zeros(lab.size)
        c=load('registered','physical');x=c['x'][::14];phi=c['phi'][::20]
        replay=np.max(abs(world.evaluate(x,phi)[0]-c['six'][:,::14,::20]),axis=(1,2,3))
        assert max(replay)<1e-7;d['parent_replay']=replay.tolist()
        m0=load('registered','material');ii=np.arange(0,len(m0['t']),9);jj=np.arange(0,len(m0['u']),17)
        saved_body=relabel.Registered(chart,lab,clock,m0['t'][ii],m0['u'][jj])
        oldmm=saved_body.read(world,p,archive=True)[3][0].transpose(1,0,2,3)
        mat_error=np.max(abs(oldmm-m0['six'][:,ii][:,:,jj]),axis=(1,2,3))
        assert max(mat_error)<1e-6;d['parent_material_replay']=mat_error.tolist();save()
        ox=np.linspace(0,cut,43);oldring=np.stack((cc['rim'][0],old.parent.pose.sphere_co(H,S,np.array([cut]),modes=cc['rim'].shape[2])[0]))
        Xn,Nn=old.geom.cloud(dict(rim=oldring,arc=S*ox,disk_nodes=old.parent.pose.sphere_co(H,S,ox,False),height=H),o['hard_angles']);mask=np.abs(Xn[:,2])<.325
        work=joint.Experiment(factory,left,Xn[mask],Nn[mask],o['linear_spatial_work'],o)
        check=joint.Experiment(factory,left,Xn[mask],Nn[mask],o['linear_spatial_check'],o)
        def grid(e):
            hard,le,ri,need=e.ports(h)
            return fit.Grid(world,e.x,e.ph,hard,(e.sx,e.pnet,le,ri,need),o)
        train,held=grid(work),grid(check)
        def layout(spec):
            nr,na,shift=spec;ts=lo+(hi-lo)*(1-np.cos(np.linspace(0,np.pi,nr)))/2
            return ts,(np.arange(na)+shift)*2*np.pi/na
        tr=relabel.Registered(chart,lab,clock,*layout(o['joint_metric_train']));hr=relabel.Registered(chart,lab,clock,*layout(o['joint_metric_check']))
        def calc(w,labels,site,spatial,fan,der=False):
            geo0,rows=budget.geometry(w,spatial,o,der)
            mt,val,G,_=site.read(w,labels,joint.Physical(w,o['metric_step_angles']),der)
            n,steps,angles,shift=fan
            if der:
                U,J,hist=tangent.LinearFan(w,angles).integrate(n,steps,shift,o['combined_arcs'])
                focal=int(np.sum(np.any(hist['state'][:,:,3]<=0,axis=0)))
            else:
                U,fr,_=exchange.residual(joint.Physical(w,angles),n,steps,shift,o['combined_arcs']);J=None;focal=fr['focal']
            return dict(material=mt,geometry=geo0,fan=dict(maximum=float(abs(U).max()),rms=float(np.sqrt(np.mean(U**2))),focal=focal)),rows,val,G,U,J
        def merit(rep,ws):
            mt,g,fn=rep['material'],rep['geometry'],rep['fan'];rad=g['radius']
            return float(ws@np.r_[mt['maximum']+.12*mt['rms'],max(g['curvature_budget'],rad*o['fixed_shoulder_peak']),
                         1+o['dynamic_ball_weight']*max(v['penetration'] for v in g['balls'])/rad,fn['maximum']+.17*fn['rms']])
        for i,pay in enumerate(o['combined_steps']):
            ws=np.asarray(pay[2:]);world=tangent.World(space,params);wr,rows,v,J,U,dU=calc(world,p,tr,train,o['combined_work_rays'],True)
            hr0,*_=calc(world,p,hr,held,o['combined_check_rays']);stage=dict(index=i,work_start=wr,held_start=hr0,accepted=False,trials=[]);d['stages'].append(stage);save()
            if i==0:
                rng=np.random.default_rng(473801);dl=rng.standard_normal(lab.size);dl/=np.linalg.norm(dl);eps=1.5e-5
                tab=joint.Physical(world,o['metric_step_angles'])
                vals=[tr.read(world,p+sg*eps*dl,tab)[1] for sg in (-1,1)];diff=(vals[1]-vals[0])/(2*eps)
                one=np.abs(v[:,:,0]-v[:,:,1])>3e-5;pred=J[:,:, :,len(params):]@dl
                stage['two_label_column_check']=dict(maximum_error=float(abs((diff-pred)[one]).max()),maximum_derivative=float(abs(diff[one]).max()),sites=int(one.sum()))
            ds,dl,diag=budget.proposal(world,p,lab,rows,v,J,U,dU,ws,pay[:2],o);stage['direction']=diag
            stage['direction_file']=file('wide-diameter-and-material-direction-%d.npz'%i,old= params,labels=p,spatial=ds,relabel=dl);save()
            base=merit(wr,ws);hold=merit(hr0,ws);win=None
            for amp in o['combined_amplitudes']:
                t=dict(amplitude=amp);stage['trials'].append(t)
                try:
                    nv=params+amp*ds;nl=p+amp*dl;t['label_bound'],t['derivative_matrix']=lab.bound(nl)
                    if t['label_bound']>=o['label_operator_bound']+1e-10:continue
                    w=tangent.World(space,nv);diff=w.evaluate(train.x,train.phi)[0].reshape(6,-1,3)-rows[0]
                    t['true_jet'],t['jet_scale']=fit.trust(rows[0],diff,o['combined_jet_trust'])
                    if t['jet_scale']<.99998:continue
                    rw,*_=calc(w,nl,tr,train,o['combined_work_rays']);t['work']=rw;gain=base-merit(rw,ws)
                    if gain<=1e-5:continue
                    rh,*_=calc(w,nl,hr,held,o['combined_check_rays']);t['held']=rh;gain2=hold-merit(rh,ws)
                    if gain2>=-.0004 and gain+gain2>1e-4 and (win is None or gain+gain2>win[0]):win=(gain+gain2,amp)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:t['issue']=repr(e)
            if win:
                params=params+win[1]*ds;p=p+win[1]*dl;stage.update(accepted=True,amplitude=win[1])
            stage['file']=file('wide-diameter-and-material-controls-%d.npz'%i,parameters=params,labels=p,h=h);save()
        world=tangent.World(space,params);fam=space;Q=world.Q
        fixed=check.ports(h)[0]
        d.update(final_h=float(h),final_controls=params.tolist(),physical=[],materials=[],files=[],ray_reads=[])
        d['mirror_lengths']=meridians(world,np.array([0.,np.pi/2]),o['two_mirror_independent_order']).tolist();fparts=[]
        for j,(nx,nu,shift) in enumerate(o['moving_physical_held']):
            phi=2*np.pi*(np.arange(nu)+shift)/nu
            x=np.unique(np.r_[np.linspace(0,1,nx),world.B.knots,fam.knots,seed.end_width,1-seed.end_width,.061224489795918366])
            F,R=world.evaluate(x,phi);xx,uu=np.meshgrid(x,phi,indexing='ij');score,_=old.table(F,xx.ravel(),uu.ravel(),r,nu)
            lengths=meridians(world,phi,o['two_mirror_independent_order']);score.update(section_length_range=[float(min(lengths)),float(max(lengths))],minimum_radius=float(R.min()))
            d['physical'].append(score);fparts.append(F.reshape(6,-1,3));d['files'].append(file('wide-measured-diameter-physical-%d.npz'%j,x=x,phi=phi,six=F,section_lengths=lengths));save()
        n=o['moving_final_marks'];ph=(np.arange(n)+.291)*2*np.pi/n
        W=np.concatenate(fparts,axis=1)
        bound=budget.Budget(W,None,fixed,H/5);true_r=bound.r;d['diameter_witness']=bound.identity()
        d['physical_balls']=[dict(radius=rv,ordered=bound.balls(rv)[0]) for rv in (true_r,r,H/5)]
        ang=(np.arange(n)+.291)*2*np.pi/n;le=left(np.zeros(n),ang)[0];ri=old.actual_disk(S,H,h,axis,np.full(n,cut),ang)[0]
        nu=n*5;ang=(np.arange(nu)+.371)*2*np.pi/nu;ll=left(np.zeros(nu),ang);ln=old.shape.original.figure.combine(ll)[0]
        rr,rn=old.actual_disk(S,H,h,axis,np.full(nu,cut),ang);need=[]
        for j in range(n):
            _,cost=old.parent.pose.turns(ll[0],np.roll(rr,-j*5,axis=0),ln,np.roll(rn,-j*5,axis=0),1/true_r)
            need.append(float(max(cost)))
        points=world.evaluate(np.linspace(.008,.992,27),ph)[0][0].reshape(-1,3)
        d['held_paths']=old.last.chain(np.vstack((le,points,ri)),n,need,true_r)
        d['final_label_bound'],d['label_derivative_matrix']=lab.bound(p);save()
        for m,spec in enumerate(o['moving_material_held']):
            ts,u=layout(spec);stations=relabel.Registered(chart,lab,clock,ts,u)
            report,v,_,(field,maps)=stations.read(world,p,archive=True)
            Fm=field.transpose(1,0,2,3);tt,uu=np.meshgrid(ts,u,indexing='ij')
            stats,_=old.table(Fm,tt.ravel(),uu.ravel(),r,len(u))
            source=left(tt[0],uu[0]);td=G.const(tt[-1]);td[1,0]=1.;ud=G.const(uu[-1]);ud[0,1]=1.;b=Q.raw(td,ud)
            right=np.stack([b[0,0],b[1,0],b[0,1],2*b[2,0],b[1,1],2*b[0,2]])
            stats.update(relative_metric=report,first_join_six=np.max(abs(Fm[:,0]-source),axis=(1,2)).tolist(),last_join_six=np.max(abs(Fm[:,-1]-right),axis=(1,2)).tolist(),
                         maximum_clock_inverse_error=report['inverse_residual'])
            d['materials'].append(stats);d['files'].append(file('wide-measured-diameter-material-%d.npz'%m,t=ts,u=u,six=Fm,relative_eigenvalue_defects=v,
                x=maps[:,0],phi=maps[:,1]));save()
        for i,opt in enumerate(o['moving_independent_fans']):
            n,count,na,shift=opt;table=joint.Physical(world,na);shot,vec,hist=table.fan(n,count,shift,o['fit_equal_arcs'])
            full,states=geo.shoot(table,n,count,o['ray_arclength_limit'],shift)
            newpaths=joint.Paths(world,o['moving_final_paths'][i]);pr,br,pcoef=newpaths.fit(table,None,o['path_iterations'])
            shot.update(table_six_error=table.compare_direct(117),first_event=full,boundary_paths=pr,archive=file('wide-measured-diameter-rays-and-paths-%d.npz'%i,**hist,first_event=states['flag'],first_arclength=states['hit'],path_controls=pcoef))
            d['ray_reads'].append(shot);save()
        d.update(status='complete',scope='The saved radial metric on this annulus stays fixed. The two material coordinates and physical surface vary jointly. Duplicate sampled sites can yield zero contact margin. An actual strictly positive penetration remains detectable. The chart perturbation derivative bound uses floating-point spline coefficients; diameter refers to the greatest distance among the measured physical and hard points and their actual horizontal reflections. The radial metric is the natural cubic spline of the logarithms of the two positive sampled coefficients. Exact matching of the entire rotational reference to the analytic outer hard metrics has not been certified. The physical receiving disk is frozen at the returned h. All new physical surfaces are single Cartesian fields. The shape step differentiates the two tangents at the varying material labels, the ordered contacts and one active physical diameter pair. Equal diameter maximizers are re-evaluated on every measured trial. Complete curvature, chord chains and both moving contact directions are re-evaluated on each measured layout. Independent monotone-height normal rays continue through any detected focus to measure their signed widths. Independent arclength integration stops at first events. Each fixed-end path is a feasible graph curve from a stationary-search calculation; shortestness or a unique global branch has not been certified.');save()
    except BaseException as ex:d.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
