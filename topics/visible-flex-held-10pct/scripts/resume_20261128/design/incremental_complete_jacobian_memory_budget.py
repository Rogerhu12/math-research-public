"""Full-system phase estimate for explicit incremental clean-page storage.

This is an ordinary-disk scheduling estimate, not a memory guarantee. It
retains the complete original partial/CSR assembly, every original QR record,
all residual/refinement operations and the original nonlinear/miscellaneous/
external allowances. No logical mapped byte is an observed RSS credit.

The changed phases require complete_incremental_active_page_factor's actual
last-read callbacks. A mere incremental class, a factor file, or a successful
MADV call alone does not establish a measured memory saving. Old production
entries continue to use their frozen full-warm budget.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'analytic')]
import complete_streamed_jacobian_memory_budget as original
import complete_incremental_active_page_factor as active

EXPECTED_ORIGINAL = '650469736ff577aa6aecf89519b1148a0d29f32c9a33450c8173c34ab5f9438a'
if hashlib.sha256(Path(original.__file__).read_bytes()).hexdigest() != EXPECTED_ORIGINAL:
    raise ValueError('The original complete partial/CSR/QR budget changed')

MIB, PAGE = original.MIB, active.PAGE
memory = original.memory


def rounded(value):
    return ((int(value) + PAGE - 1) // PAGE) * PAGE


def budget(n, m, k, **options):
    result = original.budget(n, m, k, **options)
    old_phases = dict(result['phase_variable_bytes'])
    if result['diagnostics'] != 'streamed':
        raise ValueError('The complete original streamed diagnostics are required')
    if result['miscellaneous_allowance_bytes'] < 64*MIB:
        raise ValueError('Keep the original at-least-64MiB miscellaneous allowance')
    q, entries, index = 2*n+k, result['stored_entries'], result['index_bytes']
    sparse = result['full_sparse_bytes']
    vectors = result['nonlinear_vector_excess_over_miscellaneous_bytes']
    edge = 8*n*q
    initial_edges = (m-1)*edge
    endpoint = 8*(n+k)*q
    factor = active.adopted_factor_additional_backing_upper_bound(n, m, k)
    shape = factor['page_capacity_from_every_original_array_shape']
    record_pages = sum(rounded(v) for v in shape['original_complete_record_array_bytes'])
    endpoint_pages = sum(rounded(v) for v in shape['original_endpoint_array_bytes'])

    # An interval row has at most q stored entries. Between the required
    # callbacks only EDGE_PAGE_BATCH full interval slices touch the original
    # backing. Three separately page-aligned arrays and both range ends are
    # paid; no entry is discarded from the mathematical matrix.
    rows = min(m-1, active.EDGE_PAGE_BATCH)*n
    touched_CSR = min(sparse,
        rounded(8*rows*q) + rounded(index*rows*q)
        + rounded(index*(rows+1)) + 6*PAGE)
    one_sparse_edge = (8+index)*n*q + index*(n+1)
    sparse_slice_work = 8*one_sparse_edge + 8*n*q + 24*MIB

    # Explicit ndarray payload envelope for simultaneous previous/current
    # pair locals (interior, hh/upper, boundary/transformed, copied top/edge,
    # pivot/tau/diagonal and normalization arrays). Original 64MiB misc still
    # pays LAPACK/Python/allocator uncertainty; it is not silently removed.
    pair_work = 8*(64*n*n + 24*n*k + 8*k*k + 32*q) + 24*MIB
    endpoint_work = 8*(12*q*q + 4*(n+k)*q + 32*q)
    diagnostic = result['diagnostic_block_bound_bytes']

    phases = dict(old_phases)
    for name in ('complete_CSR_and_initial_edges_before_page_release',
                 'post_factor_mapping_copy_overlap'):
        phases.pop(name)
    # Original full compaction is still paid. Its readonly hash returns
    # before np.isfinite; that full boolean temporary is a separate phase.
    phases['CSR_conversion_and_pruning'] = old_phases['CSR_conversion_and_pruning']
    phases['complete_CSR_finite_check_before_explicit_page_release'] = sparse+entries+24*MIB
    phases['complete_initial_edges_with_bounded_CSR_read_pages'] = (
        initial_edges + endpoint_work + touched_CSR + sparse_slice_work)
    # At a pair callback the new edge exists before the consumed old list
    # entries are cleared. Four extra whole edges conservatively cover that
    # overlap and current/previous local references; all retained records
    # are already complete mapped bytes whose current-pass pages were dropped.
    phases['recursive_QR_factorization'] = (
        initial_edges + 4*edge + endpoint + pair_work + record_pages)
    # The original constructor's complete matrix_inf diagnostic is after
    # all record mappings. Pair/endpoint locals can still exist until its
    # return, so they are paid in addition to the complete warm CSR.
    phases['complete_constructor_CSR_diagnostic_after_record_release'] = (
        sparse + diagnostic + pair_work + endpoint_work + vectors)
    # Original _solve does not read self.matrix. One current full record and
    # the complete small endpoint arrays are paid, with all original full
    # nodal vectors. The old 16-vector allowance remains through misc/excess.
    phases['complete_factor_solve_with_last_read_record_release'] = (
        record_pages + endpoint_pages + pair_work + vectors)
    # Original matrix@answer and absolute-block arithmetic are unchanged.
    # Every CSR page may become warm; the factor pass has actually returned
    # and its clean mapping is dropped first. There is no whole-CSR discount.
    phases['complete_streaming_diagnostics'] = sparse+diagnostic+vectors
    phases['complete_endpoint_mapping_and_inventory'] = (
        endpoint_work + endpoint_pages + pair_work)
    # In particular the pre-eef observed nonlinear allowance is retained;
    # this entry does not claim that a smaller current window bounds a Flow.
    phases['retained_QR_and_original_nonlinear_evaluation'] = (
        result['nonlinear_working_allowance_bytes']+vectors)

    old_disk = result['disk_backing']
    if (factor['total_backing_and_manifest_upper_bytes']
            != old_disk['additional_factor_bound']['total_backing_and_manifest_upper_bytes']):
        raise ValueError('The complete incremental factor needs a different disk capacity')
    disk = dict(old_disk)
    disk.update(kind='complete_partial_then_same_CSR_and_all_incremental_records',
        additional_factor_bound=factor,
        same_complete_CSR_and_factor_capacity_as_original=True,
        factor_preallocated_before_constructor_return=True,
        only_real_released_partials_permit_the_original_phase_disk_separation=True)
    peak = max(phases.values()) + result['non_J_baseline_bytes'] + result['miscellaneous_allowance_bytes']
    result.update(
        storage_scope='complete_original_system_incremental_factor_last_read_clean_page_boundaries',
        phase_variable_bytes=phases,
        previous_complete_full_warm_phase_bytes=old_phases,
        process_peak_estimate_bytes=peak,
        required_at_new_process_mib=(peak+result['external_margin_bytes'])/MIB,
        disk_backing=disk,
        exact_storage_source_sha256=hashlib.sha256(Path(active.__file__).read_bytes()).hexdigest(),
        original_budget_source_sha256=EXPECTED_ORIGINAL,
        source_baseline='Original full partial/CSR assembly and full nonlinear allowance; explicit last-read clean-page callbacks separate complete factor and CSR work. Actual current pre-J RSS, original miscellaneous and external margins remain. Advice is not a measured RSS/cgroup credit.',
        all_complete_warm_QR_and_solve_phases_retained=False,
        all_CSR_and_factor_pages_counted_in_complete_warm_solve=False,
        complete_CSR_all_pages_paid_for_each_original_residual_and_diagnostic=True,
        complete_factor_arrays_retained_but_current_read_pages_explicitly_released=True,
        whole_original_nonlinear_working_allowance_unchanged=True,
        original_complete_partial_and_CSR_assembly_phases_unchanged=True,
        original_external_and_miscellaneous_margins_unchanged=True,
        ordinary_ext4_execution_root_required=True,
        tmpfs_or_logical_mapping_RAM_credit_allowed=False,
        active_page_accounting=dict(
            complete_CSR_bytes=sparse, complete_CSR_finite_boolean_bytes=entries,
            original_initial_edge_bytes=initial_edges,
            original_interval_page_batch=active.EDGE_PAGE_BATCH,
            maximum_CSR_pages_between_interval_callbacks=touched_CSR,
            complete_one_record_page_span_upper_bytes=record_pages,
            complete_endpoint_page_span_upper_bytes=endpoint_pages,
            sparse_slice_and_boolean_work_bound_bytes=sparse_slice_work,
            current_previous_pair_array_work_bound_bytes=pair_work,
            complete_endpoint_array_work_bound_bytes=endpoint_work,
            original_complete_diagnostic_block_bound_bytes=diagnostic,
            original_sixteen_nodal_vector_bound_bytes=result['complete_nonlinear_vector_bound_bytes'],
            actual_clean_page_advice_required=True,
            successful_advice_does_not_prove_RSS_or_cgroup_reclamation=True),
        estimate_is_not_a_memory_guarantee=True,
        changes_mathematical_acceptance=False)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--n', type=int, required=True)
    parser.add_argument('--m', type=int, required=True)
    parser.add_argument('--k', type=int, required=True)
    parser.add_argument('--baseline-mib', type=float, default=180.7109375)
    parser.add_argument('--max-nodes', type=int, default=6000)
    args = parser.parse_args()
    print(json.dumps(budget(args.n, args.m, args.k, baseline_mib=args.baseline_mib,
        jacobian_block=8, assembly_block=16, max_nodes=args.max_nodes), indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
