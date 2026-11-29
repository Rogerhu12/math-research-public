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
LEDGER_SHA = '0c155001598c6d2143e424e5674774907af2126e403c840f47040853b61fb7ec'
OLD_LEDGER_SHA = '5fc4efb97395234f17646972533de7c5ab265bc42b84268f07f0b0d77ab86abd'
ORIGINAL_REQUEST_SHA = 'b5eb4fd78df9991065e48613c9c0e5d37dae8512afc2eb36347ae40539c946cb'
SOURCE = dict(run_id=46198092844, job_id=141143802400, artifact_id=15286190164,
              head_sha='b7f832cc34fc3e3c9f0ac26e7bb08cf36f286e29',
              expected_conclusion='success', naturally_completed_at='2026-11-28T23:24:03Z',
              artifact_bytes=572025545,
              artifact_sha256='2a79f830b5682e0699755406bdda80d6671efdb472627d5d5ae9b355bf451f45',
              strong_etag='"0x8DF4DA6AEAADB13"')
BANK = 's02_i001_model_'
CONTEXT = dict(action='all_native_D_center_and_two_true_cap_mode_columns',
               first=180, stop=182, stage=2, iteration=1)
PENDING = dict(key=BANK+'cols_00180_00182', unit='columns', context=CONTEXT)
LATEST = dict(accepted=9, iteration=1, key=BANK+'base', mu=9747.38279866298,
              stage=2, trust=0.0009686922884657596)


def file_receipt(path):
    with path.open('rb') as f:
        return [path.stat().st_size, hashlib.file_digest(f, 'sha256').hexdigest()]


def restore_archive(archive, target):
    with zipfile.ZipFile(archive) as z:
        records = z.infolist()
        require(len(records) == 1145 and sum(row.file_size for row in records) == 1266561314,
                'R782 original ZIP member count or uncompressed byte total changed')
        seen = set()
        capacity = space(target.parent, 1266561314)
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
    require([len(raw), digest(raw)] == [206038, LEDGER_SHA], 'incorrect R782 original ledger')
    doc = json.loads(raw)
    require(doc['fingerprint'] == FINGERPRINT and digest(json.dumps(doc['semantic'], sort_keys=True, separators=(',', ':')).encode()) == FINGERPRINT
            and doc['semantic']['sources'] == original['source_sha256']
            and doc['semantic']['archives'] == original['completed_sources']
            and len(doc['kept']) == 1229 and len(doc['retired']) == 371
            and doc['cumulative_seconds'] == 2350.221641435,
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
    require(all(BANK+f'cols_{lo:05d}_{lo+2:05d}' in doc['kept'] for lo in range(0,180,2))
            and PENDING['key'] not in doc['kept'] and PENDING['key'] not in doc['retired']
            and BANK+'complete_J' not in doc['kept'] and BANK+'base' in doc['kept']
            and all(x in doc['kept'] for x in ('s00_complete','s01_complete','s02_i000_successor',
                                               'r772_original_R766_whole_zip_scalar_table')),
            'prior stages, inherited scalar table or exact 90 real two-column blocks differ')
    counts = doc['counts']
    require(counts['complete_new_all_material_generator_and_pose_J'] == 8
            and counts['full_QR_SVD'] == 9 and counts['full_nonlocal_material_columns'] == 1545,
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
                kept_in_overlay=current, kept_in_read_only_parent=inherited, retired_index_size=371,
                directed_rows_parent_and_overlay=by_location, original_counts=counts,
                original_seconds=doc['cumulative_seconds'], original_parent_seconds=previous['cumulative_seconds'],
                latest=LATEST, pending=PENDING, current_complete_prior_column_blocks=90)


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
    archive = root/'r782-original-paid9.zip'
    temporary = root/'r782-paid9-restoring'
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
                  scientific_state=facts, original_members=1145, original_uncompressed_bytes=1266561314,
                  administrative_seconds=time.monotonic()-start, old_log_requests=0,
                  scientific_evaluations=0)
    (history/'verified-restoration.json').write_text(plain(record)+'\n')
    # The only preexisting path is the new administrative donor report, already copied.
    paid.rename(root/'r782-paid9-donor-report-only')
    temporary.rename(paid)
    archive.unlink()
    print('R782_PAID9_ORIGINAL_RESTORED '+plain(record), flush=True)


if __name__ == '__main__':
    main()
