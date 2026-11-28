#!/usr/bin/env python3
"""Explicit smaller engineering disk spare for the complete stored solver.

This independent policy permits a caller-justified spare of at least 128 MiB.
The defaults remain 512 MiB: a caller must pass its current, possibly larger,
per-mesh bound explicitly. Real free-space reads, complete preallocation,
every state/parameter/endpoint entry, copy checks, original QR arithmetic,
partial-array lifetime, and the scientific acceptance gates are unchanged.
This module does not claim that 128 MiB covers an unbounded execution log.
The caller must bound the remaining writes and recheck the next mesh.

The original small-matrix storage comparison remains evidence for the same
arithmetic bodies; this entry only prepares an explicit engineering policy.
It constructs no scientific matrix and solves no BVP when run as a CLI.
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
DESIGN = HERE.parent / 'design'
sys.path[:0] = [str(HERE), str(DESIGN)]
import complete_streamed_csr_assembly as original_assembly
import complete_mapped_jacobian_partials as original_partials

reclamation = original_assembly.reclamation
mapped = original_assembly.mapped
original_storage = original_assembly.original_storage
MIB, PAGE = original_storage.MIB, original_storage.PAGE
MINIMUM_DISK_SPARE = 128 * MIB
ORIGINAL_MINIMUM_DISK_SPARE = 512 * MIB

EXPECTED = {
    HERE / 'complete_streamed_csr_assembly.py':
        '242d00c55b68083611e49eabef7ec86c8a4f5128254a03b26e8a0c3121beaca3',
    DESIGN / 'complete_mapped_jacobian_partials.py':
        '1ce67cd198331e84d0d7ea434fe1b30027f5c144fb5be90ab6c1af1d38c3e2f3',
    HERE / 'complete_mapped_storage_reclamation_v3.py':
        '2dac1ddb506c7065c8f53c29e407b53ca797a298c2cc59dbb274b95cbfdf9f06',
    DESIGN / 'complete_factor_mmap.py':
        '12c18e96f333b588c9e8ac8db423976d2210f36c705b40c467f144d9a06994eb',
    DESIGN / 'complete_csr_prefactor_mmap.py':
        '213957953e7f98be6b3a598a67feb4454120b9abded9fdda0423ee5fe5358b99',
    HERE.parent / 'block_qr_v2.py':
        'b008698a0959f472bea597c6fcd31246f3d61c1c41109212cc9256a322c1ebf8',
}
for _path, _expected in EXPECTED.items():
    if hashlib.sha256(_path.read_bytes()).hexdigest() != _expected:
        raise RuntimeError('Frozen full-storage dependency changed: ' + str(_path))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


SOURCE_TRANSFORMS = {}


def _code_clone(function, changes=None):
    """Same code object with explicit adapter globals; no numerical edits."""
    namespace = dict(function.__globals__)
    namespace.update(changes or {})
    result = FunctionType(function.__code__, namespace, function.__name__,
                          function.__defaults__, function.__closure__)
    result.__kwdefaults__ = dict(function.__kwdefaults__ or {})
    return result


def _source_clone(label, function, replacements, globals_changes=None):
    source = textwrap.dedent(inspect.getsource(function))
    adjusted = source
    for before, after in replacements:
        if adjusted.count(before) != 1:
            raise RuntimeError('Explicit storage-policy source anchor changed: ' + label)
        adjusted = adjusted.replace(before, after)
    # Reverse every declared change. No undeclared body edit is accepted.
    restored = adjusted
    for before, after in reversed(replacements):
        if restored.count(after) != 1:
            raise RuntimeError('The declared policy replacement is ambiguous: ' + label)
        restored = restored.replace(after, before)
    if restored != source:
        raise RuntimeError('An undeclared original-body change was introduced')
    namespace = dict(function.__globals__)
    namespace.update(globals_changes or {})
    exec(compile(adjusted, '<explicit-full-storage-disk-policy-' + label + '>', 'exec'), namespace)
    SOURCE_TRANSFORMS[label] = dict(
        original_function_source_sha256=hashlib.sha256(source.encode()).hexdigest(),
        adapted_function_source_sha256=hashlib.sha256(adjusted.encode()).hexdigest(),
        declared_replacements=[dict(before=a, after=b) for a, b in replacements],
        reverse_declared_changes_reproduces_original_source=True)
    return namespace[function.__name__]


_REGISTRY_INIT = _source_clone('partial_registry_guard',
    original_partials.CompletePartialRegistry.__init__, [
        ('if external_disk_bytes < 512*MIB:', 'if external_disk_bytes < 128*MIB:'),
        ("'At least 512MiB external scratch margin is required'",
         "'This explicit policy requires at least 128MiB external scratch margin'")])


class CompletePartialRegistry(original_partials.CompletePartialRegistry):
    __init__ = _REGISTRY_INIT
    # The original allocation body remains exact. Its provider provenance now
    # names this explicit policy, whose frozen numerical dependency is above.
    allocate = _code_clone(original_partials.CompletePartialRegistry.allocate,
                           {'__file__': __file__})


_ASSEMBLED_INIT = _source_clone('complete_CSR_guard',
    original_assembly.AssembledCSRStore.__init__, [
        ('if disk_margin_bytes < 512*MIB or', 'if disk_margin_bytes < 128*MIB or'),
        ("'Keep the original explicit margin and page-aligned copy/hash chunks'",
         "'Keep the explicit >=128MiB engineering spare and page-aligned chunks'")])
_ATTACH = _source_clone('CSR_provenance_only',
    original_assembly.AssembledCSRStore.attach_completed_matrix, [
        ('original_resource_and_scientific_gates_not_changed=True)',
         'original_resource_and_scientific_gates_not_changed=False,\n'
         '        original_scientific_gates_not_changed=True,\n'
         '        engineering_disk_minimum_bytes=MINIMUM_DISK_SPARE,\n'
         '        original_engineering_disk_minimum_bytes=ORIGINAL_MINIMUM_DISK_SPARE,\n'
         '        assembly_algorithm_source_sha256=ASSEMBLY_ALGORITHM_SHA)')],
    {'__file__': __file__, 'MINIMUM_DISK_SPARE': MINIMUM_DISK_SPARE,
     'ORIGINAL_MINIMUM_DISK_SPARE': ORIGINAL_MINIMUM_DISK_SPARE,
     'ASSEMBLY_ALGORITHM_SHA': EXPECTED[HERE / 'complete_streamed_csr_assembly.py']})


class AssembledCSRStore(original_assembly.AssembledCSRStore):
    __init__ = _ASSEMBLED_INIT
    attach_completed_matrix = _ATTACH


construct = _code_clone(original_assembly.construct,
                        {'AssembledCSRStore': AssembledCSRStore})
owned_storage_root = _code_clone(original_assembly.owned_storage_root,
                                 {'__file__': __file__})
install = _code_clone(original_assembly.install,
                     {'construct': construct, '__file__': __file__})
storage_bound = original_assembly.storage_bound
cleanup_joined_child = original_assembly.cleanup_joined_child
cleanup_partial_joined_child = original_partials.cleanup_joined_child


adopt_store_for_before_qr = _source_clone('same_complete_CSR_adoption_guard',
    original_assembly.adopt_store_for_before_qr, [
        ('if disk_margin_bytes < 512*MIB or', 'if disk_margin_bytes < 128*MIB or'),
        ("'The original explicit storage policy must be retained'",
         "'The explicit >=128MiB disk policy and aligned chunks are required'")],
    {'AssembledCSRStore': AssembledCSRStore})


# This is the same original factor mapper plus the already tested v3 retirement
# callback. Only its minimum engineering spare and its error text change.
_FACTOR_INIT = _source_clone('complete_factor_guard_and_v3_retirement',
    original_storage.CompleteFactorStore.__init__, [
        ('disk_margin_bytes < 512*MIB or', 'disk_margin_bytes < 128*MIB or'),
        ("'At least 512MiB disk margin and page-aligned chunks are required'",
         "'At least 128MiB explicit disk spare and page-aligned chunks are required'"),
        ('            del source, flat, mapped\n',
         '            del source, flat, mapped\n'
         "            self._after_array_replacement(row['nbytes'])\n")])


class ReclaimedCompleteFactorStore(reclamation.ReclaimedCompleteFactorStore):
    def __init__(self, factor, directory, *, map_scope='factor-only',
                 disk_margin_bytes=512*MIB, chunk_bytes=8*MIB):
        if disk_margin_bytes < MINIMUM_DISK_SPARE:
            raise ValueError('The declared engineering spare must be at least 128MiB')
        self._setup_reclamation(directory, 'complete_original_QR_factors')
        _FACTOR_INIT(self, factor, directory, map_scope=map_scope,
                     disk_margin_bytes=disk_margin_bytes, chunk_bytes=chunk_bytes)
        self.stats.update(disk_policy_source_sha256=sha(__file__),
            engineering_disk_minimum_bytes=MINIMUM_DISK_SPARE,
            original_engineering_disk_minimum_bytes=ORIGINAL_MINIMUM_DISK_SPARE,
            original_factor_storage_source_sha256=EXPECTED[DESIGN / 'complete_factor_mmap.py'],
            original_scientific_gates_not_changed=True)
        self._finish_reclamation()


_ADOPT_INIT = _code_clone(mapped.BeforeQRMappedBlockQR.__init__, {
    'CompleteCSRBeforeQRStore': adopt_store_for_before_qr,
    'CompleteFactorStore': ReclaimedCompleteFactorStore})


class AdoptedBeforeQRMappedBlockQR(mapped.BeforeQRMappedBlockQR):
    __init__ = _ADOPT_INIT


def factor_backing_shape_bound(n, m, k):
    """Page-exact upper capacity from every original persistent array shape.

    Pivot storage is allowed eight bytes per entry, even when LAPACK returns
    int32. For the present n=97, k=32 this uses the same pages as int32. Every
    original internal node contributes all four elimination arrays. Six
    endpoint arrays are added separately; no singular/rank assumption removes
    any record. The real mapper still derives and preallocates its own layout.
    """
    if any(type(v) is not int for v in (n, m, k)) or n < 1 or m < 2 or k < 0:
        raise ValueError('Require the original full positive integer dimensions')
    q = 2*n+k
    per_record = (16*n*n, 8*n, 8*n, 8*n*q)
    endpoint = (8*(n+k)*q, 8*q*q, 8*q, 8*q, 8*q*q, 8*q)
    rounded = original_storage._rounded
    file_bytes = (m-2)*sum(rounded(v) for v in per_record) + sum(rounded(v) for v in endpoint)
    arrays = 4*(m-2)+6
    manifest = max(8*MIB, arrays*512)
    return dict(n=n, nodes=m, parameters=k,
        internal_records=m-2, original_complete_record_array_bytes=list(per_record),
        original_endpoint_array_bytes=list(endpoint), persistent_arrays=arrays,
        pivot_capacity_itemsize_bytes=8, original_array_page_alignment_bytes=PAGE,
        all_factor_file_bytes_upper=file_bytes, manifest_allowance_bytes=manifest,
        external_factor_journal_allowance_bytes=8*MIB,
        total_backing_and_manifest_upper_bytes=file_bytes+manifest+8*MIB,
        actual_mapper_still_rechecks_its_full_layout_and_free_disk=True,
        exact_shapes_not_actual_factor_or_BVP_execution=True,
        logical_storage_is_not_an_RSS_or_cgroup_credit=True)


def adopted_factor_additional_backing_upper_bound(n, m, k):
    result = factor_backing_shape_bound(n, m, k)
    result.update(kind='complete_factor_shape_capacity_after_same_CSR_adoption',
        second_complete_CSR_copy_required=False,
        existing_CSR_file_bytes_not_credited_as_available_RAM=True,
        original_external_disk_margin_must_be_added=True)
    return result


def contract():
    identity = dict(
        complete_construct_code_object_original=construct.__code__ is original_assembly.construct.__code__,
        partial_make_split_jac_method_original=(CompletePartialRegistry.make_split_jac
            is original_partials.CompletePartialRegistry.make_split_jac),
        partial_allocate_code_object_original=(CompletePartialRegistry.allocate.__code__
            is original_partials.CompletePartialRegistry.allocate.__code__),
        complete_install_code_object_original=install.__code__ is original_assembly.install.__code__,
        complete_QR_constructor_code_object_original=(AdoptedBeforeQRMappedBlockQR.__init__.__code__
            is mapped.BeforeQRMappedBlockQR.__init__.__code__),
        complete_QR_solve_method_original=AdoptedBeforeQRMappedBlockQR.solve is mapped.BeforeQRMappedBlockQR.solve,
        original_csr_cleanup_unchanged=cleanup_joined_child is original_assembly.cleanup_joined_child,
        original_partial_cleanup_unchanged=cleanup_partial_joined_child is original_partials.cleanup_joined_child)
    if not all(identity.values()):
        raise RuntimeError('An original numerical/lifecycle body unexpectedly changed')
    return dict(source_sha256=sha(__file__), scope=__doc__,
        minimum_engineering_disk_spare_bytes=MINIMUM_DISK_SPARE,
        original_minimum_and_unchanged_default_disk_spare_bytes=ORIGINAL_MINIMUM_DISK_SPARE,
        current_dynamic_spare_must_be_passed_explicitly=True,
        caller_must_bound_remaining_checkpoint_output_and_log_writes=True,
        caller_must_recheck_each_mesh_and_actual_phase_allocation=True,
        bounded_journal_is_not_provided_by_this_policy_module=True,
        original_mathematical_equations_and_acceptance_unchanged=True,
        actual_large_J_or_BVP_executed=False,
        code_identity=identity, explicit_source_transforms=SOURCE_TRANSFORMS,
        frozen_dependency_hashes={str(p): h for p, h in EXPECTED.items()})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe', action='store_true')
    parser.add_argument('--n', type=int, default=97)
    parser.add_argument('--m', type=int, default=1185)
    parser.add_argument('--k', type=int, default=32)
    args = parser.parse_args()
    if not args.describe:
        parser.error('Use --describe or import the explicit full-storage policy APIs.')
    report = contract()
    report['complete_CSR_bound'] = storage_bound(args.n, args.m, args.k)
    report['complete_factor_shape_bound'] = factor_backing_shape_bound(args.n, args.m, args.k)
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
