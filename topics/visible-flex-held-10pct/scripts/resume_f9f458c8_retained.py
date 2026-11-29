#!/usr/bin/env python3
"""Continue the third lambda=.512 Newton iterate with the retained Jacobian."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


def digest(path):
    with path.open('rb') as source:
        return hashlib.file_digest(source, 'sha256').hexdigest()


def ref(path):
    return {'path': str(path), 'sha256': digest(path), 'bytes': path.stat().st_size}


def restore_missing_inputs(sources, manifest):
    stable = {row['original_historical_path']: row for row in manifest['files']}
    for name, expected in sources.items():
        path = Path(name)
        if not path.exists():
            row = stable[name]
            copy = Path(row['stable_verified_copy'])
            if row['sha256'] != expected or digest(copy) != expected:
                raise ValueError(f'Historical bytes differ for {path}')
            path.parent.mkdir(parents=True, exist_ok=True)
            with copy.open('rb') as source, path.open('xb') as out:
                shutil.copyfileobj(source, out)
        if digest(path) != expected:
            raise ValueError(f'Input digest differs for {path}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('previous_command', type=Path)
    parser.add_argument('restoration', type=Path)
    parser.add_argument('label', help='Fresh directory stem below the same execution root')
    args = parser.parse_args()
    if Path(args.label).name != args.label or args.label in ('.', '..'):
        parser.error('label must be one fresh directory stem')
    old = args.previous_command.resolve(strict=True)
    record = json.loads(old.read_text())
    command = record['command'][:]
    previous = Path(command[2])
    entry = previous.with_name('prefix_retained_incremental_ext4_driver_v2.py')
    # The input records bind absolute import paths. Restore only missing sources
    # in that original module tree, from the two checked-in files.
    archived = Path(__file__).resolve().with_name('resume_f9f458c8_sources')
    for destination in (previous, entry):
        source = archived / destination.name
        if not destination.exists():
            with source.open('rb') as src, destination.open('xb') as dest:
                shutil.copyfileobj(src, dest)
        if digest(source) != digest(destination):
            raise ValueError(f'Frozen entry differs from its archive: {destination}')
    if digest(entry) != 'd216f495ccea5cabbcb287b1357d53173169fb760ca68288ed5d6ae3624ba499':
        raise ValueError('Expected the v2 declared-to-delegated correction')
    restore_missing_inputs(record['source_hashes'], json.loads(args.restoration.read_text()))
    root = Path(command[command.index('--execution-root')+1])
    setup = root / (args.label + '-prepare')
    setup.mkdir(mode=0o700)
    target = root / (args.label + '-run')
    new = setup / 'command.json'
    command[2] = str(entry)
    for flag, value in [('--core-rule-command-record', new), ('--stage-command-record', new),
                        ('--numerical-root', target), ('--outdir', target / 'original-prefix')]:
        if command.count(flag) != 1:
            raise ValueError(f'Expected one {flag}')
        command[command.index(flag)+1] = str(value)
    record.update(command=command, actual_numerical_child_outdir=str(target / 'original-prefix'),
                  new_numerical_root=str(target), explicit_retained_entry_source=ref(entry),
                  predecessor_retained_command=ref(old),
                  prepared_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
    record['source_hashes'][str(entry)] = digest(entry)
    new.write_text(json.dumps(record, indent=2, allow_nan=False)+'\n')
    with (setup / 'prepare.log').open('xb') as output:
        subprocess.run([*command[:3], '--prepare-only', *command[3:]], stdout=output,
                       stderr=subprocess.STDOUT, check=True)
    launch = [sys.executable, '-u', str(entry.with_name('launch_complete_ext4_stage_when_available.py')),
              '--execution-root', str(root), '--command-record', str(new), '--command-sha256', digest(new),
              '--gate-outdir', str(root / (args.label+'-gate')),
              '--observer-outdir', str(root / (args.label+'-observer')),
              '--termination-request', str(root / (args.label+'-request.json')),
              '--control-nonce', args.label]
    os.execv(sys.executable, launch)


if __name__ == '__main__':
    main()
