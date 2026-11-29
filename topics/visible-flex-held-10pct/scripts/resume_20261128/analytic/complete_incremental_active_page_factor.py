#!/usr/bin/env python3
"""Complete incremental QR with explicit last-read clean-page boundaries.

Every original floating statement, complete CSR entry, elimination record,
endpoint system, refinement step and backward-error calculation remains.
Storage callbacks release clean mapped pages after their current pass's last
read. They never remove an array or a record: later refinement can read the
same complete bytes again. Ordinary ext4 is checked by the execution entry.

Successful MADV_DONTNEED/POSIX_FADV_DONTNEED calls are required operations,
not evidence of a particular RSS/cgroup reduction. The separate scheduling
budget preserves the original nonlinear, miscellaneous and external margins.
This module's describe path constructs no matrix, core, factor or BVP.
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
sys.path[:0] = [str(HERE), str(HERE.parent / 'design')]
import complete_adopted_incremental_factor_mmap as adopted

EXPECTED_ADOPTED = '5ec33bdc742ea556c081b9a4684d7b5e1aa6e33f24eb58e9f4b2bb6931102aa9'
if hashlib.sha256(Path(adopted.__file__).read_bytes()).hexdigest() != EXPECTED_ADOPTED:
    raise ValueError('The frozen complete incremental same-CSR provider changed')

disk_policy = adopted.disk_policy
original_assembly = disk_policy.original_assembly
mapped = adopted.mapped
MIB, PAGE = adopted.MIB, adopted.PAGE
EDGE_PAGE_BATCH = 16
SOURCE_TRANSFORMS = {}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def derive(label, source, edits, namespace):
    after = source
    for before, replacement in edits:
        if after.count(before) != 1:
            raise ValueError('The exact original storage-boundary anchor changed: ' + label)
        after = after.replace(before, replacement)
    restored = after
    for before, replacement in reversed(edits):
        if restored.count(replacement) != 1:
            raise ValueError('The declared storage callback is ambiguous: ' + label)
        restored = restored.replace(replacement, before)
    if restored != source:
        raise ValueError('An undeclared original arithmetic change was introduced')
    scope = dict(namespace)
    exec(compile(after, '<complete-incremental-active-pages-' + label + '>', 'exec'), scope)
    SOURCE_TRANSFORMS[label] = dict(
        before_sha256=hashlib.sha256(source.encode()).hexdigest(),
        executed_sha256=hashlib.sha256(after.encode()).hexdigest(),
        exact_storage_edits=[dict(before=a, after=b) for a, b in edits],
        inverse_restores_all_original_statements=True)
    return scope


class ActivePageFactorStore(adopted.IncrementalFactorStore):
    """Complete storage plus scalar ranges; no factor/array back reference."""
    def __init__(self, *args, **kwargs):
        self._record_ranges = {}
        self._endpoint_range = None
        self._active_pass = None
        super().__init__(*args, **kwargs)
        self.stats['active_page_policy'] = dict(
            source_sha256=sha(__file__), parent_provider_sha256=EXPECTED_ADOPTED,
            every_original_array_and_record_retained=True,
            constructor_interval_CSR_page_batch=EDGE_PAGE_BATCH,
            factor_record_range_released_after_each_original_pass_last_read=True,
            whole_store_release_between_factor_and_CSR_operations=True,
            record_range_metadata_does_not_retain_any_array_or_factor=True,
            complete_factor_passes_returned=0, record_forward_releases=0,
            record_backward_releases=0, endpoint_pass_releases=0,
            successful_advice_is_not_measured_RSS_or_cgroup_credit=True)

    def map_elimination(self, item, level_index, item_index):
        start = len(self._layout)
        super().map_elimination(item, level_index, item_index)
        rows = self._layout[start:]
        if len(rows) != 4 or id(item) in self._record_ranges:
            raise ValueError('Each complete original record must own four unique layout rows')
        lo = rows[0]['offset']
        hi = rows[-1]['offset'] + adopted.incremental.original_storage._rounded(rows[-1]['nbytes'])
        if lo % PAGE or hi % PAGE or not 0 <= lo < hi <= len(self._backing):
            raise ValueError('The actual complete record span is not inside its backing')
        self._record_ranges[id(item)] = (lo, hi, item.left, item.middle, item.right)

    def finish_after_original_constructor(self, factor):
        super().finish_after_original_constructor(factor)
        rows = self._layout[-6:]
        if (len(self._record_ranges) != self.m - 2
                or len(rows) != 6
                or self.stats.get('complete_record_inventory_verified') is not True
                or self.stats.get('complete_endpoint_inventory_verified') is not True):
            raise ValueError('The original full record/endpoint inventory did not return')
        self._endpoint_range = (rows[0]['offset'], rows[-1]['offset']
            + adopted.incremental.original_storage._rounded(rows[-1]['nbytes']))

    def begin_complete_solve(self):
        if (self._active_pass is not None or self._endpoint_range is None
                or self.stats.get('original_QR_constructor_returned') is not True):
            raise ValueError('One returned complete original factor is required for a solve')
        self._active_pass = dict(forward=set(), backward=set(), endpoint=0)

    def release_record_after_last_read(self, item, phase):
        if self._active_pass is None or phase not in ('forward', 'backward'):
            raise ValueError('A real original full-solve pass must own this release')
        identity = id(item)
        row = self._record_ranges.get(identity)
        if (row is None or row[2:] != (item.left, item.middle, item.right)
                or identity in self._active_pass[phase]):
            raise ValueError('An original complete record is missing or duplicated in this pass')
        # All four arrays stay present and readonly. This only drops clean
        # page mappings after this pass's last use; subsequent passes fault
        # the same unchanged bytes back in as necessary.
        self._discard(row[0], row[1] - row[0])
        self._active_pass[phase].add(identity)
        self.stats['active_page_policy']['record_' + phase + '_releases'] += 1

    def release_endpoint_after_last_read(self):
        if self._active_pass is None or self._active_pass['endpoint']:
            raise ValueError('The original endpoint solve must be released once per pass')
        lo, hi = self._endpoint_range
        self._discard(lo, hi - lo)
        self._active_pass['endpoint'] = 1
        self.stats['active_page_policy']['endpoint_pass_releases'] += 1

    def finish_complete_solve(self, returned):
        current = self._active_pass
        if current is None:
            raise ValueError('The complete-solve storage observation was not started')
        try:
            if returned:
                expected = set(self._record_ranges)
                if (current['forward'] != expected or current['backward'] != expected
                        or current['endpoint'] != 1):
                    raise ValueError('The complete original two-pass record inventory differs')
                self.stats['active_page_policy']['complete_factor_passes_returned'] += 1
        finally:
            self._active_pass = None


_CTOR = adopted.incremental._INCREMENTAL
_CTOR_EDITS = [
    ('    self.refinement = int(refinement)\n',
     "    self._active_CSR_boundary('after_original_complete_finite_check')\n"
     '    self.refinement = int(refinement)\n'),
    ('                          row[:, n*m:].toarray()))\n',
     '                          row[:, n*m:].toarray()))\n'
     '        if (i+1) % EDGE_PAGE_BATCH == 0:\n'
     "            self._active_CSR_boundary('after_original_complete_interval_edge_batch')\n"),
    ('    self.matrix_inf = self._absolute_row_sum_max()\n',
     '    self._active_before_constructor_diagnostic()\n'
     '    self.matrix_inf = self._absolute_row_sum_max()\n'),
]
_CTOR_NAMESPACE = dict(adopted.incremental._NAMESPACE)
_CTOR_NAMESPACE['EDGE_PAGE_BATCH'] = EDGE_PAGE_BATCH
_ACTIVE_CONSTRUCTOR = derive('constructor', _CTOR, _CTOR_EDITS, _CTOR_NAMESPACE)['__init__']

_SOLVE_SOURCE = textwrap.dedent(inspect.getsource(mapped.BlockQR._solve))
_SOLVE_EDITS = [
    ('                cursor += 2\n',
     '                cursor += 2\n'
     "                self._complete_store.release_record_after_last_read(item, 'forward')\n"),
    ('                         check_finite=False) / self.col_scale\n',
     '                         check_finite=False) / self.col_scale\n'
     '    self._complete_store.release_endpoint_after_last_read()\n'),
    ('            states[item.middle, item.pivot] = value\n',
     '            states[item.middle, item.pivot] = value\n'
     "            self._complete_store.release_record_after_last_read(item, 'backward')\n"),
]
_ACTIVE_SOLVE = derive('original_complete_factor_solve', _SOLVE_SOURCE,
    _SOLVE_EDITS, mapped.BlockQR._solve.__globals__)['_solve']

_INIT_GLOBALS = dict(adopted._ADOPTED_INIT.__globals__)
_INIT_GLOBALS.update(IncrementalFactorStore=ActivePageFactorStore,
                     _CONSTRUCTOR=_ACTIVE_CONSTRUCTOR)
_ACTIVE_INIT = FunctionType(adopted._ADOPTED_INIT.__code__, _INIT_GLOBALS,
    adopted._ADOPTED_INIT.__name__, adopted._ADOPTED_INIT.__defaults__,
    adopted._ADOPTED_INIT.__closure__)
_ACTIVE_INIT.__kwdefaults__ = dict(adopted._ADOPTED_INIT.__kwdefaults__ or {})


class ActivePageIncrementalBlockQR(adopted.AdoptedIncrementallyMappedBlockQR):
    def __init__(self, *args, **kwargs):
        self._active_CSR_boundary_counts = {}
        self._active_factor_boundary_counts = {}
        _ACTIVE_INIT(self, *args, **kwargs)
        self.stats['complete_incremental_active_page_source_sha256'] = sha(__file__)
        self.stats['complete_incremental_active_page_transforms'] = SOURCE_TRANSFORMS
        self.stats['original_complete_solve_and_refinement_body_unchanged'] = True

    def _active_CSR_boundary(self, phase):
        store = self._complete_csr_store
        if (store.stats.get('original_zero_compactions') != 1
                or store.stats.get('mapped_arrays_readonly_after_original_prune') is not True):
            raise ValueError('Only the real original pruned readonly complete CSR can be released')
        store._discard(0, len(store._backing))
        self._active_CSR_boundary_counts[phase] = self._active_CSR_boundary_counts.get(phase, 0) + 1
        store.stats['complete_active_page_boundaries'] = dict(self._active_CSR_boundary_counts)
        if phase in ('after_original_complete_finite_check',
                     'after_original_complete_interval_edge_batch'):
            # The finite boolean expression or all previously consumed CSR
            # slice temporaries are already dead. All actual edge arrays,
            # current row copies and scientific fields remain strongly held.
            store.stats['last_active_boundary_unused_allocator_release'] = (
                adopted.incremental.original_storage.collect_and_trim())

    def _active_factor_boundary(self, phase):
        store = self._complete_store
        store._discard(0, len(store._backing))
        self._active_factor_boundary_counts[phase] = self._active_factor_boundary_counts.get(phase, 0) + 1
        store.stats['complete_active_page_boundaries'] = dict(self._active_factor_boundary_counts)

    def _active_before_constructor_diagnostic(self):
        if self._complete_store.stats['complete_records_mapped'] != self.m - 2:
            raise ValueError('Every original elimination record must precede the constructor diagnostic')
        self._active_factor_boundary('before_original_constructor_full_CSR_diagnostic')
        self._active_CSR_boundary('before_original_constructor_full_CSR_diagnostic')

    def _solve(self, rhs):
        self._active_CSR_boundary('before_original_complete_factor_solve')
        self._active_factor_boundary('before_original_complete_factor_solve')
        self._complete_store.begin_complete_solve()
        returned = False
        try:
            answer = _ACTIVE_SOLVE(self, rhs)
            returned = True
            return answer
        finally:
            try:
                self._complete_store.finish_complete_solve(returned)
            finally:
                self._active_factor_boundary('after_original_complete_factor_solve_return_or_exception')


# Exact API consumed by the frozen original complete-QR driver. The concrete
# class and contract identify this explicit storage source, never the former
# post-constructor class. Partial and CSR arithmetic remain their old source.
AdoptedBeforeQRMappedBlockQR = ActivePageIncrementalBlockQR
adopted_factor_additional_backing_upper_bound = adopted.additional_factor_backing_upper_bound


def contract():
    identities = dict(
        original_same_CSR_adopter_is_selected=(
            _ACTIVE_INIT.__globals__['disk_policy'] is adopted.disk_policy),
        original_incremental_wrapper_bytecode_unchanged=(
            _ACTIVE_INIT.__code__ is adopted._ADOPTED_INIT.__code__),
        original_complete_refinement_and_backward_checks_unchanged=(
            ActivePageIncrementalBlockQR.solve is mapped.BeforeQRMappedBlockQR.solve),
        original_QR_apply_and_all_CSR_arithmetic_methods_unchanged=all(
            getattr(ActivePageIncrementalBlockQR, name) is getattr(mapped.BlockQR, name)
            for name in ('_apply', '_absolute_blocks', '_absolute_matvec', '_absolute_row_sum_max')),
        no_original_storage_default_replaced=(
            disk_policy.AdoptedBeforeQRMappedBlockQR is not ActivePageIncrementalBlockQR),
        no_old_complete_record_mapping_body_changed=(
            ActivePageFactorStore._map_array is adopted.IncrementalFactorStore._map_array))
    if not all(identities.values()):
        raise ValueError('An undeclared original complete arithmetic or storage operation changed')
    return dict(kind='complete_incremental_factor_with_last_read_clean_page_boundaries_v1',
        scope=__doc__, source_sha256=sha(__file__), parent_source_sha256=EXPECTED_ADOPTED,
        this_contract_call_constructs_no_matrix=True, actual_matrix_QR_or_BVP_run_inferred=False,
        original_nonlinear_or_mathematical_acceptance_changed=False,
        original_all_rows_states_parameters_and_records_retained=True,
        source_inverse_identities=SOURCE_TRANSFORMS, method_identities=identities,
        initial_edge_page_batch=EDGE_PAGE_BATCH,
        exact_CSR_and_factor_capacity='complete_adopted_incremental_factor_mmap.full_phase_disk_bounds',
        successful_clean_page_advice_is_not_measured_reclamation_credit=True,
        resource_budget_requires_actual_ordinary_disk_and_new_explicit_phase_source=True)


def description():
    result = contract()
    result['source_preparation_only'] = True
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe', action='store_true')
    args = parser.parse_args()
    if not args.describe:
        parser.error('Import the explicit complete storage class or use --describe.')
    print(json.dumps(description(), indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
