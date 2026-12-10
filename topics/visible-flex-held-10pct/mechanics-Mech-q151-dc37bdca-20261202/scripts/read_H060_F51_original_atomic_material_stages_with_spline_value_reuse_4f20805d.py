"""Read the signed F51 stage, original field and paired work with optional timing observations."""
import argparse
import json
import math
from pathlib import Path
from types import FunctionType

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE = Path(__file__).resolve()
PHYSICAL = ["scripts/contact_H060_F51_continue_original_atomic_material_stages_with_spline_value_reuse_4f20805d.py","6bede5aad64f8b1ce9ca083dc5ba2e60cfa78e1ffd321f9748384ef9848c6766"]
PREVIOUS = ['scripts/read_H060_F51_original_atomic_material_checkpoints_and_stage_continuation_4f20805d.py',
            '867a0cf64b8cca5170ffbb273da00b36a5cdbc9e19f58c94c47c473786e6b100']


def read_observations(b, w, marker, stage, out):
    name = w.OBSERVATION
    if name not in b.names:
        return dict(available=False, reason='No timing file in the original physical archive')
    try:
        body = b.data(name)
        data = json.loads(body)
        io.require(data['schema'] == w.OBSERVATION_SCHEMA and data['producer'] == marker and
                   data['numerical_stage'] == w.BASE_STAGE and data['coefficient_source'] == w.COEFFICIENTS,
                   'Different optional timing source')
        groups = {r['member']: r for r in stage['groups']}
        sequence = data['commits']
        cursors = {member: r['initial'] for member, r in groups.items()}
        io.require(len(sequence) <= stage['new_paired_tiles'], 'Different optional timing count')
        previous = None
        for n, event in enumerate(sequence, 1):
            member = event['member']
            row = groups[member]
            io.require(event['new_tile_ordinal'] == n and event['done'] == cursors[member]+1
                       and event['done'] <= row['done'], 'Different timed original material cursor')
            t = event['since_stage_start']
            fields = ('since_stage_start','since_search_entry','since_group_entry','original_packed_seconds',
                      'after_packed_through_original_stage_save_seconds')
            io.require(all(math.isfinite(event[k]) and event[k] >= 0 for k in fields)
                       and (previous is None or previous <= t), 'Different optional timestamps')
            cursors[member] = event['done']
            previous = t
        io.write(out/name, body)
        return dict(available=True, original_member=b.read[name], saved_copy=b.read[name],
                    observed_commits=len(sequence), all_original_commits_observed=len(sequence)==stage['new_paired_tiles'],
                    search_entry_seconds_since_stage_start=data['search_entry_seconds_since_stage_start'],
                    groups_started=data['groups_started'], cache_groups=data['cache_groups'],
                    last_group_exit=data['last_group_exit'])
    except (OSError, ValueError, TypeError, KeyError, OverflowError) as error:
        return dict(available=False, reason=str(error), error_type=type(error).__name__)


def run(a):
    prior = io.module(PREVIOUS)
    original_stage = FunctionType(prior.stage_receipt.__code__, dict(prior.stage_receipt.__globals__, PHYSICAL=PHYSICAL))
    def measured_stage(b, p, report, w, job, marker):
        result = original_stage(b, p, report, w, job, marker)
        report['paired_material_timing'] = read_observations(b, w, marker, result['actual'], a.out)
        return result
    scope = dict(prior.run.__globals__, HERE=HERE, PHYSICAL=PHYSICAL, stage_receipt=measured_stage)
    return FunctionType(prior.run.__code__, scope)(a)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        parser.add_argument('--'+name, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    run(parser.parse_args())
