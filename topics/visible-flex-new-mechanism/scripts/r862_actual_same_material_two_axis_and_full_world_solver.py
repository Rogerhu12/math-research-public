"""R862. Carry the verified R860 physical donor through all new shape and material stages."""
import argparse
import json
import os
from pathlib import Path
import time
import traceback
import numpy as np
from r851_native_paid_book import Book,ClockStop,aid,plain,save_json,sha
from r860_full_shape_QR_and_actual_world_trials import physical_goal
from r862_actual_completed_world_donor import Original,Donor
from r860_enclosed_material_metric_and_hard_traces import Target
from r862_raw_central_curvature_and_complete_gram_boxes import RawCentralAtlas,begin_cover,advance_cover
from r862_two_marked_axis_curvatures_and_same_physical_seed import AxisBalancedSeed
from r862_true_weighted_material_moments import MaterialMoments
from r862_full_true_material_cartesian_and_synchronization import World,labels,lower_degree
from r862_complete_physical_observer_and_true_tail import Reader
from r862_full_closed_shape_and_independent_jacobian import both,iterate


class Journal(Book):
    def calculated(self,kind,key):
        name=kind+'-'+sha(plain([self.ident,kind,key]).encode())+'.npz'
        if name in self.closed_domain:raise ValueError(self.closed_domain[name]['error'])
        if name not in self.index and not (self.bin/name).is_file():return None
        return self.unit(kind,key,None)


def run(book,original,cfg,state,cp):
    donor=Donor(original,book,cfg['collar'])
    axes=original.axis_records()
    seed=AxisBalancedSeed(original.mother,donor.collar,book,prior_axis_rows=axes,**cfg['axis'])
    axis_certificate=book.unit('r862_raw_two_axis_source_exact_end_traces_length_curvature_bottom',
                              [original.qkey,original.report['source']['artifact_sha256'],cfg['axis']],seed.source_receipt)
    state['raw_source']=axis_certificate
    config=cfg['levels']
    weights=MaterialMoments(book,donor.collar,max(s['true_degree'] for s in config))
    def save():save_json(cp,state)
    for level in range(state['stage'],len(config)):
        st=config[level];world=World(book,donor,seed,weights,donor.collar,st,cfg,book.ident)
        tags=labels(st);snapshot=state['current']
        if snapshot is None:
            previous=state['q']
            inputq=np.zeros(len(tags)) if level==0 else lower_degree(previous,config[level-1],st)
            seed_key=None
            if level:
                h=state['history'][-1]
                controls=book.calculated('r862_actual_accepted_or_last_retained_sync_controls',h['export_key'])
                if controls is None:raise FileNotFoundError('completed stage actual clock controls absent')
                seed_key=[world.key,aid(inputq),h['export_key']]
                anchor=world.state(inputq)
                book.unit('r862_scientific_same_world_offset_for_new_material_space',seed_key,
                                lambda:[*controls,dict(t=anchor['control_t'],coeff=anchor['coeff'],factor=-1)])
            state['q']=inputq.tolist()
            snapshot=state['current']=dict(inputq=inputq.tolist(),seed_key=seed_key,iteration=0,
                    accepted=0,stage=level,trust=cfg['initial_trust'],records=[])
            save()
        if snapshot['seed_key'] is not None:
            offset=book.calculated('r862_scientific_same_world_offset_for_new_material_space',snapshot['seed_key'])
            if offset is None:raise FileNotFoundError('missing actual mapped continuation offset')
            world.install_offset(offset,snapshot['seed_key'],snapshot['inputq'])
        readers=[Reader(world,g,cfg) for g in st['grids']]
        q=np.asarray(state['q'])
        if 'initial' not in snapshot:
            snapshot['initial']=both(readers,q)
            if level==0:
                # Same labels on both worlds. Preserve the complete physical discrepancy and the two original
                # material functions. The new shape is not an acceptance in the R860 parent space.
                for r in readers:
                    new=r.field(q)
                    def debit():
                        return dict(new_minus_paid_parent_all_seven=new['physical']-r.grid.old,
                                    all_seven_sup=np.max(abs(new['physical']-r.grid.old),axis=(1,2,3)),
                                    material_t=r.grid.t,material_phi=r.grid.phi,original_parent_q=original.qkey)
                    book.unit('r862_seven_world_jet_transfer_from_actual_last_R860_shape',r.key+[aid(q)],debit)
            save()
        while snapshot['iteration']<st['iterations']:
            q=np.asarray(state['q']);prev=both(readers,q)
            if physical_goal(prev,cfg['target']) and state['frozen'] is None:
                state['frozen']=dict(level=level,actual_q=aid(q),material_degree=st['design'],
                             coefficients=q[-2*(st['design']+1):].reshape(2,-1).tolist(),finite_gates=prev)
                save()
            if state['frozen'] and physical_goal(prev,cfg['solver_tolerance']):
                snapshot['stop']='both_finite_same_metric_solver_goals';break
            active=[i for i,k in enumerate(tags) if k[0]!='design' or
                    (st['variable_material'] and state['frozen'] is None)]
            x,report=iterate(book,readers,q,active,snapshot['trust'],cfg)
            key=[r.key for r in readers]+[snapshot['iteration'],aid(q),active]
            book.unit('r862_genuine_finite_whole_input_iteration_and_all_trials',key,lambda:report)
            snapshot['records'].append(dict(start=aid(q),stage=level,iteration=snapshot['iteration'],
                    active_count=len(active),reason=report['reason'],checked=report.get('checks'),trial_count=len(report.get('trials',[]))))
            snapshot['iteration']+=1
            if x is None:
                snapshot['stop']=report['reason'];save();break
            state['q']=x.tolist();snapshot['accepted']+=1;state['accepted']+=1
            snapshot['trust']=min(cfg['maximum_trust'],1.35*snapshot['trust']);save()
        q=np.asarray(state['q']);snapshot['last']=both(readers,q);snapshot['q']=aid(q)
        snapshot['export_key']=[world.key,world.offset_id,aid(q)]
        world.state(q)
        book.unit('r862_actual_accepted_or_last_retained_sync_controls',snapshot['export_key'],lambda:world.exported_controls(q))
        snapshot['stop']=snapshot.get('stop','all_configured_iterations_completed')
        state['history'].append(snapshot);state['current']=None;state['stage']=level+1;save()
    # This all-angle diagnostic applies to the raw two-axis input.
    key=[original.qkey,cfg['axis'],original.report['source']['artifact_sha256']]
    atlas=RawCentralAtlas(seed,Target(donor.collar))
    file=book.root/'raw-source-central-cover.json'
    frontier=json.loads(file.read_bytes()) if file.is_file() else begin_cover(atlas,cfg['raw_certificate_depth'])
    while frontier['pending'] and not frontier['violations']:
        advance_cover(book,key,atlas,frontier)
        save_json(file,frontier)
    state['raw_curvature_frontier']={k:len(frontier[k]) for k in ('pending','passed','unresolved','violations')}
    save()
    return 'finished_new_synchronized_full_shape_schedule'


def main():
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise SystemExit('R862 scientific evaluation requires its registered public allocation')
    p=argparse.ArgumentParser();p.add_argument('--request-path',required=True,type=Path);p.add_argument('--config',required=True,type=Path)
    p.add_argument('--parent',required=True,type=Path);p.add_argument('--state',default='r862-paid-state')
    a=p.parse_args();request=json.loads(a.request_path.read_bytes());cfg=json.loads(a.config.read_bytes())
    for name,h in request['source_sha256'].items():
        if sha(Path(name).read_bytes())!=h:raise ValueError('different R862 bound source '+name)
    parent=Original(a.parent)
    identity=dict(definition='R862 true two-axis shoulder, full positive material, three-dimensional synchronized world',
                  scientific=request['scope']['scientific_bindings'],config=cfg,source=parent.ident,source_q=parent.qkey,
                  original_R860=parent.report['source']['artifact_sha256'],old_R855=parent.report['previous_33']['complete_zip']['artifact_sha256'],
                  new_parent_provider=sha((a.parent/'complete-r860-natural-provider.json').read_bytes()),numpy=np.__version__)
    book=Journal(a.state,identity,cfg['seconds']);cp=book.root/'continuation.json'
    state=json.loads(cp.read_bytes()) if cp.exists() else dict(identity=book.ident,stage=0,accepted=0,
                 current=None,q=None,frozen=None,history=[])
    if state['identity']!=book.ident:raise ValueError('another R862 checkpoint')
    err=None
    try:why=run(book,parent,cfg,state,cp)
    except ClockStop:why='paid_partial'
    except Exception as e:why='scientific_error';err=repr(e);traceback.print_exc()
    fin=dict(kind=why,identity=book.ident,actual=state,error=err,next=book.next if why=='paid_partial' else None,
             original_R860=dict(q=parent.qkey,scientific_seconds=parent.fee,units=3904,accepts=14),
             original_R855_cost=parent.fee_33,original_R855_units=33,paid_total=len(book.index),failed_domains=len(book.closed_domain),
             no_continuous_shell_certified=True,current_allocation_science=book.sci,current_allocation_archive_io=book.io,
             elapsed_this_allocation=time.monotonic()-book.start)
    save_json(book.root/'final.json',fin);print('R862_ACTUAL_FULL_STATE '+plain(fin),flush=True)
    if err:raise SystemExit(1)


if __name__=='__main__':
    main()
