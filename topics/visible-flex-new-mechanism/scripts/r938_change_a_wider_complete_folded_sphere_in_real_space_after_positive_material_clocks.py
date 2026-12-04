"""A new wider folded sphere, positive material clocks, and actual ambient bridge changes.
Every saved candidate retains one complete reference metric. Candidate optimization is not fixed-metric refinement.
"""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks import FoldedStadium
from r938_positive_tensor_material_clocks_with_exact_open_collars_and_actual_inverse_two_jets import (
    positive_coefficients,knots_for,greville,TensorDensity,PositiveClock,ClockedCurve,StadiumCurve)
from r938_pull_smooth_ambient_bridge_directions_back_to_the_complete_material_two_jets import AmbientBasis,choose_centres
from r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric import Carrier,Grid,Objective,radial_basis,plain,info,norm,dot
from r938_change_the_complete_folded_stadium_bridge_and_one_rotational_metric import ActualObjective,diverse_pairs,complete,full_mesh

class LogObjective(Objective):
    def prepare(self,x):
        if self.cache is not None and np.array_equal(x,self.cache['x']) and self.cache.get('uses_logarithmic_metric'):
            return self.cache
        z=super().prepare(x);s=z['state'];U,V=s['U'],s['V'];n=self.grid.n
        A=np.stack((dot(U,U),dot(U,V),dot(U,V),dot(V,V)),axis=1).reshape(n,2,2)
        eps=1e-12;ev,Q=np.linalg.eigh(A+eps*np.eye(2))
        if ev.min()<=0:raise ArithmeticError('The regularized actual metric lost positivity')
        logs=np.log(ev);H=np.einsum('nai,ni,nbi->nab',Q,logs,Q)-np.log1p(eps)*np.eye(2)
        L=np.zeros((n,2,2));L[:,0,0]=1/ev[:,0];L[:,1,1]=1/ev[:,1]
        den=ev[:,1]-ev[:,0];near=abs(den)<1e-8*np.maximum(ev[:,0],ev[:,1])
        off=np.divide(logs[:,1]-logs[:,0],den,out=2/(ev[:,0]+ev[:,1]),where=~near)
        L[:,0,1]=L[:,1,0]=off
        E=np.array([[[1.,0.],[0.,0.]],[[0.,1/np.sqrt(2)],[1/np.sqrt(2),0.]],[[0.,0.],[0.,1.]]])
        residual=np.stack((H[:,0,0],np.sqrt(2)*H[:,0,1],H[:,1,1]))
        scale=self.weights['metric']/np.sqrt(n)
        for k in range(3):
            EQ=np.einsum('nia,ij,njb->nab',Q,E[k],Q)
            C=np.einsum('nai,nij,nbj->nab',Q,L*EQ,Q)
            dU=2*(C[:,0,0,None]*U+C[:,0,1,None]*V)
            dV=2*(C[:,1,0,None]*U+C[:,1,1,None]*V)
            z['w'][k]=0;z['g'][k]=0
            z['w'][k,1]=dU/s['lam'][:,None]*scale
            z['w'][k,2]=(-s['a'][:,None]*dU/s['lam'][:,None]+dV/s['p'][:,None])*scale
            z['g'][k,0,:,0]=-dot(dU,U)*scale
            z['g'][k,0,:,1]=-dot(dV,V)*scale
            z['g'][k,0,:,2]=-dot(dU,s['W'][2])/s['lam']*scale
        z['residual'][:3*n]=(residual*scale).ravel();z['uses_logarithmic_metric']=True
        return z

class AmbientGrid(Grid):
    def __init__(self,model,q,u):
        self.model=model;self.q=np.asarray(q);self.u=np.asarray(u);self.shape=(len(q),len(u));self.n=len(q)*len(u)
        W,base=model.base(self.q,self.u);self.W0=W.reshape(6,self.n,3)
        self.B,self.world_gradient=model.ambient.material(self.W0)
        self.S,self.metric_knots=radial_basis(self.q,model.ng,model.c['hard_coordinate_width'])
        self.base={k:np.broadcast_to(v[:,None],self.shape).ravel() for k,v in base.items()}
        cr=np.cross(self.W0[1],self.W0[2]);self.area0=norm(cr);self.normal0=cr/self.area0[:,None]
    def geometry(self,C):return (self.B.reshape(6*self.n,self.model.nr)@C[:,0]).reshape(6,self.n,3)
    def geometry_adjoint(self,A):return (self.B.reshape(6*self.n,self.model.nr).T@A.reshape(6*self.n,3))[:,None,:]
    def summary(self,x):
        d=super().summary(x);C,_=self.model.split(x)
        J=np.eye(3)+np.einsum('ic,nij->ncj',C[:,0],self.world_gradient)
        sv=np.linalg.svd(J,compute_uv=False)
        d.update(minimum_sampled_ambient_singular_value=float(sv.min()),
            maximum_real_seed_displacement=float(norm(self.geometry(C)[0]).max()))
        return d

class AmbientModel(Carrier):
    def __init__(self,c,seed,curve,clocks,centres,radii):
        self.c=c;self.seed=seed;self.curve=curve;self.clocks=clocks
        self.ambient=AmbientBasis(centres,radii,c,seed.height);self.nr=len(centres);self.na=1;self.ng=c['metric_controls']
        self.nshape=3*self.nr;self.size=self.nshape+3*self.ng
        self.center=np.array([0.,0.,seed.rho]);self.bound=c['diameter_limit'];self.cache={};self.grids={}
    def base(self,q,u):
        key=(tuple(q),tuple(u))
        if key not in self.cache:
            qq,uu=np.meshgrid(q,u,indexing='ij');self.cache[key]=self.curve.evaluate(qq.ravel(),uu.ravel()).reshape(6,len(q),len(u),3)
        s=np.minimum(q,1-q);sg=np.where(q<=.5,1.,-1.);r=self.seed.radius(s)
        return self.cache[key],dict(lapse=np.zeros_like(q)+self.c['end_radial_rate'],radius=r,connection=np.zeros_like(q),
            log_lapse_derivative=np.zeros_like(q),radius_ratio=sg*self.seed.radius(s,nu=1)/r,radius_second_ratio=self.seed.radius(s,nu=2)/r)
    def grid(self,q,u):
        key=(tuple(q),tuple(u))
        if key not in self.grids:self.grids[key]=AmbientGrid(self,np.asarray(q),np.asarray(u))
        return self.grids[key]
    def caps(self,angles,radial):return self.seed.caps(angles,radial)
    def initial(self,out):
        q=greville(knots_for(self.c['reference_fit_radial']));u=2*np.pi*(np.arange(self.c['reference_fit_angles'])+.263)/self.c['reference_fit_angles']
        W,base=self.base(q,u);uu=dot(W[2],W[2]);qu=dot(W[1],W[2]);qq=dot(W[1],W[1])
        p=np.sqrt(np.mean(uu,axis=1));a=np.mean(qu,axis=1)/(p*p)
        lam=np.sqrt(np.mean(qq-2*a[:,None]*qu+a[:,None]**2*uu,axis=1))
        target=np.column_stack((np.log(lam/base['lapse']),np.log(p/base['radius']),a))
        B,_=radial_basis(q,self.ng,self.c['hard_coordinate_width']);G=np.linalg.lstsq(B[0],target,rcond=1e-12)[0]
        x=np.r_[np.zeros(self.nshape),G.ravel()]
        path=out/'new-clocked-reference-fit-and-whole-seed.npz'
        np.savez_compressed(path,q=q,u=u,six_material_jets=W,reference_fit_target=target,metric_coefficients=G)
        return x,dict(definition=info(path),lapse_range=[float(lam.min()),float(lam.max())],
            latitude_radius_range=[float(p.min()),float(p.max())],metric_coefficients_min=G.min(axis=0).tolist(),
            metric_coefficients_max=G.max(axis=0).tolist())

def save(out,name,model,x,c):
    path=out/(name+'.npz');C,G=model.split(x)
    data=dict(shape_coefficients=C,metric_coefficients=G,complete_variables=x,configuration=np.array(json.dumps(c,sort_keys=True)),
        ambient_centres=model.ambient.centres,ambient_radii=model.ambient.radii,clock_count=np.array(len(model.clocks)))
    for i,clock in enumerate(model.clocks):
        for key,value in clock.definition().items():data['clock_'+str(i)+'_'+key]=np.asarray(value)
    np.savez_compressed(path,**data)
    return info(path)

def generate_clock(curve,c,out,index,kind):
    if index<len(c.get('restored_clock_sources',[])):
        import hashlib
        record=c['restored_clock_sources'][index];path=Path('restored')/record['name']
        raw=path.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=record['sha256']:raise ArithmeticError('A retained positive clock source changed')
        with np.load(path,allow_pickle=False) as z:
            if str(z['kind'])!=kind:raise ArithmeticError('Wrong retained clock kind')
            tensor=TensorDensity(z['knots'],z['coefficients'],float(z['offset']))
            clock=PositiveClock(kind,tensor,z['window'],float(z['amplitude']))
            world=z['six_source_jets'][0].reshape(-1,3).copy()
        return ClockedCurve(curve,clock),clock,dict(kind=kind,definition=info(path),
            global_positive_derivative_lower=clock.global_derivative_lower,
            coefficient_range=[float(tensor.D.min()),float(tensor.D.max())],
            restored_source_run=c['restore_run'],source_field_scientific_evaluations_repeated=0),world
    count=c['clock_radial_controls'];q=greville(knots_for(count));n=c['clock_angles'];u=2*np.pi*(np.arange(n)+.317)/n
    qq,uu=np.meshgrid(q,u,indexing='ij');W=curve.evaluate(qq.ravel(),uu.ravel())
    speed=norm(W[2]) if kind=='angular' else norm(np.cross(W[1],W[2]))/norm(W[2])
    speed=speed.reshape(len(q),len(u));knots,D=positive_coefficients(q,speed,count)
    tensor=TensorDensity(knots,D,u[0]);amp=1. if kind=='angular' else c['radial_clock_amplitude']
    clock=PositiveClock(kind,tensor,c['clock_window'],amp)
    path=out/('new-clock-'+str(index)+'-source-and-definition.npz')
    np.savez_compressed(path,q=q,u=u,six_source_jets=W.reshape(6,len(q),len(u),3),positive_source_speed=speed,
        **{k:np.asarray(v) for k,v in clock.definition().items()})
    return ClockedCurve(curve,clock),clock,dict(kind=kind,definition=info(path),global_positive_derivative_lower=clock.global_derivative_lower,
        coefficient_range=[float(D.min()),float(D.max())]),W[0]

def main():
    cfg,out=map(Path,sys.argv[1:3]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True);t0=time.perf_counter_ns()
    doc=dict(status='new_wider_physical_seed',scope=c['scope'],old_fields_and_solves_repeated=0,clocks=[],stages=[],errors=[])
    model=None;x=None
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-t0
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
        print('AMBIENT_STADIUM_PROGRESS',json.dumps(dict(status=doc['status'],clocks=len(doc['clocks']),stages=len(doc['stages']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    write()
    try:
        seed=FoldedStadium(c);curve=StadiumCurve(seed);clocks=[];world=None
        doc['proved_new_seed']=dict(diameter_upper=4.684,whole_normal_radius=.471,flat_normal_radius=seed.flat_radius_lower,
            pole_height=seed.height,stadium_length=seed.L,proof_applies_before_real_ambient_changes=True)
        for i,kind in enumerate(c['clock_kinds']):
            curve,clock,record,X=generate_clock(curve,c,out,i,kind)
            if world is None:world=X.copy()
            clocks.append(clock);doc['clocks'].append(record);doc['status']='new_positive_clock_'+str(i);write()
        dummy=AmbientBasis(np.empty((0,3)),np.empty(0),c,seed.height)
        centres,radii,cover=choose_centres(world,dummy.mask(world)[0],c['ambient_centres'],c['ambient_radii'])
        model=AmbientModel(c,seed,curve,clocks,centres,radii);x,fit=model.initial(out)
        doc['new_reference_fit']=fit;doc['real_ambient_basis']=cover
        doc['initial_definition']=save(out,'new-ambient-stadium-initial-definition',model,x,c);write()
        # New coordinate maps must preserve the actual spatial curvatures; inspect the complete starting field below.
        q0=np.array(c['jet_check_q']);u0=np.array(c['jet_check_u']);W=curve.evaluate(q0,u0);checks=[]
        for h in c['jet_check_steps']:
            A=curve.evaluate(q0+h,u0);B=curve.evaluate(q0-h,u0);C=curve.evaluate(q0,u0+h);D=curve.evaluate(q0,u0-h)
            fd=np.stack(((A[0]-B[0])/(2*h),(C[0]-D[0])/(2*h),(A[1]-B[1])/(2*h),
                         (C[1]-D[1])/(2*h),(C[2]-D[2])/(2*h)))
            rel=np.max(norm(fd-W[[1,2,3,4,5]])/np.maximum(1.,norm(W[[1,2,3,4,5]])),axis=1)
            checks.append(dict(step=h,relative_max_by_jet=rel.tolist()))
        doc['new_composite_material_two_jet_check']=checks;write()
        if max(checks[-1]['relative_max_by_jet'])>c['jet_check_tolerance']:raise ArithmeticError('The composite positive-clock two-jets failed')
        w=c['hard_coordinate_width'];nr=c['working_radial_points'];nu=c['working_angles'];ends=np.array(c['collar_stations'])
        q=np.unique(np.r_[0,w*.31,w,ends,(np.arange(nr)+.421)/nr,1-ends,1-w,1-w*.31,1])
        u=2*np.pi*(np.arange(nu)+.383)/nu;grid=model.grid(q,u)
        hard=model.caps(c['hard_angles'],c['hard_sample_radii'])
        doc['complete_clocked_starting_world']=complete(out,'new-ambient-stadium-starting-complete-world',model,x,q,u,hard,c);write()
        reg=np.r_[np.full(model.nshape,c['coefficient_regularization']),np.full(3*model.ng,c['metric_regularization'])]
        lower=np.r_[np.full(model.nshape,-c['maximum_coordinate_coefficient']),np.tile(c['metric_lower'],model.ng)]
        upper=np.r_[np.full(model.nshape,c['maximum_coordinate_coefficient']),np.tile(c['metric_upper'],model.ng)]
        if np.any(x<=lower) or np.any(x>=upper):raise ValueError('Clocked reference coefficients exceed the explicit bounds')
        for stage,opt in enumerate(c['stages']):
            state=grid.state(x);pairs,far,read=diverse_pairs(np.vstack((state['W'][0],hard[0])),np.vstack((state['N'],hard[1])),
                c['test_radius'],c['minimum_ball_distance'])
            evaluations=[];last=[None]
            def checkpoint(v,call,res):
                last[0]=v.copy();evaluations.append(dict(call=call,residual_norm=res))
                if call%c['checkpoint_every']==0:
                    save(out,'new-ambient-stage-'+str(stage)+'-checkpoint',model,v,c)
                    (out/('new-ambient-stage-'+str(stage)+'-evaluations.json')).write_text(json.dumps(evaluations)+'\n')
                    print('AMBIENT_STADIUM_ITERATION',json.dumps(dict(stage=stage,call=call,residual_norm=res)),flush=True)
            objective=ActualObjective(grid,hard,pairs,far,opt,reg,c,checkpoint)
            objective.base=LogObjective(grid,hard,pairs,opt['weights'],reg)
            if stage==0:
                rng=np.random.default_rng(c['gradient_seed']);dx=rng.normal(size=model.size);dx/=norm(dx)
                val=objective.fun(x);J=objective.jac(x);exact=J@dx;h=c['gradient_step']
                fd=(objective.fun(x+h*dx)-objective.fun(x-h*dx))/(2*h);y=rng.normal(size=len(val));y/=norm(y)
                rel=float(norm(fd-exact)/max(1.,norm(fd),norm(exact)));adj=float(abs(y@exact-dx@J.rmatvec(y)))
                doc['new_real_space_log_metric_jacobian']=dict(relative_directional_error=rel,adjoint_error=adj);write()
                if rel>c['gradient_tolerance'] or adj>1e-8:raise ArithmeticError('Actual ambient and logarithmic metric derivative failed')
            start=objective.fun(x)
            try:
                sol=least_squares(objective.fun,x,jac=objective.jac,bounds=(lower,upper),method='trf',tr_solver='lsmr',
                    x_scale=1.,max_nfev=opt['maximum_evaluations'],ftol=1e-10,xtol=1e-10,gtol=1e-9,
                    tr_options=dict(maxiter=opt['lsmr_iterations'],atol=opt['lsmr_tolerance'],btol=opt['lsmr_tolerance']))
                x=sol.x.copy();status=dict(success=bool(sol.success),message=str(sol.message),nfev=int(sol.nfev),njev=int(sol.njev),
                    optimality=float(sol.optimality),initial_residual_norm=float(norm(start)),final_residual_norm=float(norm(sol.fun)))
            finally:
                if last[0] is not None:save(out,'new-ambient-stage-'+str(stage)+'-last-evaluated',model,last[0],c)
                (out/('new-ambient-stage-'+str(stage)+'-evaluations.json')).write_text(json.dumps(evaluations)+'\n')
            stored=save(out,'new-ambient-stage-'+str(stage)+'-selected',model,x,c)
            full=complete(out,'new-ambient-stage-'+str(stage)+'-complete-world',model,x,q,u,hard,c)
            doc['stages'].append(dict(stage=stage,solver=status,selected_definition=stored,starting_pairs=read,
                complete_world=full,metric_is_new_candidate=True,world_shape_really_changes=True))
            doc['status']='new_ambient_bridge_stage_'+str(stage);write()
        held=[]
        for i,(nr,nu,shift) in enumerate(c['independent_layouts']):
            ends=np.asarray(c['held_collar_stations'][i])
            qr=np.unique(np.r_[0,w*.23,w*.79,w+1e-6,ends,(np.arange(nr)+.527)/nr,1-ends,1-w-1e-6,1-w*.79,1-w*.23,1])
            ur=2*np.pi*(np.arange(nu)+shift)/nu
            held.append(complete(out,'new-ambient-held-world-'+str(i),model,x,qr,ur,hard,c))
        doc['independent_same_selected_metric_reads']=held
        gh=model.grid(np.array([0,w*.33,1-w*.33,1]),2*np.pi*(np.arange(101)+.413)/101)
        doc['hard_six_error']=float(abs(gh.state(x)['W']-gh.W0).max())
        doc['final_definition']=save(out,'new-ambient-final-world-and-one-metric',model,x,c)
        doc['complete_mesh']=full_mesh(out,'new-ambient-complete-selected-candidate',model,x,*c['mesh_shape'])
        doc['status']='complete_new_ambient_candidate_retained';write()
    except BaseException as exc:
        doc['status']='partial';doc['errors'].append(dict(error=repr(exc)));traceback.print_exc()
        if model is not None and x is not None:doc['last_complete_definition']=save(out,'new-ambient-partial-definition',model,x,c)
        raise
    finally:
        write();print('AMBIENT_STADIUM_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
