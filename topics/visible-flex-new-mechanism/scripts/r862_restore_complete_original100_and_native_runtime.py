"""Restore the full naturally completed R862-100 state following its pre-science import failure."""
import argparse
import hashlib
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import REPO, receive, require, space
from r862_receive_all_3884_native_and_three_differentials import pin, safe


def restore(spec, request100, out):
    require(os.environ.get('GITHUB_ACTIONS')=='true' and
            os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(), 'public original byte recovery required')
    raw_request=request100.read_bytes()
    req=json.loads(raw_request)
    require(pin(raw_request)==spec['actual_request100'] and len(req['source_sha256'])==100 and
            req['runtime']['python']==spec['attempt100_pinned_runtime']['python'] and
            req['runtime']['packages']==spec['attempt100_pinned_runtime']['packages'], 'different original runtime or request')
    stage=out.with_name(out.name+'.receiving')
    require(not out.exists() and not stage.exists(), 'occupied restored science directory')
    stage.mkdir(parents=True)
    source=spec['source']
    space(stage,2*source['artifact_bytes']+2**30)
    with TemporaryDirectory(prefix='r862-complete100-',dir=out.parent) as tmp:
        archive=Path(tmp)/'original.zip'
        transport=receive(source,archive)
        members={}
        old='previous-natural/46257730656-1/'
        with ZipFile(archive) as z:
            names=[safe(info) for info in z.infolist()]
            ns=set(names)
            require(len(ns)==len(names),'duplicate original member')
            tail=old+'complete-transport.json'
            roots=[n[:-len(tail)] for n in ns if n.endswith(tail)]
            require(len(roots)==1,'ambiguous previous restore root')
            root=roots[0]
            require(root+'input-identity.json' in ns and root+old+'original.zip' in ns, 'incomplete restored tree')
            for info in sorted(z.infolist(),key=lambda v:v.header_offset):
                if info.is_dir():
                    continue
                name=info.filename
                require(name.startswith(root),'unexpected original sibling')
                name=name[len(root):]
                path=stage/name
                path.parent.mkdir(parents=True,exist_ok=True)
                h=hashlib.sha256()
                size=0
                with z.open(info) as reader,path.open('xb') as writer:
                    for chunk in iter(lambda:reader.read(2**20),b''):
                        h.update(chunk)
                        size+=len(chunk)
                        writer.write(chunk)
                require(size==info.file_size,'different complete original member size')
                members[name]=dict(bytes=size,sha256=h.hexdigest())

        def raw(name):
            return (stage/name).read_bytes()

        rep=raw(old+'complete-transport.json')
        require(rep.endswith(b'\n') and pin(rep[:-1])==spec['restore94_original_printed_without_lf'],
                'different literal previous receipt')
        rec=json.loads(rep)
        prior=req['scope']['restored_failure']
        require(rec['source']==prior and members[old+'original.zip']==dict(bytes=prior['artifact_bytes'],
                sha256=prior['artifact_sha256']) and rec['original_units']==rec['original_science_seconds']==0
                and rec['original_reads']==3 and rec['original_bytes_read']==345404,
                'missing previously restored 94 archive or its true costs')
        inv=old+'all-original-member-hashes.json'
        require(members[inv]==rec['members_hash'], 'different 94 source inventory')
        expected=json.loads(raw(inv))
        require(len(expected)==rec['original_members'] and all(members[n]==v for n,v in expected.items()),
                'the 100 attempt altered a restored 94 source file')
        require(members['final.json']==rec['native_final']==members[old+'final.json'] and
                members['input-identity.json']==members[old+'input-identity.json'] and
                members.get('continuation.json')==rec['original_checkpoint_file'] and
                members.get('cost.jsonl')==rec['original_cost_file'] and
                not any(n.startswith('units/') for n in members) and
                old+'following-upload-bootstrap.json' in members and old+'following-ledger-interface-audit.json' not in members,
                'unexpected scientific or ledger-fixture output in 100')
        r84=rec['retained_attribution'];r75=rec['retained_original']
        require(r84['all_actual_attributions']==18 and r75['paid_total']==3884 and [s['columns'] for s in r75['stages']]==[106,198,506]
                and r75['cost_by_kind']['r862_complete_world_and_material_singular_spectrum']['saved']==3 and r75['original_R860']['units']==3904 and r75['original_R855_units']==33,
                'incomplete paid scientific ancestry')
        hist=stage/'previous-natural'/(str(source['run_id'])+'-1')
        hist.mkdir(exist_ok=False)
        archive.replace(hist/'original.zip')
        (hist/'actual-request100.json').write_bytes(raw_request)
        (hist/'all-original-100-file-hashes.json').write_text(json.dumps(members,sort_keys=True,separators=(',',':'))+'\n')
        receipt=dict(source=source,transfer=transport,members=len(members),
              inventory=pin((hist/'all-original-100-file-hashes.json').read_bytes()),
              original_runtime_request=pin(raw_request),administrative_failure=spec['recorded_R100_administrative_failure'],
              original94_restore_receipt=members[old+'complete-transport.json'],
              imported_scientific_entry_started=False,original100_scientific_units=0,original100_scientific_seconds=0,
              inherited_final=rec['native_final'],inherited_next=rec['actual_next'],previous_R94=rec,
              original_first_log_pin=spec['first_failure_log_read_once'],old_log_requests=0,new_scientific_evaluations=0)
        (hist/'complete-100-transfer.json').write_text(json.dumps(receipt,sort_keys=True,separators=(',',':'))+'\n')
    stage.rename(out)
    print('R862_COMPLETE_ORIGINAL100_RESTORED',json.dumps(receipt,sort_keys=True,separators=(',',':')),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for name in ('provider','request100','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args()
    restore(json.loads(args.provider.read_bytes()),args.request100,args.out)
