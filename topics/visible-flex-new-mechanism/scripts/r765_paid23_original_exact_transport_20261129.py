"""Receive the complete natural R765 paid-23 state and its original two archived donors."""
import argparse
from collections import Counter
import json
import os
from pathlib import Path
import time

import completed_exact_paid_endpoint_prefetch_20261128 as previous
import completed_artifact_prefetch_20261128 as tr


ARTIFACT=(15290251091,27914427025,'c3102f9fe31638c434703cad60e2da336ff9452bfe53dc95918a4f8c75fecbf5')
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
    tr.require(spec['endpoint']=='R765-paid23' and identification(spec)==ARTIFACT
               and spec['strong_etag']=='"0x8DF4DB91AF6D5A5"' and spec['science_reserve_bytes']==6*2**30,
               'different original complete R765 archive or transport reserve')
    donors=[(v,json.loads(Path(v['metadata']).read_bytes())) for v in spec['external_donors']]
    tr.require(tuple(identification(z) for _,z in donors)==DONORS,'different R760 paid-9 or R750 frozen donor')
    started=time.monotonic()
    report=dict(started_at=tr.utc(),consumer_run=sid,scientific_evaluations=0,old_log_requests=0,
                source_artifact=list(ARTIFACT),signed_urls_or_credentials_written=False)
    def receipt():
        where=root/'transport';where.mkdir(parents=True,exist_ok=True)
        (where/(sid+'-original-paid23-transport.json')).write_text(tr.plain(report)+'\n')
    try:
        additional=sum(z['artifact_bytes'] for _,z in donors)+spec['science_reserve_bytes']
        report['original_checkpoint']=previous.extract(spec,stage,additional)
        report['exact_restore']=previous.verify(stage,spec)
        with (stage/'cost.jsonl').open('rb') as stream:
            events=Counter(json.loads(line)['event'] for line in stream)
        tr.require(dict(events)==spec['expected_all_original_events'] and
                   sum(events.values())==spec['complete_original_rows'],'different original charges or historical failures')
        final=json.loads((stage/'terminal.json').read_bytes())
        tr.require(final['all_archived_cost']['complete_R765_operators']['saved']==spec['original_operators']
                  and final['active_operation']['kind']=='tsqr_scale','wrong original full operators or next operation')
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
