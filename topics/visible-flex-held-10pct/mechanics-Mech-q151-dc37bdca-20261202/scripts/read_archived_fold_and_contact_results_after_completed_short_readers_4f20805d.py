"""Relay the exact output of completed small archive reads."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a30_K81_M13_measured_fold_and_native_frame_in_the_same_archive_4f20805d as previous


def receive(entry, folder, temp):
    label = entry['label']
    source = entry['archive']
    path = temp / (label + '.zip')
    previous.archive.archive_download(source, path)
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != source['archive_sha256'] or len(raw) != source['archive_bytes']:
        raise RuntimeError('Archive checksum or byte count differs at ' + label)
    encoded = base64.b64encode(raw).decode('ascii')
    count = (len(encoded) + 1535) // 1536
    print(f'Q151_ZIP_BEGIN {label} {len(raw)} {digest} {count}', flush=True)
    for index in range(count):
        print(f'Q151_ZIP_PART {label} {index} {encoded[index*1536:(index+1)*1536]}', flush=True)
    print(f'Q151_ZIP_END {label} {digest}', flush=True)
    members = {}
    with ZipFile(path) as z:
        for info in z.infolist():
            name = Path(info.filename)
            if info.is_dir():
                continue
            if name.is_absolute() or '..' in name.parts or info.filename in members:
                raise ValueError('Invalid or repeated member in ' + label)
            data = z.read(info)
            members[info.filename] = [len(data), hashlib.sha256(data).hexdigest()]
        for required in entry.get('required', []):
            if required not in members:
                raise ValueError('Missing measured document ' + required)
            if required in entry.get('publish', []):
                value = json.loads(z.read(required))
                # Keep the measured coordinate/matrix signatures available without decoding the ZIP.
                if required == 'actual_30_K81_M13_native_frame.json':
                    value.pop('original_frame_witness', None)
                previous.archive.save(folder / (label + '_' + Path(required).name), value)
    return dict(archive=source, members=members, original_bytes=len(raw), sha256=digest)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--out', type=Path, required=True)
    cli.add_argument('--grid-dir', type=Path, required=True)
    cli.add_argument('--registration', required=True)
    cli.add_argument('--sha256', required=True)
    cli.add_argument('--label', choices=('K81_M13', 'M15', 'contact'), required=True)
    args = cli.parse_args()
    plan = previous.signed.read_registered([args.registration, args.sha256])
    args.out.mkdir(parents=True, exist_ok=True)
    args.grid_dir.mkdir(parents=True, exist_ok=True)
    selected = [entry for entry in plan['sources'] if entry['label'] == args.label]
    if len(selected) != 1:
        raise ValueError('Expected one signed source for the requested label')
    errors = {}
    for entry in selected:
        label = entry['label']
        try:
            with TemporaryDirectory(dir=args.grid_dir) as root:
                received = receive(entry, args.out, Path(root))
            previous.archive.save(args.out / (label + '_signed_members.json'), received)
        except Exception as exc:
            errors[label] = str(exc)
    if errors:
        previous.archive.save(args.out / 'archive_read_errors.json', errors)
        raise RuntimeError('One or more original short results could not be received')


if __name__ == '__main__':
    main()
