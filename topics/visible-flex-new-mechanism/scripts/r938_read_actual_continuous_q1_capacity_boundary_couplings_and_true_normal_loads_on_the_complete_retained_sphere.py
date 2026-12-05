"""Larger harmonic trial spaces on true continuous quadrature points of the same complete sphere."""
import gc,json,sys,time,traceback
from pathlib import Path
import numpy as np
from r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks import FoldedStadium
from r938_positive_tensor_material_clocks_with_exact_open_collars_and_actual_inverse_two_jets import StadiumCurve
from r938_rebase_true_spatial_layers_and_material_charts_with_measured_physical_step_limits import compose_saved_ambient,read_retained
from r938_pull_smooth_ambient_bridge_directions_back_to_the_complete_material_two_jets import AmbientBasis
from r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric import info,plain
from r938_solve_periodic_q1_harmonic_trials_and_dual_boundary_energies_on_the_actual_continuous_annulus import ContinuousAnnulusQ1
from r938_localize_the_true_spatial_normal_loads_of_annular_boundary_energies_and_build_compact_cartesian_bends import (
    normal_load,choose_centers,PhysicalPatches)

TAU=2*np.pi

def evaluate_chunks(curve,q,u,batch):
    rows=[]
    for start in range(0,len(q),batch):rows.append(curve.evaluate(q[start:start+batch],u[start:start+batch]))
    return np.concatenate(rows,axis=1)

def mask_six(W,ambient):
    m,g,H=ambient.mask(W[0])
    dot=lambda a,b:np.sum(a*b,axis=-1)
    return np.stack((m,dot(g,W[1]),dot(g,W[2]),
        dot(g,W[3])+np.einsum('ni,nij,nj->n',W[1],H,W[1]),
        dot(g,W[4])+np.einsum('ni,nij,nj->n',W[1],H,W[2]),
        dot(g,W[5])+np.einsum('ni,nij,nj->n',W[2],H,W[2])))

def save_form(out,name,form,spec):
    path=out/(name+'.npz');K=form.K.tocsr()
    np.savez_compressed(path,q=form.q,u=form.u,quadrature_q=form.qg,quadrature_u=form.ug,
        six_world_jets=form.W,primal_coefficients=form.primal_coeff,dual_coefficients=form.dual_coeff,
        dual_periods=form.dual_period,angle_coefficients=form.angle_coeff,upper=form.upper,lower=form.lower,
        quadrature_weights=form.weights,physical_measure=form.mass,conductivity=form.A,
        capacity_trial=form.capacity_trial,angle_trial=form.angle,
        capacity_gradient=form.primal_grad[:,:,0],angle_gradient=form.angle_grad,
        stiffness_data=K.data,stiffness_indices=K.indices,stiffness_indptr=K.indptr,
        stiffness_shape=np.array(K.shape),configuration=np.array(json.dumps(spec,sort_keys=True)))
    return info(path)

def main():
    cfg,out=map(Path,sys.argv[1:3]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='new_continuous_Q1_energy_input',scope=c['scope'],layouts=[],errors=[],
        old_physical_solves_repeated=0,old_spectral_trial_solves_repeated=0)
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');tmp.replace(out/'summary.json')
        print('CONTINUOUS_Q1_PROGRESS',json.dumps(dict(status=doc['status'],layouts=len(doc['layouts']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    write()
    try:
        definition=read_retained(c['retained_clock_definition'])
        with np.load(definition,allow_pickle=False) as z:old={key:z[key].copy() for key in z.files}
        seed=FoldedStadium(c);curve=compose_saved_ambient(StadiumCurve(seed),old,seed)
        doc['retained_complete_definition']=info(definition)
        dummy=AmbientBasis(np.empty((0,3)),np.empty(0),c,seed.height)
        w=c['hard_coordinate_width'];t=np.array([.5-1/(2*np.sqrt(3)),.5+1/(2*np.sqrt(3))])
        for index,spec in enumerate(c['canonical_layouts']):
            nr,nu,shift=spec['radial_points'],spec['angles'],spec['angular_shift']
            ends=np.array(spec['end_stations'])
            q=np.unique(np.r_[0.,w*.23,w*.79,w+1e-6,ends,(np.arange(nr)+spec['radial_shift'])/nr,
                1-ends,1-w-1e-6,1-w*.79,1.])
            u=TAU*(np.arange(nu)+shift)/nu
            qg=(q[:-1,None]+np.diff(q)[:,None]*t).ravel();ug=(u[:,None]+TAU/nu*t).ravel()
            qq,uu=np.meshgrid(qg,ug,indexing='ij')
            W=evaluate_chunks(curve,qq.ravel(),uu.ravel(),c['canonical_world_batch'])
            wp=out/('continuous-quadrature-world-'+str(index)+'.npz')
            np.savez_compressed(wp,node_q=q,node_u=u,quadrature_q=qg,quadrature_u=ug,six_world_jets=W,
                retained_definition_sha256=np.array(c['retained_clock_definition']['sha256']))
            row=dict(index=index,new_quadrature_world=info(wp));doc['layouts'].append(row);write()
            form=ContinuousAnnulusQ1(q,u,W,c['boundary_harmonic_modes'])
            if not np.array_equal(form.qg,qg) or not np.array_equal(form.ug,ug):raise ArithmeticError('The true quadrature points differ')
            row.update(form.record(c['target_metric_epsilon']))
            row['physical_complete_area']=row['physical_annulus_area']+2*np.pi*c['hard_radius']**2
            row['form_definition']=save_form(out,'continuous-Q1-form-'+str(index),form,spec);write()
            if index==0:
                vals,mixed=form.mixed_linear()
                pair=row['boundary_energy']['leading_distinct_frequency_pairs'][0];i,j=pair['i'],pair['j']
                su=form.boundary_stress('upper',i,j);sl=form.boundary_stress('lower',i,j)
                stresses=np.concatenate((mixed,su[None],sl[None]))
                gate=mask_six(W,dummy);free=gate[0]>c['load_free_threshold']
                bands=np.asarray(c['load_radial_bands']);radial=np.repeat(qg,len(ug))
                selectors=[(radial>=a)&(radial<=b) for a,b in zip(bands[:-1],bands[1:])]
                N,density,loadread=normal_load(W,stresses,form.mass,free,selectors)
                reflections=np.eye(3)[None]
                centres,normals,radii=choose_centers(W,N,density,form.mass,free,c['normal_load_centres'],
                    c['normal_load_radii'],reflections)
                pp=out/'continuous-Q1-actual-normal-loads.npz'
                np.savez_compressed(pp,density=density,normal=N,free=free,centres=centres,
                    directions=normals,radii=radii,radial_bands=bands,
                    mixed_values=vals,boundary_pair=np.array([i,j]))
                row['physical_normal_load']=dict(**loadread,definition=info(pp),centres=len(centres),
                    row_order='m=1..6 times [1,cos(pi*f),sin(pi*f)], then selected upper and lower cross energies',
                    selected_boundary_pair=pair,free_threshold=c['load_free_threshold'])
                if len(centres)<2:raise ArithmeticError('The true free loads do not supply two actual spatial sites')
                patches=PhysicalPatches(centres[:2],normals[:2],radii[:2],reflections)
                columns=patches.columns(W,gate)
                direction=columns@np.array([.3,-.4]);maximum=float(np.max(np.linalg.norm(direction[0],axis=1)))
                if maximum<=1e-12:raise ArithmeticError('The new spatial normal direction vanished')
                direction/=maximum
                direct=np.einsum('knac,nac->k',stresses,direction[1:3].transpose(1,0,2))
                h=c['gradient_step'];reads=[]
                for sign in (1,-1):
                    probe=ContinuousAnnulusQ1(q,u,W+sign*h*direction,c['boundary_harmonic_modes'])
                    mm=probe.mixed_read()
                    v=np.linalg.norm(np.asarray(mm['real_vector']).reshape(-1,2),axis=1)
                    reads.append(np.r_[v,probe.upper[i,j],probe.lower[i,j]])
                    del probe;gc.collect()
                fd=(reads[0]-reads[1])/(2*h)
                error=float(np.linalg.norm(fd-direct)/max(1.,np.linalg.norm(fd),np.linalg.norm(direct)))
                check=out/'continuous-Q1-normal-direction-and-two-responses.npz'
                np.savez_compressed(check,direction=direction,direct=direct,finite_difference=fd,
                    patch_centres=centres[:2],patch_normals=normals[:2],patch_radii=radii[:2])
                row['actual_shape_derivative']=dict(relative_error=error,definition=info(check),
                    includes_capacity_angle_and_both_boundary_energy_responses=True)
                write()
                if error>c['gradient_tolerance']:raise ArithmeticError('The continuous Q1 true normal derivative failed')
                del mixed,stresses,density,columns,direction
            del form,W;gc.collect()
        doc['status']='two_continuous_Q1_full_annular_trial_spaces_retained';write()
    except BaseException as exc:
        doc['status']='partial';doc['errors'].append(dict(error=repr(exc)));traceback.print_exc();raise
    finally:
        write();print('CONTINUOUS_Q1_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)

if __name__=='__main__':main()
