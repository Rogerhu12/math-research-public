#!/usr/bin/env python3
"""Original complete mode lift of a real metric-only failed converged field.

The frozen lift main keeps every raw node, state, physical parameter and its
complete reference compensation.  Its original finite six-jet samples and
1e-7 gate are retained, with radial batch2 instead of16.  The validated two
dead-array deletions are installed before the first actual core construction.
No accepted-source validator is weakened.  Output is only a Newton initializer.
"""
import argparse
import datetime
import hashlib
import importlib.util
import inspect
import json
import os
from pathlib import Path
import resource
import sys
import time

for _key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[_key] = '1'

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    value=importlib.util.module_from_spec(spec)
    sys.modules[name]=value
    spec.loader.exec_module(value)
    return value


def save(path,record):
    temp=path.with_name(path.name+'.tmp')
    temp.write_text(json.dumps(record,indent=2,allow_nan=False)+'\n')
    temp.replace(path)


def main():
    parser=argparse.ArgumentParser(add_help=False)
    parser.add_argument('--execution-command',type=Path)
    options,arguments=parser.parse_known_args()
    original_path=SCRIPTS/'resume_m3/prepare_lifted_mode_restart.py'
    original=module('_metric_seed_original_complete_lift',original_path)
    if '--help' in arguments or '-h' in arguments:
        sys.argv=[str(original_path),*arguments]
        return original.main()
    if options.execution_command is None:
        raise ValueError('The real completed numerical execution binding is required')
    def option(flag):
        if arguments.count(flag)!=1:
            raise ValueError('Expected one original option '+flag)
        return arguments[arguments.index(flag)+1]
    source=Path(option('--source-run')).resolve()
    out=Path(option('--outdir')).resolve()
    repo=SCRIPTS.parents[2]
    if out==repo or repo in out.parents:
        raise ValueError('Complete numerical initializers must remain in scratch')
    if '--raw' in arguments:
        raise ValueError('Only the recorded complete real terminal raw is allowed')
    record=json.loads(source.read_text())
    execution=json.loads(options.execution_command.read_text())
    sys.path.insert(0,str(SCRIPTS/'resume_20261126'))
    gates=module('_metric_seed_original_gates',
                 SCRIPTS/'resume_20261126/material_design_lifted_secant_continue.py')
    checks=gates.original_finite_checks(record)
    if (not checks['solver_and_boundary_pass']
            or not gates.complete_initializer(source,record)
            or record.get('fixed_metric_refinement') is not False
            or record.get('actual_tail_requested') is not False
            or not record['prefix_audit']['metric_l1']>1.e-6):
        raise ValueError('A real complete converged metric-only failed design is required')
    original_command=record['command']
    requested_tol=float(original_command[original_command.index('--tol')+1])
    if record['raw_return']['rms']>requested_tol:
        raise ValueError('The real source must satisfy its actual requested radial tolerance')
    physical=source.parent/'physical.npz'
    if not physical.is_file() or sha(physical)!=record['physical_sha256']:
        raise ValueError('The full actual physical quintic is required; no reduced fallback')
    bindings=dict(execution['source_hashes'])
    bindings.update(record['source_hashes'])
    bindings.update(record['inputs'])
    for path,expected in bindings.items():
        if sha(path)!=expected:
            raise ValueError('A real source or physical input changed: '+path)
    lifetime_path=SCRIPTS/'resume_20261128/analytic/material_support_dead_array_release.py'
    expected_lifetime='c56e365b163e2e8fe8c0f2ae9aacbee1b9f187cd17796fab1fd42f110458cd3f'
    if sha(lifetime_path)!=expected_lifetime:
        raise ValueError('The validated dead-array release source changed')
    dead_arrays=module('_metric_seed_validated_dead_array_release',lifetime_path)
    before=inspect.getsource(original.main)
    after=before
    for old,new in (
        ('for start in range(0,len(sample),16):','for start in range(0,len(sample),2):'),
        ('z=sample[start:start+16]','z=sample[start:start+2]')):
        if after.count(old)!=1:
            raise ValueError('The original finite reference-check batch anchor changed')
        after=after.replace(old,new,1)
    exec(compile(after,str(Path(__file__).resolve())+'::original_complete_reference_lift',
                 'exec'),original.__dict__)
    started=time.monotonic()
    receipt=dict(kind='actual_complete_metric_failed_seed_mode_lift_execution',
        started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        source_run=dict(path=str(source),sha256=sha(source)),
        actual_execution_command=dict(path=str(options.execution_command.resolve()),
                                      sha256=sha(options.execution_command)),
        complete_raw=dict(path=str(source.parent/record['raw_return']['file']),
                          sha256=record['raw_return']['sha256']),
        complete_physical=dict(path=str(physical),sha256=sha(physical)),
        source_role='real_converged_original_BVP_but_metric_gate_failed',
        original_source_finite_checks=checks,source_requested_RMS_tol=requested_tol,
        source_original_RMS=record['raw_return']['rms'],
        source_original_metric=record['prefix_audit']['metric_l1'],
        source_original_mean_audit_angular=record['prefix_audit']['samples_psi'],
        source_modes=record['modes'],target_modes=int(option('--modes')),
        source_accepted=False,output_accepted=False,
        original_full_mean_rule_unchanged=True,
        future_BVP_will_recompute_its_original_mode_dependent_audit_mean=True,
        all_original_nodal_states_and_parameter_transfer_retained=True,
        original_finite_six_jet_sample_set_and_threshold_retained=True,
        reference_check_radial_batch=2,reference_check_old_radial_batch=16,
        reference_check_is_finite_not_continuous=True,
        no_new_BVP_or_Jacobian=True,command=sys.argv,
        source_hashes={**bindings,str(Path(__file__).resolve()):sha(__file__),
                       str(original_path):sha(original_path),
                       str(lifetime_path):sha(lifetime_path)},
        original_main_sha256=hashlib.sha256(before.encode()).hexdigest(),
        executed_main_sha256=hashlib.sha256(after.encode()).hexdigest(),
        status='starting_original_complete_lift')
    destination=out.with_name(out.name+'-execution.json')
    save(destination,receipt)
    original_module=original.module
    restorers=[]
    def actual_module(name,path):
        value=original_module(name,path)
        if name=='resize_core':
            actual=sys.modules[value.MaterialFlattenedSupportCore.__module__]
            installation,restore=dead_arrays.install(actual)
            restorers.append(restore)
            receipt['actual_dead_array_release_installation']=installation
            save(destination,receipt)
        return value
    original.module=actual_module
    sys.argv=[str(original_path),*arguments]
    try:
        result=original.main()
        if len(restorers)!=1:
            raise ValueError('Expected exactly one actual core lifetime installation')
        transfer=out/'transfer.json'
        actual=json.loads(transfer.read_text())
        if (actual['status']!='nodal_initial_guess_ready'
                or not actual['meridian_two_jets_checked']
                or actual['source_run_sha256']!=sha(source)):
            raise ValueError('The complete finite reference transfer did not return')
        receipt.update(status='actual_complete_unaccepted_mode_lift_returned',
            transfer=dict(path=str(transfer),sha256=sha(transfer)),
            complete_initializer=dict(path=actual['initial_raw'],
                                      sha256=actual['initial_raw_sha256']),
            original_finite_six_jet_checks=actual['reference_two_jet_checks'],
            original_reference_samples=actual['check_s'],
            original_reference_angular=actual['check_angular'])
        return result
    except BaseException as error:
        receipt.update(status='original_complete_lift_interrupted_or_failed',
                       actual_exception=type(error).__name__+': '+str(error))
        raise
    finally:
        original.module=original_module
        for restore in reversed(restorers):
            restore()
        receipt.update(seconds=time.monotonic()-started,
            maximum_process_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            maximum_children_RSS_KiB=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
            finished_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
        save(destination,receipt)
        print(json.dumps(dict(status=receipt['status'],receipt=str(destination),
            sha256=sha(destination),seconds=receipt['seconds'],
            maximum_process_RSS_KiB=receipt['maximum_process_RSS_KiB'])),flush=True)


if __name__=='__main__':
    main()
