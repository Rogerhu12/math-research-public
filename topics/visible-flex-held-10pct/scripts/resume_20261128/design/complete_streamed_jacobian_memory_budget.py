"""Phase accounting for full mapped partials, direct CSR, and original full QR.

Every original row, column, partial tensor and stored entry remains. This
changes storage-phase accounting only. Both complete CSR and all factors are
still counted as warm for the original solve and diagnostics. Logical mapped
bytes are never an observed RSS credit. The partial/factor disk phases may be
separated only after the actual caller proves that all partial arrays and
their owned files have been released. This is not a memory guarantee.
"""
from pathlib import Path
import mmap
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'analytic'))
import complete_prefactor_memory_budget as previous
import complete_streamed_csr_disk_policy_v2 as assembly

MIB=previous.MIB
PAGE=mmap.PAGESIZE
memory=previous.memory


def rounded(value):
    return ((int(value)+PAGE-1)//PAGE)*PAGE


def pair_touched_pages(n,m,k,radial_count):
    """Upper bound for one contiguous last-axis slice, including page edges."""
    rows=n*(n+k)
    count=min(m,radial_count)
    # Each individual C-order row slice can straddle one extra page. Summing
    # row bounds can double-count shared pages, deliberately conservatively.
    per_row=((8*count+PAGE-1)//PAGE+1)*PAGE
    full_pair=rounded(8*n*n*m)+rounded(8*n*k*m)
    return min(full_pair,rows*per_row)


def remaining_disk_writes(n,m,k,*,max_nodes=6000,minimum_reserve_mib=128.):
    """Pay a whole remaining original Newton mesh and its next checkpoint.

    The real source permits eight full factors and 24 accepted iterations per
    mesh. Before every new J the observed free disk is checked again; old
    checkpoints stay on disk and already reduce that fresh observed value.
    Original SciPy inserts at most two points per interval. Original final
    raw cubic and physical quintic outputs are both retained. The logarithmic
    source records are counted separately from allocated backing manifests.
    """
    if minimum_reserve_mib<128 or max_nodes<m:
        raise ValueError('Keep the explicit minimum disk reserve and actual mesh limit')
    def checkpoint(nodes):
        # x, full y, all p, pscale; generous total ZIP/NPY/header allowance.
        return 8*((n+1)*nodes+2*k-1)+64*1024
    def compressed_upper(payload):
        # DEFLATE's possible expansion is below this 2% plus 64KiB bound.
        return (int(payload)*102+99)//100+64*1024
    next_nodes=min(max_nodes,3*m-2)
    raw=compressed_upper(8*(n*(5*m-4)+3*m+2*k-2))
    physical=compressed_upper(8*(6*n*(m-1)+m+k))
    scientific=32*checkpoint(m)+checkpoint(next_nodes)+raw+physical
    logs=48*MIB
    external=32*MIB
    required=scientific+logs+external
    reserve=max(int(minimum_reserve_mib*MIB),((required+MIB-1)//MIB)*MIB)
    return dict(kind='dynamic_original_mesh_output_and_bounded_observer_reserve',
        engineering_reserve_changed_from_512MiB=True,
        minimum_reserve_bytes=int(minimum_reserve_mib*MIB),
        actual_dynamic_reserve_bytes=reserve,
        current_mesh_snapshot_upper_bytes=checkpoint(m),
        maximum_current_mesh_full_J_checkpoints=8,
        maximum_current_mesh_accepted_Newton_checkpoints=24,
        next_mesh_checkpoint_nodes_upper=next_nodes,
        next_mesh_checkpoint_upper_bytes=checkpoint(next_nodes),
        final_raw_cubic_output_upper_bytes=raw,
        final_physical_quintic_output_upper_bytes=physical,
        all_new_scientific_writes_before_next_gate_upper_bytes=scientific,
        maximum_complete_solve_calls_per_original_mesh=512,
        complete_solve_event_group_budget_bytes=32*1024,
        all_phase_log_and_bounded_owner_allowance_bytes=logs,
        external_unallocated_write_allowance_bytes=external,
        total_unallocated_writes_and_allowance_bytes=required,
        bounded_resource_wait_and_observer_journals_required=True,
        every_new_J_rechecks_actual_disk_and_recomputes_mesh_reserve=True,
        previous_fields_or_checkpoints_deleted=False,
        shared_external_disk_availability_guaranteed=False,
        mathematical_or_RAM_margin_changed=False)


def budget(n,m,k,*,jacobian_block=8,assembly_block=16,max_nodes=6000,
           minimum_disk_reserve_mib=128.,**options):
    if jacobian_block<1 or assembly_block<1:
        raise ValueError('Keep positive original evaluation and assembly blocks')
    effective_assembly_block=assembly_block if n>50 else m-1
    result=previous.budget(n,m,k,assembly_block=effective_assembly_block,**options)
    legacy_phases=dict(result['phase_variable_bytes'])
    boundary=8*(n+k)*(2*n+k)
    actual_batch_result=8*n*(n+k)*min(m,jacobian_block)
    partial_phase=(max(pair_touched_pages(n,m,k,jacobian_block),
                       pair_touched_pages(n,m-1,k,jacobian_block))+
                   actual_batch_result+boundary)
    input_pages=(pair_touched_pages(n,m,k,effective_assembly_block+1)+
                 pair_touched_pages(n,m-1,k,effective_assembly_block))
    rows=min(m-1,effective_assembly_block)*n
    output_pages=rounded((8+result['index_bytes'])*rows*(2*n+k))+4*PAGE
    assembly_phase=input_pages+output_pages+result['assembly_temporary_bound_bytes']
    phases=result['phase_variable_bytes']
    phases['full_partial_arrays']=partial_phase
    phases['direct_CSR_assembly']=assembly_phase
    phases['streamed_CSR_final_hash_and_identity']=24*MIB
    # Retain all previous complete QR, zero-compaction, full warm solve,
    # refinement and nonlinear-evaluation phase bounds without reduction.
    csr=assembly.storage_bound(n,m,k)
    factor=assembly.adopted_factor_additional_backing_upper_bound(n,m,k)
    partial_files=sum(rounded(8*n*width*nodes)
                      for nodes in (m,m-1) for width in (n,k))
    small_partial_metadata=1*MIB
    assembly_disk=(partial_files+csr['preallocated_CSR_file_bytes']+
                   csr['manifest_and_external_journal_allowance_bytes']+small_partial_metadata)
    factor_disk=(csr['preallocated_CSR_file_bytes']+
                 csr['manifest_and_external_journal_allowance_bytes']+
                 factor['total_backing_and_manifest_upper_bytes']+small_partial_metadata)
    disk=dict(kind='complete_partial_then_shared_CSR_and_complete_factor_storage',
        full_partial_files_with_page_padding_bytes=partial_files,
        full_CSR_bound=csr,additional_factor_bound=factor,
        partial_owner_and_journal_allowance_bytes=small_partial_metadata,
        full_partial_and_CSR_phase_bytes=assembly_disk,
        full_CSR_and_factor_phase_bytes=factor_disk,
        total_backing_and_manifest_upper_bytes=max(assembly_disk,factor_disk),
        simultaneous_all_three_without_verified_release_bytes=(
            partial_files+factor_disk),
        partial_disk_credit_requires_actual_no_references_and_owned_files_gone=True,
        original_external_disk_margin_not_included_here=True,
        second_full_CSR_copy_created=False)
    result['process_peak_estimate_bytes']=(max(phases.values())+
        result['non_J_baseline_bytes']+result['miscellaneous_allowance_bytes'])
    result['required_at_new_process_mib']=(result['process_peak_estimate_bytes']+
        result['external_margin_bytes'])/MIB
    result.update(storage_scope='complete_original_partial_tensors_and_CSR_directly_mapped_then_all_original_QR_factors',
        previous_complete_phase_bounds=legacy_phases,
        original_CSR_assembly_peak_unchanged=False,
        complete_original_partial_tensors_anonymous=False,
        original_Jacobian_radial_block=jacobian_block,
        original_assembly_radial_block=effective_assembly_block,
        bounded_active_partial_pages_bytes=partial_phase,
        bounded_active_assembly_input_pages_bytes=input_pages,
        bounded_active_assembly_output_pages_bytes=output_pages,
        per_complete_batch_flush_and_page_advice_required=True,
        mapped_file_cache_not_a_proved_charge_reduction=True,
        all_complete_warm_QR_and_solve_phases_retained=True,
        disk_backing=disk,
        source_baseline='Observed pre-J RSS after unused-allocator release; bounded touched C-order partial/assembly pages; unchanged complete warm CSR/QR/diagnostic/nonlinear phase bounds; explicit miscellaneous and external margins. No logical mapped byte is credited as observed available RAM.',
        estimate_is_not_a_memory_guarantee=True,
        remaining_disk_write_budget=remaining_disk_writes(n,m,k,max_nodes=max_nodes,
            minimum_reserve_mib=minimum_disk_reserve_mib),
        changes_mathematical_acceptance=False)
    return result
