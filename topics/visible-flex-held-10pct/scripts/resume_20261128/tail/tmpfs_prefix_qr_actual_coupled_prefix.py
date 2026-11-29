#!/usr/bin/env python3
"""Read the distinct actual tmpfs-prefix/native-memory DN source honestly.

The complete fifth reader's scientific acceptance block is reused unchanged.
Only its explicit producer/prefix resource identities change. A separate gate
binds the actual two-root layout; no earlier execution or field is relabelled.
This reader creates no new native request, audit, model solve or certificate.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
FROZEN = HERE/'integral_memory_qr_actual_coupled_prefix.py'
FROZEN_SHA256 = 'e1c0b75b55d78f97254ed7b05392f2046ee3be2ffbcd453f5d4daf46dc34c813'
COORDINATOR_SHA256 = '33f6f7e641fb124a3cdbecfb795098741bb96992a7ff3c8860c8d9d7bf348be7'
SCHEMA = 'original-lambda-one-native4-chord3-outer8-integral64-prefix-tmpfs-qr-native-memory-v1'
SOURCE_KIND = 'actual_lambda_one_integral64_tmpfs_prefix_qr_native_memory_final_physical_height'


def derived_source():
    source = FROZEN.read_text()
    if hashlib.sha256(source.encode()).hexdigest() != FROZEN_SHA256:
        raise ValueError('The frozen complete fifth actual physical-H reader changed')
    replacements = [
        ("CHORD_ENTRY = HERE/'continue_original_actual_dn_integral_memory_qr.py'",
         "CHORD_ENTRY = HERE/'continue_original_actual_dn_tmpfs_prefix_qr.py'"),
        ("CHORD_SHA = 'be1436fa1fee8e774fa5091ef913316fa71f4560cf8bc5d4f1e25e8ae751881a'",
         'CHORD_SHA = '+repr(COORDINATOR_SHA256)),
        ('import prefix_actual_dn_integral_qr_driver_v2 as qr_execution',
         'import prefix_actual_dn_tmpfs_qr_driver as qr_execution'),
        ("SCHEMA = 'original-lambda-one-native4-chord3-outer8-integral64-prefix-full-jacobian-qr-native-memory-v1'",
         'SCHEMA = '+repr(SCHEMA)),
        ("SOURCE_KIND = 'actual_lambda_one_integral64_full_jacobian_qr_native_memory_final_physical_height'",
         'SOURCE_KIND = '+repr(SOURCE_KIND)),
        ("wrapper = (HERE/'prefix_actual_dn_integral_qr_driver_v2.py').resolve()",
         "wrapper = (HERE/'prefix_actual_dn_tmpfs_qr_driver.py').resolve()"),
    ]
    adapted = source
    for before, after in replacements:
        if adapted.count(before) != 1:
            raise ValueError('A unique explicit physical-H reader identity anchor changed')
        adapted = adapted.replace(before, after)
    restored = adapted
    for before, after in reversed(replacements):
        if restored.count(after) != 1:
            raise ValueError('A declared reader identity edit is not uniquely reversible')
        restored = restored.replace(after, before)
    if restored != source:
        raise ValueError('An undeclared original scientific reader edit was introduced')
    return adapted, dict(original_reader=dict(path=str(FROZEN),sha256=FROZEN_SHA256),
        derived_complete_source_sha256=hashlib.sha256(adapted.encode()).hexdigest(),
        declared_identity_edits=[dict(before=a,after=b) for a,b in replacements],
        reverse_declared_edits_recovers_complete_original_reader=True,
        original_full_H_J_audit_physical_metric_mean_acceptance_changes=0)


_SOURCE, SOURCE_DERIVATION = derived_source()
_SCOPE = dict(__file__=str(Path(__file__).resolve()),
              __name__=__name__+'.explicit_source_bound_reader')
exec(compile(_SOURCE, '<explicit-actual-DN-tmpfs-prefix-reader>', 'exec'), _SCOPE)
for _name, _value in _SCOPE.items():
    if not _name.startswith('__') and _name not in ('accepted_coupled', 'main'):
        globals()[_name] = _value
_ORIGINAL_ACCEPTED = _SCOPE['accepted_coupled']


def accepted_coupled(source_run, coupling_summary):
    source_run = Path(source_run).resolve()
    summary_path = Path(coupling_summary).resolve()
    summary = json.loads(summary_path.read_text())
    layout = summary.get('additional_prefix_storage', {})
    root = Path(layout.get('prefix_tmpfs_root', '/'))
    actual = root/'actual'
    if (summary.get('schema') != SCHEMA or root == Path('/tmp')
            or Path('/tmp') not in root.parents or source_run != actual/'run.json'
            or layout.get('actual_prefix_outdir') != str(actual)
            or layout.get('native_work_directory') != str(summary_path.parent)
            or layout.get('native_mount', {}).get('filesystem_type') in (None, 'tmpfs', 'ramfs')
            or layout.get('original_native_binary_and_trace_directory_unchanged') is not True
            or layout.get('complete_original_prefix_output_and_three_stores_on_tmpfs') is not True
            or layout.get('original_512MiB_prefix_disk_minimum_retained') is not True
            or layout.get('native_active_phase_peak_RAM_not_bounded_by_prefix_estimate') is not True):
        raise ValueError('The independently declared full-prefix/native storage roots differ')
    predecessor = layout.get('original_fifth_coordination_source')
    expected = HERE/'continue_original_actual_dn_integral_memory_qr.py'
    if (not isinstance(predecessor, dict) or Path(predecessor.get('path', '')).resolve() != expected
            or predecessor.get('sha256') != 'be1436fa1fee8e774fa5091ef913316fa71f4560cf8bc5d4f1e25e8ae751881a'
            or sha(expected) != predecessor['sha256']):
        raise ValueError('The new resource source lost its exact unchanged scientific predecessor')
    return _ORIGINAL_ACCEPTED(source_run, summary_path)


# The original load_coupled_prefix body must call this additional gate too.
_SCOPE['accepted_coupled'] = accepted_coupled


def description():
    return dict(schema=SCHEMA, source_kind=SOURCE_KIND,
        source=ref(__file__), producer=ref(CHORD_ENTRY), source_derivation=SOURCE_DERIVATION,
        actual_prefix_entry=ref(qr_execution.__file__),
        existing_accepted_field_or_old_execution_relabelled=False,
        actual_positive_lambda_one_DN_input_available_to_this_source_check=False)


def main():
    # The frozen reader intentionally exposes Python APIs, not a CLI main.
    # This new source owns only its help/description command. Actual field
    # validation remains accepted_coupled(source_run, coupling_summary).
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe', action='store_true',
        help='Describe the exact source contract without reading a field')
    args = parser.parse_args()
    if not args.describe:
        parser.error('Use --describe, or import accepted_coupled/load_coupled_prefix for an actual field')
    print(json.dumps(description(), indent=2, allow_nan=False), flush=True)


if __name__ == '__main__':
    main()
