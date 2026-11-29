#!/usr/bin/env python3
"""Retire only the exact old tmpfs bin after joined, verified ext4 relocation.

This never deletes a candidate, layout, owner, checkpoint, field, new copy or
directory. It requires the real light-waiter join, real copy join, and the
actual new-location metadata preparation. No matrix arithmetic is performed.
"""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import relocate_retained_CSR_to_ext4 as copy

EXPECTED_COPY = '086d62e9b93e56d90d7238341773876f6c4cc5cecd39072c0a587cc957662ab3'


def option(values, name):
    if values.count(name) != 1:
        raise ValueError('One literal actual command option is required: ' + name)
    return values[values.index(name) + 1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('relocation', 'copy-terminal', 'reader-preparation', 'waiter-join'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--relocation-sha256', required=True)
    args = parser.parse_args()
    if copy.sha(copy.__file__) != EXPECTED_COPY or copy.sha(args.relocation) != args.relocation_sha256:
        raise ValueError('The actual full-copy source/receipt changed')
    relocation = json.loads(args.relocation.read_text())
    if (relocation.get('kind') != copy.KIND or relocation.get('copy_complete_fsynced') is not True
            or relocation.get('all_copy_and_verification_descriptors_closed') is not True
            or relocation.get('independent_regular_copy_no_symlink_or_hardlink') is not True
            or relocation.get('original_layout_and_candidate_unchanged') is not True):
        raise ValueError('Require the actual complete independent copy')
    copy.check_no_numeric_waiter(args.waiter_join)
    terminal = json.loads(args.copy_terminal.read_text())
    if (terminal.get('event') != 'actual_original_command_joined'
            or terminal.get('actual_returncode') != 0
            or terminal.get('owned_session_cleanup', {}).get('remaining_live_members') != 0):
        raise ValueError('The copying process must really have joined with no live members')
    first = json.loads((args.copy_terminal.parent / 'first-original-command-started.json').read_text())
    command_path = Path(first['command_record'])
    if copy.sha(command_path) != first['command_record_sha256']:
        raise ValueError('The actual successful copy command changed')
    command = json.loads(command_path.read_text())['command']
    if first['command'] != command or Path(option(command, '--outdir')).resolve() != args.relocation.parent.resolve():
        raise ValueError('The joined copier must identify this relocation')
    preparation = json.loads(args.reader_preparation.read_text())
    if preparation.get('actual_prepare_returncode') != 0 or preparation.get('numerical_root_created') is not False:
        raise ValueError('The real ordinary-disk reader preparation must have passed without a numerical root')
    prepared_command = copy.read_reference(preparation['command'])['command']
    if (Path(option(prepared_command, '--relocation-record')).resolve() != args.relocation.resolve()
            or Path(option(prepared_command, '--numerical-root')).exists()):
        raise ValueError('The actual new-location preparation differs or a numerical task has started')
    for name in ('source_candidate', 'source_layout', 'source_owner', 'destination_owner',
                 'migration_owner', 'original_numerical_terminal', 'cancelled_prelaunch_waiter'):
        copy.read_reference(relocation[name])
    original_terminal = copy.read_reference(relocation['original_numerical_terminal'])
    if original_terminal.get('owned_session_cleanup', {}).get('remaining_live_members') != 0:
        raise ValueError('The original numerical process still has live members')
    source = Path(relocation['source_backing']['path'])
    destination = Path(relocation['destination_backing']['path'])
    if source.is_symlink() or destination.is_symlink() or source == destination:
        raise ValueError('No aliases may replace the exact independent files')
    for path, info in ((source, relocation['source_backing']), (destination, relocation['destination_backing'])):
        value = path.stat()
        copy.ordinary(value)
        if copy.identity(value) != info['stat'] or value.st_size != info['bytes']:
            raise ValueError('The exact source/destination file identity changed')
    if (relocation['source_backing']['sha256'] != relocation['destination_backing']['sha256']
            or relocation['source_backing']['bytes'] != relocation['destination_backing']['bytes']
            or source.stat().st_dev == destination.stat().st_dev):
        raise ValueError('Require the full literal independent copy on the distinct disk')
    root = Path(relocation['destination_root'])
    before = dict(tmp=copy.resources('/tmp'), ext4=copy.resources(root))
    intent = dict(kind='exact_old_temporary_CSR_retirement_intent_after_verified_relocation',
        created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        source=copy.reference(__file__), relocation=copy.reference(args.relocation),
        actual_joined_copy_terminal=copy.reference(args.copy_terminal),
        actual_new_reader_preparation=copy.reference(args.reader_preparation),
        actual_joined_prelaunch_waiter=copy.reference(args.waiter_join),
        source_backing=relocation['source_backing'], destination_backing=relocation['destination_backing'],
        no_numerical_process_or_storage_mapping_started_in_new_root=True,
        actual_resources_before=before, removes_only_exact_original_temporary_bin=True,
        old_candidate_layout_owner_and_all_fields_preserved=True)
    intent_path = args.relocation.parent / 'source-retirement-intent.json'
    receipt_path = args.relocation.parent / 'source-retirement.json'
    if intent_path.exists() or receipt_path.exists():
        raise FileExistsError('A retirement attempt already has durable evidence')
    copy.write_new(intent_path, intent)
    # All copying/mapping processes have actually joined. This invocation has
    # opened no backing file and holds no mmap. No directory is removed.
    source.unlink()
    copy.sync_directory(source.parent)
    if source.exists():
        raise RuntimeError('The exact old backing was not removed')
    for name in ('source_candidate', 'source_layout', 'source_owner'):
        copy.read_reference(relocation[name])
    receipt = dict(kind='actual_joined_verified_CSR_relocation_old_temporary_backing_retired',
        source=copy.reference(__file__), relocation=copy.reference(args.relocation),
        durable_intent=copy.reference(intent_path), old_backing_unlinked=True,
        old_temporary_backing_path=str(source), exact_retired_file_bytes=relocation['source_backing']['bytes'],
        complete_verified_ext4_backing_remains=str(destination),
        original_small_evidence_and_all_scientific_fields_unchanged=True,
        actual_resources_before=before,
        actual_resources_after=dict(tmp=copy.resources('/tmp'), ext4=copy.resources(root)),
        observed_global_RAM_difference_not_attributed_as_a_guarantee=True,
        no_future_RAM_credit_derived_from_logical_file_bytes=True,
        matrix_arithmetic_or_BVP_called=False,
        completed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
    copy.write_new(receipt_path, receipt)
    print(json.dumps(dict(status='exact_old_temporary_backing_retired_after_true_join',
        receipt=copy.reference(receipt_path)), indent=2), flush=True)


if __name__ == '__main__':
    main()
