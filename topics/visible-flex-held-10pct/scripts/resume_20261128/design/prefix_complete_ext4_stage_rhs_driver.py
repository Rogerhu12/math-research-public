#!/usr/bin/env python3
"""Fresh ordinary-disk complete stage with one-shot RHS and read-only records.

The optional initial-core observer is the already executed original observer
body with an explicit new full-J delegate. The already executed one-shot RHS
matcher and existing-table capture are retained. Every new Jacobian uses the
original complete assembly; no same-state retained matrix is installed.
"""
import datetime
import hashlib
import inspect
import json
from pathlib import Path
import sys
import textwrap

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'analytic')]
import prefix_complete_ext4_stage_driver as ordinary
import prefix_retained_csr_core_rule_driver as observer_original
import initial_domain_rhs_one_shot_memo as memo
import capture_actual_material_integral_tables as capture

EXPECTED_ORDINARY = 'c9ed631a35985d98184fda4d5448f5eab55e4f1adb82b085612eb8998e5035c4'
EXPECTED_OBSERVER = '13c0bc0d37e6a9f1f41ebd429557af0ce02d343bef745b96111423bcbf772ab8'
EXPECTED_MEMO = 'c3ea4a45e4efa171f07e5a120bd6a45333006e2e881975cd64aaf6a39b7307e1'
EXPECTED_CAPTURE = 'fa8b5b199549596bf1278c886e455bdbc6e8e8e3134fa9242a0f7e4a7fc9a949'


def ref(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=ordinary.sha(path))


for _module, _expected in ((ordinary, EXPECTED_ORDINARY), (observer_original, EXPECTED_OBSERVER),
                           (memo, EXPECTED_MEMO), (capture, EXPECTED_CAPTURE)):
    if ref(_module.__file__)['sha256'] != _expected:
        raise ValueError('A frozen complete numerical or metadata source changed')

_SOURCE = textwrap.dedent(inspect.getsource(observer_original.main))
_CHANGES = [
    ("previous_path = HERE/'prefix_retained_csr_tmpfs_driver.py'",
     "previous_path = HERE/'prefix_complete_ext4_stage_driver.py'"),
    ("previous = importlib.import_module('prefix_retained_csr_tmpfs_driver')",
     "previous = importlib.import_module('prefix_complete_ext4_stage_driver')"),
    ("root = Path(option(forwarded, '--tmpfs-root')).resolve()",
     "root = Path(option(forwarded, '--numerical-root')).resolve()"),
    ("            phase = importlib.import_module('prefix_tmpfs_post_qr_phase_driver')\n"
     "            loader_owner = phase.original.original.previous.previous.original.storage_driver.previous\n",
     "            loader_owner = previous.integral.previous.previous.original.storage_driver.previous\n"),
    ("delegated_retained_entry_command=list(sys.argv)",
     "delegated_original_full_stage_command=list(sys.argv)"),
    ("All retained-CSR/phase/scientific arguments pass unchanged to the ",
     "All ordinary-stage/scientific arguments pass unchanged to the "),
    ("The frozen retained-CSR execution entry changed",
     "The frozen original full-stage execution entry changed"),
]
_DERIVED = _SOURCE
for _before, _after in _CHANGES:
    if _DERIVED.count(_before) != 1:
        raise RuntimeError('The exact already executed optional observer anchor changed')
    _DERIVED = _DERIVED.replace(_before, _after)
_INVERSE = _DERIVED
for _before, _after in reversed(_CHANGES):
    if _INVERSE.count(_after) != 1:
        raise RuntimeError('The exact declared observer replacement is ambiguous')
    _INVERSE = _INVERSE.replace(_after, _before)
if _INVERSE != _SOURCE:
    raise RuntimeError('The original complete optional observer body was not retained')
_NAMESPACE = dict(observer_original.main.__globals__)
_NAMESPACE.update(__file__=__file__, __doc__=__doc__, EXPECTED_PREVIOUS=EXPECTED_ORDINARY)
exec(compile(_DERIVED, '<ordinary-complete-stage-original-core-observer>', 'exec'), _NAMESPACE)
core_main = _NAMESPACE['main']


def main():
    if '--help' in sys.argv or '-h' in sys.argv:
        return core_main()
    command = list(sys.argv)
    root = Path(ordinary.option(command, '--numerical-root')).resolve()
    command_record = Path(ordinary.option(command, '--core-rule-command-record')).resolve(strict=True)
    if command_record != Path(ordinary.option(command, '--stage-command-record')).resolve(strict=True):
        raise ValueError('The numerical and optional observers must bind the same immutable command')
    declared = json.loads(command_record.read_text())['command']
    actual = [sys.executable, '-u', *command]
    if '--prepare-only' in actual:
        if actual.count('--prepare-only') != 1:
            raise ValueError('Only one explicit source-only preparation flag is allowed')
        actual.remove('--prepare-only')
    if actual != declared:
        raise ValueError('The actual complete-stage OS arguments differ from their command record')
    if '--prepare-only' in command:
        return core_main()
    output = root / 'actual-existing-material-integral-tables.json'
    journal = root / 'optional-existing-material-tables-observation.json'
    original_arm = memo.OneShotInitialRHS.arm
    loader_owner = ordinary.integral.previous.previous.original.storage_driver.previous
    record = dict(kind='optional_existing_core_integral_table_capture_at_actual_domain_return',
        source=ref(__file__), capture_source=ref(capture.__file__),
        actual_OS_command=command, actual_command_record=ref(command_record),
        capture_attempted=False, capture_returned=False, metadata_errors=[],
        extra_model_integral_field_RHS_or_Jacobian_calls=0,
        original_mathematical_gates_changed=False, original_arm_restored=False,
        original_optional_observer_body_inverse_identity_checked=True,
        original_one_shot_same_instance_matcher_retained=True,
        original_full_fresh_Jacobian_assembly_retained=True)

    def save():
        if not root.is_dir():
            return
        try:
            temporary = journal.with_suffix('.json.tmp')
            temporary.write_text(json.dumps(record, indent=2, allow_nan=False) + '\n')
            temporary.replace(journal)
        except Exception as error:
            record['metadata_write_error'] = type(error).__name__ + ': ' + str(error)

    def arm(cache, obj, t, y, p, result):
        if not record['capture_attempted']:
            record['capture_attempted'] = True
            try:
                contexts = {'actual_command': ref(command_record)}
                for label, filename in (
                        ('actual_initial_context', 'actual-binary-core-rule-initial-context.json'),
                        ('actual_binary_rule', 'actual-binary-core-rule.json')):
                    path = root / filename
                    if path.is_file():
                        contexts[label] = ref(path)
                capture.capture_actual_material_tables(obj._core, output, context_refs=contexts)
                record['capture_returned'] = True
                record['actual_complete_manifest'] = ref(output)
                record['actual_capture_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
            except Exception as error:
                record['metadata_errors'].append(type(error).__name__ + ': ' + str(error))
            save()
        return original_arm(cache, obj, t, y, p, result)

    restore_memo = None
    memo.OneShotInitialRHS.arm = arm
    try:
        _, restore_memo = memo.install(loader_owner,
            Path(ordinary.option(command, '--outdir')), command_record)
        return core_main()
    finally:
        try:
            if restore_memo is not None:
                restore_memo()
        finally:
            if memo.OneShotInitialRHS.arm is arm:
                memo.OneShotInitialRHS.arm = original_arm
            else:
                record['metadata_errors'].append('The optional arm owner changed; no foreign hook overwritten')
            record['original_arm_restored'] = memo.OneShotInitialRHS.arm is original_arm
            record['finished_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
            save()


if __name__ == '__main__':
    sys.exit(main())
