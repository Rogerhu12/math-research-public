"""R873 actual registered distances for both retained R865 endpoint mesh pairs."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time

import numpy as np
from fractions import Fraction

from r851_native_paid_book import Book,ClockStop,plain,rebuild,save_json,sha
from r873_bidirectional_whole_configuration_search import advance_one,prepare_search
from r873_receive_completed_whole_mesh_pairs import KIND


def read_pair(parent,identity,row):
    if Path(row['file']).name!=row['file']:raise ValueError('invalid selected filename')
    native=parent/'units'/row['file']
    with native.open('rb') as f:
        if native.stat().st_size!=row['size'] or hashlib.file_digest(f,'sha256').hexdigest()!=row['sha256']:
            raise ValueError('changed complete source arrays')
        f.seek(0)
        with np.load(f,allow_pickle=False) as record:
            meta=json.loads(record['meta'].tobytes())
            if meta['id']!=identity or meta['kind']!=KIND or plain(meta['key'])!=plain(row['key']):
                raise ValueError('different native complete mesh pair')
            pair=rebuild(meta['data'],record)
    if not isinstance(pair,tuple) or len(pair)!=2:raise ValueError('the two original spatial images are required')
    return pair


def main():
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise SystemExit('public registered allocation required')
    parser=argparse.ArgumentParser()
    for name in ('request','parent','config','state'):
        parser.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args()
    request=json.loads(args.request.read_bytes());cfg=json.loads(args.config.read_bytes())
    for name,pin in request['source_sha256'].items():
        if sha(Path(name).read_bytes())!=pin:raise ValueError('different scientific source '+name)
    receipt=json.loads((args.parent/'selected-meshes.json').read_bytes())
    pin=request['scope']['completed_R865']
    if receipt['original']!=pin['original'] or receipt['input_identity']!=pin['input_identity'] or (
            receipt['printed_final_sha256']!=pin['printed_final_sha256'] or receipt['unit_count']!=542 or
            receipt['complete_original_transport']['full_zip_sha256']!=pin['original']['artifact_sha256']):
        raise ValueError('another retained R865 allocation')
    for n,k in [('cost.jsonl','ledger_sha256'),('input-identity.json','input_identity_file_sha256'),
                ('final.json','native_final_sha256')]:
        if sha((args.parent/n).read_bytes())!=receipt[k]:raise ValueError('changed R865 original document')
    prior=json.loads((args.parent/'final.json').read_bytes())
    context=dict(model='R873 simultaneous Euclidean alignment of complete two-sided anchor configurations',
                 sources=request['scope']['scientific_bindings'],controls=cfg,
                 provider=pin,retained_units=receipt['members'],original_q=receipt['source_q'],
                 journal=receipt['ledger_sha256'],numpy=np.__version__)
    book=Book(args.state,context,cfg['seconds'])
    cp=book.root/'continuation.json'
    state=json.loads(cp.read_bytes()) if cp.is_file() else dict(identity=book.ident,certificates={})
    if state['identity']!=book.ident:raise ValueError('different alignment calculation')
    error=None;reason='completed_all_thresholds'
    try:
        jobs=[(i,test) for test in cfg['tests'] for i in range(len(receipt['members']))]
        if not jobs:raise ValueError('no actual mesh or tests')
        pairs={};searches={}
        while not all(state['certificates'].get(str(i),{}).get(plain(test),{}).get('finished') for i,test in jobs):
            cursor=state.get('cursor',0)
            i,case=jobs[cursor]
            name=str(i);key=plain(case)
            seen=state['certificates'].setdefault(name,{})
            if not seen.get(key,{}).get('finished'):
                if i not in pairs:
                    pairs[i]=read_pair(args.parent,receipt['input_identity'],receipt['members'][i])
                if cursor not in searches:
                    a,b=case['threshold']
                    searches[cursor]=prepare_search(book,receipt['input_identity'],receipt['members'][i]['key'],
                             pairs[i],Fraction(a,b),case['subdivision'],case['block_size'],case.get('extra_faces',[[],[]]))
                seen[key]=advance_one(book,searches[cursor],seen.get(key))
            state['cursor']=(cursor+1)%len(jobs)
            save_json(cp,state)
    except ClockStop:reason='exact_next_unpaid'
    except Exception as exc:
        import traceback
        traceback.print_exc();reason='evaluation_error';error=repr(exc)
    save_json(cp,state)
    final=dict(model=context['model'],identity=book.ident,reason=reason,error=error,pending=book.next,
               certificates=state['certificates'],observed_mesh_pairs=len(receipt['members']),
               native_parent_identity=prior['identity'],native_parent_pending=prior['pending'],
               native_parent_reason=prior['reason'],native_parent_fee=receipt['original_source_costs'],
               native_parent_complete_ledger_sha256=receipt['ledger_sha256'],native_parent_paid=receipt['unit_count'],
               scientific_units=len(book.index),scientific_seconds=book.sci,archive_seconds=book.io,
               wall=time.monotonic()-book.start,continuous_hausdorff_certified=False,whole_shell_isometry_certified=False)
    save_json(book.root/'final.json',final)
    print('R873_COMPLETE_ANCHOR_IMAGES',plain(final),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
