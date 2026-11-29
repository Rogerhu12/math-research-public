"""Read the completed R862-105 scientific archive and the original archives from 100, 94, 84 and 75."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path,PurePosixPath
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import numpy as np
from completed_artifact_prefetch_20261128 import REPO,receive,require,space
from r851_native_paid_book import plain,sha
from r862_receive_all_3884_native_and_three_differentials import safe,pin


def verify_saved(path,row,ident,run):
    with np.load(path,allow_pickle=False) as data:
        doc=json.loads(data['meta'].tobytes())
    require(doc['id']==ident and doc['run']==run and doc['kind']==row['kind'] and
            plain(doc['key'])==plain(row['key']) and doc['seconds']==row['seconds'] and
            path.stat().st_size==row['bytes'],'different R862-94 native object '+path.name)


def main():
    cli=argparse.ArgumentParser()
    for n in ('provider','request94','request100','request105','out'):cli.add_argument('--'+n,type=Path,required=True)
    a=cli.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'public original-byte allocation required')
    spec=json.loads(a.provider.read_bytes());reqraw=a.request94.read_bytes();req=json.loads(reqraw)
    require(pin(reqraw)==spec['actual_request94'] and len(req['source_sha256'])==94,'different actual prior request')
    actual100=a.request100.read_bytes();req100=json.loads(actual100)
    require(pin(actual100)==spec['actual_request100'] and len(req100['source_sha256'])==100 and
            all(req100['source_sha256'].get(k)==v for k,v in req['source_sha256'].items()) and
            req100['scope']['original_scientific_identity']=='e0db476955718dedcada8054c6b5db5244fd4c8db171c44273a7b833776a7e59'
            and req100['scope']['restored_failure']['artifact_sha256']=='8f7f77db00a3798c57e6563af340b6ac9f80d6adc29ae7cbedba5a1ad8731083',
            'different complete ledger continuation')
    actual105=a.request105.read_bytes();req105=json.loads(actual105)
    require(pin(actual105)==spec['actual_request105'] and len(req105['source_sha256'])==105 and
            all(req105['source_sha256'].get(k)==v for k,v in req100['source_sha256'].items()) and
            req105['scope']['scientific_bindings']==req['scope']['scientific_bindings'] and
            req105['scope']['original100_new_scientific_units']==req105['scope']['original100_new_scientific_seconds']==0 and
            req105['runtime']==req100['runtime'],'different original 105 scientific runtime, ledger or schedule')
    source=spec['source'];run=str(source['run_id'])+'-1'
    require(source['run_id'] not in (46259914895,46257730656),'a pre-science failure is not the R876 physical source')
    stage=a.out.with_name(a.out.name+'.receiving')
    require(not a.out.exists() and not stage.exists(),'occupied original output');stage.mkdir(parents=True)
    space(stage,2*source['artifact_bytes']+2**30)
    with TemporaryDirectory(prefix='r876-physical-source-',dir=stage.parent) as tmp:
        arc=Path(tmp)/'complete.zip';debit=receive(source,arc)
        with ZipFile(arc) as z:
            names=[safe(i) for i in z.infolist()];ns=set(names)
            require(len(names)==len(ns),'duplicate original R862 entry')
            roots=[n[:-len('final.json')] for n in ns if PurePosixPath(n).name=='final.json']
            roots=[r for r in roots if {r+'cost.jsonl',r+'continuation.json',r+'input-identity.json',
                r+'original-attribution/complete-diagnostic-byte-receipt.json',
                r+'original-attribution/original/original.zip'}<=ns]
            require(len(roots)==1,'ambiguous original R862-94 material output');root=roots[0]
            space(stage,sum(info.file_size for info in z.infolist() if not info.is_dir())+2**30)
            hashes={}
            for info in z.infolist():
                if info.is_dir():continue
                require(info.filename.startswith(root),'unexpected sibling file')
                n=info.filename[len(root):];dst=stage/n;dst.parent.mkdir(exist_ok=True,parents=True)
                size=0;digest=hashlib.sha256()
                with z.open(info) as inp,dst.open('xb') as out:
                    for b in iter(lambda:inp.read(2**20),b''):out.write(b);size+=len(b);digest.update(b)
                require(size==info.file_size,'incomplete original '+n)
                hashes[n]=dict(bytes=size,sha256=digest.hexdigest())
        arc.replace(stage/'r876-immutable-original105.zip')
    def read(n):return json.loads((stage/n).read_bytes())
    p84='original-attribution/'
    pins=read(p84+'whole-diagnostic-all-member-hashes.json')
    for n,v in pins.items():require(hashes[p84+n]==v,'changed previous genuine R862-84 member '+n)
    prior=read(p84+'complete-diagnostic-byte-receipt.json')
    require(prior['official_source']==req['scope']['complete_attribution_source'] and
            prior['official_source']['artifact_sha256']=='59102541b0a212a69e932421b7aaab982ae97d693624cc393994eb512ca040e9',
            'different original attribution')
    require(prior['all_actual_attributions']==18 and prior['scientific_units']==0 and
            pins['original/original.zip']==dict(bytes=540576915,sha256='37efece62cb7db9f8590728e5c89c55ffdc90c665db0d6dbd354b8b2649c895c'),
            'different original 3884- or 18-unit parent')
    parent=read(p84+'original/complete-r862-original-provider.json')
    original_inv=read(p84+'original/all-original-member-inventory.json')
    require(parent['paid_total']==3884 and parent['accepted']==0 and parent['terminal'] and
            prior['original_3884']==parent['source'] and prior['original_real_attribution_cost']==pins['cost.jsonl'] and
            prior['actual_attribution_result']==pins['diagnostic.json'],'missing original signed rows or costs')
    # Reuse the compact donor already present in the 94 state. Check every one of
    # its original bytes against the earliest 3884-member inventory as well.
    prefix=parent['native_root']+'original-r860-compact/'
    inherited_files={n[len(prefix):]:v for n,v in original_inv.items() if n.startswith(prefix)}
    require(inherited_files and all(hashes['r860-compact/'+n]==dict(bytes=v['bytes'],sha256=v['sha256']) for n,v in inherited_files.items()),
            'different actual installed R860 compact')
    prev='previous-natural/46257730656-1/'
    original94=read(prev+'complete-transport.json')
    failed94=read(prev+'final.json')
    require(original94['source']==req100['scope']['restored_failure'] and original94['original_units']==0 and
            original94['original_science_seconds']==0 and original94['original_reads']==3 and
            original94['original_bytes_read']==345404 and failed94['actual']['accepted']==0 and
            failed94['identity']==req100['scope']['original_scientific_identity'] and
            hashes[prev+'original.zip']==dict(bytes=651280637,sha256=original94['source']['artifact_sha256']) and
            hashes[prev+'actual-request94.json']==pin(reqraw) and
            hashes[prev+'all-original-member-hashes.json']==original94['members_hash'],
            'missing original zero-new-unit failure or complete 94 ZIP')
    prev100='previous-natural/46259914895-1/'
    orig100=read(prev100+'complete-100-transfer.json')
    require(orig100['source']==req105['scope']['original100_failure'] and
            orig100['source']['artifact_sha256']=='c3ed73e5a057253398774e62f58dd29c902fefee715fc09edab15832dfc5d999' and
            hashes[prev100+'original.zip']==dict(bytes=1302685363,sha256=orig100['source']['artifact_sha256']) and
            hashes[prev100+'actual-request100.json']==orig100['original_runtime_request']==pin(actual100) and
            orig100['original100_scientific_units']==orig100['original100_scientific_seconds']==0 and
            orig100['imported_scientific_entry_started'] is False and orig100['previous_R94']==original94 and
            hashes[prev100+'all-original-100-file-hashes.json']==orig100['inventory'] and
            hashes[prev+'complete-transport.json']==orig100['original94_restore_receipt'],
            'missing the earlier 100 whole archive, earlier 94 transfer, or runtime-failure evidence')
    inv100=read(prev100+'all-original-100-file-hashes.json')
    require(len(inv100)==orig100['members'] and all(hashes.get(n)==v for n,v in inv100.items()
            if n not in ('final.json','continuation.json','cost.jsonl','input-identity.json')),
            'a recovered immutable native file changed')
    audit='administration/'+run+'/'
    require(audit+'upload-bootstrap.json' in hashes and audit+'ledger-interface-audit.json' in hashes,
            'missing successful runtime and ledger audit from the actual 105 allocation')
    interface=read(audit+'ledger-interface-audit.json')
    require(interface['original_saved']==3884 and interface['original_array_bytes_read']==0 and
            interface['recovered_child_alias'] and interface['recovered_failed_alias'] and interface['recovered_rename'],
            'original ledger administrative preflight missing')
    final=read('final.json');state=read('continuation.json');inp=read('input-identity.json')
    ident=sha(plain(inp).encode());literal=(stage/'final.json').read_bytes()
    require(literal.endswith(b'\n') and pin(literal[:-1])==spec['printed_native'] and ident==final['identity']==state['identity']
            and final['actual']==state and inp['science']==req['scope']['scientific_bindings']
            and inp['parent']==parent['identity'] and inp['zip']==parent['source']['artifact_sha256']
            and inp['model_index']==parent['model_index'] and final['old_R862']['paid_units']==3884 and
            final['old_R862']['columns']==[106,198,506] and final['old_R862']['spectra']==3,
            'different complete signed physical continuation')
    counts=Counter();starts=Counter();stops=Counter();saved={};failed_domains={}
    with (stage/'cost.jsonl').open('rb') as ledger:
        for line in ledger:
            row=json.loads(line);event,kind,key=(row[k] for k in ('event','kind','key'));counts[event]+=1
            fn=kind+'-'+sha(plain([ident,kind,key]).encode())+'.npz'
            require(event in ('start','saved','failed') and row.get('run',run)==run and
                    row.get('file',fn)==fn,'changed actual science operation')
            if event=='start':starts[fn]+=1;continue
            stops[fn]+=1
            if event=='failed':
                if row.get('domain'):failed_domains[fn]=row
                continue
            require(fn not in saved and hashes['units/'+fn]['bytes']==row['bytes'],'missing or duplicate paid object')
            verify_saved(stage/'units'/fn,row,ident,run);saved[fn]=row
    require(all(starts[n]>=cnt for n,cnt in stops.items()) and len(saved)==final['all_new_units'] and
            len(failed_domains)==final['failed_domains'] and set(saved)=={n[6:] for n in hashes if n.startswith('units/')},
            'incomplete R862-94 ledger')
    nex=final['next']
    if final['kind']=='paid_partial':
        require(nex is not None and nex['kind']+'-'+sha(plain([ident,nex['kind'],nex['key']]).encode())+'.npz' not in saved,
                'missing or already-paid frontier')
    else:require(nex is None,'unexpected unfinished operation')
    require(final['error']==spec.get('original_scientific_error') and final['all_new_units']>0 and
            final['new_science']>0,'no actual new physical computation or different original scientific outcome')
    require(int(state['accepted'])==sum(v['accepted'] for v in state['history'])+
            (state['current']['accepted'] if state['current'] is not None else 0),'lost actual parent acceptances')
    for n,obj in [('r876-parent-all-member-hashes.json',hashes),('r876-original-105-domain-failures.json',failed_domains)]:
        (stage/n).write_text(plain(obj)+'\n')
    rec=dict(source=source,whole=debit,identity=ident,literal94request=pin(reqraw),
             literal100request=pin(actual100),literal105request=pin(actual105),original_failed_94=original94,
             original_failed_100=orig100,original105_ledger_audit=hashes[audit+'ledger-interface-audit.json'],
             original105_upload_bootstrap=hashes[audit+'upload-bootstrap.json'],counted_events=dict(counts),
             original_physical_native=len(saved),original_physical_science=final['new_science'],
             original_physical_archive_io=final['new_archive_io'],physical_checkpoint=hashes['continuation.json'],actual_next=nex,
             original_physical_cost=hashes['cost.jsonl'],accepted=state['accepted'],original_84=prior,
             original_75=parent,earliest_original_models=parent['model_index'],scientific_evaluations=0,old_log_reads=0)
    (stage/'complete-r876-physical-parent.json').write_text(plain(rec)+'\n')
    stage.rename(a.out);print('R876_COMPLETE_PHYSICAL_INPUT',plain(rec),flush=True)


if __name__=='__main__':main()
