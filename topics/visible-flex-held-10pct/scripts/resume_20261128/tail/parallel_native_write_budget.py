#!/usr/bin/env python3
"""Original native round-robin work with exact staged write gates and full logs.

Only I/O call sites are adapted. The original split_wire/output_records,
native command and stage assignment, state/Jacobian bytes, failure ordering,
parent merge order and original retain_shards policy remain. Kernel stdout
and stderr pass through bounded-memory lossless drains, not truncation. This
is a new execution/provider identity, not a claim that the old wrapper ran.
"""
import hashlib
import importlib.util
import inspect
import json
import os
from pathlib import Path
import sys
import textwrap

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
ORIGINAL = SCRIPTS/'resume_n4_tail/native_extended/parallel_native_batch.py'
ORIGINAL_SHA256 = '9177a8499517695deebf00907c64bdc08adc5e5fd2229c8987a2a7ac8ef6bb42'
KERNEL = ORIGINAL.with_name('frozen_flow_production.cpp')
KERNEL_SHA256 = 'e5a7d3b0a1021aae54fabcd3c5baae0558cab4246b4a10cfdeb31b6d275a8ddf'
sys.path.insert(0, str(HERE))
import native_request_write_budget as budget


def ref(path):
    return budget.ref(path)


def checked(value):
    if not isinstance(value, dict) or set(value) != {'path', 'sha256'}:
        raise ValueError('Require an exact native storage source reference')
    path = Path(value['path']).resolve()
    if value != ref(path):
        raise ValueError('Native storage source changed: '+str(path))
    return path


if ref(ORIGINAL)['sha256'] != ORIGINAL_SHA256 or ref(KERNEL)['sha256'] != KERNEL_SHA256:
    raise ValueError('The literal original parallel/kernel dependency changed')
_spec = importlib.util.spec_from_file_location('_held10_original_parallel_for_write_budget', ORIGINAL)
original = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = original
_spec.loader.exec_module(original)


def _new_write_budget(source, destination, shape, workers, plan, plan_path):
    policy = plan['staged_write_budget']
    if (policy.get('schema') != budget.SCHEMA
            or policy.get('original_retention_policy') is not plan.get('retain_shards', False)
            or checked(policy['original_parallel_source']) != ORIGINAL
            or checked(policy['write_budget_source']) != Path(budget.__file__).resolve()
            or checked(policy['parallel_provider_source']) != Path(__file__).resolve()
            or checked(policy['literal_kernel_source']) != KERNEL):
        raise ValueError('The explicit original native write-budget policy differs')
    manifest_path = Path(os.environ['VISIBLE_FLEX_NATIVE_MANIFEST']).resolve()
    expected = os.environ['VISIBLE_FLEX_NATIVE_MANIFEST_SHA256']
    if ref(manifest_path)['sha256'] != expected:
        raise ValueError('The actual parent-bound native manifest changed')
    manifest = json.loads(manifest_path.read_text())
    files = manifest['native_files']
    if (manifest.get('schema') != 'n4-native-batch-adapter-v1'
            or manifest.get('staged_write_budget_schema') != budget.SCHEMA
            or checked(files['parallel_plan']) != Path(plan_path).resolve()
            or checked(files['parallel_wrapper']) != Path(__file__).resolve()
            or checked(files['write_budget_python']) != Path(budget.__file__).resolve()
            or checked(files['original_parallel_wrapper']) != ORIGINAL
            or checked(files['cpp']) != KERNEL
            or files['executable'] != plan['native_cli']
            or manifest['execution_provider']['workers'] != plan['workers']
            or workers != min(plan['workers'], shape['count'])):
        raise ValueError('The actual native executable/source/plan write contract differs')
    result = budget.RequestWriteBudget(source, destination, shape, workers,
                                      spare_bytes=policy['minimum_spare_bytes'])
    return result


REPLACEMENTS = [
    (
        '    directory.mkdir(parents=True)\n',
        '    write_budget = _new_write_budget(src, dst, shape, workers, plan, args.plan)\n'
        '    write_budget.create_original_directory()\n'
    ),
    (
        '            inp.write_bytes(header+body)\n',
        '            write_budget.write_binary(inp, header+body)\n'
    ),
    (
        "            with stdout.open('xb') as so, stderr.open('xb') as se:\n"
        "                proc = subprocess.Popen([str(native), str(inp), str(out)], stdout=so, stderr=se)\n",
        "            proc = write_budget.spawn_original([str(native), str(inp), str(out)],\n"
        "                                                       stdout, stderr, out)\n"
    ),
    (
        "            rc = item['process'].wait()\n",
        "            rc = item['process'].wait()\n"
        "            write_budget.join_original_logs(item['process'])\n"
    ),
    (
        "        with dst.open('xb') as stream:\n",
        "        with write_budget.binary_writer(dst) as stream:\n"
    ),
    (
        "                process.wait()\n"
        "        result['elapsed_seconds'] = time.monotonic()-begun\n",
        "                process.wait()\n"
        "            write_budget.join_original_logs(process, raise_errors=False)\n"
        "        result['elapsed_seconds'] = time.monotonic()-begun\n"
    ),
    (
        "        metadata.write_text(json.dumps(result,indent=2,allow_nan=False)+'\\n')\n",
        "        result['staged_write_budget'] = write_budget.finish_before_original_retention(result)\n"
        "        write_budget.write_text_exact(metadata, json.dumps(result,indent=2,allow_nan=False)+'\\n')\n"
    ),
]


def _clone_main():
    source = textwrap.dedent(inspect.getsource(original.main))
    adjusted = source
    for before, after in REPLACEMENTS:
        if adjusted.count(before) != 1:
            raise ValueError('The original native I/O source anchor changed: '+before[:80])
        adjusted = adjusted.replace(before, after, 1)
    reversed_source = adjusted
    for before, after in reversed(REPLACEMENTS):
        if reversed_source.count(after) != 1:
            raise ValueError('A declared native I/O source replacement is ambiguous')
        reversed_source = reversed_source.replace(after, before, 1)
    if reversed_source != source:
        raise ValueError('An undeclared original native body edit was introduced')
    namespace = dict(original.main.__globals__)
    namespace.update(__file__=str(Path(__file__).resolve()), __doc__=__doc__,
                     _new_write_budget=_new_write_budget)
    exec(compile(adjusted, '<original-native-exact-write-gates>', 'exec'), namespace)
    return namespace['main'], dict(original_main_sha256=hashlib.sha256(source.encode()).hexdigest(),
        adapted_main_sha256=hashlib.sha256(adjusted.encode()).hexdigest(),
        declared_io_source_replacements=[dict(before=a, after=b) for a,b in REPLACEMENTS],
        reverse_declared_changes_reproduce_original_main=True,
        original_split_wire_source=ref(ORIGINAL),
        original_output_records_source=ref(ORIGINAL),
        original_numeric_payload_decoded_or_reencoded=False,
        original_child_partition_and_merge_loops_unchanged=True,
        original_retention_policy_unchanged=True)


_main, MAIN_CONTRACT = _clone_main()


def description():
    return dict(schema=budget.SCHEMA, source=ref(__file__),
        original_parallel=ref(ORIGINAL), original_kernel=ref(KERNEL),
        write_budget_helper=ref(budget.__file__), scope=__doc__,
        original_split_wire_function_identical=_main.__globals__['split_wire'] is original.split_wire,
        original_output_records_function_identical=_main.__globals__['output_records'] is original.output_records,
        source_contract=MAIN_CONTRACT, native_process_executed=False,
        mathematical_acceptance_produced=False,
        parent_JS_adapter_and_fresh_explicit_manifest_required=True)


def main():
    if sys.argv[1:] == ['--describe']:
        print(json.dumps(description(), indent=2, allow_nan=False), flush=True)
        return 0
    return _main()


if __name__ == '__main__':
    sys.exit(main())
