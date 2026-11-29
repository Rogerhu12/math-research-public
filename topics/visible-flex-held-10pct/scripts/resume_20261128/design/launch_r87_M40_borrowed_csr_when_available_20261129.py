#!/usr/bin/env python3
"""One owned light resource waiter; exec the frozen v4 owner only at the gate."""
from pathlib import Path
import datetime
import hashlib
import json
import os
import shutil
import sys
import time

BASE = Path('/tmp/held10-design-7c4e33ee17de-20261128')
COMMAND = BASE/'M40-retained-J-borrowed-phase2-command-20261129.json'
COMMAND_SHA = '38e677bc69b369569996230b5621b70908f2277a674c81b3e34d13998f17f6b2'
GATE = BASE/'M40-retained-J-borrowed-phase2-prelaunch-20261129'
OBSERVER = BASE/'M40-retained-J-borrowed-phase2-20261129-observer'
REQUEST = BASE/'M40-retained-J-borrowed-phase2-20261129-termination.json'
NONCE = 'held10-r87-strict-M40-retained-CSR-borrowed-phase2-20261129-a'
OWNER = Path('/workspace/scratch/7c4e33ee17de/math-research-public/topics/visible-flex-held-10pct/scripts/resume_20261128/design/observe_owned_original_command_v4.py')


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    if sha(COMMAND) != COMMAND_SHA:
        raise ValueError('The unique complete future command changed')
    record = json.loads(COMMAND.read_text())
    command = record['command']
    root = Path(command[command.index('--tmpfs-root')+1])
    if root.exists() or OBSERVER.exists() or GATE.exists():
        raise FileExistsError('Only a new unique original owner and numerical root may start')
    for path, expected in record['source_hashes'].items():
        if sha(path) != expected:
            raise ValueError('A frozen actual input/source changed: '+path)
    GATE.mkdir(exist_ok=False)
    started = time.monotonic()
    observations = 0
    source_sha = sha(__file__)

    def save(event, **values):
        row = dict(event=event, utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            elapsed_seconds=time.monotonic()-started, source_sha256=source_sha,
            command_record=str(COMMAND), command_record_sha256=COMMAND_SHA,
            numerical_root=str(root), observer_outdir=str(OBSERVER),
            termination_request=str(REQUEST), control_nonce=NONCE,
            required_RAM_bytes=record['prelaunch_required_RAM_bytes'],
            required_tmp_free_bytes=record['prelaunch_required_disk_bytes'],
            allocated_old_CSR_disk_bytes=record['already_allocated_old_CSR_disk_bytes'],
            old_CSR_RAM_credit_bytes=0, **values)
        temp=GATE/'latest.json.tmp'
        temp.write_text(json.dumps(row,indent=2,allow_nan=False)+'\n')
        temp.replace(GATE/'latest.json')
        return row

    def cancelled():
        if not REQUEST.exists():
            return False
        request = json.loads(REQUEST.read_text())
        expected=dict(scope='held10-owned-original-command-control-v1',
            outdir=str(OBSERVER),nonce=NONCE,action='terminate_owned_command')
        if any(request.get(key)!=value for key,value in expected.items()):
            raise ValueError('The existing request does not identify this exact future owner')
        row=save('actual_matched_prelaunch_cancellation',request=request,
                 numerical_child_started=False,actual_observer_invoked=False)
        print(json.dumps(row),flush=True)
        return True

    while True:
        if cancelled():
            return 4
        observations += 1
        memory={line.split(':')[0]:int(line.split()[1])*1024
            for line in Path('/proc/meminfo').read_text().splitlines()
            if line.startswith(('MemTotal:','MemAvailable:'))}
        free=shutil.disk_usage('/tmp').free
        allowed=(memory['MemAvailable']>=record['prelaunch_required_RAM_bytes']
                 and free>=record['prelaunch_required_disk_bytes'])
        row=save('waiting_for_complete_owned_recovery_gate',observation=observations,
            actual_available_RAM_bytes=memory['MemAvailable'],actual_tmp_free_bytes=free,
            allowed=allowed,numerical_child_started=False,actual_observer_invoked=False)
        if observations==1:
            with (GATE/'first-resource-observation.json').open('x') as stream:
                json.dump(row,stream,indent=2,allow_nan=False);stream.write('\n')
            print(json.dumps(row),flush=True)
        if not allowed:
            time.sleep(5)
            continue
        if sha(COMMAND)!=COMMAND_SHA or root.exists() or OBSERVER.exists():
            raise ValueError('The unique launch identity changed during resource waiting')
        for path,expected in record['source_hashes'].items():
            if sha(path)!=expected:
                raise ValueError('A frozen input/source changed before actual launch: '+path)
        # Observe actual resources again after the complete bound-source check.
        current={line.split(':')[0]:int(line.split()[1])*1024
            for line in Path('/proc/meminfo').read_text().splitlines()
            if line.startswith('MemAvailable:')}
        free=shutil.disk_usage('/tmp').free
        if (current['MemAvailable']<record['prelaunch_required_RAM_bytes']
                or free<record['prelaunch_required_disk_bytes']):
            continue
        if cancelled():
            return 4
        owner_command=[sys.executable,'-u',str(OWNER),'--command-record',str(COMMAND),
            '--outdir',str(OBSERVER),'--termination-request',str(REQUEST),
            '--control-nonce',NONCE]
        row=save('original_owned_observer_invocation_about_to_exec',
            observation=observations,actual_available_RAM_bytes=current['MemAvailable'],
            actual_tmp_free_bytes=free,allowed=True,actual_observer_command=owner_command,
            numerical_child_started=False,actual_start_requires_owner_first_start_receipt=True)
        with (GATE/'actual-prelaunch-gate.json').open('x') as stream:
            json.dump(row,stream,indent=2,allow_nan=False);stream.write('\n')
        print(json.dumps(row),flush=True)
        os.execv(sys.executable,owner_command)


if __name__=='__main__':
    sys.exit(main())
