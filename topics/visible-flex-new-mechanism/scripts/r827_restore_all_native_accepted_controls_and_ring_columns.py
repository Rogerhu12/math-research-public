"""Restore the accepted R827 controls and every paid native operand from their original archive."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
from zipfile import ZipFile

import completed_artifact_prefetch_20261128 as transport
import r827_verify_strong_etag_and_read_all_148_accepted_controls_and_unpaid_ring as audit
from r827_restore_verified_disk_limited_trial import CACHE, GIB, GROWTH
from r827_complete_disk_failure_native_checkpoint import original_paid_header

RUN=str(audit.SPEC['run_id'])
PROVIDER='complete-r827-148-original-provider.json'
APP=('original-member-index.json','all-file-sha256.json','all-native-paid-headers.json','fee-groups.json')


def pinfile(path):
    with path.open('rb') as source:
        return dict(bytes=path.stat().st_size,sha256=hashlib.file_digest(source,'sha256').hexdigest())


def prepare(a):
    cfg=audit.read(a.provider)
    root=a.administration/'complete-accepted148-original'
    root.mkdir(parents=True,exist_ok=False)
    audit.dump(root/'source-and-official-allocation.json',cfg)
    packed=root/'official-metadata.zip'
    receipt=transport.receive(cfg['metadata_source'],packed)
    with ZipFile(packed) as z:
        entries=z.infolist();index=audit.inventory(entries)
        found=[i.filename for i in entries if PurePosixPath(i.filename).name==PROVIDER]
        audit.check(len(found)==1,'missing or ambiguous official metadata member')
        member=found[0];prefix=member[:-len(PROVIDER)]
        audit.check(all(i.filename.startswith(prefix) for i in entries if not i.is_dir()),
                    'unexpected metadata root')
        unpack=root/'metadata';unpack.mkdir()
        for i in entries:
            if i.is_dir():continue
            audit.copy_member(z,i,unpack/i.filename[len(prefix):])
    report=audit.read(unpack/PROVIDER)
    audit.check(pinfile(unpack/PROVIDER)==cfg['metadata_member'] and report['source']==audit.SPEC
        and report['whole']['sha256']==audit.SPEC['artifact_sha256']
        and report['whole']['bytes']==audit.SPEC['artifact_bytes']
        and report['original_request']==audit.binding(audit.REQUEST.read_bytes()) and report['native_paid']==60689
        and report['preserved_previous_fees']==38349 and report['new_original_fees']==22340
        and set(report['appendices'])==set(APP)
        and all(pinfile(unpack/n)==pin for n,pin in report['appendices'].items())
        and all(pinfile(unpack/'native'/n)==pin for n,pin in report['native_roots'].items())
        and pinfile(unpack/'first-148-metadata-natural-failure.log')==dict(bytes=24171,sha256='81fb2d8d35e972befa5e10189236c0c5b8afa47b27ef42af8140d0ae24d7ca46')
        and audit.read(unpack/'source-and-previous-metadata-failure.json')['previous_metadata']['official_artifacts']==[]
        and report['science_performed_by_reader']==report['old_log_reads']==0,'different official metadata')
    audit.dump(root/'completed-metadata-receipt.json',dict(source=cfg['metadata_source'],receipt=receipt,member=cfg['metadata_member'],entries=len(index)))
    packed.unlink()
    return report


def disk(a):
    report=prepare(a)
    audit.check(os.environ.get('RUNNER_ENVIRONMENT')=='github-hosted' and Path.cwd().resolve()==Path(os.environ['GITHUB_WORKSPACE']).resolve(),
          'capacity management requires an isolated hosted runner and original checkout')
    root=Path.cwd().resolve()
    expected=report['expanded_bytes']
    audit.check(expected==sum(i['bytes'] for i in audit.read(a.administration/'complete-accepted148-original'/'metadata'/APP[0])) and expected>0,'different allocation size')
    need=expected+GROWTH+2*CACHE+5*GIB
    start=shutil.disk_usage(root).free
    protect=[root,Path(os.environ['RUNNER_TEMP']).resolve(),Path(sys.executable).resolve()]
    removed=[]
    for name in ('/usr/local/lib/android/sdk','/usr/share/dotnet','/opt/ghc','/usr/share/swift','/opt/hostedtoolcache/CodeQL',
                 '/usr/local/.ghcup','/usr/local/share/chromium','/opt/google/chrome'):
        if shutil.disk_usage(root).free>=need:break
        p=Path(name)
        if not p.is_dir() or p.is_symlink() or p.resolve()!=p or p.stat().st_dev!=root.stat().st_dev:continue
        audit.check(all(not x.is_relative_to(p) and not p.is_relative_to(x) for x in protect),'protected source or runtime')
        subprocess.run(['sudo','-n','/usr/bin/rm','-r','--one-file-system','--',name],check=True)
        removed.append(name)
    available=shutil.disk_usage(root).free
    audit.check(available>=need,'insufficient actual free space for entire child, growth, cache, and upload')
    a.receipt.parent.mkdir(parents=True,exist_ok=True)
    audit.dump(a.receipt,dict(before=start,after=available,needed=need,entire_child=expected,reserved_child_growth=GROWTH,
          cache_target_per_donor=CACHE,miscellaneous_and_upload=5*GIB,
          unneeded_preinstalled_toolchains_removed=removed,scientific_files_removed=0))


def restore(a):
    cfg=audit.read(a.provider);docs=a.administration/'complete-accepted148-original'/'metadata'
    report=audit.read(docs/PROVIDER)
    audit.check(pinfile(docs/PROVIDER)==cfg['metadata_member'] and report['source']==audit.SPEC,
                'different official report')
    archive_index,files,expected_headers,groups=[audit.read(docs/n) for n in APP]
    state=a.state;stage=state.with_name(state.name+'.receiving')
    audit.check(state.name=='r827-paid-state' and not state.exists() and not stage.exists(),'occupied destination')
    stage.mkdir()
    tag=report['whole']['strong_etag']
    spec=dict(audit.SPEC,strong_etag=tag);off=transport.verified_metadata(spec)
    transport.space(stage,report['expanded_bytes']+GROWTH+2*CACHE)
    actual={};headers={}
    with audit.OrderedOriginal(spec) as reader,ZipFile(reader) as z:
        inf=z.infolist()
        audit.check(audit.inventory(inf)==archive_index and len(inf)==report['central_members']
            and reader.directory.etag==tag and tag.startswith('"') and tag.endswith('"'),'different directory or strong ETag')
        reader.ordered()
        for row in sorted(inf,key=lambda i:i.header_offset):
            name=row.filename;dst=stage/name
            if row.is_dir():
                dst.mkdir(exist_ok=True,parents=True);continue
            signature=audit.copy_member(z,row,dst)
            audit.check(signature==files[name],'different native member '+name)
            actual[name]=signature
            if name.startswith('paid/'):
                header=original_paid_header(dst,audit.IDENTITY)
                audit.check(header==expected_headers[name] and name=='paid/'+header['canonical'],
                            'different native paid header '+name)
                headers[name]=header
        transfer=reader.verify()
    audit.check(actual==files and headers==expected_headers and len(headers)==60689 and
                all(transfer[k]==report['whole'][k] for k in ('bytes','sha256','strong_etag')),
                'different original material archive')
    result,charged=audit.analyze(stage,actual,headers,audit.read(audit.PRIOR))
    audit.check(audit.plain(result)==audit.plain(report['actual']) and audit.plain(charged)==audit.plain(groups),
                'native reconstruction disagrees with the independently authenticated provider')
    hist=stage/'previous-natural'/RUN;hist.mkdir(parents=True,exist_ok=False)
    for name in audit.ROOTS:shutil.copyfile(stage/name,hist/name)
    receipts=audit.read(stage/'input-identity.json')['settings']['receipts']
    donors=dict(meridian=a.meridian,cartesian=a.cartesian,angular=a.angular)
    audit.check(set(donors)==set(receipts) and all(pinfile(p/'completed-provider-receipt.json')['sha256']==receipts[r] for r,p in donors.items())
                and all(os.path.ismount(donors[r]/'paid') for r in ('cartesian','angular')),
                'different three physical ancestors')
    shutil.copyfile(a.provider,hist/'accepted-original-allocation.json')
    shutil.copyfile(a.capacity,hist/'measured-allocation-space.json')
    shutil.move(str(a.administration/'complete-accepted148-original'),str(hist/'complete-accepted-original-metadata'))
    shutil.copytree(a.administration,hist/'new-original-donor-administration')
    audit.dump(hist/'source-receipt.json',dict(source=off,whole=transfer,original_input=audit.IDENTITY,
        preserved_scientific_units=len(headers),accepted=1,accepted_q=result['accepted_step']['accepted'],
        exact_next=result['exact_next'],parent_deferred_inner_to_outer=result['terminal_deferred_inner_to_outer'],
        source_cost=report['native_roots']['cost.jsonl'],old_quarantine=result['quarantine_receipt'],
        new_scientific_units=0,physical_parents=receipts))
    stage.rename(state)


def main():
    parser=argparse.ArgumentParser();sub=parser.add_subparsers(dest='task',required=True)
    cap=sub.add_parser('capacity')
    for name in ('provider','receipt','administration'):cap.add_argument('--'+name,type=Path,required=True)
    rec=sub.add_parser('restore')
    for name in ('provider','state','meridian','cartesian','angular','administration','capacity'):
        rec.add_argument('--'+name,type=Path,required=True)
    a=parser.parse_args()
    audit.check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower(),
                'original authenticated source required')
    (disk if a.task=='capacity' else restore)(a)


if __name__=='__main__':main()
