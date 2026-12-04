"""Continue the better complete world by composing new positive maps after its retained material chart."""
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
from r938_compose_certified_positive_maps_after_the_retained_better_material_chart import (
    ComposedLabels as Labels,Reference,MaterialJointObjective as JointObjective,
    load_material_layers,layer_record,layer_on_six,layer_arrays,equilibrated_scales)


class AmbientChangeCurve:
    def __init__(self,base,ambient,C):self.base=base;self.ambient=ambient;self.C=C
    def evaluate(self,q,u):
        W=self.base.evaluate(q,u);B,unused=self.ambient.material(W)
        return W+(B.reshape(6*len(q),len(self.C))@self.C[:,0]).reshape(6,len(q),3)

def compose_saved_ambient(curve,definition,seed):
    if 'base_shape_coefficients' in definition:
        parent={k[5:]:v for k,v in definition.items() if k.startswith('base_')}
        curve=compose_saved_ambient(curve,parent,seed)
    config=json.loads(str(definition['configuration']))
    ambient=AmbientBasis(definition['ambient_centres'],definition['ambient_radii'],config,seed.height)
    return AmbientChangeCurve(curve,ambient,definition['shape_coefficients'])

def read_retained(row):
    path=Path('restored')/row['name'];raw=path.read_bytes()
    if len(raw)!=row['bytes'] or hashlib.sha256(raw).hexdigest()!=row['sha256']:raise ArithmeticError('A retained whole field changed')
    return path

def restored_worlds(c):
    fields=[]
    for row in c['retained_world_fields']:
        path=read_retained(row)
        with np.load(path,allow_pickle=False) as z:
            fields.append(dict(q=z['q'].copy(),u=z['u'].copy(),W=z['six_world_jets'].copy(),
                k=z['principal_curvatures'].copy(),M=z['six_forward_labels'].copy().reshape(6,-1,2),definition=info(path)))
    return fields

def extra_curvature_centres(fields,ambient,c):
    X=np.concatenate([a['W'][0].reshape(-1,3) for a in fields])
    K=np.concatenate([abs(a['k']).max(axis=-1).ravel() for a in fields])
    free=ambient.mask(X)[0]>c['curvature_centre_mask_minimum'];score=np.where(free,K,-1.);chosen=[]
    for unused in range(c['curvature_centres']):
        j=int(np.argmax(score))
        if score[j]<0:break
        chosen.append(j)
        score[norm(X-X[j])<c['curvature_centre_separation']]=-1.
    return X[chosen],K[chosen]

def transform_retained_mesh(out,name,model,C,c):
    source=read_retained(c['retained_mesh']);lines=source.read_text().splitlines()
    indices=[i for i,line in enumerate(lines) if line.startswith('v ')]
    X=np.array([[float(s) for s in lines[i].split()[1:4]] for i in indices]);Y=[]
    for start in range(0,len(X),c['ambient_batch']):
        A=X[start:start+c['ambient_batch']];B,unused,unused2=model.ambient.world(A);Y.extend(A+B@C[:,0])
    for i,v in zip(indices,Y):lines[i]='v '+' '.join(format(float(z),'.14g') for z in v)
    path=out/(name+'.obj');path.write_text('\n'.join(lines)+'\n');return info(path)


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
    if hasattr(model,'base_definition'):
        data.update({'base_'+key:value for key,value in model.base_definition.items()})
        data['geometry_composition_depth']=np.array(int(model.base_definition.get('geometry_composition_depth',1))+1)
    data.update(layer_arrays(model.material_layers))
    data['material_map_kind']=np.array('positive outer T after all saved certified forward maps')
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
    if not labels.guard(D)['admissible']:return False
    G=x[ns+nd:].reshape(model.ng,3)
    return bool(np.all(G>np.array(c['metric_lower'])) and np.all(G<np.array(c['metric_upper'])))

def variables_scales(model,labels,c):
    ls=np.empty((labels.nr,labels.na,2));ls[:,:,0]=c['linear_scales']['label_radial'];ls[:,:,1]=c['linear_scales']['label_angular']
    return np.r_[np.full(model.nshape,c['linear_scales']['shape']),ls.ravel(),np.full(3*model.ng,c['linear_scales']['metric'])]

def main():
    cfg,out=map(Path,sys.argv[1:3]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='retained_better_world_and_material_map',scope=c['scope'],old_scientific_solves_repeated=0,stages=[],errors=[])
    model=None;labels=None;x=None
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        temp=out/'summary.tmp';temp.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');temp.replace(out/'summary.json')
        print('COMPOSED_WORLD_PROGRESS',json.dumps(dict(status=doc['status'],stages=len(doc['stages']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    write()
    try:
        seed=FoldedStadium(c);curve,clocks,restored=restore_clocks(c,seed)
        doc['retained_positive_maps']=restored
        definition=read_retained(c['retained_clock_definition'])
        with np.load(definition,allow_pickle=False) as z:old={key:z[key].copy() for key in z.files}
        oldc=json.loads(str(old['configuration']))
        for key in ('sheet_half_width','bend_radius','parallel_radius','axis_smoothing','edge_smoothing','bend_smoothing'):
            if c[key]!=oldc[key]:raise ArithmeticError('The retained geometry has different physical parameters')
        curve=compose_saved_ambient(curve,old,seed)
        fields=restored_worlds(c);working=fields[c['working_retained_field']];q=working['q'];u=working['u'];W=working['W'];w=c['hard_coordinate_width']
        doc['retained_whole_world_fields']=[a['definition'] for a in fields]
        doc['original_seed_proof']=dict(diameter_upper=4.704,whole_two_sided_radius=.499,
            applies_to_original_seed_only_not_to_the_retained_or_new_candidate=True)
        dummy=AmbientBasis(np.empty((0,3)),np.empty(0),c,seed.height);world=W[0].reshape(-1,3)
        centres,radii,cover=choose_centres(world,dummy.mask(world)[0],c['ambient_centres'],c['ambient_radii'])
        hot,curv=extra_curvature_centres(fields,dummy,c)
        centres=np.vstack((centres,hot));radii=np.r_[radii,np.full(len(hot),c['curvature_centre_radius'])]
        cover.update(new_real_curvature_centres=len(hot),retained_curvature_values=curv.tolist())
        model=AmbientModel(c,seed,curve,clocks,centres,radii);model.base_definition=old
        for a in fields:model.cache[(tuple(a['q']),tuple(a['u']))]=a['W']
        model.material_layers=load_material_layers(old)
        material_cache={(tuple(a['q']),tuple(a['u'])):a['M'] for a in fields}
        grid=model.grid(q,u);labels=Labels(q,u,c,model.material_layers,material_cache);ref=Reference(c,seed)
        if old['label_coefficients'].shape!=(labels.nr,labels.na,2):raise ArithmeticError('Retained material basis mismatch')
        x=np.r_[np.zeros(model.nshape),np.zeros(labels.size),old['metric_coefficients'].ravel()]
        fit=dict(retained_definition=info(definition),reference_refits_repeated=0,old_spatial_stages_repeated=0,
            unchanged_initial_reference=True,unchanged_initial_material_six_jets=True,
            unchanged_initial_complete_world=True)
        doc['new_reference_fit']=fit;doc['new_world_basis']=cover
        doc['initial_definition']=save_definition(out,'composed-initial-definition',model,labels,x,c)
        hard=model.caps(c['hard_angles'],c['hard_sample_radii'])
        obj,pair_read=objective(model,grid,labels,ref,hard,x,c['stages'][0],c)
        doc['initial_whole_cell_chart']=labels.guard(np.zeros((labels.nr,labels.na,2)))
        doc['initial_world_and_metric']=dict(restored_run=c['restore_run'],repeated_spatial_source_evaluations=0,
            complete_read=obj.summary(x),initial_material_six_difference=float(abs(labels.evaluate(np.zeros((labels.nr,labels.na,2)))-working['M']).max()))
        if not admissible(x,model,labels,c):raise ArithmeticError('The new initial complete definition violates its explicit bounds')
        rng=np.random.default_rng(c['gradient_seed']);probe=x+c['gradient_probe']*rng.normal(size=len(x))
        if not admissible(probe,model,labels,c):raise ArithmeticError('The joint derivative probe is inadmissible')
        dx=rng.normal(size=len(x));dx/=norm(dx);h=c['gradient_step']
        y=obj.fun(probe);J=obj.jac(probe);direct=J@dx
        fd=(obj.fun(probe+h*dx)-obj.fun(probe-h*dx))/(2*h)
        v=rng.normal(size=len(y));v/=norm(v)
        rel=float(norm(fd-direct)/max(1.,norm(fd),norm(direct)));adj=float(abs(v@direct-dx@J.rmatvec(v)))
        f=out/'composed-full-jacobian-direction.npz';np.savez_compressed(f,probe=probe,direction=dx,actual_direction=direct,finite_difference=fd)
        doc['new_joint_jacobian']=dict(relative_directional_error=rel,adjoint_error=adj,definition=info(f),
            includes_both_labels_actual_xyz_reference_and_true_gauss=True);write()
        if rel>c['gradient_tolerance'] or adj>1e-8:raise ArithmeticError('The exact joint forward-label Jacobian failed')
        baseline=variables_scales(model,labels,c)
        for stage,opt in enumerate(c['stages']):
            obj,pair_read=objective(model,grid,labels,ref,hard,x,opt,c);iterations=[];damping=opt['initial_damping']
            state=obj.prepare(x);initial_curvature=float(abs(state['physical']['k']).max())
            curvature_ceiling=max(1/c['test_radius'],min(c['initial_trial_curvature_ceiling'],
                c['stage_curvature_expansion']*initial_curvature))
            Jstart=obj.jac(x);scales,column_read=equilibrated_scales(Jstart,baseline,c,stage)
            print('COMPOSED_WORLD_COLUMN_SCALE',json.dumps(dict(stage=stage,**column_read,
                actual_curvature_ceiling=curvature_ceiling)),flush=True)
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
                    trial=obj.prepare(test);result=trial['residual'];new=float(norm(result))
                    curvature=float(abs(trial['physical']['k']).max())
                    if curvature>curvature_ceiling:
                        trials.append(dict(alpha=alpha,admissible=True,actual_curvature=curvature,
                            rejected_by_actual_curvature_ceiling=True));continue
                    trials.append(dict(alpha=alpha,admissible=True,residual_norm=new,actual_curvature=curvature))
                    if np.isfinite(new) and new<old*(1-1e-6*alpha):
                        x=test;accepted=alpha;damping=max(opt['minimum_damping'],damping*.7);break
                if accepted is None:damping*=5
                record=dict(iteration=it,lsmr_stop=int(step[1]),lsmr_iterations=int(step[2]),lsmr_residual=float(step[3]),
                    previous_residual=old,accepted_scale=accepted,next_damping=damping,trials=trials,
                    current=obj.summary(x))
                record['definition']=save_definition(out,'composed-stage-'+str(stage)+'-iteration-'+str(it),model,labels,x,c)
                iterations.append(record)
                (out/('composed-stage-'+str(stage)+'-iterations.json')).write_text(json.dumps(plain(iterations),allow_nan=False)+'\n')
                print('COMPOSED_WORLD_ITERATION',json.dumps(dict(stage=stage,iteration=it,accepted_scale=accepted,
                    metric_max=record['current']['maximum_relative_metric_error'],curvature=record['current']['maximum_principal_curvature'],
                    chart_bound=record['current']['global_material_guard']['global_scaled_lipschitz_upper'],
                    chart_determinant_lower=record['current']['global_material_guard']['determinant_lower'])),flush=True)
            field=complete(out,'composed-stage-'+str(stage)+'-complete-world',obj,x,hard,c)
            doc['stages'].append(dict(stage=stage,starting_pairs=pair_read,column_equilibration=column_read,
                actual_curvature_ceiling=curvature_ceiling,iterations=iterations,complete_world=field))
            doc['status']='new_joint_world_stage_'+str(stage);write()
            if stage+1<len(c['stages']):
                C,D,G=obj.split(x);new_layer=layer_record(D,c,labels.guard(D))
                before=obj.prepare(x)['chart']['M'].copy()
                for key,S in list(material_cache.items()):material_cache[key]=layer_on_six(S,new_layer)
                model.material_layers.append(new_layer)
                labels=Labels(q,u,c,model.material_layers,material_cache)
                x=np.r_[C.ravel(),np.zeros(labels.size),G.ravel()]
                same=float(abs(labels.evaluate(np.zeros((labels.nr,labels.na,2)))-before).max())
                if same>c['rebase_two_jet_tolerance']:
                    raise ArithmeticError('Composing the accepted material map changed its actual material two-jets')
                doc.setdefault('material_rebases',[]).append(dict(after_stage=stage,
                    accepted_base_layers=len(model.material_layers),maximum_material_two_jet_change=same,
                    world_and_reference_unchanged=True,
                    definition=save_definition(out,'composed-after-material-rebase-'+str(stage),model,labels,x,c)))
                write()
        held=[]
        for i,a in enumerate(fields):
            if i==c['working_retained_field']:continue
            qr=a['q'];ur=a['u'];hg=model.grid(qr,ur)
            hl=Labels(qr,ur,c,model.material_layers,material_cache)
            ho,unused=objective(model,hg,hl,ref,hard,x,c['stages'][-1],c)
            item=complete(out,'composed-retained-complete-world-'+str(i),ho,x,hard,c)
            item['layout_kind']='retained comparison layout, genuinely new spatial and material variables'
            held.append(item);del ho,hl
        for i,(nr,nu,shift) in enumerate(c['independent_layouts']):
            ends=np.asarray(c['held_collar_stations'][i])
            qr=np.unique(np.r_[0,w*.23,w*.79,w+1e-6,ends,(np.arange(nr)+.617)/nr,1-ends,1-w-1e-6,1-w*.79,1])
            ur=2*np.pi*(np.arange(nu)+shift)/nu;hg=model.grid(qr,ur)
            hl=Labels(qr,ur,c,model.material_layers,material_cache)
            ho,unused=objective(model,hg,hl,ref,hard,x,c['stages'][-1],c)
            item=complete(out,'composed-fresh-complete-world-'+str(i),ho,x,hard,c)
            item['layout_kind']='genuinely new full world and material sample layout'
            held.append(item);del ho,hl
        doc['independent_same_selected_metric_reads']=held
        hq=np.array([0,w*.33,1-w*.33,1]);hu=2*np.pi*(np.arange(101)+.413)/101
        hg=model.grid(hq,hu);hl=Labels(hq,hu,c,model.material_layers,material_cache);C,D,G=obj.split(x)
        doc['hard_world_six_error']=float(abs(hg.geometry(C)).max())
        doc['hard_label_six_error']=float(abs(hl.values(D)).max())
        doc['final_definition']=save_definition(out,'composed-final-complete-definition',model,labels,x,c)
        doc['complete_mesh']=transform_retained_mesh(out,'composed-complete-selected-world',model,C,c)
        doc['status']='complete_new_joint_candidate_retained';write()
    except BaseException as exc:
        doc['status']='partial';doc['errors'].append(dict(error=repr(exc)));traceback.print_exc()
        if model is not None and labels is not None and x is not None:
            doc['last_complete_definition']=save_definition(out,'composed-partial-definition',model,labels,x,c)
        raise
    finally:
        write();print('COMPOSED_WORLD_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
