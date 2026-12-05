"""Joint true diameter, ordered ball and many-curvature steps of the whole sphere.
New hard geometric rows are differentiated in the actual XYZ surface. Complete
finite-node diameter and both ordered ball maxima must decrease before a step
is accepted. Cached paid parent reads are restored, never called a tube proof.
"""
from r939_change_the_whole_retained_sphere_under_many_separated_true_curvature_peaks_and_hard_boundary_constraints import *
import r939_change_the_whole_retained_sphere_under_many_separated_true_curvature_peaks_and_hard_boundary_constraints as previous

ORIGINAL_COMPLETE_SAVE=save_complete

def add_joint_geometry_centres(forms,nodes,pressure,c,seed,out):
    centres,normals,radii,read=add_many_peak_centres(forms,nodes,pressure,c,seed,out)
    orders=list(c['ambient_patch_orders']);tangents=np.asarray(c['ambient_patch_tangents'])
    extraC=[];extraN=[];extraR=[];extraT=[];chosen=[]
    dummy=AmbientBasis(np.empty((0,3)),np.empty(0),c,seed.height)
    hardX,hardN=seed.caps(c['hard_angles'],c['hard_sample_radii'])
    def add(layout,point,source):
        nonlocal centres,normals,radii,tangents
        node=nodes[layout];W=node['six_world_jets'].reshape(6,-1,3);NN=node['unit_normal'].reshape(-1,3)
        if point>=W.shape[1]:return
        X=W[0,point];N=NN[point]
        if float(dummy.mask(X[None])[0][0])<=c['load_free_threshold']:return
        for center,order in zip(centres,orders):
            if order==0 and np.linalg.norm(X-center)<c['geometry_centre_spacing']:return
        centres=np.vstack((centres,X));normals=np.vstack((normals,N))
        radii=np.r_[radii,c['geometry_patch_radius']];tangents=np.vstack((tangents,np.zeros(3)));orders.append(0)
        chosen.append(dict(layout=layout,point=point,source=source,center=X.tolist(),normal=N.tolist()))
    for witness in c['paid_ball_witnesses']:
        add(int(witness['layout']),int(witness['target']),'target_of_saved_positive_ordered_ball')
    for layout,node in enumerate(nodes):
        X=np.vstack((node['six_world_jets'].reshape(6,-1,3)[0],hardX))
        point=int(np.argmax(np.sum((X-X.mean(axis=0))**2,axis=1)));seen=set()
        for k in range(4):
            add(layout,point,'new_farthest_point_geometry_direction')
            seen.add(point);target=int(np.argmax(np.sum((X-X[point])**2,axis=1)))
            if target in seen:break
            point=target
    c['ambient_patch_orders']=orders;c['ambient_patch_tangents']=tangents.tolist()
    p=out/'normal-new-joint-geometry-basis.npz'
    np.savez_compressed(p,centres=centres,normals=normals,radii=radii,tangents=tangents,orders=np.asarray(orders),
        added_geometry_sites=json.dumps(chosen))
    read.update(joint_geometry_extra_sites=chosen,total_actual_normal_directions=len(centres),joint_geometry_definition=info(p))
    return centres,normals,radii,read

class JointCompleteGeometryWorld(ManyPrincipalWorld):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.complete_geometry_calls=0;self.complete_geometry_cache_hits=0
    def evaluate(self,a,physical=None,restore=False):
        z=super().evaluate(a,physical,restore)
        if restore:
            z['complete_geometry']=[dict(x) for x in self.c['paid_complete_geometry']]
            for s,row in zip(z['node'],z['complete_geometry']):
                if len(s['W'][0])+len(self.hard[0])!=row['points']:
                    raise ArithmeticError('Paid full-geometry layout differs from the restored surface')
            z['complete_geometry_origin']='restored_exact_parent_final_read'
        return z
    def point_response(self,z,layout,point,normal=False):
        s=z['node'][layout];grid=self.nodes[layout]
        if point>=len(s['W'][0]):return np.zeros((self.model.nr,3))
        if not normal:return grid.B[0,point,:,None]*self.normals
        P=s['W'][1:3,point];I=P@P.T
        v=grid.B[1:3,point,:]*(self.normals@s['N'][point])[None,:]
        return -(P.T@np.linalg.solve(I,v)).T
    def geometry_term(self,z,term,linear):
        layout,code,encoded=map(int,term);s=z['node'][layout]
        X=np.vstack((s['W'][0],self.hard[0]));N=np.vstack((s['N'],self.hard[1]))
        i,j=divmod(encoded,len(X));D=X[j]-X[i]
        if code==100:
            length=float(np.linalg.norm(D));value=length-self.c['diameter_limit']
            if linear:row=(self.point_response(z,layout,j)-self.point_response(z,layout,i))@D/max(length,1e-300)
        else:
            sign=1. if code==101 else -1.;r=self.c['test_radius']
            value=2*r*sign*float(N[i]@D)-float(D@D)
            if linear:
                dD=self.point_response(z,layout,j)-self.point_response(z,layout,i)
                dN=self.point_response(z,layout,i,True)
                row=2*r*sign*(dN@D+dD@N[i])-2*dD@D
        return value,row if linear else None
    def select_geometry_terms(self,z):
        terms=[];details=[]
        for layout,(s,obj) in enumerate(zip(z['node'],self.geo)):
            X=np.vstack((s['W'][0],self.hard[0]));N=np.vstack((s['N'],self.hard[1]));count=len(X)
            pairs=np.asarray(obj.far,dtype=int)
            if 'complete_geometry' in z:
                witness=z['complete_geometry'][layout].get('diameter_pair')
                if witness is not None:pairs=np.vstack((pairs,np.asarray(witness,dtype=int)[None,:]))
            D=X[pairs[:,1]]-X[pairs[:,0]]
            scores=np.linalg.norm(D,axis=1)-self.c['diameter_limit']
            chosen=[]
            for index in np.argsort(scores)[::-1]:
                if scores[index]<=self.c['geometry_constraint_floor']:break
                i,j=map(int,pairs[index])
                if any(min(np.linalg.norm(X[i]-X[p])+np.linalg.norm(X[j]-X[q]),
                    np.linalg.norm(X[i]-X[q])+np.linalg.norm(X[j]-X[p]))<self.c['geometry_constraint_spacing'] for p,q in chosen):continue
                chosen.append((i,j));terms.append((layout,100,i*count+j))
                details.append(dict(layout=layout,kind='diameter',source=i,target=j,value=float(scores[index])))
                if len(chosen)>=self.c['geometry_pairs_per_sign_and_layout']:break
            for sign,code in ((1.,101),(-1.,102)):
                ids=np.asarray(obj.pairs[obj.pairs[:,2]==sign,:2],dtype=int)
                if 'complete_geometry' in z:
                    witness=z['complete_geometry'][layout]['pairs'][0 if sign>0 else 1]
                    if witness is not None:ids=np.vstack((ids,np.asarray(witness,dtype=int)[None,:]))
                if not len(ids):continue
                D=X[ids[:,1]]-X[ids[:,0]]
                scores=2*self.c['test_radius']*sign*np.sum(N[ids[:,0]]*D,axis=1)-np.sum(D*D,axis=1)
                chosen=[]
                for index in np.argsort(scores)[::-1]:
                    if scores[index]<=self.c['geometry_constraint_floor']:break
                    i,j=map(int,ids[index])
                    if any(np.linalg.norm(X[i]-X[p])+np.linalg.norm(X[j]-X[q])<self.c['geometry_constraint_spacing'] for p,q in chosen):continue
                    chosen.append((i,j));terms.append((layout,code,i*count+j))
                    details.append(dict(layout=layout,kind='ordered_ball',sign=sign,source=i,target=j,value=float(scores[index])))
                    if len(chosen)>=self.c['geometry_pairs_per_sign_and_layout']:break
        self.last_geometry_selection=details
        return terms
    def constraint_terms(self,z,terms=None,linear=True):
        supplied=None if terms is None else [tuple(t) for t in terms if t[1]<100]
        values,rows,base_terms=super().constraint_terms(z,supplied,linear)
        geo_terms=self.select_geometry_terms(z) if terms is None else [tuple(t) for t in terms if t[1]>=100]
        boundary_ids=[i for i,t in enumerate(base_terms) if t[1]>=0]
        curvature_ids=[i for i,t in enumerate(base_terms) if t[1]<0]
        geo_values=[];geo_rows=[]
        for term in geo_terms:
            value,row=self.geometry_term(z,term,linear);geo_values.append(value)
            if linear:geo_rows.append(row)
        result=np.r_[values[boundary_ids],np.asarray(geo_values),values[curvature_ids]]
        answer_terms=[base_terms[i] for i in boundary_ids]+geo_terms+[base_terms[i] for i in curvature_ids]
        if linear:
            result_rows=np.vstack((rows[boundary_ids],np.asarray(geo_rows).reshape(-1,len(z['a'])),rows[curvature_ids]))
        else:result_rows=None
        return result,result_rows,answer_terms
    def full_geometry(self,z):
        if 'complete_geometry' in z:
            self.complete_geometry_cache_hits+=1;return z['complete_geometry']
        rows=[]
        for s in z['node']:
            X=np.vstack((s['W'][0],self.hard[0]));N=np.vstack((s['N'],self.hard[1]))
            maximum=[-1e30,-1e30];pairs=[None,None];diam=0.;diam_pair=None
            for first in range(0,len(X),128):
                D=X[None]-X[first:first+128,None];d2=np.sum(D*D,axis=2)
                index=np.unravel_index(int(np.argmax(d2)),d2.shape)
                if d2[index]>diam*diam:
                    diam=float(np.sqrt(d2[index]));diam_pair=[first+int(index[0]),int(index[1])]
                nd=np.einsum('ik,ijk->ij',N[first:first+128],D)
                for j,sign in enumerate((1.,-1.)):
                    raw=np.where(d2>1e-12,2*self.c['test_radius']*sign*nd-d2,-1e30)
                    index=np.unravel_index(int(np.argmax(raw)),raw.shape)
                    if raw[index]>maximum[j]:
                        maximum[j]=float(raw[index]);pairs[j]=[first+int(index[0]),int(index[1])]
            rows.append(dict(diameter_lower=diam,diameter_pair=diam_pair,required_radius_lower=diam/10,
                maximum_signed_ball_defect=maximum,pairs=pairs,points=len(X),
                finite_nodes_only=True,source_self_distance_squared_cutoff=1e-12))
        z['complete_geometry']=rows;z['complete_geometry_origin']='new_actual_complete_node_pairs'
        self.complete_geometry_calls+=1
        return rows
    def accept_geometry(self,current,candidate):
        old=self.full_geometry(current);new=self.full_geometry(candidate)
        oldD=max(x['diameter_lower'] for x in old);newD=max(x['diameter_lower'] for x in new)
        oldB=np.max([x['maximum_signed_ball_defect'] for x in old],axis=0)
        newB=np.max([x['maximum_signed_ball_defect'] for x in new],axis=0)
        boundD=max(self.c['diameter_limit'],oldD-self.c['required_diameter_decrease_per_step'])
        boundB=np.maximum(0.,oldB-self.c['required_ordered_ball_decrease_per_step'])
        passed=bool(newD<=boundD and np.all(newB<=boundB))
        return dict(accepted=passed,old_diameter_lower=oldD,new_diameter_lower=newD,required_diameter_ceiling=boundD,
            old_ordered_ball_maxima=oldB.tolist(),new_ordered_ball_maxima=newB.tolist(),
            required_ordered_ball_ceilings=boundB.tolist(),complete_layouts=new,finite_node_check_only=True)

def save_complete(out,name,world,z,c,with_balls=True):
    result=ORIGINAL_COMPLETE_SAVE(out,name,world,z,c,with_balls=False)
    if with_balls or 'complete_geometry' in z:
        for row,br in zip(result['nodes'],world.full_geometry(z)):row['normal_balls']=br
        result['normal_ball_read_origin']=z['complete_geometry_origin']
    return result

def main():
    cfg,out=map(Path,sys.argv[1:3]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='new_joint_diameter_ordered_ball_and_many_principal_world',scope=c['scope'],stages=[],errors=[],
        old_physical_directions_repeated=0,old_initial_harmonic_trial_solves_repeated=0)
    a=None;world=None;model=None;old=None
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
        print('JOINT_GEOMETRY_COMPLETE_WORLD_PROGRESS',json.dumps(dict(status=doc['status'],stages=len(doc['stages']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    write()
    try:
        if c.get('perform_new_qp_known_solution_checks',False):
            doc['new_quadratic_solver_known_solution_checks']=known_solution_checks();write()
        old=load_npz(c['retained_clock_definition']);paid=[load_npz(r) for r in c['paid_q1_forms']]
        nodefields=[load_npz(r) for r in c['paid_node_fields']];pressure={}
        seed=FoldedStadium(c);curve=compose_saved_polynomial_ambient(StadiumCurve(seed),old,seed)
        initial_forms=[ContinuousAnnulusQ1(z['q'],z['u'],z['six_world_jets'],c['boundary_harmonic_modes'],retained=z) for z in paid]
        centres,normals,radii,basis_read=add_joint_geometry_centres(initial_forms,nodefields,pressure,c,seed,out)
        doc['new_actual_normal_basis']=basis_read;write()
        model=AmbientModel(c,seed,curve,[],centres,radii)
        model.ambient=PolynomialAmbientBasis(centres,radii,c,seed.height);model.new_world_layers=[]
        nodes=[];quads=[]
        for node,z in zip(nodefields,paid):
            q,u=node['q'],node['u'];W=node['six_world_jets'].reshape(6,len(q),len(u),3)
            model.cache[(tuple(q),tuple(u))]=W;nodes.append(model.grid(q,u))
            q,u=z['quadrature_q'],z['quadrature_u'];W=z['six_world_jets'].reshape(6,len(q),len(u),3)
            model.cache[(tuple(q),tuple(u))]=W;quads.append(model.grid(q,u))
        hard=model.caps(c['hard_angles'],c['hard_sample_radii'])
        world=JointCompleteGeometryWorld(model,normals,nodes,quads,hard,c,paid);world.initial_forms=initial_forms;a=np.zeros(len(centres))
        pairread=world.setup_geometry(a,0);current=world.evaluate(a,restore=True)
        doc['initial_read']=dict(current['read']);doc['initial_energies']=current['energy'];doc['initial_pairs']=pairread
        doc['initial_definition']=save_definition(out,'normal-initial-definition',model,normals,a,old,c)
        doc['retained_fields']=[r for r in c['paid_q1_forms']+c['paid_node_fields']]
        write()
        # This is a new physical direction; all old baseline trial fields are restored.
        rng=np.random.default_rng(c['gradient_seed']);probe=rng.normal(size=len(a));probe/=np.linalg.norm(probe)
        r,J=world.linearization(current);direct=float(r@(J@probe));h=c['gradient_step']
        values,CB,terms=world.constraint_terms(current);constraint_direct=CB@probe
        plus=world.evaluate(a+h*probe);vp=.5*float(plus['residual']@plus['residual'])
        ep=world.constraint_terms(plus,terms,False)[0];doc['new_plus_probe_fields']=save_trial_coefficients(out,'normal-new-plus-probe',plus)
        del plus;gc.collect()
        minus=world.evaluate(a-h*probe);vm=.5*float(minus['residual']@minus['residual'])
        em=world.constraint_terms(minus,terms,False)[0];doc['new_minus_probe_fields']=save_trial_coefficients(out,'normal-new-minus-probe',minus)
        del minus;gc.collect()
        fd=(vp-vm)/(2*h);error=abs(fd-direct)/max(1.,abs(fd),abs(direct));constraint_fd=(ep-em)/(2*h)
        constraint_error=float(norm(constraint_fd-constraint_direct)/max(1.,norm(constraint_fd),norm(constraint_direct)))
        geometry_ids=[i for i,t in enumerate(terms) if t[1]>=100]
        geometry_error=float(np.max(abs(constraint_fd[geometry_ids]-constraint_direct[geometry_ids])/np.maximum(1.,np.maximum(abs(constraint_fd[geometry_ids]),abs(constraint_direct[geometry_ids]))))) if geometry_ids else 0.
        chk=out/'normal-new-full-objective-gradient.npz';np.savez_compressed(chk,probe=probe,analytic=direct,finite_difference=fd,
            boundary_constraint_analytic=constraint_direct,boundary_constraint_difference=constraint_fd)
        doc['new_actual_shape_derivative']=dict(relative_error=error,normalized_boundary_and_true_curvature_constraint_error=constraint_error,definition=info(chk),
            includes_both_continuous_Q1_responses_boundary_forms_and_actual_geometry=True,
            geometric_constraint_componentwise_error=geometry_error,geometric_terms=[terms[i] for i in geometry_ids]);write()
        if max(error,constraint_error,geometry_error)>c['gradient_tolerance']:raise ArithmeticError('The full true objective or normalized boundary derivative failed')
        initial_max=current['read']['maximum_curvature']
        curvature_ceiling=max(1/c['test_radius'],initial_max*c['shape_curvature_ceiling_factor'])
        gap_ceiling=current['read']['maximum_capacity_angle_gap']*c['shape_gap_ceiling_factor']+1e-5
        damping=c['shape_initial_damping'];seen_directions={};seen_trials={}
        doc['same_world_trial_reads_skipped']=0;doc['identical_directions_skipped']=0
        for stage in range(c['shape_stages']):
            if stage:
                pairread=world.setup_geometry(a,stage)
                current['residual']=world.residual(current);current['read']['residual_norm']=float(np.linalg.norm(current['residual']))
            iterations=[];row=dict(stage=stage,starting_pairs=pairread,iterations=iterations,
                curvature_ceiling=curvature_ceiling,energy_gap_ceiling=gap_ceiling)
            doc['stages'].append(row);write()
            for iteration in range(c['shape_iterations']):
                r,J=world.linearization(current)
                diagonal=np.sqrt(np.maximum(np.sum(J*J,axis=0),1e-12));scale=1/diagonal
                A=J*scale[None,:];H=A.T@A+damping*damping*np.eye(len(a))
                boundary_values,Cboundary,terms=world.constraint_terms(current)
                Cscaled=Cboundary*scale[None,:]
                fractions=np.array([c['geometry_constraint_descent'] if t[1]>=100 else c['constraint_descent_fraction'] if t[1]>=0 else c['curvature_constraint_descent'] for t in terms])
                requested=-fractions*boundary_values;gradient=A.T@r
                linfile=out/('normal-linear-subproblem-'+str(stage)+'-'+str(iteration)+'.npz')
                np.savez_compressed(linfile,parent_normal_coefficients=a,scale=scale,hessian=H,gradient=gradient,
                    boundary_jacobian=Cscaled,boundary_upper=requested,boundary_values=boundary_values,
                    selected_boundary_terms=np.array(terms),active_residual=r,active_jacobian=J)
                dz,qp=solve_many_curvature_qp(H,gradient,Cscaled,requested,sum(t[1]>=0 for t in terms),
                    c['constraint_qp_tolerance'],c['constraint_stationarity_tolerance'])
                da=scale*dz;alpha,trust=world.trust(current,da)
                direction_file=out/('normal-new-direction-'+str(stage)+'-'+str(iteration)+'.npz')
                np.savez_compressed(direction_file,parent_normal_coefficients=a,actual_direction=da,initial_scale=alpha,
                    selected_boundary_terms=np.array(terms),boundary_values=boundary_values,actual_boundary_derivative=Cboundary@da)
                previous=float(np.linalg.norm(current['residual']));previous_dn=current['read']['maximum_numerical_DN_epsilon']
                trials=[];accepted=None
                direction_key=(a.tobytes(),da.tobytes());duplicate=seen_directions.get(direction_key)
                if duplicate is None:seen_directions[direction_key]=(stage,iteration)
                else:doc['identical_directions_skipped']+=1
                trial_scales=c['shape_step_scales'] if duplicate is None else []
                for trial_index,shrink in enumerate(trial_scales):
                    amplitude=alpha*shrink;trial_a=a+amplitude*da;trial_key=trial_a.tobytes()
                    if trial_key in seen_trials:
                        paid_trial=seen_trials[trial_key]
                        trials.append(dict(amplitude=amplitude,physical=dict(paid_trial['physical']),
                            status='skipped_already_paid_same_complete_world',previous_evaluation=paid_trial['evaluation_id']))
                        doc['same_world_trial_reads_skipped']+=1;continue
                    physical=world.physical(trial_a);rr=physical['read']
                    tr=dict(amplitude=amplitude,physical=rr,evaluation_id=[stage,iteration,trial_index])
                    trials.append(tr);seen_trials[trial_key]=tr
                    local_ceiling=max(1/c['test_radius'],min(curvature_ceiling,
                        current['read']['maximum_curvature']-c['required_curvature_decrease_per_step']))
                    tr['required_curvature_ceiling']=local_ceiling
                    if rr['maximum_curvature']>local_ceiling or rr['minimum_original_orientation']<c['minimum_seed_area_ratio']:
                        tr['status']='rejected_actual_geometry';continue
                    candidate=world.evaluate(trial_a,physical=physical);tr['physical']=dict(candidate['read'])
                    tr['paid_harmonic_fields']=save_trial_coefficients(out,'normal-trial-'+str(stage)+'-'+str(iteration)+'-'+str(trial_index),candidate)
                    badgap=candidate['read']['maximum_capacity_angle_gap']>gap_ceiling
                    baddn=candidate['read']['maximum_numerical_DN_epsilon']>previous_dn+c['shape_dn_growth_allowance']
                    if candidate['read']['residual_norm']<previous*(1-1e-8) and not badgap and not baddn:
                        check=world.accept_geometry(current,candidate);tr['complete_geometry_check']=check
                        if check['accepted']:
                            a=trial_a;current=candidate;accepted=amplitude;tr['status']='accepted_actual_world'
                            damping=max(c['shape_minimum_damping'],damping*.7);break
                        tr['status']='rejected_full_diameter_or_ordered_ball_maxima'
                    else:
                        tr['status']='rejected_merit_or_complete_boundary_energy'
                        tr['energy_gap_rejected']=badgap;tr['boundary_max_rejected']=baddn
                    del candidate;gc.collect()
                if accepted is None:damping=min(10.,damping*4)
                ir=dict(iteration=iteration,previous_residual=previous,accepted_amplitude=accepted,
                    trust=trust,trials=trials,current=dict(current['read']),damping=damping,
                    constrained_step=qp,linear_subproblem=info(linfile),actual_direction=info(direction_file),
                    duplicate_direction_of=duplicate)
                iterations.append(ir)
                if accepted is not None:
                    ir['definition']=save_definition(out,'normal-stage-'+str(stage)+'-iteration-'+str(iteration),
                        model,normals,a,old,c)
                    ir['current_paid_fields']=save_complete(out,'normal-current',world,current,c,with_balls=False)
                print('JOINT_GEOMETRY_COMPLETE_WORLD_ITERATION',json.dumps(plain(ir),allow_nan=False),flush=True);write()
                del J,A,H;gc.collect()
            row['complete_world']=save_complete(out,'normal-stage-'+str(stage),world,current,c);write()
        doc['final_definition']=save_definition(out,'normal-final-complete-definition',model,normals,a,old,c)
        doc['complete_mesh']=transform_retained_mesh(out,'normal-complete-selected-world',model,world.C(a),c)
        if doc['complete_mesh']['bytes']>=5000000:raise ArithmeticError('The complete OBJ exceeds 5 MB')
        qh=np.array([0.,c['hard_coordinate_width']*.37,1-c['hard_coordinate_width']*.41,1.])
        uh=TAU*np.array([.137,.371,.613,.891]);qq,uu=np.meshgrid(qh,uh,indexing='ij')
        base=evaluate_chunks(curve,qq.ravel(),uu.ravel(),c['canonical_world_batch'])
        B,unused=model.ambient.material(base);delta=(B.reshape(6*len(qq.ravel()),model.nr)@world.C(a)[:,0]).reshape(base.shape)
        doc['hard_world_six_change']=float(abs(delta).max())
        if doc['hard_world_six_change']>1e-12:raise ArithmeticError('A true hard collar changed')
        doc['status']='complete_joint_diameter_ordered_ball_and_many_principal_world_retained';write()
    except BaseException as exc:
        doc['status']='partial';doc['errors'].append(dict(error=repr(exc)));traceback.print_exc();raise
    finally:
        if a is not None and model is not None and old is not None:
            doc['last_definition']=save_definition(out,'normal-last-complete-definition',model,normals,a,old,c)
        if world is not None:
            doc['new_complete_geometry_evaluations']=world.complete_geometry_calls
            doc['complete_geometry_reads_reused']=world.complete_geometry_cache_hits
        write();print('JOINT_GEOMETRY_COMPLETE_WORLD_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)

if __name__=='__main__':main()
