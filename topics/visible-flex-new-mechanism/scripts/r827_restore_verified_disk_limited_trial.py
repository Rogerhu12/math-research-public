"""Restore the entire R827 disk-limited checkpoint in one pass, including the failed transaction."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
from zipfile import ZipFile

import completed_artifact_prefetch_20261128 as transport
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
import r827_complete_disk_failure_native_checkpoint as source

check=source.check
plain=source.plain
GIB=2**30
GROWTH=30*GIB
CACHE=2*GIB

def write(path,obj):
    path.write_text(plain(obj)+'\n',encoding='utf8')


def disk(a):
    cfg=json.loads(a.provider.read_bytes())
    check(os.environ.get('RUNNER_ENVIRONMENT')=='github-hosted' and Path.cwd().resolve()==Path(os.environ['GITHUB_WORKSPACE']).resolve(),
          'capacity management requires an isolated hosted runner and original checkout')
    root=Path.cwd().resolve()
    expected=cfg['original']['expanded_bytes']
    check(expected>=source.SPEC['artifact_bytes'] and expected<55*GIB,'different allocation size')
    need=expected+GROWTH+2*CACHE+5*GIB
    start=shutil.disk_usage(root).free
    protect=[root,Path(os.environ['RUNNER_TEMP']).resolve(),Path(sys.executable).resolve()]
    removed=[]
    for name in ('/usr/local/lib/android/sdk','/usr/share/dotnet','/opt/ghc','/usr/share/swift','/opt/hostedtoolcache/CodeQL',
                 '/usr/local/.ghcup','/usr/local/share/chromium','/opt/google/chrome'):
        if shutil.disk_usage(root).free>=need:break
        p=Path(name)
        if not p.is_dir() or p.is_symlink() or p.resolve()!=p or p.stat().st_dev!=root.stat().st_dev:continue
        check(all(not x.is_relative_to(p) and not p.is_relative_to(x) for x in protect),'protected source or runtime')
        subprocess.run(['sudo','-n','/usr/bin/rm','-r','--one-file-system','--',name],check=True)
        removed.append(name)
    available=shutil.disk_usage(root).free
    check(available>=need,'insufficient actual free space for entire child, growth, cache, and upload')
    a.receipt.parent.mkdir(parents=True,exist_ok=True)
    write(a.receipt,dict(before=start,after=available,needed=need,entire_child=expected,reserved_child_growth=GROWTH,
          cache_target_per_donor=CACHE,miscellaneous_and_upload=5*GIB,
          unneeded_preinstalled_toolchains_removed=removed,scientific_files_removed=0))


def smoke(a):
    cfg=json.loads(a.provider.read_bytes());spec=cfg['kernel_test_source']
    a.receipt.parent.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.receipt.parent) as td:
        zip_path=Path(td)/'smoke.zip';debit=transport.receive(spec,zip_path)
        with ZipFile(zip_path) as arc:
            source.inventory(arc.infolist())
            names=arc.namelist()
            def doc(name):
                found=[n for n in names if PurePosixPath(n).name==name]
                check(len(found)==1,'ambiguous public kernel test '+name)
                return json.loads(arc.read(found[0]))
            mounted=doc('mount.json');exercised=doc('reads.json');staged=doc('staged.json')
            check(exercised['full_original_paths']==17741 and len(exercised['reads'])==4 and
                  exercised['reads'][0]==exercised['reads'][-1] and len(set(r[0] for r in exercised['reads']))==3 and
                  mounted['source']['artifact_id']==15289584468 and mounted['status']=='closed' and mounted['errors']==0 and
                  mounted['target_cache_bytes']==1 and mounted['members_fetched_and_sha256_verified']>=4 and
                  mounted['evicted_redundant_cache_entries']>=3 and staged['paid_members_waiting_for_immutable_reads']==17741 and
                  mounted['scientific_evaluations']==exercised['science']==0,'no verified hosted kernel proof')
            write(a.receipt,dict(source=spec,transport=debit,mount=mounted,reads=exercised,stage=staged))


def official_metadata(cfg,history):
    with TemporaryDirectory(dir=history.parent) as tmp:
        archive=Path(tmp)/'metadata.zip'
        debit=transport.receive(cfg['metadata_source'],archive)
        with ZipFile(archive) as z:
            rows=source.inventory(z.infolist())
            found=[v['name'] for v in rows if PurePosixPath(v['name']).name=='complete-r827-disk-failure-provider.json']
            check(len(found)==1,'missing or ambiguous published original metadata')
            member=found[0];prefix=member[:-len('complete-r827-disk-failure-provider.json')]
            raw=z.read(member);report=json.loads(raw)
            check(source.binding(raw)==cfg['metadata_member'] and report==cfg['original'] and
                  report['source']==source.SPEC and report['whole_source']['sha256']==source.SPEC['artifact_sha256'] and
                  report['new_science']==report['old_log_reads']==0,'different native metadata or source')
            (history/'original-metadata-receipt.json').write_bytes(raw)
            docs={}
            for name,pin in report['appendices'].items():
                check('/' not in name and name in ('original-member-index.json','all-file-sha256.json','all-native-paid-headers.json','fee-groups.json'),
                      'unexpected native inventory')
                b=z.read(prefix+name)
                check(source.binding(b)==pin,'different native appendix '+name)
                (history/name).write_bytes(b);docs[name]=json.loads(b)
    return report,docs,debit


def restore(a):
    cfg=json.loads(a.provider.read_bytes());donors=dict(meridian=a.meridian,cartesian=a.cartesian,angular=a.angular)
    check(a.state.name=='r827-paid-state' and not a.state.exists() and not a.state.is_symlink(),'ambiguous original state')
    started=time.monotonic();run=str(source.SPEC['run_id'])
    stage=a.state.with_name(a.state.name+'.receiving')
    stage.mkdir(exist_ok=False)
    history=stage/'previous-natural'/run;history.mkdir(parents=True,exist_ok=False)
    report,meta,meta_debit=official_metadata(cfg,history)
    files=meta['all-file-sha256.json']
    headers=meta['all-native-paid-headers.json']
    spec=dict(source.SPEC,strong_etag=report['whole_source']['strong_etag'])
    official=transport.verified_metadata(spec);observed={}
    with OrderedOriginal(spec) as reader,ZipFile(reader) as z:
        infos=z.infolist();index=source.inventory(infos)
        check(index==meta['original-member-index.json'] and len(index)==report['zip_central_count'] and
              sum(e['bytes'] for e in index)==report['expanded_bytes'],'different original source index')
        transport.space(stage,report['expanded_bytes']+GROWTH+2*CACHE)
        reader.ordered()
        for info in sorted(infos,key=lambda x:x.header_offset):
            if info.is_dir() and info.filename.rstrip('/')==history.relative_to(stage).as_posix():
                raise ValueError('ancestral history namespace collision')
            path=stage/info.filename
            if info.is_dir():path.mkdir(parents=True,exist_ok=True);continue
            pin=source.copy_member(z,info,path)
            check(pin==files.get(info.filename),'different complete original member '+info.filename)
            observed[info.filename]=pin
        debit=reader.verify()
    check(observed==files,'missing original members')
    end,groups,fees,prefixes=source.validate(stage,observed,headers,json.loads(Path(source.PRIOR).read_bytes()))
    check(plain(groups)==plain(meta['fee-groups.json']) and plain(fees)==plain(report['fees']) and
          prefixes==report['unchanged_prior_journal_prefixes'] and end['current']==report['original_current'],
          'original equations, fee records, failed state or physical field differ')
    inp=json.loads((stage/'input-identity.json').read_bytes());receipts=inp['settings']['receipts']
    check(set(donors)==set(receipts),'different original ancestors')
    for role,p in donors.items():
        check(source.digest((p/'completed-provider-receipt.json').read_bytes())==receipts[role],
              'different original donor '+role)
        if role!='meridian':
            check(os.path.ismount(p/'paid'),'immutable paid donor not mounted '+role)
    for name in source.ROOTS:shutil.copyfile(stage/name,history/name)
    # All prior originals remain in this allocation or in the signed original ZIP.
    # Only a file not entered as saved and rejected by the complete typed scan may
    # be quarantined from the writable namespace. A complete canonical orphan is
    # left intact so the unmodified software can read it without paying again.
    locked=[];retained=[];promoted={};possible={}
    for name in fees['unrecorded_members']:
        if name in fees['unrecorded_with_complete_canonical_header']:
            retained.append(name);continue
        f=stage/name
        out=history/'original-unrecorded-bytes'/name
        out.parent.mkdir(parents=True,exist_ok=True);f.rename(out)
        locked.append(name)
        canon=headers[name].get('canonical')
        if canon is not None:
            possible.setdefault('paid/'+canon,[]).append((name,out))
    for canon,originals in possible.items():
        source_name,src=originals[0]
        pin=files[source_name]
        check(all(files[n]==pin for n,_ in originals),'ambiguous complete copies of a single unrecorded operation')
        dst=stage/canon
        if dst.exists():
            check(files[canon]==pin,'a complete temporary object disagrees with an existing canonical record')
        else:
            os.link(src,dst)
            promoted[canon]=[n for n,_ in originals]
    partial=fees['trailing_incomplete_fee_line']
    if partial is not None:
        tail=bytes.fromhex(partial['raw_hex']);f=stage/'cost.jsonl'
        with f.open('r+b') as journal:
            journal.seek(-len(tail),2)
            check(journal.read()==tail and source.binding(tail)==partial['original_bytes'],'different incomplete last fee row')
            journal.truncate(journal.tell()-len(tail))
        (history/'original-incomplete-last-fee-row').write_bytes(tail)
    shutil.copyfile(a.provider,history/'source-and-complete-metadata-allocation.json')
    shutil.copytree(a.administration,history/'new-original-donor-administration')
    shutil.copyfile(a.capacity,history/'measured-allocation-space.json')
    write(history/'source-receipt.json',dict(source=official,ordered_source=debit,metadata=meta_debit,
         all_original_members=len(files),original_native_root_pins=report['native_roots'],all_fees=fees,
         completed_canonical_without_saved_row=retained,original_unrecorded_claims_quarantined=locked,complete_temporary_objects_linked_under_native_name=promoted,
         original_incomplete_cost_line=partial,exact_original_unpaid=end['next'],
         elapsed_administration=time.monotonic()-started,old_log_reads=0,scientific_units=0))
    stage.rename(a.state)
    print('R827_ORIGINAL_FAILURE_RESTORED',plain(dict(paid=fees['saved'],only_next=end['next'],source=debit,
          canonical_unrecorded=retained,quarantined=locked,recovered_native_names=promoted,scientific_units=0)),flush=True)


def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='task',required=True)
    cap=sub.add_parser('capacity')
    for name in ('provider','receipt'):cap.add_argument('--'+name,required=True,type=Path)
    proof=sub.add_parser('verify-kernel-test')
    for name in ('provider','receipt'):proof.add_argument('--'+name,required=True,type=Path)
    rec=sub.add_parser('restore')
    for name in ('provider','state','meridian','cartesian','angular','administration','capacity'):
        rec.add_argument('--'+name,required=True,type=Path)
    a=p.parse_args()
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower(),
          'authenticated public source only')
    {'capacity':disk,'verify-kernel-test':smoke,'restore':restore}[a.task](a)


if __name__=='__main__':main()
