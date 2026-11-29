#!/usr/bin/env python3
"""Explicit sixth resource entry: tmpfs prefix, ordinary native4/chord3 DN.

The complete fifth coordination body is source-bound and changed only at the
declared prefix path/resource identity points below. The entire original
lambda-one gate, native preparation, eight-outer solve, physical-H binding,
full-J/audit acceptance and source checks remain. The native working directory
stays in the original ordinary work tree. This does not claim a RAM bound for
the separate native/typed-COO/SuperLU phase or run an unaccepted design field.
"""
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
FROZEN = HERE/'continue_original_actual_dn_integral_memory_qr.py'
FROZEN_SHA256 = 'be1436fa1fee8e774fa5091ef913316fa71f4560cf8bc5d4f1e25e8ae751881a'
SCHEMA = 'original-lambda-one-native4-chord3-outer8-integral64-prefix-tmpfs-qr-native-memory-v1'


def derived_source():
    source = FROZEN.read_text()
    if hashlib.sha256(source.encode()).hexdigest() != FROZEN_SHA256:
        raise ValueError('The complete frozen fifth DN coordination source changed')
    replacements = [
        ("SCHEMA = 'original-lambda-one-native4-chord3-outer8-integral64-prefix-full-jacobian-qr-native-memory-v1'",
         'SCHEMA = '+repr(SCHEMA)),
        ('import prefix_actual_dn_integral_qr_driver_v2 as qr_execution',
         'import prefix_actual_dn_tmpfs_qr_driver as qr_execution'),
        ("    parser.add_argument('--tail-warmup', type=float, nargs='*',",
         "    parser.add_argument('--prefix-tmpfs-root', type=Path, required=True,\n"
         "        help='Fresh private /tmp root for complete prefix output and all three stores')\n"
         "    parser.add_argument('--tail-warmup', type=float, nargs='*',"),
        ("    wrapper = Path(__file__).resolve().with_name('prefix_actual_dn_integral_qr_driver_v2.py')",
         "    wrapper = Path(__file__).resolve().with_name('prefix_actual_dn_tmpfs_qr_driver.py')"),
        ("    actual = out/'actual'",
         "    prefix_root = qr_execution.joint.ordinary_path(args.prefix_tmpfs_root.resolve(), must_exist=False)\n"
         "    if (prefix_root.exists() or prefix_root == Path('/tmp')\n"
         "            or Path('/tmp') not in prefix_root.parents\n"
         "            or qr_execution.phase.filesystem(prefix_root.parent)['filesystem_type'] != 'tmpfs'):\n"
         "        raise ValueError('Use a fresh explicitly owned actual /tmp prefix root')\n"
         "    native_mount = qr_execution.phase.filesystem(out)\n"
         "    if native_mount['filesystem_type'] in ('tmpfs', 'ramfs'):\n"
         "        raise ValueError('Native output must remain on the original non-memory-backed work filesystem')\n"
         "    actual = prefix_root/'actual'"),
        ("    env = dict(os.environ, PYTHONUNBUFFERED='1',",
         "    state['additional_prefix_storage'] = dict(\n"
         "        prefix_tmpfs_root=str(prefix_root), actual_prefix_outdir=str(actual),\n"
         "        native_work_directory=str(out), native_mount=native_mount,\n"
         "        original_native_binary_and_trace_directory_unchanged=True,\n"
         "        complete_original_prefix_output_and_three_stores_on_tmpfs=True,\n"
         "        original_512MiB_prefix_disk_minimum_retained=True,\n"
         "        native_active_phase_peak_RAM_not_bounded_by_prefix_estimate=True,\n"
         "        original_fifth_coordination_source=reference(\n"
         "            Path(__file__).with_name('continue_original_actual_dn_integral_memory_qr.py')))\n"
         "    env = dict(os.environ, PYTHONUNBUFFERED='1',"),
        ("        files.extend([ORIGINAL_ENTRY, *qr_execution.source_files()])",
         "        files.extend([ORIGINAL_ENTRY,\n"
         "            Path(__file__).with_name('continue_original_actual_dn_integral_memory_qr.py'),\n"
         "            *qr_execution.source_files()])"),
        ("qr_execution.check_execution(actual/'actual-dn-integral64-qr-execution.json',",
         'qr_execution.check_execution(actual/qr_execution.TERMINAL_NAME,'),
    ]
    adapted = source
    records = []
    for before, after in replacements:
        if adapted.count(before) != 1:
            raise ValueError('A unique explicit DN storage/source anchor changed')
        adapted = adapted.replace(before, after)
        records.append(dict(before=before, after=after))
    restored = adapted
    for before, after in reversed(replacements):
        if restored.count(after) != 1:
            raise ValueError('A declared DN source edit is not uniquely reversible')
        restored = restored.replace(after, before)
    if restored != source:
        raise ValueError('An undeclared change to the complete original DN body was introduced')
    return adapted, dict(original_source=dict(path=str(FROZEN),sha256=FROZEN_SHA256),
        derived_complete_source_sha256=hashlib.sha256(adapted.encode()).hexdigest(),
        declared_source_edits=records,
        reverse_declared_storage_and_identity_edits_recovers_complete_original_source=True,
        mathematical_or_original_acceptance_body_changes=0,
        copied_or_relabelled_old_execution_report=False)


_SOURCE, SOURCE_DERIVATION = derived_source()
_SCOPE = dict(__file__=str(Path(__file__).resolve()),
              __name__=__name__+'.explicit_source_bound_body')
exec(compile(_SOURCE, '<explicit-DN-prefix-tmpfs-coordination>', 'exec'), _SCOPE)
# Expose the original read-only helper API used by the corresponding reader.
for _name, _value in _SCOPE.items():
    if not _name.startswith('__') and _name != 'main':
        globals()[_name] = _value


def description():
    return dict(schema=SCHEMA, source=reference(__file__),
        scope=__doc__, source_derivation=SOURCE_DERIVATION,
        actual_prefix_entry=reference(qr_execution.__file__),
        actual_prefix_resource_profile=qr_execution.RESOURCE_PROFILE,
        old_fifth_source_file_changed=False,
        native4_chord3_outer8_and_complete_physical_H_J_audit_gates_retained=True,
        positive_lambda_one_or_native_execution_claimed=False)


def main():
    if sys.argv[1:] == ['--describe']:
        print(json.dumps(description(), indent=2, allow_nan=False), flush=True)
        return 0
    return _SCOPE['main']()


if __name__ == '__main__':
    sys.exit(main())
