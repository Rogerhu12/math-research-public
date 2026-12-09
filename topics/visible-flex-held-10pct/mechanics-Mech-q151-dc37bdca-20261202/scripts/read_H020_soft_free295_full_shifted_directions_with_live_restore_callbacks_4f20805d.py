"""Read old and new H020 directions under the original material acceptance.

Only the explicit new choice branch checks the full-shifted proposal inputs.
All original accepted-prefix, paired-work, two-finger, current-field and source
checks remain in the signed 501 reader. No matrix or material source is rebuilt.
"""
import argparse
from contextlib import ExitStack
from hashlib import sha256
import inspect
import json
import math
from pathlib import Path
import re
from types import FunctionType
from unittest.mock import patch

import contact_H020_soft_free295_full_shifted_directions_with_live_restore_callbacks_4f20805d as adapter
import read_H020_soft_free295_minimum_work_groups_with_exact_six_step_history_4f20805d as previous_reader

BASE, HERE = adapter.BASE, Path(__file__).resolve()
SCHEMA = 'q151-H020-full-shifted-direction-readback-v1'
OUT = adapter.ACTUAL
PROOF = 'H020_full_shifted_direction_readback.json'
PREVIOUS = ['scripts/read_H020_soft_free295_minimum_work_groups_with_exact_six_step_history_4f20805d.py',
            'a9b5da561f2cf395dacaa2cf5856de401ca8c6fef35d93440bb863f6597dd9cf']
CORE = ['scripts/read_H020_soft_free295_scaled_gradient_epoch_field_and_paired_work_4f20805d.py',
        '78324ab110ffbbb1fd6268295456279ed6f19c22f1fa627a0e08efdd57d7fe27']
check, signed, save = adapter.check, adapter.signed, adapter.save


class DirectionAudit:
    def __init__(self, q, p, inner, core, c, previous):
        self.q, self.p, self.inner, self.c = q, p, inner, c
        self.identity, self.inherited = adapter.direction_context(p, inner, core, c, previous)
        self.legacy = c['legacy']
        prior = previous.get('direction_proposals', {})
        self.prior = {r['inputs'][0]:r['inputs'] for r in prior.get('models', []) + prior.get('uncommitted_models', [])}
        self.prior_committed = {r['inputs'][0] for r in prior.get('models', [])}
        self.prior_uncommitted = {r['inputs'][0] for r in prior.get('uncommitted_models', [])}
        self.models, self.inputs = [], {}
        self.creator = dict(request=q['physical_request'], run_id=q['archive']['run_id'],
            source_commit=q['archive']['source_commit'],
            run_attempt=int(q['archive']['archive_name'].split('-')[3]))

    def payload(self, book, ref, iteration):
        import numpy as np
        path = adapter.MODELS + '/%03d_%s.npz' % (iteration, ref[2])
        check(ref[0] == path and len(ref) == 3, 'Different registered full-direction input path')
        meta, arrays, hashes, actual = self.legacy.array_file(book, path)
        check(actual == ref and set(arrays) == {'g', 'delta'} and
              all(v.shape == (1931,) and v.dtype.kind == 'f' and v.dtype.itemsize == 8 and
                  np.isfinite(v).all() for v in arrays.values()),
              'Different full-direction binary64 input arrays')
        owner = meta['owner']
        check(owner['policy'] == self.identity and owner['iteration'] == iteration,
              'Different original full-direction policy or iteration')
        if path in self.prior:
            check(self.prior[path] == ref, 'An inherited full-direction input changed')
        else:
            check(owner['creator'] == self.creator, 'Different real creator of the new proposal')
        return owner, arrays, hashes

    def choice(self, book, row, choice, c, accepted):
        import numpy as np
        if row['direction'][0] in self.inherited:
            check(row['direction'] == self.inherited[row['direction'][0]] and
                  choice.get('mode') == 'scaled_gradient' and choice.get('epoch') == self.inner.EPOCH and
                  choice.get('producer') == ['scripts/' + self.inner.HERE.name,
                                           self.inner.digest(self.inner.HERE.read_bytes())] and
                  choice.get('source') == c['plan']['received'],
                  'Different inherited original direction or selection provenance')
            return
        i = row['iteration']
        check(i >= self.identity['accepted_at_boundary'] and
              choice.get('mode') in (adapter.MODE, adapter.FALLBACK) and
              choice['epoch'] == self.inner.EPOCH and choice['producer'] == self.p['entry'] and
              choice['source'] == self.p['direction_origin'] and choice['policy'] == self.identity and
              choice['radius'] == 2. and choice['original_direction'] == adapter.DIRECTION and
              choice['fallback_implementation'] == adapter.DIAGONAL and
              choice['new_material_integrations'] == 0 and choice['immutable_inputs'] is True and
              choice['model_kind'] == 'reference-shell/contact/total-secant direction approximation',
              'Different explicit full-direction choice')
        owner, arrays, hashes = self.payload(book, choice['inputs'], i)
        dm, dv, dh, dr = self.legacy.array_file(book, row['direction'][0])
        parent = dm['owner']
        check(dr == row['direction'] and owner['parent'] == row['parent'] == parent['parent'] and
              owner['frame'] == parent['frame'] and
              owner['projected'] == hashes['g'] == choice['projected_sha256'] == parent['projected'] and
              hashes['delta'] == choice['delta'] == row['delta'] == dh['delta'] and
              owner['matrix_sha256'] == choice['matrix_sha256'] and
              len(choice['matrix_sha256']) == 64 and
              math.isfinite(choice['actual_slope_Nmm']) and choice['actual_slope_Nmm'] < 0 and
              math.isfinite(choice['actual_direction_norm']) and choice['actual_direction_norm'] > 0 and
              math.isfinite(choice['direction_seconds']) and choice['direction_seconds'] >= 0,
              'Different actual signed gradient, direction or model record')
        if choice['mode'] == adapter.MODE:
            check(choice['numerical_fallback'] is None and isinstance(choice['shift'], (int, float)) and
                  math.isfinite(choice['shift']) and choice['shift'] >= 0,
                  'Missing original successful shifted-solve record')
        else:
            failure = choice['numerical_fallback']
            check(choice['shift'] is None and isinstance(failure, dict) and
                  failure['type'] in ('ValueError', 'LinAlgError', 'FloatingPointError') and
                  isinstance(failure['error'], str), 'Missing genuine original diagonal-fallback reason')
        pairs = owner['accepted_pairs']
        check([pair['i'] for pair in pairs] == list(range(max(0, i-4), i)) and
              choice['original_last_four_total_pairs'] == len(pairs), 'Different original recent secant sequence')
        for pair in pairs:
            old = accepted[pair['i']]
            record, rref = book.doc(old['record'][0])
            pm, values, ph, pref = self.legacy.array_file(book, old['vector'][0])
            check(rref == old['record'] and pref == old['vector'] == pair['member'] and
                  pm['identity'] == pair['identity'] == record['step_key'] and
                  record['source'] == 'g5t4096' and record['operator'] == owner['frame']['operator'] and
                  record['group_key']['frame'] == owner['frame'] and
                  values['s'].shape == values['y'].shape == (1931,) and
                  np.isfinite(values['s']).all() and np.isfinite(values['y']).all() and
                  ph['s'] == pair['s'] and ph['y'] == pair['total_y'],
                  'Different original measured total-gradient pair')
        for trial in row['trials']:
            for item in trial.get('decisions', []):
                check(item['observation']['slope_Nmm'] == choice['actual_slope_Nmm'],
                      'Different slope recorded by the actual original paired search')
        self.inputs[choice['inputs'][0]] = choice['inputs']
        self.models.append(dict(iteration=i, inputs=choice['inputs'], route=choice['mode'],
            matrix_sha256=choice['matrix_sha256'], projected=hashes['g'], delta=hashes['delta'],
            shift=choice['shift'], actual_slope_Nmm=choice['actual_slope_Nmm'],
            original_last_four_total_pairs=len(pairs)))

    def finish(self, book, out):
        pending = []
        pattern = re.compile(re.escape(adapter.MODELS) + r'/(\d+)_([0-9a-f]{64})\.npz')
        for name in sorted(book.names):
            match = pattern.fullmatch(name)
            if not match or name in self.inputs:
                continue
            i = int(match[1])
            direction = self.inner.EPOCH + '/%d/direction.npz' % i
            check(name not in self.prior_committed and
                  (direction not in book.names or name in self.prior_uncommitted),
                  'A committed input was downgraded or an unknown model bypassed its direction')
            body, ref = book.read(name)
            self.payload(book, ref, i)
            pending.append(dict(iteration=i, inputs=ref, status='uncommitted; no acceptance inferred',
                                superseded_by_a_separate_saved_direction=direction in book.names))
            self.inputs[name] = ref
        check(all(self.inputs.get(name) == ref for name, ref in self.prior.items()),
              'An inherited proposal input is missing from the actual archive')
        out['direction_proposals'] = dict(identity=self.identity, models=self.models,
            uncommitted_models=pending, original_saved_directions_unchanged=True,
            matrix_reassembled=False, matrix_or_inverse_saved=False,
            runtime_route_and_arrays_verified=True, new_material_integrations=0,
            scope='Signed runtime inputs and original implementation call record; no claim of rebuilding the nonlinear material Hessian or bitwise resolving the system.')


def install_readback(core, audit):
    original = core.epoch_functions
    source = inspect.getsource(original)
    anchor = (
        "            check(choice.get('mode') == 'scaled_gradient' and choice.get('epoch') == epoch.EPOCH and\n"
        "                  choice.get('producer') == ['scripts/' + epoch.HERE.name, digest(epoch.HERE.read_bytes())] and\n"
        "                  choice.get('source') == c['plan']['received'], 'Different epoch direction-selection provenance')"
    )
    check(source.count(anchor) == 1, 'Changed original choice-provenance branch')
    source = source.replace(anchor, '            direction_audit.choice(book, row, choice, c, rows)')
    scope = dict(original.__globals__, direction_audit=audit)
    exec(compile(source, str(HERE) + '::explicit_direction_sources', 'exec'), scope)
    return patch.object(core, 'epoch_functions', scope['epoch_functions'])


def run(a):
    check(Path(previous_reader.__file__).resolve() == adapter.local(PREVIOUS),
          'Different published 501 numerical reader')
    holder = {}
    scope = dict(previous_reader.__dict__, adapter=adapter, HERE=HERE, SCHEMA=SCHEMA, PROOF=PROOF)
    original_bound = FunctionType(previous_reader.bound.__code__, scope,
                                 previous_reader.bound.__name__)
    with ExitStack() as stack:
        def bound(ref):
            result = original_bound(ref)
            q, p, inner, core, c, value, previous, transport = result
            check(p['inner_reader'] == CORE and Path(core.__file__).resolve() == adapter.local(CORE),
                  'Different original material-reader implementation')
            audit = DirectionAudit(q, p, inner, core, c, previous)
            holder['audit'] = audit
            stack.enter_context(install_readback(core, audit))
            return result
        def finish(book, out):
            holder['audit'].finish(book, out)
        body = inspect.getsource(previous_reader.run)
        anchor = '            selector.audit(book, out, identity, inherited_groups, c[\'legacy\'])'
        check(body.count(anchor) == 1, 'Changed original completed group-selection audit')
        body = body.replace(anchor, anchor + '\n            direction_finish(book, out)')
        scope.update(bound=bound, direction_finish=finish)
        exec(compile(body, str(HERE) + '::original_material_and_new_direction_readback', 'exec'), scope)
        scope['run'](a)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'grid-dir', 'out'):
        parser.add_argument('--' + key, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    run(parser.parse_args())
