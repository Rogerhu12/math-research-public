"""Continue the saved complete tilted-disk map with true spatial lens exclusion and refreshed global ball constraints.
No earlier solve or complete field is rerun. Knot insertion exactly retains the saved position and metric before new updates.
"""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import least_squares
from scipy.sparse.linalg import LinearOperator
from r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric import Carrier,Objective,radial_basis,plain,info,norm,dot
from r938_solve_the_new_complete_tilted_round_carrier_and_its_actual_fixed_metric_reads import save_state,complete_read,mesh

def verify(p,h):
    if hashlib.sha256(p.read_bytes()).hexdigest()!=h:raise ValueError('Saved input hash failed: '+str(p))
def exact_insert(C,old_n,new_n,w):
    _,knots=radial_basis(np.array([.5]),old_n,w)
    _,target=radial_basis(np.array([.5]),new_n,w)
    padded=np.zeros((old_n+6,)+C.shape[1:]);padded[3:-3]=C
    sp=BSpline(knots,padded,5)
    existing=set(knots.tolist())
    for k in np.unique(target):
        if float(k) not in existing:sp=sp.insert_knot(float(k))
    if len(sp.t)!=len(target) or np.max(abs(sp.t-target))>2e-14:raise ValueError('The requested knot refinement is not nested')
    return sp.c[3:-3].copy()
def diverse_pairs(X,N,r,minimum):
    """Two directions, one worst ratio and one worst actual penetration for each source point."""
    rows=[];far=[];maximum=[-1e30,-1e30];worst=[None,None];diam=0.
    for start in range(0,len(X),96):
        d=X[None]-X[start:start+96,None];d2=dot(d,d);nd=np.einsum('ik,ijk->ij',N[start:start+96],d)
        diam=max(diam,float(np.sqrt(d2.max())))
        far.extend([[start+i,int(d2[i].argmax())] for i in range(len(d2))])
        for j,sg in enumerate((1.,-1.)):
            raw=np.where(d2>1e-12,2*r*sg*nd-d2,-1e30)
            ij=np.unravel_index(raw.argmax(),raw.shape)
            if raw[ij]>maximum[j]:maximum[j]=float(raw[ij]);worst[j]=[start+int(ij[0]),int(ij[1])]
            ratio=np.where(d2>minimum**2,raw/np.maximum(d2,1e-14),-1e30)
            for i in range(len(d)):
                for k in set([int(ratio[i].argmax()),int(raw[i].argmax())]):
                    if raw[i,k]>0 and d2[i,k]>minimum**2:rows.append([start+i,k,sg])
    return np.asarray(rows,dtype=float).reshape(-1,3),np.asarray(far,dtype=int).reshape(-1,2),dict(diameter_lower=diam,maximum_signed_ball_defect=maximum,
        pairs=worst,active_pairs=len(rows),selection='Each source, each normal sign: worst ratio and worst raw defect')
def lens_centers(c):
    a=c['hard_radius'];H=c['pole_separation']/2;t=np.asarray(c['lens_angles'])
    ap=np.stack((a*np.cos(t)/np.sqrt(2),a*np.sin(t),H-a*np.cos(t)/np.sqrt(2)),axis=1)
    am=ap.copy();am[:,2]*=-1
    far=c['pole_separation']+np.sqrt(2)*a*np.cos(t)
    k=np.sqrt((1+1e-6)/(1-1e-6))
    if min(far)<=2*np.pi*c['lens_reach_lower']*k:raise ValueError('A lens has no proved half-turn contradiction')
    return np.stack((ap,am),axis=1)
def lens_data(X,c):
    centers=lens_centers(c);d=X[None,None]-centers[:,:,None]
    d2=dot(d,d);which=np.argmax(d2,axis=1)
    chosen=np.take_along_axis(d,which[:,None,:,None],axis=1)[:,0]
    vv=np.take_along_axis(d2,which[:,None,:],axis=1)[:,0]
    value=1-vv/(4*c['lens_reach_lower']**2);active=value>0
    derivative=-2*chosen/(4*c['lens_reach_lower']**2)
    derivative*=active[:,:,None]
    return np.maximum(value,0),derivative
def lens_summary(X,c):
    v,_=lens_data(X,c);at=np.unravel_index(v.argmax(),v.shape)
    return dict(maximum_dimensionless_lens_penetration=float(v.max()),violating_points=int(np.any(v>0,axis=0).sum()),
        tested_points=len(X),worst_lens=int(at[0]),worst_point=int(at[1]),worst_position=X[at[1]].tolist(),
        radius=2*c['lens_reach_lower'])
class LensObjective:
    def __init__(self,grid,hard,pairs,far,weights,reg,c,checkpoint):
        self.base=Objective(grid,hard,pairs,weights,reg);self.grid=grid;self.model=grid.model
        self.c=c;self.hard=hard;self.far=far;self.checkpoint=checkpoint;self.last=None;self.calls=0
    def prepare(self,x):
        if self.last is not None and np.array_equal(self.last['x'],x):return self.last
        z=self.base.prepare(x);v,d=lens_data(z['state']['W'][0],self.c)
        scale=self.c['lens_weight']/np.sqrt(v.size);v*=scale;d*=scale
        X=np.vstack((z['state']['W'][0],self.hard[0]));i,j=self.far.T;D=X[j]-X[i]
        raw=dot(D,D)/self.c['diameter_limit']**2-1;scaleD=self.c['diameter_weight']/np.sqrt(len(D))
        rd=np.maximum(raw,0)*scaleD;dD=2*D/self.c['diameter_limit']**2*(raw>0)[:,None]*scaleD
        r=np.r_[z['residual'],v.ravel(),rd]
        self.last=dict(x=x.copy(),residual=r,lens=d,base_count=len(z['residual']),diameter_gradient=dD)
        self.calls+=1
        if self.checkpoint:self.checkpoint(x,self.calls,float(norm(r)))
        return self.last
    def fun(self,x):return self.prepare(x)['residual']
    def jac(self,x):
        z=self.prepare(x);J=self.base.jac(x);grid=self.grid;nb=z['base_count'];dd=z['lens'];model=self.model;nl=dd.shape[0]*dd.shape[1]
        def mv(dx):
            dx=np.asarray(dx).reshape(-1);C,_=model.split(dx)
            A=np.einsum('ir,rkc,jk->ijc',grid.R[0],C,grid.U[0],optimize=True).reshape(grid.n,3)
            XX=np.vstack((A,np.zeros_like(self.hard[0])));i,j=self.far.T
            return np.r_[J@dx,np.einsum('lnc,nc->ln',dd,A).ravel(),dot(z['diameter_gradient'],XX[j]-XX[i])]
        def rmv(y):
            y=np.asarray(y).reshape(-1);yp=y[nb:nb+nl].reshape(dd.shape[:2]);h=np.einsum('ln,lnc->nc',yp,dd)
            p=np.zeros((grid.n+len(self.hard[0]),3));i,j=self.far.T;hh=y[nb+nl:,None]*z['diameter_gradient']
            np.add.at(p,j,hh);np.add.at(p,i,-hh);h+=p[:grid.n]
            C=np.einsum('ir,ijc,jk->rkc',grid.R[0],h.reshape(*grid.shape,3),grid.U[0],optimize=True)
            return J.rmatvec(y[:nb])+np.r_[C.ravel(),np.zeros(model.ng*3)]
        return LinearOperator((len(z['residual']),model.size),matvec=mv,rmatvec=rmv,dtype=float)
def main():
    cfg,out,saved=map(Path,sys.argv[1:4]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True);t0=time.perf_counter_ns()
    doc=dict(status='restoring',source_run=c['source_run'],old_solves_repeated=0,old_complete_fields_recomputed=0,
        stages=[],errors=[],scope=c['scope'])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-t0
        t=out/'summary.tmp';t.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');t.replace(out/'summary.json')
        print('TILTED_LENS_PROGRESS',json.dumps(dict(status=doc['status'],stages=len(doc['stages']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    write();x=None;model=None
    try:
        control=saved/c['saved_control'];world=saved/c['saved_world'];old_summary=saved/'summary.json'
        for p,h in [(control,c['saved_control_sha256']),(world,c['saved_world_sha256']),(old_summary,c['saved_summary_sha256'])]:verify(p,h)
        old=json.loads(old_summary.read_bytes())
        with np.load(control,allow_pickle=False) as data:
            oldc=json.loads(str(data['configuration']));oldx=data['complete_variables'].copy()
            C=data['shape_coefficients'].copy();G=data['metric_coefficients'].copy()
        for key in c['unchanged_geometry_keys']:
            if oldc[key]!=c[key]:raise ValueError('The saved map must not silently change before exact insertion: '+key)
        model=Carrier(c)
        C=exact_insert(C,oldc['radial_controls'],c['radial_controls'],c['hard_coordinate_width'])
        G=exact_insert(G,oldc['metric_controls'],c['metric_controls'],c['hard_coordinate_width'])
        x=np.r_[C.ravel(),G.ravel()]
        doc['exact_knot_insertion']=dict(old_shape_controls=oldc['radial_controls'],new_shape_controls=c['radial_controls'],
            old_metric_controls=oldc['metric_controls'],new_metric_controls=c['metric_controls'],
            defining_identity='Repeated exact BSpline knot insertion; all six jets and the metric functions represent the same functions',
            stored_definition=save_state(out,'lens-exactly-inserted-start',model,x,c))
        hard=model.caps(c['hard_angles'],c['hard_sample_radii'])
        with np.load(world,allow_pickle=False) as data:
            XX=np.vstack((data['six_material_jets'][0].reshape(-1,3),hard[0]))
            NN=np.vstack((data['unit_normal'].reshape(-1,3),hard[1]))
            oldq=data['q'].copy();oldu=data['u'].copy()
        examples=[]
        saved_read=old['independent_same_selected_metric_reads'][c['saved_read_index']]
        for sg,ij in zip([1,-1],saved_read['normal_balls']['pairs']):
            i,j=ij;D=XX[j]-XX[i]
            examples.append(dict(sign=sg,indices=ij,source_position=XX[i].tolist(),target_position=XX[j].tolist(),
                source_normal=NN[i].tolist(),chord_length=float(norm(D)),
                signed_defect=float(2*c['test_radius']*sg*dot(NN[i],D)-dot(D,D))))
        doc['new_diagnostics_from_saved_arrays']=dict(source_info=info(world),saved_bad_pairs=examples,
            lens=lens_summary(XX,c),old_selected_metrics=saved_read)
        write()
        w=c['hard_coordinate_width'];nr=c['working_radial_points'];nu=c['working_angles']
        q=np.unique(np.r_[0,w*.31,w,(np.arange(nr)+.421)/nr,1-w,1-w*.31,1])
        u=2*np.pi*(np.arange(nu)+.383)/nu;grid=model.grid(q,u)
        mode=np.r_[0,np.repeat(np.arange(1,c['angular_modes']+1),2)]
        regshape=c['coefficient_regularization']*np.sqrt(1+(mode/3)**4)[None,:,None]*np.ones((model.nr,1,3))
        reg=np.r_[regshape.ravel(),np.full(model.ng*3,c['metric_regularization'])]
        lower=np.r_[np.full(model.nshape,-c['maximum_coordinate_coefficient']),np.tile(c['metric_lower'],model.ng)]
        upper=np.r_[np.full(model.nshape,c['maximum_coordinate_coefficient']),np.tile(c['metric_upper'],model.ng)]
        if np.any(x<=lower) or np.any(x>=upper):raise ValueError('Restored coefficients do not fit the new explicit bounds')
        for stage,opt in enumerate(c['stages']):
            state=grid.state(x);pairs,far,read=diverse_pairs(np.vstack((state['W'][0],hard[0])),np.vstack((state['N'],hard[1])),
                c['test_radius'],c['minimum_ball_distance'])
            evaluations=[];last=[None]
            def checkpoint(v,call,res):
                last[0]=v.copy();evaluations.append(dict(call=call,residual_norm=res))
                if call%c['checkpoint_every']==0:
                    save_state(out,'lens-stage-'+str(stage)+'-checkpoint',model,v,c)
                    (out/('lens-stage-'+str(stage)+'-evaluations.json')).write_text(json.dumps(evaluations)+'\n')
                    print('TILTED_LENS_ITERATION',json.dumps(dict(stage=stage,call=call,residual_norm=res)),flush=True)
            objective=LensObjective(grid,hard,pairs,far,opt['weights'],reg,c,checkpoint)
            if stage==0:
                rng=np.random.default_rng(c['gradient_seed']);direction=rng.normal(size=model.size);direction/=norm(direction)
                v=objective.fun(x);J=objective.jac(x);analytic=J@direction;h=c['gradient_step']
                fd=(objective.fun(x+h*direction)-objective.fun(x-h*direction))/(2*h)
                test=rng.normal(size=len(v));test/=norm(test)
                rel=float(norm(fd-analytic)/max(1.,norm(fd),norm(analytic)))
                adj=float(abs(test@analytic-direction@J.rmatvec(test)))
                doc['new_objective_jacobian_check']=dict(relative_directional_error=rel,adjoint_error=adj,step=h);write()
                if rel>c['gradient_tolerance'] or adj>1e-8:raise ArithmeticError('The new lens objective Jacobian failed')
            f0=objective.fun(x)
            try:
                sol=least_squares(objective.fun,x,jac=objective.jac,bounds=(lower,upper),method='trf',tr_solver='lsmr',
                    x_scale=1.,max_nfev=opt['maximum_evaluations'],ftol=1e-10,xtol=1e-10,gtol=1e-9,
                    tr_options=dict(maxiter=opt['lsmr_iterations'],atol=opt['lsmr_tolerance'],btol=opt['lsmr_tolerance']))
                x=sol.x.copy()
                status=dict(success=bool(sol.success),message=str(sol.message),nfev=int(sol.nfev),njev=int(sol.njev),
                    optimality=float(sol.optimality),initial_residual_norm=float(norm(f0)),final_residual_norm=float(norm(sol.fun)))
            finally:
                if last[0] is not None:save_state(out,'lens-stage-'+str(stage)+'-last-evaluated',model,last[0],c)
                (out/('lens-stage-'+str(stage)+'-evaluations.json')).write_text(json.dumps(evaluations)+'\n')
            stored=save_state(out,'lens-stage-'+str(stage)+'-selected',model,x,c)
            complete=complete_read(out,'lens-stage-'+str(stage)+'-complete-world',model,x,q,u,hard,c)
            latest=grid.state(x)
            doc['stages'].append(dict(stage=stage,solver=status,selected_definition=stored,starting_active_pairs=read,
                complete_world=complete,lens=lens_summary(latest['W'][0],c),metric_is_new_candidate=True))
            doc['status']='selected_new_lens_stage_'+str(stage);write()
        held=[]
        for i,(nr,nu,shift) in enumerate(c['independent_layouts']):
            qr=np.unique(np.r_[0,w*.23,w*.79,w+1e-6,(np.arange(nr)+.527)/nr,1-w-1e-6,1-w*.79,1-w*.23,1])
            ur=2*np.pi*(np.arange(nu)+shift)/nu
            read=complete_read(out,'lens-held-world-'+str(i),model,x,qr,ur,hard,c)
            read['lens']=lens_summary(model.grid(qr,ur).state(x)['W'][0],c)
            held.append(read)
        doc['independent_same_selected_metric_reads']=held
        gh=model.grid(np.array([0,w*.33,1-w*.33,1]),2*np.pi*(np.arange(101)+.413)/101)
        doc['hard_six_error']=float(np.max(abs(gh.state(x)['W']-gh.W0)))
        doc['final_definition']=save_state(out,'lens-final-controls-and-metric',model,x,c)
        doc['mesh']=mesh(out,'lens-complete-selected-candidate',model,x,*c['mesh_shape'])
        doc['status']='new_lens_spatial_continuation_retained';write()
    except BaseException as e:
        doc['status']='partial';doc['errors'].append(dict(error=repr(e)));traceback.print_exc()
        if model is not None and x is not None:doc['last_complete_definition']=save_state(out,'lens-partial-controls-and-metric',model,x,c)
        raise
    finally:
        write();print('TILTED_LENS_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
