"""Restore the exact R782 paid overlay above the separately verified read-only R772 parent."""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import time
import zipfile

from completed_artifact_prefetch_20261128 import digest, plain, receive, require, space

FINGERPRINT = 'a6e7685af2dbb654a0d3e69f718f0c8d2b151de36ce6384c4d3214a936a17c9a'
LEDGER_SHA = 'fd66929b585d77900a47f1caa5d6983e2c70cef24f75ac2aefbd96f29eb82dcf'
OLD_LEDGER_SHA = '5fc4efb97395234f17646972533de7c5ab265bc42b84268f07f0b0d77ab86abd'
ORIGINAL_REQUEST_SHA = 'b5eb4fd78df9991065e48613c9c0e5d37dae8512afc2eb36347ae40539c946cb'
SOURCE = json.loads(r'''{"run_id":46206552110,"job_id":141170479636,"artifact_id":15289605918,"head_sha":"786bfb64c14e45b5c217bea2cc748b2804b87190","expected_conclusion":"success","naturally_completed_at":"2026-11-29T01:08:05Z","artifact_bytes":768125698,"artifact_sha256":"c82fdb6d121cdb73dd8568a706c7ff058fe6d5023e05bb935985ccf58c0de053","strong_etag":"\"0x8DF4DB537FD42A5\""}''')
BANK = 's02_i004_model_'
CONTEXT = dict(action='full_TSQR_root_SVD', base=BANK+'base', root=BANK+'tree0_000_022', variant=0)
PENDING = dict(key=BANK+'_variant0_QR_SVD', unit='qr', context=CONTEXT)
LATEST = dict(accepted=12, iteration=4, key=BANK+'base', mu=275315.3769950028,
              stage=2, trust=0.000018668119944881567)


def file_receipt(path):
    with path.open('rb') as f:
        return [path.stat().st_size, hashlib.file_digest(f, 'sha256').hexdigest()]


def restore_archive(archive, target):
    with zipfile.ZipFile(archive) as z:
        records = z.infolist()
        require(len(records) == 1729 and sum(row.file_size for row in records) == 1638447576,
                'R782 original ZIP member count or uncompressed byte total changed')
        seen = set()
        capacity = space(target.parent, 1638447576)
        target.mkdir()
        for row in records:
            name = row.filename
            path = PurePosixPath(name)
            require(not path.is_absolute() and path.parts and '..' not in path.parts
                    and '\\' not in name and '\x00' not in name
                    and name.rstrip('/') == path.as_posix() and path not in seen,
                    'noncanonical or repeated original checkpoint member')
            seen.add(path)
            kind = stat.S_IFMT(row.external_attr >> 16)
            require(kind in (0, stat.S_IFDIR, stat.S_IFREG), 'unsupported member type')
            dest = target.joinpath(*path.parts)
            if row.is_dir():
                dest.mkdir(parents=True, exist_ok=True)
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            with z.open(row) as src, dest.open('xb') as out:
                shutil.copyfileobj(src, out, length=2**20)
            require(dest.stat().st_size == row.file_size, 'short original R782 object')
    return capacity


def verify_scientific_state(target, parent, original):
    raw = (target/'ledger.json').read_bytes()
    require([len(raw), digest(raw)] == [288235, LEDGER_SHA], 'incorrect R782 original ledger')
    doc = json.loads(raw)
    require(doc['fingerprint'] == FINGERPRINT and digest(json.dumps(doc['semantic'], sort_keys=True, separators=(',', ':')).encode()) == FINGERPRINT
            and doc['semantic']['sources'] == original['source_sha256']
            and doc['semantic']['archives'] == original['completed_sources']
            and len(doc['kept']) == 1810 and len(doc['retired']) == 542
            and doc['cumulative_seconds'] == 4609.818554744001,
            'wrong R782 input identity, retained state or already-paid seconds')
    require(doc['latest_state'] == LATEST and doc['pending'] == PENDING and doc['context'] == CONTEXT
            and any(str(x['id']) == str(SOURCE['run_id']) and x['source'] == SOURCE['head_sha']
                    for x in doc['runs']), 'wrong R782 original native successor')
    raw_parent = (parent/'ledger.json').read_bytes()
    require([len(raw_parent), digest(raw_parent)] == [31471, OLD_LEDGER_SHA], 'incorrect R772 parent')
    previous = json.loads(raw_parent)
    require(len(previous['kept']) == 137 and previous['fingerprint'] == doc['semantic']['parent'],
            'wrong original R772 typed parent')
    inherited = 0
    current = 0
    for key, value in doc['kept'].items():
        path = target/(key+'.npz')
        if path.is_file():
            current += 1
        else:
            require(value == previous['kept'].get(key), 'absent overlay object lacks matching donor: '+key)
            path = parent/(key+'.npz')
            inherited += 1
        require(file_receipt(path) == value, 'original R782/R772 material bytes differ: '+key)
    require(all(BANK+f'cols_{lo:05d}_{lo+2:05d}' in doc['kept'] for lo in range(0,318,2))
            and PENDING['key'] not in doc['kept'] and PENDING['key'] not in doc['retired']
            and BANK+'complete_J' in doc['kept'] and BANK+'base' in doc['kept']
            and BANK+'tree0_000_022' in doc['kept']
            and all(x in doc['kept'] for x in ('s00_complete','s01_complete','s02_i000_successor',
                                               's02_i001_successor','s02_i002_successor','s02_i003_successor',
                                               'r772_original_R766_whole_zip_scalar_table')),
            'prior stages, inherited scalar table or exact 159 real two-column blocks and full Householder tree differ')
    counts = doc['counts']
    require(counts['complete_new_all_material_generator_and_pose_J'] == 12
            and counts['full_QR_SVD'] == 12 and counts['full_nonlocal_material_columns'] == 2637,
            'original full-operator counts changed')
    rays = set()
    by_location = []
    for folder, fingerprint in ((parent, previous['fingerprint']), (target, FINGERPRINT)):
        before = len(rays)
        with (folder/'canonical-rays.jsonl').open() as stream:
            for line in stream:
                row = json.loads(line)
                require(row['fingerprint'] == fingerprint and row['key'] not in rays,
                        'duplicate or foreign original directed row')
                rays.add(row['key'])
        by_location.append(len(rays)-before)
    require(by_location[0] == previous['counts']['all_directed_logical_ray_units']
            and len(rays) == counts['all_directed_logical_ray_units'] == 36336,
            'one or more original paid ray rows are missing')
    return dict(input_fingerprint=FINGERPRINT, original_ledger_sha256=LEDGER_SHA,
                parent_ledger_sha256=OLD_LEDGER_SHA, parent_original_objects=137,
                kept_in_overlay=current, kept_in_read_only_parent=inherited, retired_index_size=542,
                directed_rows_parent_and_overlay=by_location, original_counts=counts,
                original_seconds=doc['cumulative_seconds'], original_parent_seconds=previous['cumulative_seconds'],
                latest=LATEST, pending=PENDING, current_complete_prior_column_blocks=159)


def main():
    require(os.environ.get('GITHUB_ACTIONS') == 'true'
            and os.environ.get('GITHUB_REPOSITORY','').lower() == 'rogerhu12/math-research-public',
            'use the public R782 continuation runner')
    resume = json.loads(Path(os.environ['R782_RESUME_REQUEST']).read_bytes())
    raw_request = Path(os.environ['R782_REQUEST']).read_bytes()
    require(digest(raw_request) == ORIGINAL_REQUEST_SHA and resume['restored_checkpoint'] == SOURCE,
            'incorrect original science request or donor checkpoint')
    root = Path(os.environ['RUNNER_TEMP'])
    paid = root/'r782-paid'
    donor = paid/'original-byte-transport.json'
    require(set(paid.iterdir()) == {donor} and json.loads(donor.read_bytes())['complete'],
            'the original R745 and R772 input restoration did not complete')
    start = time.monotonic()
    archive = root/'r782-original-paid12.zip'
    temporary = root/'r782-paid12-restoring'
    require(not temporary.exists(), 'ambiguous previous restoration')
    transfer = receive(SOURCE, archive)
    capacity = restore_archive(archive, temporary)
    facts = verify_scientific_state(temporary, root/'r782-original', json.loads(raw_request))
    run = os.environ['GITHUB_RUN_ID']+'-'+os.environ.get('GITHUB_RUN_ATTEMPT','1')
    history = temporary/'original-receipts'/run
    history.mkdir(parents=True)
    # Keep last run's original ledger and both donor transport receipts even after native flush().
    shutil.copyfile(temporary/'ledger.json', history/'previous-ledger.json')
    shutil.copyfile(donor, history/'new-read-only-donor-transport.json')
    record = dict(source=SOURCE, download=transfer, extraction_capacity=capacity,
                  scientific_state=facts, original_members=1729, original_uncompressed_bytes=1638447576,
                  administrative_seconds=time.monotonic()-start, old_log_requests=0,
                  scientific_evaluations=0)
    (history/'verified-restoration.json').write_text(plain(record)+'\n')
    # The only preexisting path is the new administrative donor report, already copied.
    paid.rename(root/'r782-paid12-donor-report-only')
    temporary.rename(paid)
    archive.unlink()
    print('R782_PAID12_ORIGINAL_RESTORED '+plain(record), flush=True)


if __name__ == '__main__':
    main()
