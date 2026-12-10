"""Read the material field, its original source receipts, and measured spline evaluations."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

import read_H040_soft_free270_fine_gram_and_recovered_M16_phase_frame_4f20805d as delegate_reader
import contact_H040_soft_free270_continue_the_verified_field_with_original_shoulder_spline_values_4f20805d as source

HERE = Path(__file__).resolve()
SCHEMA = 'q151-read-H040-fine-gram-original-shoulder-values-v1'
DELEGATE_READER = ["scripts/read_H040_soft_free270_fine_gram_and_recovered_M16_phase_frame_4f20805d.py","3aa103dbe091200435bc3f6df9f04f4ea377375e822f0027891edbf0a20fbb9e"]
OBSERVATION = 'H040_observed_original_shoulder_spline_reuse.json'
TRAVERSAL = re.compile(r'material_timing/traversal_([0-9]{5})(?:_committed_([0-9]{4}))?\.json')


def cache_summary(book, archive, registration):
    # Each timing snapshot is cumulative only within its own traversal. The
    # terminal snapshot takes precedence over the last durable partial one.
    by_number = {}
    for name in book.names:
        match = TRAVERSAL.fullmatch(name)
        if match:
            seq = int(match[1])
            rank = (match[2] is None, int(match[2] or '0'))
            by_number.setdefault(seq, []).append((rank, name))
    totals = dict(hits=0, misses=0, bypassed=0, original_miss_time_ns=0, lookup_time_ns=0)
    active = inactive = no_cache_record = rows = peak = 0
    first = last = None
    for seq in sorted(by_number):
        for _, name in sorted(by_number[seq], reverse=True):
            data, witness = book.doc(name)
            if (data.get('run_id') != str(archive['run_id']) or
                    data.get('source_commit') != archive['source_commit']):
                continue
            rows += 1
            if first is None:
                first = witness
            last = witness
            sample = data.get('shoulder_spline_cache')
            if sample is None:
                no_cache_record += 1
            elif sample.get('active') is True:
                active += 1
                for key in totals:
                    value = sample[key]
                    if type(value) is not int or value < 0:
                        raise ValueError('Invalid observed spline counter ' + key)
                    totals[key] += value
                peak = max(peak, sample['peak_array_bytes'])
            else:
                inactive += 1
            break
    return dict(archive=archive, physical_entry=registration['entry'],
                physical_request=registration['request'], spline_cache=registration['spline_cache'],
                timing_observer=registration['timing_observer'], traversals_with_timing=rows,
                active_traversals=active, inactive_traversals=inactive,
                traversals_without_cache_observation=no_cache_record, totals=totals,
                peak_cached_value_bytes=peak if active else None,
                first_timing_source=first, last_timing_source=last)


def with_cache_observations(book, registration, archive):
    original = delegate_reader.base.call_in_scope(delegate_reader.with_phase, source=source,
                    output_dir=output_dir, verify_evidence=verify_evidence)
    detail, verified = original(book, registration, archive)
    # Optional observation. Scientific restoration uses the original evidence.
    try:
        summary = cache_summary(book, archive, registration)
        body = (json.dumps(summary, separators=(',', ':'), allow_nan=False) + '\n').encode()
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / OBSERVATION).write_bytes(body)
        detail['spline_cache_observation'] = [OBSERVATION, len(body),
                                              sha256(body).hexdigest()]
    except (OSError, ValueError, TypeError, KeyError) as exc:
        detail['spline_cache_observation_error'] = dict(type=type(exc).__name__, reason=str(exc))
    return detail, verified


def read(args):
    plan = source.signed([str(args.plan), args.plan_sha256])
    source.check(plan['delegate_reader'] == DELEGATE_READER and
                 source.digest(Path(delegate_reader.__file__)) == DELEGATE_READER[1],
                 'Different original measured field and M16 reader')
    reader = delegate_reader.base.call_in_scope(delegate_reader.read, source=source, HERE=HERE,
                                                SCHEMA=SCHEMA, with_phase=with_cache_observations)
    return reader(args)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'grid-dir', 'out'):
        cli.add_argument('--' + key, type=Path, required=True)
    cli.add_argument('--plan-sha256', required=True)
    read(cli.parse_args())
