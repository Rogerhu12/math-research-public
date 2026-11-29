"""Authenticate the actual official metadata, then restore one complete annulus without repeating scientific work."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import receive as fetch
from r827_r850_r852_complete_three_native_return_archives import (
    BASE, CASES, REPO, ROOTS, check, copy_member, dump, inventory, pin, plain, prefix_equal, read, receive,
)

GIB=1<<30
GROWTH=30*GIB
PARENTS={'meridian':'r827-original-r791','cartesian':'r827-original-r796','angular':'r827-original-r805',
         'speed':'r829-original-r827','axial':'r850-original-paid-axial'}


def allocation(a):
    cfg=CASES[a.case];desc=read(a.provider);req=BASE/cfg['request']
    check(desc['science']==cfg['source'] and desc['previous_request']==cfg['request_pin']==pin(req)
          and desc['original_terminal']==cfg['published']==pin(BASE/cfg['endpoint']) and
          desc['count']==cfg['previous']+cfg['new_saved'],'different actual completed input')
    return cfg,desc


def capacity(path,needed):
    root=Path.cwd().resolve()
    check(os.environ.get('MATERIAL_HOSTED_RUNNER_CLASS')=='github-hosted' and root==Path(os.environ['GITHUB_WORKSPACE']).resolve(),
          'capacity reclamation is confined to the original hosted runner')
    before=shutil.disk_usage(root).free;removed=[]
    protect=[root,Path(os.environ['RUNNER_TEMP']).resolve(),Path(sys.executable).resolve()]
    for n in ('/usr/local/lib/android/sdk','/usr/share/dotnet','/opt/ghc','/usr/share/swift','/opt/hostedtoolcache/CodeQL',
              '/usr/local/.ghcup','/usr/local/share/chromium','/opt/google/chrome'):
        if shutil.disk_usage(root).free>=needed:break
        p=Path(n)
        if p.is_symlink() or not p.is_dir() or p.resolve()!=p or p.stat().st_dev!=root.stat().st_dev:continue
        check(all(not x.is_relative_to(p) and not p.is_relative_to(x) for x in protect),'protected checkout or runtime')
        subprocess.run(['sudo','-n','/usr/bin/rm','-r','--one-file-system','--',n],check=True);removed.append(n)
    after=shutil.disk_usage(root).free
    dump(path,dict(before=before,after=after,needed=needed,reserved_scientific_growth=GROWTH,
                   removed_preinstalled=removed,removed_scientific_files=0))
    check(after>=needed,'insufficient measured space for native state, growth, transport, and donors')


def setup(a):
    cfg,desc=allocation(a);admin=a.administration
    admin.mkdir(parents=True,exist_ok=False)
    shutil.copyfile(a.provider,admin/'source-allocation.json')
    file=admin/'official-metadata.zip'
    transfer=fetch(desc['metadata'],file);dump(admin/'official-metadata-transfer.json',transfer)
    archive=admin/'official-metadata';archive.mkdir()
    with ZipFile(file) as z:
        ix=inventory(z.infolist())
        for e in z.infolist():
            if not e.is_dir():copy_member(z,e,archive/e.filename)
    file.unlink()
    name='complete-r'+a.case+'-native-and-frontier-provider.json'
    meta,=archive.rglob(name);report=read(meta)
    check(pin(meta)==desc['metadata_member'] and report['source']==cfg['source'] and
          report['native_paid']==desc['count'] and report['whole']['bytes']==cfg['source']['artifact_bytes'] and
          report['whole']['sha256']==cfg['source']['artifact_sha256'] and
          report['source_request']==cfg['request_pin'] and report['printed']==cfg['published'] and
          report['original']['current']==cfg['current'] and report['original']['accepted']==cfg['accepted'] and
          report['science_evaluations']==report['old_log_reads']==0 and
          all(pin(meta.parent/n)==v for n,v in report['appendices'].items()) and
          all(pin(meta.parent/'native'/n)==v for n,v in report['native_roots'].items()),'different complete metadata')
    public_pin=desc['published_metadata']
    public_file=Path(public_pin['path'])
    expected_path=BASE/('r'+a.case+'-actual'+str(cfg['count'])+'-complete-material-operand-metadata-20261129.json')
    check(public_file==expected_path and pin(public_file)=={k:public_pin[k] for k in ('bytes','sha256')},
          'different published complete metadata marker')
    published=read(public_file)
    for key in ('source','whole','source_request','printed','native_paid','native_roots','appendices','expanded_bytes','total_files'):
        check(plain(published[key])==plain(report[key]),'official provider differs from published marker at '+key)
    orig=report['original']
    for key,column in [('current','current'),('exact_next','exact_next'),('terminal_deferred','original_outer_to_inner'),
                       ('open_at_eof','open_at_eof'),('accepted','accepted')]:
        check(plain(published[key])==plain(orig[column]),'different original published frontier '+key)
    check(published['provider_member']==pin(meta) and published['scientific_evaluations']==0 and
          published['new_paid']==cfg['new_saved'] and published['new_leaves']==cfg['new_leaves'] and
          published['all_leaves']==orig['events']['saved_by_kind'][cfg['leaf']],'different published parent allocation')
    shutil.copyfile(public_file,admin/'published-full-metadata-marker.json')
    dump(admin/'verified-metadata-member.json',dict(path=meta.relative_to(admin).as_posix(),pin=pin(meta),directory=ix))
    # Three 1GiB immutable mount caches, or two 2GiB caches for R827. The R852
    # physical axial input also has its own 11.3GB bundle before restoration.
    extra=(17 if a.case=='852' else 0)*GIB
    required=report['expanded_bytes']+GROWTH+4*GIB+5*GIB+extra
    capacity(admin/'initial-hosted-allocation.json',required)


def restore(a):
    cfg,desc=allocation(a);admin=a.administration
    detail=read(admin/'verified-metadata-member.json');mp=admin/detail['path'];report=read(mp)
    check(pin(mp)==desc['metadata_member'] and report['source']==cfg['source'],'different received provider')
    case=cfg['case'];state=Path(case+'-paid-state')
    stage=state.with_name(state.name+('.receiving' if a.case=='827' else '.restoring'))
    check(not state.exists() and not stage.exists(),'occupied current native state')
    capacity(admin/'after-donors-hosted-allocation.json',report['expanded_bytes']+GROWTH+4*GIB+3*GIB)
    checkbase=admin/'current-archive-verification';checkbase.mkdir()
    verified=receive(a.case,checkbase,payload=stage,expected_tag=report['whole']['strong_etag'])
    check(verified['source']==cfg['source'] and verified['native_roots']==report['native_roots'] and
          verified['native_paid']==report['native_paid'] and verified['appendices']==report['appendices'] and
          verified['total_files']==report['total_files'] and verified['expanded_bytes']==report['expanded_bytes']
          and verified['whole']['sha256']==report['whole']['sha256'],'recovered original data differ from the independent metadata')
    repeated=read(checkbase/mp.name)
    check(plain(repeated['original'])==plain(report['original']) and repeated['totals_by_run']==report['totals_by_run'],
          'changed complete accounting, parent control, or continuation')
    donors=read(stage/'input-identity.json')['settings']['receipts']
    check(len(donors)==cfg['donors'] and all(pin(Path(PARENTS[k])/'completed-provider-receipt.json')['sha256']==v
                                            for k,v in donors.items()),'changed physical donor material')
    if a.case=='827':
        check(all(os.path.ismount(Path(PARENTS[k])/'paid') for k in ('cartesian','angular')),'missing original mounted donor')
    hist=stage/'previous-natural'/str(cfg['source']['run_id']);hist.mkdir(parents=True,exist_ok=False)
    for n in ROOTS:shutil.copyfile(stage/n,hist/n)
    shutil.copyfile(BASE/cfg['request'],hist/'source-request.json')
    shutil.copyfile(BASE/cfg['endpoint'],hist/'published-native.json')
    shutil.copyfile(a.provider,hist/'received-allocation.json')
    shutil.copytree(a.donor_administration,hist/'new-physical-donor-administration')
    # Incorporate the entire authenticated metadata artifact and all receipts.
    # Both systems hash the same independent appendices, so retain one copy.
    for n,p in report['appendices'].items():
        check(pin(checkbase/n)==p,'changed verified appendix before archival handoff')
        (checkbase/n).unlink()
    dest=hist/'complete-original-metadata'
    shutil.move(str(admin),str(dest))
    dump(hist/'exact-restart.json',dict(source=cfg['source'],native_root=report['native_roots'],
        source_request=cfg['request_pin'],metadata_allocation=desc['metadata'],provider_member=pin(dest/detail['path']),
        provider_path=(dest/detail['path']).relative_to(hist).as_posix(),whole=verified['whole'],saved=report['native_paid'],
        physical_donors=donors,accepted=cfg['accepted'],current=cfg['current'],
        next=verified['exact_next'],original_outer_to_inner=verified['terminal_deferred'],
        open_at_eof=verified['open_at_eof'],science_evaluations=0))
    stage.rename(state)


def guard(case,store,run):
    cfg=CASES[case];state=Path(cfg['case']+'-paid-state')
    hist=state/'previous-natural'/str(cfg['source']['run_id'])
    rec=read(hist/'exact-restart.json');meta=hist/rec['provider_path'];report=read(meta)
    check(pin(meta)==rec['provider_member'] and rec['saved']==report['native_paid']==cfg['previous']+cfg['new_saved'] and
          all(pin(state/n)==pin(hist/n)==p for n,p in rec['native_root'].items()) and
          rec['current']==cfg['current'] and rec['next']==read(state/'terminal.json')['next'],'different scientific starting checkpoint')
    # Finished natural allocations must discharge all entered parents. Any still-open
    # event requires a different transaction representation and is preserved verbatim.
    check(not rec['open_at_eof'],'open native transaction at EOF')
    expected=rec['original_outer_to_inner']+[[rec['next']['kind'],rec['next']['key']]]
    saved=set(read(meta.parent/'all-paid-native-headers.json'))
    entered=[];original=store.Paid.append
    def record(self,name,row):
        if name=='cost.jsonl' and row.get('event')=='start':
            kind,key=row['kind'],row['key']
            from hashlib import sha256
            member='paid/'+kind+'-'+sha256(plain([cfg['identity'],kind,key]).encode()).hexdigest()+'.npz'
            check(self.identity==cfg['identity'] and member not in saved,'different input or duplicate original charge')
            if len(entered)<len(expected):
                check(plain([kind,key])==plain(expected[len(entered)]),'different replay frame or first unpaid operand')
                entered.append(row)
                dump(hist/'verified-new-transaction-entry.json',entered)
        return original(self,name,row)
    store.Paid.append=record
    try:return run()
    finally:
        store.Paid.append=original
        prefix_equal(hist/'cost.jsonl',state/'cost.jsonl')
        dump(hist/'new-cost-boundary.json',dict(original=rec['native_root']['cost.jsonl'],observed=entered,
             expected=expected,bytes_after=(state/'cost.jsonl').stat().st_size))


def main():
    p=argparse.ArgumentParser();p.add_argument('action',choices=['metadata','restore'])
    p.add_argument('--case',choices=CASES,required=True);p.add_argument('--provider',type=Path,required=True)
    p.add_argument('--administration',type=Path,required=True);p.add_argument('--donor-administration',type=Path)
    a=p.parse_args()
    check(os.getenv('GITHUB_ACTIONS')=='true' and os.getenv('GITHUB_REPOSITORY','').lower()==REPO.lower(),
          'original hosted allocation required')
    if a.action=='metadata':setup(a)
    else:restore(a)


if __name__=='__main__':main()
