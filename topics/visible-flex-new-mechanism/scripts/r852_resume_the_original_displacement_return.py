"""Run the original R852 scientific input with the saved ring result unpacked on its first evaluation."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path

import numpy as np
import r852_actual_holonomy_closed_material_annulus_solver as original
import r852_transverse_phase_return_and_one_material_surface as rings
from r852_native_first221_failed_material_checkpoint import IDENT,NEXT,RUN,plain,require


def file_sha(path):
    with path.open('rb') as source:
        h=sha256()
        for block in iter(lambda:source.read(1<<20),b''):h.update(block)
    return h.hexdigest()


def prefix(path,size):
    remaining=size;h=sha256()
    with path.open('rb') as stream:
        while remaining:
            part=stream.read(min(1<<20,remaining))
            require(part,'missing original paid journal prefix')
            h.update(part);remaining-=len(part)
    return h.hexdigest()


def main():
    a=argparse.ArgumentParser(add_help=False);a.add_argument('--state',default='r852-paid-state')
    opts,_=a.parse_known_args()
    state=Path(opts.state);old=state/'previous-natural'/RUN
    provider=json.loads((old/'complete-original-provider.json').read_bytes())
    data=provider['native_documents']['cost.jsonl'];ledger=state/'cost.jsonl'
    require(provider['input_identity']==IDENT and provider['events']==dict(start=1671,saved=1670,failed=1) and
            len(provider['saved_material_rings'])==73 and len(os.environ.get('GITHUB_RUN_ID','')) and
            os.environ.get('GITHUB_ACTIONS')=='true' and plain(provider['next_unpaid'])==plain(NEXT) and
            ledger.stat().st_size==data['bytes'] and prefix(ledger,data['bytes'])==data['sha256'],
            'different original failed checkpoint or prior costs')
    for name,z in provider['native_documents'].items():
        require(file_sha(state/name)==z['sha256']==file_sha(old/name),'different actual original R852 document')
    require(file_sha(Path(rings.__file__))=='9d4f7aa66683161df8d0b8fc2924c7808eef427278a8ffff1355891fbac948df' and
            file_sha(Path(original.__file__))=='a5844e91af4b5ff3104cb10e16ff987e8ca9e461fe21887799b1c0c0371b232a',
            'different original paid science interpreter')
    actual=rings.Rings.values
    def corrected(self,ph,d,ref,q,ir,cols):
        value=actual(self,ph,d,ref,q,ir,cols)
        if isinstance(value,dict):
            require(set(value)=={'displacement','arc_phase','world_angle'} and
                    isinstance(value['displacement'],np.ndarray),'different new physical ring record')
            return value['displacement']
        return value
    rings.Rings.values=corrected
    stamp=state/'execution-repair';stamp.mkdir(exist_ok=True)
    tag=os.environ['GITHUB_RUN_ID']+'-'+os.environ.get('GITHUB_RUN_ATTEMPT','1')
    seen=[]
    prev=original.store.Paid.append
    def checked(self,filename,event):
        if not seen and filename=='cost.jsonl' and event.get('event')=='start':
            expected={k:v for k,v in NEXT.items() if k!='run'}
            require(self.identity==IDENT and plain({k:event[k] for k in expected})==plain(expected),
                    'first unpaid material operation differs from the exact recorded parent frontier')
            info=dict(old_operation=NEXT,current_operation=event,preexisting_scientific_identity=IDENT,
                      old_cost=data,source_first_evaluation_return='existing native ring displacement array')
            (stamp/(tag+'-first-unpaid.json')).write_text(plain(info)+'\n')
            seen.append({k:v for k,v in event.items() if k!='event'})
        return prev(self,filename,event)
    original.store.Paid.append=checked
    try:
        return original.main()
    finally:
        require(prefix(ledger,data['bytes'])==data['sha256'],'original scientific charge prefix changed')
        (stamp/(tag+'-cost-prefix.json')).write_text(plain(dict(original_prefix=data,
                    prior_terminal_sha=provider['native_documents']['terminal.json']['sha256'],
                    resumed_first_unpaid=seen[0] if seen else None,old_ring_objects=73,
                    original_native_saved=1670,original_failure_retained=True))+'\n')

if __name__=='__main__':main()
