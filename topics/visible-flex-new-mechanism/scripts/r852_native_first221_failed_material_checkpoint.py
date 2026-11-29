"""Complete byte inventory for the first failed R852 evaluation and exact resume staging."""
import argparse
from collections import Counter,defaultdict
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path,PurePosixPath
import shutil
import stat
from zipfile import ZipFile

import numpy as np
from completed_artifact_prefetch_20261128 import REPO,plain,receive,require,space

SOURCE=dict(run_id=46247951500,job_id=141299291304,head_sha='b99755ac530eb142ee7ec00b0e89c7b1be534c3e',
            naturally_completed_at='2026-11-29T09:52:42Z',expected_conclusion='failure',
            artifact_id=15305401749,artifact_bytes=48423839,
            artifact_sha256='4d2fa9723aca134d29d7709c3ba29eb28566972017225eeeaf689821347510f1')
IDENT='4707185094f1da9e0db2575f132c6e9fddc6402fbe8cad49766e783b0a61a03d'
RUN='46247951500-1'
REQ='3fcdabfab74f843f9cf8c251da6934f559b696b78c074552eb6d6ce6e67f3e35'
PRINTED='7feac92ba2a95ba7ca1ea82534786d36abebf7179f4aa761d4d704c5439b96ee'
QID=dict(dtype='<f8',sha256='dc4e3c370d7f0e634542d9b8e0e68234ca07fb6f1e30e5e6466d05838714119b',shape=[3854])
NEXT=dict(key=[1.0,5,1,'train',1,QID],kind='r852_all_actual_three_Gram_entries_and_all_original_position_rows',run=RUN)
RING='r852_one_actual_transversely_shifted_material_circle_all_controls'
DOCS=('input-identity.json','terminal.json','continuation.json','cost.jsonl','original-parent-costs-and-independent-frontiers.json')


def digest(b):
    return sha256(b).hexdigest()


def pin(b):
    return dict(bytes=len(b),sha256=digest(b))


def write(path,obj):
    path.write_bytes((plain(obj)+'\n').encode())


def check_name(m):
    s=m.filename;p=PurePosixPath(s)
    require(s and not p.is_absolute() and '..' not in p.parts and '\\' not in s and
            p.as_posix()==s.rstrip('/') and not m.flag_bits&1 and
            stat.S_IFMT(m.external_attr>>16) in (0,stat.S_IFDIR,stat.S_IFREG),'unsafe original member')
    return s


def inspect(z,req):
    items=z.infolist();names=[check_name(x) for x in items]
    require(len(names)==len(set(names)),'duplicate original name')
    roots=[]
    for s in names:
        if s=='input-identity.json' or s.endswith('/input-identity.json'):
            if digest(plain(json.loads(z.read(s))).encode())==IDENT:roots.append(s[:-len('input-identity.json')])
    require(len(roots)==1,'missing or ambiguous R852 root')
    root=roots[0];docs={n:z.read(root+n) for n in DOCS}
    inp,term,st,parents=[json.loads(docs[n]) for n in (DOCS[0],DOCS[1],DOCS[2],DOCS[4])]
    line=docs['terminal.json'];require(len(line)==26497 and line[-1:]==b'\n' and digest(line[:-1])==PRINTED and
            digest(plain(inp).encode())==st['identity']==term['input_identity']==IDENT,'different native terminal or identity')
    require(term['accepted']==st['accepted']==0 and term['phase_index']==st['index']==0 and
            term['current']==st['current'] and st['records']==term['records']==[] and
            parents==term['parents'] and term['reason']=='source_or_scientific_failure' and
            term['error']=="ValueError('all input arrays must have the same shape')" and
            plain(term['next'])==plain(NEXT) and term['run']==RUN,'different original failure or next')
    source_bound=req['source_sha256'];prefix='topics/visible-flex-new-mechanism/scripts/'
    require(len(source_bound)==221 and all(source_bound.get(prefix+n)==h for n,h in inp['sha256'].items()),
            'different original scientific source binding')
    starts=Counter();saves={};ends=Counter();by_kind=defaultdict(Counter);failures=[]
    ledger=docs['cost.jsonl']
    for raw in ledger.splitlines():
        row=json.loads(raw);kind=row['kind'];k=plain([IDENT,kind,row['key']]);evt=row['event'];rec=by_kind[kind]
        require(row['run']==RUN and evt in ('start','saved','failed','deferred'),'unexpected origin of scientific charge')
        rec[evt]+=1
        if evt=='start':starts[k]+=1;continue
        ends[k]+=1
        rec['scientific_seconds']+=row['scientific_seconds']
        if evt=='saved':
            name='paid/'+kind+'-'+digest(k.encode())+'.npz'
            require(row['file']==name[5:] and name not in saves,'different or repeated paid file')
            saves[name]=(row,k);rec['archive_seconds']+=row['archive_seconds']
        else:failures.append(row)
    require(starts==ends and sum(starts.values())==1671 and len(saves)==1670 and
            len(failures)==1 and failures[0]['event']=='failed' and failures[0]['error']==term['error'] and
            plain([failures[0][k] for k in ('kind','key','run')])==plain([NEXT[k] for k in ('kind','key','run')]) and
            all(v['saved']==term['unit_counts'].get('finished_'+k,0) and
                v['start']==term['unit_counts'].get('started_'+k,0) for k,v in by_kind.items()),'different full native payment')
    require({s[len(root):] for s in names if s.startswith(root+'paid/') and s.endswith('.npz')}==set(saves),
            'different native NPZ set')
    inventory={};saved_rings=[]
    for item in items:
        s=item.filename;raw=z.read(item) if not item.is_dir() else b''
        require(len(raw)==item.file_size,'incomplete original member')
        inventory[s]=dict(**pin(raw),directory=item.is_dir(),compressed=item.compress_size,CRC32=item.CRC)
        n=s[len(root):] if s.startswith(root) else None
        if n in saves:
            row,k=saves[n]
            require(row['bytes']==len(raw),'different original object size')
            with np.load(BytesIO(raw),allow_pickle=False) as f:
                meta=json.loads(f['meta'].tobytes())
                require(plain(meta['semantic'])==k,'different paid semantic header')
                if row['kind']==RING:
                    tree=meta['tree'];require(tree[0]=='dict','different paid ring record')
                    fields={key[1]:value for key,value in tree[1] if key[0]=='scalar'}
                    require(set(fields)=={'displacement','arc_phase','world_angle'} and fields['displacement'][0]=='array',
                            'incomplete actual ring payload')
                    arr=f[fields['displacement'][1]]
                    require(arr.dtype.kind=='f' and arr.ndim in (2,3) and arr.shape[1]==3,
                            'different saved original world displacement')
                    saved_rings.append(dict(member=n,**pin(raw),shape=list(arr.shape)))
    require(len(saved_rings)==73,'different set of recoverable material rings')
    return root,docs,inventory,dict(input_identity=IDENT,original_run=RUN,original_zip=SOURCE,
            native_documents={n:pin(b) for n,b in docs.items()},next_unpaid=NEXT,accepted=0,
            original_native_source_count=len(inp['sha256']),all_material_parent_costs=parents,
            original_terminal_error=term['error'],original_wall=term['wall'],original_archive_io=term['archive_io'],
            events=dict(start=1671,saved=1670,failed=1),failed_rows=failures,
            fees_by_kind={k:dict(v) for k,v in by_kind.items()},original_terminal_unit_counts=term['unit_counts'],
            previous_records=st['records'],original_starter_state=dict(degree=st['degree'],iteration=st['iteration'],
                retained=st['retained'],physical_q_present=st['q'] is not None),
            saved_material_rings=saved_rings,root=root,members=len(items),expanded_bytes=sum(x.file_size for x in items))


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=('metadata','restore'))
    p.add_argument('--original-request',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--provider',type=Path);p.add_argument('--existing',type=Path);a=p.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'use public completed-artifact transport')
    original=a.original_request.read_bytes();require(digest(original)==REQ,'different original 221 request')
    req=json.loads(original);meta_mode=a.mode=='metadata';tmp=a.out.with_name(a.out.name+'.receiving')
    require(not tmp.exists() and not a.out.exists(),'ambiguous checkpoint destination');tmp.mkdir(parents=True)
    if meta_mode:
        archive=tmp/'original.zip';debit=receive(SOURCE,archive)
    else:
        p=json.loads(a.provider.read_bytes());require(p['original']==SOURCE,'different original publication')
        outer=tmp/'verified-metadata.zip';debit=receive(p['completed_metadata'],outer)
        with ZipFile(outer) as zz:
            paths=[check_name(m) for m in zz.infolist()]
            require(len(paths)==len(set(paths)),'duplicate metadata member')
            matches=[s for s in paths if PurePosixPath(s).name=='original.zip']
            require(len(matches)==1,'missing original immutable ZIP in metadata')
            n=matches[0];base=n[:-len('original.zip')]
            raw=zz.read(base+'complete-original-provider.json')
            require(pin(raw)==p['provider_member'],'different official metadata provider')
            provider=json.loads(raw);orig_inv=zz.read(base+'all-original-member-inventory.json')
            require(pin(orig_inv)==provider['inventory'],'different original inventory')
            first_debit=zz.read(base+'source-transport.json')
            require(pin(first_debit)==provider['source_transport'],'different original transport')
            require(zz.getinfo(n).file_size==SOURCE['artifact_bytes'],'different original archive size')
            archive=tmp/'original.zip'
            with zz.open(n) as f,archive.open('xb') as g:shutil.copyfileobj(f,g)
        outer.unlink()
        with archive.open('rb') as f:
            h=sha256()
            for block in iter(lambda:f.read(1<<20),b''):h.update(block)
        require(h.hexdigest()==SOURCE['artifact_sha256'],'different original ZIP bytes')
    with ZipFile(archive) as z:
        root,docs,index,record=inspect(z,req)
        space(tmp,record['expanded_bytes'])
        if meta_mode:
            write(tmp/'source-transport.json',debit);write(tmp/'all-original-member-inventory.json',index)
            for n,b in docs.items():(tmp/n).write_bytes(b)
            write(tmp/'complete-original-provider.json',dict(**record,
                inventory=pin((tmp/'all-original-member-inventory.json').read_bytes()),
                source_transport=pin((tmp/'source-transport.json').read_bytes()),strong_etag=debit['strong_etag'],
                new_scientific_units=0,old_log_reads=0))
        else:
            require(all(plain(provider[k])==plain(v) for k,v in record.items()) and index==json.loads(orig_inv),
                    'native checkpoint differs from official original verification')
            stage=tmp/'state';stage.mkdir()
            for s,desc in index.items():
                if desc['directory']:continue
                require(s.startswith(root),'unexpected original object outside checkpoint root')
                rel=s[len(root):];target=stage/rel
                target.parent.mkdir(parents=True,exist_ok=True)
                require(not target.exists(),'duplicate materialized member')
                with z.open(s) as src,target.open('xb') as dst:shutil.copyfileobj(src,dst)
            prior=stage/'previous-natural'/RUN;prior.mkdir(parents=True,exist_ok=False)
            for n,b in docs.items():(prior/n).write_bytes(b)
            (prior/'complete-original-provider.json').write_bytes(raw);(prior/'all-original-member-inventory.json').write_bytes(orig_inv)
            (prior/'first-archive-transport.json').write_bytes(first_debit);write(prior/'verified-metadata-transport.json',debit)
            require(a.existing and a.existing.is_dir() and not (a.existing/'paid').exists(),'ambiguous newly staged ancestor inputs')
            shutil.move(str(a.existing),str(prior/'new-ancestor-administration'))
            stage.rename(a.out)
    if meta_mode:tmp.rename(a.out)
    else:archive.unlink();tmp.rmdir()
    print('R852_FIRST_FAILURE_CHECKPOINT',plain(dict(mode=a.mode,**{k:record[k] for k in
          ('input_identity','original_run','next_unpaid','accepted','events','members','expanded_bytes')},
          new_scientific_evaluations=0,old_log_requests=0)),flush=True)
if __name__=='__main__':main()
