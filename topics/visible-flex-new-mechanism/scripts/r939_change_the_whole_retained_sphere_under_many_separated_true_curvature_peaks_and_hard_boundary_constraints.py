"""Move the complete retained sphere under many actual principal-curvature constraints.
Every accepted physical step also lowers the maximum over all four actual grids.
The LP's explicit curvature shortfall is numerical and belongs to the unscaled
linear direction; it is not a finite-step or continuum certificate.
"""
from r939_control_actual_principal_bends_and_boundary_obstructions_with_complete_first_and_second_jet_world_steps import *
from r939_solve_many_actual_curvature_inequalities_with_hard_boundary_rows_and_a_checked_quadratic_step import (
    solve_many_curvature_qp,known_solution_checks)

def add_many_peak_centres(forms,nodes,pressure,c,seed,out):
    all_fields=list(nodes)
    for form in forms:
        geo=actual_geometry(form.W)
        all_fields.append(dict(six_world_jets=form.W,unit_normal=geo['N'],principal_curvatures=geo['k']))
    centres,normals,radii,read=add_targeted_centres(forms,all_fields,pressure,c,seed,out)
    read['curvature_site_source']='both retained true nodes and both continuous quadrature layouts'
    return centres,normals,radii,read

class ManyPrincipalWorld(JointNormalWorld):
    def constraint_terms(self,z,terms=None,linear=True):
        if terms is None:
            boundary_values,boundary_rows,boundary_terms=super().constraint_terms(z,None,linear)
            curvature_terms=[];selection=[]
            Wlist=[v['W'] for v in z['node']]+z['W'];states=z['node']+z['quadgeo']
            for layout,(W,state) in enumerate(zip(Wlist,states)):
                free=self.model.ambient.mask(W[0])[0]>self.c['load_free_threshold']
                peaks=np.max(abs(state['k']),axis=1);scores=np.where(free,peaks,-np.inf)
                if not np.any(free):raise ArithmeticError('No free true principal-curvature site')
                floor=self.c['constraint_curvature_selection_fraction']*float(scores.max())
                chosen=[];grid=(self.nodes+self.quads)[layout]
                for unused in range(self.c['constraint_curvature_sites_per_layout']):
                    point=int(np.argmax(scores))
                    if scores[point]<floor:break
                    value,row,branch,details=true_principal_curvature_row(W,grid.B,self.normals,point)
                    curvature_terms.append((layout,-1-branch,point));chosen.append(dict(point=point,branch=branch,value=value))
                    distance=norm(W[0]-W[0,point])
                    scores[distance<self.c['constraint_curvature_spacing']]=-np.inf
                if not chosen:raise ArithmeticError('No actual principal peak selected')
                selection.append(dict(layout=layout,sites=chosen,selection_floor=floor))
            self.last_actual_constraint_selection=selection
        else:
            boundary_terms=[tuple(t) for t in terms if t[1]>=0]
            curvature_terms=[tuple(t) for t in terms if t[1]<0]
            boundary_values,boundary_rows,boundary_terms=super().constraint_terms(z,boundary_terms,linear)
        values=list(boundary_values);rows=list(boundary_rows) if linear else []
        Wlist=[v['W'] for v in z['node']]+z['W'];grids=self.nodes+self.quads
        for layout,negative_branch,point in curvature_terms:
            value,row,unused,details=true_principal_curvature_row(
                Wlist[layout],grids[layout].B,self.normals,point,-1-negative_branch)
            values.append(value-1/self.c['test_radius'])
            if linear:rows.append(row)
        return np.asarray(values),np.asarray(rows) if linear else None,boundary_terms+curvature_terms

def main():
    cfg,out=map(Path,sys.argv[1:3]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='new_actual_many_principal_peak_guarded_world',scope=c['scope'],stages=[],errors=[],
        old_physical_directions_repeated=0,old_initial_harmonic_trial_solves_repeated=0)
    a=None;world=None;model=None;old=None
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
        print('MULTIPEAK_COMPLETE_WORLD_PROGRESS',json.dumps(dict(status=doc['status'],stages=len(doc['stages']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    write()
    try:
        if c.get('perform_new_qp_known_solution_checks',False):
            doc['new_quadratic_solver_known_solution_checks']=known_solution_checks();write()
        old=load_npz(c['retained_clock_definition']);paid=[load_npz(r) for r in c['paid_q1_forms']]
        nodefields=[load_npz(r) for r in c['paid_node_fields']];pressure={}
        seed=FoldedStadium(c);curve=compose_saved_polynomial_ambient(StadiumCurve(seed),old,seed)
        initial_forms=[ContinuousAnnulusQ1(z['q'],z['u'],z['six_world_jets'],c['boundary_harmonic_modes'],retained=z) for z in paid]
        centres,normals,radii,basis_read=add_many_peak_centres(initial_forms,nodefields,pressure,c,seed,out)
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
        world=ManyPrincipalWorld(model,normals,nodes,quads,hard,c,paid);world.initial_forms=initial_forms;a=np.zeros(len(centres))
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
        chk=out/'normal-new-full-objective-gradient.npz';np.savez_compressed(chk,probe=probe,analytic=direct,finite_difference=fd,
            boundary_constraint_analytic=constraint_direct,boundary_constraint_difference=constraint_fd)
        doc['new_actual_shape_derivative']=dict(relative_error=error,normalized_boundary_and_true_curvature_constraint_error=constraint_error,definition=info(chk),
            includes_both_continuous_Q1_responses_boundary_forms_and_actual_geometry=True);write()
        if max(error,constraint_error)>c['gradient_tolerance']:raise ArithmeticError('The full true objective or normalized boundary derivative failed')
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
                fractions=np.array([c['constraint_descent_fraction'] if t[1]>=0 else c['curvature_constraint_descent'] for t in terms])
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
                        a=trial_a;current=candidate;accepted=amplitude;tr['status']='accepted_actual_world'
                        damping=max(c['shape_minimum_damping'],damping*.7);break
                    tr['status']='rejected_merit_or_complete_boundary_energy';tr['energy_gap_rejected']=badgap;tr['boundary_max_rejected']=baddn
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
                print('MULTIPEAK_COMPLETE_WORLD_ITERATION',json.dumps(plain(ir),allow_nan=False),flush=True);write()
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
        doc['status']='complete_actual_many_principal_peak_guarded_world_retained';write()
    except BaseException as exc:
        doc['status']='partial';doc['errors'].append(dict(error=repr(exc)));traceback.print_exc();raise
    finally:
        if a is not None and model is not None and old is not None:
            doc['last_definition']=save_definition(out,'normal-last-complete-definition',model,normals,a,old,c)
        write();print('MULTIPEAK_COMPLETE_WORLD_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)

if __name__=='__main__':main()
