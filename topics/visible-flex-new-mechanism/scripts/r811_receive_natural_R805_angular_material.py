"""Restore every native R805 byte for the first R811 fixed-material allocation."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import struct
import time
import zipfile

import completed_artifact_prefetch_20261128 as transport
from r760_completed_paid23_prefetch import CheckpointBytes, checked_member


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--provider',required=True,type=Path)
    ap.add_argument('--angular',required=True,type=Path)
    ap.add_argument('--state',required=True,type=Path)
    a=ap.parse_args();require=transport.require
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower(),
            'The original R805 provider may only be staged in the public Actions allocation.')
    spec=json.loads(a.provider.read_bytes());start=time.monotonic()
    require(spec['artifact_id']==15292344857 and spec['artifact_sha256']=='e553659ae2cf59e1a6469410063bdad81167502ea2549bd803c6b32eec85d85c'
            and spec['input_identity']=='d69eae2dad45cb74890b24ffbd8bc53e16b8e51069d95d73edca7381a9a2eebf',
            'Different R805 scientific input or different enclosing allocation.')
    tmp=a.angular.with_suffix('.receiving')
    require(not a.angular.exists() and not tmp.exists(),'Ambiguous byte-reception directory.')
    tmp.mkdir(parents=True)
    receipt=a.state/'administrative-input'/('r811-native-angular-'+os.environ['GITHUB_RUN_ID']+'.json')
    receipt.parent.mkdir(parents=True,exist_ok=True)
    report=dict(complete=False,source_run=spec['run_id'],old_log_reads=0,new_science=0)
    try:
        provider=transport.verified_metadata(spec)
        with CheckpointBytes(spec) as rd,zipfile.ZipFile(rd) as ar:
            infos=ar.infolist();names=[v.filename for v in infos]
            total=sum(v.file_size for v in infos)
            require(len(names)==len(set(names))==spec['archive_members'] and total==spec['uncompressed_bytes']
                    and rd.etag==spec['strong_etag'] and transport.digest(transport.plain(names).encode())==spec['ordered_names_sha256'],
                    'The complete original native R805 directory or ETag differs.')
            for v in infos:checked_member(v)
            extra={'member-inventory.json','staged-member-sha256.json','completed-provider-receipt.json'}
            require(not set(names)&extra,'The input archive already reserves a receiver output name.')
            capacity=transport.space(tmp,total+6*2**30)
            hashes={};inventory=[[v.filename,v.file_size,v.compress_size,v.CRC] for v in infos]
            for v in sorted(infos,key=lambda it:it.header_offset):
                target=tmp/v.filename;rd.hash_until(v.header_offset)
                if v.is_dir():target.mkdir(parents=True,exist_ok=True);continue
                target.parent.mkdir(parents=True,exist_ok=True)
                digest=hashlib.sha256()
                with ar.open(v) as src,target.open('xb') as dst:
                    for chunk in iter(lambda:src.read(2**20),b''):
                        dst.write(chunk);digest.update(chunk)
                n=target.stat().st_size
                require(n==v.file_size,'Truncated original '+v.filename)
                hashes[v.filename]=[n,digest.hexdigest()]
            rd.hash_until(rd.length)
            require(rd.hashed==rd.length and rd.ordered.hexdigest()==spec['artifact_sha256'],
                    'Whole R805 native artifact failed its SHA256.')
            required=spec['native_member_sha256']
            require(set(required)=={'terminal.json','continuation.json','input-identity.json','cost.jsonl'}
                    and all(hashes[k]==[spec['native_member_bytes'][k],v] for k,v in required.items()),
                    'Different original native documents or cumulative cost.')
            read=lambda n:json.loads((tmp/(n+'.json')).read_bytes())
            inp,term,state=(read(n) for n in ('input-identity','terminal','continuation'))
            identity=transport.digest(transport.plain(inp).encode())
            require(identity==spec['input_identity']==term['input_identity']
                    and term['run'].split('-')[0]==str(spec['run_id']) and term['error'] is None
                    and term['original_meridian']==spec['meridian_identity'] and term['parent_cartesian']==spec['cartesian_identity']
                    and state['accepted']==term['accepted']==1 and state['degree']==5
                    and state['index']==term['phase_index']==spec['phase_index']
                    and state['phase_order'][state['index']]==1.
                    and term['active_operation']==spec['actual_saved_next'] and term['current']==state['current']
                    and state['q'] is not None and len(state['q'])==3250 and len(state['records'])==spec['saved_records'],
                    'Different actual R805 parent, original scientific frontier or cumulative accepted count.')
            events=Counter();paid=set()
            with (tmp/'cost.jsonl').open('rb') as stream:
                for line in stream:
                    entry=json.loads(line);events[entry['event']]+=1
                    if entry['event']!='saved':continue
                    kind,key=entry['kind'],entry['key']
                    name=kind+'-'+transport.digest(transport.plain([identity,kind,key]).encode())+'.npz'
                    rel='paid/'+name
                    require(name==entry['file'] and rel not in paid and hashes[rel][0]==entry['bytes'],
                            'Different native paid file or duplicated original saved fee.')
                    paid.add(rel)
            require(dict(events)==spec['original_events'] and paid=={n for n in hashes if n.startswith('paid/')},
                    'Different paid inventory, original failed warm operation or complete original cost.')
            q=dict(dtype='<f8',shape=[3250],sha256=transport.digest(struct.pack('<3250d',*state['q'])))
            require(q==spec['current_q'] and q['sha256']=='2ebe881bbc85558eec42d6d63b0a1948b97081fc8520bd14898041b0785c3135'
                    and state['current']['q']==q,'Different 3,250-parameter physical field.')
            (tmp/'member-inventory.json').write_text(transport.plain(inventory)+'\n')
            (tmp/'staged-member-sha256.json').write_text(transport.plain(hashes)+'\n')
            (tmp/'completed-provider-receipt.json').write_text(transport.plain(spec)+'\n')
            tmp.rename(a.angular)
            report.update(complete=True,provider=provider,capacity=capacity,original_members=len(infos),restored_bytes=total,
                          complete_zip_bytes_hashed=rd.hashed,complete_zip_sha256=rd.ordered.hexdigest(),range_count=rd.ranges,
                          original_ranges_received_bytes=rd.bytes_received,etag=rd.etag,original_current=q,
                          original_pending=term['active_operation'],original_cost=hashes['cost.jsonl'])
    finally:
        report['administrative_seconds']=time.monotonic()-start
        receipt.write_text(transport.plain(report)+'\n')
        transport.emit(report)


if __name__=='__main__':main()
