#!/usr/bin/env python3
"""Optional metadata-only actual-core observer around the retained-CSR entry.

The actual portable loader and build_classes return provide the existing
Base; the already checked observer reads the first real original initial
return. No additional core, quadrature, field, RHS or Jacobian is evaluated.
Ordinary metadata setup/write errors are recorded and leave the solve running.
"""
import argparse
import datetime
import hashlib
import importlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
EXPECTED_PREVIOUS = '9ae00b86a8e5c1413379e3c1bf53df9fbe37650f2d83a73ce87ee0b0c2cf823f'
EXPECTED_OBSERVER = 'a6d53bb2230962708572e997ad7b6494c03bdb32968262dee07be886e691633e'
EXPECTED_CAPTURE = 'db07ca7878830cf2259dbf2859a3ea47b6808210f3dc4140f0b231d0f3df8287'
EXPECTED_PORTABLE = '6dafa9551d5ae4a4f4d59e1b2d4c177efdc6b823e0a7ade826974e4ecdc5c9ea'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ref(path):
    path = Path(path).resolve()
    return dict(path=str(path), sha256=sha(path))


def option(arguments, flag):
    if arguments.count(flag) != 1:
        raise ValueError('Expected one actual original option: '+flag)
    return arguments[arguments.index(flag)+1]


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog=(
        'All retained-CSR/phase/scientific arguments pass unchanged to the '
        'frozen previous entry. The command record must be immutable.'))
    parser.add_argument('--core-rule-command-record', type=Path, required=True)
    args, forwarded = parser.parse_known_args()
    actual_argv = list(sys.argv)
    previous_path = HERE/'prefix_retained_csr_tmpfs_driver.py'
    if sha(previous_path) != EXPECTED_PREVIOUS:
        raise ValueError('The frozen retained-CSR execution entry changed')
    sys.path[:0] = [str(HERE), str(BASE/'tail'), str(BASE/'analytic')]
    previous = importlib.import_module('prefix_retained_csr_tmpfs_driver')
    old_argv = sys.argv
    sys.argv = [str(previous_path), *forwarded]
    if '--prepare-only' in forwarded:
        try:
            return previous.main()
        finally:
            sys.argv = old_argv

    root = Path(option(forwarded, '--tmpfs-root')).resolve()
    science = forwarded[forwarded.index('--')+1:]
    output = root/'actual-binary-core-rule.json'
    sidecar = root/'optional-core-rule-loader-execution.json'
    record = dict(kind='optional_original_portable_initial_core_rule_observation',
        source=ref(__file__), previous_source=ref(previous_path),
        actual_OS_command=actual_argv, delegated_retained_entry_command=list(sys.argv),
        started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        actual_observer_installations=[], metadata_errors=[],
        additional_model_or_RHS_or_Jacobian_calls=0,
        additional_solver_or_acceptance_gate=False,
        numerical_original_entry_restarted_for_capture=False,
        owned_metadata_hooks_restored=False)
    restorers = []
    loader_owner = original_loader = wrapper_loader = None

    def save():
        if not root.is_dir():
            return
        try:
            temporary = sidecar.with_suffix('.json.tmp')
            temporary.write_text(json.dumps(record, indent=2, allow_nan=False)+'\n')
            temporary.replace(sidecar)
        except Exception as error:
            record['last_metadata_write_error'] = type(error).__name__+': '+str(error)

    def failed(where, error):
        record['metadata_errors'].append(dict(where=where,
            error=type(error).__module__+'.'+type(error).__qualname__+': '+str(error)))
        save()

    try:
        try:
            observer_path = BASE/'analytic/observe_actual_core_rule_at_initial.py'
            capture_path = BASE/'analytic/actual_binary_gauss12_rule.py'
            portable = BASE.parent/'resume_m3/portable_prefix_continue.py'
            for path, expected in ((observer_path, EXPECTED_OBSERVER),
                                   (capture_path, EXPECTED_CAPTURE),
                                   (portable, EXPECTED_PORTABLE)):
                if sha(path) != expected:
                    raise ValueError('The declared optional metadata source changed: '+str(path))
            observer = importlib.import_module('observe_actual_core_rule_at_initial')
            phase = importlib.import_module('prefix_tmpfs_post_qr_phase_driver')
            loader_owner = phase.original.original.previous.previous.original.storage_driver.previous
            original_loader = loader_owner.load_module
            factory_path = Path(option(science, '--core-module')).resolve()
            coupler_path = Path(option(science, '--source-topic')).resolve()/'scripts/db6f-prefix-coupled.py'
            contexts = {'actual_command': ref(args.core_rule_command_record)}
            for flag in ('--raw-restart', '--profile', '--chart', '--port', '--core-config'):
                contexts[flag[2:].replace('-', '_')] = ref(option(science, flag))
            record['optional_sources'] = dict(observer=ref(observer_path), capture=ref(capture_path),
                                               original_portable=ref(portable))
            record['immutable_actual_inputs'] = contexts

            def load(name, filename):
                loaded = original_loader(name, filename)
                if Path(filename).resolve() != portable:
                    return loaded
                original_module = loaded.module
                couplers = []

                def module(source_name, source_filename):
                    actual = original_module(source_name, source_filename)
                    source_path = Path(source_filename).resolve()
                    try:
                        if source_path == coupler_path:
                            couplers.append(actual)
                        elif source_path == factory_path:
                            if len(couplers) != 1:
                                raise ValueError('The actual original coupler must precede this factory')
                            adaptive = couplers[0].adaptive
                            original_build = adaptive.build_classes

                            def build(*values, **keywords):
                                result = original_build(*values, **keywords)
                                try:
                                    if record['actual_observer_installations']:
                                        raise ValueError('Only the first actual original Base is observed')
                                    _, actual_base = result
                                    installation, restore = observer.install_on_original_base(
                                        actual_base, output, context_refs=contexts)
                                    record['actual_observer_installations'].append(installation)
                                    restorers.append(restore)
                                    record['actual_build_return_observed_before_original_exact_lift'] = True
                                    save()
                                except Exception as error:
                                    failed('actual_build_return_metadata_installation', error)
                                return result

                            adaptive.build_classes = build

                            def restore_build():
                                if adaptive.build_classes is build:
                                    adaptive.build_classes = original_build
                                else:
                                    record['metadata_errors'].append(dict(where='restore_build',
                                        error='Another hook owns the actual build_classes; not overwritten'))
                            restorers.append(restore_build)
                    except Exception as error:
                        failed('actual_portable_module_metadata_boundary', error)
                    return actual

                loaded.module = module

                def restore_module():
                    if loaded.module is module:
                        loaded.module = original_module
                    else:
                        record['metadata_errors'].append(dict(where='restore_module',
                            error='Another hook owns portable.module; not overwritten'))
                restorers.append(restore_module)
                return loaded

            wrapper_loader = load
            loader_owner.load_module = wrapper_loader
            record['optional_loader_boundary_installed'] = True
        except Exception as error:
            failed('optional_metadata_setup', error)
        return previous.main()
    finally:
        if loader_owner is not None and wrapper_loader is not None:
            if loader_owner.load_module is wrapper_loader:
                loader_owner.load_module = original_loader
            else:
                record['metadata_errors'].append(dict(where='restore_loader',
                    error='Another hook owns load_module; not overwritten'))
        for restore in reversed(restorers):
            try:
                restore()
            except Exception as error:
                failed('owned_optional_metadata_restore', error)
        record['owned_metadata_hooks_restored'] = not any(
            row['where'].startswith('restore') or row['where']=='owned_optional_metadata_restore'
            for row in record['metadata_errors'])
        record['finished_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        sys.argv = old_argv
        save()


if __name__ == '__main__':
    sys.exit(main())
