"""Restore the exact two original R765 scientific donors from their eight completed transport segments."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import require, verified_metadata
from completed_r765_paid64_durable_transport_20261129 import ARCHIVES, OLD, PRIOR_PARTS, RELAY_HEAD, RELAY_RUN
from completed_r760_paid64_transport_ranges_20261129 import PAGE, SPAN, identity
from r754_ranged_zip import api
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
from r827_r829_complete_natural_records import inventory, plain


def restore_donors(directory):
    old=json.loads(OLD.read_bytes())
    with api('/actions/runs/'+str(RELAY_RUN)+'/artifacts?per_page=100') as stream:
        collection={a['id']:a for a in json.load(stream)['artifacts']}
    out={}
    for j,donor in enumerate(old['external_donors']):
        source=json.loads(Path(donor['metadata']).read_bytes())
        pin=(source['artifact_id'],source['artifact_bytes'],source['artifact_sha256'])
        require(pin==ARCHIVES[j+1],'different external scientific donor '+donor['role'])
        official=verified_metadata(source)
        dest=Path(donor['destination'])
        total=hashlib.sha256();received=0;segments=[];tag=source.get('strong_etag')
        parts=PRIOR_PARTS[4*j:4*j+4]
        with dest.open('xb') as writer:
            for index,artifact_id,archive_bytes,archive_sha in parts:
                item=collection[artifact_id];name='r76544-full-'+str(RELAY_RUN)+'-'+str(index)
                require(item['name']==name and not item['expired'] and item['size_in_bytes']==archive_bytes
                        and item['digest']=='sha256:'+archive_sha and item['workflow_run']['id']==RELAY_RUN
                        and item['workflow_run']['head_sha']==RELAY_HEAD,'different durable relay '+name)
                spec=dict(run_id=RELAY_RUN,head_sha=RELAY_HEAD,artifact_id=artifact_id,
                          artifact_bytes=archive_bytes,artifact_sha256=archive_sha)
                start=received;stop=min(start+SPAN,pin[1]);expect=identity(index,source,start,stop)
                part='piece-%02d'%index
                with OrderedOriginal(spec) as rd,ZipFile(rd) as z:
                    inventory(z.infolist())
                    require(set(z.namelist())=={part+'.bin',part+'.json'},'different range contents '+name)
                    # The original manifest must already agree before any bytes are appended.
                    raw=z.read(part+'.json');doc=json.loads(raw)
                    require(doc['source']==expect and doc['complete'] and doc['scientific_evaluations']==0
                            and doc['committed_bytes']==stop-start and doc['strong_etag'].startswith('"')
                            and doc['strong_etag'].endswith('"') and tag in (None,doc['strong_etag']),
                            'different original range manifest '+name)
                    tag=doc['strong_etag'];spec['strong_etag']=rd.directory.etag
                    infos=z.infolist();rd.ordered();piece=hashlib.sha256()
                    for e in sorted(infos,key=lambda entry:entry.header_offset):
                        if e.filename==part+'.json':
                            require(z.read(e)==raw,'different original range metadata during streaming')
                            continue
                        with z.open(e) as inp:
                            for pagehash in doc['page_sha256']:
                                count=min(PAGE,stop-received);data=inp.read(count)
                                require(count>0 and len(data)==count and hashlib.sha256(data).hexdigest()==pagehash,
                                        'different original donor page '+name)
                                writer.write(data);piece.update(data);total.update(data);received+=len(data)
                            require(received==stop and not inp.read(1) and piece.hexdigest()==doc['committed_sha256'],
                                    'different complete donor range '+name)
                    complete=rd.verify()
                (directory/(part+'.json')).write_bytes(raw)
                segments.append(dict(name=name,source=spec,whole=complete,original=expect,
                                     original_range_sha256=piece.hexdigest()))
        require(received==pin[1] and total.hexdigest()==pin[2],'different whole external donor '+donor['role'])
        out[donor['role']]=dict(source=source,official=official,original_path=str(dest),
            whole=dict(bytes=received,sha256=total.hexdigest()),ranges=segments)
    (directory/'eight-donor-ranges.json').write_text(plain(out)+'\n')
    return out
