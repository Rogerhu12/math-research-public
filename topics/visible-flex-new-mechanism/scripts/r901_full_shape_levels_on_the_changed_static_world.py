"""Run all original material stages with the augmented R898 model and original complete acceptance gates."""
import numpy as np
from r851_native_paid_book import aid,save_json
from r860_full_shape_QR_and_actual_world_trials import physical_goal
from r862_full_true_material_cartesian_and_synchronization import labels,lower_degree
from r862_full_closed_shape_and_independent_jacobian import both
from r876_whole_anchored_material_world import controls_digest
from r901_full_deep_world_columns_and_physical_trials import iterate
from r889_protected_material_and_full_closed_physical_reads import World
from r901_complete_protected_material_and_stationary_observer import Reader
from r901_deeper_stationary_closure_and_actual_world_mesh import CLOSURE
from r889_protected_radius_and_full_material_design import MATERIAL


def run(book,source,cfg,state,checkpoint):
    levels=cfg['levels']
    def save():save_json(checkpoint,state)
    for level in range(state['stage'],len(levels)):
        registered=levels[level];actual=source.stage(level);raw=source.raw(actual)
        if state['current'] is None:
            if level:
                previous=np.asarray(state['q'],float)
                q=lower_degree(previous,source.stage(level-1),actual)
                exported=state['history'][-1]['export_key']
                controls=book.calculated('r876_complete_material_exported_position_controls',exported)
                if controls is None:raise FileNotFoundError('last retained complete R876 position')
                owner=['r876_previous_level',exported]
            else:
                q=lower_degree(source.base,source.original_stage,actual)
                controls=source.base_tables;owner=source.anchor_id
            label=[owner,aid(q),controls_digest(controls),raw.key]
            book.unit('r876_complete_global_baseline_material_tables',label,lambda:controls)
            state['current']=dict(stage=level,iteration=0,accepted=0,records=[],trust=cfg['initial_trust'],
                                  inputq=q.tolist(),table_key=label,physical_parent=owner)
            state['q']=q.tolist();save()
        snap=state['current'];anchor=np.asarray(snap['inputq'],float)
        controls=book.calculated('r876_complete_global_baseline_material_tables',snap['table_key'])
        if controls is None:raise FileNotFoundError('current level lacks retained whole material controls')
        fields,meshes=source.retained_world(level,raw,anchor,controls,snap['physical_parent'])
        world=World(book,raw,anchor,controls,snap['physical_parent'],paid_fields=fields)
        world.retained_meshes=meshes;world.retained_native=source.native
        # A different metric changes the normalized residual and its full matrix.
        # Only original registered world positions and their geometry can be shared.
        world.old_model=None
        readers=[Reader(world,spec,cfg) for spec in registered['grids']]
        if 'initial' not in snap:
            # Apply the equality of functions on the actual fixed knots, plus the two original
            # independent material grids; the tables, not just these finite debits, specify the anchor.
            for reader in readers:
                field=reader.field(anchor);base=world.anchor_field(reader.grid)
                def record():
                    return dict(canonical_parent=snap['table_key'],registered_parent=world.ownership,
                        inputq=aid(anchor),t=reader.grid.t,phi=reader.grid.phi,
                        signed_field_difference=field['physical']-base['physical'],
                        signed_metric_difference=np.stack((field['m']-base['m'],field['D']-base['D'])),
                        unchanged_tail_from=world.cut,
                        paid_original_two_grid_field=bool(fields),material=MATERIAL,original_normalized_columns_used=0,
                        finite_preparation_branch=field['chart'])
                book.unit('r876_actual_two_grid_seam_and_complete_center_jet_identity',reader.active_key+[aid(anchor)],record)
            snap['initial']=both(readers,anchor);save()
        tags=labels(actual);eligible=set(labels(registered))
        while snap['iteration']<registered['iterations']:
            q=np.asarray(state['q'],float);base=both(readers,q)
            if physical_goal(base,cfg['target']) and state['frozen'] is None:
                d=actual['design']+1
                state['frozen']=dict(material=MATERIAL,protected_coordinate='original_zero_design_arclength',level=level,actual_q=aid(q),stationary_world=CLOSURE,material_degree=actual['design'],
                                    coefficients=q[-2*d:].reshape(2,-1).tolist(),finite_gates=base)
                save()
            if state['frozen'] and physical_goal(base,cfg['solver_tolerance']):
                snap['stop']='both_finite_same_metric_solver_goals';break
            active=[j for j,v in enumerate(tags) if v in eligible and
                      (v[0]!='design' or registered['variable_material'] and state['frozen'] is None)]
            key=[[r.key for r in readers],snap['iteration'],aid(q),list(active),snap['trust']]
            report=book.calculated('r901_true_changed_shell_and_all_complete_physical_trials',key)
            if report is None:
                x,info=iterate(book,readers,q,active,snap['trust'],cfg)
                report=book.unit('r901_true_changed_shell_and_all_complete_physical_trials',key,lambda:dict(nextq=x,info=info))
            else:x,info=report['nextq'],report['info']
            snap['records'].append(dict(start=aid(q),iteration=snap['iteration'],complete_columns=len(active),
                    reason=info['reason'],checks=info.get('checks'),trials=len(info.get('trials',[])),full_trial_key=key))
            snap['iteration']+=1
            if x is None:snap['stop']=info['reason'];save();break
            state['q']=x.tolist();state['accepted']+=1;snap['accepted']+=1
            snap['trust']=min(cfg['maximum_trust'],snap['trust']*1.35);save()
        q=np.asarray(state['q'],float)
        snap['last']=both(readers,q);snap['q']=aid(q)
        snap['export_key']=[world.key,world.offset_id,aid(q)]
        book.unit('r876_complete_material_exported_position_controls',snap['export_key'],lambda:world.exported_controls(q))
        snap['stop']=snap.get('stop','all_configured_iterations_completed')
        state['history'].append(snap);state['current']=None;state['stage']=level+1;save()
    return 'complete_r901_changed_shell_and_augmented_physical_model_schedule'
