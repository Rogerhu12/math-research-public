"""Authenticate the naturally finished R901 allocation and its entire R876 source in one receiving tree."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from completed_artifact_prefetch_20261128 import REPO,receive,require,space
from r851_native_paid_book import aid,plain,rebuild,save_json,sha
from r862_receive_all_3884_native_and_three_differentials import safe,pin
from r876_receive_complete_finite_secants_and_all_retained_world_models import verify_saved
from r898_receive_the_whole_completed_protected_shell import SOURCE as ORIGINAL148,IDENTITY as ID148,native_name,read

SOURCE=dict(run_id=46295475137,job_id=141448352425,head_sha='ba9071e077aa0c14fb3a3dbd9f185b9855a3e0dd',
    naturally_completed_at='2026-11-29T18:37:17Z',expected_conclusion='success',artifact_id=15324416649,
    artifact_bytes=11997497080,artifact_sha256='f233f230df2ac7c101eec2cc2c2b07aee5fe4cd8b134f65154a1c89cd581a44b')
IDENTITY='5a478008cf9c322073c658aea7b4fdc969661cd612f52973d5beec35ee1a7ee7'
TAG='46295475137-1'
COL='r901_full_current_world_column_and_shared_active_source'
RPT='r901_true_changed_shell_and_all_complete_physical_trials'
C=Path('topics/visible-flex-new-mechanism/computations')
LITERAL=C/'r901-actual165-complete-deeper-stationary-and-active-material-return-20261129.json'
REQUEST=C/'request-r901-complete-deeper-stationary-and-active-material-world-20261129.json'


def unzip(archive,out,marker):
    index={}
    with ZipFile(archive) as z:
        items=z.infolist();names=[safe(i) for i in items]
        require(len(set(names))==len(names),'duplicate names in official archive')
        prefix,=[n[:-len(marker)] for n in names if n.endswith(marker)]
        space(out,sum(i.file_size for i in items if not i.is_dir())+2**30)
        for i in items:
            if i.is_dir():continue
            require(i.filename.startswith(prefix),'unexpected official source directory')
            n=i.filename[len(prefix):];p=out/n;p.parent.mkdir(exist_ok=True,parents=True)
            digest=hashlib.sha256()
            with p.open('xb') as fd,z.open(i) as src:
                for chunk in iter(lambda:src.read(2**20),b''):
                    fd.write(chunk);digest.update(chunk)
            require(p.stat().st_size==i.file_size,'incomplete original member')
            index[n]=dict(bytes=i.file_size,sha256=digest.hexdigest())
    return index


def main(dest):
    src=dest.with_name(dest.name+'.receiving')
    require(not src.exists() and not dest.exists(),'refusing to overwrite a previous reception')
    src.mkdir(parents=True);save_json(src/'expected.json',SOURCE)
    published=LITERAL.read_bytes();reqraw=REQUEST.read_bytes()
    require(len(published)==163813 and sha(published)=='dcd3c602cbf5987fec88d59849b488cc778788bddbfd84769081d803aa126682' and
            len(reqraw)==34047 and sha(reqraw)=='93b747fb1967ad359fb9db3a6dd13c7c26ef63e4464bc52174d3443fa4edc76e' and
            len(json.loads(reqraw)['source_sha256'])==165,'different natural R901 request or result')
    (src/'actual-request165.json').write_bytes(reqraw)
    (src/'actual-native165.json').write_bytes(published)
    archive=src/'entire-original165.zip'
    space(src,2*SOURCE['artifact_bytes']+ORIGINAL148['artifact_bytes']+3*2**30)
    transport=receive(SOURCE,archive)
    save_json(src/'original-transfer.json',transport)
    # R901 archived state/ and original-148/ beside each other.
    folder=src/'received165';folder.mkdir()
    inventory=unzip(archive,folder,'original-148/entire-original148.zip')
    parent=folder/'original-148'
    adm=read(parent/'receipt.json')
    require(adm['identity']==ID148 and adm['source']==ORIGINAL148 and
            inventory['original-148/entire-original148.zip']==dict(bytes=ORIGINAL148['artifact_bytes'],
                sha256=ORIGINAL148['artifact_sha256']),'changed entire R876 donor or original receipt')
    oldindex=read(parent/'all-original-member-hashes.json');nested=parent/'native';nested.mkdir()
    actual=unzip(parent/'entire-original148.zip',nested,'administration/46279609978-1/expense-continuity.json')
    require(actual==oldindex and len(read(parent/'complete-model-addresses.json'))==3,'changed nested physical data')
    body=folder/'state';endraw=(body/'final.json').read_bytes();end=read(body/'final.json');state=read(body/'continuation.json')
    require(endraw==published and end['actual']==state and end['identity']==state['identity']==IDENTITY and
            sha(plain(read(body/'input-identity.json')).encode())==IDENTITY and end['error'] is None and end['next'] is None
            and (state['stage'],state['accepted'],state['current'],state['frozen'])==(3,0,None,None) and
            (end['new_successes'],end['total_saved'],end['cumulative_original148'])==(1374,1374,2385),'different finite endpoint')
    require(end['complete_parent']==ORIGINAL148 and end['continuous_shell_certified'] is False,'changed parent')
    ledger=(body/'cost.jsonl').read_bytes();stack=[];saved={};failed={};events=Counter()
    for line in ledger.splitlines():
        row=json.loads(line);name=row['file'];ev=row['event'];events[ev]+=1
        require(row['run']==TAG and native_name(IDENTITY,row['kind'],row['key'])==name,'different original fee')
        if ev=='start':stack.append(name);continue
        require(stack and stack.pop()==name and ev in ('saved','failed'),'different charge nesting')
        if ev=='failed':failed[name]=row;continue
        require(name not in saved and row['bytes']==inventory['state/units/'+name]['bytes'],'duplicate or incomplete paid object')
        p=body/'units'/name
        with ZipFile(p) as zz:require(zz.testzip() is None,'corrupt charged R901 payload')
        verify_saved(p,row,IDENTITY,TAG);saved[name]=row
    require(not stack and len(saved)==1374 and set(saved)=={p.name for p in (body/'units').glob('*.npz')},
            'mismatched paid inventory')
    def needed(kind,k):
        n=native_name(IDENTITY,kind,k);require(n in saved,'required natural item absent: '+kind);return n
    models=[]
    for level,(h,n,trials) in enumerate(zip(state['history'],(106,198,506),(12,0,12),strict=True)):
        row,=h['records'];grids,it,q,indices,trust=row['full_trial_key'];key=[grids,q,indices]
        require(len(indices)==len(set(indices))==n and it==0 and h['stage']==level and aid(h['inputq'])==q==h['q']
                and row['trials']==trials and len(grids)==2 and row['start']==q,'original model labels or trial count')
        cols=[needed(COL,key+[i]) for i in indices]
        trial=needed(RPT,row['full_trial_key'])
        with np.load(body/'units'/trial,allow_pickle=False) as payload:
            meta=json.loads(payload['meta'].tobytes());info=rebuild(meta['data'],payload)['info']
            require(len(info.get('trials',[]))==trials and plain(info['checks'])==plain(row['checks']),
                    'changed signed table or acceptance tests')
        for check in row['checks']:
            sk=key+[check['seed']]
            needed('r901_true_direction_at_current_complete_model',sk)
            needed('r901_independent_current_world_direct_image_and_all_column_image',sk)
            for s in check['signed']:needed('r901_both_real_grids_symmetric_complete_model_test',sk+[s['step']])
        spectrum=None if trials==0 else needed('r901_entire_curvature_and_original_physical_spectrum',key)
        models.append(dict(key=key,columns=cols,full_trial=trial,spectrum=spectrum,checks=row['checks']))
    save_json(src/'original-models.json',models);save_json(src/'member-hashes.json',inventory)
    save_json(src/'receipt.json',dict(source=SOURCE,identity=IDENTITY,original_native=pin(published),actual_request=pin(reqraw),
                original_fee=pin(ledger),events=dict(events),old_successes=len(saved),old_failed=failed,old_models=[len(m['columns']) for m in models],
                old_expense=end['new_exclusive_science'],old148=adm,scientific_recomputations=0))
    src.rename(dest)


if __name__=='__main__':
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'official reception only')
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);main(p.parse_args().out)
