"""Receive the complete five-accepted R805 checkpoint and its live leaf operands."""
import argparse
import ast
from collections import Counter
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import struct
import subprocess
import sys
import tempfile
from types import FunctionType
from zipfile import ZipFile

import r805_restore_third_accepted_householder_merge as prior

require, plain, digest = prior.require, prior.plain, prior.digest
GIB = 2**30
ORIGINAL = (46246018695, 141293231383, 'fb42b774a0c58ac14b612f723488d5164b6bef48',
            15306896741, 79766224370, '7790b6bb1d498e85ca1ac7835683053e850fea83549a452bf1b9d3ac8cf1ae61')
META = (46255544558, 141323198267, '08926845420d9f48edff82f39fe56682a8de989e',
        15307402919, 10895874, 'b4101cd91d4d583e35ed11c59b2f2c4fda5625eb431fa266154084338b9eb72e')
FIELDS = ('run_id','job_id','head_sha','artifact_id','artifact_bytes','artifact_sha256')
Q = dict(dtype='<f8', shape=[3250], sha256='1c81db8d261c19532bdd2c1274c9961ce50b10717e6bf2f697586c0a1658ba0a')
NEXT = dict(kind='r805_entire_new_two_half_householder_leaf',run='46246018695-1',
            key=[1.0,5,1,'train',1,Q,2303136,3250,6,55,666,672,110,165])
ARCHIVES = (46213772494, 46216107431, 46222193173)
PRE = 'previous-natural/46222193173/'


def get_provider(path):
    obj=json.loads(path.read_bytes())
    orig=obj['original'];spec=orig['source'];meta=obj['official_metadata']
    require(tuple(spec[k] for k in FIELDS)==ORIGINAL and tuple(meta[k] for k in FIELDS)==META and
            spec['naturally_completed_at']=='2026-11-29T10:33:11Z' and
            meta['naturally_completed_at']=='2026-11-29T11:06:17Z' and
            orig['archive_members']==28444 and orig['uncompressed_bytes']==80020910677 and
            orig['identity']==prior.IDENTITY and plain(orig['next'])==plain(NEXT) and
            orig['official_provider_digest_verified'] and not orig['whole_zip_sha256_recomputed'] and
            orig['old_log_reads']==orig['scientific_evaluations']==0 and
            orig['provider_member']==dict(bytes=12228,sha256='a9081931e7a6ee78c7d4a2db124cdfd29f3258ad3c79dc300f0986f36783715a'),
            'Different natural checkpoints or metadata.')
    return orig,meta


def actual_metadata(orig,meta,admin):
    with tempfile.TemporaryDirectory(prefix='actual-metadata-',dir=admin) as tmp:
        src=Path(tmp)/'original.zip'
        debit=prior.transport.receive(meta,src)
        with ZipFile(src) as z:
            names=[e for e in z.infolist() if PurePosixPath(e.filename).name=='complete-r805-paid5-native-provider.json']
            require(len(names)==1,'Ambiguous completed native metadata.')
            raw=z.read(names[0])
    member=dict(bytes=len(raw),sha256=digest(raw))
    expected={k:v for k,v in orig.items() if k!='provider_member'}
    require(raw.endswith(b'\n') and member==orig['provider_member'] and
            plain(json.loads(raw))==plain(expected),'Different official native metadata member.')
    (admin/'official-complete-r805-paid5-native-provider.json').write_bytes(raw)
    prior.write(admin/'official-metadata-transport.json',dict(whole=debit,member=member,name=names[0].filename))


def reserve(orig,admin):
    root=Path(os.environ['GITHUB_WORKSPACE']).resolve()
    require(Path.cwd().resolve()==root and os.environ.get('R805_RUNNER_ENVIRONMENT')=='github-hosted' and
            os.environ.get('RUNNER_OS')=='Linux','Only the disposable hosted Linux workspace may be prepared.')
    free=lambda:shutil.disk_usage(root).free
    scratch=Path(os.environ['RUNNER_TEMP']).resolve()
    tag=os.environ['GITHUB_RUN_ID']+'-'+os.environ['GITHUB_RUN_ATTEMPT']
    require(all(s.isdecimal() for s in tag.split('-')),'Invalid public runner tag.')
    alt=Path('/mnt');before=free()
    separate=(alt.is_dir() and alt.resolve()==alt and alt.stat().st_dev!=root.stat().st_dev and
              shutil.disk_usage(alt).free>=21523247952+4*GIB)
    if separate:
        area=alt/('r805-original-five-'+tag)
        require(not area.exists() and not area.is_symlink(),'Secondary volume location occupied.')
        subprocess.run(['sudo','-n','/usr/bin/install','-d','-m','0700','-o',str(os.getuid()),
                        '-g',str(os.getgid()),str(area)],check=True)
        cache=area/'snapshot';donor=area/'cartesian'
    else:
        area=scratch if scratch.stat().st_dev==root.stat().st_dev else root
        cache=area/('r805-r796-original-five-'+tag);donor=root/'r805-original-r796'
    require(not cache.exists() and not donor.exists(),'Existing donor staging destination.')
    minimum=orig['uncompressed_bytes']+(0 if separate else 21523247952)+256*2**20+8*GIB
    preferred=minimum+24*GIB
    released=[]
    protected=(root,scratch,Path(sys.executable).resolve())
    for label in ('/usr/local/lib/android/sdk','/usr/share/dotnet','/opt/ghc','/usr/share/swift',
                  '/opt/hostedtoolcache/CodeQL','/usr/local/.ghcup','/usr/local/share/chromium','/opt/google/chrome'):
        if free()>=preferred:break
        p=Path(label)
        if not p.is_dir() or p.is_symlink() or p.resolve()!=p or p.stat().st_dev!=root.stat().st_dev:continue
        require(all(not a.is_relative_to(p) and not p.is_relative_to(a) for a in protected),
                'Hosted toolchain overlaps a protected location.')
        was=free()
        subprocess.run(['sudo','-n','/usr/bin/rm','-r','--one-file-system','--',label],check=True)
        released.append(dict(path=label,before=was,after=free()))
    rec=dict(initial_free=before,actual_free=free(),minimum=minimum,preferred=preferred,
             secondary=separate,donor_directory=str(donor),cache_directory=str(cache),
             workspace_device=root.stat().st_dev,donor_device=donor.parent.stat().st_dev,
             donor_free=shutil.disk_usage(donor.parent).free,packages=released,research_files_removed=0)
    prior.write(admin/'r805-native-capacity.json',rec)
    require(rec['actual_free']>=minimum,'Insufficient checked single-copy output, donors and research reserve.')
    with Path(os.environ['GITHUB_OUTPUT']).open('a') as f:
        print('cache='+str(cache),file=f);print('donor='+str(donor),file=f)


def semantic(path):
    """Read the native uint8 meta.npy envelope without executing scientific imports."""
    with ZipFile(path) as z:
        raw=z.read('meta.npy')
    require(raw[:6]==b'\x93NUMPY' and raw[6:8] in (b'\x01\x00',b'\x02\x00',b'\x03\x00'),'Invalid native NPY header.')
    nbytes=2 if raw[6]==1 else 4
    start=8+nbytes
    hlen=int.from_bytes(raw[8:start],'little')
    require(start+hlen<=len(raw) and hlen<=2**20,'Incomplete NPY header.')
    h=ast.literal_eval(raw[start:start+hlen].decode('ascii').strip())
    payload=raw[start+hlen:]
    require(h['descr']=='|u1' and h['shape']==(len(payload),) and h['fortran_order'] is False,
            'Unexpected semantic payload type.')
    return json.loads(payload)['semantic']


def verify_state(temp,hashes,orig,admin):
    def rd(name):return json.loads((temp/name).read_bytes())
    def member(kind,key):return 'paid/'+kind+'-'+digest(plain([prior.IDENTITY,kind,key]).encode())+'.npz'
    inp=rd('input-identity.json');st=rd('continuation.json');end=rd('terminal.json')
    current=end['current'];raw=(temp/'terminal.json').read_bytes()
    require(raw.endswith(b'\n') and hashes['terminal.json']==[4101,'6dabe9fcfdb9703b4821171d7e1019b50a1820b65c0eb5559a5acd3d6a57eb82'] and
            digest(plain(inp).encode())==prior.IDENTITY==end['input_identity'] and end['run']==NEXT['run'] and
            end['accepted']==st['accepted']==5 and end['current']==st['current']==orig['current'] and
            current['q']==Q and end['error'] is None and end['phase_index']==st['index']==0 and
            end['records']==st['records']==[] and st['iteration']==current['iteration']==5 and
            st['degree']==5 and st['phase_order'][0]==1.0 and not current['finite_fit'] and
            end['reason']=='wall_clock_with_exact_next_unpaid_operation' and plain(end['active_operation'])==plain(NEXT) and
            digest(struct.pack('<3250d',*st['q']))==Q['sha256'],'Different R805 field or finite frontier.')
    scripts=Path(__file__).resolve().parent
    require(all(Path(n).name==n and prior.sha_file(scripts/n)==h for n,h in inp['sha256'].items()),
            'Changed original scientific source.')
    for name,root in [('R791','r805-original-r791'),('R796','r805-original-r796')]:
        require(prior.sha_file(Path(root)/'completed-provider-receipt.json')==inp['settings']['receipts'][name],
                'Different original donor '+name)
    require(all(hashes[k]==[v['bytes'],v['sha256']] for k,v in orig['native_documents'].items()),
            'A native document differs from the official range-read original.')
    for run in ARCHIVES:
        require(all(f'previous-natural/{run}/{key}' in hashes for key in prior.ROOTS),'Missing historical root document.')
        name=f'previous-natural/{run}/cost.jsonl'
        expected=orig['previous_complete_journal_prefixes'][name]
        require(hashes[name]==[expected['bytes'],expected['sha256']],'Different historical prefix pin.')
        with (temp/name).open('rb') as a,(temp/'cost.jsonl').open('rb') as b:
            for chunk in iter(lambda:a.read(2**20),b''):
                require(chunk==b.read(len(chunk)),'Earlier R805 journal is not a literal prefix.')
    historical=rd(PRE+'all-original-member-hashes.json')
    oldpaid={k:v for k,v in historical.items() if k.startswith('paid/')}
    require(len(oldpaid)==20880 and all(hashes.get(k)==v for k,v in oldpaid.items()),
            'An already-paid checkpoint payload changed.')
    events=Counter();fresh=Counter();by_kind=Counter();seen=set()
    with (temp/'cost.jsonl').open('rb') as rows:
        for line in rows:
            row=json.loads(line);event=row['event'];events[event]+=1
            if row['run']==NEXT['run']:fresh[event,row['kind']]+=1
            if event!='saved':continue
            n=member(row['kind'],row['key'])
            require(n=='paid/'+row['file'] and n not in seen and hashes[n][0]==row['bytes'] and
                    plain(semantic(temp/n))==plain([prior.IDENTITY,row['kind'],row['key']]),
                    'Invalid native semantic array '+n)
            seen.add(n);by_kind[row['kind']]+=1
    expected=orig['costs']
    require(events=={'saved':28401,'start':28402,'failed':1}==expected['events'] and
            dict(by_kind)==expected['saved_by_kind'] and
            fresh==Counter({(e,k):v for e,z in expected['this_run'].items() for k,v in z.items()}) and
            seen=={n for n in hashes if n.startswith('paid/')} and member(NEXT['kind'],NEXT['key'])==expected['exact_unpaid_member']
            and expected['exact_unpaid_member'] not in seen,'Different entire ledger or pending leaf.')
    tile=member('r805_all_original_and_unrestricted_material_jacobian_rows',NEXT['key'])
    require(tile in seen and (admin/'administrative-input').is_dir(),'Missing already-paid native CSR operand or donor receipts.')
    return dict(accepted=5,current_q=Q,exact_next=NEXT,retained_input_tile=[tile,hashes[tile]],
                all_semantic_native_receipts=len(seen),previous_paid_rechecked=len(oldpaid),
                events=dict(events),previous_literal_prefixes=orig['previous_complete_journal_prefixes'])


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and
            os.environ.get('GITHUB_REPOSITORY','').lower()==prior.transport.REPO.lower(),'Public byte transport only.')
    p=argparse.ArgumentParser();p.add_argument('mode',choices=('reserve','restore'))
    p.add_argument('--provider',type=Path,required=True);p.add_argument('--state',type=Path,default=Path('r805-paid-state'))
    p.add_argument('--administration',type=Path,required=True);args=p.parse_args()
    orig,meta=get_provider(args.provider);admin=args.administration
    if args.mode=='reserve':
        admin.mkdir(parents=True,exist_ok=False)
        reserve(orig,admin);return
    actual_metadata(orig,meta,admin)
    # Reuse the exact original eight-stream full-ZIP decoder and semantic-file hardlink
    # policy. Its only injected dependencies are the actual checkpoint id and verifier.
    layout=dict(orig,documents=orig['native_documents'],complete_original_member_index_sha256=orig['ordered_names_sha256'],
                native_full_index_file=orig['original_directory'])
    code=prior.restore
    restore=FunctionType(code.__code__,dict(code.__globals__,ORIGINAL=ORIGINAL,verify_state=verify_state),code.__name__)
    restore(layout,dict(orig['source'],strong_etag=orig['strong_etag']),args.state,admin)


if __name__=='__main__':main()
