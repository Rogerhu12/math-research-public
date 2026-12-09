"""Read original H020 candidates and their actual live decision gradients.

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

import contact_H020_soft_free295_resume_saved_candidates_with_live_decision_gradients_4f20805d as adapter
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

class DecisionGradientAudit:
    """Read actual candidate owners and separately recorded decision vectors."""

    def __init__(self, q, p, inner, c, previous):
        self.q, self.p, self.inner, self.c, self.previous = q, p, inner, c, previous
        self.legacy = c['legacy']
        self.creator = dict(request=q['physical_request'], run_id=q['archive']['run_id'],
            source_commit=q['archive']['source_commit'],
            run_attempt=int(q['archive']['archive_name'].split('-')[3]))
        prior = previous.get('decision_gradient_sources', {})
        self.prior = {r[0]:r for r in adapter.retained_gradient_refs(previous)}
        self.bindings, self.trial_inputs, self.used_trials = {}, {}, set()
        self.pending = {r['direction'][0]:r for r in previous['paired_search']
                        if r['namespace'] == inner.EPOCH and r['iteration'] == len(previous['accepted_updates'])}

    def binding(self, book, ref):
        import numpy as np
        key = tuple(ref)
        if key in self.bindings:
            return self.bindings[key]
        meta, arrays, hashes, actual = self.legacy.array_file(book, ref[0])
        record = meta['owner']
        i = record['iteration']
        check(ref == actual and ref[0] == adapter.BINDINGS + '/binding_%03d_%s.npz' % (i, ref[2]) and
              record['schema'] == adapter.BINDING_SCHEMA and record['policy'] == adapter.BINDING_POLICY and
              set(arrays) == {'x', 'd', 'g'} and
              arrays['x'].shape == (1935,) and arrays['d'].shape == (2,) and arrays['g'].shape == (1931,) and
              all(v.dtype.kind == 'f' and v.dtype.itemsize == 8 and np.isfinite(v).all() for v in arrays.values()),
              'Different actual live-parent binary64 arrays')
        dm, dv, dh, dr = self.legacy.array_file(book, record['candidate_direction'][0])
        candidate, live = record['candidate_owner'], record['live_owner']
        check(dr == record['candidate_direction'] and dm['owner'] == candidate and
              candidate['iteration'] == i and candidate['parent'] == [hashes['x'], hashes['d']] and
              set(live) == set(candidate) and live == dict(candidate, projected=hashes['g']) and
              live['projected'] == hashes['g'] and record['delta'] == dh['delta'] and
              dv['delta'].shape == (1931,) and np.isfinite(dv['delta']).all() and
              record['projected_hashes_equal'] is (candidate['projected'] == live['projected']) and
              record['all_other_owner_fields_exact'] is True and record['saved_candidate_arrays_unchanged'] is True and
              record['new_material_integrations'] == 0 and
              math.isfinite(record['actual_slope_Nmm']) and record['actual_slope_Nmm'] < 0 and
              math.isfinite(record['parent_energy_Nmm']),
              'Different saved candidate or live decision-parent identity')
        obs = record['parent_observation']
        check([obs['x_sha256'], obs['d_sha256']] == candidate['parent'] and
              obs['operator_identity'] == candidate['frame']['operator'] and obs['source_rule'] == 'g5t4096',
              'Different recorded live-parent source')
        if ref[0] in self.prior:
            check(ref == self.prior[ref[0]], 'Inherited live-gradient evidence changed')
        else:
            check(record['creator'] == self.creator and record['received'] == self.p['received'] and
                  record['parent_archive'] == self.previous['archive'] and
                  i == len(self.previous['accepted_updates']) and dr[0] in self.pending,
                  'Live gradient does not belong to the received active direction')
            pending = self.pending[dr[0]]
            wanted = [dict(points=t['points_member'],work=t['source']['member'],
                           done=t['source']['done'],total=t['source']['total']) for t in pending['trials']]
            check(dr == pending['direction'] and record['delta'] == pending['delta'] and
                  candidate['parent'] == pending['parent'] == self.previous['current_x_d'] and
                  record['received_trials'] == wanted and
                  record['original_choice'] == pending.get('choice', {}).get('source'),
                  'Different actual previous candidate or saved material prefix')
        for old in record['retained_complete_rejections']:
            group = old['group']
            folder = self.inner.EPOCH + '/%d/%02d/' % (i, group)
            pm, _, _, pref = self.legacy.array_file(book, folder + 'points.npz')
            key0 = pm['owner']['trial']
            check(pm['owner']['parent'] == candidate and key0['points'] == old['points'] and
                  key0['alphas'] == [old['alpha'], old['alpha']/2.],
                  'Different retained complete rejection coordinates')
            records = []
            for member in old['decisions']:
                value, actual_ref = book.doc(member[0])
                check(actual_ref == member and value['accepted'] is False,
                      'A previously complete rejection was overwritten')
                records.append(value)
            wm, wa, _, _ = self.legacy.array_file(book, folder + 'work.npz')
            valid = [bool(v) for v in wa['valid']]
            check(wm['done'] == wm['identity']['schedule_length'] == 2218 and
                  len(records) == sum(valid), 'Incomplete original rejection group')
            if old['selection_result'] is not None:
                result, actual_ref = book.doc(old['selection_result'][0])
                check(actual_ref == old['selection_result'] and result['selected_index'] is None and
                      result['valid'] == valid and
                      [item['observation'] for item in result['candidates']] == records,
                      'Different retained original selection result')
            cuts = []
            for rec in records:
                slope = rec['slope_Nmm']
                curvature = (rec['directional_derivative_Nmm'] - slope) / rec['alpha']
                if math.isfinite(curvature) and curvature > 0:
                    cuts.append(-slope/curvature)
            check(old['next_alpha'] == min([old['alpha']/4.] + cuts),
                  'Different original recorded-derivative step update')
        value = (record, arrays, dv['delta'])
        self.bindings[key] = value
        return value

    def trial(self, book, ref):
        import numpy as np
        key = tuple(ref)
        if key in self.trial_inputs:
            return self.trial_inputs[key]
        meta, arrays, hashes, actual = self.legacy.array_file(book, ref[0])
        owner = meta['owner']
        record, _, _ = self.binding(book, owner['binding'])
        i = owner['iteration']
        check(ref == actual and ref[0] == adapter.BINDINGS + '/trial_%03d_%s.npz' % (i, ref[2]) and
              owner['schema'] == adapter.BINDING_SCHEMA and owner['creator'] == record['creator'] and
              i == record['iteration'] and set(arrays) == {'g'} and
              arrays['g'].shape == (1931,) and arrays['g'].dtype.kind == 'f' and
              arrays['g'].dtype.itemsize == 8 and hashes['g'] == owner['projected'] and
              isinstance(owner['alpha'], (int, float)) and 0 < owner['alpha'] <= 1.,
              'Different actual trial projected-total array')
        if ref[0] in self.prior:
            check(ref == self.prior[ref[0]], 'An inherited trial gradient changed')
        else:
            check(owner['creator'] == self.creator, 'Different actual trial-gradient creator')
        value = (owner, arrays['g'])
        self.trial_inputs[key] = value
        return value

    def decision(self, book, row, trial, rec):
        import numpy as np
        names = ('candidate_projected_sha256','decision_parent_projected_sha256',
                 'decision_gradient_binding','decision_trial_gradient')
        if not any(name in rec for name in names):
            return None
        check(all(name in rec for name in names), 'Incomplete explicit decision-gradient source')
        record, parent, delta = self.binding(book, rec['decision_gradient_binding'])
        owner, total = self.trial(book, rec['decision_trial_gradient'])
        check(record['candidate_direction'] == row['direction'] and record['iteration'] == row['iteration'] and
              record['delta'] == row['delta'] and
              rec['candidate_projected_sha256'] == record['candidate_owner']['projected'] and
              rec['decision_parent_projected_sha256'] == record['live_owner']['projected'] and
              rec['slope_Nmm'] == record['actual_slope_Nmm'] and
              rec['armijo_work_Nmm'] == 1.e-4 * rec['alpha'] * record['actual_slope_Nmm'] and
              [rec['parent_x'], rec['parent_d']] == record['candidate_owner']['parent'] and
              owner['binding'] == rec['decision_gradient_binding'] and owner['alpha'] == rec['alpha'] and
              owner['point'] == [rec['x'], rec['d']] and
              owner['projected'] == rec['projected_sha256'] and
              any(t == rec['alpha'] and point == owner['point']
                  for t,point in zip(trial['alphas'],trial['points'],strict=True)),
              'Different recorded live-gradient Armijo decision')
        if 'selection_parent_slope_Nmm' in rec:
            check(rec['selection_parent_slope_Nmm'] == record['actual_slope_Nmm'] and
                  rec['selection_criteria']['projected_finite'] is bool(np.isfinite(total).all()),
                  'Different minimum-work decision gradient')
        self.used_trials.add(tuple(rec['decision_trial_gradient']))
        return record, parent['g'], total, delta

    def finish(self, book, out):
        import numpy as np
        decisions = {}
        for row in out['paired_search']:
            for trial in row['trials']:
                for item in trial.get('decisions', []):
                    rec = item['observation']
                    evidence = self.decision(book, row, trial, rec)
                    if evidence is not None:
                        decisions[tuple(item['member'])] = (row, trial, rec, evidence)
                result = trial.get('selection_result', {}).get('stored')
                if result is not None:
                    for candidate in result['candidates']:
                        self.decision(book, row, trial, candidate['observation'])
        for i, accepted in enumerate(out['accepted_updates']):
            record, _ = book.doc(accepted['record'][0])
            rec = record['observation']
            if 'decision_gradient_binding' not in rec:
                continue
            matches = [value for value in decisions.values()
                       if value[0]['iteration'] == i and value[2] == rec]
            check(len(matches) == 1, 'Accepted total secant has no unique actual decision')
            _, trial, _, evidence = matches[0]
            binding, parent, total, delta = evidence
            _, arrays, hashes, vref = self.legacy.array_file(book, accepted['vector'][0])
            raw = self.legacy.prior.raw
            # Elementwise differences replay the stored total secant; no material source is evaluated.
            check(vref == accepted['vector'] and record['group_key']['projected'] ==
                  binding['candidate_owner']['projected'] and
                  record['group_key']['parent'] == binding['candidate_owner']['parent'] and
                  record['group_key']['frame'] == binding['candidate_owner']['frame'] and
                  record['group_key']['direction'] == binding['delta'] and
                  raw(arrays['delta']) == raw(delta) and raw(arrays['s']) == raw(rec['alpha'] * delta) and
                  raw(arrays['y']) == raw(total - parent),
                  'Accepted total-gradient secant differs from its two actual endpoint arrays')
        binding_pattern = re.compile(re.escape(adapter.BINDINGS) + r'/binding_(\d+)_([0-9a-f]{64})\.npz')
        trial_pattern = re.compile(re.escape(adapter.BINDINGS) + r'/trial_(\d+)_([0-9a-f]{64})\.npz')
        for name in sorted(book.names):
            if binding_pattern.fullmatch(name):
                _, ref = book.read(name)
                self.binding(book, ref)
            elif trial_pattern.fullmatch(name):
                _, ref = book.read(name)
                owner, _ = self.trial(book, ref)
                found = [row for row in out['paired_search']
                         if row['namespace'] == self.inner.EPOCH and row['iteration'] == owner['iteration']]
                check(len(found) == 1 and any(owner['point'] == point and owner['alpha'] == alpha
                      for trial in found[0]['trials']
                      for alpha,point in zip(trial['alphas'],trial['points'],strict=True)),
                      'A saved trial gradient has no actual candidate coordinates')
        actual_refs = {key[0]:list(key) for key in [*self.bindings, *self.trial_inputs]}
        check(all(actual_refs.get(path) == ref for path,ref in self.prior.items()),
              'Inherited explicit gradient evidence was lost')
        bindings = []
        for key,(record,_,_) in sorted(self.bindings.items()):
            linked = [list(ref) for ref,(owner,_) in self.trial_inputs.items()
                      if owner['binding'] == list(key) and ref in self.used_trials]
            bindings.append(dict(source=list(key), iteration=record['iteration'],
                candidate_direction=record['candidate_direction'],
                candidate_projected=record['candidate_owner']['projected'],
                actual_projected=record['live_owner']['projected'],
                actual_slope_Nmm=record['actual_slope_Nmm'], trial_gradients=linked))
        out['decision_gradient_sources'] = dict(schema=adapter.BINDING_SCHEMA, bindings=bindings,
            uncommitted_trial_gradients=[list(ref) for ref in self.trial_inputs if ref not in self.used_trials],
            candidate_owners_and_material_keys_unchanged=True, original_armijo_and_selection_unchanged=True,
            accepted_total_secants_use_actual_endpoints=True, new_material_integrations=0,
            scope='Candidate projection hashes identify saved proposals. Actual signed decision arrays and runtime dots identify acceptance; no assertion of a small difference or bitwise dot replay.')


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
        self.decision_gradients = DecisionGradientAudit(q, p, inner, c, previous)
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
                if item['observation'].get('decision_gradient_binding'):
                    self.decision_gradients.decision(book, row, trial, item['observation'])
                else:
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
        self.decision_gradients.finish(book, out)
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
