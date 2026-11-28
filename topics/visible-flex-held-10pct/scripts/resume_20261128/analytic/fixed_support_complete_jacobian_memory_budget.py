"""Full mapped Jacobian accounting with the original fixed-Flow allowance.

This composes the already explicit complete-partial/direct-CSR/full-QR phase
accounting with the existing fixed-support 512 MiB live-Flow allowance.
Neither the design's measured peak nor logical mapped bytes is RAM credit.
The prefix write reserve does not claim to bound native request history.
"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'design'))
import complete_streamed_jacobian_memory_budget as complete
import fixed_support_prefactor_memory_budget as fixed

MIB = complete.MIB
memory = complete.memory
required_process_peak = fixed.required_process_peak


def budget(n, m, k, *, angular, rhs_block, jac_batch,
           grouped_reserve_mib=512., max_nodes=6000,
           minimum_disk_reserve_mib=512., **options):
    if (n != 3*k+1 or angular < 1 or rhs_block != 8 or jac_batch != 8
            or grouped_reserve_mib < 512. or minimum_disk_reserve_mib < 512.):
        raise ValueError('Retain full fixed-support dimensions, groups of eight, and both original fixed reserves')
    result = complete.budget(n, m, k, jacobian_block=8, assembly_block=16,
        max_nodes=max_nodes, minimum_disk_reserve_mib=minimum_disk_reserve_mib,
        **options)
    reserve = int(grouped_reserve_mib*MIB)
    prior = dict(result['phase_variable_bytes'])
    result['phase_variable_bytes'] = {name:value+reserve for name,value in prior.items()}
    result['process_peak_estimate_bytes'] = (max(result['phase_variable_bytes'].values())
        +result['non_J_baseline_bytes']+result['miscellaneous_allowance_bytes'])
    result['required_at_new_process_mib'] = (result['process_peak_estimate_bytes']
        +result['external_margin_bytes'])/MIB
    result.update(original_shared_phase_variable_bytes=prior,
        fixed_live_Flow_reserve_bytes=reserve,
        fixed_execution_grouping=dict(rhs=rhs_block,jacobian=jac_batch,angular=angular),
        fixed_phase_process_peak_bytes={name:value+result['non_J_baseline_bytes']
            +result['miscellaneous_allowance_bytes']
            for name,value in result['phase_variable_bytes'].items()},
        all_original_nodes_and_components_retained=True,
        fixed_model_uses_one_live_fixed_Flow=True,
        design_peak_claimed_as_fixed_peak=False,
        grouped_reserve_is_scheduling_allowance_not_proven_bound=True,
        native_request_or_unbounded_history_covered_by_prefix_reserve=False,
        native_requests_require_their_separate_actual_write_budget=True,
        old_fixed_RAM_and_minimum_disk_allowances_reduced=False)
    return result
