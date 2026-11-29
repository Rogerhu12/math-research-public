"""Authenticate the second R906 allocation, its 23,457 scientific objects and its exact next chart."""
import argparse
from collections import Counter
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import sys
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import r906_receive_all_9713_deeper_shell_units_and_original_checkpoint as first
from completed_artifact_prefetch_20261128 import REPO, receive, require
from r851_native_paid_book import aid, plain, save_json, sha
from r861_r864_complete_native_geometry_checkpoint import paths, pin

SOURCE=dict(run_id=46309132932,job_id=141491269085,head_sha='8bd9d6d61968bf71e07011a27e4791f48e6bce41',
            naturally_completed_at='2026-11-29T21:42:14Z',expected_conclusion='success',
            artifact_id=15330539305,artifact_bytes=2414240272,
            artifact_sha256='33aa9f28648f51ca8c111c30a221b3d9c33ca65f41eb3c8799a32dc60772076b')
REQUEST=dict(bytes=65119,sha256='3b7dabac0cf2ae53d4d2261d5755ab8cd46f3c20dd5b19e6c9d6e545c05fcd3b')
ENDPOINT=dict(bytes=8301,sha256='e65cd5408fe8f0dda754fe38ffee2f2a9295bf919f250c1ffa9878c2a34fac66')
MARKER=dict(bytes=4746,sha256='8090ba59361a69a959a4582a1e77835ac46e735a4092538420b87b651c5d5ffa')
FP=first.FP
ADMIN=Path('r906-185-original-administration')
PARENT=Path('r906-185-original')
ARCHIVE=Path('r906-185-official-original.zip')
NATIVE=first.NATIVE+('complete-177-continuation.json','verified-first-177-continuation-start.json')
RUN=str(SOURCE['run_id'])+'-1'
OLD_RUN=str(first.SOURCE['run_id'])+'-1'
Q185=dict(dtype='<f8',shape=[378],sha256='9e24be5e3f8e53a8045ba16c4a6206e72c78a8da7be4db38f32f31f56c459eb4')
read=first.read


def hash_stream(stream):
    return hashlib.file_digest(stream,'sha256').hexdigest()


def confirmed_history(stage,inventory,marker,scope):
    old=Path('previous-natural')/str(first.SOURCE['run_id'])
    prefix=stage/old
    box=prefix/'complete-R906-177-original.zip'
    official=dict(bytes=first.SOURCE['artifact_bytes'],sha256=first.SOURCE['artifact_sha256'])
    require(inventory[(old/box.name).as_posix()]==official and
            pin(marker.read_bytes())==MARKER,'different whole original R906-177 or published metadata')
    published=read(marker)
    original=read(prefix/'complete-177-provider.json')
    require(published.pop('provider_member')==pin((prefix/'complete-177-provider.json').read_bytes())
            and plain(published)==plain(original) and original['original']==first.SOURCE and
            original['paid']==9713 and original['identity']==FP and not original['open_at_eof'],
            'different archived R906-177 metadata or prior fee population')
    restoration=read(prefix/'original-restoration.json')
    require(restoration['original']==first.SOURCE and restoration['original_arrays']==9713 and
            restoration['current_checkpoint_installed'] and restoration['original_fee_journal']==original['scientific_cost']
            and plain(restoration['original_unpaid'])==plain(original['exact_next']),
            'different actual prior restart')
    old_files=read(prefix/'member-hashes.json')
    old_paid=read(prefix/'all-original-paid-names-and-hashes.json')
    old_893=Path('previous-natural')/str(scope['actual_r893']['run_id'])
    with ZipFile(box) as previous:
        ix=paths(previous)
        require(ix==read(prefix/'central-directory.json') and
                set(old_files)=={e.filename for e in previous.infolist() if not e.is_dir()},
                'previous original directory or hash inventory differs')
        for n in first.NATIVE:
            with previous.open(n) as stream:
                require(hash_stream(stream)==old_files[n]['sha256']==inventory[(old/n).as_posix()]['sha256'] and
                        previous.getinfo(n).file_size==old_files[n]['bytes']==inventory[(old/n).as_posix()]['bytes'],
                        'different original checkpoint document '+n)
        nested=(old_893/'complete-R893-original.zip').as_posix()
        receipt=(old_893/'complete-R893-receipt.json').as_posix()
        with previous.open(nested) as stream:
            require(previous.getinfo(nested).file_size==old_files[nested]['bytes']==scope['actual_r893']['artifact_bytes'] and
                    hash_stream(stream)==old_files[nested]['sha256']==scope['actual_r893']['artifact_sha256'],
                    'embedded R893 complete physical original differs')
        receipt_raw=previous.read(receipt);r=json.loads(receipt_raw)
        require(pin(receipt_raw)==old_files[receipt]==original['prior_receipt'] and r['all_units']==22596 and
                r['source']==scope['actual_r893'] and r['r884_source']==scope['actual_r884'],
                'embedded R893 and R884 material receipts differ')
    require(len(old_files)==original['population'] and len(old_paid)==9713 and
            all(inventory.get('units/'+n)==old_files.get('units/'+n)=={k:v[k] for k in ('bytes','sha256')}
                for n,v in old_paid.items()),'changed prior paid native payload')
    fee=original['scientific_cost']
    require(inventory[(old/'cost.jsonl').as_posix()]==fee,'different R906-177 journal')
    with (prefix/'cost.jsonl').open('rb') as a,(stage/'cost.jsonl').open('rb') as b:
        for block in iter(lambda:a.read(1<<20),b''):
            require(b.read(len(block))==block,'different original fee prefix')
    return old,original,old_paid


def inspect_units(stage,inventory,old,previous,original_paid,summary):
    past=previous['scientific_cost']['bytes']
    boundary=0;first_new=None
    saved={};failed=[];stack=[];groups={};byrun={}
    with (stage/'cost.jsonl').open('rb') as journal:
        for raw in journal:
            require(raw.endswith(b'\n'),'torn original debit')
            row=json.loads(raw);run=OLD_RUN if boundary<past else RUN
            if boundary==past:
                require(not stack and groups.get(OLD_RUN) is not None,'unclosed historical debit at restart')
            boundary+=len(raw)
            require(row['run']==run and (run!=OLD_RUN or boundary<=past),'different run at cost boundary')
            kind=row['kind'];key=row['key'];event=row['event']
            name=kind+'-'+sha(plain([FP,kind,key]).encode())+'.npz'
            require(name==row['file'] and (run==OLD_RUN or name not in original_paid),
                    'wrong semantic cost name or duplicate original charge')
            local=groups.setdefault(run,dict(events=Counter(),saved_by_kind=Counter(),seconds=0.0))
            per_kind=byrun.setdefault(run,{}).setdefault(kind,dict(events=Counter(),seconds=0.0))
            local['events'][event]+=1;per_kind['events'][event]+=1
            if event=='start':
                if run==RUN and first_new is None:first_new=row
                stack.append(name);continue
            require(event in ('saved','failed') and stack and stack.pop()==name and
                    math.isfinite(row['seconds']) and row['seconds']>=0,'different transaction or fee')
            local['seconds']+=row['seconds'];per_kind['seconds']+=row['seconds']
            if event=='failed':
                failed.append(row);continue
            info=inventory['units/'+name]
            require(name not in saved and info['bytes']==row['bytes'],'duplicate or resized paid object')
            with np.load(stage/'units'/name,allow_pickle=False) as data:
                meta=data['meta']
                require(meta.dtype==np.dtype('uint8') and meta.ndim==1,'different original metadata array')
                h=json.loads(meta.tobytes())
                require(h['id']==FP and h['run']==run and h['kind']==kind and plain(h['key'])==plain(key) and
                        h['seconds']==row['seconds'],'different original native header')
                refs=set();first.array_refs(h['data'],refs)
                require(sorted(data.files)==sorted(refs|{'meta'}),'missing native array or unbound member')
                for t in sorted(refs):
                    require(not data[t].dtype.hasobject,'unexpected object data')
            saved[name]=dict(**info,kind=kind)
            local['saved_by_kind'][kind]+=1
    require(set(saved)=={n[len('units/'):] for n in inventory if n.startswith('units/')} and
            len(saved)==summary['total_saved_units']==23457 and not stack,'incomplete fee population')
    for n,v in original_paid.items():require(saved.get(n)==v,'different historical native operand '+n)
    hist=groups[OLD_RUN];cur=groups[RUN]
    require(hist['events']==previous['events'] and hist['saved_by_kind']==previous['counts_by_kind'] and
            hist['seconds']==previous['exclusive_seconds']==summary['prior_seconds'] and
            cur['seconds']==summary['new_exclusive_seconds'] and cur['events']['saved']==summary['new_units']==13744 and
            first_new is not None and plain(first_new)==plain(summary['first_new'])==
            plain(read(stage/'verified-first-177-continuation-start.json')) and
            plain([first_new['kind'],first_new['key']])==plain(previous['exact_next']),
            'different prior or new allocation or restored first operation')
    return saved,groups,byrun,failed,first_new


def get_original(request,endpoint,marker):
    ADMIN.mkdir(parents=True,exist_ok=True)
    require(pin(request.read_bytes())==REQUEST and pin(endpoint.read_bytes())==ENDPOINT and
            pin(marker.read_bytes())==MARKER,'different official publication or source request')
    req=read(request);summary=read(endpoint);scope=req['scope']
    require(len(req['source_sha256'])==185 and summary['original']==first.SOURCE and summary['identity']==FP and
            summary['prior_units']==9713 and summary['new_units']==13744 and summary['total_saved_units']==23457,
            'different actual scientific job')
    stage=PARENT.with_suffix('.receiving');stage.mkdir(parents=True,exist_ok=False)
    transfer=receive(SOURCE,ARCHIVE)
    save_json(ADMIN/'whole-transfer.json',transfer)
    with patch.object(first,'ADMIN',ADMIN):
        inventory=first.unpack_original(ARCHIVE,stage)
    save_json(ADMIN/'member-hashes.json',inventory)
    require((stage/'complete-177-continuation.json').read_bytes()==endpoint.read_bytes(),
            'different published original continuation summary including final LF')
    native=summary['actual_native_final']
    require((stage/'partial-readout.json').read_bytes()==(stage/'final.json').read_bytes() and
            plain(read(stage/'final.json'))==plain(native) and native['identity']==FP and
            native['new_units']==summary['new_units'] and native['new_exclusive_seconds']==summary['new_exclusive_seconds']
            and native['clock_limit'] and not native['completed'] and not native['continuous_isometry'],
            'original native readout, spent budget or completion state differs')
    identity=read(stage/'input-identity.json')
    require(sha(plain(identity).encode())==FP and identity['source']==scope['scientific_bindings'] and
            identity['R893_whole']==scope['actual_r893'] and identity['R884_whole']==scope['actual_r884'],
            'different original physical allocation or donors')
    state=read(stage/'checkpoint.json');kind,key=native['exact_next']
    require(state['identity']==FP and not state['complete'] and plain(state['next'])==plain(native['latest_checkpoint']) and
            state['next'][0]=='four real chart/grid measurements' and state['next'][1]==[4,'861',0] and
            state['next'][2]==key[1]==Q185 and kind=='R906_complete_fixed_material_chart_on_each_full_grid' and
            key[6:8]==[1,1] and type(key[3]) is float and key[3]==1.0,
            'different original pending shape, selector, phase or model/grid pair')
    for branch in state['branches'].values():
        if 'z' in branch:require(aid(np.asarray(branch['z'],dtype='<f8'))==branch['id'],'different live branch vector')
    old,prior,original_paid=confirmed_history(stage,inventory,marker,scope)
    saved,groups,byrun,failed,first_new=inspect_units(stage,inventory,old,prior,original_paid,summary)
    unpaid=kind+'-'+sha(plain([FP,kind,key]).encode())+'.npz'
    require(unpaid not in saved,'next measurement already paid')
    for n in NATIVE:shutil.copyfile(stage/n,ADMIN/n)
    shutil.copyfile(marker,ADMIN/'published-177-metadata.json')
    save_json(ADMIN/'all-original-paid-names-and-hashes.json',saved)
    save_json(ADMIN/'all-original-costs-by-run-and-kind.json',byrun)
    report=dict(original=SOURCE,identity=FP,request=REQUEST,endpoint=ENDPOINT,paid=len(saved),
                previous_units=9713,new_units=13744,previous_seconds=groups[OLD_RUN]['seconds'],
                new_exclusive_seconds=groups[RUN]['seconds'],totals_by_run=groups,
                counts_by_kind=dict(groups[OLD_RUN]['saved_by_kind']+groups[RUN]['saved_by_kind']),
                first_new=first_new,failed=failed,open_at_eof=[],checkpoint=inventory['checkpoint.json'],
                exact_next=native['exact_next'],latest_checkpoint=state['next'],unpaid_member=unpaid,
                scientific_cost=inventory['cost.jsonl'],prior_receipt=inventory[(old/'complete-177-provider.json').as_posix()],
                source_177=first.SOURCE,source_893=scope['actual_r893'],source_884=scope['actual_r884'],
                retained_seeds=len(state['seeds']),retained_branches=list(state['branches']),
                population=len(inventory),new_science=0)
    save_json(ADMIN/'complete-185-provider.json',report)
    stage.rename(PARENT)
    print('R906_ORIGINAL_185 '+plain(dict(**report,provider_member=pin((ADMIN/'complete-185-provider.json').read_bytes()))),
          flush=True)
    return report


if __name__=='__main__':
    sys.set_int_max_str_digits(1000000)
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'public original allocation required')
    parser=argparse.ArgumentParser()
    for n in ('request','endpoint','marker'):parser.add_argument('--'+n,type=Path,required=True)
    args=parser.parse_args()
    try:get_original(args.request,args.endpoint,args.marker)
    except BaseException as err:
        ADMIN.mkdir(parents=True,exist_ok=True)
        save_json(ADMIN/'administrative-failure.json',dict(error=repr(err),traceback=traceback.format_exc(),
                  scientific_evaluations=0))
        raise
