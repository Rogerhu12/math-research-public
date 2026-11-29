#!/usr/bin/env python3
"""Borrow one actual, fully stored postprune Jacobian at its identical state.

Preparation reads only source/metadata and the complete small nodal archives.
The first original pre-J checkpoint and resource gate must really return before
the effective CSR arrays are mapped read-only and their complete producer hashes
are checked.  The original full QR constructor and solve code objects remain.
The already executed zero compaction is not relabelled as a new execution: its
second call is an instance-only identity after verification that no stored zero
remains. Every later sys_jac call is the original complete assembly.

The old backing, layout, owner and candidate are never written or deleted. They
are borrowed from their explicit old root, receive no new-owner disk credit, and
remain included in the complete RAM/storage budget. No accepted field, current
Jacobian at another state, inverse theorem or completed BVP is inferred here.
"""
import argparse
import hashlib
import inspect
import json
import mmap
import os
from pathlib import Path
import sys
import time
from types import FunctionType
import weakref

import numpy as np
from scipy.sparse import csr_matrix


HERE = Path(__file__).resolve().parent
DESIGN = HERE.parent / 'design'
TAIL = HERE.parent / 'tail'
sys.path[:0] = [str(HERE), str(DESIGN)]
EXPECTED = {
    HERE/'complete_streamed_csr_disk_policy_v2.py':
        'ef3c5344c1ccaebd22e895d7d5ecc2b1303831974648ce0166e019ba90e56576',
    HERE/'complete_streamed_csr_assembly.py':
        '242d00c55b68083611e49eabef7ec86c8a4f5128254a03b26e8a0c3121beaca3',
    DESIGN/'complete_csr_prefactor_mmap.py':
        '213957953e7f98be6b3a598a67feb4454120b9abded9fdda0423ee5fe5358b99',
    DESIGN/'prefix_complete_jacobian_event_driver.py':
        'b231215d60dacc791ea0be3b340569ca45ce7f903897c860efa1b5621e272c5a',
    DESIGN/'prefix_complete_jacobian_budget_driver.py':
        '3fa5cdd8df4615d66c244cedeb3966094c928a1ae53239c14a13863f276490f5',
    DESIGN/'prefix_complete_jacobian_integral_driver.py':
        'ef4906f66d024aefcabce211d2d4ba5333e64dd3fe99b0e638957401fe89dbad',
    TAIL/'prefix_tmpfs_complete_jacobian_driver.py':
        '469f271cb36fa10b2d33940a961f6b925d58378b21495a7fa194e87fbfc0e179',
    TAIL/'prefix_tmpfs_post_qr_phase_driver.py':
        'f3ebb4936ef1cbcce2b1647a49e739436a569dd3ba1461244fe602b1181d5dda',
}


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024*1024), b''):
            digest.update(block)
    return digest.hexdigest()


for _path, _digest in EXPECTED.items():
    if sha(_path) != _digest:
        raise ValueError('The frozen same-state replay dependency changed: '+str(_path))
import complete_streamed_csr_disk_policy_v2 as assembly

mapped = assembly.mapped
MIB, PAGE = assembly.MIB, assembly.PAGE
CHUNK = 8*MIB
FIELD_NAMES = ('x', 'y', 'p', 'pscale')
_MATRIX_ATTRIBUTE = '_held10_verified_retained_postprune_store'
_BUDGET_NAME = '_held10_retained_complete_first_sys_jac'


def reference(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def verify_reference(value):
    path = Path(value['path'])
    if path.is_symlink() or not path.is_file():
        raise ValueError('A literal regular evidence file is required: '+str(path))
    if path.resolve() != path or sha(path) != value['sha256']:
        raise ValueError('A referenced actual evidence file differs: '+str(path))
    if 'bytes' in value and path.stat().st_size != value['bytes']:
        raise ValueError('A referenced actual evidence length differs: '+str(path))
    return path


def array_binding(array):
    value = np.asarray(array)
    return dict(shape=list(value.shape), dtype=value.dtype.str,
        sha256_C_order_bytes=hashlib.sha256(value.tobytes(order='C')).hexdigest())


def require_array(array, binding, name):
    value = np.asarray(array)
    if value.dtype != np.dtype('<f8') or not np.all(np.isfinite(value)):
        raise ValueError('A complete finite binary64 nodal field is required: '+name)
    if array_binding(value) != binding:
        raise ValueError('A complete same-coordinate nodal field differs: '+name)


def read_fields(path, bindings):
    with np.load(path, allow_pickle=False) as saved:
        if not all(name in saved.files for name in FIELD_NAMES):
            raise ValueError('All original nodal and parameter-scale fields are required')
        values = {name: np.array(saved[name], copy=True) for name in FIELD_NAMES}
    for name, value in values.items():
        require_array(value, bindings[name], name)
    x = values['x']
    if x.ndim != 1 or not np.all(np.diff(x) > 0):
        raise ValueError('The complete actual radial grid must be strictly increasing')
    require_array(np.diff(x), bindings['h_equals_diff_x'], 'h_equals_diff_x')
    return values


def arguments(argv):
    """Read explicit options; values such as negative numbers are not options."""
    first = next((i for i, word in enumerate(argv) if word.startswith('--')), len(argv))
    result = {}
    cursor = first
    while cursor < len(argv):
        flag = argv[cursor]
        if flag == '--':
            cursor += 1
            continue
        if not flag.startswith('--') or flag in result:
            raise ValueError('Ambiguous actual command option: '+flag)
        cursor += 1
        values = []
        while cursor < len(argv) and not argv[cursor].startswith('--'):
            values.append(argv[cursor])
            cursor += 1
        result[flag] = values
    return result


PATH_OPTIONS = ('source-topic', 'short-bridge', 'profile', 'chart', 'port',
    'core-module', 'core-config', 'base-driver', 'material-integral-adapter')
FLOAT_OPTIONS = ('amplitude', 'warp-reference', 'tol', 'bc-tol', 'physical-bc-tol')
INT_OPTIONS = ('modes', 'angular', 'audit-angular', 'nodes', 'max-nodes', 'rhs-block')
FORBIDDEN_ADDITIONS = ('tail-config', 'restart-checkpoint', 'control-record',
    'probe-only', 'skip-audit', 'tail-warmup')


def scalar(options, name):
    value = options.get('--'+name)
    if value is None or len(value) != 1:
        raise ValueError('One explicit original option is required: --'+name)
    return value[0]


class RetainedPostpruneStore(mapped.CompleteCSRBeforeQRStore):
    """Readonly borrowed backing; the old store has no new deletion finalizer."""
    def __init__(self, replay, manifest, arrays, backing, validation):
        self.n, self.m, self.k = replay.dimensions
        self.directory = replay.backing_path.parent
        self.path = replay.backing_path
        self.manifest_path = replay.outdir/'retained-complete-CSR-consumption.json'
        self._backing = backing
        self._layout = arrays
        self._before_factorization = None
        self._matrix_weak = None
        self._adopted = False
        self._eliminate = None
        self._eliminate_calls = 0
        self._manifest_context = dict(scope=__doc__, replay_source=reference(__file__),
            candidate=replay.candidate_ref, old_layout=replay.candidate['manifest'],
            old_owner=replay.candidate['owner_file'],
            complete_storage_identity=replay.identity_ref,
            actual_first_state=validation, delegated_actual_argv=replay.actual_argv,
            complete_old_source_hashes=replay.candidate['actual_bound_source_and_input_hashes'],
            original_capacity_layout=manifest['arrays'],
            old_backing_borrowed_readonly=True, new_owner_disk_credit_bytes=0,
            old_backing_deletion_finalizer_installed=False,
            mathematical_acceptance_or_current_J_at_another_state_inferred=False)
        old = manifest['statistics']
        self.stats = dict(kind='verified_same_state_retained_postprune_complete_CSR',
            dimensions=dict(n=self.n, nodes=self.m, parameters=self.k),
            complete_CSR_object_preserved=True, planned_file_bytes=len(backing),
            logical_array_bytes=sum(row['nbytes'] for row in arrays),
            backing_file=str(self.path), manifest_file=str(self.manifest_path),
            old_immutable_layout_file=str(replay.layout_path),
            old_backing_allocated_disk_bytes=self.path.stat().st_blocks*512,
            new_backing_allocated_disk_bytes=0, new_owner_disk_credit_bytes=0,
            clean_page_release_calls=0, clean_page_release_advised_bytes=0,
            chunk_bytes=CHUNK, copying_chunks=0, complete_CSR_current_hashes_rechecked=True,
            post_original_zero_compaction_CSR_hashes=dict(validation['current_CSR_hashes']),
            post_original_zero_compaction_nnz=old['post_original_zero_compaction_nnz'],
            original_zero_compactions=1, historical_zero_compactions=1,
            zero_compactions_executed_in_this_process=0,
            mapped_arrays_readonly_after_original_prune=True,
            original_QR_arithmetic_changed=False, logical_bytes_are_not_an_RSS_credit=True,
            anonymous_complete_CSR_created=False, second_complete_CSR_copy_created=False,
            assembly_complete=True, actual_same_state_first_J_reused=True,
            original_SciPy_prune_sha256=old['original_SciPy_prune_sha256'],
            storage_only_view_prune_sha256=old['storage_only_view_prune_sha256'],
            after_readonly_mapping_and_complete_hashes=mapped.process_memory())

    def _write_manifest(self):
        if not self.manifest_path.parent.is_dir():
            raise FileNotFoundError('The new original numerical output must exist')
        report = dict(self._manifest_context, effective_arrays=self._layout,
            file_bytes=len(self._backing), statistics=self.stats)
        temporary = self.manifest_path.with_suffix('.json.tmp')
        with temporary.open('w') as stream:
            json.dump(report, stream, indent=2, allow_nan=False)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
        temporary.replace(self.manifest_path)

    def finish_original_prune(self, matrix):
        raise RuntimeError('The historical completed prune may not run a second time')

    def attach(self, matrix):
        self._matrix_weak = weakref.ref(matrix)
        setattr(matrix, _MATRIX_ATTRIBUTE, self)
        owner = weakref.ref(self)
        if 'eliminate_zeros' in matrix.__dict__:
            raise ValueError('The new borrowed CSR instance already has a method override')
        def verified_already_compacted():
            store = owner()
            if store is None:
                raise RuntimeError('The verified readonly CSR store was released prematurely')
            current = store._matrix_weak()
            if (current is None or store._eliminate_calls != 0 or not store._adopted
                    or current.eliminate_zeros is not store._eliminate):
                raise RuntimeError('Only the unique original constructor may consume the paid prune')
            store._eliminate_calls += 1
            store.stats.update(original_eliminate_zeros_call_consumed_as_verified_identity=True,
                reason='The complete effective data was hashed and checked to contain no zero',
                zero_compactions_executed_in_this_process=0)
            return None
        self._eliminate = verified_already_compacted
        matrix.eliminate_zeros = verified_already_compacted

    def before_recursive_QR(self, edges, endpoint):
        matrix = self._matrix_weak()
        if matrix is None or self._eliminate_calls != 1:
            raise RuntimeError('The unique original constructor did not consume the paid prune')
        if matrix.__dict__.get('eliminate_zeros') is not self._eliminate:
            raise RuntimeError('Another owner changed the borrowed CSR instance method')
        del matrix.eliminate_zeros
        del matrix
        self.stats['borrowed_CSR_eliminate_zeros_instance_override_restored'] = True
        return super().before_recursive_QR(edges, endpoint)


class Replay:
    """Strict preparation plus one first-J consumption; it owns no old files."""
    def __init__(self, candidate_path, storage_identity_path, actual_argv, outdir):
        self.candidate_ref = reference(candidate_path)
        self.identity_ref = reference(storage_identity_path)
        self.candidate = json.loads(Path(candidate_path).read_text())
        self.identity = json.loads(Path(storage_identity_path).read_text())
        self.actual_argv = [str(value) for value in actual_argv]
        self.outdir = Path(outdir).resolve()
        self._first_attempted = False
        self._consumed = False
        self._budget_installed = False
        self._adoption_installed = False
        c = self.candidate
        if (c.get('kind') != 'unaccepted_complete_CSR_retained_after_actual_join_pending_validation'
                or c.get('safe_for_reuse') is not False or c.get('accepted_BVP') is not False
                or c.get('scientific_acceptance_inferred') is not False
                or c.get('owned_session_cleanup', {}).get('remaining_live_members') != 0
                or c.get('owned_session_cleanup', {}).get('returncode') != c.get('actual_returncode')):
            raise ValueError('Require the genuine unaccepted candidate after actual child join')
        self.old_outdir = Path(c['actual_child_outdir']).resolve(strict=True)
        if self.outdir == self.old_outdir or self.outdir.is_relative_to(self.old_outdir):
            raise ValueError('The new output may not overwrite or live inside the old owner')
        self.layout_path = verify_reference(c['manifest'])
        self.backing_path = Path(c['backing_file'])
        self._small_evidence = [self.candidate_ref, self.identity_ref]
        for key in ('owner_file', 'manifest', 'complete_assembly_trace',
                    'actual_pre_J_metadata', 'actual_pre_J_checkpoint'):
            verify_reference(c[key])
            self._small_evidence.append(c[key])
        manifest = json.loads(self.layout_path.read_text())
        if manifest != c['actual_manifest']:
            raise ValueError('The actual unchanged full layout differs from the candidate')
        owner_path = Path(c['owner_file']['path'])
        owner = json.loads(owner_path.read_text())
        if (owner != c['owner'] or owner.get('kind') != assembly.original_assembly.OWNER_KIND
                or owner.get('entry_sha256') != EXPECTED[HERE/'complete_streamed_csr_disk_policy_v2.py']
                or Path(owner['actual_child_outdir']).resolve() != self.old_outdir):
            raise ValueError('The genuine original complete-CSR owner/source differs')
        root = self.old_outdir/assembly.original_assembly.ROOT_NAME
        if (owner_path.parent != root or self.layout_path.parent.parent != root
                or self.layout_path.parent != Path(c['surviving_directory'])
                or not self.layout_path.parent.name.startswith(assembly.original_assembly.PREFIX)
                or self.backing_path != self.layout_path.parent/'all-arrays.bin'
                or self.backing_path.is_symlink() or not self.backing_path.is_file()):
            raise ValueError('The retained file is not the exact original owned backing')
        if self.backing_path.stat().st_size != c['actual_backing_file_bytes']:
            raise ValueError('The complete original backing length changed')
        self._backing_stat = self._stat_identity()
        statistics = manifest['statistics']
        dims = statistics['dimensions']
        self.dimensions = (dims['n'], dims['nodes'], dims['parameters'])
        if any(type(value) is not int for value in self.dimensions):
            raise ValueError('Literal full integer dimensions are required')
        self.n, self.m, self.k = self.dimensions
        self.bound = assembly.storage_bound(*self.dimensions)
        truth = ('assembly_complete', 'complete_final_arrays_bound_to_same_CSR',
            'complete_original_middle_parameter_update_retained',
            'original_full_width_endpoint_rows_written',
            'original_block_formula_operation_order_preserved',
            'original_parameter_middle_update_preserved',
            'mapped_arrays_readonly_after_original_prune')
        if (not all(statistics.get(key) is True for key in truth)
                or statistics.get('original_zero_compactions') != 1
                or statistics.get('complete_intervals_written') != self.m-1
                or statistics.get('original_QR_arithmetic_changed') is not False
                or statistics.get('source_sha256') != EXPECTED[HERE/'complete_streamed_csr_disk_policy_v2.py']
                or statistics.get('assembly_algorithm_source_sha256') != EXPECTED[HERE/'complete_streamed_csr_assembly.py']
                or manifest['file_bytes'] != self.bound['preallocated_CSR_file_bytes']
                or manifest['file_bytes'] != c['actual_backing_file_bytes']):
            raise ValueError('The complete original assembly/prune contract is not established')
        self.nnz = statistics['post_original_zero_compaction_nnz']
        if type(self.nnz) is not int or not 0 <= self.nnz <= self.bound['complete_stored_entries']:
            raise ValueError('The effective postprune count is invalid')
        self._layout = self._validate_layout(manifest)
        self._expected_hashes = dict(statistics['post_original_zero_compaction_CSR_hashes'])
        if set(self._expected_hashes) != {'data', 'indices', 'indptr'}:
            raise ValueError('All three complete postprune hashes are required')
        rows = [json.loads(line) for line in Path(c['complete_assembly_trace']['path']).read_text().splitlines()]
        complete = [row for row in rows if row.get('event') == 'complete_CSR_assembly_return']
        old_checkpoint = json.loads(Path(c['actual_pre_J_metadata']['path']).read_text())
        if (old_checkpoint != c['actual_pre_J_record'] or not complete
                or complete[-1] != c['genuine_complete_assembly_receipt']
                or len(complete) != old_checkpoint['checkpoint_ordinal']):
            raise ValueError('The latest complete assembly is not bound to the latest nodal state')
        receipt = complete[-1]
        for key in ('dimensions', 'initial_CSR_hashes', 'planned_file_bytes', 'backing_file',
                    'manifest_file', 'source_sha256', 'assembly_algorithm_source_sha256',
                    'original_stacked_matmul_source_sha256'):
            if receipt.get(key) != statistics.get(key):
                raise ValueError('The complete assembly receipt/layout differs: '+key)
        if (receipt.get('assembly_complete') is not True
                or receipt.get('original_zero_compactions') != 0
                or old_checkpoint.get('before_full_J_assembly') is not True
                or old_checkpoint.get('accepted_bvp') is not False
                or (old_checkpoint['state_components'], old_checkpoint['nodes'],
                    old_checkpoint['parameters']) != self.dimensions):
            raise ValueError('Original complete assembly and pre-J roles differ')
        self._old_checkpoint = old_checkpoint
        self.bindings = c['complete_nodal_field_byte_bindings']
        expected_shapes = dict(x=[self.m], y=[self.n, self.m], p=[self.k],
                               pscale=[self.k-1], h_equals_diff_x=[self.m-1])
        if set(self.bindings) != set(expected_shapes):
            raise ValueError('The full original calculation-coordinate bindings are missing')
        for name, shape in expected_shapes.items():
            if self.bindings[name]['shape'] != shape or self.bindings[name]['dtype'] != '<f8':
                raise ValueError('The original complete nodal shape/dtype differs: '+name)
        self._validate_sources()
        self._validate_identity()
        self._validate_arguments()
        # These archives are small complete nodal states, not the retained CSR.
        old_fields = read_fields(c['actual_pre_J_checkpoint']['path'], self.bindings)
        new_fields = read_fields(self.identity['result']['path'], self.bindings)
        for name in FIELD_NAMES:
            if not new_fields[name].flags.c_contiguous:
                raise ValueError('The declared new literal storage must be C contiguous: '+name)
        del old_fields, new_fields
        self.preparation = dict(kind='retained_complete_postprune_CSR_metadata_preparation',
            source=reference(__file__), candidate=self.candidate_ref, identity=self.identity_ref,
            dimensions=dict(n=self.n, nodes=self.m, parameters=self.k),
            effective_postprune_entries=self.nnz,
            all_complete_nodal_C_byte_bindings_verified=True,
            original_bound_source_count=len(c['actual_bound_source_and_input_hashes']),
            complete_CSR_mapped_or_current_hashes_verified=False,
            numerical_output_created=False, model_RHS_J_BVP_called=False,
            old_backing_file_bytes=c['actual_backing_file_bytes'],
            old_root_is_explicit_borrowed_readonly_storage=True,
            old_bytes_credited_to_new_owner_disk_or_RAM=0)

    def _stat_identity(self):
        value = self.backing_path.stat()
        return (value.st_dev, value.st_ino, value.st_size, value.st_mtime_ns)

    def _validate_layout(self, manifest):
        capacity = self.bound['complete_stored_entries']
        index_dtype = self.bound['index_dtype']
        required = (('data', capacity, '<f8', self.nnz),
                    ('indices', capacity, index_dtype, self.nnz),
                    ('indptr', self.n*self.m+self.k+1, index_dtype, self.n*self.m+self.k+1))
        offset, result = 0, []
        if len(manifest['arrays']) != 3:
            raise ValueError('Exactly the three complete CSR arrays are required')
        for row, (name, length, dtype, effective) in zip(manifest['arrays'], required):
            nbytes = length*np.dtype(dtype).itemsize
            if (row['field'] != name or row['offset'] != offset or row['shape'] != [length]
                    or row['dtype'] != dtype or row['nbytes'] != nbytes):
                raise ValueError('The original complete page-aligned CSR layout differs: '+name)
            result.append(dict(field=name, offset=offset, shape=[effective], dtype=dtype,
                nbytes=effective*np.dtype(dtype).itemsize, original_capacity_shape=[length],
                original_capacity_bytes=nbytes))
            offset += assembly.original_storage._rounded(nbytes)
        if offset != manifest['file_bytes']:
            raise ValueError('The complete backing boundary differs')
        return result

    def _validate_sources(self):
        sources = self.candidate['actual_bound_source_and_input_hashes']
        if not isinstance(sources, dict) or not sources:
            raise ValueError('The actual original scientific source/input identities are required')
        for path, digest in sources.items():
            verify_reference(dict(path=path, sha256=digest))
        for path, digest in self._old_checkpoint['original_source_hashes'].items():
            if sources.get(path) != digest:
                raise ValueError('A pre-J mathematical source is missing from the actual command binding')

    def _validate_identity(self):
        identity = self.identity
        if (identity.get('kind') != 'complete_literal_nodal_C_order_storage_only_copy'
                or identity.get('any_node_state_parameter_rescaled_or_recomputed') is not False
                or identity.get('original_saved_cubic_and_physical_files_not_modified') is not True
                or identity.get('accepted_BVP') is not False
                or identity.get('source_candidate') != dict(path=self.candidate_ref['path'],
                                                            sha256=self.candidate_ref['sha256'])):
            raise ValueError('Require the genuine complete C-order storage-only identity')
        if identity['source'] != self.candidate['actual_pre_J_checkpoint']:
            raise ValueError('The storage copy did not start at the actual retained-J state')
        for ref in (identity['source'], identity['result'], identity['utility_source'],
                    identity['utility_original_preparation_source']):
            verify_reference(ref)
            self._small_evidence.append(ref)
        for name in FIELD_NAMES:
            saved = identity['complete_fields'][name]
            target = self.bindings[name]
            if (saved['shape'] != target['shape'] or saved['dtype'] != target['dtype']
                    or saved['C_order_byte_sha256'] != target['sha256_C_order_bytes']
                    or saved.get('all_values_bitwise_equal') is not True):
                raise ValueError('The literal storage copy lacks a complete field identity: '+name)

    def _validate_arguments(self):
        if (len(self.actual_argv) < 3 or self.actual_argv[1] != '-u'
                or Path(self.actual_argv[2]).resolve() != DESIGN/'prefix_complete_jacobian_integral_driver.py'):
            raise ValueError('actual_argv must be the explicit delegated original integral CLI')
        old, new = arguments(self.candidate['actual_command']), arguments(self.actual_argv)
        for name in PATH_OPTIONS:
            if Path(scalar(old, name)).resolve() != Path(scalar(new, name)).resolve():
                raise ValueError('The original full mathematical/source argument differs: '+name)
        for name in FLOAT_OPTIONS:
            a, b = float(scalar(old, name)), float(scalar(new, name))
            if not np.isfinite(a) or a.hex() != b.hex():
                raise ValueError('The original complete scalar argument differs: '+name)
        for name in INT_OPTIONS:
            if int(scalar(old, name)) != int(scalar(new, name)):
                raise ValueError('The original complete integer argument differs: '+name)
        if scalar(old, 'material-integral-adapter-sha256') != scalar(new, 'material-integral-adapter-sha256'):
            raise ValueError('The actual integral-storage source identity differs')
        for name in FORBIDDEN_ADDITIONS:
            if '--'+name in old or '--'+name in new:
                raise ValueError('This narrow retained design entry does not change original model modes: '+name)
        if int(scalar(new, 'modes')) != self.k or self.n != 3*self.k+1:
            raise ValueError('The source mode and complete state/parameter dimensions differ')
        expected_restart = Path(self.identity['result']['path']).resolve()
        for name in ('raw-restart', 'literal-nodal-restart'):
            if Path(scalar(new, name)).resolve() != expected_restart:
                raise ValueError('Both actual restart arguments must use the verified complete storage copy')
        if Path(scalar(new, 'outdir')).resolve() != self.outdir:
            raise ValueError('The actual new output argument differs')

    def _verify_current_state(self, n, m, k, x, h, y, p, out, checkpoint):
        if (n, m, k) != self.dimensions or Path(out).resolve() != self.outdir:
            raise ValueError('The first original Jacobian is not at the retained full dimensions/output')
        for name, value in (('x', x), ('h_equals_diff_x', h), ('y', y), ('p', p)):
            require_array(value, self.bindings[name], name)
        metadata_path = self.outdir/'latest-unaccepted-nodal-checkpoint.json'
        current = json.loads(metadata_path.read_text())
        if (current != checkpoint or current.get('accepted_bvp') is not False
                or current.get('before_full_J_assembly') is not True
                or (current['state_components'], current['nodes'], current['parameters']) != self.dimensions):
            raise ValueError('The actual original full pre-J checkpoint was not returned')
        input_file = self.outdir/current['file']
        if input_file.parent != self.outdir or sha(input_file) != current['sha256']:
            raise ValueError('The complete actual new pre-J nodal file differs')
        values = read_fields(input_file, self.bindings)
        del values
        # Parameter-scale and all old physical-source identities are unchanged;
        # only the exact byte-equal restart archive path is legitimately new.
        old_restart = self.candidate['actual_pre_J_record']['original_source_hashes']
        old_initial = scalar(arguments(self.candidate['actual_command']), 'raw-restart')
        new_initial = self.identity['result']['path']
        expected_sources = dict(old_restart)
        expected_sources.pop(old_initial)
        expected_sources[new_initial] = self.identity['result']['sha256']
        if current['original_source_hashes'] != expected_sources:
            raise ValueError('The actual current pre-J source/parameter-coordinate binding differs')
        gate_path = self.outdir/'latest-complete-prefactor-storage-budget.json'
        gate = json.loads(gate_path.read_text())
        estimate = gate.get('estimate', {})
        if (gate.get('allowed') is not True or gate.get('checkpoint') != current
                or (estimate.get('n'), estimate.get('nodes'), estimate.get('parameters')) != self.dimensions):
            raise ValueError('The actual unchanged complete current-mesh budget must precede reuse')
        for ref in self._small_evidence:
            verify_reference(ref)
        self._validate_sources()
        if self._stat_identity() != self._backing_stat:
            raise ValueError('The actual retained backing inode/size/mtime changed')
        return dict(current_pre_J_metadata=reference(metadata_path),
            current_complete_nodal_file=reference(input_file), actual_original_budget=reference(gate_path),
            all_x_y_p_pscale_h_C_bytes_same=True,
            actual_original_resource_gate_allowed=True,
            actual_original_source_dictionary_same_except_byte_equal_restart_archive=True,
            old_midpoint_RHS_or_BC_bytes_not_saved_and_not_fabricated=True,
            same_state_operator_comes_from_the_actual_prior_complete_assembly=True)

    def _load_verified_matrix(self, validation):
        started = time.monotonic()
        stat_before = self._stat_identity()
        backing = np.memmap(self.backing_path, mode='r', dtype=np.uint8,
                            shape=(self.candidate['actual_backing_file_bytes'],))
        arrays, hashes = {}, {}
        total = self.n*self.m+self.k
        previous_pointer = None
        for row in self._layout:
            name = row['field']
            array = np.ndarray(tuple(row['shape']), dtype=np.dtype(row['dtype']),
                               buffer=backing, offset=row['offset'])
            if array.flags.writeable:
                raise RuntimeError('The old scientific backing must be mapped read-only')
            digest = hashlib.sha256()
            count = max(1, CHUNK//array.dtype.itemsize)
            for first in range(0, len(array), count):
                stop = min(len(array), first+count)
                chunk = array[first:stop]
                digest.update(memoryview(chunk).cast('B'))
                if name == 'data' and (not np.all(np.isfinite(chunk)) or np.any(chunk == 0)):
                    raise ValueError('The complete postprune data must be finite and contain no stored zero')
                if name == 'indices' and (np.any(chunk < 0) or np.any(chunk >= total)):
                    raise ValueError('The complete retained column indices are invalid')
                if name == 'indptr':
                    if (np.any(np.diff(chunk) < 0) or np.any(chunk < 0) or np.any(chunk > self.nnz)
                            or (previous_pointer is not None and chunk[0] < previous_pointer)):
                        raise ValueError('The complete retained row pointer is invalid')
                    previous_pointer = int(chunk[-1])
                lo = (row['offset']+first*array.dtype.itemsize)//PAGE*PAGE
                hi = min(len(backing), assembly.original_storage._rounded(
                    row['offset']+stop*array.dtype.itemsize))
                backing._mmap.madvise(mmap.MADV_DONTNEED, lo, hi-lo)
                del chunk
            hashes[name] = digest.hexdigest()
            if hashes[name] != self._expected_hashes[name]:
                raise ValueError('The complete current effective postprune hash differs: '+name)
            arrays[name] = array
        if int(arrays['indptr'][0]) != 0 or int(arrays['indptr'][-1]) != self.nnz:
            raise ValueError('The complete retained row pointer endpoints differ')
        if stat_before != self._stat_identity() or stat_before != self._backing_stat:
            raise ValueError('The old backing changed during full readonly verification')
        validation.update(current_CSR_hashes=hashes, all_current_postprune_arrays_hashed=True,
            complete_effective_data_contains_no_stored_zero=True,
            complete_effective_data_finite=True, mapped_readonly=True,
            complete_original_full_rows_and_parameter_columns_retained=True,
            verification_seconds=time.monotonic()-started,
            historical_prune_execution_count=1, new_prune_execution_count=0)
        # Construct no full duplicate. The empty indptr is only O(total rows).
        # Avoid csr_matrix((data,indices,indptr)): its prune may copy a large
        # mapped view whose base owns the capacity and all three arrays.
        matrix = csr_matrix((total, total), dtype=np.float64)
        for name, value in arrays.items():
            setattr(matrix, name, value)
        matrix.has_sorted_indices = True
        matrix.has_canonical_format = True
        if matrix.nnz != self.nnz or any(not np.shares_memory(getattr(matrix, name), backing)
                                        for name in arrays):
            raise RuntimeError('The complete original readonly arrays were not attached without copying')
        store = RetainedPostpruneStore(self, self.candidate['actual_manifest'],
                                      self._layout, backing, validation)
        store.attach(matrix)
        store._discard(0, len(backing))
        store._write_manifest()
        self._store_weak = weakref.ref(store)
        return matrix

    def first_jac(self, original_sys_jac, n, m, k, x, h, y, p, ym, f, fm, bc0, out, checkpoint):
        if self._consumed:
            return original_sys_jac(y, p, ym, f, fm, bc0)
        if self._first_attempted or not self._adoption_installed:
            raise RuntimeError('The unique first-J replay must have its owned adoption hook')
        self._first_attempted = True
        validation = self._verify_current_state(n, m, k, x, h, y, p, out, checkpoint)
        matrix = self._load_verified_matrix(validation)
        self._consumed = True
        return matrix

    def install_budget_event(self, event_module):
        if self._budget_installed or sha(event_module.__file__) != EXPECTED[DESIGN/'prefix_complete_jacobian_event_driver.py']:
            raise ValueError('Require the unique frozen original event adapter object')
        namespace = event_module.budget_driver.__dict__
        if _BUDGET_NAME in namespace:
            raise RuntimeError('Another owner installed a retained first-J callback')
        previous = event_module.derive_event_main
        installed_call = self.first_jac
        old = '                    matrix=sys_jac(y,p,ym,f,fm,bc0)\n'
        new = ('                    matrix='+_BUDGET_NAME+
               '(sys_jac,n,m,k,x,h,y,p,ym,f,fm,bc0,out,checkpoint)\n')
        state = dict(kind='same_state_first_sys_jac_after_original_gate_adapter',
            source=reference(__file__), installed=True, restored=False,
            original_budget_and_nodal_gate_statements_changed=False,
            later_sys_jac_calls_original=True, exact_change=dict(before=old, after=new))
        def derived():
            before, after, record = previous()
            if after.count(old) != 1:
                raise ValueError('The exact post-budget original complete sys_jac anchor changed')
            adjusted = after.replace(old, new)
            if adjusted.replace(new, old) != after:
                raise ValueError('An undeclared original main change was introduced')
            record = dict(record)
            record.update(executed_main_sha256=hashlib.sha256(adjusted.encode()).hexdigest(),
                exact_changes=[*record['exact_changes'], dict(before=old, after=new)],
                numerical_calls_or_arithmetic_or_acceptance_changed=True,
                numerical_call_change_is_only_strict_first_same_state_saved_J=True,
                original_operator_arithmetic_and_acceptance_changed=False,
                first_J_replay_adapter=state)
            state['actual_derived_main_sha256'] = record['executed_main_sha256']
            return before, adjusted, record
        namespace[_BUDGET_NAME] = installed_call
        event_module.derive_event_main = derived
        self._budget_installed = True
        def restore():
            if (event_module.derive_event_main is not derived
                    or namespace.get(_BUDGET_NAME) is not installed_call):
                raise RuntimeError('Another owner changed the retained first-J hooks')
            event_module.derive_event_main = previous
            del namespace[_BUDGET_NAME]
            self._budget_installed = False
            state.update(restored=True, first_state_attempted=self._first_attempted,
                         full_retained_CSR_consumed=self._consumed)
        return state, restore

    def install_adoption(self, actual_assembly):
        if self._adoption_installed or actual_assembly is not assembly:
            raise ValueError('The exact full-J assembly module must be shared')
        constructor = assembly.AdoptedBeforeQRMappedBlockQR.__init__
        if constructor.__code__ is not mapped.BeforeQRMappedBlockQR.__init__.__code__:
            raise RuntimeError('The complete original QR constructor code object changed')
        namespace = constructor.__globals__
        original_callback = namespace['CompleteCSRBeforeQRStore']
        freevars = original_callback.__code__.co_freevars
        if freevars.count('old_adopt') != 1 or not original_callback.__closure__:
            raise RuntimeError('Install after the real original tmpfs adoption boundary hook')
        index = freevars.index('old_adopt')
        old_adopt = original_callback.__closure__[index].cell_contents
        if old_adopt is not assembly.adopt_store_for_before_qr:
            raise RuntimeError('The original tmpfs callback does not delegate the frozen complete adopter')
        def dispatch(owner, matrix, n, m, k, directory, **kwargs):
            store = getattr(matrix, _MATRIX_ATTRIBUTE, None)
            if store is None:
                return old_adopt(owner, matrix, n, m, k, directory, **kwargs)
            if (not isinstance(store, RetainedPostpruneStore) or store._matrix_weak() is not matrix
                    or self._store_weak() is not store or store._adopted
                    or (n, m, k) != self.dimensions
                    or Path(directory).resolve() != self.outdir/'mapped-factor-storage'):
                raise ValueError('The retained complete CSR/adopter identity differs')
            margin = kwargs.get('disk_margin_bytes', 512*MIB)
            chunk = kwargs.get('chunk_bytes', 8*MIB)
            callback = kwargs.get('before_factorization')
            if margin < assembly.MINIMUM_DISK_SPARE or chunk < PAGE or chunk % PAGE or not callable(callback):
                raise ValueError('Retain the actual original storage margin and recursive QR gate')
            if any(getattr(matrix, name).flags.writeable for name in ('data', 'indices', 'indptr')):
                raise RuntimeError('The borrowed complete postprune CSR became writable')
            store._adopted = True
            store._before_factorization = callback
            store.stats.update(adopted_before_original_QR=True,
                original_complete_QR_constructor_code_object_preserved=True,
                actual_factor_mapping_directory=str(Path(directory).resolve()),
                actual_disk_margin_bytes=margin, old_CSR_bytes_credited_to_new_root=0,
                original_tmpfs_recursive_gate_callback_preserved=True)
            store._write_manifest()
            return store
        def cell(value):
            return (lambda: value).__closure__[0]
        closure = list(original_callback.__closure__)
        closure[index] = cell(dispatch)
        installed = FunctionType(original_callback.__code__, original_callback.__globals__,
            original_callback.__name__, original_callback.__defaults__, tuple(closure))
        installed.__kwdefaults__ = dict(original_callback.__kwdefaults__ or {})
        if installed.__code__ is not original_callback.__code__:
            raise RuntimeError('The original tmpfs gate body changed')
        namespace['CompleteCSRBeforeQRStore'] = installed
        self._adoption_installed = True
        def restore():
            if namespace.get('CompleteCSRBeforeQRStore') is not installed:
                raise RuntimeError('Another owner changed the retained adoption hook')
            namespace['CompleteCSRBeforeQRStore'] = original_callback
            self._adoption_installed = False
        return restore


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe', action='store_true')
    args = parser.parse_args()
    if not args.describe:
        parser.error('Use --describe or the explicit Replay API from an owned original entry.')
    print(json.dumps(dict(scope=__doc__, source=reference(__file__),
        API='Replay(candidate_path,storage_identity_path,delegated_actual_argv,outdir)',
        preparation_creates_no_output_or_large_CSR=True,
        full_current_hashes_checked_only_after_original_pre_J_gate=True,
        one_historical_prune_no_new_prune=True, old_files_written_or_deleted=False,
        original_QR_constructor_code_object_retained=True,
        dependencies={str(path): digest for path, digest in EXPECTED.items()}), indent=2))


if __name__ == '__main__':
    main()
