#!/usr/bin/env python3
"""Wait for the explicit full resource gate, run one owned command, then clean.

This light coordinator never imports a model or changes its command. Only one
numerical child can be started. Waiting writes a bounded latest observation.
The exact v4 owner retains original PID/SID identity and control/cleanup. Only
after its recorded real join and zero remaining descendants may the three
separately owned temporary backing roots be cleaned. Scientific fields stay.
"""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE=Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--command-record',type=Path,required=True)
    parser.add_argument('--gate-outdir',type=Path,required=True)
    parser.add_argument('--observer-outdir',type=Path,required=True)
    parser.add_argument('--termination-request',type=Path,required=True)
    parser.add_argument('--control-nonce',required=True)
    args=parser.parse_args()
    record=json.loads(args.command_record.read_text())
    command=record['command']
    child_out=Path(command[command.index('--outdir')+1]).resolve()
    if child_out.exists() or args.observer_outdir.exists():
        raise FileExistsError('A fresh explicit numerical child and owner output are required')
    for path,expected in record['source_hashes'].items():
        if sha(path)!=expected:
            raise ValueError('A bound execution source/input changed: '+path)
    gate=args.gate_outdir.resolve()
    gate.mkdir(parents=True,exist_ok=False)
    required_RAM=record['prelaunch_required_RAM_bytes']
    required_disk=record['prelaunch_required_disk_bytes']
    started=time.monotonic()
    base=dict(scope=__doc__,source_sha256=sha(__file__),
        command_record=str(args.command_record.resolve()),command_record_sha256=sha(args.command_record),
        required_RAM_bytes=required_RAM,required_disk_bytes=required_disk,
        numerical_child_outdir=str(child_out),observer_outdir=str(args.observer_outdir.resolve()),
        original_source_and_input_hashes_verified=True,
        engineering_disk_reserve_was_explicitly_changed=True,
        original_mathematical_gates_or_RAM_margin_changed=False)
    def save(kind,**fields):
        row=dict(**base,event=kind,utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                 elapsed_seconds=time.monotonic()-started,**fields)
        path=gate/'latest.json';temp=path.with_suffix('.json.tmp')
        temp.write_text(json.dumps(row,indent=2,allow_nan=False)+'\n');temp.replace(path)
        return row
    first=True
    while True:
        if args.termination_request.exists():
            request=json.loads(args.termination_request.read_text())
            if (request.get('scope')!='held10-owned-original-command-control-v1'
                    or request.get('outdir')!=str(args.observer_outdir.resolve())
                    or request.get('nonce')!=args.control_nonce
                    or request.get('action')!='terminate_owned_command'):
                raise ValueError('The prelaunch request does not identify this exact owner')
            save('actual_matched_no_launch_request',request=request,numerical_child_started=False)
            return 4
        mem={line.split(':')[0]:int(line.split()[1])*1024 for line in
             Path('/proc/meminfo').read_text().splitlines() if ':' in line}
        free=shutil.disk_usage(child_out.parent).free
        allowed=mem['MemAvailable']>=required_RAM and free>=required_disk
        row=save('waiting_for_original_full_resource_gate',available_RAM_bytes=mem['MemAvailable'],
            disk_available_bytes=free,allowed=allowed,numerical_child_started=False,
            waiting_observations_are_bounded_latest_only=True)
        if first:
            (gate/'first-resource-observation.json').write_text(json.dumps(row,indent=2)+'\n')
            print(json.dumps(row,allow_nan=False),flush=True)
            first=False
        if allowed:
            (gate/'actual-prelaunch-gate.json').write_text(json.dumps(row,indent=2)+'\n')
            break
        time.sleep(15)
    observer=[sys.executable,'-u',str(HERE/'observe_owned_original_command_v4.py'),
        '--command-record',str(args.command_record.resolve()),'--outdir',str(args.observer_outdir.resolve()),
        '--termination-request',str(args.termination_request.resolve()),'--control-nonce',args.control_nonce]
    save('original_owned_observer_invocation_started',actual_observer_command=observer,
         numerical_child_start_must_be_confirmed_by_actual_owned_observer=True)
    returned=subprocess.run(observer,check=False)
    terminal_path=args.observer_outdir/'latest.json'
    terminal=json.loads(terminal_path.read_text()) if terminal_path.exists() else None
    cleanups={}
    if (terminal is not None and terminal.get('event')=='actual_original_command_joined'
            and terminal.get('owned_session_cleanup',{}).get('remaining')==0):
        actual_return=terminal['actual_returncode']
        if not isinstance(actual_return,int):
            raise ValueError('An actual child return code is required before owned backing cleanup')
        sys.path[:0]=[str(HERE),str(HERE.parent/'analytic')]
        import mapped_complete_storage_cleanup as factors
        import complete_streamed_csr_disk_policy_v2 as policy
        def bound(path):
            expected=record['source_hashes'][str(path.resolve())]
            if sha(path)!=expected:
                raise ValueError('The bound own backing cleanup source changed')
            return expected
        cleanups['complete_CSR']=policy.cleanup_joined_child(child_out,actual_return,
            child_return_observed=True,entry_sha256=bound(Path(policy.__file__)))
        cleanups['complete_partials']=policy.cleanup_partial_joined_child(child_out,actual_return,
            child_return_observed=True,entry_sha256=bound(HERE/'prefix_complete_jacobian_budget_driver.py'))
        cleanups['complete_factors']=factors.cleanup_joined_child(child_out,actual_return,
            child_return_observed=True,entry_sha256=bound(HERE/'prefix_complete_jacobian_qr_driver.py'))
    final=save('actual_owned_observer_returned',observer_returncode=returned.returncode,
        actual_observer_terminal=terminal,actual_joined_child_backing_cleanups=cleanups,
        mathematical_failure_inferred=False)
    print(json.dumps(final,allow_nan=False),flush=True)
    return returned.returncode


if __name__=='__main__':
    sys.exit(main())
