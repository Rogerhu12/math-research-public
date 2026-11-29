"""Receive and index the complete first R906 deeper-shell allocation without evaluating science."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
from zipfile import ZipFile

import numpy as np
from completed_artifact_prefetch_20261128 import REPO, receive, require, space
from r851_native_paid_book import aid, plain, save_json, sha
from r861_r864_complete_native_geometry_checkpoint import paths, pin

SOURCE = dict(run_id=46299755145, job_id=141461716509,
              head_sha='9e6b4ae61fc4a78ed076eb0d62da253d12773fa7',
              naturally_completed_at='2026-11-29T20:02:14Z', expected_conclusion='success',
              artifact_id=15326269424, artifact_bytes=1935641063,
              artifact_sha256='98c625fe77357e6db2657a7a12e9abf7bc2d82d3193468022dbc832c678f0a8b')
FP = 'bad3f3a3dc31896c5bd0644b72e79a353a3375fa2ca768969dcf4ef87fad9a1b'
REQUEST_PIN = dict(bytes=63663, sha256='c2ee3f6fd2511121cdbb6eda3058c118814a39948d8045d27e8b3ca936dcf0ee')
END_PIN = dict(bytes=5891, sha256='8c050ce0cbfd19f1feb16bbb38d891a0f8549141fb1cbe8eb8cb65b7a46991be')
ADMIN = Path('r906-177-original-administration')
PARENT = Path('r906-177-original')
ARCHIVE = Path('r906-177-official-original.zip')
NATIVE = ('input-identity.json','checkpoint.json','cost.jsonl','partial-readout.json','final.json')


def read(path):
    return json.loads(path.read_bytes())


def unpack_original(archive, stage):
    inventory = {}
    with ZipFile(archive) as z:
        directory = paths(z)
        save_json(ADMIN/'central-directory.json',directory)
        space(stage,sum(d['bytes'] for d in directory)+2**30)
        for member in z.infolist():
            if member.is_dir():continue
            dst = stage/member.filename
            dst.parent.mkdir(parents=True,exist_ok=True)
            digest = hashlib.sha256()
            with z.open(member) as src, dst.open('xb') as out:
                for block in iter(lambda:src.read(2**20),b''):
                    digest.update(block)
                    out.write(block)
            require(dst.stat().st_size==member.file_size,'incomplete original '+member.filename)
            inventory[member.filename] = dict(bytes=member.file_size,sha256=digest.hexdigest())
    return inventory


def array_refs(obj, found):
    if isinstance(obj,dict):
        if set(obj)=={'@'}:
            token=str(obj['@'])
            require(token not in found,'repeated original NumPy payload token')
            found.add(token)
        else:
            for v in obj.values():array_refs(v,found)
    elif isinstance(obj,list):
        for v in obj:array_refs(v,found)


def check_units(stage, inventory):
    pending=[];events=Counter();kinds=Counter();cost=0.;saved={};failed=[]
    with (stage/'cost.jsonl').open('rb') as ledger:
        for raw in ledger:
            require(raw.endswith(b'\n'),'truncated fee line')
            row=json.loads(raw);kind,key=row['kind'],row['key']
            name=kind+'-'+sha(plain([FP,kind,key]).encode())+'.npz'
            require(row['run']==str(SOURCE['run_id'])+'-1' and row['file']==name,
                    'different native scientific allocation or key')
            event=row['event'];events[event]+=1
            if event=='start':
                pending.append(name)
                continue
            require(event in ('saved','failed') and pending and pending.pop()==name,'native fee stack differs')
            cost+=row['seconds']
            if event=='failed':
                failed.append(row)
                continue
            info=inventory['units/'+name]
            require(name not in saved and info['bytes']==row['bytes'],'duplicate or resized original operand')
            with np.load(stage/'units'/name,allow_pickle=False) as data:
                header=json.loads(data['meta'].tobytes())
                require(header['id']==FP and header['kind']==kind and plain(header['key'])==plain(key)
                        and header['run']==row['run'] and header['seconds']==row['seconds'],
                        'different native header '+name)
                refs=set()
                array_refs(header['data'],refs)
                require(sorted(data.files)==sorted(refs|{'meta'}),'unbound or missing native array '+name)
                for token in sorted(refs):
                    # NumPy reads each full original NPY payload and verifies its internal ZIP CRC on EOF.
                    arr=data[token]
                    require(not arr.dtype.hasobject,'unexpected pickle in original operand')
            kinds[kind]+=1
            saved[name]=dict(**info,kind=kind)
    require(set(saved)=={n.split('/',1)[1] for n in inventory if n.startswith('units/') and n.endswith('.npz')},
            'original unit population differs from complete fee journal')
    return saved,dict(kinds),dict(events),cost,pending,failed


def get_original(request,endpoint):
    ADMIN.mkdir(exist_ok=True)
    require(pin(request.read_bytes())==REQUEST_PIN and pin(endpoint.read_bytes())==END_PIN,
            'original request or endpoint differs')
    req=read(request);native=read(endpoint);scope=req['scope']
    require(len(req['source_sha256'])==177 and native['identity']==FP and
            native['clock_limit'] and not native['completed'],'different original 177 result')
    stage=PARENT.with_suffix('.receiving');stage.mkdir()
    transfer=receive(SOURCE,ARCHIVE)
    save_json(ADMIN/'whole-transfer.json',transfer)
    inventory=unpack_original(ARCHIVE,stage)
    save_json(ADMIN/'member-hashes.json',inventory)
    require((stage/'final.json').read_bytes()==endpoint.read_bytes()==(stage/'partial-readout.json').read_bytes(),
            'original printed and on-disk endpoints differ')
    identity=read(stage/'input-identity.json')
    require(sha(plain(identity).encode())==FP and identity['source']==scope['scientific_bindings'] and
            identity['R893_whole']==scope['actual_r893'] and identity['R884_whole']==scope['actual_r884'],
            'different original material, world or ancestor')
    state=read(stage/'checkpoint.json')
    require(state['identity']==FP and not state['complete'] and
            plain(state['next'])==plain(native['latest_checkpoint']),'different complete native checkpoint')
    kind,key=native['exact_next']
    require(kind=='R906_complete_fixed_material_chart_on_each_full_grid' and
            key[1]==state['next'][2] and key[1]['shape']==[378] and key[6:8]==[1,0] and
            state['next'][1]==[4,'893',0],'different actual unpaid chart or parameters')
    for branch in state['branches'].values():
        if 'z' in branch:
            require(aid(np.asarray(branch['z'],dtype='<f8'))==branch['id'],'retained branch vector differs')
    saved,kinds,events,cost,pending,failed=check_units(stage,inventory)
    token=kind+'-'+sha(plain([FP,kind,key]).encode())+'.npz'
    require(len(saved)==native['new_units']==9713 and cost==native['new_exclusive_seconds'] and
            not pending and token not in saved,'different costs or original unpaid next operation')
    previous=scope['actual_r893'];old=Path('previous-natural')/str(previous['run_id'])
    inner=old/'complete-R893-original.zip'
    require(inventory[inner.as_posix()]==dict(bytes=previous['artifact_bytes'],sha256=previous['artifact_sha256']),
            'different embedded original R893 archive')
    oldrec=read(stage/old/'complete-R893-receipt.json')
    require(oldrec['source']==previous and oldrec['identity']==identity['R893'] and
            oldrec['all_units']==22596 and oldrec['r884_source']==identity['R884_whole'] and
            oldrec['r884_identity']==identity['R884'],'different embedded ancestor inventories')
    for name in NATIVE:shutil.copyfile(stage/name,ADMIN/name)
    save_json(ADMIN/'all-original-paid-names-and-hashes.json',saved)
    report=dict(original=SOURCE,identity=FP,request=REQUEST_PIN,endpoint=END_PIN,
                paid=len(saved),events=events,exclusive_seconds=cost,counts_by_kind=kinds,
                failed=failed,open_at_eof=pending,checkpoint=inventory['checkpoint.json'],exact_next=native['exact_next'],
                scientific_cost=inventory['cost.jsonl'],prior_receipt=inventory[(old/'complete-R893-receipt.json').as_posix()],
                population=len(inventory),retained_seeds=len(state['seeds']),new_science=0)
    save_json(ADMIN/'complete-177-provider.json',report)
    stage.rename(PARENT)
    print('R906_ORIGINAL_177 '+plain(dict(**report,provider_member=pin((ADMIN/'complete-177-provider.json').read_bytes()))),
          flush=True)
    return report


if __name__=='__main__':
    sys.set_int_max_str_digits(1000000)
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'original public allocation required')
    parser=argparse.ArgumentParser()
    parser.add_argument('--request',type=Path,required=True)
    parser.add_argument('--endpoint',type=Path,required=True)
    opts=parser.parse_args()
    get_original(opts.request,opts.endpoint)
