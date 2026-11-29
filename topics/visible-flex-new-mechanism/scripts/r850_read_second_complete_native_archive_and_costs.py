"""R850 paid 318 Householder leaves. Read the actual whole directory and all fee and checkpoint documents."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import struct
import time
from zipfile import ZipFile

from r754_ranged_zip import REPO, RangedArchive, api


def check(ok, message):
    if not ok:
        raise ValueError(message)


def plain(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def binding(raw):
    return dict(bytes=len(raw), sha256=digest(raw))


def inventory(entries):
    result = []
    names = set()
    for e in entries:
        name = e.filename
        path = PurePosixPath(name)
        check(name not in names and not path.is_absolute() and '..' not in path.parts and
              '\\' not in name and path.as_posix() == name.rstrip('/') and
              stat.S_IFMT(e.external_attr >> 16) in (0,stat.S_IFREG,stat.S_IFDIR), 'unsafe or duplicate member ' + name)
        names.add(name)
        result.append(dict(name=name, bytes=e.file_size, compressed=e.compress_size,
                           CRC32=e.CRC, local_header=e.header_offset, method=e.compress_type))
    return result


def copy_member(z, info, dest):
    dest.parent.mkdir(parents=True,exist_ok=True)
    sha=hashlib.sha256()
    size=0
    with z.open(info) as src, dest.open('xb') as out:
        for block in iter(lambda:src.read(2**20),b''):
            size+=len(block)
            sha.update(block)
            out.write(block)
    check(size==info.file_size,'incomplete native member '+info.filename)
    return dict(bytes=size,sha256=sha.hexdigest())


def ledger(cost, identity, entries, frontier, run):
    with cost.open('rb') as stream:
        return _ledger(stream,identity,entries,frontier,run)


def _ledger(stream,identity,entries,frontier,run):
    saved=set();events=Counter();kinds=Counter();local=Counter();groups={}
    for line in stream:
        row=json.loads(line)
        ev,kind=row['event'],row['kind']
        events[ev]+=1
        runid=row['run']
        bucket=groups.setdefault(runid,{}).setdefault(kind,{}).setdefault(ev,{'rows':0,'fields':{}})
        bucket['rows']+=1
        for k,v in row.items():
            if type(v) in (int,float) and any(t in k.lower() for t in ('seconds','bytes','duration','wall')):
                b=bucket['fields'].setdefault(k,dict(count=0,total=0,minimum=v,maximum=v))
                b['count']+=1;b['total']+=v;b['minimum']=min(b['minimum'],v);b['maximum']=max(b['maximum'],v)
        if runid==run:
            local[ev,kind]+=1
        if ev!='saved':
            continue
        key=kind+'-'+digest(plain([identity,kind,row['key']]).encode())+'.npz'
        name='paid/'+key
        check(row['file']==key and name not in saved and entries.get(name)==row['bytes'],
              'changed or duplicate saved unit '+key)
        saved.add(name);kinds[kind]+=1
    check(saved=={n for n in entries if n.startswith('paid/') and not n.endswith('/')},
          'native journal and complete paid inventory differ')
    kind,key=frontier['kind'],frontier['key']
    next_name='paid/'+kind+'-'+digest(plain([identity,kind,key]).encode())+'.npz'
    check(next_name not in saved,'announced next was already saved')
    return dict(events=dict(events),saved_by_kind=dict(kinds),
                this_run={ev:{k:c for (e,k),c in local.items() if e==ev} for ev,_ in local},
                groups=groups,exact_unpaid_member=next_name)


def prefix_equal(candidate, current):
    with candidate.open('rb') as old,current.open('rb') as new:
        for chunk in iter(lambda:old.read(2**20),b''):
            check(new.read(len(chunk))==chunk,'previous native journal differs from literal current prefix')



SOURCE=dict(run_id=46247794692,job_id=141298784080,head_sha='d58c892913a236c7ddd1b6384c34ca6293d7c168',
            artifact_id=15308105790,artifact_bytes=20814626372,artifact_sha256='185f48d7f5f3880fa04792b6c8826e9ee3bd520a62b2d9ad957fdc39a2cf2315',
            expected_conclusion='success',naturally_completed_at='2026-11-29T10:59:41Z')
IDENTITY='ad4eec76e0ea0b275b75dfdc7f540e118720e56178e514326d9d472717710273'
QID=dict(dtype='<f8',shape=[3851],sha256='cc109f74a59a93bfa4540add68325c1b5ce26fe1c151e2535dfed7bcb7d1edd0')
NEXT={'kind':'r835_all_true_coordinate_derivatives_in_this_control_interval','run':'46247794692-1','key':[
    1.0,5,1,2,{'dtype':'<f8','shape':[3536],'sha256':'63c506b89a4b74d225b51a7080ef420638a0a5e5ad52a4eceb9d709bfa225134'},
    '0x1.273775b813016p-3',{'dtype':'<f8','shape':[55],'sha256':'6d10bd25be6cdc9f8c41d5a5d677dc66271d0eeda64162c68b7eda8e20e0b8e1'},3368,3380]}
PRE='previous-natural/46235523976/'
ROOTS=('terminal.json','continuation.json','input-identity.json','cost.jsonl','original-parent-costs-and-independent-frontiers.json')
LEAF='r850_true_all_column_Householder_leaf'
REQUEST='topics/visible-flex-new-mechanism/computations/request-r850-original-203-leaves-exact-axial-continuation-20261129.json'
FIRST='topics/visible-flex-new-mechanism/computations/r850-first-complete-original-metadata-receipt-20261129.json'
SNAP='topics/visible-flex-new-mechanism/computations/r850-shared-complete-original-axial-snapshot-provider-20261129.json'


def analyze(docs,idx,pins):
    previous=json.loads(Path(FIRST).read_bytes())['original']
    builder=json.loads(Path(SNAP).read_bytes())
    check(all(pins[PRE+n]=={k:previous['documents'][n][k] for k in ('bytes','sha256')} for n in ROOTS),
          'changed original 203-leaf root or native byte ledger')
    poc=docs/PRE/'cost.jsonl';prefix_equal(poc,docs/'cost.jsonl')
    raw=(docs/'terminal.json').read_bytes()
    check(raw.endswith(b'\n') and len(raw)==33933 and digest(raw[:-1])=='bb192de204b6d9145d59adcf1081306b3cf455f832de565c509c4eb8da772a2b',
          'different native terminal and original stdout')
    read=lambda n:json.loads((docs/n).read_bytes())
    end=json.loads(raw);st=read('continuation.json');inp=read('input-identity.json')
    check(st['identity']==end['input_identity']==IDENTITY==digest(plain(inp).encode())
          and end['current']==st['current'] and end['accepted']==st['accepted']==0 and
          end['phase_index']==st['index']==0 and st['records']==end['records']==[] and
          end['error'] is None and end['reason']=='exact_next_unpaid_at_clock' and
          plain(NEXT)==plain(end['next']) and st['current']['q']==QID and
          len(st['q'])==3851 and digest(struct.pack('<3851d',*st['q']))==QID['sha256'] and
          end['parents']==read(ROOTS[-1]) and set(inp['settings']['receipts'])=={'meridian','cartesian','angular','speed'},
          'different actual source, four ancestors, full 3851-vector or typed next')
    old_info=(docs/PRE/'original-metadata-receipt.json').read_bytes()
    check(len(old_info)==156605 and digest(old_info)=='1662ed0948986867cfa94b25a50ced98bd6cfb8f15425c3a988137d5c99831c1',
          'different official first natural metadata member')
    old_index=(docs/PRE/'full-original-inventory.json').read_bytes()
    check(digest(old_index)==previous['native_full_index_file']['sha256'],'different original first full directory')
    first=json.loads(old_index);first_files=read(PRE+'all-original-member-hashes.json')
    oldpaid={n:info for n,info in first_files.items() if n.startswith('paid/') and n.endswith('.npz')}
    byname={r['name']:r for r in idx};sizes={n:r['bytes'] for n,r in byname.items()}
    check(len(oldpaid)==96283 and all(r['name'] in oldpaid and byname[r['name']]['bytes']==r['bytes'] and
          byname[r['name']]['CRC32']==r['CRC32'] and oldpaid[r['name']][0]==r['bytes']
          for r in first if r['name'].startswith('paid/') and r['name'].endswith('.npz')),
          'changed retained 96,283-member inventory')
    receipt=read(PRE+'restored-checkpoint-receipt.json')
    check(receipt['actual_verified_files']==builder['complete_builder_native_source']['files'] and
          receipt['snapshot_receipt_sha256']==builder['snapshot_receipt_sha256'] and receipt['original_q']==QID,
          'different original complete 203-leaf transport and scientific field')
    counts=ledger(docs/'cost.jsonl',IDENTITY,sizes,NEXT,end['run'])
    def counters(prefix):
        return {k[len(prefix):]:v for k,v in end['unit_counts'].items() if k.startswith(prefix)}
    check(counts['this_run'].get('saved',{})==counters('finished_') and counts['this_run'].get('start',{})==counters('started_') and
          counts['saved_by_kind'][LEAF]==318 and counts['this_run']['saved'][LEAF]==115 and
          read(PRE+'terminal.json')['unit_counts']['finished_'+LEAF]==203,'changed physical leaf or complete fee count')
    return end,counts


def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),'public transport only')
    begin=time.monotonic();req=Path(REQUEST).read_bytes();rr=json.loads(req)
    check(binding(req)==dict(bytes=40422,sha256='987eb5395dfdb7642ade0387e8e639bfd4275215d826e4d8420a695d3c611267') and
          len(rr['source_sha256'])==213 and all(digest(Path(f).read_bytes())==rr['source_sha256'][f] for f in (FIRST,SNAP)),
          'different actual R850 request or provider')
    for group,number in [('runs',SOURCE['run_id']),('jobs',SOURCE['job_id'])]:
        with api('/actions/'+group+'/'+str(number)) as inp:data=json.load(inp)
        check(data['id']==number and data['head_sha']==SOURCE['head_sha'] and data['status']=='completed'
              and data['conclusion']=='success','different official '+group)
        if group=='jobs':check(data['run_id']==SOURCE['run_id'] and data['completed_at']==SOURCE['naturally_completed_at'],'different natural job')
    a.out.mkdir(parents=True,exist_ok=False);base=a.out/'native'
    with RangedArchive(SOURCE,authenticated=True) as r,ZipFile(r) as z:
        idx=inventory(z.infolist());iraw=plain(idx).encode()
        (a.out/'complete-original-member-index.json').write_bytes(iraw)
        docs={}
        for i in sorted(z.infolist(),key=lambda x:x.header_offset):
            if not i.is_dir() and i.filename.endswith(('.json','.jsonl')):docs[i.filename]=copy_member(z,i,base/i.filename)
        end,counts=analyze(base,idx,docs);groups=plain(counts.pop('groups')).encode()
        (a.out/'all-original-cost-groups.json').write_bytes(groups)
        rep=dict(source=SOURCE,official=r.provider,strong_etag=r.etag,inventory=binding(iraw),documents=docs,
                 ordered_names_sha256=digest(plain([e['name'] for e in idx]).encode()),archive_members=len(idx),
                 original_uncompressed_bytes=sum(v['bytes'] for v in idx),cost_groups=binding(groups),
                 counts=counts,current=end['current']['q'],exact_next=end['next'],accepted=0,
                 source_request=binding(req),previous_root=PRE,previous_paid=96283,previous_leaves=203,new_leaves=115,total_leaves=318,
                 full_source_zip_hash_recomputed=False,preserved_original_cost_prefix=True,old_logs_read=0,science_evaluations=0,
                 range_requests=r.ranges,range_bytes=r.bytes_received,elapsed=time.monotonic()-begin)
    body=(plain(rep)+'\n').encode();(a.out/'complete-r850-213-original-provider.json').write_bytes(body)
    print('R850_213_COMPLETE_ORIGINAL_METADATA',plain(dict(provider_member=binding(body),**rep)),flush=True)


if __name__=='__main__':main()
