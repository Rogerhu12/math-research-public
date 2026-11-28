#!/usr/bin/env python3
"""Use the original full model with directly mapped full Jacobian storage.

Original V5 still installs the complete parameter Jacobian and writes the
entire nodal checkpoint before this gate. Original RHS, midpoint equations,
boundary rows, Newton/mesh decisions and all scientific gates are unchanged.
The same original radial batches write complete C-order partial tensors to
owned storage; the complete CSR is assembled directly in its own backing.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys
import time
from scipy.integrate import _bvp

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE),str(HERE.parent/'analytic')]
import prefix_resource_driver_v5 as base
import complete_streamed_jacobian_memory_budget as budget
import complete_factor_mmap as allocator
import exception_safe_radial_batches as lifecycle
import literal_design_nodal_restart as literal
import complete_streamed_csr_disk_policy_v2 as assembly

previous=base.previous
CURRENT_REGISTRY=None


def partials_released_before_factor(outdir):
    registry=CURRENT_REGISTRY
    if registry is None or registry.outdir!=Path(outdir).resolve():
        raise RuntimeError('The actual full-partial registry is not bound to this child')
    remaining=(list(registry.directory.glob('complete-partials-*'))
               if registry.directory.exists() else [])
    if registry.stores or remaining:
        raise MemoryError('Full original partials must actually be released before allocating factors')
    return dict(no_live_partial_pairs=True,no_owned_partial_backing_directories=True,
        actual_registry_statistics=dict(registry.statistics),
        mathematical_state_or_checkpoint_removed=False)


def main():
    global CURRENT_REGISTRY
    parser=argparse.ArgumentParser(add_help=False)
    parser.add_argument('--memory-baseline-mib',type=float,default=180.7109375)
    parser.add_argument('--memory-misc-mib',type=float,default=64.)
    parser.add_argument('--memory-external-margin-mib',type=float,default=512.)
    parser.add_argument('--storage-disk-margin-mib',type=float,default=128.)
    parser.add_argument('--literal-nodal-restart',type=Path)
    parser.add_argument('--assembly-block',type=int,default=16)
    options,rest=parser.parse_known_args()
    if (options.memory_external_margin_mib<512 or options.storage_disk_margin_mib<128
            or options.assembly_block<1):
        raise ValueError('Keep positive blocks, 512MiB external RAM, and the explicit dynamic disk reserve')
    if '--help' in rest or '-h' in rest:
        sys.argv=[str(Path(base.__file__)),*rest]
        return base.main()
    if CURRENT_REGISTRY is not None:
        raise RuntimeError('Only one original full-Jacobian registry may be active')
    if '--rhs-block' not in rest or int(rest[rest.index('--rhs-block')+1])!=8:
        raise ValueError('This actual checked storage entry retains the original explicit block eight')
    out=Path(rest[rest.index('--outdir')+1]).resolve()
    command=list(sys.argv)
    trace=out.with_name(out.name+'-prefactor-nodal-budget.jsonl')
    life_trace=out.with_name(out.name+'-flow-lifecycle.jsonl')
    assembly_trace=out.with_name(out.name+'-direct-csr.jsonl')
    for path in (trace,life_trace,assembly_trace):
        if path.exists():
            raise FileExistsError(path)
    hashes={str(Path(module.__file__).resolve()):hashlib.sha256(
        Path(module.__file__).read_bytes()).hexdigest() for module in
        (sys.modules[__name__],base,budget,allocator,lifecycle,literal,assembly)}
    started=time.monotonic()
    def event(path,kind,**fields):
        with path.open('a') as stream:
            stream.write(json.dumps(dict(event=kind,elapsed_seconds=time.monotonic()-started,
                **fields),allow_nan=False)+'\n')
    registry=assembly.CompletePartialRegistry(out,entry_sha256=hashes[str(Path(__file__).resolve())],
        external_disk_bytes=int(options.storage_disk_margin_mib*budget.MIB))
    CURRENT_REGISTRY=registry
    original_split=lifecycle.split_jac
    lifecycle.split_jac=registry.make_split_jac()
    event(life_trace,'original_complete_partial_storage_installed',
        actual_command=command,source_hashes=hashes,original_radial_batch=8,
        explicit_disk_policy=assembly.contract(),
        original_RHS_or_partial_column_formulas_changed=False)
    life_stats,restore_life=lifecycle.install(previous,
        lambda row:event(life_trace,'original_radial_lifecycle_event',lifecycle=row))
    assembly_records=[]
    def assembly_return(row):
        assembly_records.append(row)
        event(assembly_trace,'complete_CSR_assembly_return',**row)
    assembly_root_name=assembly.original_assembly.ROOT_NAME
    current_reserve={'bytes':int(options.storage_disk_margin_mib*budget.MIB)}
    installation,restore_assembly=assembly.install(
        storage_directory=out/assembly_root_name,radial_block=options.assembly_block,
        record=assembly_return,release_inputs=registry.release_inputs,
        disk_margin_bytes=int(options.storage_disk_margin_mib*budget.MIB))
    def dynamic_construct(n,m,k,i,j,h,dy,dym,dp,dpm,bca,bcb,bcp):
        return assembly.construct(n,m,k,i,j,h,dy,dym,dp,dpm,bca,bcb,bcp,
            storage_directory=out/assembly_root_name,radial_block=options.assembly_block,
            record=assembly_return,release_inputs=registry.release_inputs,
            disk_margin_bytes=current_reserve['bytes'])
    _bvp.construct_global_jac=dynamic_construct
    original_prepare=_bvp.prepare_sys
    count=0
    def prepare(n,m,k,fun,bc,fun_jac,bc_jac,x,h):
        col_fun,sys_jac=original_prepare(n,m,k,fun,bc,fun_jac,bc_jac,x,h)
        def guarded(y,p,ym,f,fm,bc0):
            nonlocal count
            count+=1
            checkpoint=json.loads((out/'latest-unaccepted-nodal-checkpoint.json').read_text())
            if ((checkpoint['nodes'],checkpoint['state_components'],checkpoint['parameters'])!=(m,n,k)
                    or checkpoint['accepted_bvp'] is not False):
                raise ValueError('A genuine full current nodal checkpoint must precede every J')
            partials_released_before_factor(out)
            old_backing=[]
            for name,prefix in ((assembly_root_name,'complete-jac-csr-'),
                                ('mapped-factor-storage','complete-qr-')):
                directory=out/name
                if directory.exists():
                    old_backing.extend(str(path) for path in directory.glob(prefix+'*'))
            if old_backing:
                raise MemoryError('The original previous factor/CSR must actually release before a new J')
            before=budget.memory()
            released=allocator.collect_and_trim()
            after=budget.memory()
            event(trace,'free_allocator_pages_before_original_full_J',ordinal=count,
                  before=before,after=after,allocator=released,live_arrays_changed=False)
            estimate=budget.budget(n,m,k,baseline_mib=after['current_process_rss_bytes']/budget.MIB,
                misc_mib=options.memory_misc_mib,external_mib=options.memory_external_margin_mib,
                jacobian_block=8,assembly_block=options.assembly_block,
                max_nodes=int(rest[rest.index('--max-nodes')+1]),
                minimum_disk_reserve_mib=options.storage_disk_margin_mib)
            reserve=estimate['remaining_disk_write_budget']['actual_dynamic_reserve_bytes']
            current_reserve['bytes']=registry.external_disk_bytes=reserve
            disk_needed=estimate['disk_backing']['total_backing_and_manifest_upper_bytes']+reserve
            waited=0
            while True:
                actual=budget.memory()
                disk=shutil.disk_usage(out)
                credit=min(actual['current_process_anonymous_RSS_bytes'],estimate['non_J_baseline_bytes'])
                need=estimate['process_peak_estimate_bytes']-credit+estimate['external_margin_bytes']
                ram_ok,disk_ok=actual['available_bytes']>=need,disk.free>=disk_needed
                row=dict(event='complete_nodal_direct_mapped_Jacobian_storage_gate',ordinal=count,
                    waited_seconds=waited,allowed=ram_ok and disk_ok,RAM_allowed=ram_ok,disk_allowed=disk_ok,
                    anonymous_RSS_credit_bytes=credit,estimated_additional_RAM_required_bytes=need,
                    complete_actual_phase_backing_plus_margin_bytes=disk_needed,
                    actual_dynamic_disk_reserve_bytes=reserve,
                    original_previous_CSR_and_factor_backing_gone=True,
                    current_memory=actual,current_disk=dict(free_bytes=disk.free,total_bytes=disk.total),
                    estimate=estimate,checkpoint=checkpoint,actual_command=command,source_hashes=hashes,
                    mapped_logical_bytes_credited_as_RSS=False,original_scientific_gates_changed=False)
                wait_path=out/'latest-complete-J-resource-observation.json'
                wait_tmp=wait_path.with_suffix('.json.tmp')
                wait_tmp.write_text(json.dumps(row,allow_nan=False)+'\n')
                wait_tmp.replace(wait_path)
                if waited==0 or row['allowed']:
                    event(trace,'actual_full_Jacobian_phase_budget_observation',gate=row,
                          intervening_wait_samples_only_replace_bounded_latest=True)
                if (estimate['process_peak_estimate_bytes']+estimate['external_margin_bytes']>actual['total_bytes']
                        or disk_needed>disk.total):
                    raise MemoryError('The complete current-mesh resource budget exceeds actual host capacity')
                if row['allowed']:
                    path=out/'latest-complete-prefactor-storage-budget.json'
                    temporary=path.with_suffix('.json.tmp')
                    temporary.write_text(json.dumps(row,allow_nan=False)+'\n')
                    temporary.replace(path)
                    assembly.owned_storage_root(out)
                    matrix=sys_jac(y,p,ym,f,fm,bc0)
                    observation=partials_released_before_factor(out)
                    event(trace,'actual_complete_partials_released_after_sys_jac',ordinal=count,
                          **observation)
                    return matrix
                time.sleep(15)
                waited+=15
        return col_fun,guarded
    restore_literal=None
    if options.literal_nodal_restart is not None:
        if Path(rest[rest.index('--raw-restart')+1]).resolve()!=options.literal_nodal_restart.resolve():
            raise ValueError('The complete original literal input must be the actual raw restart')
        restore_literal=literal.install(previous,options.literal_nodal_restart,out)
    _bvp.prepare_sys=prepare
    sys.argv=[str(Path(base.__file__)),*rest]
    try:
        return base.main()
    finally:
        _bvp.prepare_sys=original_prepare
        if restore_literal is not None:
            restore_literal()
        restore_assembly()
        restore_life()
        lifecycle.split_jac=original_split
        CURRENT_REGISTRY=None
        if out.is_dir():
            (out/'complete-Jacobian-storage-execution.json').write_text(json.dumps(dict(
                scope=__doc__,actual_command=command,source_hashes=hashes,
                original_radial_lifecycle=life_stats,full_partial_storage=registry.statistics,
                full_CSR_assembly=assembly_records,assembly_installation=installation,
                all_original_mathematical_gates_retained=True,
                full_current_nodal_fields_or_checkpoints_removed=False),indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
