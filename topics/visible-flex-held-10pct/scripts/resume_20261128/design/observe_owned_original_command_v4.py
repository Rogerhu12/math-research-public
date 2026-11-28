#!/usr/bin/env python3
"""Run the original owned observer with a bounded scratch sample journal.

The exact original Popen, owned SID/PID identity, control request, limits,
polling and joined-child cleanup statements are retained. Only archival JSONL
storage changes: two 4MiB segments, a bounded cumulative digest/counter file,
and fixed first-start/first-member/final-terminal records. The original latest
record still updates on every observation. Source/input/math are untouched.
"""
import hashlib
import inspect
import json
import os
from pathlib import Path
import sys
import textwrap

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import observe_owned_original_command_v3 as previous

EXPECTED='b1e97f98bd3a67cda169d9d4609b04f608a28daf21e61ddc716ce607731bb436'
if hashlib.sha256(Path(previous.__file__).read_bytes()).hexdigest()!=EXPECTED:
    raise ValueError('The original owned-session observer changed')
SEGMENT_BYTES=4*2**20
MAXIMUM_RECORD_BYTES=256*1024
ARCHIVES={}


def bounded_event_archive(outdir,row):
    directory=Path(outdir).resolve()
    current=directory/'events.jsonl'
    earlier=directory/'events-previous.jsonl'
    summary=directory/'bounded-event-archive.json'
    key=str(directory)
    if key not in ARCHIVES:
        if current.exists() or earlier.exists() or summary.exists():
            raise FileExistsError('A new owned observer requires its fresh bounded journal')
        ARCHIVES[key]=dict(hash=hashlib.sha256(),records=0,total_bytes=0,rotations=0,counts={})
    state=ARCHIVES[key]
    encoded=(json.dumps(row,allow_nan=False)+'\n').encode()
    if len(encoded)>MAXIMUM_RECORD_BYTES:
        raise ValueError('The declared bounded observer record size was exceeded')
    for path in (current,earlier,summary):
        if path.is_symlink():
            raise ValueError('The owned observation archive must contain ordinary files')
    if current.exists() and current.stat().st_size+len(encoded)>SEGMENT_BYTES:
        os.replace(current,earlier)
        state['rotations']+=1
    with current.open('ab') as stream:
        stream.write(encoded)
        stream.flush()
    state['hash'].update(encoded)
    state['records']+=1
    state['total_bytes']+=len(encoded)
    kind=row['event']
    state['counts'][kind]=state['counts'].get(kind,0)+1
    persistent={
        'actual_original_command_started':'first-original-command-started.json',
        'actual_owned_member_initial_limits':'first-owned-member-limits.json',
        'actual_original_command_joined':'actual-original-command-terminal.json',
        'actual_controlled_no_launch_request':'actual-original-command-terminal.json'}
    if kind in persistent:
        destination=directory/persistent[kind]
        if not destination.exists():
            with destination.open('xb') as stream:
                stream.write(encoded)
    record=dict(kind='bounded_original_owned_observer_archive',
        segment_count=2,segment_limit_bytes=SEGMENT_BYTES,
        maximum_single_record_bytes=MAXIMUM_RECORD_BYTES,
        cumulative_records=state['records'],cumulative_original_record_bytes=state['total_bytes'],
        cumulative_original_record_sha256=state['hash'].hexdigest(),
        rotations=state['rotations'],event_counts=state['counts'],
        earliest_sample_segments_may_have_been_overwritten=state['rotations']>1,
        first_start_first_member_and_actual_terminal_preserved_separately=True,
        original_latest_record_remains_updated_by_original_observer=True,
        original_observer_source_sha256=EXPECTED,
        this_entry_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scientific_fields_or_checkpoints_removed=False,
        process_ownership_or_original_command_changed=False)
    temporary=summary.with_suffix('.json.tmp')
    temporary.write_text(json.dumps(record,indent=2,allow_nan=False)+'\n')
    temporary.replace(summary)


SOURCE=textwrap.dedent(inspect.getsource(previous.main))
OLD=("        with (args.outdir/'events.jsonl').open('a') as stream:\n"
     "            stream.write(json.dumps(row, allow_nan=False)+'\\n')\n")
if SOURCE.count(OLD)!=1:
    raise ValueError('The single original observer event archive statement changed')
EXECUTED=SOURCE.replace(OLD,"        _held10_bounded_event_archive(args.outdir,row)\n")
NAMESPACE=dict(previous.main.__globals__)
NAMESPACE.update(__file__=str(Path(__file__).resolve()),__doc__=__doc__,
                 _held10_bounded_event_archive=bounded_event_archive)
exec(compile(EXECUTED,str(Path(__file__).resolve())+'::bounded_original_owned_observer','exec'),NAMESPACE)
main=NAMESPACE['main']


if __name__=='__main__':
    sys.exit(main())
