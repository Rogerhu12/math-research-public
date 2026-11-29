"""Full single-copy third native restore for the marked R811 or R850 annulus."""
import argparse
from collections import Counter
import hashlib
from importlib import import_module
import json
from pathlib import Path, PurePosixPath
import os
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
from zipfile import ZipFile

import completed_artifact_prefetch_20261128 as transport
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
from r850_read_second_complete_native_archive_and_costs import (
    binding, check, copy_member, digest, inventory, plain)

READERS = {
    'r811':'r811_read_third_complete_material_column_endpoint',
    'r850':'r850_read_third_complete_annulus_endpoint_and_costs'}
COUNTS = {'r811':112,'r850':220}
METADATA = {'r811':'complete-r811-112-original-provider.json','r850':'complete-r850-220-original-provider.json'}
GIB = 2**30


def write(path,data):
    path.write_bytes((plain(data)+'\n').encode())


def data_file(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def space_plan(a,src,spec):
    root=Path.cwd().resolve()
    check(root==Path(os.environ['GITHUB_WORKSPACE']).resolve(),'not the owned CI workspace')
    current=spec['original_uncompressed_bytes']
    n=2 if a.case=='r811' else 3
    # Includes old and current administrative manifests, R791, materializations
    # of the complete metadata ZIP, all per-donor cache bytes and extra handles.
    base=2*GIB
    remote=(n+2)*GIB
    growth=24*GIB
    upload=2*GIB
    need=current+base+remote+growth+upload
    inodes=spec['original_archive_members']+100000
    protected=[root,Path(os.environ['RUNNER_TEMP']).resolve(),Path(sys.executable).resolve()]
    before=shutil.disk_usage(root).free;removed=[]
    for name in ('/usr/local/lib/android/sdk','/usr/share/dotnet','/opt/ghc','/usr/share/swift',
                 '/opt/hostedtoolcache/CodeQL','/usr/local/.ghcup','/usr/local/share/chromium','/opt/google/chrome'):
        stat=os.statvfs(root)
        if shutil.disk_usage(root).free>=need and stat.f_favail>=inodes:break
        p=Path(name)
        if not p.is_dir() or p.is_symlink() or p.resolve()!=p or p.stat().st_dev!=root.stat().st_dev:continue
        check(all(not t.is_relative_to(p) and not p.is_relative_to(t) for t in protected),'protected runner directory')
        subprocess.run(['sudo','-n','/usr/bin/rm','-r','--one-file-system','--',name],check=True)
        removed.append(name)
    now=shutil.disk_usage(root).free
    stat=os.statvfs(root)
    check(now>=need and stat.f_favail>=inodes,'low hosted volume capacity for retained current state and growth')
    write(a.receipt,dict(source=src.SOURCE,available=now,required=need,available_inodes=stat.f_favail,
         required_inodes=inodes,before=before,current_native_bytes=current,
         original_documents_and_staging_reserve=base,source_cache_and_open_files_reserve=remote,
         science_growth_reserve=growth,upload_reserve=upload,removed_preinstalled_runner_tools=removed,
         original_checkpoints_removed=0,archive_strategy='ordered active ZIP; read-only immutable external donors'))


def verify_headers(root, files, ident):
    import numpy as np
    counts=Counter()
    with (root/'cost.jsonl').open('rb') as ledger:
        for line in ledger:
            r=json.loads(line)
            if r['event']!='saved':continue
            n='paid/'+r['file']
            with np.load(root/n,allow_pickle=False) as obj:
                meta=json.loads(obj['meta'].tobytes())
            check(plain(meta['semantic'])==plain([ident,r['kind'],r['key']]) and files[n][0]==r['bytes'],
                  'different retained header or fee '+n)
            counts[r['kind']]+=1
    return dict(counts)


def restore(a,src,spec,request):
    before=time.monotonic()
    root=a.state
    check(root.name==a.case+'-paid-state' and not root.exists() and not root.is_symlink(),'occupied scientific state')
    stage=root.with_name(root.name+'.restoring')
    stage.mkdir(exist_ok=False)
    with TemporaryDirectory(prefix='official-third-native-',dir=root.parent) as tmp:
        arc=Path(tmp)/'metadata.zip'
        debit=transport.receive(spec['metadata_allocation'],arc)
        with ZipFile(arc) as z:
            meta_index=inventory(z.infolist())
            hits=[v['name'] for v in meta_index if PurePosixPath(v['name']).name==METADATA[a.case]]
            check(len(hits)==1,'missing or ambiguous native receipt')
            raw=z.read(hits[0])
            check(binding(raw)==spec['metadata_member'],'different original provider member')
        rep=json.loads(raw)
    check(rep['source']==src.SOURCE and rep['source_request']==binding(request) and rep['exact_next']==src.NEXT
          and rep['original_uncompressed_bytes']==spec['original_uncompressed_bytes'] and rep['archive_members']==spec['original_archive_members'] and
          rep['accepted']==0 and not rep['full_source_zip_hash_recomputed'] and
          rep['old_logs_read']==rep['science_evaluations']==0,'different metadata content')
    official=dict(src.SOURCE,strong_etag=rep['strong_etag'])
    original=transport.verified_metadata(official)
    with OrderedOriginal(official) as reader,ZipFile(reader) as z:
        infos=z.infolist();idx=inventory(infos);iraw=plain(idx).encode()
        check(binding(iraw)==rep['inventory'] and len(infos)==rep['archive_members'] and
              sum(i.file_size for i in infos)==rep['original_uncompressed_bytes'] and
              digest(plain([n['name'] for n in idx]).encode())==rep['ordered_names_sha256'] and
              not any(i.flag_bits&1 for i in infos),'different complete original directory')
        room=transport.space(stage,rep['original_uncompressed_bytes']+6*GIB)
        reader.ordered();files={}
        for member in sorted(infos,key=lambda x:x.header_offset):
            dest=stage/member.filename
            if member.is_dir():dest.mkdir(parents=True,exist_ok=True);continue
            d=copy_member(z,member,dest)
            files[member.filename]=[d['bytes'],d['sha256']]
        transfer=reader.verify()
    check(transfer['sha256']==official['artifact_sha256'] and transfer['bytes']==official['artifact_bytes'],
          'whole original ZIP mismatch')
    check(all(files[n]==[d['bytes'],d['sha256']] for n,d in rep['documents'].items()),'different literal historical or active document')
    fixed=json.loads(Path(src.PROVIDER).read_bytes())
    end,counts,_=src.analyze(stage,idx,rep['documents'],fixed)
    costgroups=plain(counts.pop('groups')).encode()
    check(binding(costgroups)==rep['cost_groups'] and counts==rep['counts'],'different recovered fee/frontier account')
    old=json.loads((stage/src.PRE/'all-original-member-hashes.json').read_bytes())
    prior_paid={n:d for n,d in old.items() if n.startswith('paid/') and n.endswith('.npz')}
    check(len(prior_paid)==rep['previous_paid'] and all(files[n]==d for n,d in prior_paid.items()),
          'a previously paid native array differs from its full original SHA')
    headers=verify_headers(stage,files,src.IDENT)
    check(headers==counts['saved_by_kind'],'recovered semantic headers and entire saved ledger disagree')
    inp=json.loads((stage/'input-identity.json').read_bytes())
    deps={'R791':a.meridian,'R796':a.cartesian,'R805':a.angular} if a.case=='r811' else {
          'meridian':a.meridian,'cartesian':a.cartesian,'angular':a.angular,'speed':a.speed}
    for origin,source in deps.items():
        check(source is not None and data_file(source/'completed-provider-receipt.json')==inp['settings']['receipts'][origin],
              'different inherited donor '+origin)
    h=stage/'previous-natural'/str(src.SOURCE['run_id']);h.mkdir(parents=True,exist_ok=False)
    for n in src.ROOTS:shutil.copyfile(stage/n,h/n)
    (h/'official-metadata-provider.json').write_bytes(raw)
    (h/'all-original-cost-groups.json').write_bytes(costgroups)
    (h/'complete-original-member-index.json').write_bytes(iraw)
    (h/'actual-original-request.json').write_bytes(request)
    write(h/'all-original-member-hashes.json',files)
    shutil.copyfile(a.provider,h/'completed-source-and-metadata.json')
    shutil.copyfile(a.capacity_receipt,h/'runner-allocation-space.json')
    shutil.copyfile(a.bootstrap,h/'new-upload-bootstrap.json')
    shutil.copytree(a.ancestor_state,h/'new-ancestor-administration')
    result=dict(source=original,verified_whole_zip=transfer,original_metadata=debit,source_request=binding(request),
                verified_original_headers=sum(headers.values()),archived_fees=counts['events'],
                total_paid_leaves=rep['total_leaves'],source_frontier=src.NEXT,
                current=end['current']['q'],old_science_evaluations=0,old_logs_read=0,space=room,
                elapsed=time.monotonic()-before)
    write(h/'restored-checkpoint-receipt.json',result)
    stage.rename(root)
    transport.emit(result)


def main():
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower(),
          'public original-byte restore only')
    p=argparse.ArgumentParser();p.add_argument('--case',choices=tuple(READERS),required=True)
    p.add_argument('--provider',type=Path,required=True)
    sub=p.add_subparsers(dest='action',required=True)
    cap=sub.add_parser('capacity');cap.add_argument('--receipt',type=Path,required=True)
    r=sub.add_parser('restore')
    for n in ('state','meridian','cartesian','angular','speed','bootstrap','ancestor-state','capacity-receipt'):
        r.add_argument('--'+n,required=n!='speed',type=Path)
    a=p.parse_args()
    src=import_module(READERS[a.case]);spec=json.loads(a.provider.read_bytes())
    req=Path(src.REQUEST).read_bytes()
    check(spec['source']==src.SOURCE and binding(req)==spec['actual_request'] and
          len(json.loads(req)['source_sha256'])==COUNTS[a.case] and
          data_file(Path(src.PROVIDER))==json.loads(req)['source_sha256'][src.PROVIDER],
          'different actual prior source/bindings')
    if a.action=='capacity':
        space_plan(a,src,spec)
    else:
        restore(a,src,spec,req)


if __name__=='__main__':
    main()
