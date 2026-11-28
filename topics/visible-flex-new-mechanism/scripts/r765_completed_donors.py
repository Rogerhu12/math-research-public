"""Receive two completed physical donors and preserve the four root documents of the R760 allocation."""
import argparse
import json
import os
from pathlib import Path
import struct
import time
import zipfile

from completed_artifact_prefetch_20261128 import REPO, digest, emit, plain, receive, require, utc, verified_metadata
from r754_ranged_zip import RangedArchive


R760 = (46183791068, 141099052121, 15278898865, 8513569761,
        '320747e22403835169f091197d208edcf827da0dc63c680d6f80fcc37a61d2d5')
R750 = (46174873079, 141071182352, 15276188258, 7114742915,
        '49762b330eaf3dc254caf9002b50ab1b730b85ba0aea7c324f37911b8001c38e')
RECOVERED = '9f3f7d1a434e6e48878bb6e87983d04513229409f409824b0a626cab37ce593f'
LAST_TERMINAL = 'bac5535f6a4ba250b0e7cc67a2e1a9a392adc6c60ee4752469edd09bab132212'
LAST_CONTROL = 'dc3684a40cbac5de1b73f32c4b0b5dfeb07a54f82785e6161be9ad4433bcd061'
ROOT_DOCUMENTS = ('input-identity', 'terminal', 'continuation', 'source-identity')


def pinned(spec):
    return tuple(spec[key] for key in ('run_id', 'job_id', 'artifact_id', 'artifact_bytes', 'artifact_sha256'))


def preserve(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        require(path.read_bytes() == data, 'different previous administrative document ' + path.name)
    else:
        path.write_bytes(data)


def extract_documents(archive, spec, parent, manifest, directory):
    with zipfile.ZipFile(archive) as source:
        members = source.infolist()
        names = {item.filename for item in members}
        require(len(names) == len(members), 'duplicate completed donor members')
        ids = {p for p in names if p == 'input-identity.json' or p.endswith('/input-identity.json')}
        require(ids == {'input-identity.json', 'r760-first-original/input-identity.json'},
                'different root or nested previous input identity')
        raw = {}
        selected = {}
        for name in ROOT_DOCUMENTS:
            member = name + '.json'
            require(source.getinfo(member).file_size <= 32 * 2**20, 'excessive original document size')
            data = source.read(member)
            raw[name] = data
            selected[name] = dict(member=member, bytes=len(data), sha256=digest(data))

    inp, terminal, state = (json.loads(raw[name]) for name in ROOT_DOCUMENTS[:3])
    source_id = json.loads(raw['source-identity'])
    expected = {n: manifest['source_sha256'][n] for n in manifest['original_31_R760_sources']}
    require(isinstance(source_id, dict) and len(expected) == 31 and inp['sha256'] == expected
            and digest(plain(inp).encode()) == spec['input_identity'] == RECOVERED
            and inp['settings']['R750_parent'] == parent, 'different completed R760 equations or R750 receipt')
    require((inp['python'], inp['numpy'], inp['scipy']) == ('3.12.14', '2.3.5', '1.17.0'),
            'different original runtime')
    require(selected['terminal']['sha256'] == spec['expected_artifact_terminal_sha256'] == LAST_TERMINAL
            and len(raw['terminal']) == spec['expected_artifact_terminal_bytes'] == 97409
            and terminal['run'] == str(R760[0]) + '-1' and terminal['input_identity'] == RECOVERED
            and terminal['active_operation'] == spec['active_operation'] and terminal['error'] is None,
            'different naturally completed R760 terminal')
    require([state[k] for k in ('accepted', 'phase_index', 'iteration', 'line', 'degree')] == [9, 2, 1, 0, 5]
            and len(state['records']) == terminal['finished_phase_records'] == 2
            and state['current']['phase'] == .008 and state['current']['q'] == spec['active_operation']['key'][3],
            'different prior continuation frontier')
    for key in ('q', 'current_q'):
        q = state[key]
        require(len(q) == 1752 and digest(struct.pack('<1752d', *q)) == LAST_CONTROL,
                'different actual paid 1752 controls')

    for name, data in raw.items():
        preserve(directory / (name + '.json'), data)
    preserve(directory / 'original-member-metadata.json', (plain([
        dict(name=i.filename, compressed=i.compress_size, bytes=i.file_size, crc32=i.CRC,
             offset=i.header_offset, method=i.compress_type) for i in members]) + '\n').encode())
    # Only immutable values enter the scientific identity and every subsequent restoration.
    fields = ('input_identity', 'run_id', 'job_id', 'artifact_id', 'artifact_bytes', 'artifact_sha256',
              'head_sha', 'naturally_completed_at')
    stable = {key: spec[key] for key in fields}
    stable.update(member_count=len(members), selected_documents=selected, terminal_sha256=LAST_TERMINAL,
                  continuation_sha256=selected['continuation']['sha256'],
                  source_identity_sha256=selected['source-identity']['sha256'])
    return (plain(stable) + '\n').encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('r760-metadata', 'r750-metadata', 'manifest', 'r760-zip', 'r750-zip', 'donor-receipt', 'state'):
        parser.add_argument('--' + arg, required=True)
    parser.add_argument('--metadata-only', action='store_true',
                        help='use read-only authenticated byte ranges for the four R760 documents, omit both ZIP transfers')
    args = parser.parse_args()
    require(os.environ.get('GITHUB_ACTIONS') == 'true' and os.environ.get('GITHUB_REPOSITORY', '').lower() == REPO.lower()
            and os.environ.get('GITHUB_RUN_ID', '').isdigit(), 'requires the public research Actions runner')
    spec, parent, manifest = (json.loads(Path(path).read_text()) for path in
                              (args.r760_metadata, args.r750_metadata, args.manifest))
    require(pinned(spec) == R760 and pinned(parent) == R750, 'unexpected physical lineage')
    sid = os.environ['GITHUB_RUN_ID'] + '-' + os.environ['GITHUB_RUN_ATTEMPT']
    transport = Path(args.state) / 'transport'
    transport.mkdir(parents=True, exist_ok=True)
    directory = transport / 'R760-original-four-documents'
    out = transport / (sid + '-two-completed-donors.json')
    report = dict(consumer_run=sid, started_at=utc(), scientific_evaluations=0, old_log_requests=0)
    start = time.monotonic()
    if args.metadata_only:
        provider = verified_metadata(spec)
        with RangedArchive(spec, authenticated=True) as ranged:
            result = extract_documents(ranged, spec, parent, manifest, directory)
            report['R760'] = dict(provider=provider, strong_etag=ranged.etag, ranges=ranged.ranges,
                                  downloaded_bytes=ranged.bytes_received, whole_ZIP_sha256_recomputed=False)
    else:
        report['R760'] = receive(spec, Path(args.r760_zip))
        out.write_text(plain(report) + '\n')
        result = extract_documents(Path(args.r760_zip), spec, parent, manifest, directory)
    preserve(Path(args.donor_receipt), result)
    preserve(transport / 'immutable-R760-donor.json', result)
    report['stable_R760_receipt_sha256'] = digest(result)
    out.write_text(plain(report) + '\n')
    if not args.metadata_only:
        report['R750'] = receive(parent, Path(args.r750_zip))
    report.update(completed_at=utc(), administrative_seconds=time.monotonic() - start, transport_complete=True,
                  metadata_only=args.metadata_only, signed_addresses_and_credentials_written=False)
    out.write_text(plain(report) + '\n')
    emit(report)


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        emit(dict(transport_complete=False, scientific_evaluations=0, error_type=type(exc).__name__,
                  error=str(exc) if isinstance(exc, ValueError) else 'completed R765 donor transfer failed'))
        raise SystemExit(2) from None
