#!/usr/bin/env python3
"""Select exact integral-row storage around the frozen complete actual-DN QR.

The inner 8011 entry really executes in this process and keeps its complete
source/start/terminal/partial/CSR/QR checks.  This outer source installs the
already checked eef material-integral adapter before the original factory's
first core and before c56's two dead-array deletions.  All original angle and
Gauss nodes, parameter columns, center/cumsum, caches, native calls, full J,
eight outer iterations and scientific gates remain.  Neither the inner argv
nor its record is relabelled as the outer operating-system command.

The v2 lifetime fix retires the complete private portable.module wrapper
chain only after the whole delegated inner scope has returned. The real
lifetime/metric drivers legitimately add wrappers above this entry's hook.
Their presence is not an ownership violation and no live call is modified.
"""
import os
for _key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[_key] = '1'

import argparse
import ast
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SCRIPTS = ROOT.parent
DESIGN = ROOT/'design'
ANALYTIC = ROOT/'analytic'
PREVIOUS = HERE/'prefix_actual_dn_full_jacobian_qr_driver.py'
PREVIOUS_SHA256 = '8011d60a970ad80c11574e5d59fff5ede452829372263fc086986e7abd7f721b'
ADAPTER = ANALYTIC/'material_core_integral_row_batches.py'
ADAPTER_SHA256 = 'eef095afe2bf520158455c05806c123d633c64cebdc057634182934f8c38c5d8'
DESIGN_ENTRY = DESIGN/'prefix_complete_jacobian_integral_driver.py'
DESIGN_ENTRY_SHA256 = 'ef4906f66d024aefcabce211d2d4ba5333e64dd3fe99b0e638957401fe89dbad'
EVENT = DESIGN/'prefix_complete_jacobian_event_driver.py'
EVENT_SHA256 = 'b231215d60dacc791ea0be3b340569ca45ce7f903897c860efa1b5621e272c5a'
PORTABLE = SCRIPTS/'resume_m3/portable_prefix_continue.py'
FACTORY = SCRIPTS/'resume_m3/material_support_factory.py'
MATERIAL = SCRIPTS/'resume_transfer/material_flattened_support_core.py'
MATERIAL_SHA256 = '1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20'
SUPPORT_SHA256 = 'a529904e265ddc95635c6c6601ea173eb0e1383a75e458d3eaee024fe7078ead'
MISSING_INVENTORY_PATH = DESIGN/'metric_audit_observer_v2.py'
ACTUAL_OBSERVER = SCRIPTS/'resume_m3/metric_audit_observer_v2.py'
ACTUAL_OBSERVER_SHA256 = '47993e3856ebc7727b2a8e3bebfd0e9ee50f76a7261fbd3f687247c295bc8520'
SCHEMA = 'original-actual-dn-integral64-complete-prefix-partials-csr-qr-execution-v2'
RESOURCE_PROFILE = 'original-integral64-event-lifetime-full-partials-direct-CSR-postconstructor-QR-v2'
PREVIOUS_OUTER = HERE/'prefix_actual_dn_integral_qr_driver.py'
PREVIOUS_OUTER_SHA256 = '7e84a38d11556cea59b891d60b20969444f7553ae05c0c248b1dfefa0149e5fa'
TERMINAL_NAME = 'actual-dn-integral64-qr-execution.json'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ref(path):
    path = Path(path).resolve()
    return dict(path=str(path),sha256=sha(path))


def load(path):
    return json.loads(Path(path).read_text())


def checked(value):
    if not isinstance(value,dict) or set(value) != {'path','sha256'}:
        raise ValueError('An exact actual source/execution reference is required')
    path = Path(value['path']).resolve()
    if value != ref(path):
        raise ValueError('The actual integral64 source/execution changed')
    return path


def module(name,path):
    spec = importlib.util.spec_from_file_location(name,path)
    result = importlib.util.module_from_spec(spec)
    sys.modules[name] = result
    spec.loader.exec_module(result)
    return result


def previous():
    for path,expected in ((PREVIOUS,PREVIOUS_SHA256),(ADAPTER,ADAPTER_SHA256),
                          (DESIGN_ENTRY,DESIGN_ENTRY_SHA256),(EVENT,EVENT_SHA256),
                          (MATERIAL,MATERIAL_SHA256),(PREVIOUS_OUTER,PREVIOUS_OUTER_SHA256)):
        if sha(path) != expected:
            raise ValueError('The frozen complete integral/storage dependency changed: '+str(path))
    return module('_actual_dn_original_complete_QR_before_integral64',PREVIOUS)


def source_files():
    old = previous()
    return list(dict.fromkeys([Path(__file__).resolve(),PREVIOUS,ADAPTER,
        DESIGN_ENTRY,FACTORY,MATERIAL,PREVIOUS_OUTER,*corrected_inventory(old.source_files())]))


def corrected_inventory(values):
    """Map only the proven mistaken metadata path to its actual imported source."""
    values = list(values)
    if values.count(MISSING_INVENTORY_PATH) != 1 or ACTUAL_OBSERVER in values:
        raise ValueError('The frozen original observer inventory changed')
    if sha(ACTUAL_OBSERVER) != ACTUAL_OBSERVER_SHA256:
        raise ValueError('The actual original metric observer source changed')
    values[values.index(MISSING_INVENTORY_PATH)] = ACTUAL_OBSERVER
    return values


def inventory_correction():
    return dict(original_full_QR_entry=ref(PREVIOUS),
        original_metadata_path=str(MISSING_INVENTORY_PATH),
        actual_imported_observer=ref(ACTUAL_OBSERVER),
        actual_importing_driver=ref(DESIGN/'prefix_mapped_chord_metric_driver.py'),
        exactly_one_metadata_path_replaced=True,
        observer_execution_or_numerical_body_changed=False,
        old_source_file_modified=False,missing_source_file_fabricated=False,
        mapping_installed_for_actual_inner_execution_and_read_only_checker=True)


def install_inventory_correction(old):
    """Own and restore this one metadata callback; all scientific functions stay."""
    original = old.source_files
    def corrected():
        return corrected_inventory(original())
    corrected()  # Check the real unique original inventory before installing.
    old.source_files = corrected
    def restore():
        if old.source_files is not corrected:
            raise RuntimeError('The owned complete source-inventory callback changed')
        old.source_files = original
    return restore


def delegated_argv(arguments,block):
    if type(block) is not int or block != 8:
        raise ValueError('Retain the original complete radial RHS/Jacobian block eight')
    return [str(PREVIOUS),'--rhs-block',str(block),*map(str,arguments)]


def _method_hashes():
    source = MATERIAL.read_text()
    classes = [node for node in ast.parse(source).body
               if isinstance(node,ast.ClassDef) and node.name == 'MaterialFlattenedSupportCore']
    if len(classes) != 1:
        raise ValueError('The original actual material class changed')
    methods = {}
    for key,name in (('position','_position_integral'),('weighted','_weighted_integral')):
        found = [node for node in classes[0].body if isinstance(node,ast.FunctionDef) and node.name == name]
        if len(found) != 1 or found[0].decorator_list:
            raise ValueError('The original integral method source changed')
        node = found[0]
        text = ''.join(source.splitlines(keepends=True)[node.lineno-1:node.end_lineno])
        methods[key] = hashlib.sha256(text.encode()).hexdigest()
    return methods


def check_installation(installation):
    expected = dict(kind='complete_original_material_integrals_independent_row_batches',
        adapter=str(ADAPTER),adapter_sha256=ADAPTER_SHA256,
        material_source=str(MATERIAL),material_source_sha256=MATERIAL_SHA256,
        original_support_source_sha256=SUPPORT_SHA256,
        original_method_sha256=_method_hashes(),row_limits=dict(position=64,weighted=64),
        quadrature_nodes_and_weights_changed=False,original_parameter_columns_removed=False,
        constructor_cumulative_sum_or_center_changed=False,
        evaluate_or_complete_parameter_cache_changed=False,
        mean_height_or_profile_changed=False,accepted_bvp=False,complete_surface=False)
    if any(installation.get(key) != value for key,value in expected.items()):
        raise ValueError('The true integral64 installation differs from the complete original source')
    statistics = installation.get('statistics',{})
    if set(statistics) != {'position','weighted'}:
        raise ValueError('Both original integral methods need their real scalar counters')
    for row in statistics.values():
        if (set(row) != {'calls','requested_rows','original_calls','max_requested_rows','max_original_rows'}
                or any(type(value) is not int or value < 0 for value in row.values())
                or row['original_calls'] < row['calls']
                or row['max_requested_rows'] > row['requested_rows']
                or row['max_original_rows'] > row['max_requested_rows']):
            raise ValueError('The actual original integral dispatch counters are inconsistent')
    # The frozen adapter deliberately retains the original validation path
    # for nonstandard inputs.  Its actual maximum is reported, not silently
    # clamped or treated as an observed RSS credit.
    return statistics


def install_before_factory(loader_owner,record):
    """Install only source hooks; no factory/core or numeric method is called."""
    adapter = module('_actual_dn_integral64_material_rows',ADAPTER)
    original_loader = loader_owner.load_module
    restorers = []
    record['private_portable_modules_loaded'] = 0
    record['private_portable_modules_restored'] = 0

    def load_original(name,filename):
        loaded = original_loader(name,filename)
        if Path(filename).resolve() != PORTABLE:
            return loaded
        original_module = loaded.module
        record['private_portable_modules_loaded'] += 1

        def select_module(source_name,source_filename):
            actual = original_module(source_name,source_filename)
            if Path(source_filename).resolve() == FACTORY:
                material = sys.modules[actual.MaterialFlattenedSupportCore.__module__]
                if Path(material.__file__).resolve() != MATERIAL:
                    raise ValueError('The selected material implementation has another actual source')
                installation,restore = adapter.install(material,position_rows=64,weighted_rows=64)
                restorers.append(restore)
                record['actual_installations'].append(installation)
                record['installation_before_original_dead_array_adapter_and_first_core'] = True
            return actual

        loaded.module = select_module
        def restore_module():
            if record.get('inner_original_call_active') is True:
                raise RuntimeError('Cannot retire a private loader chain during the original call')
            # The real lifetime and metric drivers legitimately wrap this
            # private module again. They have completed before this restore.
            # Retire that entire private chain, as the frozen ef490 entry does;
            # do not falsely require its current top to remain select_module.
            loaded.module = original_module
            record['private_portable_modules_restored'] += 1
        restorers.append(restore_module)
        return loaded

    loader_owner.load_module = load_original
    return original_loader,load_original,restorers


def check_execution(path,actual_argv,wrapper,portable,block,expected_sha=None):
    path,wrapper,portable = map(lambda p:Path(p).resolve(),(path,wrapper,portable))
    old = previous()
    actual_argv = list(map(str,actual_argv))
    if (wrapper != Path(__file__).resolve() or portable != PORTABLE
            or block != 8 or actual_argv[1:4] != [str(wrapper),'--rhs-block','8']
            or path.name != TERMINAL_NAME
            or (expected_sha is not None and sha(path) != expected_sha)):
        raise ValueError('The actual integral64 outer command/source differs')
    arguments = actual_argv[4:]
    delegated = delegated_argv(arguments,block)
    expected = dict(schema=SCHEMA,execution_resource_profile=RESOURCE_PROFILE,
        command=actual_argv[1:],original_portable_argv=[actual_argv[0],str(PORTABLE),*arguments],
        delegated_in_process_application_argv=delegated,
        delegated_original_entry_is_not_OS_child=True,
        original_full_QR_source=ref(PREVIOUS),original_full_QR_profile=old.RESOURCE_PROFILE,
        selected_integral_adapter=ref(ADAPTER),reviewed_design_integral_reference=ref(DESIGN_ENTRY),
        design_entry_invoked=False,direct_eef_adapter_installed_by_this_outer=True,
        original_source_inventory_correction=inventory_correction(),
        position_integral_rows=64,weighted_integral_rows=64,radial_rhs_jacobian_block=8,
        original_full_partial_CSR_QR_and_native_gates_retained=True,
        original_outer_center_cumsum_mean_and_complete_evaluate_cache_retained=True,
        complete_angle_nodes_Gauss_weights_and_parameter_columns_retained=True,
        added_model_or_Jacobian_calls=0,old_full_QR_source_relabelled=False,
        mathematical_or_outer_acceptance_inferred=False,
        wrapper_returned_normally=True,owned_loader_and_integral_hooks_restored=True,
        owned_source_inventory_callback_restored=True,
        entire_private_portable_loader_chain_restored_after_inner_scope=True,
        inner_original_call_active=False,
        installation_before_original_dead_array_adapter_and_first_core=True,
        bound_sources_unchanged_at_return=True)
    record = load(path)
    if any(record.get(key) != value for key,value in expected.items()):
        raise ValueError('The complete integral64 source/execution contract differs')
    sources = {str(p):sha(p) for p in source_files()}
    if record.get('source_hashes') != sources:
        raise ValueError('The complete integral64 source bindings differ')
    start_path = checked(record['start_record'])
    if start_path != path.parent.with_name(path.parent.name+'-actual-dn-integral64-qr-start.json'):
        raise ValueError('The actual integral64 immutable start belongs to another output')
    start = load(start_path)
    if (start.get('source_hashes') != sources or start.get('actual_installations') != []
            or start.get('wrapper_returned_normally') is not False
            or start.get('owned_loader_and_integral_hooks_restored') is not False
            or start.get('owned_source_inventory_callback_restored') is not False
            or any(start.get(key) != value for key,value in expected.items()
                   if key not in ('wrapper_returned_normally','owned_loader_and_integral_hooks_restored',
                                  'owned_source_inventory_callback_restored',
                                  'entire_private_portable_loader_chain_restored_after_inner_scope',
                                  'inner_original_call_active',
                               'installation_before_original_dead_array_adapter_and_first_core',
                               'bound_sources_unchanged_at_return'))):
        raise ValueError('The integral64 terminal does not continue its actual original start')
    loaded_count = record.get('private_portable_modules_loaded')
    if (type(loaded_count) is not int or loaded_count < 1
            or record.get('private_portable_modules_restored') != loaded_count):
        raise ValueError('The complete private portable loader chain was not restored')
    installations = record.get('actual_installations',[])
    if len(installations) != 1:
        raise ValueError('Exactly one real material integral installation is required')
    check_installation(installations[0])
    inner = checked(record['original_full_QR_execution'])
    if inner != path.parent/'actual-dn-full-jacobian-qr-execution.json':
        raise ValueError('The original full QR record comes from another actual output')
    restore_inventory = install_inventory_correction(old)
    try:
        old.check_execution(inner,[actual_argv[0],*delegated],PREVIOUS,PORTABLE,block,
                            record['original_full_QR_execution']['sha256'])
    finally:
        restore_inventory()
    return ref(path)


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--rhs-block',type=int,default=8)
    options,arguments = parser.parse_known_args()
    command = list(sys.argv)
    delegated = delegated_argv(arguments,options.rhs_block)
    old = previous()
    if '--help' in arguments or '-h' in arguments:
        sys.argv = delegated
        try:
            return old.main()
        finally:
            sys.argv = command
    for flag in ('--outdir','--core-module'):
        if arguments.count(flag) != 1:
            raise ValueError('One actual complete original '+flag+' is required')
    out = Path(arguments[arguments.index('--outdir')+1]).resolve()
    factory = Path(arguments[arguments.index('--core-module')+1]).resolve()
    if factory != FACTORY:
        raise ValueError('The actual complete original material factory is required')
    start_path = out.with_name(out.name+'-actual-dn-integral64-qr-start.json')
    if out.exists() or start_path.exists():
        raise FileExistsError('Use a new actual complete integral64 output')
    sources = {str(p):sha(p) for p in source_files()}
    record = dict(schema=SCHEMA,scope=__doc__,execution_resource_profile=RESOURCE_PROFILE,
        command=command,original_portable_argv=[sys.executable,str(PORTABLE),*arguments],
        delegated_in_process_application_argv=delegated,
        delegated_original_entry_is_not_OS_child=True,
        original_full_QR_source=ref(PREVIOUS),original_full_QR_profile=old.RESOURCE_PROFILE,
        selected_integral_adapter=ref(ADAPTER),reviewed_design_integral_reference=ref(DESIGN_ENTRY),
        design_entry_invoked=False,direct_eef_adapter_installed_by_this_outer=True,
        original_source_inventory_correction=inventory_correction(),
        position_integral_rows=64,weighted_integral_rows=64,radial_rhs_jacobian_block=8,
        original_full_partial_CSR_QR_and_native_gates_retained=True,
        original_outer_center_cumsum_mean_and_complete_evaluate_cache_retained=True,
        complete_angle_nodes_Gauss_weights_and_parameter_columns_retained=True,
        added_model_or_Jacobian_calls=0,old_full_QR_source_relabelled=False,
        mathematical_or_outer_acceptance_inferred=False,source_hashes=sources,
        actual_installations=[],wrapper_returned_normally=False,
        owned_loader_and_integral_hooks_restored=False,
        owned_source_inventory_callback_restored=False,
        entire_private_portable_loader_chain_restored_after_inner_scope=False,
        inner_original_call_active=False)
    with start_path.open('x') as stream:
        stream.write(json.dumps(record,indent=2,allow_nan=False)+'\n')
    begin = time.monotonic()
    sys.path[:0] = [str(ROOT),str(DESIGN),str(ANALYTIC)]
    event = module('_actual_dn_integral64_original_event_provider',EVENT)
    loader_owner = event.previous.original.storage_driver.previous
    original_loader,load_original,restorers = install_before_factory(loader_owner,record)
    restore_inventory = install_inventory_correction(old)
    sys.argv = delegated
    try:
        record['inner_original_call_active'] = True
        result = old.main()
        if len(record['actual_installations']) != 1:
            raise ValueError('The actual complete material factory was not uniquely intercepted')
        record['wrapper_returned_normally'] = True
        return result
    except BaseException as error:
        record['actual_exception'] = type(error).__module__+'.'+type(error).__qualname__+': '+str(error)
        raise
    finally:
        record['inner_original_call_active'] = False
        identity = loader_owner.load_module is load_original
        loader_owner.load_module = original_loader
        restored = identity
        restoration_errors = []
        try:
            for restore in reversed(restorers):
                try:
                    restore()
                except BaseException as error:
                    restoration_errors.append(type(error).__name__+': '+str(error))
            try:
                restore_inventory()
                record['owned_source_inventory_callback_restored'] = True
            except BaseException as error:
                restoration_errors.append(type(error).__name__+': '+str(error))
            if restoration_errors:
                restored = False
                record['restoration_errors'] = restoration_errors
        finally:
            sys.argv = command
            record.update(seconds_this_wrapper=time.monotonic()-begin,
                start_record=ref(start_path),owned_loader_and_integral_hooks_restored=restored,
                entire_private_portable_loader_chain_restored_after_inner_scope=(
                    record['private_portable_modules_loaded'] == record['private_portable_modules_restored']),
                bound_sources_unchanged_at_return=sources == {str(p):sha(p) for p in source_files()})
            inner = out/'actual-dn-full-jacobian-qr-execution.json'
            record['original_full_QR_execution'] = ref(inner) if inner.is_file() else None
            terminal = (out/TERMINAL_NAME if out.is_dir() else
                        out.with_name(out.name+'-actual-dn-integral64-qr-failed.json'))
            with terminal.open('x') as stream:
                stream.write(json.dumps(record,indent=2,allow_nan=False)+'\n')
        if restoration_errors:
            raise RuntimeError('Owned integral/source hooks did not restore: '+'; '.join(restoration_errors))


if __name__ == '__main__':
    main()
