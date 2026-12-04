"""New thicker complete sphere: true XYZ, two forward labels, and one common candidate metric."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks import FoldedStadium
from r938_positive_tensor_material_clocks_with_exact_open_collars_and_actual_inverse_two_jets import TensorDensity,PositiveClock,ClockedCurve,StadiumCurve
from r938_pull_smooth_ambient_bridge_directions_back_to_the_complete_material_two_jets import AmbientBasis,choose_centres
from r938_change_a_wider_complete_folded_sphere_in_real_space_after_positive_material_clocks import AmbientModel
from r938_change_the_complete_folded_stadium_bridge_and_one_rotational_metric import ActualObjective,diverse_pairs,full_mesh
from r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric import ball_pairs,norm,dot,info,plain
from r938_use_two_forward_material_labels_and_their_exact_inverse_two_jets_on_a_complete_world import Labels,Reference
from r938_fit_true_world_shape_two_material_labels_and_one_metric_in_the_same_jacobian import JointObjective

def restore_clocks(c,seed):
    row=c['retained_clock_definition'];path=Path('restored')/row['name'];raw=path.read_bytes()
    if len(raw)!=row['bytes'] or hashlib.sha256(raw).hexdigest()!=row['sha256']:raise ArithmeticError('Retained definition mismatch')
    curve=StadiumCurve(seed);clocks=[]
    with np.load(path,allow_pickle=False) as z:
        for i in range(int(z['clock_count'])):
            p='clock_'+str(i)+'_'
            den=TensorDensity(z[p+'knots'],z[p+'coefficients'],float(z[p+'offset']))
            clock=PositiveClock(str(z[p+'kind']),den,z[p+'window'],float(z[p+'amplitude']))
            curve=ClockedCurve(curve,clock);clocks.append(clock)
    return curve,clocks,dict(run=c['restore_run'],definition=info(path),positive_clocks=len(clocks),old_source_evaluations_repeated=0)

def save_definition(out,name,model,labels,x,c):
    ns=model.nshape;nd=labels.size;C=x[:ns].reshape(model.nr,1,3)
    D=x[ns:ns+nd].reshape(labels.nr,labels.na,2);G=x[ns+nd:].reshape(model.ng,3)
    data=dict(shape_coefficients=C,label_coefficients=D,metric_coefficients=G,complete_variables=x,
        configuration=np.array(json.dumps(c,sort_keys=True)),ambient_centres=model.ambient.centres,
        ambient_radii=model.ambient.radii,clock_count=np.array(len(model.clocks)))
    for i,clock in enumerate(model.clocks):
        for key,value in clock.definition().items():data['clock_'+str(i)+'_'+key]=np.asarray(value)
    path=out/(name+'.npz');np.savez_compressed(path,**data);return info(path)

def objective(model,grid,labels,reference,hard,x,opt,c):
    C=x[:model.nshape];gx=np.r_[C,np.zeros(3*model.ng)];s=grid.state(gx)
    pairs,far,read=diverse_pairs(np.vstack((s['W'][0],hard[0])),np.vstack((s['N'],hard[1])),
        c['test_radius'],c['minimum_ball_distance'])
    weights=dict(metric=0.,curvature=opt['curvature_weight'],radius=0.,
        orientation=opt['orientation_weight'],gauss=0.,balls=opt['ball_ratio_weight'])
    oo=dict(weights=weights,actual_ball_weight=opt['actual_ball_weight'],diameter_weight=opt['diameter_weight'])
    reg=np.r_[np.full(model.nshape,c['coefficient_regularization']),np.zeros(3*model.ng)]
    geometry=ActualObjective(grid,hard,pairs,far,oo,reg,c,None)
    return JointObjective(model,grid,labels,reference,geometry,opt,c),read

def complete(out,name,obj,x,hard,c):
    z=obj.prepare(x);W=z['physical']['W'];Z=z['chart']['Z'];M=z['chart']['M'];R=z['reference']
    path=out/(name+'.npz');q=obj.grid.q;u=obj.grid.u
    np.savez_compressed(path,q=q,u=u,six_world_jets=W.reshape(6,len(q),len(u),3),
        six_true_material_jets=Z.reshape(6,len(q),len(u),3),six_forward_labels=M.reshape(6,len(q),len(u),2),
        unit_normal=z['physical']['N'].reshape(len(q),len(u),3),principal_curvatures=z['physical']['k'].reshape(len(q),len(u),2),
        reference_lapse=R['lam'].reshape(len(q),len(u)),reference_radius=R['p'].reshape(len(q),len(u)),
        reference_connection=R['a'].reshape(len(q),len(u)),reference_gauss=R['K'].reshape(len(q),len(u)))
    XX=np.vstack((W[0],hard[0]));NN=np.vstack((z['physical']['N'],hard[1]))
    unused,balls=ball_pairs(XX,NN,c['test_radius'],c['active_ball_pairs'],c['minimum_ball_distance'])
    return dict(definition=info(path),**obj.summary(x),normal_balls=balls)

def admissible(x,model,labels,c):
    ns=model.nshape;nd=labels.size
    if np.max(abs(x[:ns]))>=c['maximum_coordinate_coefficient']:return False
    D=x[ns:ns+nd].reshape(labels.nr,labels.na,2)
    if labels.guard(D)['global_scaled_lipschitz_upper']>=c['maximum_label_lipschitz']:return False
    G=x[ns+nd:].reshape(model.ng,3)
    return bool(np.all(G>np.array(c['metric_lower'])) and np.all(G<np.array(c['metric_upper'])))

def variables_scales(model,labels,c):
    ls=np.empty((labels.nr,labels.na,2));ls[:,:,0]=c['linear_scales']['label_radial'];ls[:,:,1]=c['linear_scales']['label_angular']
    return np.r_[np.full(model.nshape,c['linear_scales']['shape']),ls.ravel(),np.full(3*model.ng,c['linear_scales']['metric'])]

def main():
    cfg,out=map(Path,sys.argv[1:3]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='new_thicker_complete_input',scope=c['scope'],old_scientific_solves_repeated=0,stages=[],errors=[])
    model=None;labels=None;x=None
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        temp=out/'summary.tmp';temp.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');temp.replace(out/'summary.json')
        print('FORWARD_WORLD_PROGRESS',json.dumps(dict(status=doc['status'],stages=len(doc['stages']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    write()
    try:
        seed=FoldedStadium(c);curve,clocks,restored=restore_clocks(c,seed)
        doc['retained_positive_maps']=restored
        doc['new_seed_proof']=dict(diameter_upper=4.704,whole_two_sided_radius=.499,flat_radius_lower=seed.flat_radius_lower,
            pole_height=seed.height,applies_only_before_new_spatial_changes=True)
        w=c['hard_coordinate_width'];nr=c['working_radial_points'];nu=c['working_angles'];ends=np.array(c['collar_stations'])
        q=np.unique(np.r_[0,w*.31,w,ends,(np.arange(nr)+.421)/nr,1-ends,1-w,1-w*.31,1])
        u=2*np.pi*(np.arange(nu)+.383)/nu;qq,uu=np.meshgrid(q,u,indexing='ij')
        W=curve.evaluate(qq.ravel(),uu.ravel()).reshape(6,len(q),len(u),3)
        source=out/'new-thicker-complete-working-source.npz';np.savez_compressed(source,q=q,u=u,six_material_jets=W)
        doc['first_new_thicker_source']=info(source);write()
        dummy=AmbientBasis(np.empty((0,3)),np.empty(0),c,seed.height)
        world=W[0].reshape(-1,3)
        centres,radii,cover=choose_centres(world,dummy.mask(world)[0],c['ambient_centres'],c['ambient_radii'])
        model=AmbientModel(c,seed,curve,clocks,centres,radii);model.cache[(tuple(q),tuple(u))]=W
        oldx,fit=model.initial(out);grid=model.grid(q,u);labels=Labels(q,u,c);ref=Reference(c,seed)
        x=np.r_[oldx[:model.nshape],np.zeros(labels.size),oldx[model.nshape:]]
        doc['new_reference_fit']=fit;doc['new_world_basis']=cover
        doc['initial_definition']=save_definition(out,'new-forward-initial-definition',model,labels,x,c)
        hard=model.caps(c['hard_angles'],c['hard_sample_radii'])
        obj,pair_read=objective(model,grid,labels,ref,hard,x,c['stages'][0],c)
        doc['complete_initial_world']=complete(out,'new-forward-complete-initial-world',obj,x,hard,c)
        if not admissible(x,model,labels,c):raise ArithmeticError('The new initial complete definition violates its explicit bounds')
        rng=np.random.default_rng(c['gradient_seed']);probe=x+c['gradient_probe']*rng.normal(size=len(x))
        if not admissible(probe,model,labels,c):raise ArithmeticError('The joint derivative probe is inadmissible')
        dx=rng.normal(size=len(x));dx/=norm(dx);h=c['gradient_step']
        y=obj.fun(probe);J=obj.jac(probe);direct=J@dx
        fd=(obj.fun(probe+h*dx)-obj.fun(probe-h*dx))/(2*h)
        v=rng.normal(size=len(y));v/=norm(v)
        rel=float(norm(fd-direct)/max(1.,norm(fd),norm(direct)));adj=float(abs(v@direct-dx@J.rmatvec(v)))
        f=out/'new-forward-full-jacobian-direction.npz';np.savez_compressed(f,probe=probe,direction=dx,actual_direction=direct,finite_difference=fd)
        doc['new_joint_jacobian']=dict(relative_directional_error=rel,adjoint_error=adj,definition=info(f),
            includes_both_labels_actual_xyz_reference_and_true_gauss=True);write()
        if rel>c['gradient_tolerance'] or adj>1e-8:raise ArithmeticError('The exact joint forward-label Jacobian failed')
        scales=variables_scales(model,labels,c)
        for stage,opt in enumerate(c['stages']):
            obj,pair_read=objective(model,grid,labels,ref,hard,x,opt,c);iterations=[];damping=opt['initial_damping']
            for it in range(opt['iterations']):
                values=obj.fun(x);old=float(norm(values));J=obj.jac(x)
                def mv(z):return J@(scales*np.asarray(z).reshape(-1))
                def rmv(z):return scales*J.rmatvec(np.asarray(z).reshape(-1))
                A=LinearOperator(J.shape,matvec=mv,rmatvec=rmv,dtype=float)
                step=lsmr(A,-values,damp=damping,atol=opt['lsmr_tolerance'],btol=opt['lsmr_tolerance'],maxiter=opt['lsmr_iterations'])
                direction=scales*step[0];trials=[];accepted=None
                for alpha in c['step_scales']:
                    test=x+alpha*direction
                    if not admissible(test,model,labels,c):
                        trials.append(dict(alpha=alpha,admissible=False));continue
                    result=obj.fun(test);new=float(norm(result));trials.append(dict(alpha=alpha,admissible=True,residual_norm=new))
                    if np.isfinite(new) and new<old*(1-1e-6*alpha):
                        x=test;accepted=alpha;damping=max(opt['minimum_damping'],damping*.7);break
                if accepted is None:damping*=5
                record=dict(iteration=it,lsmr_stop=int(step[1]),lsmr_iterations=int(step[2]),lsmr_residual=float(step[3]),
                    previous_residual=old,accepted_scale=accepted,next_damping=damping,trials=trials,
                    current=obj.summary(x))
                record['definition']=save_definition(out,'new-forward-stage-'+str(stage)+'-iteration-'+str(it),model,labels,x,c)
                iterations.append(record)
                (out/('new-forward-stage-'+str(stage)+'-iterations.json')).write_text(json.dumps(plain(iterations),allow_nan=False)+'\n')
                print('FORWARD_WORLD_ITERATION',json.dumps(dict(stage=stage,iteration=it,accepted_scale=accepted,
                    metric_max=record['current']['maximum_relative_metric_error'],curvature=record['current']['maximum_principal_curvature'],
                    chart_bound=record['current']['global_material_guard']['global_scaled_lipschitz_upper'])),flush=True)
            field=complete(out,'new-forward-stage-'+str(stage)+'-complete-world',obj,x,hard,c)
            doc['stages'].append(dict(stage=stage,starting_pairs=pair_read,iterations=iterations,complete_world=field))
            doc['status']='new_joint_world_stage_'+str(stage);write()
        held=[]
        for i,(nr,nu,shift) in enumerate(c['independent_layouts']):
            ends=np.asarray(c['held_collar_stations'][i])
            qr=np.unique(np.r_[0,w*.23,w*.79,w+1e-6,ends,(np.arange(nr)+.527)/nr,1-ends,1-w-1e-6,1-w*.79,1])
            ur=2*np.pi*(np.arange(nu)+shift)/nu;hg=model.grid(qr,ur);hl=Labels(qr,ur,c)
            ho,unused=objective(model,hg,hl,ref,hard,x,c['stages'][-1],c)
            held.append(complete(out,'new-forward-held-complete-world-'+str(i),ho,x,hard,c))
        doc['independent_same_selected_metric_reads']=held
        hq=np.array([0,w*.33,1-w*.33,1]);hu=2*np.pi*(np.arange(101)+.413)/101
        hg=model.grid(hq,hu);hl=Labels(hq,hu,c);C,D,G=obj.split(x)
        doc['hard_world_six_error']=float(abs(hg.geometry(C)).max())
        doc['hard_label_six_error']=float(abs(hl.values(D)).max())
        doc['final_definition']=save_definition(out,'new-forward-final-complete-definition',model,labels,x,c)
        doc['complete_mesh']=full_mesh(out,'new-forward-complete-selected-world',model,obj.physical_vector(C),*c['mesh_shape'])
        doc['status']='complete_new_joint_candidate_retained';write()
    except BaseException as exc:
        doc['status']='partial';doc['errors'].append(dict(error=repr(exc)));traceback.print_exc()
        if model is not None and labels is not None and x is not None:
            doc['last_complete_definition']=save_definition(out,'new-forward-partial-definition',model,labels,x,c)
        raise
    finally:
        write();print('FORWARD_WORLD_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
