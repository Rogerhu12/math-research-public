#!/usr/bin/env python3
"""Prepare explicit complete-native memory ownership before staged I/O.

The frozen staged-write installer receives an independently owned complete
input source.  Its native manifest is never modified afterwards.  A separate
source-only receipt binds exact bounded point-cache bytes, complete typed
COO execution and last-use cleanup after the original response serialization.
This command performs source copies and syntax checks, never a native solve.
"""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import native_complete_memory as memory
import native_request_write_budget as write_budget


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('source-topic','dest','native-cli'):
        parser.add_argument('--'+key,type=Path,required=True)
    for key in ('modes','spacing','quadrature'):
        parser.add_argument('--'+key,type=int,required=True)
    parser.add_argument('--steps',type=int,default=16)
    parser.add_argument('--workers',type=int,default=4)
    parser.add_argument('--minimum-native-write-spare-mib',type=int,default=16)
    args = parser.parse_args()
    source,destination,executable = map(lambda p:p.resolve(),
        (args.source_topic,args.dest,args.native_cli))
    prepared = destination.with_name(destination.name+'-memory-input')
    if (destination.exists() or prepared.exists() or not destination.parent.is_dir()
            or args.minimum_native_write_spare_mib < 16):
        raise ValueError('Use new owned input/native directories and the original >=16MiB write spare')
    texts, contract = memory.source_contract(source)
    before = memory.inventory(source)
    spare = args.minimum_native_write_spare_mib*2**20
    # Two complete small source trees plus the original installer metadata;
    # no full scientific/native array is created by this preparation.
    needed = 2*sum(row['bytes'] for row in before.values())+spare+16*2**20
    observed_free = shutil.disk_usage(destination.parent).free
    if observed_free < needed:
        raise OSError('Actual free disk does not cover both complete source trees and preparation spare')
    shutil.copytree(source,prepared,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    for name,text in texts.items():
        (prepared/name).write_text(text)
    for name,path in memory.ADDED.items():
        shutil.copy2(path,prepared/name)
    command = [sys.executable,str(memory.WRITE_INSTALLER),
        '--source-topic',str(prepared),'--dest',str(destination),'--native-cli',str(executable),
        '--modes',str(args.modes),'--spacing',str(args.spacing),'--quadrature',str(args.quadrature),
        '--steps',str(args.steps),'--workers',str(args.workers),
        '--minimum-native-write-spare-mib',str(args.minimum_native_write_spare_mib)]
    result = subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if result.returncode:
        sys.stderr.buffer.write(result.stderr)
        raise RuntimeError('Original staged-write preparation returned '+str(result.returncode))
    manifest_path = destination/'native-manifest.json'
    staged = write_budget.verify_prepared_manifest(manifest_path)
    checks = []
    for path in (destination/memory.WORKER,destination/'scripts/held10-tail-memory-policy.mjs',
                 destination/'scripts/held10-bounded-point-cache.mjs',destination/memory.RECALIBRATION):
        checked = subprocess.run(['node','--check',str(path)],check=True,
            stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        checks.append(dict(source=memory.ref(path),returncode=checked.returncode))
    for path in (Path(__file__),Path(memory.__file__),HERE/'sparse_shooting_linear_typed_coo.py'):
        compile(path.read_bytes(),str(path),'exec')
    receipt = dict(schema=memory.SCHEMA,status=memory.STATUS,
        recorded_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        source=memory.ref(__file__),verifier=memory.ref(memory.__file__),
        original_source_topic=str(source),prepared_input_source_topic=str(prepared),
        original_source_inventory=before,prepared_input_inventory=memory.inventory(prepared),
        source_contract=contract,native_manifest=memory.ref(manifest_path),
        staged_preparation=staged,staged_installer_command=command,
        staged_installer_returncode=result.returncode,
        staged_installer_stdout_sha256=hashlib.sha256(result.stdout).hexdigest(),
        staged_installer_stderr_sha256=hashlib.sha256(result.stderr).hexdigest(),
        installed_worker=memory.ref(destination/memory.WORKER),
        installed_worker_policy=memory.ref(destination/'scripts/held10-tail-memory-policy.mjs'),
        linear_helper=memory.ref(HERE/'sparse_shooting_linear_typed_coo.py'),
        linear_helper_description=memory.typed.description(),
        source_hashes={str(p):memory.ref(p)['sha256'] for p in memory.source_files()},
        real_node_syntax_checks=checks,actual_python_compile_count=3,
        observed_disk_free_before_preparation_bytes=observed_free,
        complete_preparation_source_and_spare_bytes=needed,
        native_process_executed=False,mathematical_or_outer_acceptance_inferred=False)
    sidecar_path = destination/memory.SIDECAR
    data = (json.dumps(receipt,indent=2,allow_nan=False)+'\n').encode()
    if shutil.disk_usage(destination).free < len(data)+spare:
        raise OSError('Actual free disk does not cover the complete source receipt and original spare')
    with sidecar_path.open('xb') as stream:
        stream.write(data)
    verification = memory.verify_prepared_native(manifest_path)
    print(json.dumps(verification,indent=2,allow_nan=False),flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
