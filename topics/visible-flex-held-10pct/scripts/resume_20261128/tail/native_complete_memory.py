#!/usr/bin/env python3
"""Bind complete original native equations to explicit storage ownership.

The original staged-write manifest remains untouched.  A separate sidecar
binds its independently prepared input tree, bounded exact point cache,
typed complete COO helper and response-after-serialization last-use policy.
All checks below are read-only; none evaluates a profile, field or Jacobian.
"""
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import native_request_write_budget as write_budget
import sparse_shooting_linear_typed_coo as typed

SCHEMA = 'original-native-full-shooting-typed-coo-response-lifetime-v1'
STATUS = 'original_complete_native_memory_source_prepared'
SIDECAR = 'native-complete-memory.json'
POLICY = HERE/'tail_worker_memory_policy.mjs'
CACHE = HERE.parent/'design/bounded_tail_point_cache.mjs'
INSTALLER = HERE/'prepare_native_complete_memory.py'
WRITE_INSTALLER = HERE/'prepare_native_request_write_budget.py'
WORKER = 'scripts/950f-tail-stage-port-v3.mjs'
RECALIBRATION = 'scripts/closing_recalibrated_tail.mjs'
CORE = 'scripts/950f-tail-stage-core.mjs'
ADDED = {'scripts/held10-tail-memory-policy.mjs':POLICY,
         'scripts/held10-bounded-point-cache.mjs':CACHE}
INPUT_SHA256 = {
    WORKER:'4e5f7f4cd31c81b633c826a24b208bc8a0aa2b791132c73238a5a61cf0e2a398',
    RECALIBRATION:'4a109f26b0e6c9741dfff678c0fe42da4935bfda9c605e55688e97848aef0dd6',
    CORE:'0b61c0adb03643fcc62fb5b79111197e34a4a533c741e043eca42be4b2c92c32',
}
DEPENDENCY_SHA256 = {
    CACHE:'7cc1a5109bd654d8b69b3dfec9120097d9d76ff12bae38f99aebbfdbce626946',
    WRITE_INSTALLER:'84242af6451f6bfb5981eecfafa27367b3c757e1cb85cdd867931090f868a511',
    HERE/'native_request_write_budget.py':'bfb6af9243b507630500f0a2feb166fb5c36a1149df73d168c2b5bc27a89eaac',
    HERE/'sparse_shooting_linear_typed_coo.py':'b92898b79b65e9da5affb9bc51af278dac2e52b32dcbd639fec6ef5fe126fe34',
}
BOUNDED_RECALIBRATION_SHA256 = '3f356b4bafe257c3bab45e9c73825e4872a3d1b579b11e7c9dbcec9b456b44cb'
NATIVE_IMPORT = (
    "import {createSplitFluxCompactTailDN as createCompactTailDN} from './950f-tail-stage-split.mjs';",
    "import {createNativeCompactTailDN as createCompactTailDN} from './native_batch_factory.mjs';",
)
PACKET_NAMES = {
    '950f-tail-client-v3.py', '950f-tail-stage-port-v3.mjs', '950f-tail-stage-core.mjs',
    '950f-tail-stage-split.mjs', '950f-tail-subdivision.mjs', '950f-tail-warm-remesh.mjs',
    'closing_weighted_tail.mjs', 'closing_recalibrated_tail.mjs',
}


def ref(path):
    return write_budget.ref(path)


def load(path):
    return json.loads(Path(path).read_text())


def digest_text(text):
    return hashlib.sha256(text.encode()).hexdigest()


def once(text, before, after):
    if text.count(before) != 1:
        raise ValueError('The complete original source anchor is not unique: '+before[:100])
    return text.replace(before, after, 1)


def source_files():
    return [Path(__file__).resolve(), INSTALLER, POLICY, CACHE,
            HERE/'sparse_shooting_linear_typed_coo.py', typed.ORIGINAL,
            WRITE_INSTALLER, HERE/'native_request_write_budget.py']


def inventory(root):
    root = Path(root).resolve()
    result = {}
    for path in sorted(root.rglob('*')):
        relative = path.relative_to(root)
        if '__pycache__' in relative.parts or path.suffix == '.pyc':
            continue
        if path.is_symlink():
            raise ValueError('Use an ordinary owned source tree, not symbolic source links')
        if path.is_file():
            result[str(relative)] = dict(sha256=ref(path)['sha256'], bytes=path.stat().st_size)
    return result


def worker_changes():
    serialization = "  console.log(JSON.stringify({converged:sol.converged,residual:sol.normalizedResidual,jets:sol.jets,heightJetJacobian:sol.heightJetJacobian??null,history:sol.history,audit:sol.audit??null,checkpoint}));\n"
    return [
        ("import readline from 'node:readline';\n",
         "import readline from 'node:readline';\nimport {createTailMemoryPolicy} from './held10-tail-memory-policy.mjs';\n"),
        ('const physical=createRecalibrationFactory(cfg).assemble();',
         'const memoryPolicy=createTailMemoryPolicy(cfg,trace);\nconst physical=createRecalibrationFactory(cfg).assemble();'),
        ('  const sol=dn.solve(', '  let sol=dn.solve('),
        ('  if(sol.converged)last=sol;\n', ''),
        (serialization, serialization+'  const nextLast=memoryPolicy.afterSerializedResponse(sol);\n  if(nextLast!==null)last=nextLast;\n  sol=null;\n'),
        ('process.stdin.destroy();\n', 'memoryPolicy.finish(call);\nprocess.stdin.destroy();\n'),
    ]


def edited_worker(original):
    text = original
    for before, after in worker_changes():
        text = once(text, before, after)
    recovered = text
    # The deletion has an empty image; restore it at its unique original
    # following response trace, not by replacing an arbitrary empty string.
    trace_anchor = "  trace({event:'response',call,elapsed_ms:Date.now()-start,converged:sol.converged,residual:sol.normalizedResidual,maxChartCondition:Math.max(...sol.history.map(x=>x.chartCondition??0))});"
    for before, after in reversed(worker_changes()):
        recovered = (once(recovered, trace_anchor, before+trace_anchor)
                     if not after else once(recovered, after, before))
    if recovered != original:
        raise ValueError('The complete original worker was not recovered exactly')
    return text


def source_contract(source):
    source = Path(source).resolve()
    for path, expected in DEPENDENCY_SHA256.items():
        if ref(path)['sha256'] != expected:
            raise ValueError('The explicitly selected storage source changed: '+str(path))
    for name, expected in INPUT_SHA256.items():
        if ref(source/name)['sha256'] != expected:
            raise ValueError('The exact original sparse/shared/periodic/chord source differs: '+name)
    original_worker = (source/WORKER).read_text()
    worker = edited_worker(original_worker)
    original_recalibration = (source/RECALIBRATION).read_text()
    cache_before = '   const cache=new Map();entry.point=x=>{'
    cache_after = '   const cache=createBoundedPointCache({capacity:2048});entry.point=x=>{'
    imported = "import {createBoundedPointCache} from './held10-bounded-point-cache.mjs';\n"
    recalibration = imported+once(original_recalibration, cache_before, cache_after)
    if (digest_text(recalibration) != BOUNDED_RECALIBRATION_SHA256
            or once(recalibration[len(imported):],cache_after,cache_before) != original_recalibration):
        raise ValueError('The installed bounded point cache is not the exact executed design source')
    expected = dict(schema=SCHEMA, original_worker=ref(source/WORKER),
        original_recalibration=ref(source/RECALIBRATION),
        original_stage_core=ref(source/CORE), worker_policy=ref(POLICY),
        bounded_point_cache=ref(CACHE),
        prepared_worker_sha256=digest_text(worker),
        bounded_recalibration_sha256=digest_text(recalibration),
        exact_worker_changes=[dict(before=a,after=b) for a,b in worker_changes()],
        original_complete_response_serialization_retained=True,
        worker_changes_reverse_to_complete_original=True,
        original_chord_and_full_final_J_body_unchanged=True,
        original_point_miss_arithmetic_unchanged=True,
        previous_response_last_retains_only_complete_states_and_cut_height=True,
        release_occurs_after_original_complete_audit_and_serialization=True,
        old_worker_or_native_execution_identity_claimed=False,
        linear_helper=typed.description())
    return {WORKER:worker, RECALIBRATION:recalibration}, expected


def verify_prepared_native(manifest_path):
    """Check the actual independent input/native tree and all source bytes."""
    manifest_path = Path(manifest_path).resolve()
    owner, manifest = manifest_path.parent, load(manifest_path)
    sidecar_path = owner/SIDECAR
    sidecar = load(sidecar_path)
    staged = write_budget.verify_prepared_manifest(manifest_path)
    if (sidecar.get('schema') != SCHEMA or sidecar.get('status') != STATUS
            or sidecar.get('source') != ref(INSTALLER)
            or sidecar.get('verifier') != ref(__file__)
            or sidecar.get('native_manifest') != ref(manifest_path)
            or sidecar.get('staged_preparation') != staged
            or sidecar.get('native_process_executed') is not False
            or sidecar.get('mathematical_or_outer_acceptance_inferred') is not False):
        raise ValueError('A separate actual complete-memory preparation is required')
    original = Path(sidecar['original_source_topic']).resolve()
    prepared = Path(sidecar['prepared_input_source_topic']).resolve()
    if prepared == original or prepared == owner or Path(manifest['original_source_topic']).resolve() != prepared:
        raise ValueError('The complete memory input tree was not independently prepared')
    texts, contract = source_contract(original)
    if sidecar.get('source_contract') != contract:
        raise ValueError('The declared exact complete-memory source changes differ')
    before, actual = inventory(original), inventory(prepared)
    if before != sidecar['original_source_inventory'] or actual != sidecar['prepared_input_inventory']:
        raise ValueError('The actual original/prepared complete source inventory changed')
    if set(actual) != set(before)|set(ADDED) or set(before)&set(ADDED):
        raise ValueError('An undeclared file was introduced into the complete input tree')
    for name in before:
        expected = (dict(sha256=digest_text(texts[name]),bytes=len(texts[name].encode()))
                    if name in texts else before[name])
        if actual[name] != expected:
            raise ValueError('An original input outside the declared storage change differs: '+name)
    for name,path in ADDED.items():
        if actual[name] != dict(sha256=ref(path)['sha256'],bytes=path.stat().st_size):
            raise ValueError('An actual installed input helper differs')
    for key,path in (
            ('installed_worker',owner/WORKER),
            ('installed_worker_policy',owner/'scripts/held10-tail-memory-policy.mjs'),
            ('linear_helper',HERE/'sparse_shooting_linear_typed_coo.py')):
        if sidecar.get(key) != ref(path):
            raise ValueError('The actual memory execution dependency differs: '+key)
    if (sidecar.get('linear_helper_description') != typed.description()
            or (owner/WORKER).read_text() != once(texts[WORKER],*NATIVE_IMPORT)
            or (owner/RECALIBRATION).read_bytes() != (prepared/RECALIBRATION).read_bytes()):
        raise ValueError('The actual native worker/cache/helper is not the declared complete source')
    expected_core = (prepared/CORE).read_text()
    for patch in manifest['source_patches']:
        expected_core = once(expected_core,patch['before'],patch['after'])
    if (owner/CORE).read_text() != expected_core:
        raise ValueError('An undeclared original chord or full-J body changed')
    for name in actual:
        if name not in (WORKER,CORE) and ref(owner/name)['sha256'] != actual[name]['sha256']:
            raise ValueError('An original complete input changed during native preparation: '+name)
    checks = sidecar.get('real_node_syntax_checks',[])
    expected_checked = [owner/WORKER,owner/'scripts/held10-tail-memory-policy.mjs',
                        owner/'scripts/held10-bounded-point-cache.mjs',owner/RECALIBRATION]
    if (checks != [dict(source=ref(p),returncode=0) for p in expected_checked]
            or sidecar.get('actual_python_compile_count') != 3
            or sidecar.get('staged_installer_returncode') != 0):
        raise ValueError('The complete actual preparation/syntax receipt differs')
    for name,expected in sidecar['source_hashes'].items():
        if ref(name)['sha256'] != expected:
            raise ValueError('A bound memory preparation dependency changed')
    if sidecar['source_hashes'] != {str(p):ref(p)['sha256'] for p in source_files()}:
        raise ValueError('The complete memory source binding is incomplete')
    return dict(schema=SCHEMA,verifier=ref(__file__),manifest=ref(sidecar_path),
        native_manifest=ref(manifest_path),prepared_staged_write=staged,
        original_source_topic=str(original),prepared_input_source_topic=str(prepared),
        installed_worker=sidecar['installed_worker'],linear_helper=sidecar['linear_helper'],
        linear_helper_description=sidecar['linear_helper_description'],
        complete_original_worker_recovered=True,all_unmodified_input_bytes_checked=True,
        source_preparation_only=True,actual_native_request_checked=False,
        mathematical_or_outer_acceptance_inferred=False)


def execution_environment(manifest_path, trace_file):
    """Return explicit selections; caller also sets the original native run dir."""
    prepared = verify_prepared_native(manifest_path)
    trace_file = Path(trace_file).resolve()
    return dict(VISIBLE_FLEX_NATIVE_MANIFEST=prepared['native_manifest']['path'],
        VISIBLE_FLEX_NATIVE_MANIFEST_SHA256=prepared['native_manifest']['sha256'],
        VISIBLE_FLEX_NATIVE_MEMORY_MANIFEST=prepared['manifest']['path'],
        VISIBLE_FLEX_NATIVE_MEMORY_MANIFEST_SHA256=prepared['manifest']['sha256'],
        VISIBLE_FLEX_SPARSE_LINEAR_HELPER=prepared['linear_helper']['path'],
        VISIBLE_FLEX_SPARSE_TRACE=str(trace_file.parent/'tail-complete-linear.jsonl'),
        VISIBLE_FLEX_POINT_CACHE_REPORT='')


def verify_parent_packet_sources(source_sha256, manifest_path):
    """Permit only this reversible storage transition on a complete warm packet.

    This checks source compatibility only.  The caller still checks every
    parameter/state/height/J/audit/scientific gate of the actual parent packet.
    """
    prepared = verify_prepared_native(manifest_path)
    manifest_path = Path(manifest_path).resolve()
    owner = manifest_path.parent
    original = Path(prepared['original_source_topic'])
    current = {name:ref(owner/'scripts'/name)['sha256'] for name in PACKET_NAMES}
    if not isinstance(source_sha256,dict) or set(source_sha256) != PACKET_NAMES:
        raise ValueError('A complete original eight-source warm packet is required')
    old = dict(current)
    old['950f-tail-stage-port-v3.mjs'] = digest_text(once((original/WORKER).read_text(),*NATIVE_IMPORT))
    old['closing_recalibrated_tail.mjs'] = ref(original/RECALIBRATION)['sha256']
    if source_sha256 not in (current,old):
        raise ValueError('The warm packet differs beyond the declared exact memory source transition')
    return dict(schema=SCHEMA,prepared_memory=prepared['manifest'],
        parent_source_sha256=dict(source_sha256),actual_source_sha256=current,
        source_transition=('same_explicit_memory_source' if source_sha256 == current
                           else 'exact_original_worker_and_cache_to_declared_memory_source'),
        all_other_original_worker_sources_unchanged=True,
        parameter_state_height_J_audit_acceptance_inferred=False)


def verify_complete_execution(run_directory, manifest_path, trace_file):
    """Bind complete real request records and returned storage-only diagnostics."""
    prepared = verify_prepared_native(manifest_path)
    native = write_budget.verify_complete_run_receipts(run_directory,manifest_path)
    trace_file = Path(trace_file).resolve()
    starts, terminals, requests, responses, failures = [],[],{}, {},set()
    with trace_file.open() as stream:
        for line in stream:
            row = json.loads(line)
            event = row.get('event')
            if event == 'complete_tail_memory_start': starts.append(row)
            elif event == 'complete_tail_memory_terminal': terminals.append(row)
            elif event == 'request':
                call = row.get('call')
                if type(call) is not int or call != len(requests)+1:
                    raise ValueError('The actual original worker request sequence differs')
                requests[call] = row
            elif event == 'response':
                call = row.get('call')
                if call not in requests or call in responses or call in failures:
                    raise ValueError('The original worker response has no unique request')
                responses[call] = row
            elif event == 'failure':
                call = row.get('call')
                if call not in requests or call in failures or call in responses:
                    raise ValueError('The actual worker failure/serialization is incomplete')
                failures.add(call)
    if (len(starts) != 1 or len(terminals) != 1 or not requests
            or set(requests) != set(responses)|failures):
        raise ValueError('The actual complete worker has not returned all source/lifetime events')
    start, terminal = starts[0],terminals[0]
    linear_path = trace_file.parent/'tail-complete-linear.jsonl'
    if (start.get('schema') != SCHEMA or terminal.get('schema') != SCHEMA
            or start.get('manifest') != prepared['manifest']
            or terminal.get('manifest') != prepared['manifest']
            or start.get('worker') != prepared['installed_worker']
            or start.get('linear_helper') != prepared['linear_helper']
            or start.get('sparse_trace') != str(linear_path)):
        raise ValueError('The actual worker did not select the bound complete memory sources')
    stages = {row['stages'] for row in native['actual_completed_requests']}
    modes = {row['modes'] for row in native['actual_completed_requests']}
    if len(stages) != 1 or len(modes) != 1:
        raise ValueError('The complete original native request dimensions changed')
    L,M = stages.pop(),modes.pop()
    K,n = 2*M,(L+1)*2*M
    jac_responses = sum(requests[call]['jacobian'] for call in responses)
    converged = sum(row.get('converged') is True for row in responses.values())
    expected = dict(actual_requests=len(requests),serialized_responses=len(responses),
        compact_last_replacements=converged,released_full_J_responses=jac_responses,
        released_full_J_scalar_entries=jac_responses*L*K*K,
        latest_retained_state_rows=L+1 if converged else 0,
        latest_retained_state_width=K if converged else 0,
        cross_request_full_stage_J_retained=False,
        original_complete_response_serialization_before_release=True,
        original_complete_states_and_cut_height_retained=True,
        original_native4_chord3_outer8_gates_changed=False)
    if any(terminal.get(key) != value for key,value in expected.items()):
        raise ValueError('The actual complete response/last-use counters differ')
    cache = terminal.get('point_cache',{})
    if (cache.get('kind') != 'bounded_complete_tail_point_cache'
            or cache.get('maximum_packed_bytes') != 64*2**20
            or cache.get('capacity_per_entry') != 2048 or cache.get('chunk_rows') != 128
            or cache.get('complete_numeric_fields_retained') is not True
            or cache.get('original_point_miss_arithmetic_unchanged') is not True
            or not 0 <= cache['packed_bytes'] <= cache['peak_packed_bytes'] <= 64*2**20):
        raise ValueError('The actual bounded point-cache source/byte contract differs')
    linear_count,tangents,nnz_max = 0,0,0
    complete_count = L*(K*K+K)+3*M
    dtype = 'int32' if max(n,complete_count) <= 2**31-1 else 'int64'
    if linear_path.is_file():
        with linear_path.open() as stream:
            for line in stream:
                row = json.loads(line)
                storage = row.get('linear_storage',{})
                if any(storage.get(key) != value for key,value in typed.description().items()):
                    raise ValueError('An actual complete linear call used another source')
                if (storage.get('complete_COO_entries_before_zero_elimination') != complete_count
                        or storage.get('COO_index_dtype') != dtype
                        or storage.get('copied_JSON_Js_reference_released') is not True
                        or storage.get('consumed_COO_inputs_released') is not True
                        or storage.get('all_original_rows_columns_refinements_and_residuals_retained') is not True
                        or row.get('dimension') != n or row.get('rhs_columns') not in (1,M)
                        or row.get('linear_solver') != 'all-node-scaled-SuperLU'):
                    raise ValueError('An actual linear response lost complete original rows/RHS or storage identity')
                linear_count += 1
                tangents += row['rhs_columns'] == M
                nnz_max = max(nnz_max,row['nnz'])
    if tangents < jac_responses:
        raise ValueError('A full original height-J response lacks its complete tangent solve trace')
    return dict(schema=SCHEMA,verifier=ref(__file__),prepared_memory=prepared,
        native_write_execution=native,worker_trace=ref(trace_file),
        linear_trace=ref(linear_path) if linear_path.is_file() else None,
        worker_requests=len(requests),serialized_responses=len(responses),
        original_failed_worker_requests=len(failures),complete_stage_count=L,modes=M,
        complete_linear_calls=linear_count,full_tangent_trace_rows=tangents,actual_maximum_nnz=nnz_max,
        response_lifetime_counters=expected,actual_point_cache=cache,
        all_original_recorded_native_requests_checked=True,
        original_backward_error_values_not_replaced_or_relaxed=True,
        mathematical_or_outer_acceptance_inferred=False)


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest',type=Path,required=True)
    args = parser.parse_args()
    print(json.dumps(verify_prepared_native(args.manifest),indent=2,allow_nan=False),flush=True)


if __name__ == '__main__':
    main()
