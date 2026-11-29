#!/usr/bin/env python3
"""Explicit full-partial/direct-CSR storage for the original fixed-g solver.

Derive the existing fixed-support resource solve by declared storage-only
changes. Its original model calls, full boundary rows, Newton refresh,
line search, mesh rules, full residual diagnostic, and solve_bvp arguments
are retained. No current numerical entry selects this module implicitly.
The original fixed-Flow and external RAM allowances remain 512 MiB each;
the minimum prefix disk reserve remains 512 MiB and grows with the mesh.
Native request writing has a separate required resource contract.
"""
import argparse
import copy
import gc
import hashlib
import inspect
import json
from pathlib import Path
import sys

from scipy.integrate import _bvp

HERE = Path(__file__).resolve().parent
DESIGN = HERE.parent/'design'
sys.path[:0] = [str(HERE), str(DESIGN)]
import qr_fixed_support_actual_prefactor_resources as previous
import fixed_support_complete_jacobian_memory_budget as full_budget
import complete_streamed_csr_disk_policy_v2 as assembly
import complete_factor_mmap as allocator
import material_support_dead_array_release as dead_arrays
import material_core_integral_row_batches as integral_rows
from mapped_complete_storage_cleanup import cleanup_joined_child as cleanup_factor

EXPECTED_PREVIOUS = '0bc28e69fc0b24652d82a15f30955d3e3e0ac4e7f767514de18e766a618d3c94'
EXPECTED_ASSEMBLY = 'ef3c5344c1ccaebd22e895d7d5ecc2b1303831974648ce0166e019ba90e56576'
EXPECTED_DESIGN_BUDGET = '650469736ff577aa6aecf89519b1148a0d29f32c9a33450c8173c34ab5f9438a'
EXPECTED_FIXED_BUDGET = '6704876722de9619da5fee87eddf90dd15afc10895209cec8f3d273344dd79d7'
EXPECTED_DEAD_ARRAYS = 'c56e365b163e2e8fe8c0f2ae9aacbee1b9f187cd17796fab1fd42f110458cd3f'
EXPECTED_INTEGRAL_ROWS = 'eef095afe2bf520158455c05806c123d633c64cebdc057634182934f8c38c5d8'
PROFILE = 'original-fixed-support-complete-partials-direct-CSR-postconstructor-QR-v1'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def sources():
    pins = ((Path(previous.__file__),EXPECTED_PREVIOUS),
        (Path(assembly.__file__),EXPECTED_ASSEMBLY),
        (Path(full_budget.complete.__file__),EXPECTED_DESIGN_BUDGET),
        (Path(full_budget.fixed.__file__),EXPECTED_FIXED_BUDGET),
        (Path(dead_arrays.__file__),EXPECTED_DEAD_ARRAYS),
        (Path(integral_rows.__file__),EXPECTED_INTEGRAL_ROWS))
    for path,digest in pins:
        if sha(path) != digest:
            raise ValueError('The explicit original full fixed-resource dependency changed: '+str(path))
    paths = {Path(name).resolve() for name in previous.sources()}
    paths.update(Path(name).resolve() for name in assembly.EXPECTED)
    paths.update(path.resolve() for path,_ in pins)
    paths.update((Path(__file__).resolve(),Path(full_budget.__file__).resolve(),
        DESIGN/'complete_streamed_jacobian_memory_budget.py',
        DESIGN/'complete_mapped_jacobian_partials.py',
        DESIGN/'mapped_complete_storage_cleanup.py'))
    return {str(path):sha(path) for path in sorted(paths)}


def install_model_lifetime(model, record):
    """Bound independent integrals and release dead locals before the core."""
    sources()
    original_loader = model.module
    loaders, restorers, installed = [], [], set()
    receipt = dict(source_sha256=sha(__file__),adapter_sha256=sha(dead_arrays.__file__),
        integral_adapter_sha256=sha(integral_rows.__file__),integral_installations=[],
        installations=[],source_hashes={},owned_hooks_restored=False,
        installed_before_original_model_prepare=True,
        added_model_or_quadrature_evaluations=0,
        original_model_arithmetic_and_source_files_changed=False)
    record['complete_fixed_model_lifetime'] = receipt

    def load(name, path):
        value = original_loader(name, path)
        if Path(path).name != 'actual_m3_metric_model.py':
            return value
        old_inner = value._module
        receipt['source_hashes'][str(Path(value.__file__).resolve())] = sha(value.__file__)

        def inner(source_name, source_path):
            actual = old_inner(source_name, source_path)
            if source_name == '_metric_actual_core':
                material = sys.modules[actual.MaterialFlattenedSupportCore.__module__]
                if id(material) in installed:
                    raise RuntimeError('The original fixed model loaded its material provider twice')
                integral_installation, restore_integrals = integral_rows.install(
                    material,position_rows=64,weighted_rows=64)
                restorers.append(restore_integrals)
                receipt['integral_installations'].append(integral_installation)
                installation, restore = dead_arrays.install(material)
                installed.add(id(material))
                restorers.append(restore)
                receipt['installations'].append(installation)
                for item in (actual, material):
                    receipt['source_hashes'][str(Path(item.__file__).resolve())] = sha(item.__file__)
            return actual

        value._module = inner
        loaders.append((value,old_inner,inner))
        return value

    model.module = load

    def restore():
        if model.module is not load or any(value._module is not current
                for value,old,current in loaders):
            raise RuntimeError('An owned original fixed model-loader hook changed')
        model.module = original_loader
        for value,old,current in reversed(loaders):
            value._module = old
        for action in reversed(restorers):
            action()
        receipt['owned_hooks_restored'] = True

    return restore


def _reserve(estimate):
    amount = estimate['remaining_disk_write_budget']['actual_dynamic_reserve_bytes']
    if amount < 512*full_budget.MIB:
        raise ValueError('The original fixed prefix disk reserve was reduced')
    return amount


def _new_registry(outdir, record):
    entry = str(HERE/'qr_fixed_support_actual_step.py')
    if record['source_hashes'].get(entry) != sha(entry):
        raise ValueError('The actual complete fixed solver entry is not source-bound')
    return assembly.CompletePartialRegistry(outdir,
        entry_sha256=record['source_hashes'][entry],
        external_disk_bytes=512*full_budget.MIB), []


def _partials_gone(registry):
    gc.collect()
    remaining = (list(registry.directory.glob('complete-partials-*'))
        if registry.directory.exists() else [])
    if registry.stores or remaining:
        raise MemoryError('Every original full partial and its backing must release before factor allocation')
    return dict(no_live_partial_pairs=True,no_owned_partial_backing_directories=True,
        actual_registry_statistics=dict(registry.statistics))


def _old_storage_gone(registry, storage):
    _partials_gone(registry)
    for directory,prefix in ((Path(storage),'complete-qr-'),
            (registry.outdir/assembly.original_assembly.ROOT_NAME,'complete-jac-csr-')):
        if directory.exists() and list(directory.glob(prefix+'*')):
            raise MemoryError('The original previous complete CSR/factor is still retained before a fresh J')


def _observe_gate(outdir, event, *, resource):
    """Retain each current observation without an unbounded wait history."""
    path = Path(outdir)/'latest-fixed-complete-J-resource-observation.json'
    temporary = path.with_suffix('.json.tmp')
    temporary.write_text(json.dumps(resource,allow_nan=False)+'\n')
    temporary.replace(path)
    if resource['waited_seconds'] == 0 or resource['allowed']:
        event('complete_fixed_actual_resource_gate',resource=resource,
            intervening_waits_only_replace_bounded_latest=True)


def _install_full_storage(registry, outdir, event, records):
    root = Path(outdir)/assembly.original_assembly.ROOT_NAME

    def returned(row):
        records.append(row)
        # Preserve the producer's kind field inside its full original row.
        event('complete_original_CSR_assembled',assembly=row)

    installation,restore = assembly.install(storage_directory=root,radial_block=16,
        record=returned,release_inputs=registry.release_inputs,
        disk_margin_bytes=registry.external_disk_bytes)

    def dynamic(n,m,k,i,j,h,dy,dym,dp,dpm,bca,bcb,bcp):
        assembly.owned_storage_root(outdir)
        return assembly.construct(n,m,k,i,j,h,dy,dym,dp,dpm,bca,bcb,bcp,
            storage_directory=root,radial_block=16,record=returned,
            release_inputs=registry.release_inputs,
            disk_margin_bytes=registry.external_disk_bytes)

    _bvp.construct_global_jac = dynamic
    return installation,restore


class ReleasedAdoptedFactor(assembly.AdoptedBeforeQRMappedBlockQR):
    def solve(self, rhs):
        allocator.collect_and_trim()
        try:
            return super().solve(rhs)
        finally:
            allocator.collect_and_trim()


def derive_solve():
    """Declare and reverse every change to the existing complete solve body."""
    hashes = sources()
    before = inspect.getsource(previous.solve)
    changes = [
        ("    state = dict(factor=None, budget=None, ordinal=0, csr_bytes=0, mapped_bytes=0)\n",
         "    state = dict(factor=None, budget=None, ordinal=0, csr_bytes=0, mapped_bytes=0)\n"
         "    registry, assembly_records = _new_registry(outdir, record)\n"),
        ("            gc.collect()\n            actual = memory_budget.memory()\n",
         "            _old_storage_gone(registry, storage)\n"
         "            allocator.collect_and_trim()\n"
         "            actual = memory_budget.memory()\n"),
        ("                misc_mib=64,external_mib=512,grouped_reserve_mib=512)\n",
         "                misc_mib=64,external_mib=512,grouped_reserve_mib=512,\n"
         "                max_nodes=gates['max_nodes'],minimum_disk_reserve_mib=512)\n"),
        ("        estimate = state['budget']\n",
         "        estimate = state['budget']\n"
         "        if estimate is not None:\n"
         "            registry.external_disk_bytes = _reserve(estimate)\n"),
        ("                +512*memory_budget.MIB) if mesh is not None else 0\n",
         "                +_reserve(estimate)) if mesh is not None else 0\n"),
        ("            event('complete_fixed_actual_resource_gate',resource=dict(phase=phase,\n",
         "            _observe_gate(outdir,event,resource=dict(phase=phase,\n"),
        ("    def factor(matrix):\n        n,k = obj.n,obj.M\n",
         "    def factor(matrix):\n"
         "        partial_observation = _partials_gone(registry)\n"
         "        event('actual_fixed_full_partials_released_before_QR',release=partial_observation)\n"
         "        n,k = obj.n,obj.M\n"),
        ("                helper_sha256=sources()[str(DESIGN/'complete_csr_prefactor_mmap.py')],\n",
         "                helper_sha256=sha(assembly.__file__),\n"
         "                actual_complete_CSR_storage_root=str(outdir/assembly.original_assembly.ROOT_NAME),\n"
         "                this_directory_contains_all_factor_backing_only=True,\n"
         "                second_complete_CSR_copy_created=False,\n"),
        ("        if shutil.disk_usage(storage).free < bound['total_backing_and_manifest_upper_bytes']+512*memory_budget.MIB:\n",
         "        if shutil.disk_usage(storage).free < bound['total_backing_and_manifest_upper_bytes']+_reserve(state['budget']):\n"),
        ("        result = BeforeQRMappedBlockQR(matrix,n,m,k,storage_directory=storage,\n",
         "        result = BeforeQRMappedBlockQR(matrix,n,m,k,storage_directory=storage,\n"
         "            disk_margin_bytes=_reserve(state['budget']),\n"),
        ("    jac = batches.split_jac(obj.fun_jac,8,stats,lambda value:event('original_radial_collection',collection=value))\n",
         "    jac = registry.make_split_jac()(obj.fun_jac,8,stats,lambda value:event('original_radial_collection',collection=value))\n"),
        ("    original_assembly,restore = direct.install(radial_block=16,\n"
         "        record=lambda fields:event('complete_original_CSR_assembled',assembly=fields))\n",
         "    original_assembly,restore = _install_full_storage(registry,outdir,event,assembly_records)\n"),
        ("        storage='complete_CSR_before_QR_and_all_factors_after_QR', gates_relaxed=False,\n",
         "        storage='complete_partials_direct_CSR_same_CSR_adoption_all_factors_after_QR', gates_relaxed=False,\n"
         "        resource_profile=PROFILE,\n"
         "        complete_original_partial_tensors_and_every_CSR_entry_retained=True,\n"
         "        second_complete_CSR_copy_created=False,\n"
         "        native_request_history_covered_by_prefix_reserve=False,\n"),
        ("        record['resource_execution']['collection_statistics'] = dict(stats)\n",
         "        record['resource_execution']['collection_statistics'] = dict(stats)\n"
         "        record['resource_execution']['full_partial_storage'] = dict(registry.statistics)\n"
         "        record['resource_execution']['full_CSR_assembly'] = assembly_records\n"
         "        record['resource_execution']['actual_outer'] = record['current_outer']\n"
         "        record.setdefault('complete_Jacobian_resource_executions', []).append(\n"
         "            copy.deepcopy(record['resource_execution']))\n"),
    ]
    after = before
    for old,new in changes:
        if after.count(old) != 1:
            raise ValueError('An original fixed-resource storage anchor changed: '+old)
        after = after.replace(old,new)
    recovered = after
    for old,new in reversed(changes):
        if recovered.count(new) != 1:
            raise ValueError('An explicit fixed-resource change is ambiguous')
        recovered = recovered.replace(new,old)
    if recovered != before:
        raise ValueError('An undeclared original fixed numerical change was introduced')
    namespace = dict(previous.__dict__)
    namespace.update(__file__=__file__,memory_budget=full_budget,BeforeQRMappedBlockQR=ReleasedAdoptedFactor,
        full_backing_upper_bound=assembly.adopted_factor_additional_backing_upper_bound,
        sources=sources,assembly=assembly,sha=sha,allocator=allocator,copy=copy,PROFILE=PROFILE,
        _new_registry=_new_registry,_reserve=_reserve,_partials_gone=_partials_gone,
        _old_storage_gone=_old_storage_gone,_observe_gate=_observe_gate,
        _install_full_storage=_install_full_storage)
    exec(compile(after,str(Path(__file__).resolve())+'::complete_fixed_resource_solve','exec'),namespace)
    contract = dict(resource_profile=PROFILE,source_hashes=hashes,
        original_function_sha256=hashlib.sha256(before.encode()).hexdigest(),
        executed_function_sha256=hashlib.sha256(after.encode()).hexdigest(),
        declared_changes=[dict(before=a,after=b) for a,b in changes],
        reversing_declared_changes_restores_original_function=True,
        original_rhs_bc_fun_jac_bc_jac_solve_bvp_arguments_and_gates_retained=True,
        original_full_matrix_residual_diagnostic_retained=True,
        original_fixed_Flow_RAM_reserve_bytes=512*full_budget.MIB,
        original_external_RAM_margin_bytes=512*full_budget.MIB,
        minimum_fixed_prefix_disk_reserve_bytes=512*full_budget.MIB,
        no_current_numerical_entry_implicitly_selects_this_module=True,
        core_array_lifetime_must_be_installed_before_original_model_prepare=True)
    return namespace['solve'],contract


def solve(obj,x,y,p,*,outdir,record,event,gates,verbose=2):
    """Call the derived original solve and restore hooks on every exit path."""
    import f6curve_domain_newton as domain
    function,contract = derive_solve()
    saved = (domain.splu,domain.solve_newton,_bvp.prepare_sys,
             _bvp.compute_jac_indices,_bvp.construct_global_jac)
    record.setdefault('complete_Jacobian_resource_contracts',[]).append(
        dict(actual_outer=record['current_outer'],**contract))
    try:
        return function(obj,x,y,p,outdir=outdir,record=record,event=event,gates=gates,verbose=verbose)
    finally:
        (domain.splu,domain.solve_newton,_bvp.prepare_sys,
         _bvp.compute_jac_indices,_bvp.construct_global_jac) = saved
        domain.install()


def verify_record(record):
    """Read actual source/storage provenance without evaluating a new field."""
    _, expected = derive_solve()
    contracts = record['complete_Jacobian_resource_contracts']
    executions = record['complete_Jacobian_resource_executions']
    if not contracts or len(contracts) != len(executions):
        raise ValueError('Every original outer solve needs its complete resource record')
    for outer,(contract,execution) in enumerate(zip(contracts,executions)):
        if (contract != dict(actual_outer=outer,**expected)
                or execution['actual_outer'] != outer
                or execution['resource_profile'] != PROFILE
                or execution['source_hashes'] != expected['source_hashes']
                or execution['complete_original_partial_tensors_and_every_CSR_entry_retained'] is not True
                or execution['second_complete_CSR_copy_created'] is not False
                or execution['native_request_history_covered_by_prefix_reserve'] is not False):
            raise ValueError('The original complete fixed resource source or outer order changed')
        statistics = execution['full_partial_storage']
        rows = execution['full_CSR_assembly']
        if (statistics['original_complete_arrays_released']
                != 2*statistics['full_tensor_pairs']
                or statistics['original_batch_calls_or_numerical_arithmetic_changed'] is not False):
            raise ValueError('The actual complete partial tensors were not fully released')
        if not rows and (statistics['full_tensor_pairs'] != 0
                or execution['collection_statistics']['jacobian_calls'] != 0):
            raise ValueError('An actual original Jacobian call has no complete assembly receipt')
        for row in rows:
            if (row['assembly_complete'] is not True
                    or row['complete_intervals_written'] != row['dimensions']['nodes']-1
                    or row['original_full_width_endpoint_rows_written'] is not True
                    or row['complete_original_middle_parameter_update_retained'] is not True
                    or row['second_complete_CSR_copy_created'] is not False):
                raise ValueError('An actual complete CSR assembly record is incomplete')
    if record['resource_execution'] != executions[-1]:
        raise ValueError('The last actual resource record differs from its outer history')
    lifetime = record['complete_fixed_model_lifetime']
    if (lifetime['source_sha256'] != sha(__file__)
            or lifetime['adapter_sha256'] != sha(dead_arrays.__file__)
            or lifetime['integral_adapter_sha256'] != sha(integral_rows.__file__)
            or len(lifetime['integral_installations']) != 1
            or len(lifetime['installations']) != 1
            or lifetime['owned_hooks_restored'] is not True
            or lifetime['installed_before_original_model_prepare'] is not True
            or lifetime['added_model_or_quadrature_evaluations'] != 0
            or lifetime['original_model_arithmetic_and_source_files_changed'] is not False):
        raise ValueError('The actual preconstruction full-core lifetime source is missing')
    installation = lifetime['installations'][0]
    if (installation['original_provider_module_sha256'] != dead_arrays.EXPECTED_PROVIDER_MODULE_SHA
            or installation['deleting_only_two_local_last_use_references'] is not True
            or installation['original_arithmetic_text_recovered_exactly'] is not True
            or installation['installed_before_new_core_construction'] is not True):
        raise ValueError('The declared core adapter changed its original arithmetic')
    integral = lifetime['integral_installations'][0]
    if (integral['kind'] != 'complete_original_material_integrals_independent_row_batches'
            or integral['adapter_sha256'] != EXPECTED_INTEGRAL_ROWS
            or integral['material_source_sha256'] != integral_rows.MATERIAL_SHA256
            or integral['original_support_source_sha256'] != integral_rows.SUPPORT_SHA256
            or integral['row_limits'] != dict(position=64,weighted=64)
            or any(integral[key] is not False for key in (
                'quadrature_nodes_and_weights_changed','original_parameter_columns_removed',
                'constructor_cumulative_sum_or_center_changed','evaluate_or_complete_parameter_cache_changed',
                'mean_height_or_profile_changed'))
            or set(integral['statistics']) != {'position','weighted'}
            or any(not 0 <= row['max_original_rows'] <= 64
                   for row in integral['statistics'].values())):
        raise ValueError('The actual complete integral rows lost their original nodes or columns')
    for name,digest in lifetime['source_hashes'].items():
        if sha(name) != digest:
            raise ValueError('An actual core-loader source changed: '+name)
    return dict(resource_profile=PROFILE,actual_outer_solves=len(executions),
        source_only_readback=True,new_numerical_field_evaluated=False)


def cleanup_joined_child(outdir,returncode,*,child_return_observed,entry_sha256):
    """Only the actual original owner may call this after its complete join."""
    return dict(
        factor=cleanup_factor(outdir,returncode,child_return_observed=child_return_observed,
                              entry_sha256=entry_sha256),
        partials=assembly.cleanup_partial_joined_child(outdir,returncode,
            child_return_observed=child_return_observed,entry_sha256=entry_sha256),
        CSR=assembly.cleanup_joined_child(outdir,returncode,
            child_return_observed=child_return_observed,entry_sha256=sha(assembly.__file__)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe',action='store_true')
    args = parser.parse_args()
    if not args.describe:
        parser.error('Use --describe, or explicitly select this complete fixed-resource API.')
    _,contract = derive_solve()
    print(json.dumps(dict(contract=contract,prepared_only=True,
        actual_field_loaded=False,Jacobian_or_QR_or_BVP_executed=False),indent=2))


if __name__ == '__main__':
    main()
