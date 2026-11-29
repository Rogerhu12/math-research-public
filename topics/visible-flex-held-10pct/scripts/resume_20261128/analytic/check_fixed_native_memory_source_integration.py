#!/usr/bin/env python3
"""Check actual fixed-source wiring without constructing or solving a field.

The previous six sources are explicit immutable inputs.  Existing scientific
bodies are compared, CLI/import paths are exercised, and the real prepared
native memory identity is read.  The original factory is imported but never
called. No synthetic accepted field, native response, or BVP is constructed.
"""
import os
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[name] = '1'
import argparse
import ast
import hashlib
import inspect
import json
from pathlib import Path
import resource
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
REPO = HERE.parents[4]
sys.path[:0] = [str(HERE),str(SCRIPTS/'resume_m3'),str(SCRIPTS)]


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def functions(path):
    return {item.name:item for item in ast.parse(Path(path).read_text()).body
            if isinstance(item,(ast.FunctionDef,ast.AsyncFunctionDef))}


def same(left,right):
    return ast.dump(left,include_attributes=False) == ast.dump(right,include_attributes=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--previous-sources',type=Path,required=True)
    parser.add_argument('--native-manifest',type=Path,required=True)
    parser.add_argument('--support-source',type=Path,required=True,
        help='The exact original fixed_metric_mode3_core.py imported by the real source tree')
    parser.add_argument('--out',type=Path,required=True)
    args = parser.parse_args()
    out = args.out.resolve()
    if out.exists() or out == REPO or REPO in out.parents:
        raise ValueError('Use a fresh outside-repository source-only receipt')
    started = time.monotonic()
    names = ('qr_fixed_support_actual_model.py','qr_fixed_support_actual_step.py',
        'qr_fixed_support_actual_acceptance.py','qr_fixed_support_actual_complete_jacobian_resources.py',
        'run_qr_fixed_support_actual_once.py','run_qr_anchor_fixed_actual.py')
    before = {name:args.previous_sources/name for name in names}
    for name in names:
        compile((HERE/name).read_bytes(),str(HERE/name),'exec')
        if not before[name].is_file():
            raise ValueError('Every previous complete source is required')
    old,new = map(functions,(before[names[0]],HERE/names[0]))
    if set(old) != set(new) or not all(same(old[key],new[key]) for key in old):
        raise ValueError('An original fixed-model function changed')
    model_functions = len(old)
    old,new = map(functions,(before[names[2]],HERE/names[2]))
    for key in ('height_bytes','same_path','packet_gate'):
        if not same(old[key],new[key]):
            raise ValueError('An original complete field/packet gate changed')
    left,right = old['accepted_actual_input'],new['accepted_actual_input']
    old_prefix = ast.Module(body=left.body[:-1],type_ignores=[])
    new_prefix = ast.Module(body=right.body[:len(left.body)-1],type_ignores=[])
    if not same(old_prefix,new_prefix) or not same(left.body[-1],right.body[-1]):
        raise ValueError('An existing actual field acceptance body changed')
    old,new = map(functions,(before[names[3]],HERE/names[3]))
    unchanged_resources = ('_reserve','_new_registry','_partials_gone','_old_storage_gone',
        '_observe_gate','_install_full_storage','derive_solve','solve','cleanup_joined_child')
    for key in unchanged_resources:
        if not same(old[key],new[key]):
            raise ValueError('An original full solve/resource arithmetic body changed: '+key)
    first = '        H = obj.bridge.sigma*obj.q*y[obj.iz:,-1]\n'
    last = '        if execution_lifetime_restore is not None:\n'
    def body(path):
        text = Path(path).read_text()
        return text.split(first,1)[1].split(last,1)[0]
    if body(before[names[1]]) != body(HERE/names[1]):
        raise ValueError('The original complete tail/outer/physical/metric body changed')
    help_checks = []
    for name in (names[1],names[4],names[5]):
        result = subprocess.run([sys.executable,str(HERE/name),'--help'],
            stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
        help_checks.append(dict(source=name,returncode=result.returncode,
            stdout_sha256=hashlib.sha256(result.stdout).hexdigest()))
    import qr_fixed_support_actual_model as model
    import qr_fixed_support_actual_complete_jacobian_resources as full
    support_source = args.support_source.resolve()
    if (support_source.name != 'fixed_metric_mode3_core.py'
            or digest(support_source) != full.integral_rows.SUPPORT_SHA256):
        raise ValueError('The actual original support provider must be explicitly source-bound')
    # load_model normally installs this original source directory before its
    # factory import. Reproduce only that import environment, not load_model.
    sys.path.insert(0,str(support_source.parent))
    if len(model.ANCHOR_VARIANTS) != 5:
        raise ValueError('The two explicitly independent memory sources are missing')
    for kind,(schema,name) in model.ANCHOR_VARIANTS.items():
        if kind == model.NATIVE_MEMORY_ANCHOR_SOURCE_KIND:
            expected = ('original-lambda-one-native4-chord3-outer8-prefix-full-jacobian-qr-native-memory-v1',
                        'memory_qr_actual_coupled_prefix.py')
        elif kind == model.INTEGRAL_MEMORY_ANCHOR_SOURCE_KIND:
            expected = ('original-lambda-one-native4-chord3-outer8-integral64-prefix-full-jacobian-qr-native-memory-v1',
                        'integral_memory_qr_actual_coupled_prefix.py')
        else:
            continue
        if (schema,name) != expected:
            raise ValueError('An explicit anchor source mapping differs')
    complete_sources = full.sources()
    derived,contract = full.derive_solve()
    record = {}
    original_loader = model.module
    restore = full.install_model_lifetime(model,record)
    try:
        loader = model.module('_fixed_memory_actual_geometry_loader_source_check',
            SCRIPTS/'resume_m3/actual_m3_metric_model.py')
        factory = loader._module('_metric_actual_core',SCRIPTS/'resume_m3/material_support_factory.py')
        material = sys.modules[factory.MaterialFlattenedSupportCore.__module__]
        lifetime = record['complete_fixed_model_lifetime']
        if len(lifetime['integral_installations']) != 1 or len(lifetime['installations']) != 1:
            raise ValueError('Both actual pre-core installations must occur once')
        if any(row['calls'] for row in lifetime['integral_installations'][0]['statistics'].values()):
            raise ValueError('A source-only check unexpectedly evaluated an integral')
    finally:
        restore()
    if (model.module is not original_loader or not lifetime['owned_hooks_restored']
            or getattr(material.MaterialFlattenedSupportCore._position_integral,
                       '_held10_complete_integral_row_batches',None) is not None
            or Path(inspect.getsourcefile(material._support_fields)).resolve()
               != Path(material.__file__).resolve()):
        raise ValueError('The actual loader/integral/last-use hooks were not restored')
    memory = model.module('_fixed_memory_actual_preparation_source_check',
        HERE.parent/'tail/native_complete_memory.py')
    prepared = memory.verify_prepared_native(args.native_manifest)
    environment = memory.execution_environment(args.native_manifest,out.parent/'worker-trace.jsonl')
    if environment['VISIBLE_FLEX_SPARSE_LINEAR_HELPER'] != prepared['linear_helper']['path']:
        raise ValueError('The actual explicit native helper is not the prepared complete typed source')
    receipt = dict(kind='fixed-actual-explicit-integral-and-native-memory-source-integration',
        status='source_checks_returned',previous_sources={str(path):digest(path) for path in before.values()},
        source_hashes={str(HERE/name):digest(HERE/name) for name in names},
        checker_sha256=digest(__file__),actual_compile_count=len(names),actual_help_checks=help_checks,
        actual_original_support_source=dict(path=str(support_source),sha256=digest(support_source)),
        unchanged_model_functions=model_functions,complete_original_acceptance_prefix_AST_unchanged=True,
        complete_original_packet_gate_AST_unchanged=True,
        original_complete_tail_outer_physical_metric_body_unchanged=True,
        unchanged_complete_resource_functions=list(unchanged_resources),
        complete_resource_source_count=len(complete_sources),resource_contract=contract,
        actual_precore_hook_record=record,actual_native_preparation=prepared,
        actual_explicit_native_environment=environment,
        field_factory_called=False,core_or_integral_evaluated=False,
        BVP_Jacobian_native_or_audit_executed=False,accepted_field_constructed=False,
        seconds=time.monotonic()-started,maximum_self_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        maximum_child_RSS_KiB=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
    out.write_text(json.dumps(receipt,indent=2,allow_nan=False)+'\n')
    print(json.dumps(dict(status=receipt['status'],receipt=str(out),sha256=digest(out),
        seconds=receipt['seconds'],model_functions=model_functions)),flush=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
