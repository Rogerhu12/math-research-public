"""Read every native R856-258 object and charge, without running a scientific operator."""
import argparse
import ast
from collections import Counter, defaultdict
import hashlib
import io
import json
import math
import os
from pathlib import Path, PurePosixPath
import struct
import shutil
import stat
import time
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import REPO, receive, require, space

SOURCE = dict(run_id=46303822929, job_id=141474546913,
    head_sha='d7b0cf65701d29eab1975af5334437a286a9760a',
    naturally_completed_at='2026-11-29T20:41:37Z', expected_conclusion='success',
    artifact_id=15328772728, artifact_bytes=761956400,
    artifact_sha256='1a5540d6465d601bf01b0426c7277d03d3a681e43bb8c1b7ba41645515e0e712')
IDENTITY = 'f48b072a49f6e4a89eb4157a7fae35fcc72591bf225ee075c0d4ff9608e54f3f'
REQUEST = dict(bytes=53635, sha256='8a49fb2269e82b2cf2a83984c61e86decbccd1530e94c4ca13d5f6eb5d30ab52')
LITERAL = dict(bytes=99757, sha256='0d56703eddf96c91f0ec7f1339ee13f4d4fca6b86c1b1444864f1e824704d5f1')
OLD_COST = dict(bytes=4251, sha256='27140b3829e3460f97580946b62180020264943428c81408278ffcdb84c422da')
OLD_RUN = '46248087009-1'
SECOND_RUN = '46253049276-1'
THIRD_RUN = '46274126506-1'
PREVIOUS_RUN = '46288053556-1'
RUN = '46303822929-1'
HEADER = 'r856_every_ordered_normal_ball_pair_at_its_real_material_points'
BASE = Path('topics/visible-flex-new-mechanism/computations')
NATIVE = BASE/'r856-actual258-complete-original4206-shell-pair-continuation-return-20261129.json'
PREVIOUS_NOTE = BASE/'r856-actual248-whole-natural-native-metadata-20261129.json'
QID = dict(dtype='<f8',shape=[3852],sha256='5dcdd96a7249446bbe3c90aa4cad8bb5dfd9e49d7827ae16d65e3c44ca5a1fb4')
DOCS = ('input-identity.json', 'continuation.json', 'cost.jsonl', 'terminal.json',
        'original-parent-costs-and-independent-frontiers.json')
OLD_KINDS = (
    'r802_five_actual_position_columns_with_all_six_jets',
    'r802_original_quantity_r796_fixed_source_complete_orthogonal_metric',
    'r805_true_source_compensating_axial_six_jets', 'r811_exact_folded_material_input_row',
    'r856_actual_station_native_half_six_or_control_interval')


def plain(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(raw):
    return dict(bytes=len(raw), sha256=sha(raw))


def write(path, value):
    path.write_text(plain(value) + '\n', encoding='utf-8')


def directory(z):
    rows = []
    seen = set()
    for member in z.infolist():
        name = member.filename
        p = PurePosixPath(name)
        require(name and name not in seen and not p.is_absolute() and '..' not in p.parts
            and '\\' not in name and p.as_posix() == name.rstrip('/')
            and not member.flag_bits & 1
            and stat.S_IFMT(member.external_attr >> 16) in (0, stat.S_IFDIR, stat.S_IFREG),
            'Unsafe or duplicate complete original member.')
        seen.add(name)
        rows.append(dict(name=name, bytes=member.file_size, compressed_bytes=member.compress_size,
                         offset=member.header_offset, crc32=member.CRC, method=member.compress_type))
    return rows


def npz_semantic(raw):
    # Only the uint8 JSON envelope is interpreted; no scientific arrays are evaluated.
    with ZipFile(io.BytesIO(raw)) as z:
        require(z.namelist().count('meta.npy') == 1, 'Missing or repeated native meta array.')
        require(z.testzip() is None, 'Damaged native scientific array inside paid NPZ.')
        b = z.read('meta.npy')
    require(b[:6] == b'\x93NUMPY' and b[6:8] in (b'\x01\x00', b'\x02\x00', b'\x03\x00'),
            'Different native envelope encoding.')
    width = 2 if b[6] == 1 else 4
    start = 8 + width
    end = start + int.from_bytes(b[8:start], 'little')
    require(start < end <= len(b) and end - start <= 2**20, 'Invalid NPY header length.')
    header = ast.literal_eval(b[start:end].decode('ascii').strip())
    require(header['descr'] == '|u1' and not header['fortran_order']
        and header['shape'] == (len(b) - end,), 'Not the original uint8 JSON envelope.')
    return json.loads(b[end:])['semantic']


def inspect(z, out, request):
    rows = directory(z)
    names = {r['name'] for r in rows}
    roots = []
    for row in rows:
        name = row['name']
        if PurePosixPath(name).name != 'terminal.json':
            continue
        base = name[:-len('terminal.json')]
        if not all(base + p in names for p in DOCS):
            continue
        terminal = json.loads(z.read(name))
        if terminal.get('run') == RUN and terminal.get('input_identity') == IDENTITY:
            roots.append(base)
    require(len(roots) == 1, 'Ambiguous complete R856-258 root.')
    base = roots[0]
    rawdocs = {name: z.read(base + name) for name in DOCS}
    inp, cp, terminal, parents = [json.loads(rawdocs[name]) for name in
        ('input-identity.json', 'continuation.json', 'terminal.json',
         'original-parent-costs-and-independent-frontiers.json')]
    literal = rawdocs['terminal.json']
    require(literal==NATIVE.read_bytes() and pin(literal)==LITERAL and
            literal.endswith(b'\n') and literal[:-1]==plain(terminal).encode(),
            'Different complete original 258 terminal.')
    require(sha(plain(inp).encode()) == cp['identity'] == terminal['input_identity'] == IDENTITY,
            'Different mathematical identity.')
    # The original solver prints job.s after ClockStop, while its checkpoint
    # contains the last explicit save. Preserve both literal frontiers.
    native = out / 'native'
    native.mkdir()
    for name, data in rawdocs.items():
        (native / name).write_bytes(data)
    relations = dict(current_equal=terminal['current'] == cp['current'],
        records_equal=terminal['records'] == cp['records'],
        retained_equal=terminal['retained'] == cp['retained'],
        parents_equal=terminal['parents'] == parents,
        checkpoint_current=pin(plain(cp['current']).encode()),
        terminal_current=pin(plain(terminal['current']).encode()))
    write(out / 'original-memory-and-saved-frontier-relations.json', relations)
    print('R856_ORIGINAL_MEMORY_AND_SAVED_FRONTIERS', plain(relations), flush=True)
    require(terminal['run'] == RUN and terminal['reason'] == 'exact_next_unpaid_at_clock'
        and terminal['error'] is None and terminal['accepted'] == cp['accepted'] == 0
        and terminal['phase_index'] == cp['index']
        and terminal['records'] == cp['records'] and terminal['retained'] == cp['retained']
        and terminal['parents'] == parents
        and not terminal['continuous_spatial_and_phase_certificate']
        and not terminal['continuous_spatial_or_global_shell_fit'],
        'Different complete source state, scientific failure, or unwarranted qualification.')
    bindings = request['source_sha256']
    require(len(bindings) == 258 and all(bindings.get(
        'topics/visible-flex-new-mechanism/scripts/' + name) == digest
        for name, digest in inp['sha256'].items()), 'Different original interpreter bindings.')
    current = cp['current']
    control_keys = ('phase', 'degree', 'parent_q', 'origin')
    require(all(current[k] == terminal['current'][k] for k in control_keys),
            'The saved control and memory frontier refer to different physical parents.')
    order = cp['donor_order'][cp['index']]
    require([current['phase'], current['degree'], current['parent_q'], current['origin']] == order,
            'Different original parent order.')
    old = base + 'previous-natural/' + OLD_RUN + '/'
    require(all(old + name in names for name in DOCS), 'Original five-object failure was discarded.')
    old_cost = z.read(old + 'cost.jsonl')
    require(pin(old_cost) == OLD_COST and rawdocs['cost.jsonl'].startswith(old_cost),
            'Lost or modified five-object original cost prefix.')
    prior_terminal = json.loads(z.read(old + 'terminal.json'))
    require(prior_terminal['input_identity'] == IDENTITY and prior_terminal['run'] == OLD_RUN
        and prior_terminal['error'] == "KeyError('source')" and prior_terminal['accepted'] == 0,
            'Different original failed station.')

    inventory = {}
    semantics = {}
    for row in rows:
        name = row['name']
        if name.endswith('/'):
            continue
        with z.open(name) as reader:
            h = hashlib.sha256()
            count = 0
            paid = name.startswith(base + 'paid/') and name.endswith('.npz')
            chunks = [] if paid else None
            for chunk in iter(lambda: reader.read(2**20), b''):
                h.update(chunk)
                count += len(chunk)
                if paid:
                    chunks.append(chunk)
        require(count == row['bytes'], 'Short original archive member.')
        inventory[name] = dict(bytes=count, sha256=h.hexdigest(), crc32=row['crc32'])
        if paid:
            rel = name[len(base):]
            require(len(PurePosixPath(rel).parts) == 2, 'Unexpected nested paid object.')
            semantics[rel] = npz_semantic(b''.join(chunks))

    starts = Counter()
    ends = Counter()
    saved = {}
    fees = defaultdict(lambda: defaultdict(Counter))
    other = []
    records = rawdocs['cost.jsonl'].splitlines()
    for row in records:
        event = json.loads(row)
        run, kind, action = event['run'], event['kind'], event['event']
        require(run in (OLD_RUN, SECOND_RUN, THIRD_RUN, PREVIOUS_RUN, RUN) and action in ('start', 'saved', 'failed', 'deferred'),
                'Unknown native scientific run or fee event.')
        semantic = [IDENTITY, kind, event['key']]
        uid = plain(semantic)
        token = (run, uid)
        group = fees[run][kind]
        group[action] += 1
        if action == 'start':
            starts[token] += 1
            continue
        ends[token] += 1
        seconds = event['scientific_seconds']
        require(math.isfinite(seconds) and seconds >= 0, 'Invalid original exclusive charge.')
        group['scientific_seconds'] += seconds
        if action != 'saved':
            other.append(event)
            continue
        file = 'paid/' + kind + '-' + sha(uid.encode()) + '.npz'
        require(file not in saved and event['file'] == file[5:] and file in semantics
            and plain(semantics[file]) == uid and inventory[base + file]['bytes'] == event['bytes'],
            'A complete paid object does not match its original semantic and fee.')
        io_seconds = event['archive_seconds']
        require(math.isfinite(io_seconds) and io_seconds >= 0, 'Invalid original archive charge.')
        group['archive_seconds'] += io_seconds
        saved[file] = dict(kind=kind, key=event['key'], run=run, **inventory[base + file])
    require(set(saved) == set(semantics) and all(ends[t] <= starts[t] for t in ends),
            'Lost, replayed or unmatched saved objects.')
    require(Counter(v['kind'] for v in saved.values() if v['run'] == OLD_RUN) == Counter(OLD_KINDS),
            'Different five original saved scientific units.')
    for kind, group in fees[RUN].items():
        require(terminal['unit_counts'].get('started_' + kind, 0) == group['start']
            and terminal['unit_counts'].get('finished_' + kind, 0) == group['saved'],
            'Current natural terminal and cumulative cost count disagree.')
    actual_finished = {k.removeprefix('finished_'): n for k, n in terminal['unit_counts'].items()
                       if k.startswith('finished_') and n}
    require(actual_finished == {k: int(g['saved']) for k, g in fees[RUN].items() if g['saved']},
            'A terminal scientific kind has no complete native fee record.')
    unpaid = [{'run': run, 'semantic': json.loads(uid), 'count': n}
              for (run, uid), n in (starts - ends).items()]
    fee_rows = {run: {kind: dict(value) for kind, value in groups.items()} for run, groups in fees.items()}
    write(out / 'complete-original-directory.json', rows)
    write(out / 'complete-original-member-sha256.json', inventory)
    write(out / 'complete-paid-native-index.json', saved)
    write(out / 'all-original-fees-by-run-and-kind.json', fee_rows)
    write(out / 'all-unclosed-starts-and-failed-units.json',
          dict(unclosed=unpaid, failed_or_deferred=other))
    prev=base+'previous-natural/'+PREVIOUS_RUN+'/'
    note_raw=PREVIOUS_NOTE.read_bytes()
    require(bindings.get(PREVIOUS_NOTE.as_posix())==sha(note_raw),'different original 248 official receipt binding')
    note=json.loads(note_raw)
    provider_names=[n for n in inventory if n.startswith(prev+'complete-metadata/') and PurePosixPath(n).name=='complete-natural-248-provider.json']
    require(len(provider_names)==1,'different preceding 248 native metadata namespace')
    pnm=provider_names[0];prefix=pnm[:-len('complete-natural-248-provider.json')];old_raw=z.read(pnm)
    require(pin(old_raw)==note['provider'],'different authenticated previous provider')
    previous=json.loads(old_raw)
    require(previous['native_paid_objects']==note['native_paid_objects']==4206 and note['previous_238_saved']==2608 and note['previous_238_new']==1177 and
            note['current_run_saved']==1598 and note['previous_230_saved']==1431 and note['previous_230_new']==1426 and note['old_saved']==5 and
            previous['native_documents']==note['native_documents'],'different old genuine 5+1426+1177+1598 paid state')
    for n,field in [('complete-original-directory.json','directory'),('complete-original-member-sha256.json','inventory'),
                    ('complete-paid-native-index.json','native_index'),('all-original-fees-by-run-and-kind.json','all_fees'),
                    ('all-unclosed-starts-and-failed-units.json','unfinished_fee_records')]:
        require(pin(z.read(prefix+n))==previous[field],'changed old metadata member '+n)
    def strip_crc(p):
        return {k:p[k] for k in ('bytes','sha256')}
    prior_inventory=json.loads(z.read(prefix+'complete-original-member-sha256.json'))
    for n,expected in prior_inventory.items():
        relative=n[len(previous['original_prefix']):]
        which=prev+relative if relative in DOCS else base+relative
        require(strip_crc(inventory[which])==strip_crc(expected),'lost archived previous original '+n)
    old_native=json.loads(z.read(prefix+'complete-paid-native-index.json'))
    require(len(old_native)==4206 and all(saved.get(n)==v for n,v in old_native.items()),'changed preceding complete native objects')
    prev_cost=z.read(prev+'cost.jsonl')
    require(pin(prev_cost)==strip_crc(note['native_documents']['cost.jsonl']) and rawdocs['cost.jsonl'].startswith(prev_cost)
            and prev_cost.startswith(old_cost),'both previous fee prefixes must be byte identical')
    prior_handoff=z.read(prefix+'previous-complete-native-handoff.json')
    require(pin(prior_handoff)==previous['previous_complete_native_handoff'],
            'Changed preceding three-allocation handoff.')
    prior_cost=z.read(base+'previous-natural/'+SECOND_RUN+'/cost.jsonl')
    detail=json.loads(prior_handoff)
    third_cost=z.read(base+'previous-natural/'+THIRD_RUN+'/cost.jsonl')
    require(pin(prior_cost)==detail['complete_230_cost'] and pin(third_cost)==detail['complete_238_cost']
            and pin(prev_cost)==detail['complete_248_cost'] and pin(old_cost)==detail['five_failed_source_cost']
            and prev_cost.startswith(third_cost) and third_cost.startswith(prior_cost) and prior_cost.startswith(old_cost)
            and detail['verified_pair_blocks']==4014 and detail['physical_ancestors']==inp['settings']['receipts'],
            'Changed one of the four complete historical cost prefixes or physical receipts.')
    first_note=json.loads(z.read(prev+'restore-receipt.json'))
    require(first_note['native_cost']==pin(prev_cost) and first_note['restored_native_units']==4206 and
            first_note['physical_ancestor_receipts']==inp['settings']['receipts'] and len(inp['settings']['receipts'])==5,
            'Different verified original checkpoint or physical ancestor receipts.')
    startlog=json.loads(z.read(prev+'actual-first-new-operation.json'))
    first=startlog['first_new_start']
    require(plain([first['kind'],first['key']])==plain([HEADER,[1.0,5,1,QID,1,1027584,1027840]]) and
            first['run']==RUN and startlog['original_cost']==pin(prev_cost),'different first shell pair after 248')
    expect=[1.0,5,1,QID,1,1423104,1423360]
    require(plain(terminal['next'])==plain(dict(kind=HEADER,key=expect,run=RUN)) and
            len(saved)==5751 and sum(v['run']==RUN for v in saved.values())==1545 and
            list(fees[RUN])==[HEADER] and fees[RUN][HEADER]['saved']==1545,'different original paid units or unpaid pair')
    vals=terminal['current']['returned_q_values']
    require(len(vals)==3852 and sha(struct.pack('<3852d',*vals))==QID['sha256'] and
            current['parent_q']==dict(dtype='<f8',shape=[3851],sha256='cc109f74a59a93bfa4540add68325c1b5ce26fe1c151e2535dfed7bcb7d1edd0'),'changed actual lifted q or original axial parent')
    block_names=[]
    for a in range(0,1423104+256,256):
        sem=[IDENTITY,HEADER,expect[:-2]+[a,a+256]];nm='paid/'+HEADER+'-'+sha(plain(sem).encode())+'.npz'
        if a==1423104:
            require(nm not in saved,'declared next operation already paid')
        else:
            require(nm in saved and saved[nm]['run']==(SECOND_RUN if a<317184 else THIRD_RUN if a<618496 else PREVIOUS_RUN if a<1027584 else RUN),'missing or shifted ordered shell interval')
            block_names.append(nm)
    write(out/'previous-complete-native-handoff.json',dict(original_receipt=pin(note_raw),original_provider=pin(old_raw),
          five_failed_source_cost=pin(old_cost),complete_230_cost=pin(prior_cost),complete_238_cost=pin(third_cost),complete_248_cost=pin(prev_cost),complete_258_cost=pin(rawdocs['cost.jsonl']),
          previous_paid=len(old_native),earned_this_allocation=1545,all_prior_members_verified=len(prior_inventory),
          previous_restore=first_note,first_new_transaction=startlog,verified_pair_blocks=len(block_names),
          physical_ancestors=inp['settings']['receipts'],current_parent_q=current['parent_q'],returned_q=QID,
          first_unpaid=terminal['next']))
    old_pins = {name: inventory[old + name] for name in DOCS}
    provider = dict(source=SOURCE, input_identity=IDENTITY, original_request=REQUEST,
        original_source_binding_count=258, original_prefix=base, original_terminal_literal=LITERAL,
        native_documents={name: inventory[base + name] for name in DOCS},
        previous_failure_documents=old_pins, previous_cost_is_literal_prefix=True,
        original_archive_members=len(rows), original_file_count=len(inventory),
        all_original_uncompressed_bytes=sum(r['bytes'] for r in rows),
        native_paid_objects=len(saved), total_cost_rows=len(records),
        current_run=RUN, current_original_costs=fee_rows[RUN],
        original_five_costs=fee_rows[OLD_RUN], current=terminal['current'],
        exact_next_unpaid_operation=terminal['next'], accepted=terminal['accepted'],
        saved_control_current=cp['current'], memory_vs_saved_frontier_relations=relations,
        phase_index=terminal['phase_index'], records=terminal['records'], retained=terminal['retained'],
        original_parent_costs_and_independent_frontiers=parents, wall_seconds=terminal['wall'],
        archive_io_seconds=terminal['archive_io'], failed_or_deferred_count=len(other),
        unclosed_starts=unpaid, old_log_reads=0, scientific_evaluations=0,
        continuous_spatial_and_phase_certificate=False)
    provider['previous_complete_native_handoff']=pin((out/'previous-complete-native-handoff.json').read_bytes())
    for name, key in (
        ('complete-original-directory.json', 'directory'),
        ('complete-original-member-sha256.json', 'inventory'),
        ('complete-paid-native-index.json', 'native_index'),
        ('all-original-fees-by-run-and-kind.json', 'all_fees'),
        ('all-unclosed-starts-and-failed-units.json', 'unfinished_fee_records')):
        provider[key] = pin((out / name).read_bytes())
    write(out / 'complete-natural-258-provider.json', provider)
    summary = dict(source=SOURCE, input_identity=IDENTITY, provider=pin(
        (out / 'complete-natural-258-provider.json').read_bytes()),
        native_documents=provider['native_documents'], inventory=provider['inventory'],
        native_index=provider['native_index'], all_fees=provider['all_fees'],
        original_file_count=len(inventory), native_paid_objects=len(saved),
        current_run_saved=sum(g['saved'] for g in fees[RUN].values()),
        previous_248_saved=4206, previous_248_new=1598, previous_238_saved=2608, previous_238_new=1177, previous_230_saved=1431, previous_230_new=1426, old_saved=5, accepted=terminal['accepted'], phase_index=terminal['phase_index'],
        exact_next_unpaid_operation=terminal['next'], original_terminal_literal=LITERAL,
        all_parent_frontiers_retained=True, old_log_reads=0, scientific_evaluations=0)
    return summary


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--original-request', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    require(os.environ.get('GITHUB_ACTIONS') == 'true'
        and os.environ.get('GITHUB_REPOSITORY', '').lower() == REPO.lower(),
        'Use the original public completed-artifact administration.')
    raw = args.original_request.read_bytes()
    require(pin(raw) == REQUEST, 'Changed actual 258-binding request.')
    out = args.out
    require(not out.exists(), 'Ambiguous old metadata output.')
    out.mkdir(parents=True)
    begun = time.monotonic()
    write(out / 'authenticated-source-request.json', dict(source=SOURCE, request=REQUEST,
          terminal_literal=LITERAL, original_logs_read=0, scientific_evaluations=0))
    (out / 'original-actual258-request.json').write_bytes(raw)
    archive = out / 'complete-original-258.zip'
    transfer = receive(SOURCE, archive)
    space(out, SOURCE['artifact_bytes'])
    with ZipFile(archive) as z:
        report = inspect(z, out, json.loads(raw))
    write(out / 'administrative-receipt.json', dict(whole_original_transport=transfer,
        elapsed_administrative_seconds=time.monotonic() - begun,
        new_scientific_evaluations=0, original_logs_read=0,
        original_full_zip_retained=dict(bytes=archive.stat().st_size,
            sha256=transfer['full_zip_sha256'])))
    print('R856_COMPLETE_NATURAL258_NATIVE', plain(report), flush=True)


if __name__ == '__main__':
    main()
