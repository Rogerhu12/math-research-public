#!/usr/bin/env python3
"""Keep the actual complete prefix solve and bound independent integral rows.

This outer entry installs the separately checked material integral adapter on
the actual factory module before its first core and before the existing two
dead-array release adapter.  Every original angle, Gauss node, parameter
column, state, complete Jacobian, storage gate and scientific gate is retained.
The original event/lifetime/full-J entry remains a frozen delegated source.
"""
import argparse
import datetime
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prefix_complete_jacobian_event_driver as previous

EXPECTED_PREVIOUS = 'b231215d60dacc791ea0be3b340569ca45ce7f903897c860efa1b5621e272c5a'
EXPECTED_ADAPTER = 'eef095afe2bf520158455c05806c123d633c64cebdc057634182934f8c38c5d8'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_adapter(path):
    name = '_held10_actual_prefix_complete_integral_row_storage'
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    sys.modules[name] = value
    spec.loader.exec_module(value)
    return value


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--material-integral-adapter', type=Path)
    parser.add_argument('--material-integral-adapter-sha256')
    options, arguments = parser.parse_known_args()
    actual_command = list(sys.argv)
    if sha(previous.__file__) != EXPECTED_PREVIOUS:
        raise ValueError('The original complete event/lifetime/full-J entry changed')
    if '--help' in arguments or '-h' in arguments:
        sys.argv = [str(Path(previous.__file__).resolve()), *arguments]
        return previous.main()
    if options.material_integral_adapter is None:
        raise ValueError('The actual material integral adapter must be explicit')
    adapter_path = options.material_integral_adapter.resolve()
    if (options.material_integral_adapter_sha256 != EXPECTED_ADAPTER
            or sha(adapter_path) != EXPECTED_ADAPTER):
        raise ValueError('The independently checked complete integral adapter changed')
    if arguments.count('--outdir') != 1 or arguments.count('--core-module') != 1:
        raise ValueError('One new output and the actual original factory are required')
    out = Path(arguments[arguments.index('--outdir')+1]).resolve()
    factory = Path(arguments[arguments.index('--core-module')+1]).resolve()
    expected_factory = HERE.parents[1]/'resume_m3/material_support_factory.py'
    if factory != expected_factory:
        raise ValueError('This entry consumes the original actual material factory')
    portable = HERE.parents[1]/'resume_m3/portable_prefix_continue.py'
    receipt = out.with_name(out.name+'-complete-integral-storage-execution.json')
    if out.exists() or receipt.exists():
        raise FileExistsError('A fresh complete-prefix output and receipt are required')
    adapter = load_adapter(adapter_path)
    started = time.monotonic()
    record = dict(
        kind='original_complete_prefix_with_bounded_independent_material_integrals',
        status='starting_original_complete_prefix_integral_storage_entry',
        started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        actual_command=actual_command,
        source_hashes={str(Path(__file__).resolve()): sha(__file__),
            str(Path(previous.__file__).resolve()): EXPECTED_PREVIOUS,
            str(adapter_path): EXPECTED_ADAPTER,
            str(factory): sha(factory), str(portable): sha(portable)},
        position_integral_rows=64, weighted_integral_rows=64,
        original_radial_RHS_and_Jacobian_block=8,
        complete_angle_nodes_Gauss_weights_and_parameter_columns_retained=True,
        original_outer_center_cumsum_mean_and_complete_evaluate_cache_retained=True,
        original_complete_partial_CSR_factor_storage_and_all_gates_retained=True,
        extra_model_or_Jacobian_calls=0, accepted_BVP_inferred=False,
        actual_installations=[])

    def save():
        temporary = receipt.with_suffix(receipt.suffix+'.tmp')
        temporary.write_text(json.dumps(record, indent=2, allow_nan=False)+'\n')
        temporary.replace(receipt)

    save()
    loader_owner = previous.previous.original.storage_driver.previous
    original_loader = loader_owner.load_module
    restorers = []

    def load(name, filename):
        loaded = original_loader(name, filename)
        if Path(filename).resolve() != portable:
            return loaded
        original_module = loaded.module

        def module(source_name, source_filename):
            actual = original_module(source_name, source_filename)
            if Path(source_filename).resolve() == factory:
                material = sys.modules[actual.MaterialFlattenedSupportCore.__module__]
                installation, restore = adapter.install(
                    material, position_rows=64, weighted_rows=64)
                restorers.append(restore)
                record['actual_installations'].append(installation)
                material_path = Path(material.__file__).resolve()
                record['source_hashes'][str(material_path)] = sha(material_path)
                record['last_actual_installation_utc'] = (
                    datetime.datetime.now(datetime.timezone.utc).isoformat())
                record['installation_before_original_dead_array_adapter_and_first_core'] = True
                save()
            return actual

        loaded.module = module
        restorers.append(lambda: setattr(loaded, 'module', original_module))
        return loaded

    loader_owner.load_module = load
    sys.argv = [str(Path(previous.__file__).resolve()), *arguments]
    try:
        result = previous.main()
        if len(record['actual_installations']) != 1:
            raise ValueError('Expected one actual complete material integral installation')
        record['status'] = 'original_complete_prefix_entry_returned'
        return result
    except BaseException as error:
        record.update(status='original_complete_prefix_entry_interrupted_or_failed',
            actual_exception=type(error).__module__+'.'+type(error).__qualname__+': '+str(error))
        raise
    finally:
        loader_owner.load_module = original_loader
        for restore in reversed(restorers):
            restore()
        record.update(seconds=time.monotonic()-started,
            finished_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            owned_loader_and_integral_hooks_restored=True)
        save()
        print(json.dumps(dict(status=record['status'], receipt=str(receipt),
                              sha256=sha(receipt))), flush=True)


if __name__ == '__main__':
    main()
