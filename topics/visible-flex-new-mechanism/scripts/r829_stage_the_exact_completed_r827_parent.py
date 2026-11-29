"""Expose the already verified R827 archive to the R829 scientific donor interface without decoding any array."""
import argparse
import json
import os
from pathlib import Path
import shutil

import completed_artifact_prefetch_20261128 as transport
import r827_restore_first_natural_cartesian_block as restore


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--speed',required=True,type=Path)
    p.add_argument('--provider',required=True,type=Path)
    p.add_argument('--state',required=True,type=Path)
    a=p.parse_args()
    transport.require(os.environ.get('GITHUB_ACTIONS')=='true' and
                      os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower(),
                      'Public original byte transport required.')
    spec=json.loads(a.provider.read_bytes())
    snap=a.speed/'previous-natural'/str(restore.RUN)
    verified=json.loads((snap/'restored-checkpoint-receipt.json').read_bytes())
    transport.require(verified['source']==spec and verified['receipt']['zip_sha256']==restore.ARTIFACT
                      and verified['receipt']['original_zip_bytes']==spec['artifact_bytes']
                      and verified['original']['q']==spec['current_q']
                      and verified['original']['exact_next']==spec['actual_saved_next'],
                      'The required complete R827 native restoration has not been verified.')
    idxraw=(snap/'full-original-member-inventory.json').read_bytes()
    hashes=(snap/'all-original-member-hashes.json').read_bytes()
    idx=json.loads(idxraw)
    transport.require(transport.digest(idxraw)==spec['full_member_index']['sha256']
                      and len(idx)==spec['archive_members'],'Different index for the original R827 annulus.')
    files=json.loads(hashes)
    wanted=('input-identity.json','continuation.json','terminal.json','cost.jsonl')
    transport.require(all(files[n]==[spec['native_documents'][n]['bytes'],spec['native_member_sha256'][n]]
                          for n in wanted),'Different donor interface or native document.')
    local={'member-inventory.json':transport.plain([[v['name'],v['bytes'],v['compressed'],v['CRC32']] for v in idx]).encode()+b'\n',
           'staged-member-sha256.json':hashes,'completed-provider-receipt.json':transport.plain(spec).encode()+b'\n'}
    transport.require(not set(local)&{v['name'] for v in idx},'Reserved native donor path occupied.')
    for name,data in local.items():
        with (a.speed/name).open('xb') as out:out.write(data)
    admin=a.state/'administrative-input'/('r829-genuine-r827-byte-receipt-'+os.environ['GITHUB_RUN_ID'])
    admin.parent.mkdir(parents=True,exist_ok=True)
    transport.require(not admin.exists(),'Different existing new transport event.')
    shutil.move(str(snap),str(admin))
    transport.emit(dict(complete=True,original_parent=spec['run_id'],archive=verified['receipt']['zip_sha256'],
                        original_next=spec['actual_saved_next'],original_q=spec['current_q'],
                        exact_native_files=len(files),new_administrative_snapshot=str(admin),
                        old_scientific_evaluations=0,new_scientific_evaluations=0,old_log_reads=0))


if __name__=='__main__':main()
