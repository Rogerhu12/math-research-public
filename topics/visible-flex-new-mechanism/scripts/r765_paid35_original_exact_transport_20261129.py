"""Receive the complete natural R765 paid-35 state and its original two archived donors."""
import argparse
from collections import Counter
import json
import os
import shutil
from pathlib import Path
import time

import completed_exact_paid_endpoint_prefetch_20261128 as previous
import completed_artifact_prefetch_20261128 as tr


ARTIFACT=(15292104521,43332313788,'0028f5d2de3876b4eb9cd900363100996705e4a34050508fb89fafebd459b94b')
DONORS=((15278898865,8513569761,'320747e22403835169f091197d208edcf827da0dc63c680d6f80fcc37a61d2d5'),
        (15276188258,7114742915,'49762b330eaf3dc254caf9002b50ab1b730b85ba0aea7c324f37911b8001c38e'))


def identification(meta):
    return meta['artifact_id'],meta['artifact_bytes'],meta['artifact_sha256']


def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--checkpoint-metadata',required=True);a.add_argument('--state',required=True)
    args=a.parse_args();root=Path(args.state);stage=root.with_name(root.name+'.restoring')
    sid=os.environ['GITHUB_RUN_ID']+'-'+os.environ['GITHUB_RUN_ATTEMPT']
    tr.require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==tr.REPO.lower()
               and os.environ['GITHUB_RUN_ID'].isdigit(),'public Actions only')
    tr.require(not root.exists() and not stage.exists(),'will not replace an earlier scientific or partially received state')
    spec=json.loads(Path(args.checkpoint_metadata).read_bytes())
    tr.require(spec['endpoint']=='R765-paid35' and identification(spec)==ARTIFACT
               and spec['head_sha']=='93b556876bf1653e43363d05d107f3eb735b703a' and spec['run_id']==46214452780
               and spec['job_id']==141195233112 and spec['science_reserve_bytes']==6*2**30,
               'different original complete R765 archive or transport reserve')
    donors=[(v,json.loads(Path(v['metadata']).read_bytes())) for v in spec['external_donors']]
    tr.require(tuple(identification(z) for _,z in donors)==DONORS,'different R760 paid-9 or R750 frozen donor')
    started=time.monotonic()
    report=dict(started_at=tr.utc(),consumer_run=sid,scientific_evaluations=0,old_log_requests=0,
                source_artifact=list(ARTIFACT),signed_urls_or_credentials_written=False)
    def receipt():
        where=root/'transport';where.mkdir(parents=True,exist_ok=True)
        (where/(sid+'-original-paid35-transport.json')).write_text(tr.plain(report)+'\n')
    try:
        additional=(sum(z['artifact_bytes'] for _,z in donors)+spec['science_reserve_bytes']
                    +sum(stamp['bytes'] for stamp in spec['original_documents'].values()))
        report['original_checkpoint']=previous.extract(spec,stage,additional)
        report['exact_restore']=previous.verify(stage,spec)
        with (stage/'cost.jsonl').open('rb') as stream:
            events=Counter(json.loads(line)['event'] for line in stream)
        tr.require(dict(events)==spec['expected_all_original_events'] and
                   sum(events.values())==spec['complete_original_rows'],'different original charges or historical failures')
        final=json.loads((stage/'terminal.json').read_bytes())
        tr.require(final['all_archived_cost']['complete_R765_operators']['saved']==spec['original_operators']
                  and final['active_operation']['kind']=='r760_relative_J','wrong original full operators or next operation')
        op=final['active_operation']
        first=op['key']
        tr.require(len(first)==9 and first[:5]==[.08,5,'train',1,10] and first[6:8]==[0,8]
                   and first[5]=={'dtype':'<f8','shape':[359],'sha256':'5686fbcfa672719200f0bd7b680b08a54bad52dca9b932c1959e767e911618da'}
                   and first[8]=={'dtype':'<f8','shape':[1752],'sha256':'9e0805ae61ac7ce4f0c39175348b34c754cf21dfa2ffe83a57f4cb84879148f5'},
                   'different unpaid R760 relative training columns or material/composite radii')
        tr.require(spec['state_frontier']==[35,4,7,0,5] and spec['finished_phase_records']==4
                   and spec['retained_q']['shape']==[1832]
                   and spec['retained_q']['sha256']=='6988fd1a23558a14f951f966e0d078084d99124d2e9898a4363bf30a4a0a76bd',
                   'different retained full paired controls')
        history=stage/'transport'/'paid35-original-documents'
        history.mkdir()
        for name,stamp in spec['original_documents'].items():
            saved=history/('paid35-'+name)
            shutil.copyfile(stage/name,saved)
            tr.require(saved.stat().st_size==stamp['bytes'] and previous.file_sha(saved)==stamp['sha256'],
                       'original preserved document differs '+name)
        old=(stage/'transport/immutable-R760-donor.json').read_bytes()
        inp=json.loads((stage/'input-identity.json').read_bytes())
        tr.require(json.loads(old)==inp['settings']['paired_R760_donor'],'original immutable R760 receipt differs')
        target=Path(spec['external_R760_receipt'])
        tr.require(not target.exists(),'external R760 receipt already present')
        target.write_bytes(old);report['all_original_cost_events']=dict(events)
        stage.replace(root);receipt()
        for descriptor,meta in donors:
            report[descriptor['role']]=tr.receive(meta,Path(descriptor['destination']));receipt()
        report.update(completed_at=tr.utc(),administrative_seconds=time.monotonic()-started,transport_complete=True)
        receipt();tr.emit(report)
    except Exception as exc:
        report.update(transport_complete=False,exception_type=type(exc).__name__,administrative_seconds=time.monotonic()-started)
        receipt();tr.emit(report)
        raise SystemExit(2) from None


if __name__=='__main__':main()
