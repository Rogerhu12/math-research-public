#!/usr/bin/env python3
"""A separate remaining-operation budget after the original full QR returns.

The original complete prefix RAM/disk gates remain unchanged. This source
only refines the *additional* tmpfs gate after the actual original complete
QR constructor and its CSR discard have returned. It keeps all complete CSR
and factor backing, all remaining writes, the journal, baseline and external
margin. It credits no logical file, st_blocks, MADV_DONTNEED or predicted RSS
release as RAM. The original nonlinear working allowance remains an estimate,
not a guarantee against shared-memory or process termination.
"""
from pathlib import Path
import time

import tmpfs_complete_prefix_budget as original

SCHEMA = 'additional-complete-prefix-tmpfs-post-original-QR-phase-budget-v2'
FULL = 'complete_original_pre_J_and_QR_phases'
MAPPING = 'after_actual_complete_QR_during_original_factor_mapping'
READY = 'after_actual_complete_factor_mapping_and_old_array_retirement'
COPY_CHECK_BYTES = 24*original.MIB


def scalar_phase_context(estimate):
    names = ('n', 'nodes', 'parameters', 'diagnostic_block_bound_bytes',
             'nonlinear_vector_excess_over_miscellaneous_bytes',
             'nonlinear_working_allowance_bytes', 'miscellaneous_allowance_bytes')
    result = {name: estimate[name] for name in names}
    if any(type(value) is not int or value < 0 for value in result.values()):
        raise ValueError('The actual complete remaining-phase inputs must be integer bytes/dimensions')
    vectors = result['nonlinear_vector_excess_over_miscellaneous_bytes']
    result.update(
        original_bounded_mapping_copy_and_byte_check_bytes=COPY_CHECK_BYTES,
        remaining_complete_diagnostic_and_vector_bytes=(
            result['diagnostic_block_bound_bytes']+vectors),
        remaining_original_nonlinear_and_vector_bytes=(
            result['nonlinear_working_allowance_bytes']+vectors))
    result['mapping_copy_and_miscellaneous_upper_bytes'] = (
        COPY_CHECK_BYTES+result['miscellaneous_allowance_bytes'])
    result['mapped_ready_work_and_miscellaneous_upper_bytes'] = (
        max(COPY_CHECK_BYTES, result['remaining_complete_diagnostic_and_vector_bytes'],
            result['remaining_original_nonlinear_and_vector_bytes'])
        +result['miscellaneous_allowance_bytes'])
    result['full_CSR_and_factor_backing_and_manifest_bytes'] = (
        estimate['disk_backing']['full_CSR_and_factor_phase_bytes'])
    result.update(full_QR_constructor_and_CSR_discard_must_really_return=True,
        all_original_CSR_and_factor_entries_remain=True,
        no_partial_initial_edge_or_recursive_QR_allocation_remains_in_these_phases=True,
        full_ready_gate_required_after_actual_mapping_return_before_future_work=True,
        nonlinear_allowance_is_the_unchanged_original_estimate_not_a_guarantee=True,
        no_file_or_logical_array_RAM_credit=True)
    return result


def post_qr_requirements(full_context, remaining, memory, allocated_backing, phase):
    """Pure integer remaining-operation account, with zero tmpfs RAM credit."""
    original_full = original.required(full_context, memory, allocated_backing)
    b = remaining['full_CSR_and_factor_backing_and_manifest_bytes']
    if type(b) is not int or not 0 <= allocated_backing <= b:
        raise MemoryError('The actual complete remaining backing exceeds its phase bound')
    w = full_context['remaining_dynamic_write_reserve_bytes']
    j = full_context['joint_journal_and_metadata_allowance_bytes']
    baseline = full_context['non_J_baseline_bytes']
    credit = min(memory['current_process_anonymous_RSS_bytes'], baseline)
    e = full_context['external_margin_bytes']
    if phase not in (MAPPING, READY):
        raise ValueError('A real declared post-constructor phase is required')
    u = remaining[('mapping_copy_and_miscellaneous_upper_bytes' if phase == MAPPING
                   else 'mapped_ready_work_and_miscellaneous_upper_bytes')]
    return dict(
        unchanged_full_phase_original_style_remaining_RAM_required_bytes=(
            original_full['original_style_remaining_RAM_required_bytes']),
        unchanged_full_phase_additional_joint_RAM_required_bytes=(
            original_full['joint_remaining_RAM_required_bytes']),
        original_observed_anonymous_baseline_credit_bytes=credit,
        remaining_original_baseline_bytes=baseline-credit,
        remaining_anonymous_work_and_miscellaneous_upper_bytes=u,
        unchanged_external_margin_bytes=e,
        additional_complete_tmpfs_residency_charge_bytes=b+w+j,
        joint_remaining_RAM_required_bytes=u+(baseline-credit)+e+b+w+j,
        full_host_capacity_required_without_observed_credit_bytes=u+baseline+e+b+w+j,
        full_tmpfs_capacity_required_bytes=b+w+j,
        observed_owned_allocated_backing_disk_credit_bytes=allocated_backing,
        remaining_tmpfs_free_bytes_required=b-allocated_backing+w+j,
        mapped_logical_or_DONTNEED_RAM_credit_bytes=0,
        actual_st_blocks_used_only_as_already_paid_disk_capacity=True,
        previous_complete_J_and_QR_construction_is_finished_not_an_RSS_credit=True)


class PostQRJointBudget(original.JointBudget):
    def __init__(self, *args, **kwargs):
        estimate = kwargs['initial_estimate']
        self.execution_phase = FULL
        self.remaining = scalar_phase_context(estimate)
        self.post_QR_entries = 0
        self.mapping_return_entries = 0
        self.full_phase_resets_before_pre_J_trim = 0
        inputs = dict(kwargs['input_references'])
        inputs['additional_post_QR_phase_policy'] = dict(schema=SCHEMA,
            source=original.ref(__file__),
            complete_original_full_budget_source=original.ref(original.__file__),
            phase_entered_only_after_original_constructor_and_CSR_discard=True,
            ready_gate_after_complete_mapping_return_before_future_work=True,
            next_complete_J_resets_full_phase_before_original_pre_J_trim=True,
            no_minimum_original_resource_gate_removed_or_changed=True,
            no_actual_mmap_RAM_credit=True)
        kwargs['input_references'] = inputs
        super().__init__(*args, **kwargs)

    def record(self, event, **values):
        values.update(additional_phase_budget_schema=SCHEMA,
                      actual_remaining_operation_phase=self.execution_phase)
        return super().record(event, **values)

    def bind_estimate(self, estimate):
        # This happens before the next actual complete pre-J gate. The separate
        # original release callback resets earlier, before its first trim too.
        self.execution_phase = FULL
        self.remaining = scalar_phase_context(estimate)
        return super().bind_estimate(estimate)

    def begin_full_before_pre_J_trim(self):
        if self.execution_phase in (MAPPING, READY):
            self.execution_phase = FULL
            self.full_phase_resets_before_pre_J_trim += 1
            self.record('full_phase_restored_after_actual_old_backing_release',
                original_partial_release_return_preserved=True,
                no_original_matrix_or_factor_or_checkpoint_deleted=True)

    def enter_after_complete_QR(self, n, m, k):
        self.check_dimensions(n, m, k)
        if self.budget_count < 1 or self.execution_phase != FULL:
            raise RuntimeError('A real fresh complete current-mesh budget must precede each QR return')
        _, inventory = self.allocated_backing()
        if inventory['mapped-complete-J-partials']['file_count']:
            raise MemoryError('All original full partial storage must actually be gone after QR')
        self.execution_phase = MAPPING
        self.post_QR_entries += 1
        self.record('actual_original_complete_QR_and_CSR_discard_returned',
            current_complete_budget_ordinal=self.budget_count,
            complete_QR_return_ordinal=self.post_QR_entries,
            remaining_scalar_bounds=self.remaining,
            actual_complete_partial_backing_is_gone=True,
            old_QR_constructor_temporaries_not_retained_by_this_observer=True)

    def enter_after_mapping_return(self):
        if self.execution_phase != MAPPING:
            raise RuntimeError('Only the actual complete original mapping return can enter ready')
        self.execution_phase = READY
        self.mapping_return_entries += 1
        self.record('actual_original_complete_factor_mapping_and_retirement_returned',
            current_complete_budget_ordinal=self.budget_count,
            complete_mapping_return_ordinal=self.mapping_return_entries,
            remaining_scalar_bounds=self.remaining,
            no_current_JR_arrays_or_field_values_read_by_phase_observer=True)
        # This gate is mandatory before returning the factor to any original
        # solve, diagnostic, manifest continuation or nonlinear evaluation.
        self.gate('after_original_mapping_return_before_remaining_complete_work')

    def snapshot(self, phase):
        row = super().snapshot(phase)
        row['additional_phase_budget_schema'] = SCHEMA
        row['actual_remaining_operation_phase'] = self.execution_phase
        if self.execution_phase == FULL:
            row['additional_remaining_operation_bound'] = None
            return row
        if row['current_owned_backing']['mapped-complete-J-partials']['file_count']:
            raise MemoryError('Complete partials cannot reappear inside the post-QR phase')
        blocks = sum(value['allocated_blocks_bytes'] for value in row['current_owned_backing'].values())
        need = post_qr_requirements(self.ctx, self.remaining, row['actual_memory'], blocks,
                                    self.execution_phase)
        row['requirements'] = need
        row['additional_remaining_operation_bound'] = self.remaining
        row['RAM_allowed'] = row['actual_memory']['available_bytes'] >= need['joint_remaining_RAM_required_bytes']
        row['tmpfs_disk_allowed'] = row['actual_tmpfs_disk']['free_bytes'] >= need['remaining_tmpfs_free_bytes_required']
        row['allowed'] = row['RAM_allowed'] and row['tmpfs_disk_allowed']
        return row

    def finish(self, status, *, hooks_restored, exception=None):
        report = dict(schema=SCHEMA, status=status, source=original.ref(__file__),
            original_full_tmpfs_budget_source=original.ref(original.__file__),
            original_bounded_journal_encoding_schema=original.SCHEMA,
            owner=original.ref(self.directory/'owner.json'),
            actual_child_outdir=str(self.out), actual_tmpfs_root=str(self.root),
            original_current_mesh_budget_calls=self.budget_count,
            original_memory_observations_returned_unchanged=self.memory_observation_count,
            actual_extra_gate_calls=dict(self.gate_counts), wait_samples=self.wait_samples,
            final_context=self.ctx, final_remaining_operation_phase=self.execution_phase,
            final_remaining_scalar_bounds=self.remaining,
            real_complete_QR_return_entries=self.post_QR_entries,
            real_complete_factor_mapping_return_entries=self.mapping_return_entries,
            full_phase_resets_before_original_pre_J_trim=self.full_phase_resets_before_pre_J_trim,
            owned_resource_hooks_restored=bool(hooks_restored),
            full_original_mathematical_and_storage_bodies_retained=True,
            original_resource_gates_and_return_values_unchanged=True,
            mapped_logical_or_DONTNEED_RAM_credit_bytes=0,
            accepted_scientific_field_inferred=False,
            elapsed_seconds=time.monotonic()-self.started)
        if exception is not None:
            report['actual_exception'] = exception
        original.atomic_json(self.directory/'execution.json', report)
        self.record('post_QR_phase_resource_entry_terminal', status=status,
                    execution=original.ref(self.directory/'execution.json'))
        return report
