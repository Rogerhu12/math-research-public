#!/usr/bin/env python3
"""Record existing core tables at the actual domain return, then reuse one RHS.

The optional capture reads the already existing core and performs no model or
integral evaluation. Ordinary metadata errors do not block the original solve.
All numerical work and exact one-shot matching stay in the frozen prior entry.
"""
import datetime
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'analytic')]
import prefix_retained_csr_ext4_initial_rhs_driver as previous
import initial_domain_rhs_one_shot_memo as memo
import capture_actual_material_integral_tables as capture

EXPECTED_PREVIOUS = 'ef2659548f22d4eb9bd5c0c6caa4188f314db2ead42b63e6f4dc21d9a9bda86a'
EXPECTED_MEMO = 'c3ea4a45e4efa171f07e5a120bd6a45333006e2e881975cd64aaf6a39b7307e1'
EXPECTED_CAPTURE = 'fa8b5b199549596bf1278c886e455bdbc6e8e8e3134fa9242a0f7e4a7fc9a949'


def ref(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def option(command, flag):
    if command.count(flag) != 1:
        raise ValueError('One exact original option is required: ' + flag)
    return command[command.index(flag) + 1]


def main():
    for module, expected in ((previous, EXPECTED_PREVIOUS), (memo, EXPECTED_MEMO),
                             (capture, EXPECTED_CAPTURE)):
        if ref(module.__file__)['sha256'] != expected:
            raise ValueError('A frozen actual numerical or metadata source changed')
    if '--help' in sys.argv or '-h' in sys.argv or '--prepare-only' in sys.argv:
        return previous.main()
    command = list(sys.argv)
    root = Path(option(command, '--numerical-root')).resolve()
    command_record = Path(option(command, '--core-rule-command-record'))
    output = root / 'actual-existing-material-integral-tables.json'
    journal = root / 'optional-existing-material-tables-observation.json'
    original_arm = memo.OneShotInitialRHS.arm
    record = dict(kind='optional_existing_core_integral_table_capture_at_actual_domain_return',
        source=ref(__file__), capture_source=ref(capture.__file__),
        actual_OS_command=command, actual_command_record=ref(command_record),
        capture_attempted=False, capture_returned=False, metadata_errors=[],
        extra_model_integral_field_RHS_or_Jacobian_calls=0,
        original_mathematical_gates_changed=False, original_arm_restored=False)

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
        # The existing arm and all actual mathematical exceptions retain their
        # own original behavior, outside this optional metadata exception scope.
        return original_arm(cache, obj, t, y, p, result)

    memo.OneShotInitialRHS.arm = arm
    try:
        return previous.main()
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
