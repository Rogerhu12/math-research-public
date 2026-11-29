"""Stream the second completed R811 archive in native member order and preserve its exact frontier."""
import argparse
from collections import Counter
from hashlib import sha256
import json
import os
from pathlib import Path, PurePosixPath
import shutil
from tempfile import TemporaryDirectory
import time
from zipfile import ZipFile

import completed_artifact_prefetch_20261128 as transport
from r760_completed_paid23_prefetch import CheckpointBytes, checked_member
import r811_read_second_complete_material_column_endpoint as source


def native_headers(stage,files):
    import numpy as np
    prefix=stage/source.PREVIOUS
    inherited=json.loads((prefix/'all-original-member-hashes.json').read_bytes())
    older={n:v for n,v in inherited.items() if n.startswith('paid/') and n.endswith('.npz')}
    source.need(len(older)==57594 and all(files.get(n)==v for n,v in older.items()),
                'previous native byte inventory is incomplete or differs')
    kinds=Counter()
    with (stage/'cost.jsonl').open('rb') as ledger:
        for line in ledger:
            row=json.loads(line)
            if row['event']!='saved':
                continue
            uid=source.plain([source.IDENT,row['kind'],row['key']])
            member='paid/'+row['file']
            source.need(files[member][0]==row['bytes'],'different retained paid size')
            with np.load(stage/member,allow_pickle=False) as f:
                meta=json.loads(f['meta'].tobytes())
                source.need(source.plain(meta['semantic'])==uid,'different embedded native paid identity')
            kinds[row['kind']]+=1
    return kinds


def authentic_metadata(provider,path):
    doc=json.loads(provider.read_bytes())
    source.need(doc['original']==source.SOURCE,'another original scientific source')
    archive=path/'metadata.zip'
    debit=transport.receive(doc['metadata_allocation'],archive)
    with ZipFile(archive) as ar:
        names,_=source.spec_index(ar)
        members=[s for s in names if PurePosixPath(s).name=='complete-r811-second-natural-native-provider.json']
        source.need(len(members)==1,'missing or ambiguous native receipt in certified archive')
        n=members[0];raw=ar.read(n);native=json.loads(raw)
        source.need(source.pin(raw)==doc['metadata_provider_member'] and native['source']==source.SOURCE and
                    native['scientific_evaluations']==0 and native['old_log_reads']==0 and
                    native['official_provider_digest_verified'] and not native['whole_zip_sha256_recomputed_here'],
                    'different complete authenticated metadata')
    archive.unlink()
    return native,raw,debit


def main():
    ap=argparse.ArgumentParser()
    for flag in ('provider','state','meridian','cartesian','angular','donor-transport','bootstrap','request103'):
        ap.add_argument('--'+flag,required=True,type=Path)
    a=ap.parse_args()
    source.need(os.environ.get('GITHUB_ACTIONS')=='true' and
                os.environ.get('GITHUB_REPOSITORY','').lower()==source.REPO.lower(),'public restore only')
    source.need(source.digest(a.request103.read_bytes())==source.REQUEST103 and
                a.donor_transport.is_dir() and a.bootstrap.is_file() and not a.state.exists(),
                'different first continuation, source staging, or destination')
    start=time.monotonic()
    stage=a.state.with_name(a.state.name+'.restoring')
    source.need(not stage.exists(),'ambiguous staging directory')
    stage.mkdir(parents=True)
    with TemporaryDirectory(prefix='r811-metadata-',dir=stage.parent) as tmp:
        native,raw,meta_debit=authentic_metadata(a.provider,Path(tmp))
    spec=dict(source.SOURCE,strong_etag=native['strong_etag'])
    official=transport.verified_metadata(spec)
    with CheckpointBytes(spec) as reader,ZipFile(reader) as ar:
        names,idx=source.spec_index(ar)
        indexraw=source.plain(idx).encode()
        source.need(len(idx)==native['archive_members'] and sum(x['bytes'] for x in idx)==native['uncompressed_bytes'] and
                    source.digest(source.plain([r['name'] for r in idx]).encode())==native['ordered_names_sha256'] and
                    source.pin(indexraw)==native['full_member_index'] and reader.etag==native['strong_etag'],
                    'different complete directory or original identity')
        reserve=transport.space(stage,native['uncompressed_bytes']+6*2**30)
        files={}
        for entry in sorted(ar.infolist(),key=lambda x:x.header_offset):
            checked_member(entry)
            reader.hash_until(entry.header_offset)
            dest=stage/entry.filename
            if entry.is_dir():
                dest.mkdir(parents=True,exist_ok=True)
                continue
            dest.parent.mkdir(parents=True,exist_ok=True)
            size=0;h=sha256()
            with ar.open(entry) as inp,dest.open('xb') as out:
                for buf in iter(lambda:inp.read(1<<20),b''):
                    h.update(buf);size+=len(buf);out.write(buf)
            source.need(size==entry.file_size,'short original native member')
            files[entry.filename]=[size,h.hexdigest()]
        reader.hash_until(reader.length)
        source.need(reader.hashed==source.SOURCE['artifact_bytes'] and
                    reader.ordered.hexdigest()==source.SOURCE['artifact_sha256'],'different complete scientific ZIP')
        received=dict(official_source=official,strong_etag=reader.etag,whole_zip_sha256=reader.ordered.hexdigest(),
                      hashed_bytes=reader.hashed,ranges=reader.ranges,bytes_received=reader.bytes_received,
                      disk_reserve=reserve,duplicate_full_zip_bytes=0)
    source.need(all(files[n]==[z['bytes'],z['sha256']] for n,z in native['native_documents'].items()),
                'different original root or historical document')
    result=source.verify_data(stage,{n:v[0] for n,v in files.items()})
    source.need(source.plain(result)==source.plain(native['actual_state']),'different original fee or progress')
    counts=native_headers(stage,files)
    source.need(dict(counts)==result['all_saved_by_kind'],'embedded native headers or accounting changed')
    inp=json.loads((stage/'input-identity.json').read_bytes())
    for k,base in {'R791':a.meridian,'R796':a.cartesian,'R805':a.angular}.items():
        source.need(source.digest((base/'completed-provider-receipt.json').read_bytes())==inp['settings']['receipts'][k],
                    'different external original source '+k)
    prior=stage/'previous-natural'/str(source.SOURCE['run_id'])
    prior.mkdir(parents=True,exist_ok=False)
    for n in source.ROOT:
        shutil.copyfile(stage/n,prior/n)
    (prior/'complete-r811-second-natural-native-provider.json').write_bytes(raw)
    (prior/'all-original-member-inventory.json').write_bytes(indexraw)
    source.write(prior/'all-original-member-hashes.json',files)
    source.write(prior/'metadata-archive-transport.json',meta_debit)
    shutil.copyfile(a.provider,prior/'official-checkpoint-and-metadata.json')
    shutil.copytree(a.donor_transport,prior/'new-ancestor-administration')
    shutil.copyfile(a.bootstrap,prior/'new-ancestor-administration'/'new-upload-bootstrap.json')
    report=dict(received=received,reported_native_provider=source.pin(raw),metadata_archive=meta_debit,
                original=source.SOURCE,previous_native_files=len(files),all_paid_native_headers=sum(counts.values()),
                original_cost_rows=result['original_events'],pending=result['exact_next'],scientific_evaluations=0,
                old_log_reads=0,administrative_seconds=time.monotonic()-start)
    source.write(prior/'restored-checkpoint-receipt.json',report)
    stage.rename(a.state)
    transport.emit(report)


if __name__=='__main__':
    main()
