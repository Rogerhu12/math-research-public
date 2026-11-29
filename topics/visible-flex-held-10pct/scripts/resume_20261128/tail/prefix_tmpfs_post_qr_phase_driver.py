#!/usr/bin/env python3
"""Independent tmpfs phase successor; original full-prefix solve unchanged.

Usage: this_entry --tmpfs-root /tmp/fresh-private-root -- <original ef490 args>
The frozen 469 main code object and all original 8 code-identity contracts are
retained. Only the additional tmpfs gate gains real mapping/ready phase marks.
No live older process/source is modified and no scientific field is inferred.
"""
import hashlib
import inspect
import json
from pathlib import Path
import sys
from types import FunctionType, SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prefix_tmpfs_complete_jacobian_driver as original
import tmpfs_complete_prefix_budget as full_budget
import tmpfs_post_qr_phase_budget as phase_budget

SCHEMA = 'original-integral64-complete-prefix-tmpfs-real-post-QR-phases-v2'
EXPECTED_ORIGINAL = '469f271cb36fa10b2d33940a961f6b925d58378b21495a7fa194e87fbfc0e179'
EXPECTED_FULL_BUDGET = 'ebbf5cd325dd73692f8534869a187adc920f01c16117bbdba5dc454a3db6b8ce'


def source_contract():
    for path, expected in ((Path(original.__file__), EXPECTED_ORIGINAL),
                           (Path(full_budget.__file__), EXPECTED_FULL_BUDGET)):
        if full_budget.sha(path) != expected:
            raise ValueError('The frozen original tmpfs source changed')
    result = original.source_contract()
    result.update(schema=SCHEMA,
        source=full_budget.ref(__file__),
        original_full_tmpfs_entry=full_budget.ref(original.__file__),
        phase_budget_source=full_budget.ref(phase_budget.__file__),
        original_main_code_object_reused_unchanged=True,
        actual_QR_return_and_CSR_discard_required_before_mapping_phase=True,
        actual_complete_mapping_return_required_before_ready_phase=True,
        full_ready_gate_before_any_original_future_solve_or_nonlinear_work=True,
        next_pre_J_full_phase_reset_before_original_trim=True,
        all_original_resource_gates_and_exact_return_values_retained=True,
        native_or_original_numerical_work_added=0,
        actual_file_residency_or_RSS_credit_bytes=0,
        additional_budget_schema=phase_budget.SCHEMA)
    result['source_hashes'].update({str(Path(path).resolve()): full_budget.sha(path)
        for path in (__file__, phase_budget.__file__)})
    # This is the exact constructor whose sole factor-storage call follows
    # successful complete QR return and the original CSR discard.
    cls = original.assembly.AdoptedBeforeQRMappedBlockQR
    mapped = original.assembly.mapped
    if cls.__init__.__code__ is not mapped.BeforeQRMappedBlockQR.__init__.__code__:
        raise ValueError('The original complete constructor code identity differs')
    text = inspect.getsource(mapped.BeforeQRMappedBlockQR.__init__)
    anchors = (
        '            _CONSTRUCTOR(self, matrix, n, m, k, refinement=refinement)',
        '        self._complete_csr_store.discard_after_solve()',
        '        self._complete_store = CompleteFactorStore(self, storage_directory,')
    positions = []
    for anchor in anchors:
        if text.count(anchor) != 1:
            raise ValueError('The unique original complete-constructor phase anchor changed')
        positions.append(text.index(anchor))
    if positions != sorted(positions):
        raise ValueError('The original actual constructor/discard/storage order changed')
    result['phase_entry_source_contract'] = dict(
        original_constructor_source_sha256=hashlib.sha256(text.encode()).hexdigest(),
        unique_original_call_order=list(anchors),
        runtime_caller_code_object_is_checked=True,
        original_factor_mapping_source=full_budget.ref(original.allocator.__file__),
        original_reclamation_source=full_budget.ref(original.assembly.reclamation.__file__),
        original_source_file_edits=0)
    return result


def install_hooks(guard):
    """Install the original hooks, then two metadata-only lifecycle observers."""
    source_contract()
    state, restore_original = original.install_hooks(guard)
    changes = []
    try:
        cls = original.assembly.ReclaimedCompleteFactorStore
        before_factor = cls.__init__  # the real original 469 allocation wrapper
        caller_code = original.assembly.AdoptedBeforeQRMappedBlockQR.__init__.__code__

        def factor_phase(self, factor, directory, **kwargs):
            frame = inspect.currentframe()
            try:
                if frame.f_back.f_code is not caller_code:
                    raise RuntimeError('Post-QR phase requires the unique actual original constructor caller')
            finally:
                del frame
            # These are scalar source/lifecycle records only. No matrix,
            # factor element, complete array view or old reference is retained.
            csr = factor._complete_csr_store
            if (csr.stats.get('original_CSR_instance_prune_restored') is not True
                    or 'after_original_complete_QR_return' not in csr.stats
                    or csr.stats.get('last_solve_page_release', {}).get(
                        'clean_mapped_pages_advised_DONTNEED') is not True):
                raise RuntimeError('The actual original complete QR/CSR discard did not return')
            del csr
            guard.enter_after_complete_QR(int(factor.n), int(factor.m), int(factor.k))
            value = before_factor(self, factor, directory, **kwargs)
            # Reaching here means the original full mapper, every byte-copy
            # check, every field replacement, original final trim and v3 final
            # retirement callback all returned. Do not infer an RSS decrease.
            statistics = self.stats
            retirement = statistics.get('additional_storage_reclamation', {})
            if (statistics.get('all_copy_chunks_bitwise_checked') is not True
                    or statistics.get('all_mapped_arrays_readonly') is not True
                    or 'released_old_anonymous_storage' not in statistics
                    or retirement.get('replaced_logical_original_array_bytes')
                       != statistics.get('logical_array_bytes')
                    or retirement.get('replacement_callback_after_original_del') is not True):
                raise RuntimeError('The actual complete original mapping/retirement was not returned')
            del statistics, retirement
            guard.enter_after_mapping_return()
            return value

        cls.__init__ = factor_phase
        changes.append((cls, '__init__', before_factor, factor_phase))

        driver = original.original.previous.previous.original.storage_driver
        old_release = driver.partials_released_before_factor
        def released(outdir):
            result = old_release(outdir)
            # At the next pre-J call, the original source has already verified
            # partial release. Empty original CSR/factor roots mark the end of
            # the old factor's lifecycle, before the source's first trim. The
            # after-assembly/before-factor call still has its actual CSR and
            # does not reset the phase. A borrowed external CSR is not credited
            # as storage in this new owner's roots, nor touched or deleted here.
            if guard.execution_phase != phase_budget.FULL:
                _, inventory = guard.allocated_backing()
                if (not inventory['complete-jacobian-storage']['file_count']
                        and not inventory['mapped-factor-storage']['file_count']):
                    guard.begin_full_before_pre_J_trim()
            return result
        driver.partials_released_before_factor = released
        changes.append((driver, 'partials_released_before_factor', old_release, released))
        original.assembly.contract()
        state.update(additional_post_QR_phase_hooks_installed=True,
            real_factor_constructor_caller_checked=True,
            ready_phase_requires_actual_full_mapping_return=True,
            real_pre_J_release_return_object_preserved=True,
            phase_observer_retains_no_scientific_array_or_factor=True,
            post_QR_metadata_hooks=2)
    except BaseException:
        for owner, name, before, installed in reversed(changes):
            if getattr(owner, name) is installed:
                setattr(owner, name, before)
        restore_original()
        raise

    def restore():
        conflicts = []
        for owner, name, before, installed in reversed(changes):
            if getattr(owner, name) is not installed:
                conflicts.append(name)
            else:
                setattr(owner, name, before)
        try:
            restore_original()
        finally:
            state['post_QR_metadata_hooks_restored'] = not conflicts
            state['restored'] = state['restored'] and not conflicts
        if conflicts:
            raise RuntimeError('Another owner changed a post-QR metadata hook: '+','.join(conflicts))
    return state, restore


def build_main():
    # This private globals facade leaves every imported frozen module intact.
    # The original 469 main itself retains exactly the same code object.
    namespace = dict(original.main.__globals__)
    joint = SimpleNamespace(**vars(full_budget))
    joint.JointBudget = phase_budget.PostQRJointBudget
    namespace.update(__file__=str(Path(__file__).resolve()), __doc__=__doc__,
        SCHEMA=SCHEMA, joint=joint, source_contract=source_contract,
        install_hooks=install_hooks)
    main = FunctionType(original.main.__code__, namespace, original.main.__name__,
                        original.main.__defaults__, original.main.__closure__)
    main.__kwdefaults__ = dict(original.main.__kwdefaults__ or {})
    if main.__code__ is not original.main.__code__:
        raise RuntimeError('The unchanged original complete entry code identity was lost')
    return main


def main():
    return build_main()()


if __name__ == '__main__':
    main()
