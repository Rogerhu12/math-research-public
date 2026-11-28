#!/usr/bin/env python3
"""Keep the original complete design and release only dead execution storage.

The checked material adapter deletes two local arrays after their last reads.
The original complete RHS uses the same eight-node batches and the original
Jacobian uses the same eight-node batches and full mapped tensors/CSR/factors.
Each existing whole RHS or boundary call is observed, then the previously
checked garbage collection/malloc_trim helper releases only unused allocator
pages. No extra model call, changed quadrature, or new scientific gate occurs.
The additional phase journal is bounded to two one-MiB segments plus scalar
latest/summary records. Old frozen mathematical and storage sources stay intact.
"""
import datetime
import hashlib
import json
import os
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent/'analytic')]
import prefix_complete_jacobian_qr_driver as original
import exception_safe_radial_batches as lifecycle
import complete_factor_mmap as allocator
import complete_streamed_jacobian_memory_budget as budget
import material_support_dead_array_release as dead_arrays

EXPECTED = {
    original: '14c28771e75c5a4ae4830046aa6a358e77d33225209984736ea856f0df9a3324',
    lifecycle: '2d2b413a46a23882341a4d5cac7ce2bc2c44c8444129d322d898288597c2c7a7',
    allocator: '12c18e96f333b588c9e8ac8db423976d2210f36c705b40c467f144d9a06994eb',
    budget: '650469736ff577aa6aecf89519b1148a0d29f32c9a33450c8173c34ab5f9438a',
    dead_arrays: 'c56e365b163e2e8fe8c0f2ae9aacbee1b9f187cd17796fab1fd42f110458cd3f',
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class PhaseJournal:
    """Scalar-only observations; never retain a physical array or exception."""
    segment_bytes = 2**20
    maximum_record_bytes = 16*1024

    def __init__(self, directory):
        self.directory = Path(directory)
        self.directory.mkdir(exist_ok=False)
        self.started = time.monotonic()
        self.counts = {}
        self.records = 0
        self.bytes = 0
        self.rotations = 0
        self.digest = hashlib.sha256()

    def write(self, kind, **fields):
        row = dict(event=kind,
            utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            elapsed_seconds=time.monotonic()-self.started, **fields)
        encoded = (json.dumps(row, allow_nan=False)+'\n').encode()
        if len(encoded) > self.maximum_record_bytes:
            raise ValueError('The declared bounded phase record size was exceeded')
        current = self.directory/'events.jsonl'
        if current.exists() and current.stat().st_size+len(encoded) > self.segment_bytes:
            os.replace(current, self.directory/'events-previous.jsonl')
            self.rotations += 1
        with current.open('ab') as stream:
            stream.write(encoded)
            stream.flush()
        self.records += 1
        self.bytes += len(encoded)
        self.digest.update(encoded)
        self.counts[kind] = self.counts.get(kind, 0)+1
        summary = dict(kind='bounded_original_RHS_BC_execution_phase_archive',
            segment_count=2, segment_limit_bytes=self.segment_bytes,
            maximum_record_bytes=self.maximum_record_bytes,
            cumulative_records=self.records, cumulative_original_bytes=self.bytes,
            cumulative_original_sha256=self.digest.hexdigest(), rotations=self.rotations,
            event_counts=self.counts, arrays_or_exceptions_retained=False,
            additional_numerical_calls=0, scientific_inputs_or_outputs_deleted=False)
        for name, value in (('latest.json', row), ('archive.json', summary)):
            target = self.directory/name
            temporary = target.with_suffix('.json.tmp')
            temporary.write_text(json.dumps(value, allow_nan=False)+'\n')
            temporary.replace(target)


def main():
    for module, expected in EXPECTED.items():
        if sha(module.__file__) != expected:
            raise ValueError('A bound complete original execution source changed: '+module.__file__)
    if '--help' in sys.argv or '-h' in sys.argv:
        return original.main()
    command = list(sys.argv)
    if '--rhs-block' not in command or command[command.index('--rhs-block')+1] != '8':
        raise ValueError('This lifetime entry retains the original explicit RHS/Jacobian block eight')
    out = Path(command[command.index('--outdir')+1]).resolve()
    if out.exists():
        raise FileExistsError(out)
    portable = HERE.parents[1]/'resume_m3/portable_prefix_continue.py'
    factory = Path(command[command.index('--core-module')+1]).resolve()
    if factory != HERE.parents[1]/'resume_m3/material_support_factory.py':
        raise ValueError('The original material factory must be the actual selected source')
    previous = original.storage_driver.previous
    journal = PhaseJournal(out.with_name(out.name+'-execution-phases'))
    hashes = {str(Path(module.__file__).resolve()):sha(module.__file__) for module in EXPECTED}
    hashes.update({str(Path(__file__).resolve()):sha(__file__),
                   str(portable):sha(portable), str(factory):sha(factory)})
    original_rhs_factory = lifecycle.split_rhs
    original_loader = previous.load_module
    installations, restorers = [], []
    calls = {'complete_RHS': 0, 'complete_BC': 0}

    def save():
        if out.is_dir():
            record = dict(scope=__doc__, actual_command=command, source_hashes=hashes,
                installed_core_lifetime_adapters=installations,
                actual_complete_original_calls=dict(calls),
                original_radial_RHS_and_Jacobian_block=8,
                added_model_or_Jacobian_calls=0,
                full_partial_CSR_and_factor_storage_entry=str(Path(original.__file__).resolve()),
                original_equations_quadrature_and_acceptance_changed=False,
                arrays_still_in_use_or_live_physical_caches_cleared=False,
                two_MiB_phase_archive_within_existing_48MiB_log_allowance=True)
            target = out/'complete-J-lifetime-execution.json'
            temporary = target.with_suffix('.json.tmp')
            temporary.write_text(json.dumps(record, indent=2, allow_nan=False)+'\n')
            temporary.replace(target)

    def observe(kind, function, dimensions, *args):
        calls[kind] += 1
        ordinal = calls[kind]
        journal.write('original_'+kind+'_begin', ordinal=ordinal,
                      dimensions=dimensions, memory=budget.memory())
        exception = None
        started = time.monotonic()
        try:
            return function(*args)
        except BaseException as error:
            exception = dict(type=type(error).__module__+'.'+type(error).__qualname__,
                             message=str(error)[:2048])
            raise
        finally:
            before = budget.memory()
            released = allocator.collect_and_trim()
            journal.write('original_'+kind+'_return_or_exception', ordinal=ordinal,
                seconds=time.monotonic()-started, dimensions=dimensions,
                memory_before=before, memory_after=budget.memory(),
                actual_allocator_release=released, original_exception=exception,
                original_return_or_exception_preserved=True, live_arrays_changed=False)
            save()

    def rhs_factory(fun, block, stats=None, event=None):
        if block != 8:
            raise ValueError('The original radial grouping changed unexpectedly')
        evaluate = original_rhs_factory(fun, block, stats, event)
        def rhs(t, y, p):
            dimensions = dict(radial_nodes=len(t), state_components=y.shape[0],
                              parameters=len(p), original_radial_block=block)
            return observe('complete_RHS', evaluate, dimensions, t, y, p)
        return rhs

    def load(name, filename):
        loaded = original_loader(name, filename)
        if Path(filename).resolve() != portable:
            return loaded
        source_loader = loaded.module
        original_solve = loaded.solve_bvp
        def source_module(source_name, source_filename):
            actual = source_loader(source_name, source_filename)
            if Path(source_filename).resolve() == factory:
                material = sys.modules[actual.MaterialFlattenedSupportCore.__module__]
                record, restore = dead_arrays.install(material)
                installations.append(record)
                restorers.append(restore)
                hashes[str(Path(material.__file__).resolve())] = sha(material.__file__)
                journal.write('original_material_two_dead_references_released', installation=record)
                save()
            return actual
        def solve(fun, bc, x, y, p, **kwargs):
            def boundary(ya, yb, par):
                return observe('complete_BC', bc,
                    dict(state_components=len(ya), parameters=len(par)), ya, yb, par)
            return original_solve(fun, boundary, x, y, p, **kwargs)
        loaded.module = source_module
        loaded.solve_bvp = solve
        return loaded

    lifecycle.split_rhs = rhs_factory
    previous.load_module = load
    journal.write('original_complete_lifetime_entry_requested', actual_command=command,
        source_hashes=hashes, original_RHS_and_Jacobian_block=8,
        extra_numerical_calls=0, original_acceptance_changed=False)
    try:
        return original.main()
    finally:
        previous.load_module = original_loader
        lifecycle.split_rhs = original_rhs_factory
        for restore in reversed(restorers):
            restore()
        save()
        journal.write('original_complete_lifetime_entry_return_or_exception',
            original_calls=calls, lifetime_adapters_installed=len(installations),
            owned_hooks_restored=True, accepted_BVP_inferred=False)


if __name__ == '__main__':
    main()
