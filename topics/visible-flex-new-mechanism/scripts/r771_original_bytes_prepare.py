"""R771: receive only complete, immutable, naturally finished input bytes.

No scientific module is imported here. Every consumed member is matched by
length and SHA256. Signed URLs and credentials are never saved.
"""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import time
import zipfile

from completed_artifact_prefetch_20261128 import receive, require, plain

TOPIC = Path('topics/visible-flex-new-mechanism')
OUTPUT = Path('r771-sources')
PARENTS = [
    dict(run_id=46184609168, job_id=141101585159,
         head_sha='780f6991c9812f1f35d21174e8c34ea6d2af7d06',
         naturally_completed_at='2026-11-28T20:07:24Z',
         expected_conclusion='success', artifact_id=15279405765,
         artifact_bytes=4718061,
         artifact_sha256='703b6324319a3c8e57c562e6500f3b9ce01262f81eb3285388a6331ad4547d12'),
    dict(run_id=46173599730, job_id=141067245889,
         head_sha='e10b0e5b5329c2ccec5fd23ba8a68966501cc00a',
         naturally_completed_at='2026-11-28T18:02:33Z',
         expected_conclusion='success', artifact_id=15274637249,
         artifact_bytes=25054290,
         artifact_sha256='8ca26ba4cd6ba76eab78c4c1e1ddc556591374dd98590c8aca088daf56840778')
]
SELECTED = [
    [('units.jsonl', 'r759-units.jsonl', 23339421,
      '92d5c6026c0cb887303611a14bb8ed2f3fb4935b905fe98a98088229775d4424')],
    [('r738/r738-negative-and-deep.jsonl', 'r738-negative-and-deep.jsonl', 37193443,
      'fd817bd16ec54d06d70094186c5432b0696c48d48c0375faa3a1725873f392f4'),
     ('r738/r734-original-tail.jsonl', 'r734-original-tail.jsonl', 7643515,
      '4db22d7323c1ba41df6ad28bfb5c8fd5bc1f81f738050b97b6d472c5afccd2cc'),
     ('r738/complete_tail_source.npz', 'r738-complete.npz', 13093,
      'cc1826cc43e71c7575ba6a042dcfd06d0df7f1b40e2e17f7696d96f79e9bda20'),
     ('completed-input-transport.json', 'r738-original-receiver-transport.json', 22450,
      'e8cb1def019ab586a5f2ac032dd2cf98ae58197f92709a69fd136884653f910a')]
]
COPIES = [
    ('r759-original-strict-double-kernel-terminal-20261128.json', 'r759-final.json', 32569,
     '104d3ed8a19d85516db61960971b62d940e7e84db609e9b667079671d9ac89e3'),
    ('r745-original-natural-terminal-20261128.json', 'r745-final.json', 30183,
     'e9ec284cc041db1649576ad6ef8e0fe97247ac2717bc8b1a857658b54bb5b21b'),
    ('r759-original-first-depth6-blocks.json', 'r745-depth6.json', 93744,
     'd07dc6fc1972061c4cabe75a2da679b7b26d6f86d8bf65f8d39e02a2352292b9')
]


def store_verified(raw, name, size, digest):
    require(len(raw) == size and hashlib.sha256(raw).hexdigest() == digest,
            'the original paid byte object differs: ' + name)
    target = OUTPUT / name
    require(not target.exists(), 'do not overwrite an existing original input')
    target.write_bytes(raw)
    return dict(name=name, bytes=size, sha256=digest)


def main():
    require(os.environ.get('GITHUB_ACTIONS') == 'true'
            and os.environ.get('GITHUB_REPOSITORY', '').lower()
            == 'rogerhu12/math-research-public'
            and os.environ.get('GITHUB_RUN_ID', '').isdigit(),
            'original input preparation is restricted to the public Actions runner')
    started = time.monotonic()
    paid = Path(os.environ['RUNNER_TEMP']) / 'r771-paid'
    paid.mkdir(parents=True, exist_ok=True)
    require(not OUTPUT.exists(), 'the original source destination already exists')
    OUTPUT.mkdir()
    report = dict(consumer_run=os.environ['GITHUB_RUN_ID'],
                  consumer_attempt=os.environ.get('GITHUB_RUN_ATTEMPT', '1'),
                  original_archives=[], input_members=[], completed=False,
                  new_scientific_evaluations=0, old_log_requests=0,
                  signed_addresses_or_credentials_written=False)
    receipt = paid / 'original-byte-transport.json'
    try:
        for spec, selected in zip(PARENTS, SELECTED):
            archive = Path(os.environ['RUNNER_TEMP']) / (
                'r771-original-' + str(spec['artifact_id']) + '.zip')
            report['original_archives'].append(receive(spec, archive))
            with zipfile.ZipFile(archive) as original:
                members = original.infolist()
                names = [m.filename for m in members]
                require(len(names) == len(set(names)), 'duplicate immutable ZIP member')
                for m in members:
                    p = PurePosixPath(m.filename)
                    require(not p.is_absolute() and '..' not in p.parts
                            and '\\' not in m.filename and '\x00' not in m.filename,
                            'invalid original archive path')
                    require(stat.S_IFMT(m.external_attr >> 16)
                            in (0, stat.S_IFREG, stat.S_IFDIR), 'unexpected archive object')
                for source, destination, size, digest in selected:
                    candidates = [n for n in names if n == source or n.endswith('/' + source)]
                    require(len(candidates) == 1, 'ambiguous exact original member: ' + source)
                    member = candidates[0]
                    require(original.getinfo(member).file_size == size,
                            'the original member length differs')
                    row = store_verified(original.read(member), destination, size, digest)
                    row.update(artifact_id=spec['artifact_id'], original_member=member)
                    report['input_members'].append(row)
            # The complete digest was checked before extraction. The small input
            # members and immutable receipt suffice; the scientific state is untouched.
            archive.unlink()
            report['administrative_seconds'] = time.monotonic() - started
            receipt.write_text(plain(report) + '\n')
        for original, destination, size, digest in COPIES:
            row = store_verified((TOPIC / 'computations' / original).read_bytes(),
                                 destination, size, digest)
            row['repository_path'] = str(TOPIC / 'computations' / original)
            report['input_members'].append(row)
        report['completed'] = True
    finally:
        report['administrative_seconds'] = time.monotonic() - started
        receipt.write_text(plain(report) + '\n')
        print('R771_ORIGINAL_INPUT_TRANSPORT ' + plain(report), flush=True)


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print('R771_ORIGINAL_INPUT_FAILURE ' + plain(dict(
            error_type=type(error).__name__,
            error=str(error) if isinstance(error, ValueError) else 'original byte preparation failed',
            new_scientific_evaluations=0)), flush=True)
        raise SystemExit(2) from None
