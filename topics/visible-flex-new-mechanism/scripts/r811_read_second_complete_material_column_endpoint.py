"""R811 second natural endpoint. Pure range transport, complete ledger and ZIP inventory."""
from collections import Counter,defaultdict
from hashlib import sha256
import json
import os
from pathlib import Path,PurePosixPath
import stat
import struct
import time
from zipfile import ZipFile

from r754_ranged_zip import RangedArchive,REPO,api


SOURCE=dict(run_id=46228171997,job_id=141237800372,head_sha='f7d73368a354c1fdfa9600c0050f04db444c16c3',
            naturally_completed_at='2026-11-29T09:39:43Z',expected_conclusion='success',artifact_id=15304802411,
            artifact_bytes=25676327917,artifact_sha256='eaa15a9f0c6d0fd36cb152095de76794e9d830edff0239d7368908239ec7b979')
IDENT='177f8a31e2781f19b065d9a892366019263b73ee1032d74a340fda630e3d201b'
PARENT='d69eae2dad45cb74890b24ffbd8bc53e16b8e51069d95d73edca7381a9a2eebf'
QID=dict(dtype='<f8',shape=[3251],sha256='efaef3795c48ad33bac4670b4c0ddc1a95cb712a09c5f110f8527140050eefc6')
KIND='r811_full_material_column_range'
NEXT=[1.0,5,1,'train',1,QID,192,198,165,220,2800,2816]
TAG='46228171997-1'
PREVIOUS='previous-natural/46221946104/'
ROOT=('terminal.json','continuation.json','input-identity.json','cost.jsonl')
REQUEST103='b3ac21cdde5b0d83f71f9435ca374ad6b53ac4b542086a0cb6f50c6caf7e15f6'
REQUEST95='723c1c95c5cfba3094feebcd9bbd5a36161a070c50271da3a7751e2b71e446b2'
PRINTED='74676bfd6d8361baf0d260fb3ac76b4bfc62eb81b403ccb5623cf7c1603da90a'
OLD_COST=(39004591,'828fe0c38d7b9764a7d39c786b97b42b7cab5ad45a584b3089e5341ab82ffd5e')
OLD_ROOTS={'terminal.json':'d762698c6d30a02d609b0123cce4a0a039cd54f6c2dfa2fef46115ec55b0a9ac',
           'continuation.json':'07b24e4aedc41272dd91f17cd4a62f6c674fff7b83a37d50860181ad5b5665fc',
           'input-identity.json':'d31f121a9b08391d07dd3138613d8fa5ddb3cdb6b3758864cedeab691c5f8e1e',
           'cost.jsonl':OLD_COST[1]}


def need(value,reason):
    if not value:
        raise ValueError(reason)


def plain(obj):
    return json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)


def digest(raw):
    return sha256(raw).hexdigest()


def pin(raw):
    return dict(bytes=len(raw),sha256=digest(raw))


def spec_index(archive):
    items=archive.infolist()
    names=set()
    index=[]
    for a in items:
        p=PurePosixPath(a.filename)
        need(a.filename not in names and not p.is_absolute() and '..' not in p.parts and
             p.as_posix()==a.filename.rstrip('/') and chr(92) not in a.filename and not a.flag_bits&1 and
             stat.S_IFMT(a.external_attr>>16) in (0,stat.S_IFDIR,stat.S_IFREG),'ambiguous archive member')
        names.add(a.filename)
        index.append(dict(name=a.filename,bytes=a.file_size,compressed=a.compress_size,CRC32=a.CRC,
                          local_header=a.header_offset,method=a.compress_type))
    return names,index


def write(path,record):
    path.write_bytes((plain(record)+'\n').encode())


def verify_data(directory,files):
    """Read root and copied ancestor documents at their literal native relative paths."""
    raw={n:(directory/n).read_bytes() for n in ROOT}
    term,st,inp=(json.loads(raw[n]) for n in ROOT[:3])
    need(len(raw['terminal.json'])==4396 and raw['terminal.json'].endswith(b'\n') and
         digest(raw['terminal.json'][:-1])==PRINTED,'different literal final')
    need(digest(plain(inp).encode())==IDENT==term['input_identity'] and term['run']==TAG and
         term['accepted']==st['accepted']==0 and term['reason']=='wall_clock_exact_next_unpaid' and
         term['error'] is None and plain(term['active_operation'])==plain(dict(run=TAG,kind=KIND,key=NEXT)),
         'different actual terminal and pending column')
    need(st['model']=='R811 complete marked rings' and st['current']==term['current'] and
         st['current']['q']==QID and st['index']==term['phase_index']==0 and st['degree']==5 and
         st['iteration']==st['current']['iteration']==0 and plain(st['phase_order'])==plain(term['phase_order']) and
         len(st['q'])==3251 and digest(struct.pack('<3251d',*st['q']))==QID['sha256'] and
         term['native_parent']['input_identity']==PARENT and inp['settings']['iterations']==8 and
         inp['settings']['level']==1,'different native state or original donor')
    for name,h in OLD_ROOTS.items():
        need(digest((directory/(PREVIOUS+name)).read_bytes())==h,'different saved previous '+name)
    original=(directory/(PREVIOUS+'cost.jsonl')).read_bytes()
    need(len(original)==OLD_COST[0] and original.endswith(b'\n') and raw['cost.jsonl'].startswith(original),
         'different complete prior cost prefix')
    starts=Counter();saved=set();byrun=defaultdict(lambda:defaultdict(lambda:defaultdict(Counter)))
    latest=Counter();all_kinds=Counter();events=Counter()
    for line in raw['cost.jsonl'].splitlines():
        v=json.loads(line);ev=v['event'];kind=v['kind'];run=v['run']
        key=plain([IDENT,kind,v['key']]);name=kind+'-'+digest(key.encode())+'.npz'
        group=byrun[run][kind][ev];group['rows']+=1;events[ev]+=1
        for label,x in v.items():
            if type(x) in (float,int) and any(t in label for t in ('seconds','bytes','wall','duration')):
                group[label]+=x
        if ev=='start':
            starts[name]+=1
        elif ev=='saved':
            member='paid/'+name
            need(v['file']==name and member not in saved and files.get(member)==v['bytes'],
                 'different saved native object or repeated payment')
            saved.add(member);all_kinds[kind]+=1
            if run==TAG:
                latest[kind]+=1
        else:
            raise ValueError('unexpected cost event in this scientific endpoint')
    wanted='paid/'+KIND+'-'+digest(plain([IDENT,KIND,NEXT]).encode())+'.npz'
    need(wanted not in saved and Counter({n[5:]:1 for n in saved})==starts and
         saved=={s for s in files if s.startswith('paid/') and s.endswith('.npz')},'different complete archive or paid frontier')
    expected={k[len('finished_'):]:v for k,v in term['events'].items() if k.startswith('finished_')}
    need(latest==Counter(expected) and len(saved)==57594+sum(expected.values()) and
         latest[KIND]==20228 and latest['r811_current_complete_material_Householder_leaf']==99,
         'different current or inherited native charge count')
    return dict(identity=IDENT,current_q=QID,exact_next=term['active_operation'],accepted=0,
                original_events=dict(events),saved_objects=len(saved),actual_new_by_kind=dict(latest),
                all_saved_by_kind=dict(all_kinds),all_fee_fields_by_original_run_kind_event=byrun,
                previous_cost=pin(original),new_wall_seconds=term['wall'],new_archive_io=term['archive_io'],
                original_donor=term['native_parent'])


def main():
    need(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
         'read only the public completed source')
    start=time.monotonic()
    for path,key in (('runs','run_id'),('jobs','job_id')):
        with api('/actions/'+path+'/'+str(SOURCE[key])) as data:
            value=json.load(data)
        need(value['status']=='completed' and value['conclusion']==SOURCE['expected_conclusion'] and
             value['head_sha']==SOURCE['head_sha'],'different official source or unfinished allocation')
        if path=='jobs':
            need(value['completed_at']==SOURCE['naturally_completed_at'] and value['run_id']==SOURCE['run_id'],
                 'different official job completion')
    out=Path(os.environ['RUNNER_TEMP'])/'r811-second-natural-metadata'
    out.mkdir();native=out/'literal';native.mkdir()
    with RangedArchive(SOURCE,authenticated=True) as rd,ZipFile(rd) as z:
        names,idx=spec_index(z);byname={a['name']:a['bytes'] for a in idx}
        ordered=[r['name'] for r in idx]
        indexraw=plain(idx).encode()
        (out/'all-original-member-inventory.json').write_bytes(indexraw)
        docs={}
        for n in ordered:
            if n.endswith(('.json','.jsonl')):
                raw=z.read(n);p=native/n;p.parent.mkdir(parents=True,exist_ok=True)
                p.write_bytes(raw);docs[n]=pin(raw)
        actual=verify_data(native,byname)
        receipt=dict(source=SOURCE,strong_etag=rd.etag,archive_members=len(names),uncompressed_bytes=sum(byname.values()),
                     ordered_names_sha256=digest(plain(ordered).encode()),full_member_index=pin(indexraw),
                     native_documents=docs,actual_state=actual,ranges=rd.ranges,range_bytes=rd.bytes_received,
                     official_provider_digest_verified=True,whole_zip_sha256_recomputed_here=False,
                     selected_member_hashes_verified=True,retained_all_native_npz_in_original=True,
                     scientific_evaluations=0,old_log_reads=0,wall_seconds=time.monotonic()-start)
    target=out/'complete-r811-second-natural-native-provider.json';write(target,receipt)
    print('R811_SECOND_ORIGINAL_PROVIDER',plain(dict(**receipt,provider_member=pin(target.read_bytes()))),flush=True)


if __name__=='__main__':
    main()
