#!/usr/bin/env python3
"""Prepare unchanged fifth DN from a real accepted single lambda-one stage.

The original ordinary preparer and literal byte import execute with their
original function code objects in independent global dictionaries. Only the
frontier reader, explicit preparation/schema identity and complete extra
source inventory differ. No old controller summary/status is fabricated.
The frozen modules are never mutated; all downstream full scientific/native
gates, byte copying, baseline resolver and actual owner command are retained.
This command prepares metadata and exact copies; it never launches or waits.
"""
from __future__ import annotations

import argparse
import hashlib
import inspect
import json
from pathlib import Path
import sys
import types

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
sys.path[:0] = [str(HERE),str(BASE/'analytic')]
import prepare_secondary_ext4_lambda_one_dn_command as previous
import actual_stage_lambda_one_frontier as stage

EXPECTED_PREVIOUS = 'a1bea90b385c8a81880d9d5016747b500efee3d203c9511562ebcc39d0c9dbad'
EXPECTED_STAGE = 'facf36f1d7a5fa3a1725d030c5fbadc4cd8e5042d788f01cabbd3d84ca88efe9'
SCHEMA = 'actual-single-stage-lambda-one-ordinary-fifth-DN-command-preparation-v1'
IMPORT_SCHEMA = 'literal-byte-import-of-actual-single-stage-lambda-one-v1'


def function_hash(fn):
    return hashlib.sha256(inspect.getsource(fn).encode()).hexdigest()


def contract():
    if (previous.sha(previous.__file__) != EXPECTED_PREVIOUS
            or previous.sha(stage.__file__) != EXPECTED_STAGE):
        raise ValueError('A reviewed actual stage/preparation source changed')
    original = previous.contract()
    checked_stage = stage.source_contract()
    return dict(original, schema=SCHEMA, source=previous.ref(__file__),
        unchanged_original_preparer=previous.ref(previous.__file__),
        actual_single_stage_frontier_contract=checked_stage,
        unchanged_preparer_function_sha256=function_hash(previous.prepare),
        unchanged_literal_import_function_sha256=function_hash(previous.literal.prepare),
        original_function_code_objects_preserved=True,
        frozen_original_module_globals_modified=False,
        legacy_controller_frontier_status_not_created_or_relabelled=True,
        all_actual_stage_command_sources_added_to_new_owner_command=True,
        actual_numerical_process_started=False)


def clone(fn, changes):
    namespace = dict(fn.__globals__)
    namespace.update(changes)
    result = types.FunctionType(fn.__code__,namespace,fn.__name__,fn.__defaults__,fn.__closure__)
    result.__kwdefaults__ = fn.__kwdefaults__
    if result.__code__ is not fn.__code__:
        raise AssertionError('The complete original function code object changed')
    return result


def prepare_function(stage_evidence=None, frontier_ref=None):
    """Bind the new reader and entire real inventory without patching a module."""
    current_contract = contract()
    literal = previous.literal
    literal_snapshot = dict(literal.__dict__)
    previous_snapshot = dict(previous.__dict__)
    additional = {
        Path(__file__).resolve():previous.sha(__file__),
        Path(stage.__file__).resolve():EXPECTED_STAGE,
        **stage.EXPECTED,
    }

    def literal_contract():
        value = literal.contract()
        return dict(value,schema=IMPORT_SCHEMA,source=previous.ref(__file__),
            original_literal_import_source=previous.ref(literal.__file__),
            actual_single_stage_frontier_source=previous.ref(stage.__file__),
            actual_single_stage_frontier_schema=stage.SCHEMA,
            original_literal_import_function_sha256=function_hash(literal.prepare),
            original_complete_copy_function_code_object_preserved=True,
            old_controller_summary_created_or_relabelled=False)

    imported_prepare = clone(literal.prepare,dict(
        true_frontier=stage.true_frontier,contract=literal_contract,SCHEMA=IMPORT_SCHEMA))
    proxy = types.SimpleNamespace(**literal.__dict__)
    proxy.true_frontier = stage.true_frontier
    proxy.prepare = imported_prepare
    proxy.EXPECTED = dict(literal.EXPECTED)
    proxy.EXPECTED.update(additional)
    outer_inventory = {} if stage_evidence is None else dict(
        stage_evidence['actual_stage']['entire_command_source_hashes'])
    if stage_evidence is not None:
        if frontier_ref is None:
            raise ValueError('The actual new frontier must be an immutable file before preparation')
        refs = [frontier_ref,stage_evidence['actual_source_run'],
                stage_evidence['actual_raw'],stage_evidence['actual_physical'],
                stage_evidence['actual_stage']['command'],
                stage_evidence['actual_stage']['owner_terminal'],
                stage_evidence['actual_stage']['first_started']]
        for item in refs:
            actual = previous.ref(stage.checked(item))
            old = outer_inventory.get(actual['path'])
            if old is not None and old != actual['sha256']:
                raise ValueError('The actual new frontier/input inventory conflicts')
            outer_inventory[actual['path']] = actual['sha256']

    def bind_complete(paths,existing=None):
        merged = dict(outer_inventory)
        for path,digest in dict(existing or {}).items():
            if path in merged and merged[path] != digest:
                raise ValueError('The original field and whole actual execution inventories disagree')
            merged[path] = digest
        return previous.bind_files(paths,merged)

    selected = clone(previous.prepare,dict(
        __file__=str(Path(__file__).resolve()),SCHEMA=SCHEMA,
        literal=proxy,contract=lambda:current_contract,bind_files=bind_complete))
    identities = dict(
        actual_preparer_code_is_original=selected.__code__ is previous.prepare.__code__,
        actual_literal_import_code_is_original=imported_prepare.__code__ is literal.prepare.__code__,
        actual_frontier_reader_is_explicit_new_schema=proxy.true_frontier is stage.true_frontier,
        actual_import_frontier_reader_is_explicit_new_schema=
            imported_prepare.__globals__['true_frontier'] is stage.true_frontier,
        exact_same_downstream_coordinator=proxy.COORDINATOR == literal.COORDINATOR,
        original_byte_copy_function_identity=
            imported_prepare.__globals__['copy_exact'] is literal.copy_exact,
        complete_original_accepted_gate_loading_unchanged=True,
        every_recorded_stage_source_is_preserved=len(outer_inventory),
        new_function_globals_are_independent=True)

    def unchanged_modules():
        return (set(previous.__dict__)==set(previous_snapshot)
            and all(previous.__dict__[key] is value for key,value in previous_snapshot.items())
            and set(literal.__dict__)==set(literal_snapshot)
            and all(literal.__dict__[key] is value for key,value in literal_snapshot.items()))
    if not unchanged_modules():
        raise ValueError('A frozen preparation module was modified')
    return selected,identities,unchanged_modules


def prepare(args):
    binding = contract()
    work = previous.literal.ordinary(args.work)
    out = previous.literal.ordinary(args.outdir,exists=False)
    frontier_path = work/(out.name+'-actual-stage-frontier.json')
    if out.parent != work or out.exists() or frontier_path.exists():
        raise ValueError('Use one new direct preparation child and its unused adjacent stage evidence')
    # No mkdir, import or command exists unless the genuine terminal and the
    # original full lambda-one acceptance have actually been checked.
    evidence,record = stage.certify(args.source_run,args.command_record,args.owner_terminal)
    del record
    previous.bootstrap(work)
    previous.write_new(frontier_path,evidence)
    frontier_ref = previous.ref(frontier_path)
    selected,identities,unchanged_modules = prepare_function(evidence,frontier_ref)
    try:
        result = selected(work,frontier_path,out,args.tail_config,args.tail_warmup)
    finally:
        if not unchanged_modules():
            raise ValueError('A frozen original preparation module changed during delegation')
    command_path = Path(result['actual_command_record']['path'])
    command = previous.read(command_path)
    inventory = command['source_hashes']
    expected = evidence['actual_stage']['entire_command_source_hashes']
    if any(inventory.get(path) != digest for path,digest in expected.items()):
        raise ValueError('The prepared DN owner omitted part of the actual stage inventory')
    if (command['source'] != previous.ref(__file__)
            or result['schema'] != SCHEMA
            or result['original_terminal_frontier'] != frontier_ref
            or binding != contract()):
        raise ValueError('The explicit real stage/preparation identity changed')
    execution = dict(schema=SCHEMA,status='actual_single_stage_fifth_DN_command_prepared',
        source=previous.ref(__file__),source_contract=binding,
        actual_frontier=frontier_ref,actual_stage_command=evidence['actual_stage']['command'],
        actual_stage_terminal=evidence['actual_stage']['owner_terminal'],
        exact_namespace_delegation=identities,
        full_stage_source_count=len(expected),new_DN_command_source_count=len(inventory),
        all_stage_sources_preserved=True,original_modules_unchanged=True,
        actual_fifth_preparation=previous.ref(out/'owner-command-preparation.json'),
        actual_owner_command=result['actual_owner_command'],
        numerical_owner_or_DN_invoked=False,accepted_actual_DN=False)
    previous.write_new(out/'stage-frontier-preparation.json',execution)
    return execution


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=('describe','prepare'))
    for name in ('work','source-run','command-record','owner-terminal','outdir','tail-config'):
        parser.add_argument('--'+name,type=Path)
    parser.add_argument('--tail-warmup',type=float,nargs='*',default=[.25,.5,.75,.9])
    args=parser.parse_args()
    if args.action=='describe':
        _,identities,unchanged=prepare_function()
        print(json.dumps(dict(contract(),source_only_function_identities=identities,
            original_modules_unchanged=unchanged(),actual_source_or_terminal_read=False,
            actual_frontier_or_owner_command_created=False),indent=2,allow_nan=False))
        return 0
    if any(getattr(args,key) is None for key in
           ('work','source_run','command_record','owner_terminal','outdir')):
        parser.error('Require the actual run, exact command, joined terminal and staged ordinary work/new output')
    result=prepare(args)
    print(json.dumps(dict(status=result['status'],
        preparation=previous.ref(args.outdir/'stage-frontier-preparation.json'),
        numerical_owner_or_DN_invoked=False),indent=2,allow_nan=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
