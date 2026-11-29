"""Receive the complete R805 third accepted native checkpoint and continue its original merge."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
import time
import zipfile

import completed_artifact_prefetch_20261128 as transport
from r760_completed_paid23_prefetch import checked_member
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal, CHUNK, sha_file, write


require, plain, digest = transport.require, transport.plain, transport.digest
ORIGINAL = (46222193173, 141219185063, 'e65c3c11172ac3a00c582b4a87820bdc66d5b56d',
            15303010242, 55891259231, '5ac00b401fd063d9f56c922ba0c0adffa58b6683e23af4b2da3726aac56999d6')
IDENTITY = 'd69eae2dad45cb74890b24ffbd8bc53e16b8e51069d95d73edca7381a9a2eebf'
Q = dict(dtype='<f8',shape=[3250],sha256='4c5001fdc870421722ab682c9aa5153143e4bd3bdd40779b4e497e3347b55b66')
NEXT = dict(run='46222193173-1',kind='r805_new_two_half_augmented_householder_merge',
            key=[1.0,5,1,'train',1,Q,2303136,3250,6,55,884,885,886])
ROOTS = ('continuation.json','terminal.json','cost.jsonl','input-identity.json')
PREFIXES = [(179049,'b0c092bb91ce667d6714bb5e57ffcbd4f3d6cfc90e615f41ff60e1b27dbbb062'),
            (9507886,'29327068fefc7fc377ea8674e4de2f67d412058534d079bf82b1b88e62f50e55')]


def source(path):
    orig=json.loads(path.read_bytes())['original']
    spec=orig['source'];keys=('run_id','job_id','head_sha','artifact_id','artifact_bytes','artifact_sha256')
    require(tuple(spec[n] for n in keys)==ORIGINAL and orig['natural_job_completed_at']=='2026-11-29T08:27:47Z'
            and spec['expected_conclusion']=='success' and orig['scientific_evaluations']==orig['old_log_requests']==0
            and orig['full_zip_sha256_recomputed'] is False and orig['provider_digest_verified'] is True,
            'Different completed source or metadata coverage.')
    require(orig['strong_etag'].startswith('"') and orig['strong_etag'].endswith('"')
            and set(ROOTS)<=set(orig['documents']),'Missing original index, ETag or native roots.')
    return orig,dict(spec,naturally_completed_at=orig['natural_job_completed_at'],strong_etag=orig['strong_etag'])


def reserve(orig, receipt):
    workspace=Path(os.environ['GITHUB_WORKSPACE']).resolve()
    free=lambda:shutil.disk_usage(workspace).free
    # Actual R796 payload size, a conservative R791 allowance, historic roots
    # and manifests, six GiB scientific reserve and two GiB filesystem reserve.
    require(os.environ.get('R805_RUNNER_ENVIRONMENT')=='github-hosted' and os.environ.get('RUNNER_OS')=='Linux',
            'Removing unused image toolchains is restricted to the disposable hosted Linux runner.')
    before=free();released=[]
    run_id=os.environ['GITHUB_RUN_ID'];attempt=os.environ['GITHUB_RUN_ATTEMPT']
    require(run_id.isdigit() and attempt.isdigit(),'Different public runner identity.')
    scratch=Path(os.environ['RUNNER_TEMP']).resolve()
    other=Path('/mnt')
    independent=(other.is_dir() and other.resolve()==other and
                 other.stat().st_dev!=workspace.stat().st_dev and
                 shutil.disk_usage(other).free>=21523247952+4*2**30 and os.access(other,os.W_OK|os.X_OK))
    # The native decoder frees each verified transfer payload while unwrapping
    # it. On a genuine separate writable volume both sides of this operation
    # belong there. Expose the completed donor through its original read path.
    if independent:
        area=Path(tempfile.mkdtemp(prefix='r805-r796-'+run_id+'-'+attempt+'-',dir=other))
        cache=area/'snapshot';donor=area/'cartesian'
    else:
        area=scratch if scratch.stat().st_dev==workspace.stat().st_dev else workspace
        cache=area/('r805-r796-snapshot-'+run_id+'-'+attempt);donor=workspace/'r805-original-r796'
    require(not cache.exists() and not donor.exists(),'Occupied donor destination.')
    hard=orig['uncompressed_bytes']+(0 if independent else 21523247952)+256*2**20+8*2**30
    preferred=hard+24*2**30
    protect=[workspace,Path(os.environ['RUNNER_TEMP']).resolve(),Path(sys.executable).resolve()]
    for label in ('/usr/local/lib/android/sdk','/usr/share/dotnet','/opt/ghc','/usr/share/swift'):
        if free()>=preferred:break
        p=Path(label)
        if not p.is_dir() or p.is_symlink() or p.resolve()!=p:continue
        require(all(p!=a and a not in p.parents and p not in a.parents for a in protect),'Overlapping runner package.')
        old=free()
        subprocess.run(['sudo','-n','/usr/bin/rm','-r','--one-file-system','--',label],check=True)
        released.append(dict(hosted_image_package=label,before=old,after=free()))
    data=dict(before=before,actual_free=free(),minimum=hard,preferred=preferred,
              full_native_bytes=orig['uncompressed_bytes'],released=released,scientific_evaluations=0,
              separate_volume=independent,cartesian_directory=str(donor),cache_directory=str(cache),
              donor_device=donor.parent.stat().st_dev,workspace_device=workspace.stat().st_dev,
              donor_volume_free=shutil.disk_usage(donor.parent).free)
    write(receipt,data)
    require(data['actual_free']>=hard,'Insufficient space for complete native donors and research reserve.')
    with Path(os.environ['GITHUB_OUTPUT']).open('a') as out:
        print('cache='+str(cache),file=out);print('donor='+str(donor),file=out)


def verify_state(temp, hashes, orig, ancestors):
    def read(name):return json.loads((temp/name).read_bytes())
    inp=read('input-identity.json');st=read('continuation.json');term=read('terminal.json')
    literal=(temp/'terminal.json').read_bytes()
    require(len(literal)==4103 and literal.endswith(b'\n') and digest(literal[:-1])==
            '99a786b9bc1140dd345df95fe87b6ec7c2a5e9ec11c2e857db6a1591408828b2','Different literal natural R805 terminal.')
    require(digest(plain(inp).encode())==IDENTITY==term['input_identity'] and term['run']==NEXT['run']
            and term['error'] is None and term['reason']=='wall_clock_with_exact_next_unpaid_operation'
            and term['checked_geometry_count']==0 and term['current']==st['current'] and st['current']['finite_fit'] is False
            and term['accepted']==st['accepted']==3 and st['index']==term['phase_index']==0
            and st['degree']==5 and st['iteration']==3 and st['phase_order'][0]==1.0 and st['records']==term['records']==[]
            and plain(term['active_operation'])==plain(NEXT) and term['current']['q']==Q
            and digest(struct.pack('<3250d',*st['q']))==Q['sha256'],'Different R805 scientific field or frontier.')
    scripts=Path(__file__).resolve().parent
    require(all(Path(n).name==n and sha_file(scripts/n)==h for n,h in inp['sha256'].items()),
            'Original scientific bindings differ.')
    for lab,folder in [('R791','r805-original-r791'),('R796','r805-original-r796')]:
        require(sha_file(Path(folder)/'completed-provider-receipt.json')==inp['settings']['receipts'][lab],
                'Different original material '+lab)
    for n,d in orig['documents'].items():
        require(hashes.get(n)==[d['bytes'],d['sha256']],'Different retained original document '+n)
    for a in (46213772494,46216107431):
        require(all(f'previous-natural/{a}/{n}' in hashes for n in ROOTS),'Missing original ancestor checkpoint.')
    with (temp/'cost.jsonl').open('rb') as stream:
        for count,h in PREFIXES:
            stream.seek(0);require(digest(stream.read(count))==h,'Different historical cumulative ledger prefix.')
    paid=set();events=Counter();fresh=Counter();leaves=[]
    base=NEXT['key'][:-3]
    def member(kind,key):
        return 'paid/'+kind+'-'+digest(plain([IDENTITY,kind,key]).encode())+'.npz'
    with (temp/'cost.jsonl').open('rb') as stream:
        for line in stream:
            row=json.loads(line);ev=row['event'];events[ev]+=1
            if row['run']==NEXT['run']:fresh[ev]+=1
            if ev!='saved':continue
            kind,key=row['kind'],row['key'];name=member(kind,key)
            require(name=='paid/'+row['file'] and name not in paid and hashes[name][0]==row['bytes'],
                    'Missing, duplicated or different native scientific receipt.')
            paid.add(name)
            if kind=='r805_entire_new_two_half_householder_leaf' and len(key)==len(base)+4 and plain(key[:-4])==plain(base):
                lo,hi,left,right=key[-4:];leaves.append((lo,left,hi,right,name))
    require(events=={'saved':20880,'start':20881,'failed':1} and fresh=={'saved':10439,'start':10439}
            and paid=={n for n in hashes if n.startswith('paid/')}
            and member(NEXT['kind'],NEXT['key']) not in paid,'Different cumulative coverage or an already-paid target.')
    leaves.sort()
    require(len(leaves)>=886 and len({(a,b) for a,b,_,_,_ in leaves})==len(leaves),
            'Incomplete original first-level Householder layout.')
    require(ancestors.is_dir() and (ancestors/'administrative-input').is_dir(),'Current real donor receipts missing.')
    return dict(events=dict(events),fresh=dict(fresh),accepted=3,current_q=Q,next=NEXT,
                original_actual_leaf_operands=[[i,*leaves[i],hashes[leaves[i][-1]]] for i in (884,885)],
                current_phase_leaf_count=len(leaves),previous_literal_cost_prefixes=PREFIXES)


def restore(orig,spec,state,administration):
    start=time.monotonic();official=transport.verified_metadata(spec)
    tmp=state.with_name(state.name+'.receiving')
    require(not state.exists() and not tmp.exists(),'Ambiguous destination before byte recovery.')
    tmp.mkdir(parents=True)
    disk=transport.space(tmp,orig['uncompressed_bytes']+6*2**30)
    hashes={};same={};linked=0;reused=0
    original_donor=Path('r805-original-r796')
    old_npz=json.loads((original_donor/'staged-member-sha256.json').read_bytes())
    if original_donor.stat().st_dev==tmp.stat().st_dev:
        for n,(sz,sha) in old_npz.items():
            if n.startswith('paid/') and n.endswith('.npz'):
                same[sz,sha]=original_donor/n
    with OrderedOriginal(spec) as raw,zipfile.ZipFile(raw) as archive:
        infos=archive.infolist();names=[i.filename for i in infos]
        for v in infos:checked_member(v)
        require(len(names)==len(set(names))==orig['archive_members'] and
                sum(v.file_size for v in infos)==orig['uncompressed_bytes'] and
                digest(plain(names).encode())==orig['complete_original_member_index_sha256'],'Different full native layout.')
        summary=[dict(name=i.filename,bytes=i.file_size,compressed=i.compress_size,CRC32=i.CRC,
                      local_header=i.header_offset,method=i.compress_type) for i in infos]
        index=plain(summary).encode()
        pin=orig['native_full_index_file']
        require(len(index)==pin['bytes'] and digest(index)==pin['sha256'],'Different complete original index.')
        raw.ordered()
        for item in sorted(infos,key=lambda i:i.header_offset):
            dst=tmp/item.filename
            if item.is_dir():dst.mkdir(parents=True,exist_ok=True);continue
            dst.parent.mkdir(parents=True,exist_ok=True)
            h=hashlib.sha256();size=0
            with archive.open(item) as src,dst.open('xb') as out:
                for block in iter(lambda:src.read(CHUNK),b''):
                    out.write(block);h.update(block);size+=len(block)
            require(size==item.file_size,'Incomplete native member '+item.filename)
            sha=h.hexdigest();hashes[item.filename]=[size,sha]
            if item.filename.startswith('paid/') and item.filename.endswith('.npz'):
                # The paid store creates new semantic filenames atomically.
                # Only immutable payloads may share inodes. Current JSON and
                # administrative roots must retain their independent copies.
                prior=same.get((size,sha))
                if prior is None:same[size,sha]=dst
                else:
                    with prior.open('rb') as a,dst.open('rb') as b:
                        while True:
                            left=a.read(CHUNK);right=b.read(CHUNK)
                            require(left==right,'Different bytes for equal size and SHA.')
                            if not left:break
                    link=dst.with_name(dst.name+'.verified-link')
                    os.link(prior,link);os.replace(link,dst);linked+=1;reused+=size
        whole=raw.verify()
    audit=verify_state(tmp,hashes,orig,administration)
    history=tmp/'previous-natural'/str(ORIGINAL[0]);history.mkdir(parents=True,exist_ok=False)
    for n in ROOTS:shutil.copyfile(tmp/n,history/n)
    (history/'complete-original-member-index.json').write_bytes(index)
    write(history/'all-original-member-hashes.json',hashes)
    shutil.copytree(administration,history/'current-donor-administration')
    report=dict(provider=official,original_all_bytes=whole,full_member_count=len(infos),restored_bytes=orig['uncompressed_bytes'],
                native=audit,capacity=disk,immutable_identical_payload_links=linked,
                shared_immutable_bytes=reused,free_bytes_before_science=shutil.disk_usage(tmp).free,administrative_seconds=time.monotonic()-start,old_log_requests=0,
                scientific_evaluations=0,scientific_input=IDENTITY)
    write(history/'original-checkpoint-receipt.json',report)
    tmp.rename(state);transport.emit(report)


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower(),
            'Use the public R805 native allocation.')
    p=argparse.ArgumentParser();p.add_argument('mode',choices=('reserve','restore'))
    p.add_argument('--provider',type=Path,required=True);p.add_argument('--state',type=Path,default=Path('r805-paid-state'))
    p.add_argument('--administration',type=Path,required=True);args=p.parse_args()
    orig,spec=source(args.provider)
    if args.mode=='reserve':
        args.administration.mkdir(parents=True,exist_ok=True)
        reserve(orig,args.administration/'r805-native-capacity.json')
    else:restore(orig,spec,args.state,args.administration)


if __name__=='__main__':main()
