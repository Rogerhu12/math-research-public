#!/usr/bin/env python3
"""Additional prefix-only tmpfs accounting for the real sequential DN driver.

The native binary/run/trace directory stays on the original non-memory-backed
filesystem. Only the complete prefix output and its three original stores are
placed in a fresh, separate tmpfs root. The original eight-outer loop uses an
AffineTailForInnerBVP during each complete prefix solve; actual native calls
are synchronous before/after it. This file observes that real client lifetime,
never constructs a client, model, native request, matrix or scientific field.

The persistent Node process is NOT treated as absent or as an RSS credit.
Every prefix gate observes it and actual shared MemAvailable. This additional
prefix bound is NOT a bound for the separate native/typed-COO/SuperLU phase.
The original native write, complete H/J/audit and all scientific gates remain.
"""
import json
import os
from pathlib import Path
import re
import sys
import weakref
import zipfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tmpfs_complete_prefix_budget as joint
import tmpfs_post_qr_phase_budget as post_qr
import prefix_tmpfs_complete_jacobian_driver as original_tmpfs

SCHEMA = 'actual-sequential-DN-prefix-only-tmpfs-phase-accounting-v1'
MAXIMUM_PACKET_FILE_BYTES = 5_000_000
PACKET_METADATA_ALLOWANCE = 2*joint.MIB


def filesystem(path):
    """Read an existing ordinary path's actual mount; never mount or redirect."""
    path = joint.ordinary_path(path)
    def unescape(value):
        return re.sub(r'\\([0-7]{3})', lambda m: chr(int(m.group(1), 8)), value)
    choices = []
    for line in Path('/proc/self/mountinfo').read_text().splitlines():
        left, right = line.split(' - ', 1)
        fields, tail = left.split(), right.split()
        mount = Path(unescape(fields[4]))
        if path == mount or mount in path.parents:
            choices.append((len(mount.parts), mount, fields, tail))
    if not choices:
        raise ValueError('The actual storage mount is unavailable')
    _, mount, fields, tail = max(choices, key=lambda row: row[0])
    return dict(mount_id=int(fields[0]), mount_point=str(mount),
                filesystem_type=tail[0], st_dev=path.stat().st_dev)


def initial_context(arguments):
    """Read the complete raw NPY headers only; no array/model reconstruction."""
    import numpy as np
    from numpy.lib import format as fmt
    option = original_tmpfs.option
    raw = Path(option(arguments, '--raw-restart')).resolve(strict=True)
    headers = {}
    with zipfile.ZipFile(raw) as archive:
        for name in ('x.npy', 'y.npy', 'p.npy', 'pscale.npy'):
            with archive.open(name) as stream:
                version = fmt.read_magic(stream)
                if version == (1, 0):
                    shape, order, dtype = fmt.read_array_header_1_0(stream)
                elif version == (2, 0):
                    shape, order, dtype = fmt.read_array_header_2_0(stream)
                else:
                    raise ValueError('Use the actual original supported NPY header')
            if dtype != np.dtype('float64'):
                raise ValueError('The original complete raw state must be binary64')
            headers[name] = dict(shape=list(shape), fortran_order=bool(order))
    k = int(option(arguments, '--modes'))
    n = 3*k+1
    x = headers['x.npy']['shape']
    if len(x) != 1 or not 1 <= k <= 64:
        raise ValueError('The complete native-compatible raw dimensions differ')
    m = x[0]
    if {name: row['shape'] for name, row in headers.items()} != {
            'x.npy': [m], 'y.npy': [n, m], 'p.npy': [k], 'pscale.npy': [k-1]}:
        raise ValueError('Full raw grid/state/parameter/scale headers disagree')
    # Do not introduce a new C-vs-F storage gate: neither layout changes the
    # complete shape budget, and the original loader consumes the actual data.
    memory = original_tmpfs.budget.memory()
    estimate = original_tmpfs.budget.budget(n, m, k,
        baseline_mib=max(180.7109375, memory['current_process_rss_bytes']/joint.MIB),
        misc_mib=64, external_mib=512, jacobian_block=8, assembly_block=16,
        max_nodes=int(option(arguments, '--max-nodes')),
        minimum_disk_reserve_mib=512)
    return estimate, dict(raw_restart=joint.ref(raw), complete_NPY_headers=headers,
        no_raw_array_values_loaded=True, no_core_constructed=True,
        literal_nodal_restart_flag_fabricated=False,
        original_nodes_option_not_used_to_truncate_raw_grid=True,
        original_DN_minimum_prefix_disk_spare_bytes=512*joint.MIB,
        forecast_replaced_by_each_actual_original_pre_J_budget=True)


def warm_count(arguments):
    flag = '--tail-warmup'
    if arguments.count(flag) > 1:
        raise ValueError('One original warm-factor list is required')
    if flag not in arguments:
        return 0
    count = 0
    for value in arguments[arguments.index(flag)+1:]:
        if value.startswith('--'):
            break
        count += 1
    return count


def packet_allowance(arguments):
    # The source-bound portable calls at most warm+1 initial+8 candidate+
    # 8 actual-BC+1 audit-terminal+1 seam = warm+19 real client queries.
    # Each query can write at most one original <5,000,000-byte packet; cache
    # hits write none. One extra query is paid conservatively. No inner affine
    # query is counted as a real native call. These are compressed output bytes,
    # NOT a bound for uncompressed JSON or the native phase's RAM allocations.
    maximum = warm_count(arguments)+20
    per_packet = ((MAXIMUM_PACKET_FILE_BYTES+joint.PAGE-1)//joint.PAGE)*joint.PAGE
    return dict(maximum_original_client_queries=maximum,
        original_compressed_packet_file_limit_bytes=MAXIMUM_PACKET_FILE_BYTES,
        page_padded_packet_capacity_bytes=per_packet,
        complete_tail_packet_and_small_exit_metadata_allowance_bytes=(
            maximum*per_packet+PACKET_METADATA_ALLOWANCE),
        extra_packet_slot_beyond_source_call_count=1,
        native_active_phase_RAM_bound_claimed=False)


def process_identity(pid):
    row = Path('/proc')/str(pid)
    text = (row/'stat').read_text()
    fields = text[text.rfind(')')+2:].split()
    status = {}
    for line in (row/'status').read_text().splitlines():
        if ':' in line:
            key, value = line.split(':', 1)
            status[key] = value.split()
    return dict(pid=int(pid), starttime_clock_ticks=int(fields[19]),
        resident_bytes=int(status['VmRSS'][0])*1024,
        anonymous_resident_bytes=int(status.get('RssAnon', ['0'])[0])*1024,
        shared_resident_bytes=int(status.get('RssShmem', ['0'])[0])*1024)


def direct_children(pid):
    result = set()
    for task in (Path('/proc')/str(pid)/'task').iterdir():
        try:
            result.update(map(int, (task/'children').read_text().split()))
        except FileNotFoundError:
            # A terminated Node background thread has no remaining children.
            continue
    return sorted(result)


class SequentialNativeObservation:
    """Own source hooks, scalars and weak references only; preserve every return."""
    def __init__(self, source_topic, portable, record_prefix, maximum_queries):
        self.source = Path(source_topic).resolve(strict=True)
        self.portable = Path(portable).resolve(strict=True)
        self.record_prefix = Path(record_prefix)
        self.maximum_queries = maximum_queries
        self.coupled = self.source/'scripts/db6f-prefix-coupled.py'
        self.client = self.source/'scripts/950f-tail-client-v3.py'
        self.records = dict(schema=SCHEMA, coupled_source=joint.ref(self.coupled),
            client_source=joint.ref(self.client), portable_source=joint.ref(self.portable),
            active_call=None, clients_constructed=0, clients_closed=0,
            actual_solve_method_calls=0, original_request_count=0,
            prefix_resource_observations=0, peak_observed_idle_Node_RSS_bytes=0,
            no_scientific_arrays_retained_by_observer=True,
            observations_not_a_native_peak_RAM_bound=True,
            observed_Node_or_tmpfs_RSS_credited_as_available_RAM=False,
            owned_loader_and_client_hooks_restored=False,
            private_portable_modules_loaded=0, private_portable_modules_restored=0)
        self.instances = []
        self.methods = []
        self.portable_restores = []
        self.active_inner = False

    def install_client(self, client):
        if Path(client.__file__).resolve() != self.client:
            raise ValueError('The actual coupled module selected another tail client')
        cls = client.WeightedTailPort
        if self.methods:
            raise ValueError('The original portable path must load one real client class')
        original_init, original_solve, original_close = cls.__init__, cls.solve, cls.close

        def enter(kind):
            if self.records['active_call'] is not None:
                raise RuntimeError('The original actual-tail client calls must remain sequential')
            self.records['active_call'] = kind

        def initialized(instance, *args, **kwargs):
            enter('original_native_worker_initialization')
            try:
                value = original_init(instance, *args, **kwargs)
                if instance.record_prefix != self.record_prefix:
                    raise ValueError('The original complete packet path was redirected')
                identity = process_identity(instance.proc.pid)
                self.instances.append((weakref.ref(instance), identity['pid'],
                                       identity['starttime_clock_ticks']))
                self.records['clients_constructed'] += 1
                return value
            finally:
                self.records['active_call'] = None

        def solved(instance, *args, **kwargs):
            enter('original_full_native_solve_or_cache_query')
            self.records['actual_solve_method_calls'] += 1
            try:
                value = original_solve(instance, *args, **kwargs)
                self.records['original_request_count'] = int(instance.calls)
                if instance.calls > self.maximum_queries:
                    raise MemoryError('The source-derived complete packet output allowance was exceeded')
                return value
            finally:
                self.records['active_call'] = None

        def closed(instance, *args, **kwargs):
            enter('original_native_worker_close')
            try:
                value = original_close(instance, *args, **kwargs)
                self.records['clients_closed'] += 1
                self.records['last_original_worker_returncode'] = instance.proc.poll()
                return value
            finally:
                self.records['active_call'] = None

        for name, before, after in (('__init__', original_init, initialized),
                                    ('solve', original_solve, solved),
                                    ('close', original_close, closed)):
            setattr(cls, name, after)
            self.methods.append((cls, name, before, after))

    def install_loader(self, owner):
        original = owner.load_module
        def loaded(name, filename):
            result = original(name, filename)
            if Path(filename).resolve() != self.portable:
                return result
            before = result.module
            self.records['private_portable_modules_loaded'] += 1
            def select(source_name, source_filename):
                actual = before(source_name, source_filename)
                if Path(source_filename).resolve() == self.coupled:
                    self.install_client(actual.client)
                return actual
            result.module = select
            self.portable_restores.append((result, before))
            return result
        owner.load_module = loaded

        def restore():
            if self.active_inner or self.records['active_call'] is not None:
                raise RuntimeError('No real native/inner call may be active during owned hook restoration')
            if owner.load_module is not loaded:
                raise RuntimeError('Another owner replaced the additional DN source hook')
            owner.load_module = original
            for cls, name, before, after in reversed(self.methods):
                if getattr(cls, name) is not after:
                    raise RuntimeError('Another owner replaced an actual native observer hook')
                setattr(cls, name, before)
            for module, before in reversed(self.portable_restores):
                # The complete nested 87f/lifetime/metric scopes have returned.
                # Retire this private chain, not a live global portable module.
                module.module = before
                self.records['private_portable_modules_restored'] += 1
            self.records['owned_loader_and_client_hooks_restored'] = True
        return restore

    def prefix_snapshot(self):
        if self.records['active_call'] is not None:
            raise RuntimeError('A prefix resource phase cannot overlap an original native call')
        rows = []
        for weak, pid, started in self.instances:
            client = weak()
            if client is None or client.proc.poll() is not None:
                continue
            identity = process_identity(pid)
            if identity['starttime_clock_ticks'] != started:
                raise RuntimeError('The owned persistent Node process identity changed')
            children = direct_children(pid)
            if children:
                raise RuntimeError('A real native/helper child remains active at a prefix resource boundary')
            rows.append(dict(**identity, actual_live_children=children))
        self.records['prefix_resource_observations'] += 1
        observed = sum(row['resident_bytes'] for row in rows)
        self.records['peak_observed_idle_Node_RSS_bytes'] = max(
            self.records['peak_observed_idle_Node_RSS_bytes'], observed)
        return dict(original_native_call_active=False, actual_idle_Node_processes=rows,
            observed_idle_Node_RSS_bytes=observed,
            observed_Node_RSS_is_not_an_available_RAM_credit=True,
            actual_shared_MemAvailable_already_observed_by_original_budget=True,
            native_request_or_typed_COO_phase_peak_not_bounded_here=True)


class DNPrefixJointBudget(post_qr.PostQRJointBudget):
    """The real post-QR phases plus separately declared packet output bytes."""
    def __init__(self, *args, native_observer, packet_capacity, **kwargs):
        self.native_observer = native_observer
        self.packet_capacity = dict(packet_capacity)
        super().__init__(*args, **kwargs)

    def bind_estimate(self, estimate):
        if estimate['remaining_disk_write_budget']['minimum_reserve_bytes'] < 512*joint.MIB:
            raise ValueError('The original actual-DN 512MiB minimum prefix spare was reduced')
        super().bind_estimate(estimate)

    def snapshot(self, phase):
        native = self.native_observer.prefix_snapshot()
        row = super().snapshot(phase)
        amount = self.packet_capacity['complete_tail_packet_and_small_exit_metadata_allowance_bytes']
        need = row['requirements']
        for key in ('additional_complete_tmpfs_residency_charge_bytes',
                    'joint_remaining_RAM_required_bytes',
                    'full_host_capacity_required_without_observed_credit_bytes',
                    'full_tmpfs_capacity_required_bytes',
                    'remaining_tmpfs_free_bytes_required'):
            need[key] += amount
        need['separately_added_original_tail_packet_allowance_bytes'] = amount
        row['native_phase_observation'] = native
        row['packet_output_capacity'] = self.packet_capacity
        row['RAM_allowed'] = row['actual_memory']['available_bytes'] >= need['joint_remaining_RAM_required_bytes']
        row['tmpfs_disk_allowed'] = row['actual_tmpfs_disk']['free_bytes'] >= need['remaining_tmpfs_free_bytes_required']
        row['allowed'] = row['RAM_allowed'] and row['tmpfs_disk_allowed']
        return row
