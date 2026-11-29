"""Run the R913 feasible-direction search from the three finished R901 models and their actual centers."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time
import traceback
from zipfile import ZipFile

import numpy as np
from r851_native_paid_book import ClockStop,aid,plain,rebuild,save_json,sha
from r860_full_shape_QR_and_actual_world_trials import physical_goal
from r862_actual_completed_world_donor import Original
from r862_full_closed_shape_and_independent_jacobian import both
from r862_full_true_material_cartesian_and_synchronization import labels,lower_degree
from r862_locate_original_signed_field_and_clock_discrepancies import Native
from r876_actual_anchored_world_from_completed_finite_secants import Journal
from r876_resume_the_unfinished_protected_material_column import install
from r876_whole_anchored_material_world import controls_digest
from r889_protected_material_and_full_closed_physical_reads import Source,World
from r889_protected_radius_and_full_material_design import MATERIAL
from r898_gram_and_curvature_rows_in_the_observed_metric import Center
from r898_receive_the_whole_completed_protected_shell import native_name,read
from r901_complete_protected_material_and_stationary_observer import Reader
from r901_deeper_stationary_closure_and_actual_world_mesh import CLOSURE
from r901_full_deep_world_columns_and_physical_trials import full_model
from r901_solve_the_complete_deep_stationary_and_active_shell import CompleteBook
from r913_receive_the_entire_finished_deep_shell_and_all_three_checked_models import SOURCE,IDENTITY,COL,RPT
from r913_two_smaller_finite_steps_for_the_original_incomplete_physical_directions import fill_checks
from r913_two_merits_and_fourteen_observed_bounds_on_every_candidate import attempt


class Book(CompleteBook):
    def __init__(self,root,first,final,fresh,old148,index148,end148,old901):
        super().__init__(root,first,final,fresh,old148,index148,end148)
        self.base901=old901/'received165'/'state';self.hits901=set()
        self.index901={};self.failed901={};self.complete901={}
        self.hash901=read(old901/'member-hashes.json')
        for line in (self.base901/'cost.jsonl').read_bytes().splitlines():
            z=json.loads(line);alias=first.name(z['kind'],z['key'])
            if z['event']=='saved':
                self.index901[z['file']]=z
                self.index.setdefault(alias,z)
            if z['event']=='failed':
                self.failed901[z['file']]=z;self.closed_domain.setdefault(alias,z)
        for row in read(old901/'original-models.json'):self.complete901[plain(row['key'])]=row

    def source_io(self,fn,kind,key):
        parent=self.fresh.stack[-1] if self.fresh.stack else None
        started=time.monotonic()
        try:return fn(kind,key)
        finally:
            elapsed=time.monotonic()-started;self.fresh.io+=elapsed
            if parent is not None:parent[0]+=elapsed

    def original(self,kind,key):
        return self.source_io(super().original,kind,key)

    def lookup(self,kind,key):
        return self.source_io(super().lookup,kind,key)

    def from901(self,kind,key):
        return self.source_io(self.read901,kind,key)

    def read901(self,kind,key):
        n=native_name(IDENTITY,kind,key)
        if n in self.failed901 and n not in self.index901:raise ValueError(self.failed901[n]['error'])
        if n not in self.index901:raise KeyError('missing retained R901 source '+n)
        path=self.base901/'units'/n
        with path.open('rb') as f:
            if hashlib.file_digest(f,'sha256').hexdigest()!=self.hash901['state/units/'+n]['sha256']:
                raise ValueError('R901 paid member changed')
        with np.load(path,allow_pickle=False) as z:
            meta=json.loads(z['meta'].tobytes())
            if meta['kind']!=kind or meta['id']!=IDENTITY or plain(meta['key'])!=plain(key):raise ValueError('wrong original R901 object')
            self.hits901.add(n);return rebuild(meta['data'],z)

    def unit(self,kind,key,make):
        n=native_name(IDENTITY,kind,key)
        if n in self.index901 or n in self.failed901:return self.from901(kind,key)
        return super().unit(kind,key,make)

    def calculated(self,kind,key):
        n=native_name(IDENTITY,kind,key)
        if n in self.index901 or n in self.failed901:return self.from901(kind,key)
        return super().calculated(kind,key)


def retained_spectrum(book,key,J,centers,cfg,transferred):
    original=book.calculated('r901_entire_curvature_and_original_physical_spectrum',key)
    if original is not None:return original
    residual=np.concatenate([c.base_rows for c in centers]+[c.rows for c in centers])
    nc=J.shape[1]
    if J.shape!=(len(residual),len(key[-1])):raise ValueError('augmented QR material row mismatch')
    width=max(cfg['leaf_rows'],nc+1);roots=[]
    for start in range(0,len(residual),width):
        stop=min(start+width,len(residual))
        roots.append(book.unit('r901_full_augmented_householder_leaf',key+[start,stop],
                    lambda:np.linalg.qr(np.column_stack((J[start:stop],residual[start:stop])),mode='r')))
    level=0
    while len(roots)>1:
        nxt=[]
        for i in range(0,len(roots),2):
            if i+1==len(roots):nxt.append(roots[i]);continue
            nxt.append(book.unit('r901_merge_complete_householder_factors',key+[level,i],
                                  lambda:np.linalg.qr(np.vstack(roots[i:i+2]),mode='r')))
        roots=nxt;level+=1
    def factor():
        u,s,v=np.linalg.svd(roots[0][:,:-1],full_matrices=False)
        return dict(s=s,vt=v,rhs=u.T@roots[0][:,-1],residual=float(np.linalg.norm(residual)),
                    retained_active_column_slices=transferred,
                    prior_complete_closed_world_columns_reused=0,peaks=[c.peaks for c in centers])
    return book.unit('r901_entire_curvature_and_original_physical_spectrum',key,factor)


def model(book,readers,q,indices,core,extra):
    key=[[r.key for r in readers],aid(q),indices]
    rec=book.complete901.get(plain(key));obs=[r.observe(q) for r in readers]
    centers=[Center(r.grid.t,r.grid.phi,r.field(q),o) for r,o in zip(readers,obs,strict=True)]
    def stack():
        pieces=[book.calculated(COL,key+[i]) for i in indices]
        if any(v is None for v in pieces):raise ValueError('incomplete physical columns after source assembly')
        return np.column_stack([v['column'] for v in pieces]),sum(v['old_active_key'] is not None for v in pieces)
    if rec is not None:
        if len(rec['columns'])!=len(indices):raise ValueError('incomplete R901 retained model')
        J,transferred=stack();checks=fill_checks(book,readers,q,key,J,obs,rec['checks'],core,extra)
        spectral=retained_spectrum(book,key,J,centers,core,transferred) if all(z['verified'] for z in checks) else None
    else:
        settings=dict(core,check_sizes=core['check_sizes']+extra['additional_check_sizes'])
        spectral,checks,_=full_model(book,readers,q,indices,settings)
        J=stack()[0] if spectral is not None else None
    verdict=spectral is not None and np.isfinite(spectral['s']).all() and spectral['s'][0]>0
    return key,obs,centers,J,checks,verdict


def run(book,source,cfg,opt,end901,state,checkpoint):
    for n in range(state['stage'],len(cfg['levels'])):
        original=end901['actual']['history'][n]
        stage=source.stage(n);registered=cfg['levels'][n];raw=source.raw(stage)
        if state['current'] is None:
            if not state['accepted']:
                q=np.asarray(original['inputq'],float);owner=original['physical_parent']
                label=original['table_key']
                mode='complete_source_center'
            else:
                last=state['history'][-1];q=lower_degree(np.asarray(state['q'],float),source.stage(n-1),stage)
                exported=last['export_key'];ctrl=book.calculated('r876_complete_material_exported_position_controls',exported)
                if ctrl is None:raise FileNotFoundError('retained true accepted controls missing')
                owner=['r876_previous_level',exported];label=[owner,aid(q),controls_digest(ctrl),raw.key]
                book.unit('r876_complete_global_baseline_material_tables',label,lambda:ctrl)
                mode='transfer_actual_accepted_world'
            state['current']=dict(stage=n,mode=mode,inputq=q.tolist(),physical_parent=owner,table_key=label,
                                  iteration=0,trust=cfg['initial_trust'],records=[],accepted=0)
            state['q']=q.tolist();save_json(checkpoint,state)
        snap=state['current'];owner=snap['physical_parent'];anchor=np.asarray(snap['inputq'],float)
        ctrl=book.calculated('r876_complete_global_baseline_material_tables',snap['table_key'])
        if ctrl is None:raise ValueError('missing genuine anchor control table')
        fields,meshes=source.retained_world(n,raw,anchor,ctrl,owner)
        world=World(book,raw,anchor,ctrl,owner,paid_fields=fields)
        world.retained_meshes=meshes;world.retained_native=source.native;world.old_model=None
        readers=[Reader(world,s,cfg) for s in registered['grids']]
        tags=labels(stage);eligible=set(labels(registered))
        while snap['iteration']<registered['iterations']:
            q=np.asarray(state['q'],float);base=both(readers,q)
            if not all(z['regular'] for z in base):snap['stop']='irregular actual center';break
            if physical_goal(base,cfg['target']) and state['frozen'] is None:
                dm=stage['design']+1
                state['frozen']=dict(level=n,material=MATERIAL,actual_q=aid(q),
                    stationary_world=CLOSURE,degree=stage['design'],coefficients=q[-2*dm:].reshape(2,-1).tolist(),gates=base)
                save_json(checkpoint,state)
            if state['frozen'] and physical_goal(base,cfg['solver_tolerance']):
                snap['stop']='both_complete_finite_material_goals';break
            indices=[i for i,t in enumerate(tags) if t in eligible and (t[0]!='design' or
                        registered['variable_material'] and state['frozen'] is None)]
            key,obs,centers,J,checks,verified=model(book,readers,q,indices,cfg,opt)
            if not verified:
                snap['records'].append(dict(center=aid(q),reason='complete physical model unverified',checks=checks))
                snap['stop']='complete physical model unverified';break
            saved=book.complete901.get(plain(key));prior=[]
            if saved:
                orig=end901['actual']['history'][n]['records'][0]
                prior=book.from901(RPT,orig['full_trial_key'])['info'].get('trials',[])
            trial_key=[key,snap['trust'],opt]
            label='r913_complete_bounded_simultaneous_two_merit_trials'
            result=book.calculated(label,trial_key)
            if result is None:
                # Leave the physical ray measurements and combined trials at top-level journal boundaries.
                # A run can stop and resume before any still-unpaid whole-grid sample.
                new,info=attempt(book,readers,q,indices,key,J,obs,centers,snap['trust'],opt,prior)
                result=book.unit(label,trial_key,lambda:dict(nextq=new,info=info))
            info=result['info'];x=result['nextq'];snap['iteration']+=1
            snap['records'].append(dict(center=aid(q),complete_columns=len(indices),reason=info['reason'],checks=checks,
                entire_trial_key=trial_key,combined_trials=len(info.get('actual_trials',[])),old_trials_reused=len(prior)))
            if x is None:snap['stop']=info['reason'];break
            state['q']=x.tolist();snap['accepted']+=1;state['accepted']+=1
            snap['trust']=min(cfg['maximum_trust'],snap['trust']*1.35);save_json(checkpoint,state)
        q=np.asarray(state['q'],float);snap['last']=both(readers,q);snap['q']=aid(q)
        snap['export_key']=[world.key,world.offset_id,aid(q)]
        book.unit('r876_complete_material_exported_position_controls',snap['export_key'],lambda:world.exported_controls(q))
        snap.setdefault('stop','configured_iterations_completed')
        state['history'].append(snap);state['current']=None;state['stage']=n+1;save_json(checkpoint,state)
    return 'complete_bounded_direction_schedule'


def main():
    p=argparse.ArgumentParser()
    for v in ('request-path','config','options','parent','state'):p.add_argument('--'+v,type=Path,required=True)
    a=p.parse_args();req=read(a.request_path);cfg=read(a.config);opt=read(a.options)
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise SystemExit('official scientific allocation required')
    for path,digest in req['source_sha256'].items():
        if sha(Path(path).read_bytes())!=digest:raise ValueError('different bound R913 source '+path)
    rc=read(a.parent/'receipt.json');state901=a.parent/'received165'/'state'
    end901=read(state901/'final.json')
    old148=a.parent/'received165'/'original-148'
    native=old148/'native';end148=read(native/'final.json');inventory=read(old148/'all-original-member-hashes.json')
    root=native/'original-parent';old=root/'original-attribution'/'original'
    base=read(root/'complete-r876-physical-parent.json');r75=read(old/'complete-r862-original-provider.json')
    model75=read(old/'all-original-models-and-signed-material-units.json');final105=read(root/'final.json')
    prior=read(state901/'input-identity.json')
    if rc['source']!=SOURCE or rc['identity']!=IDENTITY or prior['config']!=cfg or prior['material']!=MATERIAL or prior['stationary_world']!=CLOSURE:
        raise ValueError('different material, geometry, source or numerical schedule')
    install()
    fresh=Journal(a.state,dict(source=SOURCE,source_identity=IDENTITY,config=cfg,options=opt,
              modules=req['scope']['r913_scientific_bindings'],numpy=np.__version__),cfg['seconds'])
    cp=a.state/'continuation.json'
    st=read(cp) if cp.exists() else dict(identity=fresh.id,stage=0,current=None,q=None,history=[],accepted=0,frozen=None)
    if st['identity']!=fresh.id:raise ValueError('different paid continuation')
    why='paid_partial';error=None
    with ZipFile(old/'original.zip') as ar:
        first=Native(ar,r75,read(old/'all-original-member-inventory.json'))
        book=Book(root,first,final105,fresh,native,inventory,end148,a.parent)
        try:
            budget=book.from901('r901_rational_two_sided_static_and_protected_collar_bounds',end901['actual']['stationary_budget'])
            gate=book.original('r876_r889_predicate_for_all_design_parameters_before_full_shape_work',end901['actual']['material_eligibility'])
            if not budget['each_static_pair_and_both_orders_of_protected_to_static'] or not gate['exact_family_gate']:
                raise ValueError('missing original material and stationary qualifications')
            source=Source(book,first,model75,Original(root/'r860-compact'),final105,cfg,base['source'])
            why=run(book,source,cfg,opt,end901,st,cp)
        except ClockStop:pass
        except Exception as exc:error=repr(exc);why='scientific_error';traceback.print_exc()
        save_json(cp,st)
        end=dict(identity=fresh.id,kind=why,actual=st,error=error,exact_next=fresh.next if why=='paid_partial' else None,
            original165_source=SOURCE,original165_units=1374,original148_units=2385,original_trial_count=24,
            original_columns=[106,198,506],old165_source_reads=len(book.hits901),old148_source_reads=len(book.read148),
            older_source_reads=[len(s) for s in book.original_reads],newly_paid=fresh.new,total_saved=len(fresh.saved),
            new_exclusive_seconds=fresh.cost,archive_io=fresh.io,elapsed=time.monotonic()-fresh.start,continuous_certificate=False)
        save_json(a.state/'final.json',end);print('R913_ACTUAL_BOUNDED_DIRECTIONS',plain(end),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
