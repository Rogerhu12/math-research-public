"""Receive every original R880 cost and object before the R889/R876 allocation."""
import argparse
from collections import Counter
from io import BytesIO
import json
import os
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from completed_artifact_prefetch_20261128 import REPO,receive,require
from r851_native_paid_book import plain,sha,save_json
from r862_receive_all_3884_native_and_three_differentials import safe,pin


def main():
    cli=argparse.ArgumentParser()
    for n in ('provider','original-request','out'):
        cli.add_argument('--'+n,type=Path,required=True)
    a=cli.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'public original-byte allocation required')
    spec=json.loads(a.provider.read_bytes())
    reqraw=a.original_request.read_bytes();req=json.loads(reqraw)
    require(pin(reqraw)==spec['actual_request880'] and len(req['source_sha256'])==84,'different actual R880 request')
    source=spec['original880'];run=str(source['run_id'])+'-1';folder=a.out
    require(not folder.exists(),'occupied completed budget folder');folder.mkdir(parents=True)
    arc=folder/'complete-original880.zip';whole=receive(source,arc)
    with ZipFile(arc) as z:
        entries=z.infolist();names=[safe(e) for e in entries];ns=set(names)
        require(len(ns)==len(names),'ambiguous R880 archive')
        roots=[n[:-len('input-identity.json')] for n in ns if n.endswith('input-identity.json')]
        roots=[s for s in roots if all(s+k in ns for k in (
                'cost.jsonl','final.json','verified-originals/receipt.json','upload-bootstrap.json'))]
        require(len(roots)==1,'ambiguous R880 root');base=roots[0]
        files={}
        for info in entries:
            if not info.is_dir():
                require(info.filename.startswith(base),'unexpected sibling in R880 archive')
                data=z.read(info);files[info.filename[len(base):]]=pin(data)
        identity=json.loads(z.read(base+'input-identity.json'))
        fp=sha(plain(identity).encode());donraw=z.read(base+'verified-originals/receipt.json')
        donor=json.loads(donraw);finalraw=z.read(base+'final.json');final=json.loads(finalraw)
        require(finalraw.endswith(b'\n') and pin(finalraw[:-1])==spec['printed880']
                and fp==final['identity'] and final['kind']=='completed' and
                final['next'] is None and final['error'] is None and final['source_transport_sha256']==sha(donraw)
                and identity['science']==req['scope']['scientific_bindings']
                and identity['original']==req['scope']['source'] and identity['original_final_files']==donor['members'],
                'different original material budget')
        counts=Counter();starts=Counter();stops=Counter();saved={}
        with z.open(base+'cost.jsonl') as ledger:
            for line in ledger:
                row=json.loads(line);ev=row['event'];n=row['file']
                name=row['kind']+'-'+sha(plain([fp,row['kind'],row['key']]).encode())+'.npz'
                require(row['run']==run and name==n and ev in ('start','saved','failed'),'changed R880 expense')
                counts[ev]+=1
                if ev=='start':starts[n]+=1;continue
                stops[n]+=1
                if ev=='failed':continue
                raw=z.read(base+'units/'+n)
                require(n not in saved and files['units/'+n]==pin(raw) and len(raw)==row['bytes'],'different original array')
                with np.load(BytesIO(raw),allow_pickle=False) as obj:
                    meta=json.loads(obj['meta'].tobytes())
                    require(meta['id']==fp and meta['run']==run and meta['kind']==row['kind']
                            and plain(meta['key'])==plain(row['key']) and meta['seconds']==row['seconds'],
                            'changed original R880 charged header')
                saved[n]=row['seconds']
        require(all(starts[k]==n for k,n in stops.items()) and starts==stops and
                len(saved)==final['new_paid']==578 and set(saved)=={n[6:] for n in files if n.startswith('units/')}
                and counts['failed']==0,'incomplete first R880 budget expense')
    (folder/'final.json').write_bytes(finalraw)
    save_json(folder/'all-member-hashes.json',files)
    receipt=dict(source=source,whole=whole,identity=fp,counted_events=dict(counts),cost=files['cost.jsonl'],
                 official_final=files['final.json'],all_members=len(files),original_scientific_seconds=final['new_scientific_seconds'],
                 previous_geometric_donor=pin(donraw),original_R862_columns=final['actual']['original_R862_columns'],
                 original_R862_units=final['actual']['original_R862_units'],scientific_evaluations=0,old_log_reads=0)
    save_json(folder/'receipt.json',receipt);print('R889_COMPLETE_ORIGINAL_R880',plain(receipt),flush=True)


if __name__=='__main__':main()
