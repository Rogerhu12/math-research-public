"""Initialize the genuinely wider analytic sphere once, then move its complete world.
No previously computed physical world or harmonic solve is repeated.
"""
import gc,json,shutil,sys,time,traceback
from pathlib import Path
import numpy as np
from r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks import FoldedStadium
from r938_positive_tensor_material_clocks_with_exact_open_collars_and_actual_inverse_two_jets import StadiumCurve
from r938_change_a_wider_complete_folded_sphere_in_real_space_after_positive_material_clocks import AmbientModel
from r938_change_the_complete_folded_stadium_bridge_and_one_rotational_metric import full_mesh
from r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric import info,plain
from r938_solve_periodic_q1_harmonic_trials_and_dual_boundary_energies_on_the_actual_continuous_annulus import ContinuousAnnulusQ1
from r938_read_actual_continuous_q1_capacity_boundary_couplings_and_true_normal_loads_on_the_complete_retained_sphere import evaluate_chunks,save_form
import r938_relocalize_both_actual_boundary_loads_and_curvature_sites_after_the_six_accepted_complete_world_steps as continuation

TAU=2*np.pi

def main():
    cfg,out=map(Path,sys.argv[1:3]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();dest=Path('restored');dest.mkdir(exist_ok=True)
    initial=dict(scope=c['scope'],complete_initial_fields=[],new_continuous_trial_solves=0,
        old_scientific_evaluations_repeated=0,errors=[])
    def write_initial():
        initial['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'fresh-seed-initialization.tmp';p.write_text(json.dumps(plain(initial),allow_nan=False)+'\n')
        p.replace(out/'fresh-seed-initialization.json')
        print('FRESH_WIDER_SEED_PROGRESS',json.dumps(dict(layouts=len(initial['complete_initial_fields']),
            trial_solves=initial['new_continuous_trial_solves'],elapsed_ns=initial['elapsed_ns'])),flush=True)
    write_initial()
    try:
        if c['restore_archives']:raise ArithmeticError('This new analytic seed must not import an old physical image')
        seed=FoldedStadium(c);curve=StadiumCurve(seed)
        model=AmbientModel(c,seed,curve,[],np.empty((0,3)),np.empty(0));x=np.zeros(model.size)
        p=out/'fresh-wider-seed-complete-definition.npz'
        np.savez_compressed(p,shape_coefficients=np.zeros((0,1,3)),ambient_centres=np.empty((0,3)),
            ambient_radii=np.empty(0),clock_count=np.array(0),geometry_composition_depth=np.array(0),
            configuration=np.array(json.dumps(c,sort_keys=True)),
            material_map_kind=np.array('the new complete analytic wider seed; no common reference metric'))
        initial['seed_definition']=info(p);nodes=[];forms=[]
        w=c['hard_coordinate_width'];t=np.array([.5-1/(2*np.sqrt(3)),.5+1/(2*np.sqrt(3))])
        for index,spec in enumerate(c['canonical_layouts']):
            nr,nu=spec['radial_points'],spec['angles'];ends=np.array(spec['end_stations'])
            q=np.unique(np.r_[0.,w*.23,w*.79,w+1e-6,ends,(np.arange(nr)+spec['radial_shift'])/nr,
                1-ends,1-w-1e-6,1-w*.79,1.])
            u=TAU*(np.arange(nu)+spec['angular_shift'])/nu
            grid=model.grid(q,u);state=grid.state(x)
            p=out/('fresh-wider-seed-nodes-'+str(index)+'.npz')
            np.savez_compressed(p,q=q,u=u,six_world_jets=state['W'],unit_normal=state['N'],
                principal_curvatures=state['k'])
            node=info(p);nodes.append(node)
            row=dict(index=index,nodes=node,maximum_nodal_curvature=float(np.max(abs(state['k']))))
            initial['complete_initial_fields'].append(row);write_initial()
            qg=(q[:-1,None]+np.diff(q)[:,None]*t).ravel();ug=(u[:,None]+TAU/nu*t).ravel()
            qq,uu=np.meshgrid(qg,ug,indexing='ij')
            W=evaluate_chunks(curve,qq.ravel(),uu.ravel(),c['canonical_world_batch'])
            form=ContinuousAnnulusQ1(q,u,W,c['boundary_harmonic_modes'])
            initial['new_continuous_trial_solves']+=1
            if not (np.array_equal(form.qg,qg) and np.array_equal(form.ug,ug)):
                raise ArithmeticError('Fresh actual quadrature mismatch')
            entry=save_form(out,'fresh-wider-seed-form-'+str(index),form,spec);forms.append(entry)
            row.update(form=entry,energies=form.record(c['target_metric_epsilon']))
            write_initial();del form,W,state;gc.collect()
        initial['complete_mesh']=full_mesh(out,'fresh-wider-seed-complete',model,x,*c['mesh_shape'])
        records=[initial['seed_definition'],initial['complete_mesh'],*nodes,*forms]
        for row in records:shutil.copy2(out/row['name'],dest/row['name'])
        derived=dict(c);derived.update(retained_clock_definition=initial['seed_definition'],
            retained_mesh=initial['complete_mesh'],paid_node_fields=nodes,paid_q1_forms=forms,
            restored_clock_sources=[initial['seed_definition']])
        dcfg=out/'fresh-wider-derived-continuation.json'
        dcfg.write_text(json.dumps(derived,sort_keys=True,indent=2)+'\n')
        initial['derived_continuation_configuration']=info(dcfg)
        initial['status']='complete_new_analytic_seed_retained_once';write_initial()
        del model,curve,seed;gc.collect()
        sys.argv=[continuation.__file__,str(dcfg),str(out)]
        continuation.main()
    except BaseException as exc:
        initial['errors'].append(dict(error=repr(exc)));traceback.print_exc();raise
    finally:
        initial['whole_new_input_elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.json'
        if p.exists():
            doc=json.loads(p.read_bytes());doc['continued_physical_step_elapsed_ns']=doc.get('elapsed_ns')
        else:doc=dict(status='partial_new_analytic_initialization')
        doc['fresh_analytic_initialization']=initial
        doc['elapsed_ns']=time.perf_counter_ns()-start
        p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n')
        print('FRESH_WIDER_WORLD_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)

if __name__=='__main__':main()
