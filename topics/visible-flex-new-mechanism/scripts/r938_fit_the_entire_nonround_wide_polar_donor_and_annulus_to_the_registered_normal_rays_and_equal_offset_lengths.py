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

import r938_vary_the_actual_nonround_wide_polar_disk_and_the_full_nonconvex_annulus_with_one_common_mirror_clock as joint
from scipy.optimize import lsq_linear

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    d=dict(status='restoring the narrow-rim physical winner',donor_candidates=[],stages=[],old_LPs=0,old_line_trials=0)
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
        var=np.r_[load('rim_tail','controls')['controls'],h];prior=factory.world(var)
        cached=load('rim_tail','physical');xx=cached['x'][::17];uu=cached['phi'][::27]
        replay=np.max(abs(prior.evaluate(xx,uu)[0]-cached['six'][:,::17,::27]),axis=(1,2,3));assert max(replay)<1e-7
        d['parent_replay']=replay.tolist();save()
        ox=np.linspace(0,cut,43);oldring=np.stack((cc['rim'][0],old.parent.pose.sphere_co(H,S,np.array([cut]),modes=cc['rim'].shape[2])[0]))
        Xn,Nn=old.geom.cloud(dict(rim=oldring,arc=S*ox,disk_nodes=old.parent.pose.sphere_co(H,S,ox,False),height=H),o['hard_angles']);mask=Xn[:,2]<.325
        work=joint.Experiment(factory,left,Xn[mask],Nn[mask],o['joint_work'],o)
        check=joint.Experiment(factory,left,Xn[mask],Nn[mask],o['joint_check'],o)
        paths=joint.Paths(prior,o['joint_path_layout']);heldpaths=joint.Paths(prior,o['joint_check_paths'])
        direction=joint.Directions(prior.family,o);M=direction.M
        goal=o['joint_work_rays'];heldgoal=o['joint_check_rays']
        best=None
        for hv,l_extra in o['new_disk_candidates']:
            params=var.copy();params[-1]=hv;params[-3]+=l_extra;row=dict(h=hv,initial_length_change=l_extra)
            try:
                rep,res,c0,_=work.evaluate(params,goal,paths,None,o['path_iterations'])
                row.update(work=rep)
                if best is None or rep['objective']<best[0]:best=(rep['objective'],params,c0)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:row['issue']=repr(e)
            d['donor_candidates'].append(row);save()
        if best is None:raise ValueError('No common physical donor candidate')
        _,params,c0=best;test,_,hc,_=check.evaluate(params,heldgoal,heldpaths,None,o['path_iterations'])
        d['selected_start']=dict(parameters=params.tolist(),held=test);save()
        for step,trust in enumerate(o['joint_steps']):
            base,f0,c0,_=work.evaluate(params,goal,paths,c0,o['refit_iterations'])
            here=factory.world(params);dx=[];errors=[];eps=o['direction_difference']
            for col in M:
                ys=[]
                for sign in (-1,1):
                    try:
                        _,vec,_,_=work.evaluate(params+sign*eps*col,goal,paths,c0,0);ys.append(vec)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError):ys.append(None)
                if ys[0] is None and ys[1] is None:der=np.zeros_like(f0);kind='blocked'
                elif ys[0] is None:der=(ys[1]-f0)/eps;kind='forward'
                elif ys[1] is None:der=(f0-ys[0])/eps;kind='backward'
                else:der=(ys[1]-ys[0])/(2*eps);kind='centered'
                dx.append(der);errors.append(kind)
            J=np.array(dx).T;n=len(M);ridge=o['shot_ridge'];A=np.vstack((J,np.eye(n)*ridge));b=np.r_[-f0,np.zeros(n)]
            floor=np.full(n,-trust);ceil=np.full(n,trust)
            for j,(index,a0,b0) in enumerate([(-3,-.045,.15),(-2,0.,1.),(-1,o['admit_h'][0],o['admit_h'][1])],start=n-3):
                floor[j]=max(floor[j],(a0-params[index])/M[j,index]);ceil[j]=min(ceil[j],(b0-params[index])/M[j,index])
            sol=lsq_linear(A,b,bounds=(floor,ceil),tol=5e-8,max_iter=150);delta=sol.x@M
            stage=dict(index=step,start=base,differences=errors,columns=n,linear_rms=float(np.linalg.norm(f0+J@sol.x)),candidates=[],accepted=False);d['stages'].append(stage);save()
            chosen=None;X=here.evaluate(work.x,work.ph)[0].reshape(6,-1,3)
            for weight in o['joint_fractions']:
                row=dict(fraction=weight);stage['candidates'].append(row);v=params+weight*delta
                try:
                    obj=factory.world(v);Y=obj.evaluate(work.x,work.ph)[0].reshape(6,-1,3)
                    change,scale=fit.trust(X,Y-X,o['joint_jet_limits']);row.update(actual_jet_change=change,trust_ratio=scale)
                    if scale<.999:continue
                    rep,vec,cp,_=work.evaluate(v,goal,paths,c0,o['refit_iterations']);row['work']=rep
                    if rep['objective']>=base['objective']-1e-5:continue
                    hh,_,cc0,_=check.evaluate(v,heldgoal,heldpaths,hc,o['refit_iterations']);row['held']=hh
                    gain=(base['objective']-rep['objective']+test['objective']-hh['objective'])/2
                    if hh['objective']<=test['objective']+.003 and gain>1e-5 and (chosen is None or gain>chosen[0]):chosen=(gain,weight,v,cp,hh,cc0)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:row['issue']=repr(e)
            if chosen:
                _,wt,params,c0,test,hc=chosen;stage.update(accepted=True,weight=wt)
            stage['file']=file('wide-moving-polar-donor-and-fan-controls-%d.npz'%step,parameters=params,direction=delta,work_paths=c0,held_paths=hc);save()
        world=factory.world(params);h=params[-1];fam=world.family;Q=world.Q
        fixed=check.ports(h)[0]
        d.update(final_h=float(h),final_controls=params.tolist(),physical=[],materials=[],files=[],ray_reads=[])
        d['mirror_lengths']=meridians(world,np.array([0.,np.pi/2]),o['two_mirror_independent_order']).tolist();fparts=[]
        for j,(nx,nu,shift) in enumerate(o['moving_physical_held']):
            phi=2*np.pi*(np.arange(nu)+shift)/nu
            x=np.unique(np.r_[np.linspace(0,1,nx),world.B.knots,fam.knots,seed.end_width,1-seed.end_width,.061224489795918366])
            F,R=world.evaluate(x,phi);xx,uu=np.meshgrid(x,phi,indexing='ij');score,_=old.table(F,xx.ravel(),uu.ravel(),r,nu)
            lengths=meridians(world,phi,o['two_mirror_independent_order']);score.update(section_length_range=[float(min(lengths)),float(max(lengths))],minimum_radius=float(R.min()))
            d['physical'].append(score);fparts.append(F.reshape(6,-1,3));d['files'].append(file('wide-joint-donor-physical-%d.npz'%j,x=x,phi=phi,six=F,section_lengths=lengths));save()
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
            d['materials'].append(score);d['files'].append(file('wide-joint-donor-material-%d.npz'%m,t=ts,u=u,six=Fm));save()
        for i,opt in enumerate(o['moving_independent_fans']):
            n,count,na,shift=opt;table=joint.Physical(world,na);shot,vec,hist=table.fan(n,count,shift,o['fit_equal_arcs'])
            full,states=geo.shoot(table,n,count,o['ray_arclength_limit'],shift)
            newpaths=joint.Paths(world,o['moving_final_paths'][i]);pr,br,pcoef=newpaths.fit(table,None,o['path_iterations'])
            shot.update(table_six_error=table.compare_direct(117),first_event=full,boundary_paths=pr,archive=file('wide-joint-physical-rays-and-paths-%d.npz'%i,**hist,first_event=states['flag'],first_arclength=states['hit'],path_controls=pcoef))
            d['ray_reads'].append(shot);save()
        d.update(status='complete',scope='The full analytic spindle changes h while preserving its own rotational metric. Both true hard strips, mirror roots, changed cap normals, shortest sampled chord chains, and marked endpoints are recomputed at each new h. The monotone-height normal rays continue past first focus to form a signed optimization residual. Independent arclength integration stops at first events. Each fixed-end path is a feasible graph curve from a stationary-search calculation; shortestness or a unique global branch has not been certified.');save()
    except BaseException as ex:d.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
