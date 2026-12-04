"""Change the real complete folded stadium and one candidate rotational metric together.
The starting U image has a known distance obstruction. Every solve below changes its Cartesian bridge, not only labels.
"""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.sparse.linalg import LinearOperator
from r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks import FoldedStadium
from r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric import Carrier,Grid,Objective,radial_basis,ball_pairs,plain,info,norm,dot
from r938_solve_the_new_complete_tilted_round_carrier_and_its_actual_fixed_metric_reads import save_state


def diverse_pairs(X,N,r,minimum):
    """Retain inactive close-to-contact pairs too, so the first real change has tube constraints."""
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
            safe_raw=np.where(d2>minimum**2,raw,-1e30)
            for i in range(len(d)):
                for k in set([int(ratio[i].argmax()),int(safe_raw[i].argmax())]):
                    if d2[i,k]>minimum**2:rows.append([start+i,k,sg])
    return np.asarray(rows,dtype=float).reshape(-1,3),np.asarray(far,dtype=int).reshape(-1,2),dict(
        diameter_lower=diam,maximum_signed_ball_defect=maximum,pairs=worst,retained_pairs=len(rows),
        selection='Every source and sign: worst relative and actual defect, including initially inactive contacts')

class FullModel(Carrier):
    def __init__(self,c):
        self.c=c;self.seed=FoldedStadium(c);self.nr=c['radial_controls'];self.ng=c['metric_controls'];self.na=2*c['angular_modes']+1
        self.nshape=self.nr*self.na*3;self.size=self.nshape+3*self.ng
        self.center=np.array([0.,0.,self.seed.rho]);self.bound=c['diameter_limit'];self.cache={}
    def base(self,q,u):
        key=(tuple(q),tuple(u))
        if key not in self.cache:
            W,d=self.seed.grid(q,u);self.cache[key]=(W,d)
        W,d=self.cache[key]
        s=np.minimum(q,1-q);sg=np.where(q<=.5,1.,-1.)
        r=self.seed.radius(s);r1=sg*self.seed.radius(s,nu=1);r2=self.seed.radius(s,nu=2)
        return W.reshape(6,len(q),len(u),3),dict(lapse=np.zeros_like(q)+self.c['end_radial_rate'],radius=r,
            connection=np.zeros_like(q),log_lapse_derivative=np.zeros_like(q),radius_ratio=r1/r,radius_second_ratio=r2/r)
    def initial(self,out):
        w=self.c['hard_coordinate_width'];n=self.c['reference_fit_radial'];m=self.c['reference_fit_angles']
        q=np.unique(np.r_[0,w*.47,w,(np.arange(n)+.417)/n,1-w,1-w*.47,1]);u=2*np.pi*(np.arange(m)+.263)/m
        W,base=self.base(q,u);Iqq=dot(W[1],W[1]);Iqu=dot(W[1],W[2]);Iuu=dot(W[2],W[2])
        p=np.sqrt(np.mean(Iuu,axis=1));a=np.mean(Iqu,axis=1)/(p*p)
        lam=np.sqrt(np.mean(Iqq-2*a[:,None]*Iqu+a[:,None]**2*Iuu,axis=1))
        target=np.column_stack((np.log(lam/base['lapse']),np.log(p/base['radius']),a))
        B,_=radial_basis(q,self.ng,w);G=np.linalg.lstsq(B[0],target,rcond=1e-12)[0]
        x=np.r_[np.zeros(self.nshape),G.ravel()]
        f=out/'new-stadium-reference-fit-and-complete-seed.npz'
        np.savez_compressed(f,q=q,u=u,six_material_jets=W,fit_target=target,metric_coefficients=G)
        return x,dict(definition=info(f),lapse_range=[float(lam.min()),float(lam.max())],
            radius_range=[float(p.min()),float(p.max())],connection_range=[float(a.min()),float(a.max())],
            fitted_coefficient_ranges=np.column_stack((G.min(axis=0),G.max(axis=0))).tolist(),
            original_image_has_known_distance_obstruction=True,fit_is_not_an_isometry=True)
    def caps(self,angles,radial):return self.seed.caps(angles,radial)

class ActualObjective:
    def __init__(self,grid,hard,pairs,far,opt,reg,c,checkpoint):
        self.grid=grid;self.model=grid.model;self.hard=hard;self.pairs=pairs;self.far=far;self.opt=opt;self.c=c
        self.base=Objective(grid,hard,pairs,opt['weights'],reg);self.last=None;self.checkpoint=checkpoint;self.calls=0
    def prepare(self,x):
        if self.last is not None and np.array_equal(x,self.last['x']):return self.last
        z=self.base.prepare(x);state=z['state'];W=state['W'];X=np.vstack((W[0],self.hard[0]));N=np.vstack((state['N'],self.hard[1]))
        ids=self.pairs[:,:2].astype(int);sign=self.pairs[:,2];i,j=ids.T;D=X[j]-X[i];d2=dot(D,D)
        radius=self.c['test_radius'];raw=2*radius*sign*dot(N[i],D)-d2;active=raw>0
        scale=self.opt['actual_ball_weight']/(radius**2*np.sqrt(max(1,len(ids))))
        rr=np.maximum(raw,0)*scale
        dD=(2*radius*sign[:,None]*N[i]-2*D)*active[:,None]*scale
        dN=2*radius*sign[:,None]*D*active[:,None]*scale
        i,j=self.far.T;D=X[j]-X[i];dr=dot(D,D)/self.c['diameter_limit']**2-1
        sd=self.opt['diameter_weight']/np.sqrt(max(1,len(D)))
        rd=np.maximum(dr,0)*sd;dd=2*D/self.c['diameter_limit']**2*(dr>0)[:,None]*sd
        residual=np.r_[z['residual'],rr,rd];self.calls+=1
        self.last=dict(x=x.copy(),residual=residual,state=state,base_count=len(z['residual']),ball_count=len(rr),
            ball_ids=ids,ball_dD=dD,ball_dN=dN,diameter_dD=dd)
        if self.checkpoint:self.checkpoint(x,self.calls,float(norm(residual)))
        return self.last
    def fun(self,x):return self.prepare(x)['residual']
    def jac(self,x):
        z=self.prepare(x);J=self.base.jac(x);grid=self.grid;model=self.model;nb=z['base_count'];npair=z['ball_count']
        W=z['state']['W'];N=z['state']['N'];area=z['state']['area'];n=grid.n
        def mv(dx):
            dx=np.asarray(dx).reshape(-1);C,_=model.split(dx);A=grid.geometry(C)
            cross=np.cross(A[1],W[2])+np.cross(W[1],A[2])
            dnormal=(cross-N*dot(N,cross)[:,None])/np.maximum(area[:,None],1e-14)
            XX=np.vstack((A[0],np.zeros_like(self.hard[0])));NN=np.vstack((dnormal,np.zeros_like(self.hard[1])))
            i,j=z['ball_ids'].T
            rr=dot(z['ball_dD'],XX[j]-XX[i])+dot(z['ball_dN'],NN[i]);i,j=self.far.T
            return np.r_[J@dx,rr,dot(z['diameter_dD'],XX[j]-XX[i])]
        def rmv(y):
            y=np.asarray(y).reshape(-1);A=np.zeros((6,n,3));point=np.zeros((n+len(self.hard[0]),3));normal=np.zeros_like(point)
            i,j=z['ball_ids'].T;v=y[nb:nb+npair,None]
            np.add.at(point,j,v*z['ball_dD']);np.add.at(point,i,-v*z['ball_dD']);np.add.at(normal,i,v*z['ball_dN'])
            i,j=self.far.T;v=y[nb+npair:,None]*z['diameter_dD']
            np.add.at(point,j,v);np.add.at(point,i,-v);A[0]+=point[:n]
            h=normal[:n];v=(h-N*dot(N,h)[:,None])/np.maximum(area[:,None],1e-14)
            A[1]+=np.cross(W[2],v);A[2]+=np.cross(v,W[1])
            return J.rmatvec(y[:nb])+np.r_[grid.geometry_adjoint(A).ravel(),np.zeros(model.ng*3)]
        return LinearOperator((len(z['residual']),model.size),matvec=mv,rmatvec=rmv,dtype=float)

def complete(out,name,model,x,q,u,hard,c):
    grid=model.grid(q,u);state=grid.state(x);path=out/(name+'.npz')
    # Save the full paid field before an expensive all-pair read can fail.
    np.savez_compressed(path,q=q,u=u,six_material_jets=state['W'].reshape(6,len(q),len(u),3),
        unit_normal=state['N'].reshape(len(q),len(u),3),principal_curvatures=state['k'].reshape(len(q),len(u),2),
        reference_lapse=state['lam'].reshape(len(q),len(u))[:,0],
        reference_radius=state['p'].reshape(len(q),len(u))[:,0],reference_connection=state['a'].reshape(len(q),len(u))[:,0])
    X=np.vstack((state['W'][0],hard[0]));N=np.vstack((state['N'],hard[1]))
    _,balls=ball_pairs(X,N,c['test_radius'],c['active_ball_pairs'],c['minimum_ball_distance'])
    return dict(definition=info(path),**grid.summary(x),normal_balls=balls)

def full_mesh(out,name,model,x,nq,nu):
    q=np.linspace(0,1,nq);u=2*np.pi*np.arange(nu)/nu;W=model.grid(q,u).state(x)['W'];verts=W[0].tolist();faces=[]
    for i in range(nq-1):
        for j in range(nu):
            a=i*nu+j;b=(i+1)*nu+j;c=(i+1)*nu+(j+1)%nu;d=i*nu+(j+1)%nu
            faces.extend(((a,b,c),(a,c,d)))
    for side in [0,1]:
        previous=list(range(nu)) if side==0 else list(range((nq-1)*nu,nq*nu))
        sign=1 if side==0 else -1;C=np.array([0.,0.,sign*model.seed.height+model.seed.rho])
        for radius in np.linspace(model.c['hard_radius'],0,6)[1:-1]:
            row=C+np.column_stack((sign*radius*np.cos(u),radius*np.sin(u),np.zeros_like(u)))
            ids=list(range(len(verts),len(verts)+nu));verts.extend(row.tolist())
            for j in range(nu):
                a=previous[j];b=ids[j];cc=ids[(j+1)%nu];d=previous[(j+1)%nu]
                if side==0:faces.extend(((a,cc,b),(a,d,cc)))
                else:faces.extend(((a,b,cc),(a,cc,d)))
            previous=ids
        centre=len(verts);verts.append(C.tolist())
        for j in range(nu):
            if side==0:faces.append((centre,previous[j],previous[(j+1)%nu]))
            else:faces.append((centre,previous[(j+1)%nu],previous[j]))
    path=out/(name+'.obj')
    with path.open('w') as f:
        f.write('# Complete real folded-stadium candidate; a common isometric metric is not asserted.\n')
        for p in verts:f.write('v '+' '.join(format(a,'.12g') for a in p)+'\n')
        for a,b,c in faces:f.write('f '+' '.join(str(i+1) for i in (a,b,c))+'\n')
    if path.stat().st_size>=5000000:raise ValueError('Full mesh exceeds 5 MB')
    return info(path)

def main():
    cfg,out=map(Path,sys.argv[1:3]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True);t0=time.perf_counter_ns()
    doc=dict(status='new_complete_field',scope=c['scope'],old_scientific_fields_or_solves_repeated=0,stages=[],errors=[])
    x=None;model=None
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-t0
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
        print('FOLDED_STADIUM_PROGRESS',json.dumps(dict(status=doc['status'],stages=len(doc['stages']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    write()
    try:
        model=FullModel(c);x,fit=model.initial(out);doc['new_reference_fit']=fit
        doc['proved_seed_parameters']=dict(stadium_length=model.seed.L,pole_height=model.seed.height,flat_tube_radius=model.seed.flat_radius_lower,
            global_bent_radius=.469,global_diameter_upper=4.492,these_bounds_apply_only_to_the_undeformed_seed=True)
        doc['initial_definition']=save_state(out,'new-stadium-initial-controls',model,x,c);write()
        q=np.array(c['jet_check_q']);u=np.array(c['jet_check_u']);W,_=model.seed.evaluate(q,u);checks=[]
        for h in c['jet_check_steps']:
            A,_=model.seed.evaluate(q+h,u);B,_=model.seed.evaluate(q-h,u);C,_=model.seed.evaluate(q,u+h);D,_=model.seed.evaluate(q,u-h)
            fd=np.stack(((A[0]-B[0])/(2*h),(C[0]-D[0])/(2*h),(A[1]-B[1])/(2*h),
                         (C[1]-D[1])/(2*h),(C[2]-D[2])/(2*h)))
            exact=W[[1,2,3,4,5]]
            relative=np.max(norm(fd-exact)/np.maximum(1.,norm(exact)),axis=1)
            checks.append(dict(step=h,relative_max_by_first_and_second_jet=relative.tolist()))
        doc['new_actual_jet_checks']=checks
        cf=dict(c);cf['bend_gauss_nodes']=2*c['bend_gauss_nodes'];fine=FoldedStadium(cf);Wf,_=fine.evaluate(q,u)
        doc['new_bend_integral_precision_check']=dict(coarse_nodes=c['bend_gauss_nodes'],fine_nodes=cf['bend_gauss_nodes'],
            maximum_six_jet_difference=float(abs(W-Wf).max()),check_points=len(q));write()
        if max(checks[-1]['relative_max_by_first_and_second_jet'])>c['jet_check_tolerance']:
            raise ArithmeticError('Actual folded material two-jets fail their new directional check')
        w=c['hard_coordinate_width'];nr=c['working_radial_points'];nu=c['working_angles']
        q=np.unique(np.r_[0,w*.31,w,(np.arange(nr)+.421)/nr,1-w,1-w*.31,1])
        u=2*np.pi*(np.arange(nu)+.383)/nu;grid=model.grid(q,u)
        seed_diag=model.cache[(tuple(q),tuple(u))][1]
        doc['new_complete_chart_diagnostics']=dict(maximum_level_residual=float(abs(seed_diag['flat_field_residual']).max()),
            minimum_ray_slope=float(seed_diag['ray_slope'].min()),minimum_bend_factor=float(seed_diag['bend_factor'].min()),
            minimum_direction_determinant=float(seed_diag['material_direction_determinant'].min()))
        hard=model.caps(c['hard_angles'],c['hard_sample_radii'])
        doc['complete_starting_world']=complete(out,'new-stadium-starting-complete-world',model,x,q,u,hard,c);write()
        mode=np.r_[0,np.repeat(np.arange(1,c['angular_modes']+1),2)]
        rr=c['coefficient_regularization']*np.sqrt(1+(mode/3)**4)[None,:,None]*np.ones((model.nr,1,3))
        reg=np.r_[rr.ravel(),np.full(3*model.ng,c['metric_regularization'])]
        lower=np.r_[np.full(model.nshape,-c['maximum_coordinate_coefficient']),np.tile(c['metric_lower'],model.ng)]
        upper=np.r_[np.full(model.nshape,c['maximum_coordinate_coefficient']),np.tile(c['metric_upper'],model.ng)]
        if np.any(x<=lower) or np.any(x>=upper):raise ValueError('The new fitted reference is outside explicit coefficient bounds')
        for stage,opt in enumerate(c['stages']):
            state=grid.state(x);pairs,far,pair_read=diverse_pairs(np.vstack((state['W'][0],hard[0])),np.vstack((state['N'],hard[1])),
                c['test_radius'],c['minimum_ball_distance'])
            evaluations=[];last=[None]
            def checkpoint(v,call,res):
                last[0]=v.copy();evaluations.append(dict(call=call,residual_norm=res))
                if call%c['checkpoint_every']==0:
                    save_state(out,'new-stadium-stage-'+str(stage)+'-checkpoint',model,v,c)
                    (out/('new-stadium-stage-'+str(stage)+'-evaluations.json')).write_text(json.dumps(evaluations)+'\n')
                    print('FOLDED_STADIUM_ITERATION',json.dumps(dict(stage=stage,call=call,residual_norm=res)),flush=True)
            objective=ActualObjective(grid,hard,pairs,far,opt,reg,c,checkpoint)
            if stage==0:
                rng=np.random.default_rng(c['gradient_seed']);dx=rng.normal(size=model.size);dx/=norm(dx)
                v=objective.fun(x);J=objective.jac(x);exact=J@dx;h=c['gradient_step']
                fd=(objective.fun(x+h*dx)-objective.fun(x-h*dx))/(2*h);y=rng.normal(size=len(v));y/=norm(y)
                rel=float(norm(fd-exact)/max(1.,norm(fd),norm(exact)));adj=float(abs(y@exact-dx@J.rmatvec(y)))
                doc['new_joint_objective_jacobian_check']=dict(relative_directional_error=rel,adjoint_error=adj);write()
                if rel>c['gradient_tolerance'] or adj>1e-8:raise ArithmeticError('New physical objective derivative failed')
            start=objective.fun(x)
            try:
                sol=least_squares(objective.fun,x,jac=objective.jac,bounds=(lower,upper),method='trf',tr_solver='lsmr',
                    x_scale=1.,max_nfev=opt['maximum_evaluations'],ftol=1e-10,xtol=1e-10,gtol=1e-9,
                    tr_options=dict(maxiter=opt['lsmr_iterations'],atol=opt['lsmr_tolerance'],btol=opt['lsmr_tolerance']))
                x=sol.x.copy();status=dict(success=bool(sol.success),message=str(sol.message),nfev=int(sol.nfev),njev=int(sol.njev),
                    optimality=float(sol.optimality),initial_residual_norm=float(norm(start)),final_residual_norm=float(norm(sol.fun)))
            finally:
                if last[0] is not None:save_state(out,'new-stadium-stage-'+str(stage)+'-last-evaluated',model,last[0],c)
                (out/('new-stadium-stage-'+str(stage)+'-evaluations.json')).write_text(json.dumps(evaluations)+'\n')
            saved=save_state(out,'new-stadium-stage-'+str(stage)+'-selected',model,x,c)
            read=complete(out,'new-stadium-stage-'+str(stage)+'-complete-world',model,x,q,u,hard,c)
            doc['stages'].append(dict(stage=stage,solver=status,selected_definition=saved,starting_active_pairs=pair_read,
                complete_world=read,metric_is_new_candidate=True,real_spatial_bridge_changed=True))
            doc['status']='new_complete_spatial_stage_'+str(stage);write()
        held=[]
        for i,(nr,nu,shift) in enumerate(c['independent_layouts']):
            q=np.unique(np.r_[0,w*.23,w*.79,w+1e-6,(np.arange(nr)+.527)/nr,1-w-1e-6,1-w*.79,1-w*.23,1])
            u=2*np.pi*(np.arange(nu)+shift)/nu
            held.append(complete(out,'new-stadium-held-world-'+str(i),model,x,q,u,hard,c))
        doc['independent_same_selected_metric_reads']=held
        gh=model.grid(np.array([0,w*.33,1-w*.33,1]),2*np.pi*(np.arange(101)+.413)/101)
        doc['hard_six_error']=float(abs(gh.state(x)['W']-gh.W0).max())
        doc['final_definition']=save_state(out,'new-stadium-final-controls-and-one-metric',model,x,c)
        doc['complete_mesh']=full_mesh(out,'new-stadium-complete-selected-candidate',model,x,*c['mesh_shape'])
        doc['status']='new_real_space_and_one_metric_continuation_retained';write()
    except BaseException as exc:
        doc['status']='partial';doc['errors'].append(dict(error=repr(exc)));traceback.print_exc()
        if model is not None and x is not None:doc['last_complete_definition']=save_state(out,'new-stadium-partial-controls-and-one-metric',model,x,c)
        raise
    finally:
        write();print('FOLDED_STADIUM_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
