"""Put the complete naturally returned R805 state in its original layout before the next native block."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

from completed_artifact_prefetch_20261128 import plain, require


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--provider',required=True,type=Path)
    parser.add_argument('--state',required=True,type=Path)
    args=parser.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and
            os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public',
            'The exact native continuation requires the public allocation.')
    state=args.state
    require(not state.exists() and state==Path(os.environ['R805_EXACT_STATE']),
            'Refusing to replace an existing or differently named native checkpoint.')
    started=time.monotonic()
    sid=os.environ['GITHUB_RUN_ID']+'-'+os.environ['GITHUB_RUN_ATTEMPT']
    admin=Path(os.environ['RUNNER_TEMP'])/('r805-restoration-'+sid)
    require(not admin.exists(),'A previous receipt already occupies this allocation.')
    admin.mkdir()
    spec=json.loads(args.provider.read_bytes())
    require(spec['input_identity']=='d69eae2dad45cb74890b24ffbd8bc53e16b8e51069d95d73edca7381a9a2eebf'
            and spec['run_id']==46216107431 and spec['accepted']==1,'Wrong completed checkpoint.')
    report=dict(complete=False,original_run=spec['run_id'],scientific_evaluations=0,old_log_requests=0)
    try:
        program=Path(__file__).with_name('r811_receive_natural_R805_angular_material.py')
        subprocess.run([sys.executable,str(program),'--provider',str(args.provider),'--angular',str(state),
                        '--state',str(admin)],check=True)
        history=state/'previous-natural'/str(spec['run_id'])
        history.mkdir(exist_ok=False,parents=True)
        for n,expected in spec['native_member_sha256'].items():
            dst=history/n;shutil.copyfile(state/n,dst)
            require(dst.stat().st_size==spec['native_member_bytes'][n] and hashlib.sha256(dst.read_bytes()).hexdigest()==expected,
                    'Different preserved original native endpoint metadata.')
        # Isolate the three consumer metadata files added by the byte receiver.
        # The original R805 input, working arrays and original executable stay in place.
        for n in ('member-inventory.json','staged-member-sha256.json','completed-provider-receipt.json'):
            (state/n).rename(history/n)
        state_doc=json.loads((state/'continuation.json').read_bytes())
        terminal=json.loads((state/'terminal.json').read_bytes())
        initial=json.loads(Path(os.environ['R805_EXACT_FIRST_CHECKPOINT']).read_bytes())
        old=json.loads((state/'previous-natural/46213772494/checked-native-restoration.json').read_bytes())
        require(old['original_zip_sha256']==initial['artifact_sha256'] and old['finished']==255 and old['started']==256,
                'The earlier failed allocation and derivative adapter provenance differ.')
        op=spec['actual_saved_next']
        require(op==terminal['active_operation'] and op['kind']=='r805_exact_original_Cartesian_block_with_partial_full_label_inheritance'
                and op['key'][:5]==[1,5,1,'train',1] and len(op['key'])==8
                and [v['shape'] for v in op['key'][5:]]==[[1623],[6],[55]]
                and state_doc['iteration']==1 and state_doc['index']==0 and state_doc['accepted']==1,
                'The nominated native partial block is different from the real frontier.')
        semantic=[spec['input_identity'],op['kind'],op['key']]
        pending=state/'paid'/(op['kind']+'-'+hashlib.sha256(plain(semantic).encode()).hexdigest()+'.npz')
        require(not pending.exists(),'The actual next block was already saved.')
        report.update(complete=True,original_current_q=spec['current_q'],exact_next=op,original_events=spec['original_events'],
                      full_archive_sha256=spec['artifact_sha256'],previous_failed_cost_and_operations_preserved=True)
    finally:
        target=state/'administrative-input';target.mkdir(parents=True,exist_ok=True)
        for src in (admin/'administrative-input').glob('*.json'):
            dest=target/src.name
            require(not dest.exists(),'Duplicate administrative receipt.')
            shutil.copyfile(src,dest)
        report['elapsed_administrative_seconds']=time.monotonic()-started
        (target/(sid+'-paid1-exact-frontier.json')).write_text(plain(report)+'\n')
        print('R805_PAID1_EXACT_RESTORE',plain(report),flush=True)


if __name__=='__main__':main()
