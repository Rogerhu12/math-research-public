"""Verify the whole original R879 native state once and retain all paid operands and original fees."""
import argparse
import hashlib
import json
import os
from pathlib import Path,PurePosixPath
import shutil
import struct
from collections import Counter
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from completed_artifact_prefetch_20261128 import REPO,receive,require
from r861_r864_complete_native_geometry_checkpoint import paths,sha,plain,pin,write,npz_header,ROOTS
from r861_r864_restore_all_geometry_native_and_fees import restore as geometry_restore


def restore(spec,target):
    if target.exists():raise ValueError('R884 R879 paid-state output already exists')
    temp=target.with_name(target.name+'.receiving')
    if temp.exists():raise ValueError('existing partial R884 R879 transfer')
    temp.mkdir(parents=True)
    require(shutil.disk_usage(temp).free>spec['original']['artifact_bytes']+2*(1<<30),'insufficient compressed source capacity')
    with TemporaryDirectory(dir=temp.parent) as td:
        archive=Path(td)/'R879.zip'
        receipt=receive(spec['original'],archive)
        with ZipFile(archive) as z:
            index=paths(z)
            expanded=sum(i.file_size for i in z.infolist())
            require(shutil.disk_usage(temp).free>expanded+2*(1<<30),'insufficient source expansion capacity')
            records={}
            for inf in z.infolist():
                if inf.is_dir():continue
                name=PurePosixPath(inf.filename)
                if name.is_absolute() or '..' in name.parts:raise ValueError('invalid original source path')
                dst=temp.joinpath(*name.parts);dst.parent.mkdir(parents=True,exist_ok=True)
                h=hashlib.sha256()
                with z.open(inf) as read,dst.open('xb') as writefile:
                    for b in iter(lambda:read.read(1<<20),b''):h.update(b);writefile.write(b)
                if dst.stat().st_size!=inf.file_size:raise ValueError('short complete native R879 member')
                records[inf.filename]=dict(bytes=inf.file_size,sha256=h.hexdigest())
    native_pins={name:records[name] for name in ROOTS}
    printed_path=Path(spec['printed_path']);original_req=Path(spec['request_path']).read_bytes()
    require(pin(original_req)==spec['original_request'] and len(json.loads(original_req)['source_sha256'])==106 and
            pin(printed_path.read_bytes())==spec['printed'],'different original R879 request or exact printed endpoint')
    state=json.loads((temp/'checkpoint.json').read_bytes());terminal=json.loads((temp/'final.json').read_bytes())
    if state!=terminal['current'] or state['identity']!=spec['identity'] or state.get('q_identity')!=spec['current_q']:
        raise ValueError('different current original R879 state')
    if terminal.get('next_unstarted_unit')!=spec['next_unstarted_unit'] or len(state['accepted'])!=spec['accepted']:
        raise ValueError('different R879 natural frontier')
    qbytes=struct.pack('<346d',*state['q'])
    require(sha(qbytes)==state['q_identity']['sha256'] and sha(plain(json.loads((temp/'input-identity.json').read_bytes())).encode())==state['identity']
            and json.loads((temp/'partial-readout.json').read_bytes())['current']==state,'different actual full coordinate array or identity')
    expected=dict(identity=terminal['identity'],current_q=state['q_identity'],accepted=len(state['accepted']),
        current_stage=state['level'],completed=terminal.get('completed_schedule',False),next=state['next'],
        first_unstarted=terminal.get('next_unstarted_unit'),error=terminal.get('domain_or_operator_error'),
        work=state.get('work'),validation=state.get('validation'),physical=state.get('physical'),
        independent_physical=state.get('independent_physical'),new_units=terminal['new_scientific_units'],
        new_exclusive_seconds=terminal['new_scientific_seconds'],parents=terminal['old_complete_counts'],
        warm_candidates=[dict(q=z['q'],available=z['available'],rank=z.get('rank')) for z in state['seeds']],
        continuous_whole_shell_proved=False)
    require((plain(expected)+'\n').encode()==printed_path.read_bytes() and expected['completed'] and
            expected['error'] is None and expected['first_unstarted'] is None and expected['next'] is None,
            'native endpoint differs from the complete natural printed report')
    original99='previous-natural/46265413665/'
    first=json.loads((temp/original99/'continuation-and-receipt.json').read_bytes())
    frozen=(temp/original99/'printed-terminal-original-without-lf.json').read_bytes()
    if (first['old_scientific_identity']!='75cd4d93e024df3ac8a1d389ee8e5bc1ec9732f9dcf8f283f6e252fa3a3a4f1c'
            or first['retained_first_science_units']!=0 or first['original_99_bindings']!=99
            or first['paid_parent_counts']!=[52170,129203] or len(frozen)!=502
            or sha(frozen)!='85f1d13ec0d4709636f0ad008ed85c6b845e56f19f89f2cfbb0960ee7aee4eb6'
            or records[original99+'complete-original.zip']!=dict(bytes=49292848,
                sha256='fc9ecc58bc7f95ae7b99319fd0b54b1839e437f6988f9045c483fcaa401bd7f9')):
        raise ValueError('different original R879 first failure, source or retained original fees')
    seen={};failed=[];events=0;started=Counter();finished=Counter();cost=0.
    run=str(spec['original']['run_id'])+'-1'
    with (temp/'cost.jsonl').open('rb') as stream:
        for line in stream:
            events+=1;v=json.loads(line)
            name=v['file'];event=v['event']
            canonical=v['kind']+'-'+sha(plain([state['identity'],v['kind'],v['key']]).encode())+'.npz'
            require(name==canonical and v['run']==run and event in ('start','failed','saved'),'different journal identity')
            if event=='start':
                started[name]+=1;continue
            finished[name]+=1;cost+=v['seconds']
            if event=='failed':
                failed.append(v);continue
            member='units/'+name
            require(name not in seen and records[member]['bytes']==v['bytes'],'missing or duplicate actual R879 operand')
            header=npz_header((temp/member).read_bytes())
            require(header['id']==state['identity'] and header['kind']==v['kind'] and plain(header['key'])==plain(v['key'])
                    and header['run']==run and header['seconds']==v['seconds'],'changed native scientific NPZ identity')
            seen[name]=True
    units={n.split('/',1)[1] for n in records if n.startswith('units/')}
    if set(seen)!=units or len(units)!=spec['saved'] or started!=finished or cost!=terminal['new_scientific_seconds']:
        raise ValueError('incomplete original R879 paid or failed history')
    write(temp/'verified-native-file-hashes.json',records)
    write(temp/'verified-original-directory.json',index)
    write(temp/'verified-original-R879-inventory.json',dict(official_whole=spec['original'],identity=state['identity'],
          old99_receipt=first,saved=len(units),failed=failed,events=events,exclusive_scientific_seconds=cost,members=len(index),expanded_bytes=expanded,source_digests=native_pins,transport=receipt,
          previous_frontier=spec['next_unstarted_unit'],old_scientific_evaluations=0))
    temp.rename(target)
    parents=json.loads(Path(spec['ancestor_provider']).read_bytes())
    account=target/'completed-parent-account'
    prior,=[p for p in (target/original99/'all-original-members').rglob('completed-parent-account')
            if (p/'R877'/'complete-transfer.json').is_file()]
    raw877=account/'R877'
    require((raw877/'complete-transfer.json').read_bytes()==(prior/'R877'/'complete-transfer.json').read_bytes()
            and sha((raw877/'original.zip').read_bytes())==parents['R877']['artifact_sha256'] and
            json.loads((raw877/'complete-transfer.json').read_bytes())['all_saved']==1826,'different retained original R877 material')
    shutil.copytree(raw877,Path('r879-completed-r877'),copy_function=os.link)
    for code in ('861','864'):
        dst=Path('r879-completed-r'+code)
        geometry_restore(code,parents['R'+code],dst,None)
        hist,=list((dst/'previous-natural').iterdir())
        for n in ('original-provider.json','all-original-file-hashes.json','cost.jsonl','checkpoint.json'):
            require(records['completed-parent-account/R'+code+'/'+n]['sha256']==sha((hist/n).read_bytes()),
                    'different historical original geometry '+code+'/'+n)


if __name__=='__main__':
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'Public original-byte receiver only')
    a=argparse.ArgumentParser();a.add_argument('--provider',type=Path,required=True);v=a.parse_args()
    restore(json.loads(v.provider.read_bytes()),Path('r884-original-r879'))
