"""Restore the original R745 midpoint DOP polynomials and R738 cap inputs by byte identity.

No numerical library or scientific source is imported. The full archive SHA and
natural job receipt are verified first. Every original member has a second
size and SHA check from the original request or the original checkpoint ledger.
"""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import time
import zipfile

from completed_artifact_prefetch_20261128 import plain, receive, require


TOPIC = Path('topics/visible-flex-new-mechanism')
OUTPUT = Path('r773-sources')


def unpack_index(archive):
    names = {}
    for member in archive.infolist():
        path = PurePosixPath(member.filename)
        require(not path.is_absolute() and '..' not in path.parts and
                '\\' not in member.filename and '\x00' not in member.filename,
                'Unexpected path in paid archive.')
        require(stat.S_IFMT(member.external_attr >> 16) in (0, stat.S_IFREG, stat.S_IFDIR),
                'Non-regular paid archive object.')
        require(member.filename not in names, 'Duplicate paid archive object.')
        names[member.filename] = member
    return names


def original(archive, names, member, size, digest, destination, receipt):
    matches = [name for name in names if name == member or name.endswith('/'+member)]
    require(len(matches) == 1, 'Missing or ambiguous original object '+member)
    name = matches[0]
    require(names[name].file_size == size, 'Wrong original size for '+name)
    raw = archive.read(names[name])
    require(len(raw) == size and hashlib.sha256(raw).hexdigest() == digest,
            'Wrong original SHA256 for '+name)
    path = OUTPUT / destination
    path.parent.mkdir(exist_ok=True, parents=True)
    with path.open('xb') as file:
        file.write(raw)
    receipt['members'].append(dict(member=name, destination=str(destination), bytes=size,
                                   sha256=digest, artifact_id=receipt['current_artifact']))
    return raw


def ingest745(archive, names, inputs, receipt):
    spec = inputs['r745_ledger']
    raw = original(archive, names, 'ledger.json', spec['bytes'], spec['sha256'],
                   'r745/ledger.json', receipt)
    ledger = json.loads(raw)
    require(ledger['fingerprint'] == inputs['r745_fingerprint'], 'Wrong R745 field.')
    for prefix in inputs['r745_exact_midpoint_prefixes']:
        suffixes = [key[len(prefix):] for key in ledger['kept'] if key.startswith(prefix)]
        require(suffixes and all(n.isdecimal() and str(int(n)) == n for n in suffixes),
                'Unexpected R745 segment index.')
        require(sorted(int(n) for n in suffixes) == list(range(inputs['r745_segments_per_side'])),
                'Incomplete original R745 midpoint segment sequence.')
        for n in range(len(suffixes)):
            key = prefix + str(n)
            size, digest = ledger['kept'][key]
            member = key + '.npz'
            original(archive, names, member, size, digest, 'r745/'+member, receipt)
    receipt['r745_original_ledger'] = dict(cumulative_seconds=ledger['cumulative_seconds'],
                                           counts=ledger['counts'], fingerprint=ledger['fingerprint'])


def ingest738(archive, names, inputs, receipt):
    request_path = TOPIC / 'computations' / 'request-r745-thick-true-two-valley-kernel-20261128.json'
    raw = request_path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == inputs['r745_request_sha256'],
            'The prior R745 request changed.')
    files = json.loads(raw)['completed_sources']['files']
    subset = inputs['r738_members']
    require(len(subset) == len(set(subset)), 'Duplicate R738 member.')
    for member in subset:
        spec = files[member]
        original(archive, names, member, spec['bytes'], spec['sha256'], member, receipt)
    ledger = json.loads((OUTPUT / 'r738/ledger.json').read_bytes())
    require(ledger['fingerprint'] == inputs['r738_fingerprint'], 'Wrong R738 field.')
    for member in subset:
        if member.endswith('.npz'):
            key = Path(member).stem
            require(ledger['kept'][key] == [files[member]['bytes'], files[member]['sha256']],
                    'Original R738 member differs from its native ledger.')


def main():
    require(os.environ.get('GITHUB_ACTIONS') == 'true'
            and os.environ.get('GITHUB_REPOSITORY','').lower() == 'rogerhu12/math-research-public'
            and os.environ.get('GITHUB_RUN_ID','').isdigit(), 'Public Actions only.')
    start = time.monotonic()
    inputs = json.loads(Path(os.environ['R773_REQUEST']).read_bytes())['completed_sources']
    target = Path(os.environ['RUNNER_TEMP']) / 'r773-paid'
    target.mkdir(exist_ok=True, parents=True)
    record = target / 'original-byte-transport.json'
    receipt = dict(consumer_run=os.environ['GITHUB_RUN_ID'], attempt=os.environ['GITHUB_RUN_ATTEMPT'],
                   archives=[], members=[], new_scientific_evaluations=0, old_log_requests=0,
                   complete=False, credentials_written=False)
    try:
        OUTPUT.mkdir(exist_ok=False)
        for kind, function in (('r745_archive', ingest745), ('r738_receiver', ingest738)):
            spec = inputs[kind]
            receipt['current_artifact'] = spec['artifact_id']
            path = Path(os.environ['RUNNER_TEMP']) / ('r773-'+str(spec['artifact_id'])+'.zip')
            receipt['archives'].append(receive(spec, path))
            with zipfile.ZipFile(path) as archive:
                function(archive, unpack_index(archive), inputs, receipt)
            path.unlink()
            receipt['administrative_seconds'] = time.monotonic() - start
            record.write_text(plain(receipt)+'\n')
        for name, spec in inputs['published_original_finals'].items():
            path = TOPIC / 'computations' / spec['original']
            raw = path.read_bytes()
            require(len(raw) == spec['bytes'] and hashlib.sha256(raw).hexdigest() == spec['sha256'],
                    'Published literal FINAL differs: '+name)
            with (OUTPUT/name).open('xb') as file:
                file.write(raw)
            receipt['members'].append(dict(repository_path=str(path), destination=name,
                                           bytes=len(raw), sha256=spec['sha256']))
        receipt['complete'] = True
    finally:
        receipt['administrative_seconds'] = time.monotonic() - start
        record.write_text(plain(receipt)+'\n')
        print('R773_ORIGINAL_BYTE_RECEIPT '+plain(receipt), flush=True)


if __name__ == '__main__':
    main()
