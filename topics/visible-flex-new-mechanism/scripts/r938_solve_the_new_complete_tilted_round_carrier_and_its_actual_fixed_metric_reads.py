"""Run only the new two-tilted-round-disk full-space and common-metric construction."""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric import Carrier,Objective,ball_pairs,plain,info,norm

def save_state(out,name,model,x,c):
    f=out/(name+'.npz')
    np.savez_compressed(f,shape_coefficients=model.split(x)[0],metric_coefficients=model.split(x)[1],
        complete_variables=x,configuration=np.array(json.dumps(c,sort_keys=True)))
    return info(f)

def complete_read(out,name,model,x,q,u,hard,c):
    grid=model.grid(q,u);s=grid.state(x);X=np.vstack((s['W'][0],hard[0]));N=np.vstack((s['N'],hard[1]))
    _,contact=ball_pairs(X,N,c['test_radius'],c['active_ball_pairs'],c['minimum_ball_distance'])
    p=out/(name+'.npz')
    np.savez_compressed(p,q=q,u=u,six_material_jets=s['W'].reshape(6,len(q),len(u),3),
        unit_normal=s['N'].reshape(len(q),len(u),3),reference_lapse=s['lam'].reshape(len(q),len(u))[:,0],
        reference_radius=s['p'].reshape(len(q),len(u))[:,0],reference_connection=s['a'].reshape(len(q),len(u))[:,0])
    return dict(definition=info(p),**grid.summary(x),normal_balls=contact)

def mesh(out,name,model,x,nq,nu):
    q=np.linspace(0,1,nq);u=2*np.pi*np.arange(nu)/nu;W=model.grid(q,u).state(x)['W'];verts=W[0].tolist();faces=[]
    for i in range(nq-1):
        for j in range(nu):
            a=i*nu+j;b=(i+1)*nu+j;c=(i+1)*nu+(j+1)%nu;d=i*nu+(j+1)%nu
            faces.extend(((a,b,c),(a,c,d)))
    for side in [0,1]:
        previous=list(range(0,nu)) if side==0 else list(range((nq-1)*nu,nq*nu))
        sign=1 if side==0 else -1;phase=0 if side==0 else model.c['south_phase']
        C=np.array([0.,0.,sign*model.c['pole_separation']/2]);e=np.array([1.,0.,-sign])/np.sqrt(2);f=np.array([0.,1.,0.])
        for radius in np.linspace(model.c['hard_radius'],0,6)[1:-1]:
            row=C+radius*(e*np.cos(u+phase)[:,None]+f*np.sin(u+phase)[:,None]);ids=list(range(len(verts),len(verts)+nu));verts.extend(row.tolist())
            for j in range(nu):
                a=previous[j];b=ids[j];cc=ids[(j+1)%nu];d=previous[(j+1)%nu]
                if side==0:faces.extend(((a,cc,b),(a,d,cc)))
                else:faces.extend(((a,b,cc),(a,cc,d)))
            previous=ids
        center=len(verts);verts.append(C.tolist())
        for j in range(nu):
            if side==0:faces.append((center,previous[j],previous[(j+1)%nu]))
            else:faces.append((center,previous[(j+1)%nu],previous[j]))
    path=out/(name+'.obj')
    with path.open('w') as f:
        f.write('# A complete candidate surface, not a certified isometric or thick family.\n')
        for p in verts:f.write('v '+' '.join(format(a,'.12g') for a in p)+'\n')
        for a in faces:f.write('f '+' '.join(str(i+1) for i in a)+'\n')
    if path.stat().st_size>=5000000:raise ValueError('The full mesh exceeds the per-file limit')
    return info(path)

def main():
    cfg,out=map(Path,sys.argv[1:3]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True);started=time.perf_counter_ns()
    doc=dict(status='entered',old_worlds_recomputed=0,stages=[],errors=[],scope=c['scope'])
    model=Carrier(c);x=model.initial();grid=None
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-started
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
        print('TILTED_ROUND_PROGRESS',json.dumps(dict(status=doc['status'],stages=len(doc['stages']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    save()
    try:
        w=c['hard_coordinate_width'];q=np.unique(np.r_[0,w*.37,w,(np.arange(c['working_radial_points'])+.313)/c['working_radial_points'],1-w,1-w*.37,1])
        u=2*np.pi*(np.arange(c['working_angles'])+.217)/c['working_angles'];grid=model.grid(q,u)
        hard=model.caps(c['hard_angles'],c['hard_sample_radii'])
        state=grid.state(x);pairs,baseballs=ball_pairs(np.vstack((state['W'][0],hard[0])),np.vstack((state['N'],hard[1])),
            c['test_radius'],c['active_ball_pairs'],c['minimum_ball_distance'])
        doc['initial_definition']=save_state(out,'tilted-round-initial-controls',model,x,c)
        doc['initial']=complete_read(out,'tilted-round-complete-initial-world',model,x,q,u,hard,c);save()
        mode=np.r_[0,np.repeat(np.arange(1,c['angular_modes']+1),2)]
        regshape=c['coefficient_regularization']*np.sqrt(1+(mode/3)**4)[None,:,None]*np.ones((model.nr,1,3))
        reg=np.r_[regshape.ravel(),np.full(model.ng*3,c['metric_regularization'])]
        # This numerical directional check protects the actual six-jet, normal and generalized-eigenvalue Jacobian.
        check=Objective(grid,hard,pairs,c['stages'][0]['weights'],reg)
        rng=np.random.default_rng(c['gradient_seed']);direction=rng.normal(size=model.size);direction/=norm(direction)
        h=c['gradient_step'];base=check.fun(x);J=check.jac(x);analytic=J@direction
        fd=(check.fun(x+h*direction)-check.fun(x-h*direction))/(2*h)
        adjoint=rng.normal(size=len(base));adjoint/=norm(adjoint)
        lhs=float(adjoint@analytic);rhs=float(direction@J.rmatvec(adjoint))
        relative=float(norm(fd-analytic)/max(1.,norm(fd),norm(analytic)))
        doc['jacobian_check']=dict(relative_directional_error=relative,adjoint_error=abs(lhs-rhs),step=h,
            components=['three whitened metric entries','two signed generalized curvatures','world-radius bound',
                        'actual oriented area','reference Gauss curvature','both ordered ball pairs','coefficient regularization'])
        save()
        if relative>c['gradient_tolerance'] or abs(lhs-rhs)>1e-8:raise ArithmeticError('The actual full Jacobian failed its independent directional or adjoint check')
        lower=np.r_[np.full(model.nshape,-c['maximum_coordinate_coefficient']),np.tile(c['metric_lower'],model.ng)]
        upper=np.r_[np.full(model.nshape,c['maximum_coordinate_coefficient']),np.tile(c['metric_upper'],model.ng)]
        for stage,options in enumerate(c['stages']):
            s=grid.state(x);pairs,read=ball_pairs(np.vstack((s['W'][0],hard[0])),np.vstack((s['N'],hard[1])),
                c['test_radius'],c['active_ball_pairs'],c['minimum_ball_distance'])
            evaluations=[];last=[None]
            def checkpoint(v,call,cost):
                last[0]=v.copy();evaluations.append(dict(call=call,residual_norm=cost))
                if call%c['checkpoint_every']==0:
                    save_state(out,'tilted-round-stage-'+str(stage)+'-checkpoint',model,v,c)
                    p=out/('tilted-round-stage-'+str(stage)+'-evaluations.json');p.write_text(json.dumps(evaluations)+'\n')
                    print('TILTED_ROUND_ITERATION',json.dumps(dict(stage=stage,call=call,residual_norm=cost)),flush=True)
            objective=Objective(grid,hard,pairs,options['weights'],reg,checkpoint)
            f0=objective.fun(x);definition=None
            try:
                res=least_squares(objective.fun,x,jac=objective.jac,bounds=(lower,upper),method='trf',tr_solver='lsmr',
                    x_scale=1.,max_nfev=options['maximum_evaluations'],ftol=options['ftol'],xtol=options['xtol'],gtol=options['gtol'],
                    tr_options=dict(maxiter=options['lsmr_iterations'],atol=options['lsmr_tolerance'],btol=options['lsmr_tolerance']))
                x=res.x.copy();status=dict(success=bool(res.success),status=int(res.status),message=str(res.message),
                    nfev=int(res.nfev),njev=int(res.njev),optimality=float(res.optimality),cost=float(res.cost),
                    initial_residual_norm=float(norm(f0)),final_residual_norm=float(norm(res.fun)))
            finally:
                if last[0] is not None:
                    definition=save_state(out,'tilted-round-stage-'+str(stage)+'-last-evaluated',model,last[0],c)
                p=out/('tilted-round-stage-'+str(stage)+'-evaluations.json');p.write_text(json.dumps(evaluations)+'\n')
            accepted=save_state(out,'tilted-round-stage-'+str(stage)+'-selected',model,x,c)
            row=dict(stage=stage,solver=status,selected_definition=accepted,last_evaluated_definition=definition,
                optimized_metric_is_new_candidate=True,working_read=complete_read(out,'tilted-round-stage-'+str(stage)+'-complete-world',model,x,q,u,hard,c))
            doc['stages'].append(row);doc['status']='complete_new_stage_'+str(stage);save()
        held=[]
        for j,(nr,nu,shift) in enumerate(c['independent_layouts']):
            q1=np.unique(np.r_[0,w*.19,w*.81,w+1e-6,(np.arange(nr)+.467)/nr,1-w-1e-6,1-w*.81,1-w*.19,1])
            u1=2*np.pi*(np.arange(nu)+shift)/nu
            held.append(complete_read(out,'tilted-round-held-world-'+str(j),model,x,q1,u1,hard,c))
        doc['independent_same_selected_metric_reads']=held
        # The whole original flat open collars are unchanged by construction; check actual independent samples too.
        uh=2*np.pi*(np.arange(97)+.371)/97;qh=np.array([0,w*.27,1-w*.27,1.])
        g=model.grid(qh,uh);actual=g.state(x)['W'];base=g.W0
        doc['hard_six_error']=float(np.max(abs(actual-base)))
        doc['mesh']=mesh(out,'tilted-round-complete-selected-candidate',model,x,*c['mesh_shape'])
        doc['final_definition']=save_state(out,'tilted-round-final-controls-and-metric',model,x,c)
        doc['status']='new_complete_tilted_round_candidate_retained';save()
    except BaseException as exc:
        doc['errors'].append(dict(error=repr(exc)));doc['status']='partial';traceback.print_exc()
        doc['last_complete_definition']=save_state(out,'tilted-round-partial-controls-and-metric',model,x,c)
        raise
    finally:
        save();print('TILTED_ROUND_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
