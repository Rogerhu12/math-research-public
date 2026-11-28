#!/usr/bin/env python3
"""Map complete QR elimination records immediately after their last QR use.

The original transformed top and all three remaining-edge arrays are copied
first. Only then are all four saved elimination arrays mapped, byte checked,
and made readonly; consumed old-edge list references are discarded. Every
original floating arithmetic statement, unknown, parameter, endpoint row,
complete CSR entry, solve and residual/refinement operation remains.

All m-2 complete records and the six endpoint arrays have one real reserved
backing file. The original endpoint system and small LU run in the original
order; their persistent arrays are mapped after the original constructor
returns. This changes storage timing, so existence of the factor backing no
longer means that the QR constructor has returned. A durable phase journal
records that distinction. This source alone runs no BVP or matrix test.
"""
import argparse
import hashlib
import json
import mmap
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time
import weakref

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import complete_mapped_storage_reclamation_v3 as reclamation

if hashlib.sha256(Path(reclamation.__file__).read_bytes()).hexdigest() != (
        '2dac1ddb506c7065c8f53c29e407b53ca797a298c2cc59dbb274b95cbfdf9f06'):
    raise RuntimeError('The frozen explicit storage-reclamation source changed')

mapped = reclamation.mapped
original_storage = reclamation.factor_storage
MIB, PAGE = original_storage.MIB, original_storage.PAGE
FIELDS = ('householder', 'tau', 'pivot', 'top')
ENDPOINT_PATHS = (('endpoint',), ('reduced',), ('row_scale',), ('col_scale',),
                  ('final_factor', 0), ('final_factor', 1))


def incremental_factor_bound(n, m, k):
    """All records, eight-byte pivots, endpoint arrays and alignment included."""
    if min(n, k) < 1 or m < 2:
        raise ValueError('The complete positive design dimensions are required')
    records, endpoint_size = m-2, 2*n+k
    factor = records*(8*(4*n*n+n*k)+16*n)
    endpoint = (8*(n+k)*endpoint_size+16*endpoint_size**2+24*endpoint_size)
    arrays = 4*records+6
    padding = arrays*(PAGE-1)
    capacity = original_storage._rounded(factor+endpoint+padding)
    manifest = max(8*MIB, arrays*512)
    journal = max(8*MIB, (m+64)//64*16384)
    return dict(kind='all_original_elimination_records_and_endpoint_arrays',
        n=n, nodes=m, parameters=k, expected_complete_records=records,
        expected_complete_arrays=arrays,
        all_elimination_logical_bytes_upper=factor,
        endpoint_logical_bytes_upper=endpoint,
        supported_pivot_itemsize_upper=8,
        alignment_padding_upper_bytes=padding,
        preallocated_backing_file_bytes=capacity,
        manifest_allowance_bytes=manifest,
        phase_journal_allowance_bytes=journal,
        total_backing_and_manifest_upper_bytes=capacity+manifest+journal,
        original_complete_J_construction_peak_eliminated=False,
        logical_mapped_bytes_are_not_an_RSS_credit=True)


def full_backing_upper_bound(n, m, k):
    old = mapped.full_backing_upper_bound(n, m, k)
    factor = incremental_factor_bound(n, m, k)
    total = (old['full_CSR_backing_upper_bytes']+
             old['CSR_alignment_padding_upper_bytes']+
             old['CSR_manifest_allowance_bytes']+
             factor['total_backing_and_manifest_upper_bytes'])
    return dict(kind='complete_CSR_and_immediately_mapped_complete_QR_records',
        full_CSR_backing_upper_bytes=old['full_CSR_backing_upper_bytes'],
        CSR_alignment_padding_upper_bytes=old['CSR_alignment_padding_upper_bytes'],
        CSR_manifest_allowance_bytes=old['CSR_manifest_allowance_bytes'],
        incremental_factor_bound=factor,
        total_backing_and_manifest_upper_bytes=total,
        logical_mapped_bytes_are_not_an_RSS_credit=True)


class IncrementalFactorStore(reclamation._Reclamation,
                             original_storage.CompleteFactorStore):
    """Only scalar/layout metadata and one backing mapping are retained."""
    def __init__(self, owner, n, m, k, directory, *, disk_margin_bytes=512*MIB,
                 chunk_bytes=8*MIB):
        if disk_margin_bytes < 512*MIB or chunk_bytes < PAGE or chunk_bytes % PAGE:
            raise ValueError('Keep the explicit disk margin and page-aligned copy chunks')
        if not hasattr(mmap.mmap, 'madvise') or not hasattr(mmap, 'MADV_DONTNEED'):
            raise MemoryError('The required mapped-page advice is unavailable')
        self._setup_reclamation(directory, 'complete_QR_records_during_original_constructor')
        self.n, self.m, self.k = int(n), int(m), int(k)
        self._bound = incremental_factor_bound(n, m, k)
        parent = Path(directory).resolve()
        free = shutil.disk_usage(parent).free
        need = self._bound['total_backing_and_manifest_upper_bytes']+disk_margin_bytes
        if free < need:
            raise MemoryError('Scratch cannot retain all complete QR records plus the original margin')
        self.directory = Path(tempfile.mkdtemp(prefix='complete-qr-incremental-', dir=parent))
        self.path = self.directory/'all-arrays.bin'
        self.manifest_path = self.directory/'layout.json'
        self._backing = None
        self._finalizer = weakref.finalize(owner, original_storage._remove_directory,
                                           str(self.directory))
        self._layout, self._inventory = [], []
        self._next_offset = 0
        self._next_level, self._next_item = 0, 0
        self._chunk_bytes = int(chunk_bytes)
        self.stats = dict(kind='complete_original_QR_records_mapped_during_construction',
            planned_file_bytes=self._bound['preallocated_backing_file_bytes'],
            complete_bound=self._bound, disk_margin_bytes=disk_margin_bytes,
            scratch_free_bytes_before_allocation=free,
            expected_complete_records=m-2, complete_records_mapped=0,
            expected_complete_arrays=4*(m-2)+6, complete_arrays_mapped=0,
            mapped_logical_array_bytes=0, copying_chunks=0,
            clean_page_release_calls=0, clean_page_release_advised_bytes=0,
            all_copy_chunks_bitwise_checked=True, all_mapped_arrays_readonly=True,
            all_original_unknowns_rows_parameters_retained=True,
            original_floating_arithmetic_changed=False,
            original_solve_and_residual_methods_changed=False,
            original_QR_constructor_returned=False,
            factor_backing_exists_before_original_QR_constructor_returns=True,
            logical_bytes_are_not_an_RSS_credit=True,
            original_complete_J_construction_peak_eliminated=False,
            phase_journal=str(self._reclamation_journal))
        try:
            descriptor = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_RDWR, 0o600)
            try:
                os.posix_fallocate(descriptor, 0, self.stats['planned_file_bytes'])
            finally:
                os.close(descriptor)
            self._backing = np.memmap(self.path, dtype=np.uint8, mode='r+',
                                      shape=(self.stats['planned_file_bytes'],))
            self._record('complete_factor_backing_reserved_before_original_QR',
                planned_file_bytes=self.stats['planned_file_bytes'],
                expected_complete_records=m-2,
                actual_allocation_bytes=self.path.stat().st_blocks*512,
                observed_resources=reclamation.resources())
        except BaseException:
            original_storage._remove_directory(self.directory)
            raise

    def _map_array(self, owner, path, layout_path, expected_shape, *, integer=False):
        source = original_storage._get(owner, path)
        if (not isinstance(source, np.ndarray) or tuple(source.shape) != tuple(expected_shape)
                or not (source.flags.c_contiguous or source.flags.f_contiguous)
                or source.dtype.hasobject):
            raise ValueError('A complete original persistent array has an unsupported layout')
        if integer:
            if source.dtype not in (np.dtype(np.int32), np.dtype(np.int64)):
                raise TypeError('The complete original pivot array must retain its native integers')
        elif source.dtype != np.dtype(np.float64):
            raise TypeError('The complete original factor must retain its binary64 values')
        order = 'F' if source.flags.f_contiguous and not source.flags.c_contiguous else 'C'
        offset = self._next_offset
        stop_offset = offset+original_storage._rounded(source.nbytes)
        if stop_offset > len(self._backing):
            raise MemoryError('The reserved complete-record storage bound was exceeded')
        row = dict(path=list(layout_path), offset=offset, shape=list(source.shape),
                   dtype=source.dtype.str, order=order, nbytes=source.nbytes)
        flat = source.ravel(order='K').view(np.uint8)
        digest = hashlib.sha256()
        for first in range(0, source.nbytes, self._chunk_bytes):
            stop = min(source.nbytes, first+self._chunk_bytes)
            lo, hi = offset+first, offset+stop
            self._backing[lo:hi] = flat[first:stop]
            if not np.array_equal(self._backing[lo:hi], flat[first:stop]):
                raise IOError('A complete original QR array differs from its scratch bytes')
            digest.update(memoryview(flat[first:stop]))
            self.stats['copying_chunks'] += 1
            self._backing._mmap.flush(lo, original_storage._rounded(hi)-lo)
            self._discard(lo, original_storage._rounded(hi)-lo)
        value = np.ndarray(tuple(row['shape']), dtype=np.dtype(row['dtype']),
                           buffer=self._backing, offset=offset, order=order)
        value.flags.writeable = False
        row['sha256'] = digest.hexdigest()
        original_storage._set(owner, path, value)
        del source, flat, value
        self._layout.append(row)
        self._next_offset = stop_offset
        self.stats['complete_arrays_mapped'] += 1
        self.stats['mapped_logical_array_bytes'] += row['nbytes']
        self._after_array_replacement(row['nbytes'])

    def map_elimination(self, item, level_index, item_index):
        if self.stats['original_QR_constructor_returned']:
            raise RuntimeError('A completed constructor cannot acquire an additional record')
        if self.stats['complete_records_mapped'] >= self.m-2:
            raise RuntimeError('No original elimination record may be duplicated')
        if self._inventory:
            previous = self._inventory[-1]
            expected = ((level_index == previous['level_index']
                         and item_index == previous['item_index']+1)
                        or (level_index == previous['level_index']+1 and item_index == 0))
            if not expected:
                raise RuntimeError('Original complete elimination traversal was not preserved')
        elif (level_index, item_index) != (0, 0):
            raise RuntimeError('The first original record must be the first level/pair')
        if not 0 <= item.left < item.middle < item.right < self.m:
            raise ValueError('The complete original elimination nodes are invalid')
        shapes = {'householder': (2*self.n, self.n), 'tau': (self.n,),
                  'pivot': (self.n,), 'top': (self.n, 2*self.n+self.k)}
        first = len(self._layout)
        for field in FIELDS:
            self._map_array(item, (field,), ('levels', level_index, item_index, field),
                            shapes[field], integer=field == 'pivot')
        self._inventory.append(dict(level_index=level_index, item_index=item_index,
            left=item.left, middle=item.middle, right=item.right,
            first_layout_index=first, complete_arrays=4))
        self.stats['complete_records_mapped'] += 1
        count = self.stats['complete_records_mapped']
        if count % 64 == 0 or count == self.m-2:
            self._record('complete_elimination_records_persisted',
                complete_records_mapped=count, complete_arrays_mapped=len(self._layout),
                used_backing_bytes=self._next_offset,
                most_recent_nodes=[item.left, item.middle, item.right],
                observed_resources=reclamation.resources())

    def finish_after_original_constructor(self, factor):
        self.stats['original_QR_constructor_returned'] = True
        self._record('original_complete_QR_constructor_returned',
            complete_records_mapped=self.stats['complete_records_mapped'],
            original_QR_stats=dict(factor.stats), observed_resources=reclamation.resources())
        observed = 0
        for li, level in enumerate(factor.levels):
            for ii, item in enumerate(level):
                if item is None:
                    continue
                if observed >= len(self._inventory):
                    raise RuntimeError('An original complete elimination record was not mapped')
                inventory = self._inventory[observed]
                if (li, ii, item.left, item.middle, item.right) != (
                        inventory['level_index'], inventory['item_index'],
                        inventory['left'], inventory['middle'], inventory['right']):
                    raise RuntimeError('The original complete elimination inventory changed')
                for field in FIELDS:
                    array = getattr(item, field)
                    if array.flags.writeable or not np.shares_memory(array, self._backing):
                        raise RuntimeError('An original complete factor array escaped its checked backing')
                observed += 1
        if (observed != self.m-2 or self.stats['complete_records_mapped'] != self.m-2
                or factor.stats['internal_nodes_eliminated'] != self.m-2
                or len(self._layout) != 4*(self.m-2)):
            raise RuntimeError('All m-2 original complete elimination records are required')
        size = 2*self.n+self.k
        shapes = ((self.n+self.k, size), (size, size), (size,), (size,),
                  (size, size), (size,))
        for path, shape in zip(ENDPOINT_PATHS, shapes):
            self._map_array(factor, path, path, shape, integer=path == ('final_factor', 1))
        if len(self._layout) != 4*(self.m-2)+6:
            raise RuntimeError('The complete original endpoint-array inventory is incomplete')
        self._backing.flags.writeable = False
        self.stats.update(complete_arrays_mapped=len(self._layout),
            backing_file=str(self.path), manifest_file=str(self.manifest_path),
            used_backing_bytes=self._next_offset,
            allocated_disk_bytes=self.path.stat().st_blocks*512,
            complete_record_inventory_verified=True,
            complete_endpoint_inventory_verified=True,
            original_block_constructor_sha256=_ORIGINAL_SHA,
            storage_hook_constructor_sha256=_INCREMENTAL_SHA,
            original_recursive_floating_statements_retained_verbatim=True,
            original_source_hashes={str(p): h for p, h in reclamation.EXPECTED.items()},
            this_entry_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        self._finish_reclamation()
        manifest = dict(scope=__doc__, arrays=self._layout,
            complete_elimination_inventory=self._inventory,
            allocated_file_bytes=len(self._backing), used_file_bytes=self._next_offset,
            complete_record_inventory_verified=True,
            complete_endpoint_inventory_verified=True,
            actual_statistics=dict(self.stats))
        with self.manifest_path.open('x') as stream:
            stream.write(json.dumps(manifest, indent=2, allow_nan=False)+'\n')
            stream.flush()
            os.fsync(stream.fileno())
        self.stats['manifest_sha256'] = hashlib.sha256(self.manifest_path.read_bytes()).hexdigest()


_ORIGINAL = mapped._MAPPED_CONSTRUCTOR
_ANCHOR = "            self.stats['internal_nodes_eliminated'] += 1\n"
_ADDITIONS = (
    '            self._complete_store.map_elimination(level[-1], len(self.levels), len(level)-1)\n'
    '            edges[i] = edges[i+1] = None\n')
if _ORIGINAL.count(_ANCHOR) != 1:
    raise RuntimeError('The frozen post-copy complete elimination point changed')
_INCREMENTAL = _ORIGINAL.replace(_ANCHOR, _ANCHOR+_ADDITIONS)
if _INCREMENTAL.replace(_ADDITIONS, '') != _ORIGINAL:
    raise RuntimeError('Original complete QR arithmetic was not retained verbatim')
_ORIGINAL_SHA = hashlib.sha256(_ORIGINAL.encode()).hexdigest()
_INCREMENTAL_SHA = hashlib.sha256(_INCREMENTAL.encode()).hexdigest()
_NAMESPACE = dict(mapped._CONSTRUCTOR_NAMESPACE)
exec(compile(_INCREMENTAL, '<complete-QR-record-storage-after-original-copies>', 'exec'), _NAMESPACE)
_CONSTRUCTOR = _NAMESPACE['__init__']


class IncrementallyMappedBlockQR(mapped.BeforeQRMappedBlockQR):
    def __init__(self, matrix, n, m, k, *, storage_directory,
                 disk_margin_bytes=512*MIB, chunk_bytes=8*MIB,
                 refinement=2, before_factorization=None):
        directory = Path(storage_directory).resolve()
        bound = full_backing_upper_bound(n, m, k)
        if not directory.is_dir():
            raise FileNotFoundError('The original caller must own the scratch-storage directory')
        if shutil.disk_usage(directory).free < (
                bound['total_backing_and_manifest_upper_bytes']+disk_margin_bytes):
            raise MemoryError('Scratch cannot hold the complete CSR, all records and unchanged disk margin')
        self._complete_csr_store = reclamation.ReclaimedCompleteCSRBeforeQRStore(
            self, matrix, n, m, k, directory,
            disk_margin_bytes=disk_margin_bytes, chunk_bytes=chunk_bytes,
            before_factorization=before_factorization)
        self._complete_store = IncrementalFactorStore(self, n, m, k, directory,
            disk_margin_bytes=disk_margin_bytes, chunk_bytes=chunk_bytes)
        had_prune = 'prune' in matrix.__dict__
        previous_prune = matrix.__dict__.get('prune')
        matrix.prune = mapped._instance_view_prune(matrix, self._complete_csr_store)
        try:
            _CONSTRUCTOR(self, matrix, n, m, k, refinement=refinement)
        finally:
            if had_prune:
                matrix.prune = previous_prune
            else:
                del matrix.prune
        if self.matrix is not matrix:
            raise RuntimeError('The original complete CSR object was replaced')
        self._complete_csr_store.stats.update(
            original_constructor_sha256=_ORIGINAL_SHA,
            storage_callback_constructor_sha256=_INCREMENTAL_SHA,
            original_CSR_instance_prune_restored=True,
            original_complete_record_map_before_next_QR_pair=True,
            consumed_edge_references_released_only_after_all_original_copies=True,
            after_original_complete_QR_return=mapped.process_memory())
        self._complete_csr_store.discard_after_solve()
        self._complete_store.finish_after_original_constructor(self)
        self._complete_csr_store.stats['after_both_complete_stores'] = mapped.process_memory()
        self._complete_csr_store._write_manifest()


def static_sizes(n, m, k):
    edge = 8*n*(2*n+k)
    record = 8*(4*n*n+n*k)+12*n
    count = m-1
    return dict(n=n, nodes=m, parameters=k,
        one_edge_bytes=edge, one_record_with_int32_pivot_bytes=record,
        complete_initial_edge_bytes=count*edge,
        all_persistent_elimination_factor_bytes=(m-2)*record,
        old_first_level_main_live_array_bytes=(count+count//2)*edge+(count//2)*record,
        incremental_main_live_edge_bytes=count*edge,
        add_constant_pair_arrays_LAPACK_CSR_baseline_file_cache_and_allocator_separately=True,
        these_numbers_are_not_process_RSS_or_an_actual_run=True)


def description():
    return dict(scope=__doc__, source_preparation_only=True,
        original_block_constructor_sha256=_ORIGINAL_SHA,
        new_storage_hook_constructor_sha256=_INCREMENTAL_SHA,
        two_inserted_storage_statements_only=(_INCREMENTAL.replace(_ADDITIONS, '') == _ORIGINAL),
        original_solve_method_identical=(IncrementallyMappedBlockQR.solve
                                       is mapped.BeforeQRMappedBlockQR.solve),
        original_QR_apply_solve_residual_methods_identical=all(
            getattr(IncrementallyMappedBlockQR, name) is getattr(mapped.BeforeQRMappedBlockQR, name)
            for name in ('_apply', '_solve', '_absolute_blocks', '_absolute_matvec',
                         '_absolute_row_sum_max')),
        records_mapped_after_original_top_and_remaining_edge_copies=True,
        consumed_edges_cleared_after_their_last_original_QR_use=True,
        full_original_CSR_rows_parameters_and_endpoint_preserved=True,
        record_inventory_required='exactly m-2 records, four complete arrays each, six endpoint arrays',
        storage_cleanup_uses_original_complete_qr_directory_contract=True,
        extra_observation_journal_outside_backing_store=True,
        original_resource_gates_must_be_kept_by_caller=True,
        use_this_module_full_backing_upper_bound_for_its_additional_capacity=True,
        factor_backing_preallocation_does_not_mean_constructor_return=True,
        matrix_or_BVP_or_positive_scientific_run_executed=False,
        static_sizes_at_1185_nodes=[static_sizes(3*k+1, 1185, k) for k in (32, 40, 48)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe', action='store_true',
                        help='Print the source/storage contract and static dimensions without a matrix run.')
    options = parser.parse_args()
    if not options.describe:
        parser.error('This is a drop-in storage component; use --describe or --help.')
    print(json.dumps(description(), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
