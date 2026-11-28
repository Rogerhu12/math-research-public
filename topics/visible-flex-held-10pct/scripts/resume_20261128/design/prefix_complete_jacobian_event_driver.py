#!/usr/bin/env python3
"""Disambiguate one original callback argument without changing its payload.

The original full CSR row contains `kind`. The frozen budget main's nested
event helper used the same name for its positional event label. This new
entry changes only that formal parameter and its one local read to
`event_name`. The original producer's entire row, including kind, survives.
The unchanged full original model/storage/lifetime entry is then delegated.
No source file, numerical formula, state, checkpoint, owner or gate is edited.
"""
import hashlib
import inspect
import json
import linecache
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prefix_complete_jacobian_lifetime_driver as previous

budget_driver = previous.original.storage_driver
EXPECTED_PREVIOUS = '898f87f9001d932a30ed67156af58b15bb08074e380a6a78179d196f387fa50c'
EXPECTED_BUDGET = '3fa5cdd8df4615d66c244cedeb3966094c928a1ae53239c14a13863f276490f5'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def derive_event_main():
    if sha(budget_driver.__file__) != EXPECTED_BUDGET:
        raise ValueError('The frozen actual full-J budget source changed')
    before = inspect.getsource(budget_driver.main)
    edits = (
        ('    def event(path,kind,**fields):',
         '    def event(path,event_name,**fields):'),
        ('            stream.write(json.dumps(dict(event=kind,elapsed_seconds=time.monotonic()-started,',
         '            stream.write(json.dumps(dict(event=event_name,elapsed_seconds=time.monotonic()-started,'))
    after = before
    for old, new in edits:
        if after.count(old) != 1:
            raise ValueError('The exact original callback argument/read anchor differs')
        after = after.replace(old, new)
    restored = after
    for old, new in reversed(edits):
        if restored.count(new) != 1:
            raise ValueError('The explicit metadata-only source change is ambiguous')
        restored = restored.replace(new, old)
    if restored != before:
        raise ValueError('An undeclared original budget/model/storage change was made')
    record = dict(adapter_sha256=sha(__file__), original_budget_file_sha256=EXPECTED_BUDGET,
        original_main_sha256=hashlib.sha256(before.encode()).hexdigest(),
        executed_main_sha256=hashlib.sha256(after.encode()).hexdigest(),
        exact_changes=[dict(before=old, after=new) for old, new in edits],
        reversing_declared_changes_restores_exact_original_source=True,
        complete_original_producer_payload_including_kind_retained=True,
        original_CURRENT_REGISTRY_and_owner_namespace_retained=True,
        numerical_calls_or_arithmetic_or_acceptance_changed=False)
    return before, after, record


def main():
    if sha(previous.__file__) != EXPECTED_PREVIOUS:
        raise ValueError('The actual original lifetime entry changed')
    if '--help' in sys.argv or '-h' in sys.argv:
        return previous.main()
    before, after, record = derive_event_main()
    out = Path(sys.argv[sys.argv.index('--outdir')+1]).resolve()
    destination = out.with_name(out.name+'-callback-event-adapter.json')
    if out.exists() or destination.exists():
        raise FileExistsError('A new actual original process output is required')
    record.update(scope=__doc__, actual_command=list(sys.argv),
        previous_lifetime_source_sha256=EXPECTED_PREVIOUS,
        original_producer_or_other_trace_schemas_changed=False,
        original_partial_CSR_factor_ownership_source_hashes_unchanged=True)
    with destination.open('x') as stream:
        json.dump(record, stream, indent=2, allow_nan=False)
        stream.write('\n')
    original_main = budget_driver.main
    filename = str(Path(__file__).resolve())+'::original_budget_disambiguated_event_argument'
    linecache.cache[filename] = (len(after), None, after.splitlines(keepends=True), filename)
    exec(compile(after, filename, 'exec'), budget_driver.__dict__)
    try:
        return previous.main()
    finally:
        budget_driver.main = original_main


if __name__ == '__main__':
    main()
