"""Read the original H040 material field and its optional Fourier table observations."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import read_H040_soft_free270_original_fine_gram_field_and_shoulder_spline_measurements_4f20805d as previous
import contact_H040_soft_free270_continue_with_original_Fourier_tables_for_each_shoulder_grid_4f20805d as source

HERE = Path(__file__).resolve()
SCHEMA = 'q151-read-H040-original-shoulder-Fourier-tables-v1'
PREVIOUS = ["scripts/read_H040_soft_free270_original_fine_gram_field_and_shoulder_spline_measurements_4f20805d.py","eee682e8b438919751c7adf7e8beaafc712b36b9e136b9379ca5cfaa22de64d6"]
OBSERVATION = 'H040_observed_original_shoulder_Fourier_tables.json'


def table_summary(book, archive, registration):
    candidates = {}
    for name in book.names:
        match = previous.TRAVERSAL.fullmatch(name)
        if match:
            rank = (match[2] is None, int(match[2] or '0'))
            candidates.setdefault(int(match[1]), []).append((rank, name))
    totals = dict(hits=0, misses=0, bypassed=0, psi_groups=0, original_miss_time_ns=0)
    rows = []
    for sequence in sorted(candidates):
        for _, name in sorted(candidates[sequence], reverse=True):
            page, witness = book.doc(name)
            if (page.get('run_id') != str(archive['run_id']) or
                    page.get('source_commit') != archive['source_commit']):
                continue
            sample = page.get('shoulder_fourier_tables')
            row = dict(traversal=sequence, source=witness, active=False,
                       start_cursor=page.get('start_cursor'), last_committed=page.get('last_committed'))
            if sample is None:
                row['reason'] = 'Observation absent'
            elif sample.get('active') is not True:
                row['reason'] = sample.get('reason')
            else:
                if (sample['geometry_sha256'] != source.angles.GEOMETRY or
                        sample['fourier_source_sha256'] != source.angles.FOURIER):
                    raise ValueError('Different source on the Fourier observation')
                for key in [*totals, 'peak_array_bytes']:
                    value = sample[key]
                    if type(value) is not int or value < 0:
                        raise ValueError('Invalid Fourier observation '+key)
                    row[key] = value
                row['active'] = True
                for key in totals:
                    totals[key] += row[key]
            rows.append(row)
            break
    return dict(archive=archive, physical_entry=registration['entry'],
                physical_request=registration['request'], table_helper=registration['fourier_tables'],
                timing_observer=registration['timing_observer'], totals=totals,
                peak_array_bytes=max((r['peak_array_bytes'] for r in rows if r['active']), default=None),
                traversals=rows)


def with_table_observations(book, registration, archive):
    inherited = previous.delegate_reader.base.call_in_scope(previous.with_cache_observations,
                    source=source, output_dir=output_dir, verify_evidence=verify_evidence)
    detail, verified = inherited(book, registration, archive)
    try:
        document = table_summary(book, archive, registration)
        body = (json.dumps(document, separators=(',', ':'), allow_nan=False)+'\n').encode()
        if len(body) >= 100000:
            raise ValueError('Fourier timing summary exceeds the small-record size')
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / OBSERVATION).write_bytes(body)
        detail['fourier_table_observation'] = [OBSERVATION, len(body), sha256(body).hexdigest()]
    except (KeyError, OSError, TypeError, ValueError) as exc:
        detail['fourier_table_observation_error'] = dict(type=type(exc).__name__, reason=str(exc))
    return detail, verified


def read(args):
    plan = source.signed([str(args.plan), args.plan_sha256])
    source.check(plan['spline_reader'] == PREVIOUS and
                 source.digest(Path(previous.__file__)) == PREVIOUS[1],
                 'Different measured H040 field and spline reader')
    inherited = previous.delegate_reader.base.call_in_scope(previous.read, source=source, HERE=HERE,
                         SCHEMA=SCHEMA, with_cache_observations=with_table_observations)
    return inherited(args)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'grid-dir', 'out'):
        cli.add_argument('--' + key, type=Path, required=True)
    cli.add_argument('--plan-sha256', required=True)
    read(cli.parse_args())
