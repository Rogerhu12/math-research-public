"""Run the original F51 material search with a 60-minute soft limit and 128 new committed tiles."""
import argparse
from pathlib import Path
import traceback
from types import FunctionType
from unittest.mock import patch

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE = Path(__file__).resolve()
REUSE = ['scripts/contact_H060_F51_continue_original_atomic_material_stages_with_spline_value_reuse_4f20805d.py',
         '6bede5aad64f8b1ce9ca083dc5ba2e60cfa78e1ffd321f9748384ef9848c6766']
PRECEDING_PLAN = ['parameters/contact_H060_F51_continue_the_605_origin_and_saved_paired_tiles_with_spline_value_reuse_4f20805d.json',
                  'a4a1dd9e39e0da5e12f7e84bfed3bbbf5b8ee0f2724d68217aaa66e1ab5ad0bb']
PRECEDING_JOB = ['parameters/contact_H060_F51_continue_the_605_origin_and_saved_paired_tiles_with_spline_value_reuse_4f20805d_job.json',
                 'f0fb02aed88dfe6d8b4d8ff8a534faec66f50f75e3ae91c4dc6c7cbc4ecb2c7c']
PRECEDING_READER = ['scripts/read_H060_F51_original_atomic_material_stages_with_spline_value_reuse_4f20805d.py',
                    'f51bebf9d1d70cb5ef650aba9eb483253a3c547a21115ee1c58b8b0a0f1e74cf']
PRECEDING_ARCHIVE = dict(run_id=48481085822, job_id=148928650081,
    source_commit='73f76f525c20b59afef76df3ecede2b950264beb', archive_id=16371828235,
    archive_name='q151-extension-48481085822-1-H060-free80-F51-continue-the-saved-paired-cursor-with-spline-value-reuse',
    archive_bytes=465270666, archive_sha256='7b10130a7854c06693937b1adb2a9838689a7637cffb895a28a9350dbbeb48b6')

original = io.module(REUSE)
BASE_STAGE = original.BASE_STAGE
DELEGATE = original.DELEGATE
NUMERICAL_PLAN = original.NUMERICAL_PLAN
ORIGIN = original.ORIGIN
RECEIPT = original.RECEIPT
OBSERVATION = original.OBSERVATION
OBSERVATION_SCHEMA = original.OBSERVATION_SCHEMA
COEFFICIENTS = original.COEFFICIENTS
PRECEDING_POLICY = dict(original.POLICY)
POLICY = dict(PRECEDING_POLICY, soft_minutes_after_input_delivery=60)
mark = original.mark


def contract(p):
    # Used by both the delegated calculation and the independently invoked reader.
    fn = original.base.contract
    scope = dict(fn.__globals__, HERE=HERE, POLICY=POLICY)
    return FunctionType(fn.__code__, scope)(p)


def restore_inputs(p, a, transport):
    old = p['continued']
    io.require(old is not None, 'Missing verified preceding F51 paired work')
    previous = io.doc(old['plan'])
    if previous['entry'] == REUSE:
        io.require(old['plan'] == PRECEDING_PLAN and old['job'] == PRECEDING_JOB
                   and old['archive'] == PRECEDING_ARCHIVE and previous['resource_stage'] == PRECEDING_POLICY,
                   'Different preceding twenty-minute execution')
        result = io.doc(old['readback'])
        registered_reader = io.doc(result['reader'])
        receipt = result['resource_stage']['actual']
        io.require(registered_reader['entry'] == PRECEDING_READER
                   and registered_reader['physical_entry'] == REUSE
                   and registered_reader['expected_execution'] == [PRECEDING_ARCHIVE[k] for k in
                                                                  ('run_id','job_id','source_commit')]
                   and registered_reader['archive'] == PRECEDING_ARCHIVE and
                   receipt['policy'] == PRECEDING_POLICY and receipt['producer']['plan'] == PRECEDING_PLAN
                   and receipt['producer']['job'] == PRECEDING_JOB and receipt['stage_complete'],
                   'Different verified previous F51 stage readback')
        compare = dict(p, entry=REUSE, resource_stage=PRECEDING_POLICY)
    else:
        io.require(previous['entry'] == p['entry'] and previous['resource_stage'] == POLICY,
                   'Different sixty-minute F51 stage predecessor')
        compare = p
    # The original numerical entry injects its actual producer and ORIGIN when it calls this function.
    fn = original.original_restore
    scope = dict(fn.__globals__, ORIGIN=ORIGIN, producer=producer)
    return FunctionType(fn.__code__, scope)(compare, a, transport)


def run(a):
    # base.Stage.__init__, packed_writer's limit check and its resource receipt share this one policy.
    with (patch.object(original, 'HERE', HERE),
          patch.object(original, 'contract', contract),
          patch.object(original, 'restore_inputs', restore_inputs),
          patch.object(original.base, 'POLICY', POLICY)):
        return original.run(a)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'cache', 'grid-dir', 'out'):
        parser.add_argument('--'+name, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--minutes', type=float, required=True)
    args = parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as error:
        io.save(args.out/'H060_mobile_F51_stop.json', dict(type=type(error).__name__, error=str(error),
                trace=traceback.format_exc()[-4500:]))
        raise
