#!/usr/bin/env python3
"""Wait once for the full original ordinary-disk budget, then exec its owner.

The complete scientific command and all of its source/input bindings are
immutable. No tmpfs backing is added to the ordinary ext4 RAM budget and no
logical, resident-page or allocated-file credit is used. The mathematical
entry independently recomputes the original complete budget at every new J.
"""
from pathlib import Path
import datetime
import hashlib
import json
import os
import shutil
import sys
import time

ROOT = Path('/workspace/library-files/held10-execution-7c4e33ee17de-20261129')
COMMAND = ROOT / 'M40-f953-ext4-one-shot-RHS-preparation-20261129-a/actual-command.json'
COMMAND_SHA = '1d54d014af9cc5e352a8c806ea6d369b1deb1132fe16360abf827ea9fe590175'
GATE = ROOT / 'M40-f953-ext4-one-shot-RHS-prelaunch-20261129-a'
OBSERVER = ROOT / 'M40-f953-ext4-one-shot-RHS-observer-20261129-a'
REQUEST = ROOT / 'M40-f953-ext4-one-shot-RHS-termination-20261129-a.json'
NONCE = 'held10-r87-strict-M40-relocated-complete-CSR-ext4-one-shot-RHS-20261129-a'
OWNER = Path('/workspace/scratch/7c4e33ee17de/math-research-public/topics/visible-flex-held-10pct/scripts/resume_20261128/design/observe_owned_original_command_v4.py')


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    if sha(COMMAND) != COMMAND_SHA:
        raise ValueError('The unique complete ordinary-disk command changed')
    record = json.loads(COMMAND.read_text())
    command = record['command']
    root = Path(command[command.index('--numerical-root') + 1])
    disk_root = Path(record['prelaunch_gate_filesystem_path'])
    if root.exists() or OBSERVER.exists() or GATE.exists():
        raise FileExistsError('A fresh unique owner, gate and numerical root are required')
    if disk_root != ROOT or root.parent != ROOT:
        raise ValueError('The exact owned ordinary-disk location is required')
    for path, expected in record['source_hashes'].items():
        if sha(path) != expected:
            raise ValueError('A frozen actual source/input changed: ' + path)
    GATE.mkdir(mode=0o700)
    started = time.monotonic()
    observations = 0
    source_sha = sha(__file__)

    def save(event, **values):
        row = dict(event=event, utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            elapsed_seconds=time.monotonic() - started, source_sha256=source_sha,
            command_record=str(COMMAND), command_record_sha256=COMMAND_SHA,
            numerical_root=str(root), observer_outdir=str(OBSERVER),
            termination_request=str(REQUEST), control_nonce=NONCE,
            required_RAM_bytes=record['prelaunch_required_RAM_bytes'],
            required_ext4_free_bytes=record['prelaunch_required_disk_bytes'],
            actual_budget_filesystem_path=str(disk_root),
            logical_mapped_or_mincore_RAM_credit_bytes=0, disk_allocation_credit_bytes=0,
            additional_tmpfs_backing_RAM_charge_bytes=0, **values)
        temporary = GATE / 'latest.json.tmp'
        temporary.write_text(json.dumps(row, indent=2, allow_nan=False) + '\n')
        temporary.replace(GATE / 'latest.json')
        return row

    def cancelled():
        if not REQUEST.exists():
            return False
        request = json.loads(REQUEST.read_text())
        expected = dict(scope='held10-owned-original-command-control-v1',
            outdir=str(OBSERVER), nonce=NONCE, action='terminate_owned_command')
        if any(request.get(key) != value for key, value in expected.items()):
            raise ValueError('The request does not identify this exact unique owner')
        row = save('actual_matched_prelaunch_cancellation', request=request,
            numerical_child_started=False, actual_observer_invoked=False)
        print(json.dumps(row), flush=True)
        return True

    def resources():
        memory = {line.split(':')[0]: int(line.split()[1]) * 1024
            for line in Path('/proc/meminfo').read_text().splitlines()
            if line.startswith('MemAvailable:')}
        return memory['MemAvailable'], shutil.disk_usage(disk_root).free

    while True:
        if cancelled():
            return 4
        observations += 1
        available, free = resources()
        allowed = (available >= record['prelaunch_required_RAM_bytes']
                   and free >= record['prelaunch_required_disk_bytes'])
        row = save('waiting_for_complete_owned_ordinary_disk_recovery_gate',
            observation=observations, actual_available_RAM_bytes=available,
            actual_ext4_free_bytes=free, allowed=allowed,
            numerical_child_started=False, actual_observer_invoked=False)
        if observations == 1:
            with (GATE / 'first-resource-observation.json').open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
                stream.write('\n')
            print(json.dumps(row), flush=True)
        if not allowed:
            time.sleep(5)
            continue
        if sha(COMMAND) != COMMAND_SHA or root.exists() or OBSERVER.exists():
            raise ValueError('The unique launch identity changed during resource waiting')
        for path, expected in record['source_hashes'].items():
            if sha(path) != expected:
                raise ValueError('A frozen source/input changed before actual launch: ' + path)
        # Reobserve the actual resources after the complete small-source check.
        available, free = resources()
        if (available < record['prelaunch_required_RAM_bytes']
                or free < record['prelaunch_required_disk_bytes']):
            continue
        if cancelled():
            return 4
        owner_command = [sys.executable, '-u', str(OWNER), '--command-record', str(COMMAND),
            '--outdir', str(OBSERVER), '--termination-request', str(REQUEST),
            '--control-nonce', NONCE]
        row = save('original_owned_observer_invocation_about_to_exec',
            observation=observations, actual_available_RAM_bytes=available,
            actual_ext4_free_bytes=free, allowed=True, actual_observer_command=owner_command,
            numerical_child_started=False, actual_start_requires_owner_first_start_receipt=True)
        with (GATE / 'actual-prelaunch-gate.json').open('x') as stream:
            json.dump(row, stream, indent=2, allow_nan=False)
            stream.write('\n')
        print(json.dumps(row), flush=True)
        os.execv(sys.executable, owner_command)


if __name__ == '__main__':
    sys.exit(main())
