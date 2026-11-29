"""Finish the R850 third metadata receipt from the documents already received."""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import time
from zipfile import ZipFile

import completed_artifact_prefetch_20261128 as transport
import r850_read_third_complete_annulus_endpoint_and_costs as src

FAILED=dict(run_id=46267930986,job_id=141362016765,head_sha='6390c2771b3b84a7fab6c175e74a1bb9ca7f6a64',
            naturally_completed_at='2026-11-29T13:32:24Z',expected_conclusion='failure',
            artifact_id=15313095741,artifact_bytes=110409585,
            artifact_sha256='1ebd461a099e7262f7826f8a18bbb4bfb057b6e44e41d7c8f2e31d00d062c1e7')
check=src.check


def read_staged(z,info,path,size,crc):
    stat=z.getinfo(info)
    check(stat.file_size==size and stat.CRC==crc,'original size or CRC differs '+info)
    return src.copy_member(z,stat,path)


def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower(),'public hosted receive only')
    req=Path(src.REQUEST).read_bytes();source_req=json.loads(req);cfg=Path(src.PROVIDER).read_bytes()
    check(src.binding(req)==dict(bytes=44212,sha256='943f327f707d24d3964e92ede27a8bedd0d7b57313e36c10f5ffec07a70655c0')
          and len(source_req['source_sha256'])==220 and src.digest(cfg)==source_req['source_sha256'][src.PROVIDER],
          'different original 220 schedule or native checkpoint metadata')
    a.out.mkdir(parents=True,exist_ok=False);start=time.monotonic()
    inherited=a.out/'previous-administrative';inherited.mkdir()
    prior=inherited/'entire-failed-metadata.zip';debit=transport.receive(FAILED,prior)
    original=transport.verified_metadata(src.SOURCE)
    # One original directory read establishes the current strong ETag and ties
    # every string in the saved directory to the immutable original scientific ZIP.
    with src.RangedArchive(src.SOURCE,authenticated=True) as rd,ZipFile(rd) as scientific:
        true_index=src.inventory(scientific.infolist())
        check(not any(i.flag_bits & 1 for i in scientific.infolist()),'encrypted original')
        full_index=src.plain(true_index).encode();tag=rd.etag;nr=rd.ranges;section=rd.bytes_received
    with ZipFile(prior) as z:
        items=src.inventory(z.infolist());names={r['name'] for r in items if not r['name'].endswith('/')}
        hits=[n for n in names if PurePosixPath(n).name=='complete-original-member-index.json' and
              n[:-len('complete-original-member-index.json')]+'original-request.json' in names and
              n[:-len('complete-original-member-index.json')]+'native/terminal.json' in names]
        check(len(hits)==1,'missing or ambiguous completed original index')
        ix=hits[0];prefix=ix[:-len('complete-original-member-index.json')]
        check(z.read(ix)==full_index and z.read(prefix+'original-request.json')==req,'staged original index or request differs')
        docs={};native=a.out/'native';expected={ix,prefix+'original-request.json'}
        for i in true_index:
            n=i['name']
            if n.endswith(('.json','.jsonl')):
                staged=prefix+'native/'+n;expected.add(staged)
                docs[n]=read_staged(z,staged,native/n,i['bytes'],i['CRC32'])
        check(names==expected,'unexpected or missing administratively recovered member')
    (a.out/'original-request.json').write_bytes(req);(a.out/'complete-original-member-index.json').write_bytes(full_index)
    end,counts,previous=src.analyze(native,true_index,docs,json.loads(cfg))
    groups=src.plain(counts.pop('groups')).encode();(a.out/'all-original-cost-groups.json').write_bytes(groups)
    result=dict(source=src.SOURCE,official=original,strong_etag=tag,source_request=src.binding(req),inventory=src.binding(full_index),
                ordered_names_sha256=src.digest(src.plain([x['name'] for x in true_index]).encode()),archive_members=len(true_index),
                original_uncompressed_bytes=sum(x['bytes'] for x in true_index),documents=docs,cost_groups=src.binding(groups),
                counts=counts,current=end['current']['q'],exact_next=src.NEXT,accepted=end['accepted'],previous_metadata=previous['source'],
                previous_native_provider=docs[src.PRE+'original-official-native-metadata.json'],previous_root=src.PRE,
                previous_paid=189567,total_leaves=counts['saved_by_kind'][src.LEAF],new_leaves=122,preserved_original_cost_prefix=True,
                full_source_zip_hash_recomputed=False,native_headers_and_complete_payload_hashes_deferred_to_restore=True,
                old_logs_read=0,science_evaluations=0,failed_metadata_source=FAILED,complete_failed_source_verification=debit,
                original_scientific_directory_range_requests=nr,original_scientific_directory_bytes=section,
                repeated_original_scientific_member_payloads=0,previous_metadata_documents_recovered=len(docs),
                previous_input_sources=['complete-original-member-index.json','original-request.json','native/'],
                elapsed=time.monotonic()-start)
    raw=(src.plain(result)+'\n').encode();(a.out/'complete-r850-220-original-provider.json').write_bytes(raw)
    print('R850_220_RECOVERED_COMPLETE_ORIGINAL_METADATA',src.plain(dict(provider_member=src.binding(raw),**result)),flush=True)


if __name__=='__main__':main()
