"""Pure-byte R778 receiver for the naturally completed R773 terminal and its genuine donors."""
import hashlib
import json
import os
from pathlib import Path
import time
import zipfile

from completed_artifact_prefetch_20261128 import receive, require, plain
import r773_original_bytes_prepare as prior


def protect(raw,n,h,what):
    require(len(raw)==n and hashlib.sha256(raw).hexdigest()==h,'Original bytes differ: '+what)


def ingest_parent(z,spec,dest,report):
    index=prior.unpack_index(z)
    def restore(name,n,h):
        require(name in index and index[name].file_size==n,'Missing original R773 object: '+name)
        raw=z.read(name);protect(raw,n,h,name)
        with (dest/name).open('xb') as out:out.write(raw)
        report['r773_objects'].append([name,n,h])
        return raw
    final=json.loads(restore('final.json',84389,spec['literal_sha256']))
    ledger=json.loads(restore('ledger.json',641194,spec['ledger_sha256']))
    require(final['fingerprint']==ledger['fingerprint']==spec['fingerprint'] and final['kind']=='terminal',
            'Different original R773 field.')
    require(len(ledger['kept'])==5284 and len(final['x'])==501 and final['trust']==3 and final['frozen'] is None,
            'Unexpected R773 completed state.')
    from struct import pack
    require(hashlib.sha256(pack('<501d',*final['x'])).hexdigest()==spec['parameters_sha256'],
            'Actual R773 terminal parameter bytes differ.')
    groups={'prepared_':12,'native_':1086,'deep_modes_':10,'genuine_R745_original_source_and_common_seed':1}
    for prefix,count in groups.items():
        selected=sorted(k for k in ledger['kept'] if k.startswith(prefix))
        require(len(selected)==count,'Wrong original R773 retained family: '+prefix)
        for key in selected:
            require(key.replace('_','').replace('-','').isalnum(),'Unexpected original R773 internal key.')
            restore(key+'.npz',*ledger['kept'][key])
    report['original_R773_counts']=ledger['counts']
    report['original_R773_seconds']=ledger['cumulative_seconds']
    return ledger


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public',
            'Only this public Actions runner can receive these records.')
    started=time.monotonic();temp=Path(os.environ['RUNNER_TEMP'])
    paid=temp/'r778-paid';paid.mkdir(exist_ok=True,parents=True)
    out=Path('r778-original-r773');out.mkdir(exist_ok=False)
    prior.OUTPUT.mkdir(exist_ok=False)
    req=json.loads(Path(os.environ['R778_REQUEST']).read_bytes());src=req['completed_sources']
    report=dict(original_archives=[],r773_objects=[],members=[],completed=False,
                new_scientific_evaluations=0,old_log_requests=0,consumer_run=os.environ['GITHUB_RUN_ID'])
    path=paid/'completed-input-transport.json'
    try:
        spec=src['r773']['archive'];p=temp/'r778-parent-R773.zip'
        report['original_archives'].append(receive(spec,p))
        with zipfile.ZipFile(p) as z:
            ledger=ingest_parent(z,src['r773'],out,report)
        p.unlink()
        obj=ledger['semantic']['originals']
        orig=prior.TOPIC/'computations'/'request-r773-actual-two-valley-finite-height-20261128.json'
        raw=orig.read_bytes()
        require(hashlib.sha256(raw).hexdigest()==src['r773_original_request_sha256']
                and json.loads(raw)['completed_sources']==obj,'Input ancestry differs from its original byte contract.')
        for kind,fn in (('r745_archive',prior.ingest745),('r738_receiver',prior.ingest738)):
            spec=obj[kind];report['current_artifact']=spec['artifact_id']
            p=temp/('r778-prior-'+str(spec['artifact_id'])+'.zip')
            report['original_archives'].append(receive(spec,p))
            with zipfile.ZipFile(p) as z:fn(z,prior.unpack_index(z),obj,report)
            p.unlink()
            report['administrative_seconds']=time.monotonic()-started
            path.write_text(plain(report)+'\n')
        for name,item in obj['published_original_finals'].items():
            original=prior.TOPIC/'computations'/item['original'];raw=original.read_bytes()
            protect(raw,item['bytes'],item['sha256'],name)
            with (prior.OUTPUT/name).open('xb') as f:f.write(raw)
            report['members'].append(dict(repository_path=str(original),destination=name,bytes=len(raw),sha256=item['sha256']))
        report['completed']=True
    finally:
        report['administrative_seconds']=time.monotonic()-started
        path.write_text(plain(report)+'\n')
        print('R778_TRANSPORT '+plain({k:v for k,v in report.items() if k not in ('r773_objects','members')}),
              'RETAINED_ORIGINAL_OBJECTS',len(report['r773_objects']),'OTHER_MEMBERS',len(report['members']),flush=True)


if __name__=='__main__':main()
