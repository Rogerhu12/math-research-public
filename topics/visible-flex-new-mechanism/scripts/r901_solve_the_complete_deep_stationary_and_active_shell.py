"""Solve the changed R901 physical closure on the actual R889 active material."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time
import traceback
from zipfile import ZipFile
import numpy as np

from r851_native_paid_book import ClockStop, aid, plain, rebuild, save_json, sha
from r862_actual_completed_world_donor import Original
from r862_locate_original_signed_field_and_clock_discrepancies import Native, OBS
from r876_actual_anchored_world_from_completed_finite_secants import Journal, RetainedBook
from r876_resume_the_unfinished_protected_material_column import install
from r889_protected_material_and_full_closed_physical_reads import Source
from r889_protected_radius_and_full_material_design import MATERIAL
from r898_receive_the_whole_completed_protected_shell import SOURCE,IDENTITY,native_name,read
from r901_deeper_stationary_closure_and_actual_world_mesh import CLOSURE
from r901_exact_stationary_and_protected_collar_budgets import proof
from r901_full_shape_levels_on_the_changed_static_world import run


class CompleteBook(RetainedBook):
    def __init__(self,root,first,final,fresh,completed,inventory,finished):
        super().__init__(root,first,final,fresh)
        self.completed=completed;self.inventory=inventory;self.read148=set();self.old_files={}
        self.original_models={}
        for h in finished['actual']['history']:
            row,=h['records'];grids,it,q,active,trust=row['full_trial_key']
            self.original_models[plain([grids,q,active])]=row
        with (completed/'cost.jsonl').open('rb') as inp:
            for line in inp:
                row=json.loads(line)
                if row['event']=='saved':
                    self.old_files[row['file']]=row
                    self.index.setdefault(first.name(row['kind'],row['key']),row)
        if len(self.old_files)!=2385:raise ValueError('incomplete original paid map')

    def original(self,kind,key):
        name=native_name(IDENTITY,kind,key)
        if name not in self.old_files:raise FileNotFoundError('missing actual R876-148 operand '+name)
        p=self.completed/'units'/name
        with p.open('rb') as stream:
            if hashlib.file_digest(stream,'sha256').hexdigest()!=self.inventory['units/'+name]['sha256']:
                raise ValueError('changed original R876-148 operand '+name)
        with np.load(p,allow_pickle=False) as source:
            data=json.loads(source['meta'].tobytes())
            if data['id']!=IDENTITY or data['kind']!=kind or plain(data['key'])!=plain(key):
                raise ValueError('different original R876-148 physical identity')
            self.read148.add(name)
            return rebuild(data['data'],source)

    def unit(self,kind,key,make):
        if native_name(IDENTITY,kind,key) in self.old_files:return self.original(kind,key)
        return super().unit(kind,key,make)

    def calculated(self,kind,key):
        if native_name(IDENTITY,kind,key) in self.old_files:return self.original(kind,key)
        return super().calculated(kind,key)


def main():
    p=argparse.ArgumentParser()
    for name in ('request-path','config','parent','state'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args()
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise SystemExit('official R901 scientific allocation required')
    req=read(a.request_path);cfg=read(a.config)
    for path,digest in req['source_sha256'].items():
        if sha(Path(path).read_bytes())!=digest:raise ValueError('different bound input '+path)
    receipt=read(a.parent/'receipt.json');inventory=read(a.parent/'all-original-member-hashes.json')
    result148=read(a.parent/'native/final.json')
    if receipt['source']!=SOURCE or receipt['identity']!=IDENTITY or result148['new_material']!=MATERIAL:
        raise ValueError('different complete finished R876-148')
    completed=a.parent/'native';root=completed/'original-parent';old=root/'original-attribution'/'original'
    base=read(root/'complete-r876-physical-parent.json');r75=read(old/'complete-r862-original-provider.json')
    model75=read(old/'all-original-models-and-signed-material-units.json')
    final105=read(root/'final.json')
    if cfg!=read(completed/'input-identity.json')['config'] or cfg!=read(root/'input-identity.json')['config']:
        raise ValueError('changed original full configuration')
    install()
    definition=dict(original148=SOURCE,original_native=receipt['terminal'],original_identity=IDENTITY,
                    material=MATERIAL,stationary_world=CLOSURE,config=cfg,normalized_rows='all six observed-metric minor ratios v1',
                    sources=req['scope']['r901_scientific_bindings'],numpy=np.__version__)
    fresh=Journal(a.state,definition,cfg['seconds']);cp=a.state/'continuation.json'
    state=read(cp) if cp.exists() else dict(identity=fresh.id,stage=0,current=None,q=None,history=[],frozen=None,accepted=0)
    if state['identity']!=fresh.id:raise ValueError('different R901 continuation')
    error=None;reason='paid_partial'
    with ZipFile(old/'original.zip') as archive:
        first=Native(archive,r75,read(old/'all-original-member-inventory.json'))
        book=CompleteBook(root,first,final105,fresh,completed,inventory,result148)
        try:
            key=result148['actual']['material_eligibility']
            gate=book.original('r876_r889_predicate_for_all_design_parameters_before_full_shape_work',key)
            if not gate['exact_family_gate']:raise ArithmeticError('original R889 all-design entrance failed')
            state['material_eligibility']=key
            budget_key=[CLOSURE,MATERIAL]
            certificate=book.unit('r901_rational_two_sided_static_and_protected_collar_bounds',budget_key,proof)
            if certificate['stationary_identity']!=CLOSURE or not certificate['each_static_pair_and_both_orders_of_protected_to_static']:
                raise ArithmeticError('new stationary shell certificate failed')
            state['stationary_budget']=budget_key
            source=Source(book,first,model75,Original(root/'r860-compact'),final105,cfg,base['source'])
            reason=run(book,source,cfg,state,cp)
        except ClockStop:pass
        except Exception as exc:
            error=repr(exc);reason='scientific_error';traceback.print_exc()
        save_json(cp,state)
        out=dict(kind=reason,error=error,next=fresh.next if reason=='paid_partial' else None,identity=fresh.id,
                actual=state,stationary_world=CLOSURE,complete_parent=SOURCE,cumulative_original148=2385,original135=17,
                additional_original148=2368,original_finite_columns=[106,198,506],original_trial_count=36,
                original_native_reads=len(book.read148),original_ancestral_reads=[len(s) for s in book.original_reads],
                new_successes=fresh.new,total_saved=len(fresh.saved),new_exclusive_science=fresh.cost,archive_io=fresh.io,
                elapsed=time.monotonic()-fresh.start,continuous_shell_certified=False)
        save_json(a.state/'final.json',out)
        print('R901_ACTUAL_DEEP_MARKED_SHELL_AND_ALL_COMPLETE_MATERIAL_TRIALS',plain(out),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
