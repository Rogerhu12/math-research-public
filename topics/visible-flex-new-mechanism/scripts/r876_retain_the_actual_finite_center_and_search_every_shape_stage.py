"""Actual material transfer, complete shape search and positive-tail goals for R876."""
import json
import numpy as np
from r851_native_paid_book import aid,plain,save_json
from r860_full_shape_QR_and_actual_world_trials import physical_goal
from r862_actual_completed_world_donor import Donor
from r862_full_true_material_cartesian_and_synchronization import World as Raw,labels,lower_degree
from r862_full_closed_shape_and_independent_jacobian import both
from r862_two_marked_axis_curvatures_and_same_physical_seed import AxisBalancedSeed
from r862_true_weighted_material_moments import MaterialMoments
from r876_whole_anchored_material_world import World,controls_digest
from r876_full_linear_corrections_and_both_physical_direction_tests import OldModel,Reader,iterate


def enlarged(current,parent):
    """The accepted parent's higher modes remain actual base coefficients on coarser levels."""
    ans=dict(current)
    ans['old_basis']=[max(a,b) for a,b in zip(current['old_basis'],parent['old_basis'],strict=True)]
    for k in ('angle','design','true_degree'):
        ans[k]=max(current[k],parent[k])
    return ans


class Source:
    def __init__(self,book,native,models,original,final,cfg,run):
        self.native=native;self.models=models;self.cfg=cfg;self.run=run;self.book=book
        self.original=original
        self.donor=Donor(original,book,cfg['collar'])
        self.seed=AxisBalancedSeed(original.mother,self.donor.collar,book,
                         prior_axis_rows=original.axis_records(),**cfg['axis'])
        self.weights=MaterialMoments(book,self.donor.collar,max(s['true_degree'] for s in cfg['levels']))
        paid=final['actual'];self.accepts=paid['accepted'];self.frozen=paid['frozen']
        if self.accepts:
            last=paid['current'] if paid['current'] is not None else paid['history'][-1]
            self.base_level=last['stage'];self.base=np.asarray(paid['q'],dtype=float)
            self.original_stage=cfg['levels'][self.base_level]
            raw=self.raw(self.original_stage)
            if self.base.shape!=(len(labels(self.original_stage)),):
                raise ValueError('parent coordinates do not span its retained stage')
            if last['seed_key'] is not None:
                data=book.calculated('r862_scientific_same_world_offset_for_new_material_space',last['seed_key'])
                if data is None:raise FileNotFoundError('missing paid parent anchor offset')
                raw.install_offset(data,last['seed_key'],last['inputq'])
            export_key=[raw.key,raw.offset_id,aid(self.base)]
            ctrl=book.calculated('r862_actual_accepted_or_last_retained_sync_controls',export_key)
            if ctrl is None:
                # A finite work horizon can end after a genuine acceptance but before export.
                # Assemble only the existing positive-clock and offset tables in that case.
                qid=aid(self.base)
                prior=book.calculated('r862_full_signed_root_and_one_C2_synchronization_correction',raw.key+[qid])
                if prior is None:raise FileNotFoundError('accepted parent has no retained chart')
                ctrl=list(raw.offset[:-1]) if raw.seam_anchor==qid else [
                     *raw.offset,dict(t=prior['control_t'],coeff=prior['coeff'],factor=1)]
            self.base_tables=ctrl;self.anchor_id=[self.run,self.base_level,aid(self.base),export_key]
        else:
            self.base_level=0;self.original_stage=cfg['levels'][0]
            self.base=np.zeros(len(labels(self.original_stage)))
            self.base_tables=self.native.value('r862_actual_accepted_or_last_retained_sync_controls',
                self.native_terminal()['actual']['history'][0]['export_key'])
            self.anchor_id=[self.run,'original_retained_initial',aid(self.base),
                            self.native_terminal()['actual']['history'][0]['export_key']]

    def native_terminal(self):
        return json.loads(self.native.z.read(self.native.prefix+'final.json'))

    def raw(self,stage):
        return Raw(self.book,self.donor,self.seed,self.weights,self.donor.collar,stage,self.cfg,self.native.identity)

    def identical_model(self,level,raw,q,actual):
        record=self.models[level];keys,qid,_=record['key']
        if keys[0][0]!=raw.key or qid!=aid(q):return None
        old=self.native_terminal()['actual']['history'][level]['export_key']
        saved=self.native.value('r862_actual_accepted_or_last_retained_sync_controls',old)
        if controls_digest(saved)!=controls_digest(actual):return None
        return OldModel(self.native,record,raw,q,actual)

    def stage(self,level):
        return enlarged(self.cfg['levels'][level],self.original_stage)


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
        old=source.identical_model(level,raw,anchor,controls)
        world=World(book,raw,anchor,controls,snap['physical_parent'] if old is None else old.stamp,
                    paid_fields=None if old is None else old.field)
        world.old_model=old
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
                        paid_original_two_grid_field=old is not None,
                        finite_preparation_branch=field['chart'])
                book.unit('r876_actual_two_grid_seam_and_complete_center_jet_identity',reader.key+[aid(anchor)],record)
            snap['initial']=both(readers,anchor);save()
        tags=labels(actual);eligible=set(labels(registered))
        while snap['iteration']<registered['iterations']:
            q=np.asarray(state['q'],float);base=both(readers,q)
            if physical_goal(base,cfg['target']) and state['frozen'] is None:
                d=actual['design']+1
                state['frozen']=dict(level=level,actual_q=aid(q),material_degree=actual['design'],
                                    coefficients=q[-2*d:].reshape(2,-1).tolist(),finite_gates=base)
                save()
            if state['frozen'] and physical_goal(base,cfg['solver_tolerance']):
                snap['stop']='both_finite_same_metric_solver_goals';break
            active=[j for j,v in enumerate(tags) if v in eligible and
                      (v[0]!='design' or registered['variable_material'] and state['frozen'] is None)]
            key=[[r.key for r in readers],snap['iteration'],aid(q),list(active),snap['trust']]
            report=book.calculated('r876_true_model_and_all_complete_physical_trials',key)
            if report is None:
                x,info=iterate(book,readers,q,active,snap['trust'],cfg)
                report=book.unit('r876_true_model_and_all_complete_physical_trials',key,lambda:dict(nextq=x,info=info))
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
    return 'complete_smooth_clock_full_material_schedule'
