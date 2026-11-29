"""Authenticate the entire natural R893 result and its embedded original R884 archive."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
from completed_artifact_prefetch_20261128 import REPO,receive,require
from r851_native_paid_book import aid,plain,sha,save_json
from r861_r864_complete_native_geometry_checkpoint import npz_header,pin
from r893_exact_active_operands_on_the_new_closed_shell import ACTIVE
import r893_receive_full_r884_native_and_all_retained_active_operands as prior


def verify(bookdir,files,identity,source):
    ledger=bookdir/'cost.jsonl';paid={};events=Counter();elapsed=0.;pending=[];failed=[]
    if ledger.exists():
        with ledger.open('rb') as f:
            for line in f:
                row=json.loads(line);kind,key=row['kind'],row['key'];ev=row['event'];events[ev]+=1
                name=kind+'-'+sha(plain([identity,kind,key]).encode())+'.npz'
                require(name==row['file'] and row['run'].split('-')[0]==str(source['run_id']),
                        'incorrect R893 token or allocation')
                if ev=='start':pending.append(name);continue
                require(ev in ('saved','failed') and pending and pending.pop()==name,'incorrect fee nesting')
                elapsed+=row['seconds']
                if ev=='failed':failed.append(row);continue
                item=files['units/'+name]
                require(name not in paid and item['bytes']==row['bytes'],'different original array allocation')
                header=npz_header((bookdir/'units'/name).read_bytes())
                require([header['id'],header['kind'],plain(header['key']),header['seconds'],header['run']]==
                        [identity,kind,plain(key),row['seconds'],row['run']],'different original array contents')
                paid[name]=dict(**item,kind=kind)
    require(set(paid)=={n[6:] for n in files if n.startswith('units/') and n.endswith('.npz')},
            'scientific file population and fee ledger differ')
    return paid,dict(events),elapsed,pending,failed


def restore(a):
    req=json.loads(a.request.read_bytes());p=json.loads(a.provider.read_bytes());source=p['original']
    require(len(req['source_sha256'])==144 and pin(a.request.read_bytes())==p['request_pin'],
            'actual R893 original request differs')
    target=a.out/'previous-natural'/str(source['run_id']);target.mkdir(parents=True,exist_ok=False)
    original=target/'complete-R893-original.zip'
    receipt=receive(source,original);save_json(target/'whole-transfer.json',receipt)
    stage=Path('r895-parent-r893.receiving');stage.mkdir(exist_ok=False)
    files,directory=prior.extract(original,stage)
    save_json(target/'original-member-sha256.json',files);save_json(target/'original-directory.json',directory)
    config=json.loads((stage/'input-identity.json').read_bytes());identity=sha(plain(config).encode())
    statefile=stage/'checkpoint.json';state=json.loads(statefile.read_bytes()) if statefile.exists() else None
    endpoint=(stage/'final.json').read_bytes();native=json.loads(endpoint)
    require(pin(endpoint)==p['native_final'] and pin(a.endpoint.read_bytes())==p['printed'] and
            endpoint.removesuffix(b'\n')==a.endpoint.read_bytes().removesuffix(b'\n') and
            native['identity']==identity==p['identity'] and config['source']==req['scope']['scientific_bindings'],
            'different original endpoint, scientific identity or native source')
    if state:
        require(state['identity']==identity,'different stored R893 continuation')
        if state.get('q') is not None:
            q=np.asarray(state['q'],dtype='<f8')
            require(q.shape==(346,) and aid(q)==state['q_id'],'different R893 shape state')
    paid,events,elapsed,pending,failed=verify(stage,files,identity,source)
    require(len(paid)==p['paid'] and elapsed==p['exclusive_seconds'] and pending==p['open_eof'] and
            native.get('new_units')==len(paid) and native.get('new_exclusive_seconds')==elapsed and
            plain(native.get('exact_next'))==plain(p['exact_next']),'different paid units, actual costs or frontier')
    previous=req['scope']['actual_r884'];old=stage/'previous-natural'/str(previous['run_id'])
    embedded=old/'complete-original.zip';prefix=embedded.relative_to(stage).as_posix()
    require(files[prefix]=={'bytes':previous['artifact_bytes'],'sha256':previous['artifact_sha256']} and
            config['R884_whole']==previous,'different nested R884 archive')
    oldcert=json.loads((old/'verified-input-884.json').read_bytes())
    require(oldcert['official_whole']==previous and oldcert['identity']==config['R884'] and
            oldcert['saved']==10769 and oldcert['original_879_native']==114329 and oldcert['original_877_native']==1826,
            'different nested scientific inventories')
    out=dict(source=source,identity=identity,r884_source=previous,r884_identity=config['R884'],
             active={n:s for n,s in paid.items() if s['kind'] in ACTIVE},all_units=len(paid),events=events,
             exclusive_seconds=elapsed,failed=failed,open_at_eof=pending,next=native.get('exact_next'),
             state=state,source_request=pin(a.request.read_bytes()),full_original=pin(endpoint),old_evaluations=0)
    save_json(stage/'complete-R893-receipt.json',out);save_json(target/'complete-R893-receipt.json',out)
    for n in ('cost.jsonl','input-identity.json','partial-readout.json','final.json','checkpoint.json'):
        if (stage/n).is_file():os.link(stage/n,target/n)
    stage.rename('r895-parent-r893')
    # Restore the historic source with its own original validated decoder. Supply only the byte-identical
    # embedded R884 envelope and its literal transfer receipt in place of a second network reception.
    old=Path('r895-parent-r893')/'previous-natural'/str(previous['run_id'])
    def original_archive(spec,path):
        require(spec==previous and not path.exists(),'wrong archive requested by original R893 decoder')
        os.link(old/'complete-original.zip',path)
        return json.loads((old/'whole-transfer.json').read_bytes())
    work=Path('r895-original-administrative')
    sub=SimpleNamespace(provider=Path(req['scope']['original_R884_provider']),request=Path(req['scope']['original_R884_request']),
                        endpoint=Path(req['scope']['original_R884_final']),out=work)
    with patch.object(prior,'receive',original_archive):prior.main(sub)
    if (Path('r893-parent-r884')/'verified-input-884.json').read_bytes()!=(old/'verified-input-884.json').read_bytes():
        raise ValueError('reopened R884 source does not reproduce its original inventory')


if __name__=='__main__':
    import sys
    sys.set_int_max_str_digits(1000000)
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'original public allocation required')
    p=argparse.ArgumentParser()
    for n in ('request','provider','endpoint','out'):p.add_argument('--'+n,required=True,type=Path)
    restore(p.parse_args())
