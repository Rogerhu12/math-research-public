"""Read the three completed numerical jobs from their individual signed archives, one at a time."""
import argparse
from copy import copy
from hashlib import sha256
import json
from pathlib import Path
import traceback

import read_three_actual_H080_half_turn_contact_fields_from_their_original_comparison_4f20805d as halfturn
import read_a60_coupled_fold_after_the_six_measured_G3_sections_4f20805d as sixty
import read_a30_K81_M11_actual_connected_pair_and_material_cursors_4f20805d as thirty

CASES = (
    ('H080_halfturn', halfturn, 'original_half_turn_comparison_receipt.json'),
    ('a60', sixty, 'a60_actual_affine_fold_after_six_measured_G3_sections.json'),
    ('a30', thirty, 'actual_a30_K81_M11_pair_and_source_cursors.json'),
)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--registration', required=True)
    parser.add_argument('--sha256', required=True)
    parser.add_argument('--grid-dir', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    settings = sixty.registered([args.registration, args.sha256])
    args.out.mkdir(parents=True, exist_ok=True)
    args.grid_dir.mkdir(parents=True, exist_ok=True)
    reports = {}
    failures = []
    for angle, reader, result_name in CASES:
        record = settings[angle]
        child = copy(args)
        child.out = args.out / angle
        child.out.mkdir(parents=True, exist_ok=True)
        try:
            sixty.require(sha256(Path(reader.__file__).read_bytes()).hexdigest() == record['entry'][1]
                          and Path(record['entry'][0]).name == Path(reader.__file__).name,
                          'Changed original numerical readback')
            registration = sixty.registered(record['registration'])
            reader.run(child, registration)
            result = child.out / result_name
            raw = result.read_bytes()
            document = json.loads(raw)
            reports[angle] = dict(member=result.relative_to(args.out).as_posix(), bytes=len(raw),
                                  sha256=sha256(raw).hexdigest(), status=document.get('status'),
                                  archive_id=registration['archive_id'], archive_sha256=registration['archive_sha256'])
        except Exception as exc:
            failures.append(angle)
            fault = dict(type=type(exc).__name__, message=str(exc), traceback=traceback.format_exc())
            sixty.archive.save(child.out/'original_read_failure.json', fault)
            reports[angle] = dict(status='read_failure', failure=str(exc))
        sixty.archive.save(args.out/'three_original_numerical_readbacks.json', reports)
    if failures:
        raise RuntimeError('Archive readback failed for '+', '.join(failures))


if __name__ == '__main__':
    main()
