"""Receive the naturally failed first R765 archive and its two original immutable scientific parents."""
import argparse
import json
import os
from pathlib import Path
import time
import zipfile

from completed_artifact_prefetch_20261128 import REPO,digest,emit,plain,receive,require,space,utc
from r765_completed_donors import R750,R760,pinned,preserve


def main():
    args=argparse.ArgumentParser(description=__doc__)
    for name in ('checkpoint-metadata','r750-metadata','r760-metadata','r760-zip','r750-zip',
                 'donor-receipt','first-r765-zip','state'):
        args.add_argument('--'+name,required=True)
    a=args.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower()
            and os.environ.get('GITHUB_RUN_ID','').isdigit(),'public Actions administrative transport required')
    spec,par760,par750=(json.loads(Path(p).read_bytes()) for p in
                         (a.checkpoint_metadata,a.r760_metadata,a.r750_metadata))
    require(spec['artifact_id']==15282492086 and spec['artifact_sha256']==
            'b7e6f6157dcbe1f8e4c62b62a02d89e6cc26f51c715247fbc8d3b4271824822a' and
            pinned(par760)==R760 and pinned(par750)==R750,'different public scientific lineage')
    state=Path(a.state);state.mkdir(parents=True,exist_ok=True)
    archive=Path(a.first_r765_zip)
    require(archive.resolve().parent==state.resolve(),'preserve the immutable first R765 ZIP with the new state')
    out=state/'transport'/(os.environ['GITHUB_RUN_ID']+'-'+os.environ['GITHUB_RUN_ATTEMPT']+'-recovery-donors.json')
    out.parent.mkdir(exist_ok=True)
    start=time.monotonic()
    report=dict(started_at=utc(),scientific_evaluations=0,old_log_requests=0,
                disk_before=space(state,sum(x['artifact_bytes'] for x in (spec,par760,par750))))
    report['first_R765']=receive(spec,archive)
    with zipfile.ZipFile(archive) as z:
        names=set(z.namelist())
        require(len(names)==len(z.infolist()),'ambiguous first R765 archive members')
        for f in ('terminal.json','input-identity.json','transport/immutable-R760-donor.json'):
            require(f in names and z.getinfo(f).file_size<=16*2**20,'missing original R765 small document')
        terminal=z.read('terminal.json');inp=json.loads(z.read('input-identity.json'))
        stable=z.read('transport/immutable-R760-donor.json')
        prior=json.loads(stable)
        require(digest(plain(inp).encode())==spec['input_identity'] and
                digest(terminal)==spec['expected_artifact_terminal_sha256'] and
                len(terminal)==spec['expected_artifact_terminal_bytes'] and
                json.loads(terminal)['active_operation']==spec['active_operation'] and
                inp['settings']['paired_R760_donor']==prior and inp['settings']['R750_parent']==par750 and
                pinned(prior)==R760 and prior['input_identity']==par760['input_identity'],
                'the original R765 document or either completed donor differs')
        preserve(Path(a.donor_receipt),stable)
        report['pinned_R760_receipt_sha256']=digest(stable)
    out.write_text(plain(report)+'\n')
    for name,meta,path in (('R760',par760,a.r760_zip),('R750',par750,a.r750_zip)):
        report[name]=receive(meta,Path(path))
        out.write_text(plain(report)+'\n')
    report.update(completed_at=utc(),administrative_seconds=time.monotonic()-start,
                  transport_complete=True,credential_or_signed_address_written=False)
    out.write_text(plain(report)+'\n');emit(report)


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        emit(dict(transport_complete=False,scientific_evaluations=0,error_type=type(exc).__name__,
                  error=str(exc) if isinstance(exc,ValueError) else 'completed R765 transport failed'))
        raise SystemExit(2) from None
