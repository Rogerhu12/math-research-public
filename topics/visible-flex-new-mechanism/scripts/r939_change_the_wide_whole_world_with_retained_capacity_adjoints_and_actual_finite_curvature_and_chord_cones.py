"""Take new finite-cone guarded physical steps from the retained wide whole sphere.
Restore its one-capacity scalar fields and complete physical adjoint stresses.
No old mixed-moment adjoints are requested; actual boundary obstructions remain
hard constraints. Only new physical worlds require new Q1 fields and adjoints.
"""
from r939_control_actual_principal_bends_and_boundary_obstructions_with_complete_first_and_second_jet_world_steps import *
import r939_move_the_complete_wider_polar_world_with_one_true_capacity_gauss_density_and_a_sparse_physical_adjoint as cap
import r939_change_the_whole_retained_sphere_under_many_separated_true_curvature_peaks_and_hard_boundary_constraints as peaks
from r939_exchange_true_finite_bending_and_ordered_chord_supports_inside_the_checked_quadratic_shape_step import solve_guarded_quadratic
from r939_build_finite_curvature_and_ordered_chord_cones_for_the_actual_saved_normal_world_columns import (
    separated_sites,normal_bending_block,select_ordered_chords,normal_ordered_chord_block,scale_blocks)
from r939_separate_the_finite_covariant_bending_and_ordered_chord_constraints_for_an_affine_world_change import finite_supports

BASE_SAVE_COMPLETE=save_complete

def attach_retained_capacity(form,field,adjoint,record,source,index):
    comparisons=((form.q,field['q']),(form.u,field['u']),(form.qg,field['quadrature_q']),
        (form.ug,field['quadrature_u']),(form.mass,field['physical_measure']),
        (form.capacity_trial,field['capacity_trial']),(form.primal_coeff[:,0],field['capacity_coefficients']),
        (field['normal_coefficients'],adjoint['normal_coefficients']))
    if any(not np.array_equal(a,b) for a,b in comparisons):
        raise ArithmeticError('Retained capacity/adjoint data do not match the exact restored physical form')
    if float(field['capacity'])!=float(form.upper[0,0]):
        raise ArithmeticError('The restored capacity energy changed')
    raw=np.cross(form.W[2],form.W[1]);N=raw/np.linalg.norm(raw,axis=1)[:,None]
    T=float(field['conformal_length']);R=float(field['signed_square_residual'])
    d=dict(J=R*T*T,R=R,capacity=float(field['capacity']),T=T,
        v=field['capacity_trial'],b=field['squared_capacity_speed'],K=field['physical_gauss_curvature'],
        g=field['projected_radial_density'],gp=field['projected_radial_derivative'],
        coeff=field['radial_coefficients'],delta=field['physical_density_residual'])
    sol=dict(capacity_trial=form.capacity_trial,gradient_high=form.primal_grad,
        measure=form.mass,inverse=form.inv,tangent=form.P,high=form.upper)
    data=dict(sol=sol,geo=dict(normal=N),read=dict(record),data=d,gradient=None,
        record=dict(record),serial='retained-'+str(index),
        normalizer=float(field['fixed_normalizer']),normal_coefficients=np.zeros(0),
        retained_complete_stress=adjoint['complete_five_jet_stress'],retained_stress_source=source)
    if data['retained_complete_stress'].shape!=(len(form.mass),5,3):
        raise ArithmeticError('The retained physical five-jet stress has the wrong layout')
    form._one_capacity_physical_data=data
    cap.EXT.setdefault('restored_one_capacity_fields',[]).append(dict(layout=index,
        measurement=record['definition'],adjoint=source,old_scalar_fits_repeated=0,old_sparse_adjoints_repeated=0))

class FiniteCapacityWorld(cap.OneCapacityWorld):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.complete_geometry_calls=0;self.complete_geometry_cache_hits=0
        self.extra_chord_witnesses=[[] for unused in self.nodes]
    def functional(self,form,index,linear=False):
        value,row=self.gauss_row(form,index,linear)
        return np.array([value]),row[None,:] if linear else None
    def gauss_row(self,form,index,linear):
        data=cap.prepare(form,self.c)
        if linear and data['gradient'] is None and 'retained_complete_stress' in data:
            stress=data.pop('retained_complete_stress')
            projected=np.einsum('nac,ani->ic',stress,self.quads[index].B[1:],optimize=True)
            data['gradient']=np.sum(projected*self.normals,axis=1)
            p=cap.OUT/('new-projection-of-retained-capacity-stress-'+str(index)+'.npz')
            np.savez_compressed(p,projected_normal_gradient=data['gradient'],
                new_normal_directions=self.normals,signed_square_residual=data['data']['R'],
                fixed_normalizer=data['normalizer'])
            row=dict(layout=index,definition=info(p),retained_stress=data['retained_stress_source'],
                old_sparse_adjoints_repeated=0,new_physical_basis_projection=True)
            data['record']['new_basis_derivative']=row
            cap.EXT.setdefault('new_projections_of_retained_adjoints',[]).append(row)
        return super().gauss_row(form,index,linear)
    def constraint_terms(self,z,terms=None,linear=True):
        return JointNormalWorld.constraint_terms(self,z,terms,linear)
    def evaluate(self,a,physical=None,restore=False):
        z=super().evaluate(a,physical,restore)
        if restore:
            z['complete_geometry']=[dict(x) for x in self.c['paid_complete_geometry']]
            z['complete_geometry_origin']='restored_exact_parent_final_read'
            for state,row in zip(z['node'],z['complete_geometry']):
                if len(state['W'][0])+len(self.hard[0])!=row['points']:
                    raise ArithmeticError('Retained complete node-pair layout changed')
        return z
    def finite_blocks(self,z):
        blocks=[];selection=[]
        Wlist=[s['W'] for s in z['node']]+z['W']
        for layout,(W,state,grid) in enumerate(zip(Wlist,z['node']+z['quadgeo'],self.nodes+self.quads)):
            free=self.model.ambient.mask(W[0])[0]>self.c['load_free_threshold']
            ids=separated_sites(W[0],np.max(abs(state['k']),axis=1),free,
                self.c['finite_curvature_sites_per_layout'],self.c['finite_curvature_spacing'],
                self.c['finite_curvature_selection_fraction'])
            blocks.append(normal_bending_block(W,grid.B,self.normals,ids,self.c['test_radius']))
            selection.append(dict(layout=layout,kind='all_angle_covariant_curvature',sites=ids.tolist()))
        for layout,(state,obj,grid) in enumerate(zip(z['node'],self.geo,self.nodes)):
            pairs=np.asarray(obj.pairs)[:,:2].astype(int)
            if 'complete_geometry' in z:
                extra=[p for p in z['complete_geometry'][layout]['pairs'] if p is not None]
                if extra:pairs=np.vstack((pairs,np.asarray(extra,dtype=int)))
            if self.extra_chord_witnesses[layout]:
                pairs=np.vstack((pairs,np.asarray(self.extra_chord_witnesses[layout],dtype=int)))
            # Both source orders are explicit; each norm cone controls both normal signs.
            pairs=np.vstack((pairs,pairs[:,::-1]))
            selected,scores=select_ordered_chords(state['W'],state['N'],self.hard,pairs,
                self.c['test_radius'],self.c['finite_chord_minimum_distance'],
                self.c['finite_chords_per_layout'],self.c['finite_chord_spacing'])
            blocks.append(normal_ordered_chord_block(state['W'],state['N'],grid.B,self.normals,
                self.hard,selected,self.c['test_radius'],'ordered_chords_'+str(layout)))
            selection.append(dict(layout=layout,kind='both_signs_of_each_selected_ordered_chord',
                pairs=selected.tolist(),current_normalized_defect=scores.tolist()))
        return blocks,selection
    def full_geometry(self,z):
        if 'complete_geometry' in z:
            self.complete_geometry_cache_hits+=1;return z['complete_geometry']
        rows=[]
        for state in z['node']:
            X=np.vstack((state['W'][0],self.hard[0]));N=np.vstack((state['N'],self.hard[1]))
            maximum=[-1e30,-1e30];pairs=[None,None];diameter=0.;diameter_pair=None
            for first in range(0,len(X),128):
                D=X[None]-X[first:first+128,None];d2=np.sum(D*D,axis=2)
                ij=np.unravel_index(int(np.argmax(d2)),d2.shape)
                if d2[ij]>diameter*diameter:
                    diameter=float(np.sqrt(d2[ij]));diameter_pair=[first+int(ij[0]),int(ij[1])]
                nd=np.einsum('ik,ijk->ij',N[first:first+128],D)
                for j,sign in enumerate((1.,-1.)):
                    raw=np.where(d2>1e-12,2*self.c['test_radius']*sign*nd-d2,-1e30)
                    ij=np.unravel_index(int(np.argmax(raw)),raw.shape)
                    if raw[ij]>maximum[j]:
                        maximum[j]=float(raw[ij]);pairs[j]=[first+int(ij[0]),int(ij[1])]
            rows.append(dict(diameter_lower=diameter,diameter_pair=diameter_pair,
                required_radius_lower=diameter/10,maximum_signed_ball_defect=maximum,pairs=pairs,points=len(X),
                finite_nodes_only=True,source_self_distance_squared_cutoff=1e-12))
        z['complete_geometry']=rows;z['complete_geometry_origin']='new_actual_complete_node_pairs'
        self.complete_geometry_calls+=1
        return rows
    def accept_geometry(self,current,candidate):
        rows=self.full_geometry(candidate)
        diameter=max(x['diameter_lower'] for x in rows)
        balls=np.max([x['maximum_signed_ball_defect'] for x in rows],axis=0)
        accepted=bool(diameter<=self.c['diameter_limit'] and np.all(balls<=self.c['full_node_ball_tolerance']))
        if not accepted:
            for layout,row in enumerate(rows):
                self.extra_chord_witnesses[layout].extend(p for p in row['pairs'] if p is not None)
        return dict(accepted=accepted,new_diameter_lower=diameter,required_diameter_ceiling=self.c['diameter_limit'],
            new_ordered_ball_maxima=balls.tolist(),full_node_ball_tolerance=self.c['full_node_ball_tolerance'],
            complete_layouts=rows,finite_node_check_only=True)

def cached_complete_save(out,name,world,z,c,with_balls=True):
    result=BASE_SAVE_COMPLETE(out,name,world,z,c,with_balls=False)
    if with_balls or 'complete_geometry' in z:
        for row,br in zip(result['nodes'],world.full_geometry(z)):row['normal_balls']=br
        result['normal_ball_read_origin']=z['complete_geometry_origin']
    return result

save_trial_coefficients=cap.save_trial
save_complete=cap.save_complete

def world_main():
    cfg,out=map(Path,sys.argv[1:3]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='new_finite_cone_capacity_guarded_world',scope=c['scope'],stages=[],errors=[],
        old_physical_directions_repeated=0,old_initial_harmonic_trial_solves_repeated=0)
    a=None;world=None;model=None;old=None
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
        print('FINITE_CAPACITY_COMPLETE_WORLD_PROGRESS',json.dumps(dict(status=doc['status'],stages=len(doc['stages']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    write()
    try:
        old=load_npz(c['retained_clock_definition']);paid=[load_npz(r) for r in c['paid_q1_forms']]
        nodefields=[load_npz(r) for r in c['paid_node_fields']];pressure={}
        seed=FoldedStadium(c);curve=compose_saved_polynomial_ambient(StadiumCurve(seed),old,seed)
        initial_forms=[ContinuousAnnulusQ1(z['q'],z['u'],z['six_world_jets'],c['boundary_harmonic_modes'],retained=z) for z in paid]
        measurements=[load_npz(row) for row in c['paid_capacity_fields']]
        adjoints=[load_npz(row) for row in c['paid_capacity_adjoints']]
        for index,(form,field,adjoint,record,source) in enumerate(zip(initial_forms,measurements,adjoints,
                c['paid_capacity_records'],c['paid_capacity_adjoints'])):
            attach_retained_capacity(form,field,adjoint,record,source,index)
        del measurements,adjoints
        cap.ORIGINAL_CENTRES=peaks.add_many_peak_centres
        centres,normals,radii,basis_read=cap.add_gauss_centres(initial_forms,nodefields,pressure,c,seed,out)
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
        world=FiniteCapacityWorld(model,normals,nodes,quads,hard,c,paid);world.initial_forms=initial_forms
        world.gauss_normalizers=[float(row['fixed_normalizer']) for row in c['paid_capacity_records']]
        a=np.zeros(len(centres))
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
                blocks,selection=world.finite_blocks(current)
                dz,exchange=solve_guarded_quadratic(H,gradient,Cscaled,requested,len(terms),scale_blocks(blocks,scale),
                    maximum_rounds=c['finite_cone_exchange_rounds'],cone_tolerance=c['finite_cone_tolerance'],
                    qp_tolerance=c['constraint_qp_tolerance'],stationarity_tolerance=c['constraint_stationarity_tolerance'],
                    maximum_new_rows=c['finite_cone_new_rows_per_round'],out=out,prefix='finite-'+str(stage)+'-'+str(iteration))
                qp=dict(exchange['rounds'][-1]['qp']);qp['finite_exchange']=exchange
                qp['true_finite_site_selection']=selection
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
                    unused_rows,unused_rhs,finite_gaps=finite_supports(blocks,amplitude*da,len(a),
                        c['finite_cone_tolerance'],False,0)
                    if max(finite_gaps.values(),default=0.)>c['finite_cone_tolerance']:
                        tr=dict(amplitude=amplitude,physical={},evaluation_id=[stage,iteration,trial_index],
                            unshifted_finite_cone_gaps=finite_gaps,
                            status='rejected_sufficient_finite_cones_before_world_evaluation')
                        trials.append(tr);seen_trials[trial_key]=tr;continue
                    physical=world.physical(trial_a);rr=physical['read']
                    tr=dict(amplitude=amplitude,physical=rr,evaluation_id=[stage,iteration,trial_index],unshifted_finite_cone_gaps=finite_gaps)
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
                        geometry_check=world.accept_geometry(current,candidate)
                        tr['complete_geometry_check']=geometry_check
                        if not geometry_check['accepted']:
                            tr['status']='rejected_complete_node_diameter_or_ordered_balls'
                            del candidate;gc.collect();continue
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
                    ir['current_paid_fields']=save_complete(out,'normal-current-'+str(stage)+'-'+str(iteration),world,current,c,with_balls=False)
                print('FINITE_CAPACITY_COMPLETE_WORLD_ITERATION',json.dumps(plain(ir),allow_nan=False),flush=True);write()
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
        doc['status']='complete_finite_cone_capacity_guarded_world_retained';write()
    except BaseException as exc:
        doc['status']='partial';doc['errors'].append(dict(error=repr(exc)));traceback.print_exc();raise
    finally:
        if a is not None and model is not None and old is not None:
            doc['last_definition']=save_definition(out,'normal-last-complete-definition',model,normals,a,old,c)
        if world is not None:
            doc['new_complete_geometry_evaluations']=world.complete_geometry_calls
            doc['complete_geometry_reads_reused']=world.complete_geometry_cache_hits
        write();print('FINITE_CAPACITY_COMPLETE_WORLD_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)



def main():
    cap.OUT=Path(sys.argv[2]);cap.OUT.mkdir(exist_ok=True);start=time.perf_counter_ns()
    cap.ORIGINAL_COMPLETE_SAVE=cached_complete_save
    cap.EXT.update(status='new_finite_capacity_world_running',old_mixed_moment_adjoints_repeated=0,
        old_successful_quadratic_reference_tests_repeated=0)
    try:
        world_main();cap.EXT['status']='complete_new_finite_capacity_world'
    except BaseException as e:
        cap.EXT.update(status='partial',error=repr(e));raise
    finally:
        cap.EXT['outer_extension_elapsed_ns']=time.perf_counter_ns()-start
        if cap.CURRENT is not None:cap.EXT['latest_evaluated_physical']=getattr(cap.CURRENT,'latest_physical',None)
        (cap.OUT/'one-capacity-physical-extension-summary.json').write_text(json.dumps(plain(cap.EXT),allow_nan=False)+'\n')
        print('FINITE_CAPACITY_EXTENSION_RESULT',json.dumps(plain(cap.EXT),allow_nan=False),flush=True)

if __name__=='__main__':main()
