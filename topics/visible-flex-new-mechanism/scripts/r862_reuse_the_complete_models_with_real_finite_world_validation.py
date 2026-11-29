"""Use R862's actual parent arrays at their original keys and verify genuine finite secants before trials."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import time
import traceback
from types import FunctionType
from zipfile import ZipFile
import numpy as np
from r851_native_paid_book import ClockStop, plain, save_json, sha
from r862_actual_completed_world_donor import Original
from r862_actual_same_material_two_axis_and_full_world_solver import Journal, run as original_schedule
from r862_locate_original_signed_field_and_clock_discrepancies import Native
from r862_verify_two_finite_world_secants_and_use_the_actual_spectrum import iterate


class Combined:
    def __init__(self,parent,child,models,old_fails):
        self.parent=parent;self.child=child;self.ident=parent.identity
        self.models={plain(z['key']):z for z in models}
        self.old_fails=old_fails;self.old_objects=set()

    @property
    def root(self):return self.child.root

    def located(self,kind,key):
        name=self.parent.name(kind,key)
        if name in self.old_fails:raise ValueError(self.old_fails[name]['error'])
        if self.parent.prefix+'units/'+name not in self.parent.inventory:return None
        self.old_objects.add(name)
        return self.parent.file(name)

    def unit(self,kind,key,make):
        if kind=='r862_genuine_finite_whole_input_iteration_and_all_trials':
            return self.child.unit('r862_verified_finite_secants_and_full_physical_iteration',key,make)
        source=self.located(kind,key)
        if source is not None:return source
        return self.child.unit(kind,key,make)

    def calculated(self,kind,key):
        source=self.located(kind,key)
        if source is not None:return source
        return self.child.calculated(kind,key)


def install_native_donor(parent,child):
    """Extract only the retained R860 compact and the original terminal curvature frontier."""
    root=child.root/'r860-compact';root.mkdir(exist_ok=True)
    pre=parent.prefix+'original-r860-compact/'
    for name,pin in parent.inventory.items():
        if name.startswith(pre):target=root/name[len(pre):]
        elif name==parent.prefix+'raw-source-central-cover.json':
            target=child.root/'raw-source-central-cover.json'
            if target.exists():continue
        else:continue
        if target.exists():
            with target.open('rb') as inp:
                if target.stat().st_size!=pin['bytes'] or hashlib.file_digest(inp,'sha256').hexdigest()!=pin['sha256']:
                    raise ValueError('changed extracted original '+str(target))
            continue
        target.parent.mkdir(exist_ok=True,parents=True);temp=target.with_suffix('.part')
        with parent.z.open(name) as inp,temp.open('wb') as out:shutil.copyfileobj(inp,out,length=2**20)
        with temp.open('rb') as inp:
            if temp.stat().st_size!=pin['bytes'] or hashlib.file_digest(inp,'sha256').hexdigest()!=pin['sha256']:
                raise ValueError('changed receiver member '+name)
        temp.replace(target)
    return Original(root)


def main():
    p=argparse.ArgumentParser()
    for k in ('request-path','config','parent','state'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args()
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise SystemExit('public allocation required')
    req=json.loads(a.request_path.read_bytes());cfg=json.loads(a.config.read_bytes())
    for name,h in req['source_sha256'].items():
        if sha(Path(name).read_bytes())!=h:raise ValueError('changed bound file '+name)
    def read(n):return json.loads((a.parent/n).read_bytes())
    provider=read('complete-r862-original-provider.json')
    inv=read('all-original-member-inventory.json');models=read('all-original-models-and-signed-material-units.json')
    if provider['paid_total']!=3884 or [len(m['columns']) for m in models]!=[106,198,506]:
        raise ValueError('different completed original R862 model')
    old_fails={}
    with (a.parent/'cost.jsonl').open('rb') as rows:
        for raw in rows:
            row=json.loads(raw)
            if row['event']=='failed' and row.get('domain'):old_fails[row['file']]=row
    identity=dict(science=req['scope']['scientific_bindings'],parent=provider['identity'],zip=provider['source']['artifact_sha256'],
                  model_index=provider['model_index'],config=cfg,numpy=np.__version__)
    child=Journal(a.state,identity,cfg['seconds']);cp=child.root/'continuation.json'
    state=json.loads(cp.read_bytes()) if cp.is_file() else dict(identity=child.ident,stage=0,accepted=0,
                        current=None,q=None,frozen=None,history=[])
    if state['identity']!=child.ident:raise ValueError('different scientific follow-up')
    with ZipFile(a.parent/'original.zip') as z:
        native=Native(z,provider,inv)
        if json.loads(z.read(native.prefix+'input-identity.json'))['config']!=cfg:
            raise ValueError('changed donor configuration')
        book=Combined(native,child,models,old_fails)
        reason='paid_partial';error=None
        try:
            original=install_native_donor(native,child)
            # The installed driver's complete stage, transfer and qualification logic is unchanged.
            # Bind only its explicit iteration call to the independent finite-secants consumer.
            names=dict(original_schedule.__globals__,iterate=iterate)
            run=FunctionType(original_schedule.__code__,names,original_schedule.__name__)
            reason=run(book,original,cfg,state,cp)
        except ClockStop:pass
        except Exception as e:
            reason='scientific_error';error=repr(e);traceback.print_exc()
        output=dict(kind=reason,identity=child.ident,error=error,actual=state,
            old_R862=dict(identity=native.identity,paid_units=3884,columns=[106,198,506],spectra=3,
                        trial_count=0,accepted=0,next=None,scientific_seconds=provider['original_science'],
                        whole_original_zip=provider['source'],retained_cost=provider['cost']),
            old_R860=provider['original_R860'],old_R855=dict(units=provider['original_R855_units'],fee=provider['original_R855_cost']),
            old_units_read=len(book.old_objects),old_native_bytes_read=native.byte_reads,all_new_units=len(child.index),
            failed_domains=len(child.closed_domain),new_science=child.sci,new_archive_io=child.io,
            elapsed=time.monotonic()-child.start,next=child.next if reason=='paid_partial' else None,
            continuous_closed_shell_certified=False)
    save_json(child.root/'final.json',output)
    print('R862_REAL_FINITE_SECANTS_AND_COMPLETE_WORLD_FINAL',plain(output),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
