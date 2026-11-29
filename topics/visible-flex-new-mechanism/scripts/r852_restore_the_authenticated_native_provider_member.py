"""Authenticate the metadata ZIP once and retain its exact native provider-member identity."""
import json
import os
from pathlib import Path, PurePosixPath
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

import r852_native_first221_failed_material_checkpoint as original


def argument(option):
    positions = [i for i, value in enumerate(sys.argv[:-1]) if value == option]
    original.require(len(positions) == 1, 'missing or repeated restore path')
    return positions[0] + 1


def main():
    original.require(sys.argv[1:2] == ['restore'], 'only the original restore entry is supported')
    original.require(os.environ.get('GITHUB_ACTIONS') == 'true' and
                     os.environ.get('GITHUB_REPOSITORY', '').lower() == original.REPO.lower(),
                     'use the public authenticated restore')
    i = argument('--provider')
    outer_descriptor = Path(sys.argv[i]).read_bytes()
    p = json.loads(outer_descriptor)
    original.require(p['original'] == original.SOURCE, 'different original scientific artifact')
    out = Path(sys.argv[argument('--out')])
    original.require(not out.exists(), 'existing output')
    out.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix='r852-original-provider-', dir=out.parent) as temp:
        directory = Path(temp)
        outer = directory / 'metadata.zip'
        transport = original.receive(p['completed_metadata'], outer)
        with ZipFile(outer) as archive:
            names = [original.check_name(item) for item in archive.infolist()]
            original.require(len(names) == len(set(names)), 'duplicate metadata member')
            matches = [name for name in names if PurePosixPath(name).name == 'complete-original-provider.json']
            original.require(len(matches) == 1, 'ambiguous member identity')
            name = matches[0]
            raw = archive.read(name)
        measured = original.pin(raw)
        original.require('provider_member' not in p or p['provider_member'] == measured,
                         'different measured provider')
        effective = directory / 'effective-provider.json'
        original.write(effective, dict(p, provider_member=measured))

        def reuse(spec, destination):
            original.require(spec == p['completed_metadata'] and outer.is_file() and not destination.exists(),
                             'different or repeated metadata transfer')
            outer.rename(destination)
            return transport

        args = list(sys.argv)
        args[i] = str(effective)
        with patch.object(original, 'receive', reuse), patch.object(sys, 'argv', args):
            original.main()
        saved = out / 'previous-natural' / original.RUN
        original.require((saved / 'complete-original-provider.json').read_bytes() == raw,
                         'restored native provider changed')
        (saved / 'original-checkpoint-descriptor.json').write_bytes(outer_descriptor)
        record = dict(metadata=p['completed_metadata'], member=name, **measured)
        original.write(saved / 'official-metadata-provider-member.json', record)
        print('R852_AUTHENTICATED_PROVIDER_MEMBER', original.plain(record), flush=True)


if __name__ == '__main__':
    main()
