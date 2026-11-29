"""Run R876 from the full authenticated R862-105 checkpoint and its unmodified real tables."""
import argparse
import json
import os
from pathlib import Path
import time
import traceback
from zipfile import ZipFile
import numpy as np
from r851_native_paid_book import ClockStop,plain,rebuild,save_json,sha
from r858_book_and_completed_donor import Paid
from r862_actual_completed_world_donor import Original
from r862_locate_original_signed_field_and_clock_discrepancies import Native
from r876_retain_the_actual_finite_center_and_search_every_shape_stage import Source,run


class Journal(Paid):
    """Exclusive science time, recoverable bytes and replay of a saved deterministic failure."""
    def __init__(self,root,identity,budget):
        super().__init__(root,identity,budget);self.failed={}
        self.run_events=0
        if self.rows.exists():
            with self.rows.open('rb') as rows:
                for line in rows:
                    row=json.loads(line)
                    if row['event']=='failed' and row['error'].startswith(('ValueError(','ArithmeticError(','FloatingPointError(')):
                        self.failed[row['file']]=row

    def unit(self,kind,key,make):
        name=kind+'-'+sha(plain([self.id,kind,key]).encode())+'.npz'
        if name in self.failed:raise ValueError(self.failed[name]['error'])
        try:return super().unit(kind,key,make)
        except (ValueError,ArithmeticError) as error:
            if not (self.bin/name).exists():self.failed[name]=dict(kind=kind,key=key,file=name,error=repr(error))
            raise

    def calculated(self,kind,key):
        name=kind+'-'+sha(plain([self.id,kind,key]).encode())+'.npz'
        if name in self.failed:raise ValueError(self.failed[name]['error'])
        if not (self.bin/name).is_file():
            if name in self.saved:raise FileNotFoundError('missing charged unit '+name)
            return None
        return self.unit(kind,key,None)


class RetainedBook:
    """Use the original 75 identity and the preserved 94 physical identity last written in 105."""
    def __init__(self,root,first,final,fresh):
        self.parent94=root;self.first=first;self.fresh=fresh;self.id94=final['identity']
        self.ident=first.identity;self.root=fresh.root;self.original_reads=[set(),set()]
        self.bin=fresh.bin;self.index={};self.closed_domain={}
        self.original_fail={}
        with (root/'original-attribution'/'original'/'cost.jsonl').open('rb') as rows:
            for line in rows:
                z=json.loads(line)
                if z['event']=='saved':self.index[z['file']]=z
                if z['event']=='failed' and z.get('domain'):
                    self.original_fail[z['file']]=z['error'];self.closed_domain[z['file']]=z
        f=json.loads((root/'r876-original-105-domain-failures.json').read_bytes())
        self.late_fail={n:v['error'] for n,v in f.items()}
        self.hashes=json.loads((root/'r876-parent-all-member-hashes.json').read_bytes())
        # MaterialMoments probes semantic names using the original 75 identity.
        # Keep this view across both retained writers and the new writer while
        # leaving the files and costs at their actual native names.
        with (root/'cost.jsonl').open('rb') as rows:
            for line in rows:
                row=json.loads(line)
                if row['event']=='saved':
                    self.index.setdefault(first.name(row['kind'],row['key']),row)
        for row in f.values():
            self.closed_domain.setdefault(first.name(row['kind'],row['key']),row)
        for row in fresh.saved.values():
            self.index.setdefault(first.name(row['kind'],row['key']),row)
        for row in fresh.failed.values():
            self.closed_domain.setdefault(first.name(row['kind'],row['key']),row)
        for path in fresh.bin.glob('*.npz'):
            if path.name in fresh.saved:
                continue
            with np.load(path,allow_pickle=False) as z:
                doc=json.loads(z['meta'].tobytes())
            name=doc['kind']+'-'+sha(plain([fresh.id,doc['kind'],doc['key']]).encode())+'.npz'
            if doc['id']!=fresh.id or path.name!=name:
                raise ValueError('a renamed R876 unit has the wrong identity')
            self.index.setdefault(first.name(doc['kind'],doc['key']),dict(kind=doc['kind'],key=doc['key'],
                file=name,run=doc['run'],seconds=doc['seconds'],bytes=path.stat().st_size))


    def lookup(self,kind,key):
        name=self.first.name(kind,key)
        if name in self.original_fail:raise ValueError(self.original_fail[name])
        if self.first.prefix+'units/'+name in self.first.inventory:
            self.original_reads[0].add(name);return self.first.file(name)
        name=kind+'-'+sha(plain([self.id94,kind,key]).encode())+'.npz'
        if name in self.late_fail:raise ValueError(self.late_fail[name])
        path='units/'+name
        if path not in self.hashes:return None
        self.original_reads[1].add(name)
        import hashlib
        p=self.parent94/path
        with p.open('rb') as stream:
            if hashlib.file_digest(stream,'sha256').hexdigest()!=self.hashes[path]['sha256']:
                raise ValueError('changed original paid operand '+name)
        with np.load(p,allow_pickle=False) as z:
            doc=json.loads(z['meta'].tobytes())
            if (doc['id'],doc['kind'],plain(doc['key']))!=(self.id94,kind,plain(key)):
                raise ValueError('different retained operand identity')
            return rebuild(doc['data'],z)

    def unit(self,kind,key,make):
        if not kind.startswith('r876_'):
            found=self.lookup(kind,key)
            if found is not None:return found
        name=kind+'-'+sha(plain([self.fresh.id,kind,key]).encode())+'.npz'
        alias=self.first.name(kind,key)
        try:
            return self.fresh.unit(kind,key,make)
        finally:
            if name in self.fresh.saved:self.index.setdefault(alias,self.fresh.saved[name])
            if name in self.fresh.failed:self.closed_domain.setdefault(alias,self.fresh.failed[name])

    def calculated(self,kind,key):
        if not kind.startswith('r876_'):
            found=self.lookup(kind,key)
            if found is not None:return found
        name=kind+'-'+sha(plain([self.fresh.id,kind,key]).encode())+'.npz'
        if name in self.fresh.failed:raise ValueError(self.fresh.failed[name]['error'])
        if name in self.fresh.saved or (self.fresh.bin/name).is_file():return self.unit(kind,key,None)
        return None


def main():
    p=argparse.ArgumentParser()
    for name in ('request-path','config','parent','state'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args()
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise SystemExit('public scientific allocation required')
    req=json.loads(a.request_path.read_bytes())
    for path,digest in req['source_sha256'].items():
        if sha(Path(path).read_bytes())!=digest:raise ValueError('different bound source '+path)
    root=a.parent;old=root/'original-attribution'/'original'
    receipt=json.loads((root/'complete-r876-physical-parent.json').read_bytes())
    r75=json.loads((old/'complete-r862-original-provider.json').read_bytes())
    inv=json.loads((old/'all-original-member-inventory.json').read_bytes())
    models=json.loads((old/'all-original-models-and-signed-material-units.json').read_bytes())
    final=json.loads((root/'final.json').read_bytes())
    cfg=json.loads(a.config.read_bytes())
    if not (receipt['source']==req['scope']['actual_r862_105'] and receipt['original_physical_native']>0 and receipt['identity']==final['identity']
            and receipt['original_75']==r75 and final['old_R862']['paid_units']==3884):
        raise ValueError('different original shape family or charge identity')
    old_id=json.loads((root/'input-identity.json').read_bytes())
    if cfg!=old_id['config']:raise ValueError('differing full physical schedule or tolerances')
    definition=dict(source=req['scope']['scientific_bindings'],parents=[r75['identity'],receipt['source'],receipt['identity']],
                    founder=r75['model_index'],config=cfg,numpy=np.__version__)
    fresh=Journal(a.state,definition,cfg['seconds'])
    cp=a.state/'continuation.json'
    state=json.loads(cp.read_bytes()) if cp.is_file() else dict(identity=fresh.id,current=None,q=None,stage=0,
        history=[],frozen=final['actual']['frozen'],accepted=0)
    if state['identity']!=fresh.id:raise ValueError('inconsistent exact new scientific state')
    reason='paid_partial';error=None
    with ZipFile(old/'original.zip') as z:
        n=Native(z,r75,inv);book=RetainedBook(root,n,final,fresh)
        try:
            source=Source(book,n,models,Original(root/'r860-compact'),final,cfg,receipt['source'])
            reason=run(book,source,cfg,state,cp)
        except ClockStop:pass
        except Exception as exc:
            reason='scientific_error';error=repr(exc);traceback.print_exc()
        result=dict(kind=reason,identity=fresh.id,error=error,actual=state,next=fresh.next if reason=='paid_partial' else None,
                    old_paid=r75['paid_total'],old_columns=[len(m['columns']) for m in models],old_spectra=3,
                    original_84=receipt['original_84'],original_94_failure=receipt['original_failed_94'],
                    original_100_failure=receipt['original_failed_100'],original_105=dict(source=receipt['source'],
                        actual_native=receipt['original_physical_native'],actual_cost=receipt['original_physical_cost'],
                        accepted=receipt['accepted'],original_frontier=receipt['actual_next']),
                    original_R860=r75['original_R860'],original_R855=r75['original_R855_cost'],
                    original_parent_values_read=[len(s) for s in book.original_reads],whole_donor_verification=receipt['whole'],
                    new_native_units=len(fresh.saved),current_allocation_exclusive_science=fresh.cost,
                    current_allocation_archive_io=fresh.io,elapsed=time.monotonic()-fresh.start,continuous_shell_certified=False)
        save_json(a.state/'final.json',result);print('R876_SMOOTH_GLOBAL_MATERIAL_AND_TRUE_PHYSICAL_STEPS',plain(result),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
