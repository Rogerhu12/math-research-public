#!/usr/bin/env python3
"""Resolve a true design frontier and run complete-partial/CSR QR actual DN.

Read the actual terminal controller summary, not a guessed attempt directory.
The original full accepted R53 run, its physical profile and its port-bound
baseline configuration are checked before native preparation. This launcher
does not wait for an imagined lambda-one field, lower M, change q or relabel a
metric-only return. The numerical child is the independent native4/chord3/
eight-outer coordinator with its complete prefix partials/direct CSR/adopted
QR and postconstructor factor mapping, explicit prefix resource gates, and
independent source kind. Its prefix reserve is not a bound on native trial
history, and the separately prepared incremental factor path is not selected.
The actual child explicitly selects the event/lifetime successor of that
complete storage stack and checks its bounded scalar execution terminal.
It also explicitly selects the separately bound staged-write original-native
provider, whose source and complete actual request receipts remain distinct
from the unchanged full-H/J/audit mathematical acceptance gates.

This independent successor explicitly selects complete typed-COO/response
lifetime and the exact design bounded cache.  A real port's bound execution
may locate its exact baseline outside the old tail-M naming convention; the
complete port config SHA and actual lambda-one gate remain mandatory.

The selected independent prefix resource is the integral64 outer around the
actual frozen complete QR, with its explicit observer-source inventory fix.
"""
import os
for _key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_key] = '1'

import argparse
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
ENTRY = HERE/'continue_original_actual_dn_integral_memory_qr.py'
PREVIOUS_LAUNCHER = HERE/'run_lambda_one_actual_dn_memory_qr.py'
PREVIOUS_LAUNCHER_SHA256 = '490f33b1219bc2f3757db9ebee20028d299c7f1d0e8224ea1a8649517ad61228'
sys.path.insert(0, str(HERE))
import prefix_actual_dn_integral_qr_driver_v2 as qr_execution
import native_request_write_budget as native_write_budget
import native_complete_memory as native_memory


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(path):
    return json.loads(Path(path).read_text())


def ref(path):
    path = Path(path).resolve()
    return dict(path=str(path), sha256=sha(path))


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    sys.modules[name] = result
    spec.loader.exec_module(result)
    return result


def write(path, value):
    path = Path(path)
    temporary = path.with_suffix(path.suffix+'.tmp')
    with temporary.open('w') as stream:
        stream.write(json.dumps(value, indent=2, allow_nan=False)+'\n')
    temporary.replace(path)


def resolve_tail_config(work, port_path, port, explicit=None):
    """Resolve exact baseline bytes, never an assumed earlier-M configuration."""
    work, port_path = Path(work).resolve(), Path(port_path).resolve()
    binding = None
    if explicit is not None:
        config = Path(explicit).resolve()
        selection = 'explicit_actual_baseline_with_exact_port_SHA'
    else:
        resource_path = port_path.parent/'execution.json'
        resource = load(resource_path) if resource_path.is_file() else {}
        if resource.get('kind') == 'complete_original_port_with_bounded_point_cache_execution':
            if (resource.get('status') != 'complete_actual_port_and_existing_common_modes_returned'
                    or resource.get('actual_exporter_returncode') != 0
                    or resource.get('complete_port') != ref(port_path)
                    or resource.get('original_point_miss_arithmetic_unchanged') is not True
                    or resource.get('original_physical_parameters_modes_and_linear_steps_unchanged') is not True
                    or resource.get('entry') != ref(HERE.parent/'design/export_bounded_point_cache_port.py')
                    or resource.get('cache_entry') != ref(HERE.parent/'design/bounded_tail_point_cache.mjs')):
                raise ValueError('The actual bounded-port source/config receipt changed')
            config = Path(resource['config']['path']).resolve()
            if ref(config) != resource['config']:
                raise ValueError('The exact original bounded-port baseline changed')
            binding = ref(resource_path)
            selection = 'actual_bound_port_execution_config_reference'
        else:
            M = len(port['modes'])
            config = port_path.parent/('tail-M%d.json' % M)
            selection = 'original_controller_path_with_exact_port_SHA'
    if (work not in config.parents or sha(config) != port['source']['config_sha256']
            or load(config)['modes'] != len(port['modes'])):
        raise ValueError('The true final port has no exact complete original baseline')
    return config, dict(selection=selection, baseline=ref(config),
        actual_port=ref(port_path), actual_port_execution=binding,
        exact_port_config_SHA_checked=True, physics_or_tail_solve_executed=False)


def resolve(repo, work, design_summary, baseline_tail_config=None):
    if sha(PREVIOUS_LAUNCHER) != PREVIOUS_LAUNCHER_SHA256:
        raise ValueError('The previous exact full-J native launcher changed')
    repo, work, design_summary = map(lambda p:Path(p).resolve(), (repo, work, design_summary))
    if repo != SCRIPTS.parents[2] or work == repo or repo in work.parents:
        raise ValueError('The current source tree and outside-repository work must be explicit')
    if work not in design_summary.parents:
        raise ValueError('The real design summary must stay in this work tree')
    summary_ref = ref(design_summary)
    frontier = load(design_summary)
    result = frontier.get('result', {})
    lam = result.get('accepted_lambda')
    if (frontier.get('status') != 'declared_finite_design_stages_passed'
            or type(lam) not in (int, float) or not math.isfinite(lam) or lam != 1
            or not isinstance(result.get('run'), str)):
        raise ValueError('The actual design frontier has no complete accepted lambda-one result.run')
    run = Path(result['run']).resolve()
    if work not in run.parents:
        raise ValueError('The true final design run is outside this work tree')
    original = module('_actual_qr_frontier_original_r53_gate',
                      SCRIPTS/'resume_20261126/material_design_secant_predictor.py')
    record, arrays = original.accepted_original(run, repo)
    del arrays
    if (record['core_settings'].get('homotopy') != 1
            or record['core_settings'].get('curvature_blend') != 1
            or type(record.get('modes')) is not int or not 1 <= record['modes'] <= 64):
        raise ValueError('The final native scope requires the actual full R53 lambda-one M<=64 field')
    M = record['modes']
    port_path = Path(original.option(record, '--port')).resolve()
    port = load(port_path)
    config, config_resolution = resolve_tail_config(work,port_path,port,baseline_tail_config)
    if ref(design_summary) != summary_ref:
        raise ValueError('The terminal design summary changed while resolving its true run')
    sidecars = {}
    names = ('radial-batching.json', 'fourier-table-cache.json',
        'material-core-evaluate-cache.json', 'analytical-delta-and-nodal-checkpoints.json',
        'complete-csr-assembly.json', 'exception-safe-flow-lifecycle.json',
        'prefactor-storage-and-flow-lifecycle.json',
        'latest-complete-prefactor-storage-budget.json',
        'complete-Jacobian-storage-execution.json',
        'complete-J-lifetime-execution.json',
        'complete-J-partial-storage.jsonl',
        'metric-audit-observer-execution.json',
        'accepted-newton-checkpoint-execution.json')
    for name in names:
        path = run.parent/name
        if path.is_file():
            sidecars[name] = ref(path)
    for name,path in (
            ('callback-event-adapter.json', run.parent.with_name(run.parent.name+'-callback-event-adapter.json')),
            ('bounded-execution-phases/archive.json', run.parent.with_name(run.parent.name+'-execution-phases')/'archive.json'),
            ('bounded-execution-phases/latest.json', run.parent.with_name(run.parent.name+'-execution-phases')/'latest.json')):
        if path.is_file():
            sidecars[name] = ref(path)
    return dict(schema='actual-lambda-one-integral64-full-jacobian-qr-native-memory-source-resolution-v1',
        source=ref(__file__), design_summary=summary_ref, source_run=ref(run),
        selected_actual_DN_resource_profile=qr_execution.RESOURCE_PROFILE,
        selected_native_write_resource_profile=native_write_budget.SCHEMA,
        selected_native_memory_resource_profile=native_memory.SCHEMA,
        complete_material_integral64_selected=True,
        baseline_config_resolution=config_resolution,
        source_design_resource_identity_not_relabelled=True,
        raw=ref(run.parent/record['raw_return']['file']),
        physical=ref(run.parent/'physical.npz'), source_port=ref(port_path),
        baseline_tail_config=ref(config), native_modes=M,
        source_mean_nodes=record['prefix_audit']['samples_psi'],
        selected_q=record['gauge_q'], selected_warp_reference=record['warp_reference'],
        frozen_profile=record['frozen_profile'], core_settings=record['core_settings'],
        design_resource_sidecars=sidecars, final_attempt_number_guessed=False,
        source_delta_replaced_by_linear_root_seed=False, return_to_old_q_required=False,
        new_full_height_solve_executed=False, accepted_actual_dn=False,
        complete_surface=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('resolve', 'run'))
    for key in ('repo', 'work', 'design-summary', 'outdir'):
        parser.add_argument('--'+key, type=Path, required=True)
    parser.add_argument('--rhs-block', type=int, default=8)
    parser.add_argument('--tail-config',type=Path,help='Optional exact baseline; otherwise use the bound actual port execution, then the old exact-SHA naming convention')
    parser.add_argument('--tail-warmup', type=float, nargs='*', default=[.25, .5, .75, .9])
    args = parser.parse_args()
    out, work, repo = map(lambda p:Path(p).resolve(), (args.outdir, args.work, args.repo))
    if work not in out.parents or repo == out or repo in out.parents or args.rhs_block != 8:
        raise ValueError('Use a fresh outside-repository work output and original radial block eight')
    out.mkdir(parents=True, exist_ok=False)
    state = dict(schema='actual-lambda-one-integral64-full-jacobian-qr-native-memory-frontier-execution-v1',
        source=ref(__file__), command=[sys.executable, *sys.argv],
        selected_actual_DN_resource_profile=qr_execution.RESOURCE_PROFILE,
        selected_native_write_resource_profile=native_write_budget.SCHEMA,
        selected_native_memory_resource_profile=native_memory.SCHEMA,
        complete_material_integral64_selected=True,
        status='checking_actual_terminal_design', action=args.action,
        accepted_actual_dn=False, original_design_recomputed=False, complete_surface=False)
    summary_path = out/'summary.json'
    write(summary_path, state)
    try:
        resolution = resolve(repo, work, args.design_summary,args.tail_config)
        write(out/'source-resolution.json', resolution)
        state['source_resolution'] = ref(out/'source-resolution.json')
        state['status'] = 'real_lambda_one_source_resolved'
        write(summary_path, state)
        if args.action == 'resolve':
            return 0
        command = [sys.executable, '-u', str(ENTRY), '--repo', str(repo), '--work', str(work),
            '--source-run', resolution['source_run']['path'],
            '--tail-config', resolution['baseline_tail_config']['path'],
            '--streamed-rhs-block', str(args.rhs_block), '--outdir', str(out/'actual-dn'),
            '--tail-warmup', *map(str, args.tail_warmup)]
        state.update(status='original_full_height_and_full_Jacobian_QR_outer_running',
            actual_child_argv=command, actual_child_source=ref(ENTRY),
            disk_free_before_actual_child_bytes=shutil.disk_usage(work).free,
            resource_scope='The child preserves its complete current-mesh partial/CSR/factor/warm-solve gates and separately selects exact staged native request/text writes. This observed free disk and the prefix spare are not bounds on the entire future native trial history.')
        write(summary_path, state)
        begin = time.monotonic()
        with (out/'actual-dn.log').open('x') as stream:
            process = subprocess.Popen(command, cwd=repo, stdout=stream, stderr=subprocess.STDOUT)
            state['actual_child_pid'] = process.pid
            write(summary_path, state)
            code = process.wait()
        state.update(actual_child_returncode=code, actual_child_seconds=time.monotonic()-begin,
                     status='actual_child_returned')
        child_summary = out/'actual-dn/summary.json'
        if child_summary.is_file():
            state['actual_child_summary'] = ref(child_summary)
        write(summary_path, state)
        if code:
            return code if code > 0 else 3
        gate = module('_actual_qr_frontier_final_coupled_gate', HERE/'integral_memory_qr_actual_coupled_prefix.py')
        child = load(child_summary)
        record, physical, binding, provenance = gate.accepted_coupled(
            child['result']['run'], child_summary)
        del record, physical
        state.update(status='real_lambda_one_integral64_complete_full_Jacobian_QR_native_memory_actual_DN_gates_passed',
            accepted_actual_dn=True, actual_coupled_provenance=provenance,
            final_physical_height_binding=child['result']['full_height_binding'],
            final_physical_packet=binding['packet'], source_kind=provenance['source_kind'])
        write(summary_path, state)
        return 0
    except Exception as error:
        state.update(status='actual_frontier_not_accepted', error=repr(error))
        write(summary_path, state)
        return 1


if __name__ == '__main__':
    sys.exit(main())
