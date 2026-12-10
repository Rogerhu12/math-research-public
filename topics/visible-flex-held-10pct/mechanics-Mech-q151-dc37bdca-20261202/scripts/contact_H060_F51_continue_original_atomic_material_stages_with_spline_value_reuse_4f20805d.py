"""Continue the staged F51 solver with exact repeated shoulder-spline values in paired material work."""
import argparse
from contextlib import nullcontext
import inspect
from pathlib import Path
import time
import traceback
from types import FunctionType
from unittest.mock import patch

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE = Path(__file__).resolve()
BASE_STAGE = ['scripts/contact_H060_F51_continue_from_original_atomic_material_checkpoints_4f20805d.py',
              '30d7ca7ff2f0b8b393501859c9242116c577a9453001383709b4d1ab18f998be']
COEFFICIENTS = ['scripts/reuse_original_H040_shoulder_spline_coefficients_in_the_existing_scalar_traversal_4f20805d.py',
                '07d0593563780e9ccbc213a4eb0d1e5e71724adf78c124a2c12c891fa20a7e64']
base = io.module(BASE_STAGE)
DELEGATE = base.DELEGATE
NUMERICAL_PLAN = base.NUMERICAL_PLAN
POLICY = base.POLICY
ORIGIN = base.ORIGIN
RECEIPT = base.RECEIPT
OBSERVATION = 'H060_F51_original_paired_material_timing.json'
OBSERVATION_SCHEMA = 'q151-H060-original-paired-material-timing-v1'
original_restore = io.restore
mark = base.mark


def contract(plan):
    return FunctionType(base.contract.__code__, dict(base.contract.__globals__, HERE=HERE))(plan)


def restore_inputs(p, a, transport):
    # The delegated run installs its real ORIGIN and producer into this function's globals.
    prev = p['continued']
    io.require(prev is not None, 'Missing verified preceding F51 material stage')
    previous = io.doc(prev['plan'])
    if previous['entry'] == BASE_STAGE:
        compare = dict(p, entry=BASE_STAGE)
    else:
        io.require(previous['entry'] == p['entry'], 'Unrecognized original F51 continuation')
        compare = p
    scope = dict(original_restore.__globals__, ORIGIN=ORIGIN, producer=producer)
    return FunctionType(original_restore.__code__, scope)(compare, a, transport)


def optional(action, *args):
    try:
        return action(*args)
    except Exception as err:
        print('F51 optional stage observation unavailable: '+type(err).__name__, flush=True)


class ObservedStage(base.Stage):
    def __init__(self, out, who):
        super().__init__(out, who)
        self.search_start = None
        self.group_start = None
        self.last_commit = None
        self.current_cache = None
        self.observation = dict(schema=OBSERVATION_SCHEMA, producer=who, numerical_stage=BASE_STAGE,
            coefficient_source=COEFFICIENTS, search_entry_seconds_since_stage_start=None,
            groups_started=0, cache_groups=0, last_inactive_reason=None, commits=[],
            last_group_exit=None, clock='time.monotonic', elapsed_unit='seconds')

    def observe(self):
        try:
            io.save(self.out/OBSERVATION, self.observation)
        except (OSError, ValueError, TypeError) as err:
            print('F51 timing output unavailable: '+type(err).__name__, flush=True)

    def enter_search(self):
        self.search_start = time.monotonic()
        self.observation['search_entry_seconds_since_stage_start'] = self.search_start-self.start
        self.observe()

    def packed_writer(self, packed, folder, anchor):
        name = (folder/'work.npz').relative_to(self.out).as_posix()
        atomic = {}
        def original_packed(*args, **kwargs):
            started = time.monotonic()
            result = packed(*args, **kwargs)
            atomic['end'] = time.monotonic()
            atomic['seconds'] = atomic['end']-started
            return result
        original_write = super().packed_writer(original_packed, folder, anchor)

        def observed_write(path, identity, arrays, *, done):
            before = self.data['new_paired_tiles']
            atomic.clear()
            try:
                return original_write(path, identity, arrays, done=done)
            finally:
                if self.data['new_paired_tiles'] == before+1 and 'end' in atomic:
                    optional(self.observe_commit, name, done, before+1, atomic)
        return observed_write

    def observe_commit(self, name, done, ordinal, atomic):
        end = atomic['end']
        cache = self.current_cache
        row = dict(member=name, done=done, new_tile_ordinal=ordinal,
            since_stage_start=end-self.start, since_search_entry=end-self.search_start,
            since_group_entry=end-self.group_start,
            since_previous_commit=None if self.last_commit is None else end-self.last_commit,
            original_packed_seconds=atomic['seconds'],
            after_packed_through_original_stage_save_seconds=time.monotonic()-end,
            group_rep_hits=None if cache is None else cache.hits,
            group_rep_misses=None if cache is None else cache.misses)
        self.last_commit = end
        self.observation['commits'].append(row)
        self.observe()

    def leave_group(self, cache):
        ended = time.monotonic()
        self.observation['last_group_exit'] = dict(group_ordinal=self.observation['groups_started'],
            seconds_since_search_entry=ended-self.search_start,
            group_elapsed_seconds=ended-self.group_start,
            cache=None if cache is None else cache.stats())
        self.observe()


def paired_with_observation(paired, stage):
    # Construct the signed staged paired function before installing the outer call.
    original_group = base.paired_with_stage(paired, stage)
    coefficients = io.module(COEFFICIENTS)

    def measured(high, *args, **kwargs):
        stage.group_start = time.monotonic()
        stage.observation['groups_started'] += 1
        try:
            found, reason = coefficients.coefficient_cache(high.stream)
        except (OSError, TypeError, ValueError, AttributeError) as err:
            found, reason = None, type(err).__name__
        context = nullcontext()
        if found is None:
            stage.observation['last_inactive_reason'] = reason
        else:
            geometry, cache = found
            context = patch.object(geometry, 'rep', cache)
            stage.current_cache = cache
            stage.observation['cache_groups'] += 1
        try:
            with context:
                return original_group(high, *args, **kwargs)
        finally:
            cache = stage.current_cache
            stage.current_cache = None
            optional(stage.leave_group, cache)
    return measured


def run(a):
    source = inspect.getsource(base.run)
    start = '        paired = io.module(PAIRED)'
    io.require(source.count(start) == 1, 'Different original F51 controlled search entry')
    scope = dict(base.run.__globals__, HERE=HERE, contract=contract,
                 Stage=ObservedStage, paired_with_stage=paired_with_observation, optional=optional)
    compiled = source.replace(start, '        optional(stage.enter_search)\n'+start)
    exec(compile(compiled, str(HERE)+'::original_staged_run', 'exec'), scope)
    with patch.object(io, 'restore', restore_inputs):
        return scope['run'](a)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+key, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--minutes', type=float, required=True)
    args = parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as error:
        io.save(args.out/'H060_mobile_F51_stop.json', dict(type=type(error).__name__,error=str(error),
                trace=traceback.format_exc()[-4500:]))
        raise
