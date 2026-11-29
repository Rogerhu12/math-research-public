"""Stage a verified original archive as a donor with immutable paid objects exposed on demand."""
import argparse
import hashlib
import json
import os
from pathlib import Path
from zipfile import ZipFile

import completed_artifact_prefetch_20261128 as transport
from r754_ranged_zip import RangedArchive
from r760_completed_paid23_prefetch import checked_member
from r796_fast_verified_reusable_cartesian_archive import CHUNK, OrderedOriginal, REUSED, SELECTED_NPZ, SELECTED_NPZ_BYTES, original, require_state, selected, write

require=transport.require
digest=transport.digest


def target_dirs(target):
    tmp=target.with_name(target.name+'.receiving')
    require(not target.exists() and not tmp.exists(),'ambiguous destination')
    (tmp/'paid').mkdir(parents=True)
    return tmp


def snapshot_metadata(pin):
    own=json.loads(pin.read_bytes());spec=own['snapshot_provider']
    require(spec['artifact_id']==15299312031 and own['snapshot_receipt_sha256']=='b49d887f5c7d39d9bb78da82e34629bd7cf0235feac4760133645e0c81886602',
            'different original R796 complete-archive builder')
    official=transport.verified_metadata(spec)
    with RangedArchive(spec,authenticated=True) as reader,ZipFile(reader) as z:
        names=z.namelist();require(len(names)==len(set(names)),'ambiguous snapshot names')
        fn='receipt.json';matches=[n for n in names if Path(n).name==fn]
        require(len(matches)==1,'missing or multiple source receipts')
        prefix=matches[0][:-len(fn)]
        raw=z.read(prefix+fn)
        require(digest(raw)==own['snapshot_receipt_sha256'],'different snapshot receipt')
        rec=json.loads(raw)
        inventory=z.read(prefix+'original-member-inventory.json')
        layout=z.read(prefix+'selected-original-layout.json')
        require(digest(inventory)==rec['original_member_inventory_sha256'] and digest(layout)==rec['selected_layout_sha256'],
                'different verified source inventories')
        received=dict(snapshot=official,snapshot_receipt_sha256=digest(raw),metadata_range_bytes=reader.bytes_received)
    return rec,inventory,json.loads(layout),received


def cartesian(a):
    spec=original(a.source);official=transport.verified_metadata(spec)
    rec,inventory,rows,received=snapshot_metadata(a.snapshot)
    require(rec['schema']=='r796-native-Cartesian-material-reuse-v1' and rec['original']==spec and
            rec['source_zip']['sha256']==spec['artifact_sha256'] and rec['source_zip']['bytes']==spec['artifact_bytes'] and
            rec['source_zip']['strong_etag']==spec['strong_etag'] and rec['science']==0 and
            rec['original_build_run']==str(received['snapshot']['run_id']) and rec['original_build_head']==received['snapshot']['head_sha'] and
            rec['retained_native_kinds']==list(REUSED) and rec['native_roots']==spec['native_member_sha256'],'different source provenance')
    inv=json.loads(inventory);roots=spec['native_member_sha256']
    sizes={n:size for n,size,_,_ in inv if selected(n,roots)}
    hashes={n:[size,sha] for n,size,sha,_,_ in rows}
    require(len(inv)==len(set(x[0] for x in inv)) and len(hashes)==len(rows)==len(sizes)==SELECTED_NPZ+4 and
            {n:v[0] for n,v in hashes.items()}==sizes and sum(sizes.values())==SELECTED_NPZ_BYTES+sum(spec['native_member_bytes'].values()),
            'different original selected Cartesian objects')
    tmp=target_dirs(a.target)
    with RangedArchive(spec,authenticated=True) as reader,ZipFile(reader) as z:
        for name,want in roots.items():
            dest=tmp/name;sha=hashlib.sha256();count=0
            with z.open(name) as src,dest.open('xb') as out:
                for data in iter(lambda:src.read(CHUNK),b''):
                    out.write(data);sha.update(data);count+=len(data)
            require([count,sha.hexdigest()]==hashes[name]==[spec['native_member_bytes'][name],want],'different original root')
        require(reader.etag==spec['strong_etag'],'different source ETag')
    require_state({n:(tmp/n).read_bytes() for n in roots if n!='cost.jsonl'},spec)
    (tmp/'member-inventory.json').write_bytes(inventory)
    write(tmp/'staged-member-sha256.json',hashes);write(tmp/'completed-provider-receipt.json',spec)
    tmp.rename(a.target)
    return dict(source=official,signed_original_hashes=received,full_archive_prior_hash=rec['source_zip'],
                all_native_root_bytes_checked=True,paid_members_waiting_for_immutable_reads=SELECTED_NPZ)


def angular(a):
    from collections import Counter
    import struct
    spec=json.loads(a.source.read_bytes());official=transport.verified_metadata(spec)
    require(spec['artifact_id']==15292344857 and spec['artifact_sha256']=='e553659ae2cf59e1a6469410063bdad81167502ea2549bd803c6b32eec85d85c' and
            spec['input_identity']=='d69eae2dad45cb74890b24ffbd8bc53e16b8e51069d95d73edca7381a9a2eebf','different R805 source')
    tmp=target_dirs(a.target);hashes={}
    with OrderedOriginal(spec) as reader,ZipFile(reader) as z:
        all_info=z.infolist();names=[i.filename for i in all_info]
        for i in all_info:checked_member(i)
        require(len(names)==len(set(names))==spec['archive_members'] and sum(i.file_size for i in all_info)==spec['uncompressed_bytes'] and
                digest(transport.plain(names).encode())==spec['ordered_names_sha256'] and not set(names)&{'member-inventory.json','staged-member-sha256.json','completed-provider-receipt.json'},
                'different native R805 ZIP directory')
        inv=[[i.filename,i.file_size,i.compress_size,i.CRC] for i in all_info]
        reader.ordered()
        for info in sorted(all_info,key=lambda i:i.header_offset):
            name=info.filename
            if info.is_dir():continue
            out=None;sha=hashlib.sha256();count=0
            if not name.startswith('paid/'):
                dst=tmp/name;dst.parent.mkdir(parents=True,exist_ok=True);out=dst.open('xb')
            try:
                with z.open(info) as src:
                    for data in iter(lambda:src.read(CHUNK),b''):
                        if out is not None:out.write(data)
                        sha.update(data);count+=len(data)
            finally:
                if out is not None:out.close()
            require(count==info.file_size,'short source member '+name)
            hashes[name]=[count,sha.hexdigest()]
        transfer=reader.verify()
    for n,sha in spec['native_member_sha256'].items():
        require(hashes[n]==[spec['native_member_bytes'][n],sha],'different native R805 root '+n)
    def read(name):return json.loads((tmp/(name+'.json')).read_bytes())
    identity=spec['input_identity'];state=read('continuation');term=read('terminal')
    require(digest(transport.plain(read('input-identity')).encode())==identity==term['input_identity'] and term['error'] is None and
            term['run'].split('-')[0]==str(spec['run_id']) and term['original_meridian']==spec['meridian_identity'] and term['parent_cartesian']==spec['cartesian_identity'] and
            term['accepted']==state['accepted']==1 and state['degree']==5 and term['phase_index']==state['index']==spec['phase_index'] and
            state['phase_order'][state['index']]==1. and len(state['records'])==spec['saved_records'] and
            term['active_operation']==spec['actual_saved_next'] and term['current']==state['current'],'different R805 state')
    q=dict(dtype='<f8',shape=[3250],sha256=digest(struct.pack('<3250d',*state['q'])))
    require(q==state['current']['q']==spec['current_q'] and q['sha256']=='2ebe881bbc85558eec42d6d63b0a1948b97081fc8520bd14898041b0785c3135','different warm field')
    saved=set();events=Counter()
    with (tmp/'cost.jsonl').open('rb') as f:
        for line in f:
            row=json.loads(line);events[row['event']]+=1
            if row['event']!='saved':continue
            fkey=row['kind']+'-'+digest(transport.plain([identity,row['kind'],row['key']]).encode())+'.npz'
            rel='paid/'+fkey
            require(row['file']==fkey and rel not in saved and hashes[rel][0]==row['bytes'],'R805 saved operand differs')
            saved.add(rel)
    require(events==spec['original_events'] and saved=={n for n in hashes if n.startswith('paid/')} and len(saved)==10441,'R805 journal differs')
    write(tmp/'member-inventory.json',inv);write(tmp/'staged-member-sha256.json',hashes);write(tmp/'completed-provider-receipt.json',spec)
    tmp.rename(a.target)
    return dict(source=official,whole_source=transfer,paid_members_fully_hashed=len(saved),original_cost=hashes['cost.jsonl'],current=q)


def main():
    p=argparse.ArgumentParser();p.add_argument('kind',choices=['cartesian','angular']);p.add_argument('--source',type=Path,required=True)
    p.add_argument('--snapshot',type=Path);p.add_argument('--target',type=Path,required=True);p.add_argument('--receipt',type=Path,required=True)
    a=p.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower(),'public runner required')
    report=(cartesian if a.kind=='cartesian' else angular)(a)
    a.receipt.parent.mkdir(parents=True,exist_ok=True)
    write(a.receipt,dict(report,new_science=0,old_logs_read=0,all_original_bytes_available=True))


if __name__=='__main__':main()
