"""Install one verified upstream upload action with the single wide-directory glob fix.

This administrative program operates only in the designated public Actions repository.
It preserves the action inputs, upload implementation, paths, license, and native files.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
import time
import zipfile
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener, urlopen


REPOSITORY = 'Rogerhu12/math-research-public'
PIN = 'ea165f8d65b6e75b540449e92b4886f43607fa02'
FILES = {
    'dist/upload/index.js': (5051718, '89238fa3eb49937ea82c5d82006ee1fc6c6abaae'),
    'action.yml': (3159, '2a0ecf19e8d0087dd2e5d1785dcf764811e79fae'),
    'LICENSE': (1097, 'a67dca8b4f65d6bd351f6b1e333ce2cd84d843a5'),
}
ORIGINAL = b'stack.push(...childItems.reverse());'
REPLACEMENT = (b'for (let visibleUploadIndex = childItems.length - 1; visibleUploadIndex >= 0; '
               b'--visibleUploadIndex) { stack.push(childItems[visibleUploadIndex]); }')


def git_id(data):
    prefix = b'blob ' + str(len(data)).encode('ascii') + b'\0'
    return hashlib.sha1(prefix + data).hexdigest()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def public():
    if os.environ.get('GITHUB_ACTIONS') != 'true' or os.environ.get('GITHUB_REPOSITORY', '').lower() != REPOSITORY.lower():
        raise RuntimeError('This transport is restricted to the public research repository.')


def get_original(name, size, wanted):
    url = 'https://raw.githubusercontent.com/actions/upload-artifact/' + PIN + '/' + name
    for delay in (0, 1, 2, 4, 8):
        if delay:
            time.sleep(delay)
        try:
            with urlopen(Request(url, headers={'User-Agent': 'visible-pinned-upload-bootstrap'}), timeout=90) as response:
                data = response.read(size + 1)
        except (HTTPError, URLError, TimeoutError) as exc:
            code = getattr(exc, 'code', None)
            if delay == 8 or code is not None and code not in (408, 429, 500, 502, 503, 504):
                raise RuntimeError(f'Official upstream download failed for {name}, HTTP={code}.') from None
            continue
        if len(data) != size or git_id(data) != wanted:
            raise ValueError(f'Official blob identity mismatch for {name}.')
        return data
    raise RuntimeError('Official source retrieval did not complete.')


def install(receipt):
    public()
    started = time.monotonic()
    workspace = Path(os.environ['GITHUB_WORKSPACE']).resolve(strict=True)
    target = workspace / '.github/actions/visible-original-upload'
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() or target.is_symlink() or target.parent.resolve() != target.parent:
        raise ValueError('A fresh controlled local action path is required.')
    report = {'upstream': 'actions/upload-artifact', 'commit': PIN, 'files': {}, 'scientific_evaluations': 0}
    # The temporary directory shares the destination filesystem. Publish only after all three identities verify.
    with tempfile.TemporaryDirectory(dir=target.parent) as directory:
        stage = Path(directory) / 'action'
        for name, (size, original_id) in FILES.items():
            data = get_original(name, size, original_id)
            before = {'bytes': len(data), 'git_blob': git_id(data), 'sha256': sha(data)}
            patched = data
            if name == 'dist/upload/index.js':
                if data.count(ORIGINAL) != 1 or REPLACEMENT in data:
                    raise ValueError('The exact pinned wide-directory call is not unique.')
                at = data.index(ORIGINAL)
                patched = data[:at] + REPLACEMENT + data[at + len(ORIGINAL):]
                report['patch'] = {
                    'offset': at, 'original_count': 1, 'before': ORIGINAL.decode('ascii'),
                    'after': REPLACEMENT.decode('ascii'),
                    'context_before': data[max(0, at-180):at].decode('utf-8', 'replace'),
                    'context_after': data[at+len(ORIGINAL):at+len(ORIGINAL)+180].decode('utf-8', 'replace'),
                }
            dest = stage / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(patched)
            if dest.read_bytes() != patched:
                raise OSError('Installed source bytes differ from the verified input.')
            report['files'][name] = {'original': before, 'installed': {
                'bytes': len(patched), 'git_blob': git_id(patched), 'sha256': sha(patched)}}
        stage.rename(target)
    report['elapsed_administrative_seconds'] = time.monotonic() - started
    receipt.parent.mkdir(parents=True, exist_ok=True)
    if receipt.exists():
        raise ValueError('A new upload bootstrap receipt path is required.')
    receipt.write_text(json.dumps(report, sort_keys=True, indent=2) + '\n', encoding='utf-8')
    print('VISIBLE_PINNED_UPLOAD_BOOTSTRAP', json.dumps(report, separators=(',', ':')), flush=True)


FIXTURE_COUNT = 180000
MANIFEST = 'original-fixture-sha256.jsonl'


def item(index):
    label = ('.' if index % 4096 == 0 else '') + f'original-{index:06d}.bin'
    raw_index = index.to_bytes(8, 'little')
    data = b'VISIBLE-UPLOAD-ADMIN\0' + raw_index + hashlib.sha256(b'fixture-bytes/' + raw_index).digest()
    return label, data


def line(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':')) + '\n').encode('ascii')


def make_fixture(directory, receipt):
    public()
    started = time.monotonic()
    bootstrap = json.loads(receipt.read_bytes())
    if bootstrap.get('commit') != PIN or bootstrap['patch']['original_count'] != 1:
        raise ValueError('The official bootstrap receipt is required.')
    directory.mkdir(parents=True, exist_ok=False)
    with (directory / MANIFEST).open('xb') as manifest:
        manifest.write(line({'schema': 'visible-upload-native-byte-test-v1', 'count': FIXTURE_COUNT,
                             'bootstrap_receipt': bootstrap, 'scientific_evaluations': 0}))
        for i in range(FIXTURE_COUNT):
            name, data = item(i)
            with (directory / name).open('xb') as raw:
                raw.write(data)
            manifest.write(line([name, len(data), sha(data)]))
    print('VISIBLE_UPLOAD_FIXTURE_READY', json.dumps({'files': FIXTURE_COUNT, 'plus_manifest': 1,
          'original_manifest_sha256': sha((directory / MANIFEST).read_bytes()),
          'administrative_seconds': time.monotonic()-started, 'scientific_evaluations': 0}), flush=True)


class SingleHop(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def checked(url, headers):
    parsed = urlparse(url)
    if parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError('Invalid transport destination.')
    opener = build_opener(SingleHop())
    try:
        return opener.open(Request(url, headers=headers), timeout=120)
    except HTTPError as exc:
        return exc


def get_artifact(id_, output):
    prefix = 'https://api.github.com/repos/' + REPOSITORY + '/actions/artifacts/' + str(id_)
    auth = {'Authorization': 'Bearer ' + os.environ['GH_TOKEN'], 'User-Agent': 'visible-upload-return-verifier',
            'Accept': 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28'}
    # A new artifact may take a few seconds to appear to the REST reader. Only metadata I/O is retried.
    for delay in (0, 1, 2, 4, 8, 16):
        if delay:
            time.sleep(delay)
        with checked(prefix, auth) as reply:
            if reply.status == 200:
                metadata = json.load(reply)
                break
            if reply.status not in (404, 408, 429, 500, 502, 503, 504) or delay == 16:
                raise RuntimeError(f'Provider metadata returned HTTP {reply.status}.')
    else:
        raise RuntimeError('The uploaded artifact did not become visible.')
    expected_name = 'visible-native-upload-180000-' + os.environ['GITHUB_RUN_ID'] + '-' + os.environ['GITHUB_RUN_ATTEMPT']
    if (metadata['id'] != id_ or metadata['name'] != expected_name or metadata['expired']
            or metadata.get('workflow_run', {}).get('id') != int(os.environ['GITHUB_RUN_ID'])):
        raise ValueError('Returned artifact is not the one uploaded by this job.')
    base = prefix + '/zip'
    sums = hashlib.sha256()
    with output.open('xb') as target:
        url = base
        for hop in range(8):
            headers = auth if hop == 0 else {'User-Agent': 'visible-upload-return-verifier'}
            with checked(url, headers) as reply:
                if reply.status == 200:
                    while True:
                        buf = reply.read(2**20)
                        if not buf:
                            break
                        sums.update(buf)
                        target.write(buf)
                    break
                if reply.status not in (301, 302, 303, 307, 308) or not reply.headers.get('Location'):
                    raise RuntimeError(f'Artifact byte retrieval returned HTTP {reply.status}.')
                url = reply.headers['Location']
        else:
            raise RuntimeError('Too many provider redirects.')
    return metadata, sums.hexdigest()


def verify(directory, receipt, id_, from_action, result_path):
    public()
    start = time.monotonic()
    want = from_action.removeprefix('sha256:').lower()
    if len(want) != 64 or any(c not in '0123456789abcdef' for c in want):
        raise ValueError('The upload action did not return its exact SHA256.')
    with tempfile.TemporaryDirectory(dir=os.environ['RUNNER_TEMP']) as scratch:
        zip_path = Path(scratch) / 'returned-original.zip'
        try:
            metadata, actual_digest = get_artifact(id_, zip_path)
        except (URLError, TimeoutError) as exc:
            raise RuntimeError('Artifact transfer failed before its complete byte digest was established.') from None
        if zip_path.stat().st_size != metadata['size_in_bytes'] or actual_digest != want:
            raise ValueError('The original ZIP length or SHA256 does not match the provider and upload action.')
        provider_digest = metadata.get('digest')
        if provider_digest and provider_digest.lower() != 'sha256:' + want:
            raise ValueError('The provider transport digest differs.')
        with zipfile.ZipFile(zip_path) as returned:
            members = returned.infolist()
            inventory = {m.filename: m for m in members}
            if len(inventory) != len(members) or len(members) != FIXTURE_COUNT+1:
                raise ValueError('Unexpected, missing, or repeated original ZIP members.')
            original_manifest = (directory / MANIFEST).read_bytes()
            if returned.read(MANIFEST) != original_manifest:
                raise ValueError('The complete returned manifest differs from the bytewise original.')
            with returned.open(MANIFEST) as manifest:
                head = json.loads(manifest.readline())
                if head['bootstrap_receipt'] != json.loads(receipt.read_bytes()) or head['count'] != FIXTURE_COUNT:
                    raise ValueError('Returned manifest belongs to a different original fixture.')
                hidden = 0
                payload_bytes = 0
                for i in range(FIXTURE_COUNT):
                    name, expected = item(i)
                    record = json.loads(manifest.readline())
                    if record != [name, len(expected), sha(expected)]:
                        raise ValueError(f'Manifest content differs at index {i}.')
                    info = inventory.get(name)
                    source = (directory / name).read_bytes()
                    if (info is None or info.is_dir() or info.file_size != len(source)
                            or source != expected or returned.read(info) != source):
                        raise ValueError(f'Returned native bytes or path differ at index {i}.')
                    payload_bytes += len(source)
                    hidden += int(name.startswith('.'))
                if manifest.read(1):
                    raise ValueError('Unexpected trailing fixture manifest row.')
    result = {'artifact_id': id_, 'original_member_count': len(members), 'verified_native_files': FIXTURE_COUNT,
              'verified_hidden_files': hidden, 'verified_payload_bytes': payload_bytes,
              'original_manifest_sha256': sha(original_manifest), 'whole_zip_sha256': want,
              'whole_zip_bytes': metadata['size_in_bytes'], 'provider_digest': provider_digest,
              'upload_commit': PIN, 'scientific_evaluations': 0, 'administrative_seconds': time.monotonic()-start}
    result_path.write_bytes(line(result))
    print('VISIBLE_UPLOAD_180000_ALL_ORIGINAL_BYTES_RETURNED', json.dumps(result), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('operation', choices=('bootstrap', 'make-fixture', 'verify-fixture'))
    parser.add_argument('--receipt', required=True, type=Path)
    parser.add_argument('--directory', type=Path)
    parser.add_argument('--artifact-id', type=int)
    parser.add_argument('--artifact-digest')
    parser.add_argument('--verification-receipt', type=Path)
    args = parser.parse_args()
    if args.operation == 'bootstrap':
        install(args.receipt)
    elif args.operation == 'make-fixture' and args.directory:
        make_fixture(args.directory, args.receipt)
    elif (args.operation == 'verify-fixture' and args.directory and args.artifact_id and args.artifact_digest
          and args.verification_receipt):
        verify(args.directory, args.receipt, args.artifact_id, args.artifact_digest, args.verification_receipt)
    else:
        parser.error('The operation-specific input files and provider outputs are required.')
