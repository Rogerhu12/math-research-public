"""Publish the original small numerical JSON documents from three completed readers."""
import argparse
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_H020_H060_H080_registered_grip_paths_from_244_actual_archives_4f20805d as original


def receive(case, directory, scratch):
    archive = case['archive']
    expected = case['members']
    original.require(0 < archive['archive_bytes'] < 100000 and expected, 'Invalid original archive registration')
    with TemporaryDirectory(dir=scratch) as temp:
        path = Path(temp) / 'original.zip'
        original.source.archive.archive_download(archive, path)
        with ZipFile(path) as sources:
            names = sources.namelist()
            original.require(len(names) == len(set(names)), 'Duplicate original member name')
            verified = {}
            for name, (size, checksum) in expected.items():
                member = PurePosixPath(name)
                original.require(not member.is_absolute() and '..' not in member.parts and
                                 str(member) == name and member.suffix == '.json' and
                                 0 < size < 100000 and sources.getinfo(name).file_size == size,
                                 'Unexpected JSON member ' + name)
                body = sources.read(name)
                original.require(len(body) == size and sha256(body).hexdigest() == checksum and
                                 isinstance(json.loads(body), (dict, list)), 'Different original JSON ' + name)
                verified[name] = body
            for name, body in verified.items():
                target = directory / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(body)
    return len(expected)


def main(args):
    registration = original.previous.signed([str(args.plan), args.plan_sha256])
    args.out.mkdir(parents=True, exist_ok=True)
    args.grid_dir.mkdir(parents=True, exist_ok=True)
    failed = {}
    for key, case in registration['cases'].items():
        original.require(key in ('contact', 'K81_M13', 'M15'), 'Unknown study')
        try:
            count = receive(case, args.out / key, args.grid_dir)
            print(key, count, 'original numerical JSON files', flush=True)
        except Exception as error:
            failed[key] = {'type': type(error).__name__, 'message': str(error)}
    if failed:
        (args.out / 'unread_original_json.json').write_text(json.dumps(failed, indent=2) + '\n')
        raise RuntimeError('Original numerical files unavailable for ' + ', '.join(failed))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for option in ('plan', 'out', 'grid-dir'):
        parser.add_argument('--' + option, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    main(parser.parse_args())
