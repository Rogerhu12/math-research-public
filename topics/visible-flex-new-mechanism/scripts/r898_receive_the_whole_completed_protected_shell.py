"""Receive and authenticate the complete naturally finished R876-148 allocation and its prior expenses."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from completed_artifact_prefetch_20261128 import REPO, receive, require, space
from r851_native_paid_book import aid, plain, save_json, sha
from r862_receive_all_3884_native_and_three_differentials import safe, pin
from r876_receive_complete_finite_secants_and_all_retained_world_models import verify_saved

SOURCE=dict(run_id=46279609978,job_id=141398563941,head_sha='76c1365711905864cad6f70a2f9af0559bc234c7',
    naturally_completed_at='2026-11-29T15:52:43Z',expected_conclusion='success',artifact_id=15318126477,
    artifact_bytes=11397158428,artifact_sha256='b5b084581beb73421fe2f70faea48e4343134a6e35888dd425e7558b8ff13433')
TAG='46279609978-1'
FIRST='46273120371-1'
COMP=Path('topics/visible-flex-new-mechanism/computations')
ENDPOINT=COMP/'r876-actual148-entire-protected-material-return-20261129.json'
REQUEST=COMP/'request-r876-both-original-stage-observations-and-the-unfinished-column-20261129.json'
FINAL_SHA='017c7811b01f7b08992f817cb843123b78fc476810fd835571bc133edd11ea3c'
REQUEST_SHA='0f8355d2196f2c587aa0d49e927ad15a3e29cca082df26bf60384067ce5b4f77'
IDENTITY='8d9002bcfbc74d42ada150a59dc333ac9674d5ade37afeff982a7fc2cfaef509'
COL='r876_complete_position_metric_and_both_shell_column'
SIDE='r876_real_signed_state_and_all_original_physical_rows'
TRIAL='r876_true_model_and_all_complete_physical_trials'


def native_name(ident,kind,key):
    return kind+'-'+sha(plain([ident,kind,key]).encode())+'.npz'


def read(path):return json.loads(path.read_bytes())


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();dest=a.out
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),'official source allocation')
    out=dest.with_name(dest.name+'.receiving')
    require(not out.exists() and not dest.exists(),'occupied original 148 output')
    out.mkdir(parents=True)
    literal=ENDPOINT.read_bytes();request_raw=REQUEST.read_bytes()
    require(len(literal)==180669 and sha(literal)==FINAL_SHA and len(request_raw)==35789 and sha(request_raw)==REQUEST_SHA,
            'different published endpoint or actual request')
    request=json.loads(request_raw);require(len(request['source_sha256'])==148,'different original binding count')
    (out/'actual148-request.json').write_bytes(request_raw);(out/'actual148-endpoint.json').write_bytes(literal)
    save_json(out/'expected.json',SOURCE)
    archive=out/'entire-original148.zip'
    space(out,2*SOURCE['artifact_bytes']+2**30)
    transfer=receive(SOURCE,archive);save_json(out/'whole-receipt.json',transfer)
    parent=out/'native';parent.mkdir()
    inventory={}
    with ZipFile(archive) as source:
        infos=source.infolist();names=[safe(i) for i in infos];members=set(names)
        require(len(names)==len(members),'duplicate archive names')
        marker='administration/'+TAG+'/expense-continuity.json'
        roots=[n[:-len(marker)] for n in members if n.endswith(marker)]
        require(len(roots)==1,'missing original complete expense report')
        prefix=roots[0]
        space(out,sum(i.file_size for i in infos if not i.is_dir())+2**30)
        for item in infos:
            if item.is_dir():continue
            require(item.filename.startswith(prefix),'unexpected branch of original 148 archive')
            name=item.filename[len(prefix):];path=parent/name
            path.parent.mkdir(parents=True,exist_ok=True)
            h=hashlib.sha256()
            with source.open(item) as inp,path.open('xb') as stream:
                for block in iter(lambda:inp.read(1<<20),b''):
                    h.update(block);stream.write(block)
            require(path.stat().st_size==item.file_size,'incomplete source member')
            inventory[name]=dict(bytes=item.file_size,sha256=h.hexdigest())
    final=read(parent/'final.json');state=read(parent/'continuation.json');definition=read(parent/'input-identity.json')
    require((parent/'final.json').read_bytes()==literal and final['actual']==state and
            final['identity']==state['identity']==sha(plain(definition).encode())==IDENTITY and
            final['error'] is None and final['next'] is None and final['continuous_shell_certified'] is False and
            (state['current'],state['frozen'],state['stage'],state['accepted'],len(state['q']))==(None,None,3,0,506)
            and final['kind']=='complete_new_protected_metric_and_entire_smooth_clock_schedule','different natural endpoint')
    hist='previous-natural/'+FIRST+'/'
    old=read(parent/(hist+'complete-135-transfer.json'))
    require(old['original_paid']==17 and len(old['source_failure_stack'])==2 and old['identity']==IDENTITY
        and inventory[hist+'original.zip']=={'bytes':request['scope']['original135']['artifact_bytes'],
            'sha256':request['scope']['original135']['artifact_sha256']},'different failed physical parent')
    for tag,path in (('actual_r862_105','original-parent/r876-immutable-original105.zip'),
                     ('actual_r880_84','original-parent/r880-complete/complete-original880.zip')):
        spec=request['scope'][tag]
        require(inventory[path]==dict(bytes=spec['artifact_bytes'],sha256=spec['artifact_sha256']),'different original '+tag)
    saved={};stack=[];counts=Counter()
    expense=read(parent/marker)
    oldcost=(parent/(hist+'cost.jsonl')).read_bytes();cost=(parent/'cost.jsonl').read_bytes()
    require(cost.startswith(oldcost) and pin(oldcost)==old['control']['cost.jsonl']==expense['original_cost']
        and (expense['original_saved'],expense['new_successes_after_original'],expense['new_events_after_original'],
             expense['cumulative_distinct_paid'])==(17,2368,4736,2385),'different original cost prefix or surcharge')
    for line in cost.splitlines():
        row=json.loads(line);kind,key,ev,name=(row[k] for k in ('kind','key','event','file'))
        require(row['run'] in (TAG,FIRST) and native_name(IDENTITY,kind,key)==name,'different charged address')
        counts[row['run'],ev]+=1
        if ev=='start':stack.append(name);continue
        require(stack and stack.pop()==name and ev in ('saved','failed'),'unbalanced original charge stack')
        if ev=='failed':
            require(row['run']==FIRST and row in old['original_failed'],'different recorded failure')
            continue
        require(name not in saved and row['bytes']==inventory['units/'+name]['bytes'],'unit count or length')
        path=parent/'units'/name
        with ZipFile(path) as z:require(z.testzip() is None,'corrupt original NPZ payload')
        verify_saved(path,row,IDENTITY,row['run']);saved[name]=row
    require(not stack and len(saved)==final['new_native_units']==2385 and
            counts[(TAG,'saved')]==2368 and counts[(FIRST,'saved')]==17 and
            set(saved)=={n[6:] for n in inventory if n.startswith('units/')},'different completed physical records')
    def need(kind,key):
        name=native_name(IDENTITY,kind,key);require(name in saved,'missing original '+kind)
        return name
    model_index=[]
    for h,n in zip(state['history'],(106,198,506),strict=True):
        rec,=h['records'];rk,iteration,q,indices,trust=rec['full_trial_key'];pk=[rk,q,indices]
        require(rec['complete_columns']==len(indices)==n and len(set(indices))==n and iteration==0 and q==h['q']==aid(h['inputq'])
            and h['q']==rec['start'] and rec['trials']==12 and len(rk)==2 and rec['reason']=='all_lattice_and_physical_trials_exhausted',
            'different retained full model or actual trial table')
        cols=[need(COL,pk+[i]) for i in indices]
        sides=[need(SIDE,pk+[seed,step,sign]) for seed in (173,2281) for step in (1.e-4,1.e-5,1.e-6) for sign in (-1,1)]
        spectrum=need('r876_new_complete_checked_shape_and_material_spectrum',pk)
        trials=need(TRIAL,rec['full_trial_key'])
        model_index.append(dict(key=pk,columns=cols,sides=sides,spectrum=spectrum,trials=trials))
    receipt=dict(source=SOURCE,identity=IDENTITY,terminal=pin(literal),request=pin(request_raw),cost=pin(cost),
        original135=old,expense=expense,original_141_zero_science=request['scope']['previous_141_administrative_failure'],
        old_105=final['original_105'],old_84=final['original_84'],old_94=final['original_94_failure'],
        old_100=final['original_100_failure'],original_R880=final['original_R880'],models=[len(x['columns']) for x in model_index],
        whole=transfer,members=len(inventory),original_physical_counts=final['new_native_units'],scientific_computations=0)
    save_json(out/'all-original-member-hashes.json',inventory);save_json(out/'complete-model-addresses.json',model_index)
    save_json(out/'receipt.json',receipt);out.rename(dest)
    print('R898_COMPLETE_R876_148_ORIGINAL',plain(receipt),flush=True)


if __name__=='__main__':main()
