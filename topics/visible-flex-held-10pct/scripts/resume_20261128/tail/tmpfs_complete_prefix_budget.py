#!/usr/bin/env python3
"""Additional tmpfs capacity accounting for the unchanged complete prefix solve.

The original RAM/disk budget, every original storage check and every numerical
body remain in force.  This module additionally charges *all* phase backing
and remaining writes as potentially resident tmpfs pages.  Neither mmap nor
DONTNEED is a RAM credit.  Only actual allocated blocks in three proved owned
backing roots are credited against disk space already paid, never against RAM.
There is no claim to reserve shared resources or guarantee an external OOM
cannot occur.  The module creates no core, matrix, factor or scientific field.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import time

SCHEMA = 'additional-complete-prefix-tmpfs-resident-and-dynamic-write-budget-v1'
MIB = 2**20
PAGE = os.sysconf('SC_PAGE_SIZE')
JOURNAL_ALLOWANCE = 8*MIB
SEGMENT_LIMIT = MIB
MAX_RECORD = 64*1024
MAX_METADATA = 256*1024


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024*1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def ref(path):
    p = Path(path).resolve(strict=True)
    return dict(path=str(p), sha256=sha(p), bytes=p.stat().st_size)


def ordinary_path(path, *, must_exist=True, device=None):
    """Reject a symlink in any existing component; do not change mounts."""
    path = Path(path)
    if not path.is_absolute() or '..' in path.parts:
        raise ValueError('An absolute ordinary path without parent traversal is required')
    for component in (path, *path.parents):
        try:
            info = component.lstat()
        except FileNotFoundError:
            if component == path and must_exist:
                raise
            continue
        if stat.S_ISLNK(info.st_mode):
            raise ValueError('A symlink is outside this explicit tmpfs ownership contract')
    if must_exist:
        info = path.stat()
        if device is not None and info.st_dev != device:
            raise ValueError('Owned storage moved to a different filesystem')
    return path


def tmpfs_mount(path):
    path = ordinary_path(path)
    def unescape(s):
        return re.sub(r'\\([0-7]{3})', lambda m: chr(int(m.group(1), 8)), s)
    choices = []
    for line in Path('/proc/self/mountinfo').read_text().splitlines():
        before, after = line.split(' - ', 1)
        fields, tail = before.split(), after.split()
        mount = Path(unescape(fields[4]))
        if path == mount or mount in path.parents:
            choices.append((len(mount.parts), mount, fields, tail))
    if not choices:
        raise RuntimeError('No actual mount identity was found')
    _, mount, fields, tail = max(choices, key=lambda row: row[0])
    if tail[0] != 'tmpfs':
        raise ValueError('The actual selected filesystem is not tmpfs')
    return dict(mount=str(mount), filesystem=tail[0], mount_id=fields[0],
        mount_device=fields[2], st_dev=path.stat().st_dev,
        mount_or_swap_configuration_changed=False)


def small_json(path, limit=MAX_METADATA):
    path = ordinary_path(path)
    if not path.is_file() or path.stat().st_size > limit:
        raise ValueError('Expected a bounded ordinary metadata file')
    return json.loads(path.read_text())


def encode(value, limit):
    data = (json.dumps(value, sort_keys=True, allow_nan=False)+'\n').encode()
    if len(data) > limit:
        raise MemoryError('The declared bounded resource metadata capacity was exceeded')
    return data


def atomic_json(path, value, limit=MAX_METADATA):
    path = Path(path)
    ordinary_path(path.parent)
    if path.exists():
        ordinary_path(path)
    data = encode(value, limit)
    temporary = path.with_name(path.name+'.tmp')
    if temporary.exists():
        raise FileExistsError('An earlier uncompleted metadata write remains: '+str(temporary))
    with temporary.open('xb') as stream:
        stream.write(data)
        stream.flush()
    temporary.replace(path)


def context(estimate, origin):
    """Copy scalar resource bounds only; never retain a scientific object."""
    disk, writes = estimate['disk_backing'], estimate['remaining_disk_write_budget']
    result = dict(origin=origin, n=estimate['n'], nodes=estimate['nodes'],
        parameters=estimate['parameters'],
        process_peak_estimate_bytes=estimate['process_peak_estimate_bytes'],
        non_J_baseline_bytes=estimate['non_J_baseline_bytes'],
        external_margin_bytes=estimate['external_margin_bytes'],
        full_tmpfs_backing_bound_bytes=disk['total_backing_and_manifest_upper_bytes'],
        full_partial_backing_bound_bytes=disk['full_partial_files_with_page_padding_bytes'],
        full_CSR_backing_bound_bytes=disk['full_CSR_bound']['preallocated_CSR_file_bytes'],
        full_factor_backing_bound_bytes=(disk['additional_factor_bound']
                                        ['all_factor_file_bytes_upper']),
        full_partial_and_CSR_phase_bytes=disk['full_partial_and_CSR_phase_bytes'],
        full_CSR_and_factor_phase_bytes=disk['full_CSR_and_factor_phase_bytes'],
        remaining_dynamic_write_reserve_bytes=writes['actual_dynamic_reserve_bytes'],
        joint_journal_and_metadata_allowance_bytes=JOURNAL_ALLOWANCE,
        original_budget_json_sha256=hashlib.sha256(encode(estimate, MAX_METADATA)).hexdigest())
    for key, value in result.items():
        if key.endswith('_bytes') or key in ('n', 'nodes', 'parameters'):
            if type(value) is not int or value < 0:
                raise ValueError('The complete resource model must supply nonnegative integer bytes')
    if (result['n'] < 1 or result['nodes'] < 2 or result['parameters'] < 1
            or result['external_margin_bytes'] < 512*MIB
            or result['remaining_dynamic_write_reserve_bytes'] < 128*MIB):
        raise ValueError('The original full-dimensional margins are required')
    return result


def required(ctx, memory, allocated_backing):
    """Pure integer additional requirements; the original budget is unmodified."""
    for name in ('available_bytes', 'total_bytes', 'current_process_anonymous_RSS_bytes'):
        if type(memory[name]) is not int or memory[name] < 0:
            raise ValueError('An actual integer original memory observation is required')
    b = ctx['full_tmpfs_backing_bound_bytes']
    w = ctx['remaining_dynamic_write_reserve_bytes']
    j = ctx['joint_journal_and_metadata_allowance_bytes']
    if type(allocated_backing) is not int or not 0 <= allocated_backing <= b:
        raise MemoryError('Owned allocated backing exceeds the complete current phase bound')
    credit = min(memory['current_process_anonymous_RSS_bytes'], ctx['non_J_baseline_bytes'])
    prefix = ctx['process_peak_estimate_bytes']-credit+ctx['external_margin_bytes']
    return dict(original_style_remaining_RAM_required_bytes=prefix,
        original_observed_anonymous_baseline_credit_bytes=credit,
        additional_complete_tmpfs_residency_charge_bytes=b+w+j,
        joint_remaining_RAM_required_bytes=prefix+b+w+j,
        full_host_capacity_required_without_observed_credit_bytes=(
            ctx['process_peak_estimate_bytes']+ctx['external_margin_bytes']+b+w+j),
        full_tmpfs_capacity_required_bytes=b+w+j,
        observed_owned_allocated_backing_disk_credit_bytes=allocated_backing,
        remaining_tmpfs_free_bytes_required=b-allocated_backing+w+j,
        mapped_logical_or_DONTNEED_RAM_credit_bytes=0,
        actual_st_blocks_used_only_as_already_paid_disk_capacity=True)


class JointBudget:
    def __init__(self, root, outdir, *, memory_reader, initial_estimate,
                 source_hashes, actual_command, delegated_command,
                 input_references, storage_owner_contracts, poll_seconds=5.):
        self.root = ordinary_path(root, must_exist=False)
        self.out = ordinary_path(outdir, must_exist=False)
        if self.root == Path('/tmp') or Path('/tmp') not in self.root.parents:
            raise ValueError('Use a fresh private root under the actual /tmp tmpfs')
        if self.out.parent != self.root or self.root.exists() or self.out.exists():
            raise FileExistsError('The actual output must be one fresh direct child of a fresh owned root')
        if not 1 <= poll_seconds <= 30:
            raise ValueError('Use a bounded responsive resource observation interval')
        parent_mount = tmpfs_mount(self.root.parent)
        self.root.mkdir(mode=0o700)
        self.mount = tmpfs_mount(self.root)
        if self.mount != parent_mount:
            raise RuntimeError('The private root filesystem identity changed during creation')
        self.device = self.mount['st_dev']
        self.directory = self.root/'tmpfs-joint-budget'
        self.directory.mkdir(mode=0o700)
        self.started = time.monotonic()
        self.memory_reader = memory_reader
        self.storage_owner_contracts = json.loads(json.dumps(storage_owner_contracts))
        if set(self.storage_owner_contracts) != {
                'mapped-complete-J-partials', 'complete-jacobian-storage', 'mapped-factor-storage'}:
            raise ValueError('Exactly the three original complete storage owners must be explicit')
        self.poll_seconds = float(poll_seconds)
        self.ctx = context(initial_estimate, 'literal_restart_header_before_original_entry')
        self.budget_count = 0
        self.memory_observation_count = 0
        self.gate_counts = {}
        self.wait_samples = 0
        self.segment = 0
        self.sequence = 0
        self.owner = dict(schema=SCHEMA, tmpfs_root=str(self.root), actual_child_outdir=str(self.out),
            process_id_for_observation_only=os.getpid(), actual_mount=self.mount,
            source_hashes=source_hashes, actual_command=actual_command,
            delegated_in_process_command=delegated_command,
            initial_input_references=input_references,
            exact_original_storage_owner_source_contracts=self.storage_owner_contracts,
            journal_bound_bytes=JOURNAL_ALLOWANCE,
            two_ring_segments_each_bytes=SEGMENT_LIMIT,
            per_observation_maximum_bytes=MAX_RECORD,
            per_metadata_maximum_bytes=MAX_METADATA,
            caller_remains_responsible_for_actual_child_ownership_and_join=True,
            no_core_J_matrix_native_or_BVP_created_by_this_resource_helper=True,
            original_scientific_and_resource_gates_unchanged=True,
            original_inputs_checkpoints_or_backing_removed_by_helper=False,
            tmpfs_residency_counted_in_full_without_DONTNEED_credit=True,
            shared_external_resources_are_not_reserved_or_guaranteed=True)
        atomic_json(self.directory/'owner.json', self.owner)
        self.owner_sha = sha(self.directory/'owner.json')
        self.record('joint_budget_owner_created', context=self.ctx)

    def check_owner(self):
        ordinary_path(self.root, device=self.device)
        ordinary_path(self.directory, device=self.device)
        if tmpfs_mount(self.root) != self.mount:
            raise ValueError('The actual tmpfs mount identity changed')
        owner = self.directory/'owner.json'
        ordinary_path(owner, device=self.device)
        if sha(owner) != self.owner_sha:
            raise ValueError('The private joint-budget owner changed')
        if self.out.exists():
            ordinary_path(self.out, device=self.device)

    def record(self, event, **values):
        self.sequence += 1
        row = dict(schema=SCHEMA, sequence=self.sequence, event=event,
            elapsed_seconds=time.monotonic()-self.started, **values)
        data = encode(row, MAX_RECORD)
        path = self.directory/('observations-'+str(self.segment)+'.jsonl')
        if path.exists() and path.stat().st_size+len(data) > SEGMENT_LIMIT:
            self.segment = 1-self.segment
            path = self.directory/('observations-'+str(self.segment)+'.jsonl')
            ordinary_path(path, must_exist=False)
            # Only this explicitly bounded resource journal is rotated. No
            # original trace, checkpoint or scientific output is removed.
            with path.open('wb'):
                pass
        if path.exists():
            ordinary_path(path, device=self.device)
        with path.open('ab') as stream:
            stream.write(data)
        atomic_json(self.directory/'latest.json', row, MAX_RECORD)
        return row

    def bind_estimate(self, estimate):
        self.ctx = context(estimate, 'actual_original_current_mesh_pre_J_budget')
        self.budget_count += 1
        self.record('actual_original_budget_observed_unchanged',
            ordinal=self.budget_count, context=self.ctx)

    def observe_original_memory(self, observation):
        # This method never waits or writes: in the original entry the first
        # memory read is deliberately BEFORE collect_and_trim().
        self.memory_observation_count += 1

    def check_dimensions(self, n, m, k, *, midpoint=False):
        allowed_nodes = (self.ctx['nodes'], self.ctx['nodes']-1) if midpoint else (self.ctx['nodes'],)
        if n != self.ctx['n'] or m not in allowed_nodes or k != self.ctx['parameters']:
            raise ValueError('The allocating phase is not the actual complete budget dimensions')

    def check_directory(self, directory, name):
        expected = self.out/name
        if Path(directory) != expected:
            raise ValueError('The original store is outside its explicitly owned output root')
        ordinary_path(expected, device=self.device)

    def allocated_backing(self):
        """Count only actual blocks in verified owner roots, without mapping data."""
        result, inodes = {}, set()
        specs = (
            ('mapped-complete-J-partials', 'complete-partials-', ('dy.bin', 'dp.bin'),
             'owned_original_complete_Jacobian_partial_storage', 'full_partial_backing_bound_bytes'),
            ('complete-jacobian-storage', 'complete-jac-csr-', ('all-arrays.bin',),
             'owned_complete_original_collocation_CSR_assembly_storage', 'full_CSR_backing_bound_bytes'),
            ('mapped-factor-storage', 'complete-qr-', ('all-arrays.bin',),
             'owned_complete_CSR_before_QR_and_factor_scratch_storage', 'full_factor_backing_bound_bytes'))
        for name, prefix, filenames, kind, bound_key in specs:
            directory = self.out/name
            blocks = logical = files = 0
            if directory.exists():
                ordinary_path(directory, device=self.device)
                owner = small_json(directory/'owner.json')
                if owner.get('kind') != kind or owner.get('actual_child_outdir') != str(self.out):
                    raise ValueError('The actual complete backing owner differs')
                for key, value in self.storage_owner_contracts[name].items():
                    if owner.get(key) != value:
                        raise ValueError('The original backing owner source identity differs')
                for child in directory.iterdir():
                    ordinary_path(child, device=self.device)
                    if child.name == 'owner.json':
                        continue
                    if not child.is_dir() or not child.name.startswith(prefix):
                        raise ValueError('Unexpected content in an owned complete backing root')
                    for path in child.iterdir():
                        ordinary_path(path, device=self.device)
                        info = path.stat()
                        if not stat.S_ISREG(info.st_mode) or path.name not in (*filenames, 'layout.json'):
                            raise ValueError('Unexpected original backing file type or name')
                        if path.name not in filenames:
                            continue
                        identity = (info.st_dev, info.st_ino)
                        if identity in inodes or info.st_nlink != 1:
                            raise ValueError('Backing disk credit must not count duplicate/hardlinked files')
                        inodes.add(identity)
                        actual = info.st_blocks*512
                        rounded = ((info.st_size+PAGE-1)//PAGE)*PAGE
                        if actual > rounded:
                            raise ValueError('Observed backing blocks exceed its page-padded logical length')
                        blocks += actual
                        logical += info.st_size
                        files += 1
            bound = self.ctx[bound_key]
            if logical > bound or blocks > bound:
                raise MemoryError('Actual complete backing exceeds its current per-class bound')
            result[name] = dict(allocated_blocks_bytes=blocks, logical_file_bytes=logical,
                file_count=files, full_class_bound_bytes=bound)
        if (result['mapped-complete-J-partials']['file_count']
                and result['mapped-factor-storage']['file_count']):
            raise MemoryError('The original partial-before-factor release contract was violated')
        total = sum(row['allocated_blocks_bytes'] for row in result.values())
        return total, result

    def snapshot(self, phase):
        self.check_owner()
        blocks, backing = self.allocated_backing()
        memory = self.memory_reader()
        fs = os.statvfs(self.root)
        disk = dict(free_bytes=fs.f_bavail*fs.f_frsize,
                    total_bytes=fs.f_blocks*fs.f_frsize)
        need = required(self.ctx, memory, blocks)
        ram_ok = memory['available_bytes'] >= need['joint_remaining_RAM_required_bytes']
        disk_ok = disk['free_bytes'] >= need['remaining_tmpfs_free_bytes_required']
        return dict(phase=phase, actual_memory=memory, actual_tmpfs_disk=disk,
            context=self.ctx, current_owned_backing=backing, requirements=need,
            RAM_allowed=ram_ok, tmpfs_disk_allowed=disk_ok, allowed=ram_ok and disk_ok,
            original_resource_records_or_returned_observations_modified=False)

    def gate(self, phase):
        self.gate_counts[phase] = self.gate_counts.get(phase, 0)+1
        if len(self.gate_counts) > 32:
            raise RuntimeError('Unexpected unbounded resource phase names')
        attempt = 0
        while True:
            row = self.snapshot(phase)
            row.update(gate_ordinal=self.gate_counts[phase], wait_attempt=attempt,
                real_current_mesh_budgets_seen=self.budget_count)
            self.record('additional_joint_tmpfs_resource_observation', **row)
            need = row['requirements']
            if (need['full_host_capacity_required_without_observed_credit_bytes']
                    > row['actual_memory']['total_bytes']
                    or need['full_tmpfs_capacity_required_bytes']
                    > row['actual_tmpfs_disk']['total_bytes']):
                raise MemoryError('The extra complete-residency bound exceeds actual host/tmpfs capacity')
            if row['allowed']:
                return
            self.wait_samples += 1
            attempt += 1
            time.sleep(self.poll_seconds)

    def finish(self, status, *, hooks_restored, exception=None):
        report = dict(schema=SCHEMA, status=status, source=ref(__file__),
            owner=ref(self.directory/'owner.json'),
            actual_child_outdir=str(self.out), actual_tmpfs_root=str(self.root),
            original_current_mesh_budget_calls=self.budget_count,
            original_memory_observations_returned_unchanged=self.memory_observation_count,
            actual_extra_gate_calls=dict(self.gate_counts), wait_samples=self.wait_samples,
            final_context=self.ctx, owned_resource_hooks_restored=bool(hooks_restored),
            full_original_mathematical_and_storage_bodies_retained=True,
            accepted_scientific_field_inferred=False,
            elapsed_seconds=time.monotonic()-self.started)
        if exception is not None:
            report['actual_exception'] = exception
        atomic_json(self.directory/'execution.json', report)
        self.record('joint_resource_entry_terminal', status=status,
                    execution=ref(self.directory/'execution.json'))
        return report
