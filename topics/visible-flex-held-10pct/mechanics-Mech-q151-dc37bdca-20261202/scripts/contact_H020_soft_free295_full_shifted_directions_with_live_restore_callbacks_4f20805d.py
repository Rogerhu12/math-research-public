"""Use the original full shifted H020 direction only after saved directions.

The 501 restoration, two moving fingers, current paired tiles, true-work
acceptance and minimum-work group selector are unchanged. The matrix is the
original reference-shell/contact/secant approximation, not a measured current
full nonlinear material Hessian. No inverse or extra material source is built.
"""
import argparse
from contextlib import contextmanager
from copy import copy
from hashlib import sha256
from io import BytesIO
import inspect
import json
import math
import os
from pathlib import Path
import time
import traceback
from types import FunctionType
from unittest.mock import patch

import contact_H020_soft_free295_minimum_work_groups_with_exact_six_step_history_4f20805d as legacy

BASE, HERE = legacy.BASE, Path(__file__).resolve()
SCHEMA = 'q151-H020-new-full-shifted-total-directions-v1'
ORIGIN = 'H020_full_shifted_direction_epoch_origin.json'
RESTORED = 'H020_full_shifted_direction_epoch_restored.json'
STOP = 'H020_full_shifted_direction_epoch_stop.json'
ACTUAL = legacy.ACTUAL
MODE = 'full_shifted_total_model'
FALLBACK = 'original_complete_diagonal_fallback'
MODELS = 'peak_field/full_shifted_total_direction_models'
BASE_WORKER = ['scripts/contact_H020_soft_free295_minimum_work_groups_with_exact_six_step_history_4f20805d.py',
               'c506a022ea12b9bb3cd6198a846ee593338a6f743684fe9e363282cd67dee57f']
DIRECTION = ['scripts/contact_phase_fine_trust_4f20805d.py',
             '2bc104bf1ad538264fac8eb68cf0803c2d363c541fc61e753a72257dca464a6a']
SHORT = ['scripts/contact_H020_soft_free295_shorter_steps_from_both_measured_4096_trials_4f20805d.py',
         '849ec61786478ee8affb9a80a836eed0868b27481a6db38d84769cc2989a8d38']
CONTACT = ['scripts/contact_loaded_tangent_4f20805d.py',
           '5921a92e176f60077a028f27bb7ca49cb5f517e79bf9498430a287fa1f084f8f']
PAIRED = ['scripts/contact_H020_soft_free295_paired_material_work_and_measured_projected_residual_directions_4f20805d.py',
          '3867619f6faa00c34432fa9c00d5593217248a6e8088d895fd00849830c1d6d6']
DIAGONAL = ['scripts/contact_continue_measured_295_and_return310_material_searches_in_their_held_spaces_4f20805d.py',
            'ab27f4b180111cee50eedac8d433f72e7fbb514bcb7505b89fbeb3fd784884f4']
PARENT_READERS = legacy.PARENT_READERS + (
    'read_H020_soft_free295_full_shifted_directions_and_original_paired_work_4f20805d',
    'read_H020_soft_free295_full_shifted_directions_with_live_restore_callbacks_4f20805d',)
POLICY = dict(schema=SCHEMA, allowed_dimension=1931, shell_directions=1929,
              independent_finger_coordinates=2, source_rule='g5t4096', radius=2.,
              history_window=4, original_curvature_relative=1.e-12,
              proposal=MODE, fallback=FALLBACK,
              matrix='original loaded contact and springs plus natural H0 and original last-four total-gradient secant updates',
              pending_direction='read original signed bytes without regenerating',
              acceptance='unchanged original paired work, pose, Armijo and projected equilibrium')
check, digest, encoded, save = legacy.check, legacy.digest, legacy.encoded, legacy.save
local, signed, module = legacy.local, legacy.signed, legacy.module
expand_received = legacy.expand_received
history_context, expected_history_calls = legacy.history_context, legacy.expected_history_calls
received_history_calls, ancestor_access = legacy.received_history_calls, legacy.ancestor_access
cycle_contract, original_cycle_access = legacy.cycle_contract, legacy.original_cycle_access
validate_cycle_receipt = legacy.validate_cycle_receipt
CYCLE_RECEIPT, HISTORY_READER = legacy.CYCLE_RECEIPT, legacy.HISTORY_READER


def reference(path, root):
    data = path.read_bytes()
    return [path.relative_to(root).as_posix(), len(data), sha256(data).hexdigest()]


def selection_context(p, inner, core, c, previous):
    # These are the original already-saved group policies. Their implementation
    # owner stays 501; the actual outer execution is separately signed in ORIGIN.
    check(p['selector_producer'] == BASE_WORKER, 'Different original group-selector owner')
    return legacy.selection_context(dict(p, entry=BASE_WORKER), inner, core, c, previous)


def direction_context(p, inner, core, c, previous):
    check(p['base_worker'] == BASE_WORKER and p['full_direction'] == DIRECTION and
          p['direction_policy'] == POLICY and p.get('direction_origin'),
          'Missing actual full-direction boundary or changed direction implementation')
    for item in (BASE_WORKER, DIRECTION, SHORT, CONTACT, PAIRED, DIAGONAL):
        local(item)
    check(Path(legacy.__file__).resolve() == local(BASE_WORKER), 'Different loaded 501 adapter')
    initial = expand_received(p['direction_origin'], signed(p['direction_origin']), core)
    check(initial['archive_read_complete'] is True and
          initial['epoch_source']['stored'] == inner.expected_marker(c) and
          len(initial['accepted_updates']) >= 8 and
          previous['accepted_updates'][:len(initial['accepted_updates'])] == initial['accepted_updates'] and
          not initial.get('direction_proposals') and
          initial.get('group_selector', {}).get('identity', {}).get('producer') == BASE_WORKER,
          'Different measured full-direction boundary or accepted prefix')
    inherited = [row['direction'] for row in initial['paired_search'] if row['namespace'] == inner.EPOCH]
    identity = dict(schema=SCHEMA, producer=p['entry'], full_direction=DIRECTION, fallback=DIAGONAL,
                    matrix_sources=[SHORT, CONTACT, PAIRED], policy=POLICY, namespace=inner.EPOCH,
                    initial_receipt=p['direction_origin'], accepted_at_boundary=len(initial['accepted_updates']),
                    inherited_directions_sha256=sha256(encoded(inherited)).hexdigest())
    if p['received'] != p['direction_origin']:
        check(previous.get('direction_proposals', {}).get('identity') == identity,
              'Different continued full-direction proposal epoch')
    return identity, {r[0]:r for r in inherited}


def context(ref):
    result = _context(ref)
    p, inner, core, c, value, previous = result
    direction_context(p, inner, core, c, previous)
    return result


def members(previous):
    refs = legacy.members(previous)
    extra = previous.get('direction_proposals', {})
    for row in extra.get('models', []) + extra.get('uncommitted_models', []):
        refs.append(row['inputs'])
    unique = {}
    for item in refs:
        check(len(item) == 3 and isinstance(item[1], int) and 0 < item[1] and
              (item[0] not in unique or unique[item[0]] == item), 'Conflicting retained direction input')
        unique[item[0]] = item
    return list(unique.values())


def origin(ref, p, c, previous, run_id, source, attempt):
    result = _origin(ref, p, c, previous, run_id, source, attempt)
    inner, core = module(p['inner_worker']), module(p['inner_reader'])
    result.update(base_worker=BASE_WORKER, direction_proposals=direction_context(p, inner, core, c, previous)[0],
                  selector_producer=BASE_WORKER,
                  scope='Real outer producer; original selector policies and inner physical source keep their original identities.')
    return result


class Proposal:
    def __init__(self, a, ref, p, inner, c, previous, identity):
        self.a, self.ref, self.p, self.inner = a, ref, p, inner
        self.identity = identity
        self.creator = dict(request=ref, run_id=int(os.environ['GITHUB_RUN_ID']),
            source_commit=os.environ['GITHUB_SHA'], run_attempt=int(os.environ.get('GITHUB_RUN_ATTEMPT', '1')))

    def __call__(self, g, moves, work, unpack, extra, multipliers, matrix):
        import numpy as np
        native = module(PAIRED)
        actual_direction = module(DIRECTION).direction
        check(g.shape == (1931,) and matrix.shape == (1931, 1931) and moves and
              np.isfinite(g).all() and np.isfinite(matrix).all(), 'Different actual H020 direction coordinates')
        i = len(moves)
        root = self.a.out / self.inner.EPOCH / str(i)
        check(not (root / 'direction.npz').exists(), 'Attempt to replace a saved original direction')
        last = moves[-1]
        frame = last['group_key']['frame']
        check(last['endpoint'] == last['step_key']['endpoint'] and frame['source'] == 'g5t4096',
              'Different accepted total-gradient coordinate frame')
        pairs = []
        for j in range(max(0, i-4), i):
            row = moves[j]
            path = work / row['step_file']
            arrays, meta = unpack(path, row['step_key'])
            check(row['source'] == 'g5t4096' and row['operator'] == frame['operator'] and
                  row['group_key']['frame'] == frame and
                  arrays['s'].shape == arrays['y'].shape == (1931,) and
                  np.isfinite(arrays['s']).all() and np.isfinite(arrays['y']).all(),
                  'Different original accepted total-gradient secant')
            pairs.append(dict(i=j, member=reference(path, self.a.out), identity=row['step_key'],
                              s=native.raw(arrays['s']), total_y=native.raw(arrays['y'])))
        model = native.raw(matrix)
        error = None
        started = time.monotonic()
        try:
            delta, shift = actual_direction(matrix, g, 2.)
            slope = float(g @ delta)
            check(delta.shape == g.shape and np.isfinite(delta).all() and
                  math.isfinite(float(shift)) and float(shift) >= 0 and
                  math.isfinite(slope) and slope < 0, 'Original full solver returned no finite descent')
            route = MODE
            shift = float(shift)
        except (ValueError, np.linalg.LinAlgError, FloatingPointError) as exc:
            error = dict(type=type(exc).__name__, error=str(exc))
            delta = native.previous.diagonal(matrix, g, 2.)
            slope = float(g @ delta)
            check(delta.shape == g.shape and np.isfinite(delta).all() and
                  math.isfinite(slope) and slope < 0, 'Original complete diagonal fallback has no finite descent')
            route, shift = FALLBACK, None
        elapsed = time.monotonic() - started
        check(native.raw(matrix) == model, 'Direction proposal changed the original model matrix')
        owner = dict(policy=self.identity, iteration=i, parent=last['endpoint'], frame=frame,
                     projected=native.raw(g), matrix_sha256=model, accepted_pairs=pairs,
                     creator=self.creator)
        payload = dict(g=native.raw(g), delta=native.raw(delta))
        # Each proposal is immutable, including one written before a timeout
        # prevented its direction from being committed. A later proposal uses
        # its own content-addressed file and preserves the old orphan bytes.
        buffer = BytesIO()
        np.savez_compressed(buffer, metadata=np.array(json.dumps(dict(owner=owner, payload=payload))),
                            g=g, delta=delta)
        content = buffer.getvalue()
        path = self.a.out / MODELS / ('%03d_%s.npz' % (i, sha256(content).hexdigest()))
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            check(path.read_bytes() == content, 'Changed immutable proposal input')
        else:
            tmp = path.with_suffix('.tmp')
            tmp.write_bytes(content)
            tmp.replace(path)
        choice = dict(mode=route, epoch=self.inner.EPOCH, producer=self.p['entry'],
                      source=self.p['direction_origin'], policy=self.identity, inputs=reference(path, self.a.out),
                      matrix_sha256=model, projected_sha256=payload['g'], delta=payload['delta'],
                      radius=2., shift=shift, actual_slope_Nmm=slope,
                      actual_direction_norm=float(np.linalg.norm(delta)), original_direction=DIRECTION,
                      fallback_implementation=DIAGONAL, numerical_fallback=error,
                      original_last_four_total_pairs=len(pairs), direction_seconds=elapsed,
                      immutable_inputs=True, new_material_integrations=0,
                      model_kind='reference-shell/contact/total-secant direction approximation')
        return delta, choice


@contextmanager
def installed_direction(inner, proposal):
    original = inner.run
    body = inspect.getsource(original)
    anchor = (
        "        delta = inner.previous.diagonal(matrix, g, 2.)\n"
        "        return delta, dict(mode='scaled_gradient', epoch=EPOCH,\n"
        "                           producer=marker['producer_worker'], source=c['plan']['received'],\n"
        "                           matrix_sha256=inner.raw(matrix), projected_sha256=inner.raw(g),\n"
        "                           accepted_secants=min(4, len(moves)), radius=2.,\n"
        "                           selection='optimizer heuristic; acceptance requires original measured paired work')"
    )
    check(body.count(anchor) == 1, 'Changed original new-direction callback')
    body = body.replace(anchor, '        return full_proposal(g, moves, work, unpack, extra, multipliers, matrix)')
    scope = dict(original.__globals__, full_proposal=proposal)
    exec(compile(body, str(HERE) + '::new_direction_only', 'exec'), scope)
    translated = scope['run']

    def live_run(*args, **kwargs):
        # The verified parent and historical-member callbacks are installed by
        # the unchanged 501 run after this context is entered.
        active = dict(original.__globals__, full_proposal=proposal)
        call = FunctionType(translated.__code__, active, original.__name__,
                            original.__defaults__, original.__closure__)
        call.__kwdefaults__ = original.__kwdefaults__
        return call(*args, **kwargs)

    with patch.object(inner, 'run', live_run):
        yield


def run(a):
    ref = [str(a.plan.resolve().relative_to(BASE)), a.plan_sha256]
    p, inner, core, c, value, previous = context(ref)
    identity, _ = direction_context(p, inner, core, c, previous)
    proposal = Proposal(a, ref, p, inner, c, previous, identity)
    with installed_direction(inner, proposal):
        return _run(a)


# Only the five published 501 functions that resolve outer identity or these
# explicit callbacks use a shared copied namespace. Their bytecode is unchanged.
# Context-managed historical/cycle access remains the published implementation.
_scope = dict(legacy.__dict__, HERE=HERE, SCHEMA=SCHEMA, ORIGIN=ORIGIN,
              RESTORED=RESTORED, STOP=STOP, PARENT_READERS=PARENT_READERS,
              selection_context=selection_context, context=context, origin=origin, members=members)
def _clone(name):
    fn = getattr(legacy, name)
    return FunctionType(fn.__code__, _scope, fn.__name__, fn.__defaults__, fn.__closure__)
_context = _clone('context')
job = _clone('job')
_scope['job'] = job
_origin = _clone('origin')
restored_proof = _clone('restored_proof')
_scope['restored_proof'] = restored_proof
_run = _clone('run')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'cache', 'grid-dir', 'out'):
        parser.add_argument('--' + key, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--minutes', type=float, default=270.)
    parser.add_argument('--tile-rings', type=int, default=4)
    parser.add_argument('--kernel-cache-mib', type=float, default=0.)
    args = parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        save(args.out / STOP, dict(type=type(exc).__name__, error=str(exc), trace=traceback.format_exc()))
        raise
