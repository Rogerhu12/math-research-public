#!/usr/bin/env python3
"""Reuse one verified same-state complete CSR in the original incremental QR.

The frozen retained reader owns every nodal/source/argument/current-budget and
complete three-array verification. This independent ordinary-ext4 successor
only adds the actual incremental adopter. It does not relocate, copy, mutate
or delete the historical backing, layout, owner, candidate or source field.

The exact active constructor, record/page callbacks, complete solve, residual
and refinement remain their selected source. The first original sys_jac is
replaced only after its complete nodal/resource gates. Every later sys_jac and
fresh-CSR adoption delegates to the original full implementation.
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
DESIGN = HERE.parent / 'design'
sys.path[:0] = [str(HERE), str(DESIGN)]
BASE_PATH = HERE / 'retained_postprune_csr_restart.py'
BASE_SHA = 'ee65a76ed23a5697191f24399113488e801165274f304be01905266a1cc9b657'
ACTIVE_PATH = HERE / 'complete_incremental_active_page_factor.py'
ACTIVE_SHA = '7633d6864621e97cb2df968e27172f89733e4337ba7c1e7ddb11d5294b2d27fc'
ENTRY_PATH = DESIGN / 'prefix_incremental_complete_ext4_driver.py'
ENTRY_SHA = '15a42bd459b9ba1f445fc5044908827697b6cd5edcf151ea2521fd13e217d603'
BUDGET_PATH = DESIGN / 'incremental_complete_jacobian_memory_budget.py'
BUDGET_SHA = '8593fa9cb7259a6fbfdb7af13ade51138d40a695699b9e1cec2499c69e36c4f3'
EXPECTED = {
    BASE_PATH: BASE_SHA, ACTIVE_PATH: ACTIVE_SHA,
    ENTRY_PATH: ENTRY_SHA, BUDGET_PATH: BUDGET_SHA,
}
EXT4_MAGIC = 0xEF53
SCHEMA = 'ordinary-ext4-retained-same-state-complete-CSR-incremental-adoption-v1'


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1048576), b''):
            digest.update(block)
    return digest.hexdigest()


for _path, _expected in EXPECTED.items():
    if sha(_path) != _expected:
        raise ValueError('A frozen same-state incremental dependency changed: ' + str(_path))
_spec = importlib.util.spec_from_file_location('_incremental_retained_csr_original', BASE_PATH)
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)
import complete_incremental_active_page_factor as active

policy = base.assembly
_ORIGINAL_ADOPT = policy.adopt_store_for_before_qr
_ORIGINAL_ACTIVE_INIT = active._ACTIVE_INIT
_ORIGINAL_PUBLIC_INIT = active.ActivePageIncrementalBlockQR.__init__
_ORIGINAL_CONSTRUCTOR = active._ACTIVE_CONSTRUCTOR
_ORIGINAL_SOLVE = active.ActivePageIncrementalBlockQR._solve


def filesystem_magic(path):
    """Read only the actual Linux statfs f_type."""
    libc = ctypes.CDLL(None, use_errno=True)
    function = libc.statfs
    function.argtypes = (ctypes.c_char_p, ctypes.c_void_p)
    function.restype = ctypes.c_int
    buffer = ctypes.create_string_buffer(256)
    if function(os.fsencode(path), ctypes.byref(buffer)) != 0:
        code = ctypes.get_errno()
        raise OSError(code, os.strerror(code), str(path))
    return int(ctypes.c_long.from_buffer(buffer).value)


def source_contract():
    for path, expected in EXPECTED.items():
        if sha(path) != expected:
            raise ValueError('A frozen complete-storage source changed: ' + str(path))
    identities = dict(
        actual_policy_module_shared=(
            active.disk_policy is policy and active.adopted.disk_policy is policy),
        active_initializer_identity_preserved=(active._ACTIVE_INIT is _ORIGINAL_ACTIVE_INIT),
        active_initializer_code_object_preserved=(
            active._ACTIVE_INIT.__code__ is active.adopted._ADOPTED_INIT.__code__),
        active_initializer_uses_actual_policy_module=(
            active._ACTIVE_INIT.__globals__['disk_policy'] is policy),
        original_adopter_anchor_retained=(
            policy._ADOPT_INIT.__globals__['CompleteCSRBeforeQRStore'] is _ORIGINAL_ADOPT),
        public_constructor_identity_preserved=(
            active.ActivePageIncrementalBlockQR.__init__ is _ORIGINAL_PUBLIC_INIT),
        recursive_constructor_identity_preserved=(
            active._ACTIVE_CONSTRUCTOR is _ORIGINAL_CONSTRUCTOR
            and active._ACTIVE_INIT.__globals__['_CONSTRUCTOR'] is _ORIGINAL_CONSTRUCTOR),
        all_incremental_factor_storage_callbacks_preserved=(
            active._ACTIVE_INIT.__globals__['IncrementalFactorStore'] is active.ActivePageFactorStore),
        complete_active_solve_identity_preserved=(
            active.ActivePageIncrementalBlockQR._solve is _ORIGINAL_SOLVE),
        all_complete_reader_methods_inherited=all(
            getattr(Replay, name) is getattr(base.Replay, name) for name in (
                '_validate_layout', '_validate_sources', '_validate_identity',
                '_validate_arguments', '_verify_current_state',
                '_load_verified_matrix', 'first_jac')),
    )
    if not all(identities.values()):
        raise RuntimeError('The explicit same-state incremental execution identities changed')
    return dict(schema=SCHEMA, source=base.reference(__file__),
        dependencies=[base.reference(path) for path in EXPECTED],
        API='Replay(candidate_path,storage_identity_path,delegated_ef490_argv,outdir); '
            'install_budget_event(actual_b231); install_adoption(actual_7633)',
        identities=identities, selected_active_storage_contract=active.contract(),
        original_state_sources_current_budget_full_hash_and_paid_prune_gates_inherited=True,
        actual_old_complete_backing_is_borrowed_readonly=True,
        relocated_backing_or_old_candidate_relabelled=False,
        logical_mapped_or_old_root_RAM_or_disk_credit_bytes=0,
        later_sys_jac_and_fresh_adopter_are_original=True,
        constructor_record_arithmetic_complete_solve_and_residuals_changed=False,
        this_contract_call_reads_no_matrix_or_field_and_calls_no_model=True)


class Replay(base.Replay):
    def __init__(self, candidate_path, storage_identity_path, actual_argv, outdir):
        source_contract()
        super().__init__(candidate_path, storage_identity_path, actual_argv, outdir)
        old = self.candidate['actual_command']
        if (len(old) < 3 or old[1] != '-u'
                or Path(old[2]).resolve() != ENTRY_PATH):
            raise ValueError('This successor requires the actual original incremental stage command')
        sources = self.candidate['actual_bound_source_and_input_hashes']
        for path in (ACTIVE_PATH, ENTRY_PATH, BUDGET_PATH):
            if sources.get(str(path)) != EXPECTED[path]:
                raise ValueError('The actual incremental source is missing from the complete old inventory')
        if filesystem_magic(self.backing_path) != EXT4_MAGIC:
            raise ValueError('The existing complete scientific backing must be on actual ordinary ext4')
        self.preparation.update(kind='ordinary_incremental_retained_complete_CSR_metadata_preparation',
            schema=SCHEMA, source=base.reference(__file__),
            inherited_reader_source=base.reference(BASE_PATH),
            original_incremental_entry_source=base.reference(ENTRY_PATH),
            selected_incremental_storage_source=base.reference(ACTIVE_PATH),
            selected_incremental_budget_source=base.reference(BUDGET_PATH),
            complete_scientific_metadata_gates_inherited=True,
            same_original_backing_location_no_relocation=True,
            old_candidate_safe_for_reuse_not_rewritten=True,
            old_backing_is_readonly_and_never_deleted_by_this_reader=True,
            new_root_disk_credit_bytes=0, logical_mapped_RAM_credit_bytes=0,
            current_complete_hash_verification_still_required_at_actual_first_J=True)

    def install_budget_event(self, event_module):
        state, restore = super().install_budget_event(event_module)
        state.update(source=base.reference(__file__),
            original_reader_source=base.reference(BASE_PATH),
            selected_incremental_storage_source=base.reference(ACTIVE_PATH),
            original_post_nodal_and_resource_gate_call_position_unchanged=True,
            original_later_complete_sys_jac_unchanged=True)
        return state, restore

    def install_adoption(self, actual_assembly):
        """One owned actual policy attribute; no constructor code is replaced."""
        source_contract()
        if (self._adoption_installed or actual_assembly is not active
                or policy.adopt_store_for_before_qr is not _ORIGINAL_ADOPT):
            raise ValueError('Require the actual unmodified incremental ordinary-disk adopter')
        state = dict(schema=SCHEMA, installed=True, restored=False,
            retained_adoptions=0, later_fresh_adoptions=0,
            original_active_initializer_code_object_preserved=True,
            original_recursive_callbacks_and_full_solve_preserved=True,
            original_selected_RAM_disk_and_recursive_QR_gates_retained=True,
            old_backing_bytes_credited_to_new_root=0)
        self.incremental_adoption_record = state

        def dispatch(owner, matrix, n, m, k, directory, **kwargs):
            store = getattr(matrix, base._MATRIX_ATTRIBUTE, None)
            if store is None:
                result = _ORIGINAL_ADOPT(owner, matrix, n, m, k, directory, **kwargs)
                state['later_fresh_adoptions'] += 1
                return result
            if (sys._getframe(1).f_code is not _ORIGINAL_ACTIVE_INIT.__code__
                    or not isinstance(owner, active.ActivePageIncrementalBlockQR)):
                raise RuntimeError('Only the original complete incremental constructor may adopt the retained CSR')
            if (not isinstance(store, base.RetainedPostpruneStore)
                    or store._matrix_weak() is not matrix
                    or self._store_weak() is not store or store._adopted
                    or not self._consumed or state['retained_adoptions'] != 0
                    or (n, m, k) != self.dimensions
                    or Path(directory).resolve() != self.outdir/'mapped-factor-storage'):
                raise ValueError('The unique complete same-state incremental CSR identity differs')
            margin = kwargs.get('disk_margin_bytes', 512*base.MIB)
            chunk = kwargs.get('chunk_bytes', 8*base.MIB)
            callback = kwargs.get('before_factorization')
            if (margin < policy.MINIMUM_DISK_SPARE or chunk < base.PAGE or chunk % base.PAGE
                    or not callable(callback)):
                raise ValueError('Retain the original explicit storage spare and recursive QR resource gate')
            if (store.stats.get('original_zero_compactions') != 1
                    or store.stats.get('historical_zero_compactions') != 1
                    or store.stats.get('zero_compactions_executed_in_this_process') != 0
                    or store.stats.get('mapped_arrays_readonly_after_original_prune') is not True
                    or store.stats.get('complete_CSR_current_hashes_rechecked') is not True
                    or store._eliminate_calls != 0
                    or any(getattr(matrix, name).flags.writeable
                           for name in ('data', 'indices', 'indptr'))):
                raise RuntimeError('The genuine complete readonly hash and historical one-prune contract differs')
            store._adopted = True
            store._before_factorization = callback
            store._manifest_context.update(
                actual_incremental_retained_reader_source=base.reference(__file__),
                actual_incremental_factor_source=base.reference(ACTIVE_PATH),
                original_reader_validation_and_matrix_mapping_preserved=True,
                current_candidate_safe_for_reuse_not_rewritten=True,
                ordinary_old_owner_borrowed_readonly_no_relocation=True)
            store.stats.update(adopted_before_original_QR=True,
                original_complete_incremental_constructor_code_object_preserved=True,
                original_active_page_callbacks_and_full_refinement_retained=True,
                actual_factor_mapping_directory=str(Path(directory).resolve()),
                actual_disk_margin_bytes=margin,
                old_CSR_bytes_credited_to_new_root=0,
                original_ordinary_recursive_gate_callback_preserved=True,
                selected_incremental_RAM_and_disk_budgets_unchanged=True,
                original_tmpfs_recursive_gate_callback_preserved=False)
            store._write_manifest()
            state['retained_adoptions'] += 1
            return store

        policy.adopt_store_for_before_qr = dispatch
        self._adoption_installed = True

        def restore():
            if policy.adopt_store_for_before_qr is not dispatch:
                raise RuntimeError('Another owner changed the complete incremental adoption hook')
            policy.adopt_store_for_before_qr = _ORIGINAL_ADOPT
            self._adoption_installed = False
            state.update(installed=False, restored=True)
            source_contract()

        return restore


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe', action='store_true')
    args = parser.parse_args()
    if not args.describe:
        parser.error('Use --describe or the explicit Replay API from an owned actual entry.')
    print(json.dumps(source_contract(), indent=2, allow_nan=False))


if __name__ == '__main__':
    main()

