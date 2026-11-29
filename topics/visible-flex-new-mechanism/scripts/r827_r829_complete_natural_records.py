"""Receive exact native annulus checkpoint documents and index from a completed public job."""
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


def analyze(docs, idx, spec):
    terminal_name=docs/'terminal.json'
    raw=terminal_name.read_bytes()
    check(raw.endswith(b'\n') and binding(raw[:-1])==spec['stdout'],'different terminal and original stdout')
    end=json.loads(raw);state=json.loads((docs/'continuation.json').read_bytes())
    inp=json.loads((docs/'input-identity.json').read_bytes())
    identity=digest(plain(inp).encode())
    check(end['input_identity']==state['identity']==spec['identity']==identity and
          end['reason']=='exact_next_unpaid_at_clock' and end['error'] is None and
          end['run']==str(spec['run_id'])+'-1' and end['accepted']==state['accepted'] and
          end['current']==state['current'] and end['phase_index']==state['index'],
          'different original identity, continuation or natural result')
    check(inp['settings']['iterations']==8 and inp['settings']['level']==1,'different original science')
    q=state['q']
    sig={'dtype':'<f8','shape':[len(q)],'sha256':digest(struct.pack('<'+str(len(q))+'d',*q))}
    check(sig==end['current']['q']==spec['current_q'] and
          plain(end['next'])==plain(spec['next']) and end['next']['run']==end['run'],
          'different full physical controls or exact next native unit')
    sizes={v['name']:v['bytes'] for v in idx}
    ledger_info=ledger(docs/'cost.jsonl',identity,sizes,end['next'],end['run'])
    finished={k.removeprefix('finished_'):v for k,v in end['unit_counts'].items() if k.startswith('finished_')}
    check(finished==ledger_info['this_run'].get('saved',{}),'local saved rows differ from original counters')
    prefixes={}
    for name, pin in spec.get('journal_prefixes',{}).items():
        child=docs/name
        check(child.is_file() and child.stat().st_size==pin['bytes'],'missing original journal prefix')
        oldsha=hashlib.sha256()
        with child.open('rb') as f:
            for b in iter(lambda:f.read(2**20),b''):oldsha.update(b)
        check(oldsha.hexdigest()==pin['sha256'],'different historical journal')
        prefix_equal(child,docs/'cost.jsonl')
        prefixes[name]=pin
    for name,pin in spec.get('preserved_ancestor_documents',{}).items():
        entry=docs/name
        check(entry.is_file() and entry.stat().st_size==pin['bytes'],'missing ancestor document '+name)
        hasher=hashlib.sha256()
        with entry.open('rb') as f:
            for piece in iter(lambda:f.read(2**20),b''):
                hasher.update(piece)
        check(hasher.hexdigest()==pin['sha256'],'changed independent original ancestor document '+name)
    return end,ledger_info,prefixes


def main():
    args=argparse.ArgumentParser()
    args.add_argument('--spec',required=True,type=Path)
    args.add_argument('--out',required=True,type=Path)
    a=args.parse_args();spec=json.loads(a.spec.read_bytes())
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
          'public original-byte operation required')
    started=time.monotonic()
    check(binding(Path(spec['original_request']).read_bytes())==spec['original_request_pin'],'different original request')
    for group, number in [('runs',spec['run_id']),('jobs',spec['job_id'])]:
        with api('/actions/'+group+'/'+str(number)) as f:
            meta=json.load(f)
        check(meta['id']==number and meta['head_sha']==spec['head_sha'] and
              meta['status']=='completed' and meta['conclusion']=='success','different original '+group)
        if group=='jobs':
            check(meta['run_id']==spec['run_id'] and meta['completed_at']==spec['completed_at'],'different original job or time')
    a.out.mkdir(parents=True,exist_ok=False)
    docs=a.out/'native'
    bindings={}
    with RangedArchive(spec,authenticated=True) as rd, ZipFile(rd) as z:
        entries=z.infolist()
        idx=inventory(entries)
        idxraw=plain(idx).encode()
        (a.out/'original-member-index.json').write_bytes(idxraw)
        for e in sorted(entries,key=lambda x:x.header_offset):
            if not e.is_dir() and e.filename.endswith(('.json','.jsonl')):
                bindings[e.filename]=copy_member(z,e,docs/e.filename)
        check({'terminal.json','continuation.json','input-identity.json','cost.jsonl',
               'original-parent-costs-and-independent-frontiers.json'}<=bindings.keys(),'missing required original documents')
        original,counts,prefixes=analyze(docs,idx,spec)
        groups=counts.pop('groups')
        gr=plain(groups).encode()
        (a.out/'all-cost-groups.json').write_bytes(gr)
        out=dict(source=spec, strong_etag=rd.etag, archive_members=len(idx),
                 uncompressed_bytes=sum(e.file_size for e in entries), full_member_index=binding(idxraw),
                 ordered_names_sha256=digest(plain([e.filename for e in entries]).encode()),
                 native_documents=bindings,cost_groups=binding(gr),original=counts,
                 unchanged_earlier_journals=prefixes,current=original['current'],accepted=original['accepted'],
                 pending=original['next'],original_terminal_reason=original['reason'],provider=rd.provider,
                 range_requests=rd.ranges,range_bytes=rd.bytes_received,administrative_seconds=time.monotonic()-started,
                 full_zip_sha256_recomputed=False,scientific_evaluations=0,old_log_reads=0)
    receipt=plain(out).encode()+b'\n'
    (a.out/'metadata-receipt.json').write_bytes(receipt)
    print('ANNULUS_ORIGINAL_METADATA '+receipt[:-1].decode(),flush=True)


if __name__=='__main__':
    main()
