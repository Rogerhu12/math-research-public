"""Restore the complete fifth R811 material namespace and verify every physical original."""
import argparse
import hashlib
import json
import os
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from zipfile import ZipFile

import completed_artifact_prefetch_20261128 as transport
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
from r811_r850_restore_the_third_complete_annulus_checkpoint import data_file,space_plan,verify_headers,write
from r811_read_fifth_complete_material_and_original_columns import CASES,BASE,ROOTS,analyze
from r850_read_second_complete_native_archive_and_costs import binding,check,copy_member,digest,inventory,plain


def administrative_input(a):
    cfg=CASES[a.case]
    prev=(BASE/cfg['request']).read_bytes()
    endpoint=(BASE/cfg['endpoint']).read_bytes()
    body=json.loads(a.provider.read_bytes())
    summary=Path(body['printed_metadata']);printed=summary.read_bytes();small=json.loads(printed)
    check(binding(prev)==cfg['request_pin'] and len(json.loads(prev)['source_sha256'])==cfg['count'] and
          binding(endpoint)==cfg['printed'] and binding(printed)==body['printed_metadata_pin'] and
          small['source']==cfg['source'] and small['provider_member']==body['metadata_member'] and
          body['source']==cfg['source'],'different actual predecessor or published administrative bytes')
    work=Path(os.environ['RUNNER_TEMP'])/('fifth-'+a.case+'-authenticated-metadata')
    work.mkdir(exist_ok=True)
    orig=work/'provider.json';debit=work/'received.json';archive=work/'official-metadata.zip'
    if a.action=='capacity':
        write(debit,transport.receive(body['metadata_allocation'],archive))
        with ZipFile(archive) as z:
            ix=inventory(z.infolist())
            member,=[row['name'] for row in ix if Path(row['name']).name==
                     'complete-'+a.case+'-'+str(cfg['count'])+'-original-provider.json']
            orig.write_bytes(z.read(member))
    raw=orig.read_bytes();rep=json.loads(raw)
    check(binding(raw)==small['provider_member'] and rep['source']==cfg['source'] and rep['source_request']==binding(prev)
          and rep['source_terminal']==binding(endpoint) and rep['inventory']==small['inventory'] and
          rep['counts']==small['counts'] and rep['cost_groups']==small['cost_groups'] and
          rep['strong_etag']==small['strong_etag'] and plain(rep['exact_next'])==plain(small['exact_next']) and
          not rep['full_source_zip_hash_recomputed'] and rep['native_headers_and_complete_payload_hashes_deferred_to_restore']
          and rep['old_logs_read']==rep['science_evaluations']==0 and len(rep['documents'])==small['documents'],
          'different authenticated official metadata content')
    return cfg,body,prev,endpoint,work,raw,rep


def restore(a,cfg,body,prev,endpoint,work,raw,rep):
    root=a.state
    check(root.name==a.case+'-paid-state' and not root.exists() and not root.is_symlink(),'occupied native scientific state')
    stage=root.with_name(root.name+'.restoring');stage.mkdir(exist_ok=False)
    source=dict(cfg['source'],strong_etag=rep['strong_etag'])
    verified=transport.verified_metadata(source)
    with OrderedOriginal(source) as stream,ZipFile(stream) as z:
        infos=z.infolist();idx=inventory(infos);ibytes=plain(idx).encode()
        check(binding(ibytes)==rep['inventory'] and len(infos)==rep['archive_members'] and
              sum(x.file_size for x in infos)==rep['original_uncompressed_bytes'] and
              digest(plain([v['name'] for v in idx]).encode())==rep['ordered_names_sha256'] and
              not any(i.flag_bits&1 for i in infos),'different original physical ZIP directory')
        transport.space(stage,rep['original_uncompressed_bytes']+6*2**30)
        files={};stream.ordered()
        for entry in sorted(infos,key=lambda e:e.header_offset):
            dest=stage/entry.filename
            if entry.is_dir():dest.mkdir(parents=True,exist_ok=True);continue
            pin=copy_member(z,entry,dest);files[entry.filename]=[pin['bytes'],pin['sha256']]
        whole=stream.verify()
    check(whole['bytes']==source['artifact_bytes'] and whole['sha256']==source['artifact_sha256'],'incorrect original whole ZIP')
    check(all(files[n]==[v['bytes'],v['sha256']] for n,v in rep['documents'].items()),'different literal native document')
    older=json.loads((BASE/cfg['provider']).read_bytes())
    end,nxt,counts,anc,pre,stack=analyze(a.case,stage,idx,rep['documents'],older,endpoint)
    groups=plain(counts.pop('groups')).encode()
    check(binding(groups)==rep['cost_groups'] and counts==rep['counts'] and plain(nxt)==plain(rep['exact_next']) and
          plain(stack)==plain(rep['retained_open_starts']) and (not (stage/counts['exact_unpaid_member']).exists()),
          'different fees, pending exact native operand or open transaction stack')
    check(counts['events']['saved']==172838 and rep['total_leaves']==534 and
          end['native_parent']['pending_q']['shape']==[3250] and nxt['key'][5]==end['current']['q'],
          'different active R811 input, original angular donor or whole Householder frontiers')
    old=json.loads((stage/pre/'all-original-member-hashes.json').read_bytes())
    paid={n:v for n,v in old.items() if n.startswith('paid/')}
    check(len(paid)==cfg['previous_paid'] and all(files[n]==v for n,v in paid.items()),'a previously paid original changed')
    for name,original in old.items():
        if name in ROOTS:
            recovered=pre+name
        else:
            recovered=name
        check(files.get(recovered)==original,'historical original member hash differs: '+name)
    headers=verify_headers(stage,files,cfg['identity'])
    check(headers==counts['saved_by_kind'],'all physical semantic headers and the native ledger disagree')
    inp=json.loads((stage/'input-identity.json').read_bytes())
    deps={'R791':a.meridian,'R796':a.cartesian,'R805':a.angular}
    for role,p in deps.items():
        check(p and data_file(p/'completed-provider-receipt.json')==inp['settings']['receipts'][role],
              'different actual immutable physical donor '+role)
    hist=stage/'previous-natural'/str(source['run_id']);hist.mkdir(parents=True,exist_ok=False)
    roots=ROOTS
    for n in roots:shutil.copyfile(stage/n,hist/n)
    (hist/'actual-original-request.json').write_bytes(prev)
    (hist/'complete-original-member-index.json').write_bytes(ibytes)
    (hist/'official-metadata-provider.json').write_bytes(raw)
    (hist/'all-original-cost-groups.json').write_bytes(groups)
    write(hist/'all-original-member-hashes.json',files)
    shutil.copyfile(a.provider,hist/'completed-source-and-metadata.json')
    shutil.copyfile(body['printed_metadata'],hist/'original-metadata-summary.json')
    shutil.copyfile(work/'received.json',hist/'administrative-transfer-receipt.json')
    shutil.copyfile(a.capacity_receipt,hist/'runner-allocation-space.json')
    shutil.copyfile(a.bootstrap,hist/'new-upload-bootstrap.json')
    shutil.copytree(a.ancestor_state,hist/'new-ancestor-administration')
    receipt=dict(source=verified,verified_whole_zip=whole,source_request=binding(prev),verified_original_headers=sum(headers.values()),
                 total_paid_leaves=rep['total_leaves'],archived_fees=counts['events'],source_frontier=nxt,
                 current=end['current']['q'],original_metadata=json.loads((work/'received.json').read_bytes()),
                 old_science_evaluations=0,old_logs_read=0)
    write(hist/'restored-checkpoint-receipt.json',receipt)
    stage.rename(root);transport.emit(receipt)


def main():
    p=argparse.ArgumentParser();p.add_argument('--case',choices=CASES,required=True);p.add_argument('--provider',required=True,type=Path)
    sub=p.add_subparsers(dest='action',required=True);c=sub.add_parser('capacity');c.add_argument('--receipt',type=Path,required=True)
    r=sub.add_parser('restore')
    for n in ('state','meridian','cartesian','angular','speed','bootstrap','ancestor-state','capacity-receipt'):
        r.add_argument('--'+n,type=Path,required=n!='speed')
    a=p.parse_args()
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower(),
          'public administrative allocation required')
    cfg,body,prev,endpoint,work,raw,rep=administrative_input(a)
    if a.action=='capacity':
        space_plan(a,SimpleNamespace(SOURCE=cfg['source']),dict(original_uncompressed_bytes=rep['original_uncompressed_bytes'],
                   original_archive_members=rep['archive_members']))
    else:restore(a,cfg,body,prev,endpoint,work,raw,rep)


if __name__=='__main__':main()
