"""Read the original two-repository rules record from a measured workflow archive."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_H020_H060_H080_registered_grip_paths_from_244_actual_archives_4f20805d as original


def main(args):
    plan = original.previous.signed([str(args.plan), args.plan_sha256])
    item = plan['archive']
    expected_name = f"q151-extension-{item['run_id']}-{plan['attempt']}-rules-refresh"
    original.require(item['archive_name'] == expected_name and 0 < item['archive_bytes'] < 100000,
                     'Different rules archive')
    args.grid_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.grid_dir) as temp:
        path = Path(temp) / 'original.zip'
        original.source.archive.archive_download(item, path)
        with ZipFile(path) as archive:
            names = archive.namelist()
            original.require(names.count('rules.json') == 1 and 0 < archive.getinfo('rules.json').file_size < 100000,
                             'Missing or ambiguous original rules record')
            body = archive.read('rules.json')
    result = json.loads(body)
    original.require(result['session'] == 'Mech-q151-4f20805d-20261202' and result['source_sha'] == item['source_commit']
                     and [r['repository'] for r in result['repositories']] == ['Rogerhu12/math-research-public', 'Rogerhu12/math-research'],
                     'Different original rules record')
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / 'rules.json').write_bytes(body)
    if plan.get('round') == 94:
        try:
            from inspect_completed_free_phase_registration_references_4f20805d import check
            check(args.out, 'inspect_completed_unchanged_publication_receipts_4f20805d',
                  '4db4623752b85c665372d8a6562cd4de41fa47e8cd3215792cf3ca089ae91bd2', publication=True)
        except Exception as exc:
            failure = {'complete': False, 'error_type': type(exc).__name__, 'reason': str(exc)[:1000]}
            (args.out / 'completed_publication_reference_check.json').write_text(json.dumps(failure)+'\n')



if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for option in ('plan', 'out', 'grid-dir'):
        parser.add_argument('--' + option, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    main(parser.parse_args())
