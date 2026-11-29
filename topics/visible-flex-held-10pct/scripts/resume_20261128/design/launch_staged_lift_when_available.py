#!/usr/bin/env python3
"""Gate one explicitly bound complete-inlet or full-lift stage, then exec its owner.

Only one fixed-size latest observation is replaced. A matched stop request is
honored while waiting and by the unchanged original owned observer after
handoff. This is an execution gate, not a numerical acceptance criterion.
"""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import time

import psutil

HERE = Path(__file__).resolve().parent
OBSERVER_SHA = '865765c7cc19e3ae0e998eda86fe8cf69a96af47f56164948102c37301d86f9f'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--command-record', type=Path, required=True)
    p.add_argument('--command-sha256', required=True)
    p.add_argument('--waiter-outdir', type=Path, required=True)
    p.add_argument('--observer-outdir', type=Path, required=True)
    p.add_argument('--termination-request', type=Path, required=True)
    p.add_argument('--control-nonce', required=True)
    p.add_argument('--consecutive-observations', type=int, default=3)
    a = p.parse_args()
    if a.consecutive_observations < 1:
        raise ValueError('Positive original resource observations are required')
    if sha(a.command_record) != a.command_sha256:
        raise ValueError('The explicit stage command changed')
    record = json.loads(a.command_record.read_text())
    need_ram = int(record['prelaunch_minimum_available_RAM_bytes'])
    need_disk = int(record['prelaunch_minimum_free_disk_bytes'])
    observer = HERE/'observe_owned_original_command_v4.py'
    if sha(observer) != OBSERVER_SHA:
        raise ValueError('The original owned observer changed')
    if a.observer_outdir.exists():
        raise FileExistsError('This stage owner must be new')
    a.waiter_outdir.mkdir(parents=True, exist_ok=False)
    consecutive, ordinal = 0, 0
    while True:
        if a.termination_request.exists():
            request = json.loads(a.termination_request.read_text())
            if (request.get('scope') != 'held10-owned-original-command-control-v1'
                    or request.get('outdir') != str(a.observer_outdir.resolve())
                    or request.get('nonce') != a.control_nonce
                    or request.get('action') != 'terminate_owned_command'):
                raise ValueError('A stage cancellation does not identify this exact owner')
            print(json.dumps(dict(event='explicit_stage_cancelled_before_observer',
                request=request, child_started=False)), flush=True)
            return 4
        ordinal += 1
        available = psutil.virtual_memory().available
        free = shutil.disk_usage(a.waiter_outdir).free
        allowed = available >= need_ram and free >= need_disk
        consecutive = consecutive+1 if allowed else 0
        row = dict(kind='original_complete_lift_stage_resource_gate',
            utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            event='stage_resource_gate_observed', pid=os.getpid(), iteration=ordinal,
            command_record=str(a.command_record.resolve()), command_sha256=a.command_sha256,
            waiter_source=str(Path(__file__).resolve()), waiter_source_sha256=sha(__file__),
            available_RAM_bytes=available, free_disk_bytes=free,
            minimum_available_RAM_bytes=need_ram, minimum_free_disk_bytes=need_disk,
            consecutive_allowed=consecutive, required_consecutive=a.consecutive_observations,
            allowed=allowed, mathematical_child_started=False)
        temporary = a.waiter_outdir/'latest.json.tmp'
        temporary.write_text(json.dumps(row, indent=2, allow_nan=False)+'\n')
        temporary.replace(a.waiter_outdir/'latest.json')
        if ordinal == 1:
            print(json.dumps(row, allow_nan=False), flush=True)
        if consecutive >= a.consecutive_observations:
            if sha(a.command_record) != a.command_sha256:
                raise ValueError('The queued stage command changed')
            for path, expected in record.get('source_hashes', {}).items():
                if sha(path) != expected:
                    raise ValueError('A queued complete stage source changed: '+path)
            if (psutil.virtual_memory().available < need_ram
                    or shutil.disk_usage(a.waiter_outdir).free < need_disk):
                consecutive = 0
                continue
            print(json.dumps(dict(event='complete_stage_gate_passed_before_original_owner',
                utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                source_binding_count=len(record.get('source_hashes', {})),
                command_record=str(a.command_record.resolve()),
                command_sha256=a.command_sha256)), flush=True)
            os.execv(sys.executable, [sys.executable, '-u', str(observer),
                '--command-record', str(a.command_record), '--outdir', str(a.observer_outdir),
                '--termination-request', str(a.termination_request),
                '--control-nonce', a.control_nonce])
        time.sleep(5.)


if __name__ == '__main__':
    sys.exit(main())
