#!/usr/bin/env python3
"""Prepare an independent original-native transport with staged exact write gates.

The original installer still constructs the original owned stage/native hook.
Only the new owned adapter's I/O call sites and parallel provider identity are
then adapted. All kernel, factory, numerical core and original parameters,
round-robin stage partition, original output decoding/merge and scientific
gates are retained. This is preparation, not a native solve or a new source
kind for any existing outer/own-fixed coordinator. Those callers must select
this new installer and its manifest explicitly before claiming this scope.
"""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
NATIVE = SCRIPTS/'resume_n4_tail/native_extended'
ORIGINAL_INSTALLER = NATIVE/'prepare_recovered_native.py'
ORIGINAL_ADAPTER = NATIVE/'native_batch_adapter.mjs'
ORIGINAL_PARALLEL = NATIVE/'parallel_native_batch.py'
NODE_POLICY = HERE/'native_request_write_budget.mjs'
PYTHON_POLICY = HERE/'native_request_write_budget.py'
PARALLEL = HERE/'parallel_native_write_budget.py'
SCHEMA = 'original-native-request-staged-exact-write-budget-v1'
EXPECTED = {
    ORIGINAL_INSTALLER:'08f6f0de7e1737a41864d9d420f48255a523c8aebea36dfa75de1a45940bc99b',
    ORIGINAL_ADAPTER:'9931feea9bc905cdc700c4f5078a6ad2af0a215fa5bc2fd1c84212662cbd2718',
    ORIGINAL_PARALLEL:'9177a8499517695deebf00907c64bdc08adc5e5fd2229c8987a2a7ac8ef6bb42',
    NATIVE/'frozen_flow_production.cpp':'e5a7d3b0a1021aae54fabcd3c5baae0558cab4246b4a10cfdeb31b6d275a8ddf',
    NATIVE/'frozen_flow.h':'88d7b9bc6c92a3d73ca33b2152e8bac078b6c9b3f90167f5e0a3409dd01f8356',
    NATIVE/'native_batch_factory.mjs':'4bf754298349103c1e5a4fe3c6330cb183bf61b9a306bbef2148eb531ef15c53',
}
MIB = 2**20


def ref(path):
    path = Path(path).resolve()
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda:stream.read(MIB), b''):
            digest.update(block)
    return dict(path=str(path), sha256=digest.hexdigest())


def once(text, before, after):
    if text.count(before) != 1:
        raise ValueError('The original exact native I/O anchor changed: '+before[:100])
    return text.replace(before, after, 1)


def write_known(path, data, spare, *, replace=False):
    path = Path(path)
    data = data.encode('utf-8') if isinstance(data, str) else bytes(data)
    actual = shutil.disk_usage(path.parent).free
    # Preparation is a bounded small-code/metadata phase. No wait log is
    # needed; a failed real gate is an explicit engineering preparation error.
    required = len(data)+spare+MIB
    if actual < required:
        raise OSError('Actual free disk cannot hold this complete preparation write and spare')
    mode = 'wb' if replace else 'xb'
    with path.open(mode) as stream:
        stream.write(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('source-topic', 'dest', 'native-cli'):
        parser.add_argument('--'+key, type=Path, required=True)
    for key in ('modes', 'spacing', 'quadrature'):
        parser.add_argument('--'+key, type=int, required=True)
    parser.add_argument('--steps', type=int, default=16)
    parser.add_argument('--workers', type=int, default=4)
    parser.add_argument('--minimum-native-write-spare-mib', type=int, default=16)
    args = parser.parse_args()
    if not 1 <= args.workers <= 4 or args.minimum_native_write_spare_mib < 16:
        raise ValueError('Keep the original one-to-four native workers and explicit >=16MiB I/O spare')
    for path, expected in EXPECTED.items():
        if ref(path)['sha256'] != expected:
            raise ValueError('The original native preparation dependency changed: '+str(path))
    source, destination, executable = map(lambda p:Path(p).resolve(),
                                          (args.source_topic, args.dest, args.native_cli))
    if destination.exists() or not destination.parent.is_dir():
        raise FileExistsError('Use a fresh destination inside an existing owned work directory')
    if any(path.is_symlink() for path in source.rglob('*')):
        raise ValueError('This explicit preparation requires an ordinary owned source tree')
    spare = args.minimum_native_write_spare_mib*MIB
    originals = [p for p in source.rglob('*') if p.is_file()]
    needed = sum(p.stat().st_size for p in originals)+sum(p.stat().st_size for p in
                 (NODE_POLICY, PYTHON_POLICY, PARALLEL))+spare+8*MIB
    if shutil.disk_usage(destination.parent).free < needed:
        raise OSError('Actual disk does not cover the complete original owned copy and small metadata')
    command = [sys.executable, str(ORIGINAL_INSTALLER),
        '--source-topic', str(source), '--dest', str(destination), '--native-cli', str(executable),
        '--modes', str(args.modes), '--spacing', str(args.spacing), '--quadrature', str(args.quadrature),
        '--steps', str(args.steps), '--workers', str(args.workers)]
    prepared = subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    original_manifest_path = destination/'native-manifest.json'
    original_manifest_bytes = original_manifest_path.read_bytes()
    original_manifest = json.loads(original_manifest_bytes)
    write_known(destination/'native-manifest-before-write-budget.json',
                original_manifest_bytes, spare)
    adapter = destination/'scripts/native_batch_adapter.mjs'
    original_adapter = adapter.read_text()
    factory = destination/'scripts/native_batch_factory.mjs'
    factory_before = ref(factory)
    core = destination/'scripts/950f-tail-stage-core.mjs'
    core_before = ref(core)
    installed_node_policy = destination/'scripts/native_request_write_budget.mjs'
    write_known(installed_node_policy, NODE_POLICY.read_bytes(), spare)
    changes = [
        (
            "import os from 'node:os';\n",
            "import os from 'node:os';\n"
            "import {makeNativeWriteBudget} from './native_request_write_budget.mjs';\n"
        ),
        (
            "function saveJSON(p,x){\n  fs.writeFileSync(p,JSON.stringify(x,null,2)+'\\n',{flag:'wx'});\n",
            "function saveJSON(p,x,writeBudget){\n  writeBudget.exclusive(p,JSON.stringify(x,null,2)+'\\n');\n"
        ),
        (
            "  assert(manifest.schema==='n4-native-batch-adapter-v1','Unsupported native adapter manifest');\n",
            "  assert(manifest.schema==='n4-native-batch-adapter-v1','Unsupported native adapter manifest');\n"
            "  assert(manifest.staged_write_budget_schema==='"+SCHEMA+"','Explicit staged native write manifest required');\n"
        ),
        (
            "  const event=row=>fs.appendFileSync(eventsPath,JSON.stringify({time:new Date().toISOString(),...row})+'\\n');\n",
            "  const writeBudget=makeNativeWriteBudget(manifest,binding,runDir,scope);\n"
            "  const event=row=>writeBudget.append(eventsPath,JSON.stringify({time:new Date().toISOString(),...row})+'\\n');\n"
        ),
        (
            "fs.writeFileSync(templatePath,template,{flag:'wx'});",
            "writeBudget.exclusive(templatePath,template,'before_original_full_static_template');"
        ),
        (
            "  fs.writeFileSync(staticPath,gzipSync(JSON.stringify(staticData)+'\\n'),{flag:'wx'});",
            "  writeBudget.exclusive(staticPath,gzipSync(JSON.stringify(staticData)+'\\n'),'before_original_complete_static_metadata_gzip');"
        ),
        (
            "    fs.writeFileSync(inputPath,prepared.input,{flag:'wx'});",
            "    writeBudget.requestInput(inputPath,prepared.input,prepared.withJac,counts);"
        ),
        (
            "    fs.writeFileSync(stdoutPath,child.stdout??Buffer.alloc(0),{flag:'wx'});",
            "    writeBudget.exclusive(stdoutPath,child.stdout??Buffer.alloc(0),'before_original_complete_parent_stdout');"
        ),
        (
            "    fs.writeFileSync(stderrPath,child.stderr??Buffer.alloc(0),{flag:'wx'});",
            "    writeBudget.exclusive(stderrPath,child.stderr??Buffer.alloc(0),'before_original_complete_parent_stderr');"
        ),
        (
            "    const record=saveJSON(prefix+'-record.json',outcome);",
            "    outcome.native_write_budget_start=writeBudget.lastRequest;\n"
            "    outcome.native_write_budget_pre_record_statistics=writeBudget.statistics;\n"
            "    const record=saveJSON(prefix+'-record.json',outcome,writeBudget);"
        ),
        (
            json.dumps(str(ORIGINAL_PARALLEL)),
            json.dumps(str(PARALLEL))
        ),
    ]
    adjusted = original_adapter
    for before, after in changes:
        adjusted = once(adjusted, before, after)
    reversed_source = adjusted
    for before, after in reversed(changes):
        reversed_source = once(reversed_source, after, before)
    if reversed_source != original_adapter:
        raise ValueError('An undeclared native adapter body change was introduced')
    write_known(adapter, adjusted, spare, replace=True)
    plan_path = destination/'native-parallel-plan.json'
    plan = json.loads(plan_path.read_text())
    if (plan.get('workers') != args.workers or plan.get('native_cli') != ref(executable)
            or plan.get('retain_shards') is not False):
        raise ValueError('The actual original prepared native plan differs')
    policy = dict(schema=SCHEMA, minimum_spare_bytes=spare,
        original_retention_policy=plan['retain_shards'],
        original_parallel_source=ref(ORIGINAL_PARALLEL), write_budget_source=ref(PYTHON_POLICY),
        parallel_provider_source=ref(PARALLEL), literal_kernel_source=ref(NATIVE/'frozen_flow_production.cpp'))
    plan['staged_write_budget'] = policy
    write_known(plan_path, json.dumps(plan, indent=2, allow_nan=False)+'\n', spare, replace=True)
    manifest = dict(original_manifest)
    manifest.update(installer=ref(__file__), original_installer=ref(ORIGINAL_INSTALLER),
        staged_write_budget_schema=SCHEMA,
        staged_write_budget=dict(schema=SCHEMA, minimum_spare_bytes=spare,
            original_retention_policy=plan['retain_shards'], node_write_budget_source=ref(installed_node_policy),
            every_actual_text_write_measured=True, native_binary_capacity_includes_all_children=True,
            bounded_latest_resource_observations=True, no_total_future_history_bound_claimed=True),
        owned_sources=[ref(p) for p in sorted(destination.rglob('*.mjs'))],
        preparation_only=True)
    manifest['native_files'] = dict(original_manifest['native_files'],
        parallel_wrapper=ref(PARALLEL), parallel_plan=ref(plan_path),
        original_parallel_wrapper=ref(ORIGINAL_PARALLEL), write_budget_python=ref(PYTHON_POLICY))
    manifest['execution_provider'] = dict(workers=args.workers, wrapper=ref(PARALLEL),
        original_wrapper=ref(ORIGINAL_PARALLEL), plan=ref(plan_path), staged_write_budget_schema=SCHEMA)
    manifest['write_budget_source_contract'] = dict(
        original_preparation_adapter_sha256=hashlib.sha256(original_adapter.encode()).hexdigest(),
        installed_adapter_sha256=ref(adapter)['sha256'],
        reverse_declared_IO_changes_reproduce_original_prepared_adapter=True,
        declared_IO_source_replacements=[dict(before=a, after=b) for a,b in changes],
        original_native_kernel_and_factory_unchanged=True,
        original_full_state_Jacobian_wire_and_numeric_input_bytes_unchanged=True,
        original_parallel_stage_assignment_and_merge_order_unchanged=True,
        parent_spawnSync_maxBuffer_unchanged=True,
        source_provider_relabelled_as_old_execution=False,
        original_installer_sha256=EXPECTED[ORIGINAL_INSTALLER],
        original_factory_before=factory_before, original_core_before=core_before)
    if ref(factory) != factory_before or ref(core) != core_before:
        raise ValueError('The original native factory/core changed during an I/O-only preparation')
    write_known(original_manifest_path, json.dumps(manifest, indent=2, allow_nan=False)+'\n',
                spare, replace=True)
    checks = []
    for file in (adapter, installed_node_policy, factory):
        result = subprocess.run(['node', '--check', str(file)], check=True,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        checks.append(dict(source=ref(file), returncode=result.returncode))
    for file in (PYTHON_POLICY, PARALLEL, Path(__file__)):
        compile(file.read_bytes(), str(file), 'exec')
    receipt = dict(schema=SCHEMA, status='original_native_with_explicit_staged_writes_prepared',
        recorded_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        source=ref(__file__), original_installer_command=command,
        original_installer_returncode=prepared.returncode,
        original_installer_stdout_sha256=hashlib.sha256(prepared.stdout).hexdigest(),
        original_installer_stderr_sha256=hashlib.sha256(prepared.stderr).hexdigest(),
        original_intermediate_manifest=ref(destination/'native-manifest-before-write-budget.json'),
        final_native_manifest=ref(original_manifest_path), final_parallel_plan=ref(plan_path),
        source_contract=manifest['write_budget_source_contract'], real_node_syntax_checks=checks,
        actual_python_compile_count=3, native_process_executed=False,
        original_outer_or_fixed_source_kind_adapter_selected=False,
        new_accepted_field=False, original_scientific_gates_changed=False)
    receipt_path = destination/'native-write-budget-preparation.json'
    write_known(receipt_path, json.dumps(receipt, indent=2, allow_nan=False)+'\n', spare)
    print(json.dumps(dict(source_topic=str(destination), manifest=ref(original_manifest_path),
        preparation=ref(receipt_path), schema=SCHEMA, native_process_executed=False)), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
