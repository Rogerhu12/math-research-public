#!/usr/bin/env python3
"""Explicit old-owner allocation accounting for one strict first-J replay.

The old readonly CSR is an already allocated file on the same actual tmpfs.
It is never counted as a file owned by the new numerical root and never gives
RAM credit.  Its allocated blocks can pay the one matching CSR disk component
only until the next original pre-J lifecycle begins.  If retained thereafter,
the whole old capacity is additionally charged to RAM and total tmpfs capacity;
free disk is observed after that old allocation and is not charged twice.

Optional retirement belongs exclusively to this new outer policy. It needs the
old joined temporary-storage owner, the exact original inode and every captured
matrix/store/array/backing weak reference to be dead after actual consumption.
The frozen readonly replay provider never removes anything. No field, checkpoint,
layout, candidate, source, or original mathematical calculation is changed.
"""
import hashlib
import json
import os
from pathlib import Path
import stat
import weakref

import tmpfs_complete_prefix_budget as full
import tmpfs_post_qr_phase_budget as phase

SCHEMA = 'explicit-old-owner-retained-CSR-tmpfs-allocation-ledger-v1'


def durable_json(path, value):
    """A bounded persistent lifecycle receipt outside the rotating journal."""
    path = Path(path)
    full.ordinary_path(path.parent)
    temporary = path.with_name(path.name+'.tmp')
    if temporary.exists():
        raise FileExistsError('An incomplete prior lifecycle receipt must be preserved')
    data = full.encode(value, full.MAX_METADATA)
    with temporary.open('xb') as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(path)
    descriptor = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def stat_identity(path):
    full.ordinary_path(path)
    value = Path(path).stat()
    if (not stat.S_ISREG(value.st_mode) or value.st_nlink != 1
            or value.st_uid != os.getuid()):
        raise ValueError('The borrowed backing must be this user ordinary single-link file')
    return dict(st_dev=value.st_dev, st_ino=value.st_ino, bytes=value.st_size,
        allocated_blocks_bytes=value.st_blocks*512, st_mtime_ns=value.st_mtime_ns,
        st_ctime_ns=value.st_ctime_ns, uid=value.st_uid, links=value.st_nlink)


def allocation_requirements(requirements, *, old_blocks, old_capacity,
                            first_replay_phase, retired=False):
    """Pure accounting: one existing first CSR, then an extra retained old file."""
    if (type(old_blocks) is not int or type(old_capacity) is not int
            or not 0 <= old_blocks <= old_capacity):
        raise ValueError('The actual old allocated blocks and full capacity are required')
    result = dict(requirements)
    result['unchanged_phase_requirements_before_old_owner_account'] = dict(requirements)
    disk_credit = old_blocks if first_replay_phase and not retired else 0
    extra = old_capacity if not first_replay_phase and not retired else 0
    remaining = requirements['remaining_tmpfs_free_bytes_required']
    if disk_credit > remaining:
        # remaining contains all future writes, which may not be used as credit.
        # The caller separately verifies old blocks plus new allocated backing
        # are within the same complete B; this branch is a contract error.
        raise ValueError('Old allocation cannot pay unrelated remaining writes')
    result.update(
        borrowed_original_allocated_disk_credit_bytes=disk_credit,
        borrowed_file_is_new_owner_storage=False,
        borrowed_file_RAM_credit_bytes=0,
        old_retained_capacity_additional_RAM_and_total_tmpfs_bytes=extra,
        borrowed_backing_retired_after_real_reference_release=bool(retired),
        first_same_state_replay_allocation_phase=bool(first_replay_phase),
        remaining_tmpfs_free_bytes_required=remaining-disk_credit,
        joint_remaining_RAM_required_bytes=(
            requirements['joint_remaining_RAM_required_bytes']+extra),
        full_host_capacity_required_without_observed_credit_bytes=(
            requirements['full_host_capacity_required_without_observed_credit_bytes']+extra),
        full_tmpfs_capacity_required_bytes=(
            requirements['full_tmpfs_capacity_required_bytes']+extra),
        old_file_already_reduces_actual_free_disk=True,
        retained_old_file_not_charged_as_another_future_disk_allocation=True)
    return result


class BorrowedAllocation:
    def __init__(self, candidate_path, terminal_path, new_root, outdir,
                 *, retire_after_use=False):
        self.candidate_ref = full.ref(candidate_path)
        self.terminal_ref = full.ref(terminal_path)
        self.candidate = full.small_json(candidate_path)
        self.terminal = full.small_json(terminal_path)
        c, terminal = self.candidate, self.terminal
        cleanup = terminal.get('owned_session_cleanup', {})
        if (c.get('kind') != 'unaccepted_complete_CSR_retained_after_actual_join_pending_validation'
                or c.get('safe_for_reuse') is not False
                or c.get('accepted_BVP') is not False
                or terminal.get('event') != 'actual_original_command_joined'
                or type(terminal.get('actual_returncode')) is not int
                or terminal['actual_returncode'] != c.get('actual_returncode')
                or cleanup != c.get('owned_session_cleanup')
                or cleanup.get('remaining_live_members') != 0
                or cleanup.get('returncode') != terminal['actual_returncode']
                or cleanup.get('leader_reaped_only_after_session_cleanup') is not True):
            raise ValueError('The exact old command must really be joined with no live members')
        self.owner_ref, self.layout_ref = c['owner_file'], c['manifest']
        for reference in (self.owner_ref, self.layout_ref):
            if full.ref(reference['path']) != reference:
                raise ValueError('The original borrowed owner/layout changed')
        owner = full.small_json(self.owner_ref['path'])
        if (owner != c['owner']
                or owner.get('kind') != 'owned_complete_original_collocation_CSR_assembly_storage'
                or owner.get('temporary_reproducible_execution_storage') is not True
                or owner.get('scientific_checkpoint_or_accepted_field') is not False):
            raise ValueError('Only the actual original temporary complete-CSR owner is eligible')
        self.old_out = full.ordinary_path(Path(c['actual_child_outdir']))
        self.path = full.ordinary_path(Path(c['backing_file']))
        old_root = self.old_out/'complete-jacobian-storage'
        if (Path(self.owner_ref['path']) != old_root/'owner.json'
                or self.path.parent.parent != old_root
                or self.path.parent != Path(c['surviving_directory'])
                or not self.path.parent.name.startswith('complete-jac-csr-')
                or self.path.name != 'all-arrays.bin'
                or Path(self.layout_ref['path']) != self.path.parent/'layout.json'
                or owner.get('actual_child_outdir') != str(self.old_out)):
            raise ValueError('The named old file must belong to the exact original owner')
        self.root = full.ordinary_path(Path(new_root), must_exist=False)
        self.out = full.ordinary_path(Path(outdir), must_exist=False)
        if (self.out.parent != self.root or self.root.exists()
                or self.out.is_relative_to(self.old_out)
                or self.old_out.is_relative_to(self.root)):
            raise ValueError('The new owner must be fresh, separate, and ordinary')
        self.mount = full.tmpfs_mount(self.path)
        if full.tmpfs_mount(self.root.parent) != self.mount:
            raise ValueError('Borrowed and new backing must share the same actual tmpfs mount')
        self.initial_stat = stat_identity(self.path)
        self.capacity = self.initial_stat['bytes']
        self.blocks = self.initial_stat['allocated_blocks_bytes']
        if (self.capacity != c['actual_backing_file_bytes']
                or self.capacity % full.PAGE or not 0 <= self.blocks <= self.capacity):
            raise ValueError('The complete borrowed capacity/block identity differs')
        layout = full.small_json(self.layout_ref['path'])
        if layout != c['actual_manifest']:
            raise ValueError('The original complete layout differs')
        dimensions = layout['statistics']['dimensions']
        self.dimensions = tuple(dimensions[k] for k in ('n', 'nodes', 'parameters'))
        if any(type(v) is not int or v < 1 for v in self.dimensions):
            raise ValueError('The complete original dimensions must be literal positive integers')
        self.retire_after_use = bool(retire_after_use)
        self.fresh_after_borrowed = False
        self.retired = False
        self.guard_weak = None
        self.replay_weak = None
        self.views = []
        self.reference_capture_complete = False
        self.reference_capture_error = None
        self.retirement = None
        self.last_retirement_decision = None

    def evidence(self):
        return dict(schema=SCHEMA, source=full.ref(__file__), candidate=self.candidate_ref,
            actual_old_owner_terminal=self.terminal_ref, old_owner=self.owner_ref,
            old_complete_layout=self.layout_ref, old_backing_path=str(self.path),
            old_backing_identity=self.initial_stat, same_actual_tmpfs_mount=self.mount,
            original_complete_dimensions=dict(zip(('n', 'nodes', 'parameters'), self.dimensions)),
            new_actual_root=str(self.root), new_actual_outdir=str(self.out),
            explicit_retirement_option=self.retire_after_use,
            borrowed_file_is_new_owner_storage=False, borrowed_file_RAM_credit_bytes=0,
            scientific_or_model_calls_added=0)

    def verify_immutable(self):
        for reference in (self.candidate_ref, self.terminal_ref, self.owner_ref, self.layout_ref):
            if full.ref(reference['path']) != reference:
                raise ValueError('An original immutable borrowed-allocation evidence file changed')
        if self.retired:
            if self.path.exists():
                raise ValueError('A retired original inode path unexpectedly reappeared')
            return
        if stat_identity(self.path) != self.initial_stat or full.tmpfs_mount(self.path) != self.mount:
            raise ValueError('The exact original borrowed inode/block/mount identity changed')

    def bind_replay(self, replay):
        if (self.replay_weak is not None or replay.candidate_ref != self.candidate_ref
                or replay.backing_path != self.path or replay.outdir != self.out
                or replay.dimensions != self.dimensions
                or replay.bound['preallocated_CSR_file_bytes'] != self.capacity):
            raise ValueError('The readonly first-J provider does not match the credited allocation')
        self.replay_weak = weakref.ref(replay)

    def capture_consumed(self, replay, matrix):
        if self.views:
            return
        if replay._consumed is not True or replay._store_weak is None:
            raise RuntimeError('Only the actual fully verified first-J return can bind retirement')
        store = replay._store_weak()
        if store is None or store._matrix_weak() is not matrix or store.path != self.path:
            raise RuntimeError('The actual returned borrowed matrix/store identity differs')
        objects = [('matrix', matrix), ('store', store), ('backing', store._backing)]
        objects += [(name, getattr(matrix, name)) for name in ('data', 'indices', 'indptr')]
        seen, references = set(), []
        try:
            for label, value in objects:
                depth = 0
                while value is not None and id(value) not in seen:
                    seen.add(id(value))
                    references.append((label+':base'+str(depth), weakref.ref(value)))
                    value = getattr(value, 'base', None)
                    depth += 1
            self.views = references
            self.reference_capture_complete = True
        except TypeError as error:
            # A non-weakref-capable backing cannot earn a retirement assertion.
            # Keep the original solve and complete later C charge instead.
            self.views = references
            self.reference_capture_error = type(error).__name__+': '+str(error)
        finally:
            del objects, store, matrix

    def first_phase(self, count):
        return not self.fresh_after_borrowed and count <= 1

    def verify_context(self, guard):
        self.verify_immutable()
        if full.tmpfs_mount(guard.root) != self.mount:
            raise ValueError('The real numerical owner moved off the borrowed actual tmpfs')
        if self.first_phase(guard.budget_count):
            dims = tuple(guard.ctx[k] for k in ('n', 'nodes', 'parameters'))
            if dims != self.dimensions or guard.ctx['full_CSR_backing_bound_bytes'] != self.capacity:
                raise ValueError('Only the identical first complete CSR allocation can be credited')

    def next_pre_J(self, guard, origin):
        if self.fresh_after_borrowed:
            return
        self.fresh_after_borrowed = True
        self.try_retirement(guard, origin)

    def try_retirement(self, guard, origin):
        if not self.fresh_after_borrowed or self.retired:
            return
        self.verify_immutable()
        replay = self.replay_weak() if self.replay_weak is not None else None
        live = [name for name, reference in self.views if reference() is not None]
        consumed = replay is not None and replay._consumed is True
        weak_store_dead = consumed and replay._store_weak() is None
        ready = (self.retire_after_use and consumed and weak_store_dead
            and self.reference_capture_complete and bool(self.views) and not live)
        decision = dict(origin=origin, old_backing_identity=self.initial_stat,
            actual_original_first_J_consumed=bool(consumed),
            actual_replay_store_weak_is_dead=bool(weak_store_dead),
            all_matrix_store_array_and_backing_weak_references_dead=not live,
            captured_reference_count=len(self.views), live_reference_names=live,
            reference_capture_complete=self.reference_capture_complete,
            reference_capture_error=self.reference_capture_error,
            explicit_retirement_enabled=self.retire_after_use,
            retiring_only_unique_old_temporary_all_arrays_bin=ready,
            candidate_layout_owner_state_and_source_files_preserved=True)
        comparison = {k: v for k, v in decision.items() if k != 'origin'}
        if not ready and comparison == self.last_retirement_decision:
            return
        self.last_retirement_decision = comparison
        persistent = guard.root/'borrowed-original-CSR-lifecycle.json'
        receipt = dict(schema=SCHEMA, source=full.ref(__file__),
            candidate=self.candidate_ref, old_owner=self.owner_ref,
            old_layout=self.layout_ref, actual_old_owner_terminal=self.terminal_ref,
            status='verified_unlink_intent' if ready else 'retained_with_complete_additional_charge',
            decision=decision)
        # Persist the exact intent before the only permitted unlink. Any write
        # failure leaves the original bytes in place. No recursive cleanup.
        durable_json(persistent, receipt)
        guard.record('borrowed_CSR_next_original_pre_J_lifecycle', **decision)
        if ready:
            self.verify_immutable()
            self.path.unlink()
            if self.path.exists():
                raise RuntimeError('The unique dead original backing was not retired')
            self.retired = True
            actual_fs = os.statvfs(guard.root)
            self.retirement = dict(**decision, old_backing_unlinked_after_actual_reference_death=True,
                exact_original_file_allocated_bytes_removed=self.blocks,
                actual_new_free_disk_bytes=actual_fs.f_bavail*actual_fs.f_frsize,
                predicted_or_observed_RSS_release_credited=False)
            receipt.update(status='actual_unique_temporary_backing_unlinked', result=self.retirement)
            durable_json(persistent, receipt)
            guard.record('borrowed_CSR_actual_temporary_backing_retired', **self.retirement)
        del replay

    def original_disk_account(self, count, estimate, outdir):
        guard = self.guard_weak() if self.guard_weak is not None else None
        if (guard is None or Path(outdir) != self.out or count != guard.budget_count
                or count < 1):
            raise RuntimeError('The explicit old-allocation disk gate is not the current real pre-J')
        self.verify_context(guard)
        if full.context(estimate, guard.ctx['origin']) != guard.ctx:
            raise ValueError('The original pre-J estimate differs from the actual joint budget')
        b = estimate['disk_backing']['total_backing_and_manifest_upper_bytes']
        w = estimate['remaining_disk_write_budget']['actual_dynamic_reserve_bytes']
        credit = self.blocks if self.first_phase(count) and not self.retired else 0
        extra = self.capacity if not self.first_phase(count) and not self.retired else 0
        return dict(schema=SCHEMA, actual_pre_J_ordinal=count,
            unchanged_complete_phase_backing_plus_margin_bytes=b+w,
            borrowed_original_allocated_disk_credit_bytes=credit,
            remaining_free_bytes_required=b-credit+w,
            full_tmpfs_capacity_required_bytes=b+w+extra,
            original_allocation_estimate_returned_unchanged=True,
            original_RAM_requirement_and_actual_disk_observation_unchanged=True,
            old_file_is_not_new_owner_storage=True, borrowed_file_RAM_credit_bytes=0,
            original_backing_identity=self.initial_stat,
            retained_old_capacity_in_additional_joint_RAM_and_total_tmpfs_bytes=extra)


class BorrowedJointBudget(phase.PostQRJointBudget):
    def __init__(self, *args, allocation, **kwargs):
        self.allocation = allocation
        actual_replay = allocation.replay_weak() if allocation.replay_weak is not None else None
        if actual_replay is None or actual_replay._budget_installed is not True:
            raise RuntimeError('The strict verified first-J provider must be installed before disk credit')
        del actual_replay
        inputs = dict(kwargs['input_references'])
        inputs['explicit_external_borrowed_allocation'] = allocation.evidence()
        kwargs['input_references'] = inputs
        super().__init__(*args, **kwargs)
        allocation.guard_weak = weakref.ref(self)
        self.owner.update(explicit_borrowed_allocation_schema=SCHEMA,
            explicit_borrowed_allocation=allocation.evidence(),
            original_scientific_and_resource_gates_unchanged=False,
            original_scientific_and_RAM_gates_unchanged=True,
            original_pre_J_disk_condition_has_explicit_old_allocation_account=True,
            frozen_readonly_replay_provider_removes_no_backing=True,
            all_scientific_inputs_checkpoints_layouts_and_candidate_records_preserved=True,
            optional_dead_temporary_borrowed_backing_retirement_by_new_outer=allocation.retire_after_use)
        self.owner.pop('original_inputs_checkpoints_or_backing_removed_by_helper', None)
        full.atomic_json(self.directory/'owner.json', self.owner)
        self.owner_sha = full.sha(self.directory/'owner.json')
        allocation.verify_context(self)
        self.record('explicit_borrowed_original_owner_allocation_bound', allocation=allocation.evidence())

    def begin_full_before_pre_J_trim(self):
        if self.execution_phase in (phase.MAPPING, phase.READY):
            # This occurs before the original trim and before budget_count is
            # incremented. The first-phase credit is permanently retired here.
            self.allocation.next_pre_J(self, 'actual_original_release_before_next_pre_J_trim')
        return super().begin_full_before_pre_J_trim()

    def bind_estimate(self, estimate):
        if self.budget_count >= 1 and not self.allocation.fresh_after_borrowed:
            self.allocation.next_pre_J(self, 'actual_second_pre_J_budget_fallback_full_charge')
        return super().bind_estimate(estimate)

    def snapshot(self, event_phase):
        if self.allocation.fresh_after_borrowed and not self.allocation.retired:
            # The original trim has already returned before its gate snapshot.
            # Recheck weak deaths after that real gc/trim if they were pending
            # at the earlier true pre-J release boundary. No release is guessed.
            self.allocation.try_retirement(self, 'actual_post_release_resource_snapshot:'+event_phase)
        self.allocation.verify_context(self)
        row = super().snapshot(event_phase)
        first = self.allocation.first_phase(self.budget_count)
        owned = sum(v['allocated_blocks_bytes'] for v in row['current_owned_backing'].values())
        b = (self.ctx['full_tmpfs_backing_bound_bytes'] if self.execution_phase == phase.FULL
             else self.remaining['full_CSR_and_factor_backing_and_manifest_bytes'])
        if first:
            if (row['current_owned_backing']['complete-jacobian-storage']['file_count']
                    or row['current_owned_backing']['mapped-complete-J-partials']['file_count']):
                raise RuntimeError('The first strict replay may not allocate new CSR or partial files')
            if owned+self.allocation.blocks > b:
                raise MemoryError('Borrowed plus real new allocations exceed the same complete phase B')
        need = allocation_requirements(row['requirements'],
            old_blocks=self.allocation.blocks, old_capacity=self.allocation.capacity,
            first_replay_phase=first, retired=self.allocation.retired)
        row.update(requirements=need, explicit_borrowed_allocation_schema=SCHEMA,
            external_old_owner_allocation=self.allocation.initial_stat,
            original_resource_records_or_returned_observations_modified=True,
            modification_scope='Explicit disk-allocation condition; no scientific or RAM observation changed')
        row['RAM_allowed'] = row['actual_memory']['available_bytes'] >= need['joint_remaining_RAM_required_bytes']
        row['tmpfs_disk_allowed'] = row['actual_tmpfs_disk']['free_bytes'] >= need['remaining_tmpfs_free_bytes_required']
        row['allowed'] = row['RAM_allowed'] and row['tmpfs_disk_allowed']
        return row

    def finish(self, status, *, hooks_restored, exception=None):
        result = dict(schema=SCHEMA, status=status, source=full.ref(__file__),
            phase_budget_source=full.ref(phase.__file__),
            owner=full.ref(self.directory/'owner.json'), actual_child_outdir=str(self.out),
            actual_tmpfs_root=str(self.root), allocation=self.allocation.evidence(),
            original_current_mesh_budget_calls=self.budget_count,
            actual_extra_gate_calls=dict(self.gate_counts), wait_samples=self.wait_samples,
            final_context=self.ctx, final_remaining_operation_phase=self.execution_phase,
            real_complete_QR_return_entries=self.post_QR_entries,
            real_complete_factor_mapping_return_entries=self.mapping_return_entries,
            full_phase_resets_before_original_pre_J_trim=self.full_phase_resets_before_pre_J_trim,
            fresh_after_borrowed=self.allocation.fresh_after_borrowed,
            old_backing_retired=self.allocation.retired, actual_retirement=self.allocation.retirement,
            owned_resource_hooks_restored=bool(hooks_restored),
            original_complete_science_and_RAM_gates_unchanged=True,
            original_budget_estimates_and_actual_resource_observations_returned_unchanged=True,
            explicit_resource_change='Only already-allocated borrowed-original CSR disk account',
            mapped_logical_or_DONTNEED_or_old_file_RAM_credit_bytes=0,
            accepted_scientific_field_inferred=False)
        if exception is not None:
            result['actual_exception'] = exception
        full.atomic_json(self.directory/'execution.json', result)
        self.record('explicit_borrowed_allocation_entry_terminal', status=status,
            execution=full.ref(self.directory/'execution.json'))
        return result
