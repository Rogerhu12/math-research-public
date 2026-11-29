"""Authenticate one completed R862 original-row attribution and extract the paid materials once."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import numpy as np
from completed_artifact_prefetch_20261128 import REPO, receive, require, space
from r851_native_paid_book import plain, rebuild, sha
from r862_receive_all_3884_native_and_three_differentials import safe, pin


def main():
    p=argparse.ArgumentParser()
    for name in ('provider','request84','out'):p.add_argument('--'+name,required=True,type=Path)
    a=p.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'public original-byte allocation required')
    spec=json.loads(a.provider.read_bytes());r84raw=a.request84.read_bytes();r84=json.loads(r84raw)
    require(pin(r84raw)==spec['literal_request_84'] and len(r84['source_sha256'])==84,
            'different actual diagnostic request')
    temp=a.out.with_name(a.out.name+'.receiving')
    require(not a.out.exists() and not temp.exists(),'ambiguous output');temp.mkdir(parents=True)
    space(temp,2*spec['source']['artifact_bytes']+2**30)
    with TemporaryDirectory(prefix='complete-r862-attribution-',dir=temp.parent) as tmp:
        src=Path(tmp)/'all.zip';debit=receive(spec['source'],src)
        with ZipFile(src) as z:
            allnames=[safe(info) for info in z.infolist()];ns=set(allnames)
            require(len(allnames)==len(ns),'duplicate natural member')
            roots=[n[:-len('diagnostic.json')] for n in ns if PurePosixPath(n).name=='diagnostic.json']
            roots=[r for r in roots if {r+'original/original.zip',r+'cost.jsonl',r+'input-identity.json'}<=ns]
            require(len(roots)==1,'ambiguous real completed diagnostic');root=roots[0]
            indices={}
            for info in z.infolist():
                if info.is_dir():continue
                name=info.filename
                require(name.startswith(root),'unexpected sibling original member')
                target=temp/name[len(root):];target.parent.mkdir(exist_ok=True,parents=True)
                h=hashlib.sha256();nb=0
                with z.open(info) as inp,target.open('xb') as out:
                    for b in iter(lambda:inp.read(2**20),b''):
                        out.write(b);h.update(b);nb+=len(b)
                indices[name[len(root):]]=dict(bytes=nb,sha256=h.hexdigest())
    native=json.loads((temp/'original/complete-r862-original-provider.json').read_bytes())
    require(indices['original/original.zip']==dict(bytes=native['source']['artifact_bytes'],sha256=native['source']['artifact_sha256'])
            and indices['original/complete-r862-original-provider.json']==r84['scope']['original_native_provider']
            and native['paid_total']==3884 and native['terminal'] and native['accepted']==0,
            'different true R862 donor')
    for key,name in [('inventory','all-original-member-inventory.json'),('model_index','all-original-models-and-signed-material-units.json'),
                     ('native_final','final.json'),('cost','cost.jsonl')]:
        require(indices['original/'+name]==native[key],'different original native document '+name)
    report=json.loads((temp/'diagnostic.json').read_bytes())
    identity=json.loads((temp/'input-identity.json').read_bytes());ident=sha(plain(identity).encode())
    require(ident==report['identity'] and identity['source']==native['identity'] and
            identity['source_zip']==native['source']['artifact_sha256'] and identity['original_model_index']==native['model_index'] and
            identity['science_source']==r84['scope']['diagnostic_scientific_bindings'] and
            report['kind']=='complete_original_discrepancy_attribution' and report['error'] is None and report['next'] is None and
            report['original_full_columns']==810 and report['original_spectra']==3 and report['original_retained_units']==3884 and
            report['diagnostic_units']==18 and report['new_columns']==report['new_spectra']==report['new_full_signed_trials']==0,
            'different completed attribution or paid physical models')
    starts=Counter();saved={};kind='r862_original_signed_geometry_and_clock_three_term_discrepancy'
    with (temp/'cost.jsonl').open('rb') as cost:
        for raw in cost:
            row=json.loads(raw);key=row['key']
            name=kind+'-'+sha(plain([ident,kind,key]).encode())+'.npz'
            require(row['kind']==kind and key[0]==native['identity'] and row['event'] in ('start','saved'),'different original event')
            if row['event']=='start':starts[name]+=1
            else:
                require(row['file']==name and row['bytes']==indices['units/'+name]['bytes'] and
                        name not in saved,'different original unit')
                saved[name]=row
    require(starts==Counter({n:1 for n in saved}) and len(saved)==18 and
            {n[6:] for n in indices if n.startswith('units/')}==set(saved),'incomplete original attributed units')
    models=json.loads((temp/'original/all-original-models-and-signed-material-units.json').read_bytes())
    k=0
    for model in models:
        for check in model['checks']:
            for i,eps in enumerate(check['literal_checks']['steps']):
                key=[native['identity'],model['stage'],model['q'],check['seed'],eps,check['product'],check['pairs'][i]]
                name=kind+'-'+sha(plain([ident,kind,key]).encode())+'.npz';row=saved[name]
                with np.load(temp/'units'/name,allow_pickle=False) as archive:
                    meta=json.loads(archive['meta'].tobytes())
                    require(meta['id']==ident and meta['key']==key and meta['seconds']==row['seconds'] and meta['kind']==kind,
                            'wrong retained attribution')
                    obj=rebuild(meta['data'],archive)
                require(plain(obj)==plain(report['results'][k]) and obj['old_check']==check['literal_checks']['all_errors'][i],
                        'diagnostic endpoint not equal to its actual retained object')
                k+=1
    brief=[dict(stage=r['stage'],seed=r['seed'],step=r['step'],old_check=r['old_check'],
            components_l2=r['components_l2'],discrepancy_l2=r['discrepancy_l2']) for r in report['results']]
    header={k:v for k,v in report.items() if k!='results'}
    require(k==len(report['results'])==18 and pin(plain(header).encode())==spec['actual_header']
            and pin(plain(brief).encode())==spec['actual_brief'] and ident==spec['identity'],
            'different realized attribution, signs or cost')
    (temp/'whole-diagnostic-all-member-hashes.json').write_text(plain(indices)+'\n')
    receiver=dict(official_source=spec['source'],official_whole_zip=debit,scientific_units=0,
                  original_3884=native['source'],original_real_attribution_cost=indices['cost.jsonl'],
                  actual_attribution_result=indices['diagnostic.json'],all_actual_attributions=18,new_geometry_evaluations=0)
    (temp/'complete-diagnostic-byte-receipt.json').write_text(plain(receiver)+'\n')
    temp.rename(a.out);print('R862_REAL_SECANT_ORIGINALS',plain(receiver),flush=True)


if __name__=='__main__':main()
