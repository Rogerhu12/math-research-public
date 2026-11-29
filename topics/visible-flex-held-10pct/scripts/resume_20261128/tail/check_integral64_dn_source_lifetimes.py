#!/usr/bin/env python3
"""Check source hooks only: no factory, integral, BVP, Jacobian or native run.

Two explicitly transparent test wrappers reproduce the permitted nested
portable.module topology. This is a structural ownership check, not execution
of the complete inner solver or a positive scientific acceptance fixture.
"""
import os
for _key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_key] = '1'

import argparse
import hashlib
import inspect
import json
from pathlib import Path
import resource
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prefix_actual_dn_integral_qr_driver_v2 as entry


def transparent(inner):
    def call(name, path):
        return inner(name, path)
    return call


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--original-notes', type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise FileExistsError('Keep each real source-only observation separately')
    sys.path[:0] = [str(args.original_notes.resolve()), str(entry.ROOT),
                   str(entry.DESIGN), str(entry.ANALYTIC)]
    started = time.monotonic()
    sources = [HERE/name for name in (
        'prefix_actual_dn_integral_qr_driver_v2.py',
        'continue_original_actual_dn_integral_memory_qr.py',
        'integral_memory_qr_actual_coupled_prefix.py',
        'run_lambda_one_actual_dn_integral_memory_qr.py')]
    for source in sources:
        compile(source.read_text(), str(source), 'exec')
    helpers = []
    for source in (sources[0], sources[1], sources[3]):
        result = subprocess.run([sys.executable, str(source), '--help'],
                                text=True, capture_output=True, check=False)
        if result.returncode:
            raise RuntimeError(str(source)+': '+result.stderr)
        helpers.append(dict(source=entry.ref(source), returncode=result.returncode,
            stdout_sha256=hashlib.sha256(result.stdout.encode()).hexdigest()))
    reader = entry.module('_integral64_source_only_reader', sources[2])
    coordinator = entry.module('_integral64_source_only_coordinator', sources[1])
    if (reader.CHORD_SHA != entry.sha(sources[1])
            or reader.qr_execution.SCHEMA != entry.SCHEMA
            or coordinator.qr_execution.SCHEMA != entry.SCHEMA):
        raise ValueError('The new provider does not select the actual v2 source')

    old = entry.previous()
    original_inventory = old.source_files
    expected_inventory = entry.corrected_inventory(original_inventory())
    restore_inventory = entry.install_inventory_correction(old)
    try:
        if old.source_files() != expected_inventory:
            raise ValueError('The actual original inventory callback was not corrected')
        for source in old.source_files():
            entry.sha(source)
    finally:
        restore_inventory()
    if old.source_files is not original_inventory:
        raise ValueError('The source-inventory callback was not restored')

    event = entry.module('_integral64_source_only_real_event', entry.EVENT)
    owner = event.previous.original.storage_driver.previous
    record = dict(actual_installations=[], inner_original_call_active=False)
    original_loader, selected_loader, restorers = entry.install_before_factory(owner, record)
    dead_restore = None
    selected = None
    material = None
    original_methods = None
    active_rejected = False
    try:
        portable = owner.load_module('_integral64_source_only_portable', entry.PORTABLE)
        selected = portable.module
        captured = inspect.getclosurevars(selected).nonlocals['original_module']
        portable.module = transparent(transparent(selected))
        factory = portable.module('_integral64_source_only_factory', entry.FACTORY)
        material = sys.modules[factory.MaterialFlattenedSupportCore.__module__]
        original_methods = (
            inspect.getclosurevars(material.MaterialFlattenedSupportCore._position_integral)
                .nonlocals['original'],
            inspect.getclosurevars(material.MaterialFlattenedSupportCore._weighted_integral)
                .nonlocals['original'])
        if len(record['actual_installations']) != 1:
            raise ValueError('The real material integral adapter was not installed once')
        statistics = entry.check_installation(record['actual_installations'][0])
        if any(value != 0 for row in statistics.values() for value in row.values()):
            raise ValueError('This source-only check unexpectedly called an integral')
        dead = event.previous.dead_arrays
        dead_record, dead_restore = dead.install(material)
        # This is the real inner-then-outer class restoration order, without
        # constructing the class or calling any numerical method.
        dead_restore()
        dead_restore = None
        record['inner_original_call_active'] = True
        before = portable.module
        try:
            restorers[0]()
        except RuntimeError:
            active_rejected = True
        if not active_rejected or portable.module is not before:
            raise ValueError('A private loader chain was retired during an active call')
        record['inner_original_call_active'] = False
    finally:
        record['inner_original_call_active'] = False
        if dead_restore is not None:
            dead_restore()
        if owner.load_module is not selected_loader:
            raise RuntimeError('The source-only loader owner changed')
        owner.load_module = original_loader
        for restore in reversed(restorers):
            restore()
    if (portable.module is not captured
            or record['private_portable_modules_loaded'] != 1
            or record['private_portable_modules_restored'] != 1
            or owner.load_module is not original_loader):
        raise ValueError('The complete private source-only loader chain did not restore')
    current = (material.MaterialFlattenedSupportCore._position_integral,
               material.MaterialFlattenedSupportCore._weighted_integral)
    if current != original_methods:
        raise ValueError('The original material integral methods did not restore')
    source_hashes = {str(path): entry.sha(path) for path in entry.source_files()}
    result = dict(kind='integral64_DN_v2_source_lifetime_preparation',
        status='source_compile_help_import_and_zero_call_lifetime_checks_returned',
        source=entry.ref(__file__), selected_entry=entry.ref(entry.__file__),
        source_hashes=source_hashes,
        provider_sources=[entry.ref(path) for path in sources],
        compile_count=len(sources), help_results=helpers,
        provider_schema=coordinator.SCHEMA, source_kind=reader.SOURCE_KIND,
        original_inventory_correction=entry.inventory_correction(),
        original_inventory_callback_restored=True,
        transparent_synthetic_nested_wrappers=2,
        actual_original_inner_main_executed=False,
        active_loader_retirement_rejected_without_mutation=active_rejected,
        actual_material_integral_installation=record['actual_installations'][0],
        original_dead_array_installation=dead_record,
        private_portable_modules_loaded=record['private_portable_modules_loaded'],
        private_portable_modules_restored=record['private_portable_modules_restored'],
        owned_loader_and_class_methods_restored=True,
        source_only=True, factory_function_called=False, core_constructed=False,
        original_integral_calls=0, model_BVP_J_native_executed=False,
        accepted_field_inferred=False,
        seconds=time.monotonic()-started,
        maximum_own_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open('x') as stream:
        stream.write(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps(dict(status=result['status'], report=entry.ref(args.out),
        seconds=result['seconds'], maximum_own_RSS_KiB=result['maximum_own_RSS_KiB']),
        allow_nan=False), flush=True)


if __name__ == '__main__':
    main()
