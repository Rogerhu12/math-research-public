#!/usr/bin/env python3
"""Adopt the real directly assembled CSR and map all QR records immediately.

This explicit composition adds no second CSR backing. It retains the frozen
incremental constructor: each complete elimination record is mapped only
after the original top and all three remaining-edge copies exist; consumed
old-edge list entries are then released. Every original arithmetic statement,
state, parameter, boundary row, record, complete solve and residual remains.

The current production default is separately the tested post-constructor
factor mapper. Importing or describing this prepared composition does not
replace that default or start a BVP. Selecting this class is a distinct
storage decision. Its factor file is reserved before QR finishes, so file
existence must never be interpreted as a returned original constructor.
"""
import argparse
import hashlib
import inspect
import json
from pathlib import Path
import sys
import textwrap
from types import FunctionType


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import complete_incremental_factor_mmap as incremental
import complete_streamed_csr_disk_policy_v2 as disk_policy

EXPECTED = {
    HERE / 'complete_incremental_factor_mmap.py':
        '3ef1a3074b1f1ef92ee606dfae5ad9593246d8c11dd15fe8a54624471a3ea28d',
    HERE / 'complete_streamed_csr_disk_policy_v2.py':
        'ef3c5344c1ccaebd22e895d7d5ecc2b1303831974648ce0166e019ba90e56576',
}
for _path, _expected in EXPECTED.items():
    if hashlib.sha256(_path.read_bytes()).hexdigest() != _expected:
        raise RuntimeError('Frozen complete-storage composition dependency changed: ' + str(_path))

mapped = incremental.mapped
MIB, PAGE = incremental.MIB, incremental.PAGE
SOURCE_TRANSFORMS = {}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _source_clone(label, function, replacements, changes=None):
    source = textwrap.dedent(inspect.getsource(function))
    adjusted = source
    for old, new in replacements:
        if adjusted.count(old) != 1:
            raise RuntimeError('The declared composition source anchor changed: ' + label)
        adjusted = adjusted.replace(old, new)
    inverse = adjusted
    for old, new in reversed(replacements):
        if inverse.count(new) != 1:
            raise RuntimeError('The explicit storage replacement is ambiguous: ' + label)
        inverse = inverse.replace(new, old)
    if inverse != source:
        raise RuntimeError('An undeclared mathematical-body change was introduced')
    namespace = dict(function.__globals__)
    namespace.update(changes or {})
    exec(compile(adjusted, '<same-CSR-and-complete-incremental-' + label + '>', 'exec'), namespace)
    SOURCE_TRANSFORMS[label] = dict(
        original_source_sha256=hashlib.sha256(source.encode()).hexdigest(),
        composition_source_sha256=hashlib.sha256(adjusted.encode()).hexdigest(),
        declared_storage_replacements=[dict(before=a, after=b) for a, b in replacements],
        reversing_declared_storage_changes_restores_original_source=True)
    return namespace[function.__name__]


def incremental_factor_bound(n, m, k):
    """All original shapes with page rounding, without a second CSR file."""
    original = incremental.incremental_factor_bound(n, m, k)
    exact_shape = disk_policy.factor_backing_shape_bound(n, m, k)
    result = dict(original)
    capacity = exact_shape['all_factor_file_bytes_upper']
    result.update(
        preallocated_backing_file_bytes=capacity,
        alignment_padding_upper_bytes=capacity-original['all_elimination_logical_bytes_upper']
            -original['endpoint_logical_bytes_upper'],
        total_backing_and_manifest_upper_bytes=capacity
            +original['manifest_allowance_bytes']+original['phase_journal_allowance_bytes'],
        page_capacity_from_every_original_array_shape=exact_shape,
        original_looser_capacity_bound=original,
        actual_store_checks_every_array_fits_and_complete_inventory=True,
        same_CSR_is_already_allocated_and_not_copied=True)
    if (capacity > original['preallocated_backing_file_bytes']
            or result['alignment_padding_upper_bytes'] < 0):
        raise ArithmeticError('The complete per-array page bound is inconsistent')
    return result


def additional_factor_backing_upper_bound(n, m, k):
    result = incremental_factor_bound(n, m, k)
    result.update(kind='additional_complete_incremental_factors_after_existing_CSR_adoption',
        second_CSR_backing_required=False,
        original_complete_CSR_lifetime_and_residuals_retained=True,
        current_dynamic_disk_reserve_must_be_added=True,
        logical_bytes_are_not_available_RAM_credit=True)
    return result


_STORE_INIT = _source_clone('incremental_factor_store_disk_policy',
    incremental.IncrementalFactorStore.__init__, [
        ('if disk_margin_bytes < 512*MIB or', 'if disk_margin_bytes < 128*MIB or'),
        ("'Keep the explicit disk margin and page-aligned copy chunks'",
         "'Keep the explicit >=128MiB engineering spare and page-aligned chunks'"),
        ("'Scratch cannot retain all complete QR records plus the original margin'",
         "'Scratch cannot retain all complete QR records plus the current explicit spare'")],
    {'incremental_factor_bound': incremental_factor_bound})


class IncrementalFactorStore(incremental.IncrementalFactorStore):
    __init__ = _STORE_INIT


# The inventory/endpoint copy body is unchanged. Its source identity names
# this real explicit composition while the frozen algorithm SHA stays above.
_finish_globals = dict(incremental.IncrementalFactorStore.finish_after_original_constructor.__globals__)
_finish_globals.update(__file__=__file__, __doc__=__doc__)
_original_finish = incremental.IncrementalFactorStore.finish_after_original_constructor
IncrementalFactorStore.finish_after_original_constructor = FunctionType(
    _original_finish.__code__, _finish_globals, _original_finish.__name__,
    _original_finish.__defaults__, _original_finish.__closure__)
IncrementalFactorStore.finish_after_original_constructor.__kwdefaults__ = dict(
    _original_finish.__kwdefaults__ or {})


_ADOPTED_INIT = _source_clone('complete_QR_storage_composition',
    incremental.IncrementallyMappedBlockQR.__init__, [
        ('bound = full_backing_upper_bound(n, m, k)',
         'bound = additional_factor_backing_upper_bound(n, m, k)'),
        ("'Scratch cannot hold the complete CSR, all records and unchanged disk margin'",
         "'Scratch cannot add all complete records and the current spare to the already stored CSR'"),
        ('reclamation.ReclaimedCompleteCSRBeforeQRStore(',
         'disk_policy.adopt_store_for_before_qr(')],
    {'additional_factor_backing_upper_bound': additional_factor_backing_upper_bound,
     'disk_policy': disk_policy, 'IncrementalFactorStore': IncrementalFactorStore})


class AdoptedIncrementallyMappedBlockQR(incremental.IncrementallyMappedBlockQR):
    __init__ = _ADOPTED_INIT


# Full partial/CSR creation and actual-owner cleanup remain the explicit
# already tested disk-policy branch. Only the factor class above is different.
CompletePartialRegistry = disk_policy.CompletePartialRegistry
AssembledCSRStore = disk_policy.AssembledCSRStore
construct = disk_policy.construct
install = disk_policy._code_clone(disk_policy.install,
                                  {'construct': construct, '__file__': __file__})
owned_storage_root = disk_policy._code_clone(disk_policy.owned_storage_root,
                                             {'__file__': __file__})
cleanup_joined_child = disk_policy.cleanup_joined_child
cleanup_partial_joined_child = disk_policy.cleanup_partial_joined_child


def full_phase_disk_bounds(n, m, k, *, disk_margin_bytes=512*MIB):
    if disk_margin_bytes < disk_policy.MINIMUM_DISK_SPARE:
        raise ValueError('The explicit complete-storage spare must be at least 128MiB')
    csr = disk_policy.storage_bound(n, m, k)
    factor = additional_factor_backing_upper_bound(n, m, k)
    rounded = incremental.original_storage._rounded
    partial_files = sum(rounded(8*n*width*nodes)
                        for nodes in (m, m-1) for width in (n, k))
    base = csr['preallocated_CSR_file_bytes'] + csr['manifest_and_external_journal_allowance_bytes']
    return dict(complete_CSR=csr, complete_incremental_factor=factor,
        all_complete_partial_files_bytes=partial_files,
        partials_and_CSR_with_current_spare_bytes=base+partial_files+disk_margin_bytes,
        CSR_and_incremental_factor_with_current_spare_bytes=base
            +factor['total_backing_and_manifest_upper_bytes']+disk_margin_bytes,
        disk_margin_bytes=disk_margin_bytes,
        partial_owner_metadata_and_outer_remaining_writes_must_still_be_paid=True,
        phase_separation_requires_actual_partials_and_files_gone=True,
        second_complete_CSR_copy_created=False,
        backing_file_exists_before_original_constructor_returns=True,
        static_bound_is_not_available_disk_or_RAM=True)


def contract():
    identity = dict(
        direct_CSR_construct_code_object_unchanged=construct.__code__ is disk_policy.construct.__code__,
        direct_CSR_installer_code_object_unchanged=install.__code__ is disk_policy.install.__code__,
        actual_CSR_owner_code_object_unchanged=(owned_storage_root.__code__
            is disk_policy.owned_storage_root.__code__),
        complete_record_map_method_unchanged=(IncrementalFactorStore.map_elimination
            is incremental.IncrementalFactorStore.map_elimination),
        complete_array_copy_method_unchanged=(IncrementalFactorStore._map_array
            is incremental.IncrementalFactorStore._map_array),
        complete_inventory_endpoint_body_code_object_unchanged=(
            IncrementalFactorStore.finish_after_original_constructor.__code__ is _original_finish.__code__),
        original_recursive_constructor_object_unchanged=(
            _ADOPTED_INIT.__globals__['_CONSTRUCTOR'] is incremental._CONSTRUCTOR),
        complete_original_solve_method_unchanged=(AdoptedIncrementallyMappedBlockQR.solve
            is mapped.BeforeQRMappedBlockQR.solve),
        original_QR_apply_backsolve_residual_methods_unchanged=all(
            getattr(AdoptedIncrementallyMappedBlockQR, name) is getattr(mapped.BeforeQRMappedBlockQR, name)
            for name in ('_apply', '_solve', '_absolute_blocks', '_absolute_matvec', '_absolute_row_sum_max')),
        previous_production_policy_default_not_replaced=(
            disk_policy.AdoptedBeforeQRMappedBlockQR is not AdoptedIncrementallyMappedBlockQR))
    if not all(identity.values()):
        raise RuntimeError('An original complete numerical method unexpectedly changed')
    return dict(scope=__doc__, source_sha256=sha(__file__), source_preparation_only=True,
        actual_matrix_or_BVP_executed=False, immediate_record_mapping_numerically_tested=False,
        direct_CSR_adopter_small_actual_check_remains_separate=True,
        every_original_state_parameter_row_record_and_endpoint_retained=True,
        ordinary_active_scheme_not_mutated=True,
        factor_file_existence_does_not_prove_QR_constructor_return=True,
        original_mathematical_acceptance_unchanged=True,
        explicit_source_transforms=SOURCE_TRANSFORMS, original_body_identity=identity,
        frozen_dependencies={str(path): digest for path, digest in EXPECTED.items()},
        disk_policy_contract=disk_policy.contract(),
        frozen_incremental_dependency_description=incremental.description())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe', action='store_true')
    parser.add_argument('--n', type=int, default=97)
    parser.add_argument('--m', type=int, default=1185)
    parser.add_argument('--k', type=int, default=32)
    parser.add_argument('--disk-spare-mib', type=int, default=128)
    args = parser.parse_args()
    if not args.describe:
        parser.error('Use --describe or import the explicit complete factor class.')
    report = contract()
    report['static_complete_phase_disk_bounds'] = full_phase_disk_bounds(
        args.n, args.m, args.k, disk_margin_bytes=args.disk_spare_mib*MIB)
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
