"""Restore R765 at 76 acceptances with original bytes on demand and a self-contained output."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from zipfile import ZipFile
from completed_artifact_prefetch_20261128 import receive, require, space
from r754_ranged_zip import RangedArchive
from r765_receive_complete_natural_paid76 import FIRST, ID, NESTED, NEXT, REQUEST, ROOTS, SAVED_Q, SPEC, q_id
from r765_receive_eight_original_material_donor_segments import restore_donors
from r827_r829_complete_natural_records import binding, copy_member, digest, inventory, plain
from visible_verified_read_only_paid_zip import atomic_json

GIB=2**30
HIST='previous-natural/46254744174'
ADMIN='r765-seventy-six-administration'
STATE='r765-paid-state'
RESERVE='private-empty-seal-reserve.bin'
EXTERNAL={'R760_original_paid9':'r760','R750_parent':'r750'}


def filepin(p):
    with p.open('rb') as fp:return dict(bytes=p.stat().st_size,sha256=hashlib.file_digest(fp,'sha256').hexdigest())


def reserve_room(base,needed):
    work=Path(os.environ['GITHUB_WORKSPACE']).resolve()
    protected=[work,Path(os.environ['RUNNER_TEMP']).resolve(),Path(sys.executable).resolve()]
    require(os.environ.get('R765_RUNNER_ENVIRONMENT')=='github-hosted' and os.environ.get('RUNNER_OS')=='Linux',
            'ephemeral public Linux runner required')
    before=shutil.disk_usage(work).free;removed=[]
    for name in ('/usr/local/lib/android/sdk','/usr/share/dotnet','/opt/ghc','/usr/share/swift',
                 '/opt/hostedtoolcache/CodeQL','/usr/local/.ghcup','/usr/local/share/chromium','/opt/google/chrome'):
        free=shutil.disk_usage(work).free
        if free>=needed+2*GIB:break
        path=Path(name)
        if not path.is_dir() or path.is_symlink() or path.resolve()!=path:continue
        require(all(path!=p and path not in p.parents and p not in path.parents for p in protected),
                'disposable tool path overlaps a current scientific input')
        subprocess.run(['sudo','-n','/usr/bin/rm','-r','--one-file-system','--',name],check=True)
        removed.append(dict(name=name,before=free,after=shutil.disk_usage(work).free))
    atomic_json(base/'measured-capacity.json',dict(before=before,after=shutil.disk_usage(work).free,
                removed_hosted_tool_directories=removed,main_historical_zip_bytes_on_disk=0,
                whole_historical_reference_bytes=SPEC['artifact_bytes'],required_new_bytes=needed))
    space(work,needed)


def check_pilots(spec,base):
    def arrive(which,expected):
        path=base/(which+'.zip')
        transfer=receive(spec[which],path);atomic_json(base/(which+'-transfer.json'),transfer)
        with ZipFile(path) as z:
            inventory(z.infolist())
            result={}
            for n in expected:
                e,=[e for e in z.infolist() if Path(e.filename).name==n]
                result[n]=z.read(e)
            return result
    a=arrive('kernel_test_source',['mount.json','reads.json','staged.json'])
    m,r,s=[json.loads(a[k]) for k in ('mount.json','reads.json','staged.json')]
    require(m['status']=='closed' and m['errors']==0 and m['target_cache_bytes']==1 and
            m['members_fetched_and_sha256_verified']==4 and m['evicted_redundant_cache_entries']==3 and
            r['full_original_paths']==s['paid_members_waiting_for_immutable_reads']==17741 and
            len(r['reads'])==4 and r['reads'][0]==r['reads'][-1] and m['scientific_evaluations']==r['science']==0,
            'different actual Linux original-file test')
    c=arrive('capsule_smoke_source',['whole-independent-reread.json'])['whole-independent-reread.json']
    require(binding(c)==spec['capsule_smoke_member'] and json.loads(c)['new_from_independent_artifact'] and
            json.loads(c)['original_members']==1848 and json.loads(c)['new_science']==0,
            'no original successful official full-archive recovery test')
    (base/'whole-independent-reread.json').write_bytes(c)


def prepare(provider,admin,state):
    spec=json.loads(provider.read_bytes());orig=spec['original'];base=admin/'administrative-input'
    require(not state.exists() and not (admin/'prior-native').exists(),'ambiguous scientific input')
    base.mkdir(parents=True,exist_ok=True)
    require(orig['source']==SPEC and orig['whole_source']['sha256']==SPEC['artifact_sha256'] and
            orig['whole_source']['bytes']==SPEC['artifact_bytes'] and orig['whole_zip_sha256_recomputed'] and
            orig['original_events']=={'start':39456,'saved':39455,'failed':1} and
            orig['fees']['original_counted']==39455 and orig['fees']['old_nested_paid']==465 and
            orig['accepted']==76 and orig['finished_phase_records']==9 and orig['iteration']==8 and
            orig['retained']['sha256']==SAVED_Q and plain(orig['exact_next'])==plain(NEXT) and
            orig['original_request']==filepin(REQUEST),'different complete logical source or frontier')
    src=dict(SPEC,strong_etag=orig['whole_source']['strong_etag'])
    atomic_json(base/'source-archive.json',src)
    check_pilots(spec,base)
    received=base/'complete-original-metadata.zip'
    atomic_json(base/'metadata-transport.json',receive(spec['metadata_source'],received))
    state.mkdir();(state/'paid').mkdir()
    hist=state/HIST;hist.mkdir(parents=True)
    with ZipFile(received) as z:
        inventory(z.infolist())
        name='complete-r765-paid76-native-provider.json'
        entry,=[e for e in z.infolist() if Path(e.filename).name==name]
        prefix=entry.filename[:-len(name)];raw=z.read(entry)
        require(binding(raw)==spec['metadata_member'] and plain(json.loads(raw))==plain(orig),
                'different archived metadata bytes')
        (base/'original-metadata.json').write_bytes(raw)
        for n,pin in orig['appendices'].items():
            require(copy_member(z,z.getinfo(prefix+n),base/n)==pin,'different original metadata appendix '+n)
        files=json.loads((base/'all-file-sha256.json').read_bytes())
        headers=json.loads((base/'native-root-headers.json').read_bytes())
        first=json.loads((base/'first465-headers.json').read_bytes())
        paid={k:v for k,v in files.items() if k.startswith('paid/')}
        docs={k:v for k,v in files.items() if k.endswith(('.json','.jsonl'))}
        rest={k:v for k,v in files.items() if k not in paid and k not in docs}
        require(paid.keys()==headers.keys() and len(paid)==38990 and len(first)==465,'different original paid files')
        # Two intact seekable scientific input ZIPs, the other native files and the writable growth budget.
        # The 102 GB ancestor is never duplicated onto the runner disk.
        reserve_room(base,8513569761+7114742915+sum(p['bytes'] for p in [*rest.values(),*docs.values()])+30*GIB)
        for n,pin in docs.items():
            require(copy_member(z,z.getinfo(prefix+'native/'+n),state/n)==pin,'changed original document '+n)
    copied_donors=restore_donors(base)
    idx=json.loads((base/'original-member-index.json').read_bytes())
    with RangedArchive(src,authenticated=True) as rd,ZipFile(rd) as z:
        require(rd.etag==src['strong_etag'] and inventory(z.infolist())==idx,'different original complete directory')
        for n,pin in rest.items():
            require(copy_member(z,z.getinfo(n),state/n)==pin,'changed original '+n)
    lower=admin/'prior-native';(lower/'paid').mkdir(parents=True)
    atomic_json(lower/'staged-member-sha256.json',{n:[p['bytes'],p['sha256']] for n,p in paid.items()})
    for n in paid:(state/n).symlink_to((lower/n).absolute())
    require(filepin(state/'r765-first-original.zip')==NESTED,'different original 465-object archive')
    req=json.loads(REQUEST.read_bytes());inp=json.loads((state/'input-identity.json').read_bytes())
    require(digest(plain(inp).encode())==ID and len(inp['sha256'])==46,'changed original material identity')
    for n,h in inp['sha256'].items():
        require(Path(n).name==n and filepin(Path(__file__).parent/n)['sha256']==h,'changed scientific source '+n)
    actual=(state/'transport/immutable-R760-donor.json').read_bytes()
    require(json.loads(actual)==inp['settings']['paired_R760_donor'],'different R760 source receipt')
    with Path(req['common_parameters']['r760_receipt']).open('xb') as f:f.write(actual)
    st=json.loads((state/'continuation.json').read_bytes());end=json.loads((state/'terminal.json').read_bytes())
    require([st[k] for k in ('accepted','phase_index','iteration','line','degree')]==[76,9,8,0,5] and
            q_id(st['current_q'])==q_id(st['q'])==SAVED_Q and plain(end['active_operation'])==plain(NEXT),
            'different actual saved controls or unpaid field')
    # Bind the full scientific semantics across both physical locations.
    logical=set();own=set();nested=set()
    with (state/'cost.jsonl').open('rb') as f:
        for r in map(json.loads,f):
            if r['event']!='saved':continue
            k=r['kind'];token=digest(plain([k,r['key']]).encode())
            initial=r['run']=='46190302168-1'
            n='paid/'+k+'-'+digest(plain([FIRST if initial else ID,k,r['key']]).encode())+'.npz'
            table=first if initial else paid
            require(n=='paid/'+r['file'] and table[n]['bytes']==r['bytes'] and token not in logical,
                    'different scientific key or historical expense')
            logical.add(token);(nested if initial else own).add(n)
    require(own==set(paid) and nested==set(first) and digest(plain([NEXT['kind'],NEXT['key']]).encode()) not in logical,
            'different old object set or first unpaid probe already charged')
    atomic_json(base/'paid-semantic-sha256.json',sorted(logical))
    for n,pin in orig['native_roots'].items():
        require(filepin(state/n)==pin,'changed native root '+n)
        # These root files are mutable during the scientific continuation.
        shutil.copyfile(state/n,hist/n)
    shutil.copytree(base,hist/'receipt',copy_function=os.link)
    atomic_json(hist/'all-original-member-hashes.json',files)
    with (admin/RESERVE).open('xb') as f:
        os.posix_fallocate(f.fileno(),0,512*2**20)
        os.fsync(f.fileno())
    print('R765_COMPLETED_MATERIAL_RESTORED',plain(dict(saved=len(logical),external=list(copied_donors),
          native=len(paid),first=len(nested),original_retained=end['retained_paired_field']['q'],next=NEXT,science=0)))


def seal(admin,state,bundle):
    base=admin/'administrative-input'
    files=json.loads((base/'all-file-sha256.json').read_bytes());orig=json.loads((base/'original-metadata.json').read_bytes())
    old={n for n in files if n.startswith('paid/')};tokens=set(json.loads((base/'paid-semantic-sha256.json').read_bytes()))
    require(len(tokens)==39455 and len(old)==38990,'different logical or physical paid count')
    source=json.loads((base/'source-archive.json').read_bytes())
    inherited={};current={};journal=Counter();first_new=None;errors=[]
    root=bundle/'current';root.mkdir(parents=True,exist_ok=False)
    for d,dirs,names in os.walk(state,followlinks=False):
        folder=Path(d)
        require(all(not (folder/n).is_symlink() for n in dirs),'unexpected state-directory link')
        for n in names:
            f=folder/n;rel=f.relative_to(state).as_posix()
            if f.is_symlink():
                require(rel in old and os.readlink(f)==str((admin/'prior-native'/rel).absolute()),'unexpected native link '+rel)
                inherited[rel]=files[rel]
                continue
            p=filepin(f)
            if files.get(rel)==p:inherited[rel]=p;continue
            if rel in old:errors.append('replaced old paid object '+rel)
            dest=root/rel;dest.parent.mkdir(parents=True,exist_ok=True);os.link(f,dest);current[rel]=p
    if set(files)-inherited.keys()-current.keys() or not old<=inherited.keys():
        errors.append('missing original logical file')
    with (state/HIST/'cost.jsonl').open('rb') as prior,(state/'cost.jsonl').open('rb') as now:
        for chunk in iter(lambda:prior.read(2**20),b''):
            if now.read(len(chunk))!=chunk:
                errors.append('different original cost prefix');break
        for line in now:
            try:r=json.loads(line)
            except ValueError:
                errors.append('incomplete new expense line retained');break
            journal[r['event']]+=1
            if r['event']!='start':continue
            token=digest(plain([r['kind'],r['key']]).encode())
            if token in tokens:errors.append('duplicate historical expense '+token)
            if first_new is None:
                first_new=r
                if plain([r['kind'],r['key']])!=plain([NEXT['kind'],NEXT['key']]):errors.append('different first new expense')
    donors=json.loads((base/'eight-donor-ranges.json').read_bytes())
    for role,doc in donors.items():
        ext=bundle/'external-donors'/EXTERNAL[role];ext.mkdir(parents=True)
        dest=Path(doc['original_path'])
        require(filepin(dest)==doc['whole'],'changed original external donor '+role)
        os.link(dest,ext/'original-checkpoint.zip')
        atomic_json(ext/'official-source.json',doc['source'])
    atomic_json(bundle/'checkpoint-map.json',dict(schema='whole-ancestor-and-native-current-1',audit_passed=not errors,
          audit_errors=errors,ancestor_archive=dict(bytes=SPEC['artifact_bytes'],sha256=SPEC['artifact_sha256']),
          inherited_files=inherited,current_files=current,original_source=source,current_q=orig['retained'],original_next=NEXT,
          first_new_start=first_new,new_journal_counts=dict(journal),all_older_paid=39455,original_eight_donor_ranges=donors))
    print('R765_FULL_NATIVE_CAPSULE',plain(dict(current=len(current),inherited=len(inherited),audit_errors=errors)))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=('prepare','seal'))
    p.add_argument('--provider',type=Path);p.add_argument('--admin',default=ADMIN,type=Path)
    p.add_argument('--state',default=STATE,type=Path);p.add_argument('--bundle',type=Path)
    args=p.parse_args()
    if args.mode=='prepare':prepare(args.provider,args.admin,args.state)
    else:seal(args.admin,args.state,args.bundle)
