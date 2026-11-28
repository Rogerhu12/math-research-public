#!/usr/bin/env python3
"""Original complete design with full partial/CSR storage and original mapped QR.

The existing original metric observer and accepted-Newton checkpoint driver
are retained. This independent entry selects the actual checked full-partial
and directly assembled CSR storage, adopts that same complete CSR into the
original QR, and maps every original factor. Original model/parameter columns,
domain tests, residuals, Newton/mesh decisions and acceptance gates remain.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys
import time
from types import SimpleNamespace

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE),str(HERE.parent),str(HERE.parent/'analytic')]
import prefix_block_qr_driver_v3 as original
import prefix_mapped_chord_checkpoint_driver as checkpoint
import prefix_complete_jacobian_budget_driver as storage_driver
import complete_streamed_jacobian_memory_budget as budget
import complete_streamed_csr_disk_policy_v2 as assembly
import complete_factor_mmap as allocator


def main():
    parser=argparse.ArgumentParser(add_help=False)
    parser.add_argument('--mmap-disk-margin-mib',type=float,default=128.)
    options,rest=parser.parse_known_args()
    if options.mmap_disk_margin_mib<128:
        raise ValueError('Keep the explicit dynamic disk reserve of at least 128MiB')
    if '--help' in rest or '-h' in rest:
        sys.argv=[str(Path(original.__file__)),*rest]
        return original.main()
    expected=HERE/'prefix_mapped_chord_metric_driver.py'
    selected=Path(rest[rest.index('--base-driver')+1]).resolve()
    if selected!=expected or checkpoint.previous is not storage_driver.previous:
        raise ValueError('The original metric/checkpoint/full-model loader identity differs')
    if '--storage-disk-margin-mib' in rest and float(
            rest[rest.index('--storage-disk-margin-mib')+1])!=options.mmap_disk_margin_mib:
        raise ValueError('Every phase must budget the same declared external disk margin')
    out=Path(rest[rest.index('--outdir')+1]).resolve()
    directory=out/'mapped-factor-storage'
    if directory.exists():
        raise FileExistsError(directory)
    command=list(sys.argv)
    trace=out.with_name(out.name+'-csr-prefactor-mapped.jsonl')
    if trace.exists():
        raise FileExistsError(trace)
    hashes={str(Path(module.__file__).resolve()):hashlib.sha256(
        Path(module.__file__).read_bytes()).hexdigest() for module in
        (sys.modules[__name__],original,checkpoint,storage_driver,budget,assembly,allocator)}
    owner=dict(kind='owned_complete_CSR_before_QR_and_factor_scratch_storage',
        actual_child_outdir=str(out),process_id_for_observation_only=__import__('os').getpid(),
        entry_sha256=hashes[str(Path(__file__).resolve())],
        helper_sha256=hashes[str(Path(assembly.__file__).resolve())],
        temporary_reproducible_execution_storage=True,accepted_field=False,
        actual_complete_CSR_storage_root=str(out/assembly.original_assembly.ROOT_NAME),
        this_directory_contains_all_factor_backing_only=True,
        second_complete_CSR_copy_created=False)
    started=time.monotonic()
    def event(kind,**fields):
        with trace.open('a') as stream:
            stream.write(json.dumps(dict(event=kind,elapsed=time.monotonic()-started,
                process_id_for_observation_only=__import__('os').getpid(),**fields),allow_nan=False)+'\n')
    event('complete_original_Jacobian_storage_and_adopted_QR_requested',
        actual_command=command,source_hashes=hashes,
        every_original_state_parameter_node_and_boundary_retained=True,
        original_metric_observer_and_Newton_checkpoints_retained=True,
        explicit_disk_engineering_policy=assembly.contract(),
        original_nonlinear_or_acceptance_changed=False)
    previous_factor,previous_wrap,previous_budget=original.BlockQR,original.wrap_factor,checkpoint.base
    ordinal=0
    def release(phase):
        before=budget.memory()
        result=allocator.collect_and_trim()
        event('actual_unused_allocator_release',phase=phase,before=before,
              after=budget.memory(),allocator=result,live_arrays_cleared=False)
    class ReleasedAdoptedFactor(assembly.AdoptedBeforeQRMappedBlockQR):
        def solve(self,rhs):
            release('before_original_complete_solve')
            try:
                return super().solve(rhs)
            finally:
                release('after_original_complete_solve')
    def factor(matrix,n,m,k):
        nonlocal ordinal
        ordinal+=1
        this_ordinal=ordinal
        partial_observation=storage_driver.partials_released_before_factor(out)
        if ordinal==1:
            directory.mkdir(exist_ok=False)
            (directory/'owner.json').write_text(json.dumps(owner,indent=2)+'\n')
        actual_budget=json.loads((out/'latest-complete-prefactor-storage-budget.json').read_text())
        estimate=actual_budget['estimate']
        if (actual_budget.get('allowed') is not True
                or (estimate['n'],estimate['nodes'],estimate['parameters'])!=(n,m,k)):
            raise MemoryError('The actual current full-Jacobian resource gate is not established')
        bound=assembly.adopted_factor_additional_backing_upper_bound(n,m,k)
        reserve=actual_budget['actual_dynamic_disk_reserve_bytes']
        if reserve<int(options.mmap_disk_margin_mib*budget.MIB):
            raise MemoryError('The current declared dynamic output reserve is missing')
        disk=shutil.disk_usage(directory)
        needed=bound['total_backing_and_manifest_upper_bytes']+reserve
        event('complete_adopted_CSR_factor_constructor_start',ordinal=ordinal,
            actual_partial_release=partial_observation,current_memory=budget.memory(),
            current_disk_available_bytes=disk.free,additional_factor_disk_required_bytes=needed,
            additional_factor_backing_bound=bound,existing_CSR_not_copied=True)
        if disk.free<needed:
            raise MemoryError('Actual scratch cannot hold every original factor and margin after CSR adoption')
        def recursive_guard(observed_storage):
            retained=(estimate['non_J_baseline_bytes']+
                observed_storage['actual_retained_initial_edge_array_bytes']+
                observed_storage['actual_retained_endpoint_bytes'])
            waited=0
            while True:
                actual=budget.memory()
                credit=min(actual['current_process_anonymous_RSS_bytes'],retained)
                need=estimate['process_peak_estimate_bytes']-credit+estimate['external_margin_bytes']
                allowed=actual['available_bytes']>=need
                gate=dict(ordinal=this_ordinal,
                    waited_seconds=waited,allowed=allowed,current_memory=actual,
                    actual_storage_observation=observed_storage,
                    observed_anonymous_RSS_credit_bytes=credit,
                    remaining_complete_phase_RAM_required_bytes=need,
                    logical_mapped_bytes_credited_as_RSS=False)
                wait_path=out/'latest-before-QR-resource-observation.json'
                wait_tmp=wait_path.with_suffix('.json.tmp')
                wait_tmp.write_text(json.dumps(gate,allow_nan=False)+'\n')
                wait_tmp.replace(wait_path)
                if waited==0 or allowed:
                    event('actual_adopted_CSR_released_before_recursive_QR_gate',**gate,
                        intervening_wait_samples_only_replace_bounded_latest=True)
                if allowed:
                    return
                time.sleep(15)
                waited+=15
        result=ReleasedAdoptedFactor(matrix,n,m,k,storage_directory=directory,
            disk_margin_bytes=reserve,
            before_factorization=recursive_guard)
        if result._complete_csr_store.stats.get('last_solve_page_release',{}).get(
                'clean_mapped_pages_advised_DONTNEED') is not True:
            raise MemoryError('The full adopted CSR release after original QR did not return')
        event('complete_adopted_CSR_and_QR_mapped_return',ordinal=ordinal,
            original_QR_stats=dict(result.stats),CSR_storage=dict(result._complete_csr_store.stats),
            factor_component_storage=dict(result._complete_store.stats),
            composite_complete_CSR_is_mapped=True,second_CSR_copy_created=False,
            frozen_factor_only_component_CSR_location_field_not_applicable=True)
        return result
    def wrap(result,qr_event,identifier):
        wrapped=previous_wrap(result,qr_event,identifier)
        def solve(rhs):
            try:
                answer=wrapped.solve(rhs)
                for store in (result._complete_csr_store,result._complete_store):
                    if store.stats.get('last_solve_page_release',{}).get(
                            'clean_mapped_pages_advised_DONTNEED') is not True:
                        raise MemoryError('Both complete stores must release pages before original nonlinear work')
                return answer
            finally:
                event('complete_mapped_solve_return_or_exception',ordinal=identifier,
                    original_QR_stats=dict(result.stats),CSR_storage=dict(result._complete_csr_store.stats),
                    factor_component_storage=dict(result._complete_store.stats),
                    full_original_residual_and_refinement_checks_retained=True)
        return SimpleNamespace(solve=solve)
    checkpoint.base=storage_driver
    original.BlockQR,original.wrap_factor=factor,wrap
    sys.argv=[str(Path(original.__file__)),*rest]
    try:
        return original.main()
    finally:
        original.BlockQR,original.wrap_factor=previous_factor,previous_wrap
        checkpoint.base=previous_budget
        event('complete_direct_Jacobian_storage_entry_return_or_exception',
            complete_factors_requested=ordinal,owned_hooks_restored=True,
            original_nonlinear_or_acceptance_changed=False)


if __name__=='__main__':
    main()
