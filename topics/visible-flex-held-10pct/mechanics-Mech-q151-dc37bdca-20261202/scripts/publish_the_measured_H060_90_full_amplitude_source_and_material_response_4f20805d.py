"""Publish the stationary H060 ninety-degree full-amplitude response from its original archive."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import publish_original_small_numerical_documents_from_completed_298_readers_4f20805d as original


def run(args):
    plan = original.original.previous.signed([str(args.plan), args.plan_sha256])
    request = plan['archive']
    original.require(request['archive_name'] == 'q151-extension-47694304106-1-read-H060-full90-and-four-H010-intermediate-fields-after-their-saved-sources'
                     and request['archive_bytes'] < original.LIMIT, 'Different original archive')
    args.grid_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.grid_dir) as directory:
        path = Path(directory)/'source.zip'
        original.original.source.archive.archive_download(request, path)
        with ZipFile(path) as z:
            original.require(len(z.namelist()) == len(set(z.namelist())), 'Duplicate original member')
            data, manifest = original.document(z, 'three_original_material_continuation_receipts.json')
            original.require(original.digest(data) == plan['manifest_sha256'] and
                             manifest['cases']['H060_90']['reader_completed'] and not manifest['scientific_archive_errors'],
                             'Different original source manifest')
            member = 'H060/a90_i00_material_midpoint_responses.json'
            proof = manifest['cases']['H060_90']['ordinary_json'][member]
            original.require(proof == plan['response_member'], 'Different fixed-amplitude response')
            data, _ = original.document(z, 'H060_90/'+member)
            original.require(len(data) == proof['bytes'] and original.digest(data) == proof['sha256'],
                             'Different source response bytes')
            original.save(args.out/'a90_i00_material_midpoint_responses.json', data)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'out', 'grid-dir'):
        cli.add_argument('--'+key, type=Path, required=True)
    cli.add_argument('--plan-sha256', required=True)
    run(cli.parse_args())
