"""Create new H020 directions from verified accepted and rejected total-force secants.

An existing direction and its material search resume under their signed owners.
For each new direction the original contact, springs and natural reference form
the initial matrix. Measured total-force differences supply at most eight updates.
"""
import H020_measured_total_secants_from_accepted_and_rejected_rays_4f20805d as rays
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
ORIGINAL_MODEL_OWNER = ["scripts/contact_H020_soft_free295_resume_saved_candidates_with_live_decision_gradients_4f20805d.py","318949d2fcb02e8055c0c4a2b6461b4b67ff09452a59b5c03999921bf2354cad"]
RAY_IMPLEMENTATION = ["scripts/H020_measured_total_secants_from_accepted_and_rejected_rays_4f20805d.py","a6b485368de86233290664820b2f774c853b60745e931182185a0b57cdeb4651"]
RAY_BOUNDARY = ["results/runs/48265462409/extension-1-receive-H020-free295-original-542-successful-reader-JSON/output/original_542_reader/actual_H020_soft_free295_scaled_gradient_epoch_field_and_work.json","9c2bfe8a5879fc7a4ae1af1c7e9142aa817493b4ba50aaf524ed1799d15748e9"]
RAY_READER = 'read_H020_soft_free295_total_secants_after_verified_native_restore_4f20805d'
PHASE_ACCESS = ["scripts/access_H020_original_839_phase_summary_through_the_verified_restore_context_4f20805d.py","6de231d83b891f26e29c1a61a977e6d1efa6df29270d4f2c3952aa9698c65e0f"]
PHASE_REQUEST = ["parameters/access_H020_original_839_phase_summary_through_the_verified_restore_context_4f20805d.json","8fdfa3e9559ada6062ea638e9a81df786d7460c5558f8e7f1b75ff2887fa1995"]
PARENT_READERS = legacy.PARENT_READERS + (RAY_READER,
    'read_H020_soft_free295_full_shifted_directions_and_original_paired_work_4f20805d',
    'read_H020_soft_free295_full_shifted_directions_with_live_restore_callbacks_4f20805d',
    'read_H020_soft_free295_saved_candidates_and_live_decision_gradients_4f20805d',)
POLICY = dict(schema=SCHEMA, allowed_dimension=1931, shell_directions=1929,
              independent_finger_coordinates=2, source_rule='g5t4096', radius=2.,
              history_window=4, original_curvature_relative=1.e-12,
              proposal=MODE, fallback=FALLBACK,
              matrix='original loaded contact and springs plus natural H0 and original last-four total-gradient secant updates',
              pending_direction='read original signed bytes without regenerating',
              acceptance='unchanged original paired work, pose, Armijo and projected equilibrium')
check, digest, encoded, save = legacy.check, legacy.digest, legacy.encoded, legacy.save
local, signed, module = legacy.local, legacy.signed, legacy.module
def expand_received(ref, value, core):
    result=legacy.expand_received(ref,value,core)
    manifest=result.get('measured_ray_evidence')
    if manifest is not None:
        result['measured_ray_evidence']=dict(manifest,members=rays.read_pages(BASE/Path(ref[0]).parent,manifest))
    return result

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
    identity = dict(schema=SCHEMA, producer=ORIGINAL_MODEL_OWNER, full_direction=DIRECTION, fallback=DIAGONAL,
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
    check(p['saved_candidate_policy'] == BINDING_POLICY and p['observed_failure'] == FAILURE_RECEIPT,
          'Different saved-candidate decision contract or observed source')
    local(FAILURE_RECEIPT)
    check(p['ray_implementation']==RAY_IMPLEMENTATION and
          Path(rays.__file__).resolve()==local(RAY_IMPLEMENTATION) and
          p['ray_policy']==rays.POLICY and p['ray_boundary']==RAY_BOUNDARY,
          'Different measured-ray implementation or physical boundary')
    check(p['phase_summary_access']==PHASE_ACCESS and p['phase_summary_request']==PHASE_REQUEST,
          'Different exact original phase-summary delivery contract')
    local(PHASE_ACCESS)
    local(PHASE_REQUEST)
    boundary=core.expand_receipt(RAY_BOUNDARY,signed(RAY_BOUNDARY))
    prefix=boundary['accepted_updates']
    initial=next(r for r in boundary['paired_search'] if r['namespace']==inner.EPOCH and r['iteration']==11)
    restored=[r for r in previous['paired_search'] if r['namespace']==inner.EPOCH and r['iteration']==11]
    check(len(prefix)==11 and previous['accepted_updates'][:11]==prefix and
          len(restored)==1 and restored[0]['direction']==initial['direction'] and
          restored[0]['choice']==initial['choice'] and restored[0]['trials'][0]==initial['trials'][0],
          'Different inherited iteration 11 direction, completed rejection or field')
    return result


def members(previous):
    refs = legacy.members(previous)
    extra = previous.get('direction_proposals', {})
    for row in extra.get('models', []) + extra.get('uncommitted_models', []):
        refs.append(row['inputs'])
    unique = {}
    refs.extend(retained_gradient_refs(previous))
    refs.extend(previous.get('measured_ray_evidence',{}).get('members',[]))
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
    result['saved_candidate_policy'] = BINDING_POLICY
    result['phase_summary_access'] = dict(entry=PHASE_ACCESS, request=PHASE_REQUEST,
                                         original_zip_recovered=False, new_integrations=0)
    result['measured_ray_proposals']=dict(producer=p['entry'],implementation=RAY_IMPLEMENTATION,
                                        boundary=RAY_BOUNDARY,policy=rays.POLICY)
    return result


BINDING_SCHEMA = 'q151-H020-saved-candidate-live-decision-gradient-v1'
FAILURE_RECEIPT = ["notes/H020_524_saved_candidate_and_live_gradient_source_contract_4f20805d.json","96c9a2f11f908ecab8f47cbdda583152f2704ee59c3913f2ddcd85b0219c87d2"]
BINDINGS = 'peak_field/saved_candidate_live_gradients'
BINDING_POLICY = dict(schema=BINDING_SCHEMA,
    candidate_owner='original signed owner and original material-group key',
    decision_gradient='actual current ctrl.read projected total at the same signed parent',
    permitted_owner_difference=['projected'],
    pending_direction='preserve actual delta, trial coordinates and compensated material cursor',
    accepted_total_secant='actual trial projected total minus actual decision-parent projected total',
    completed_rejections='preserve original records and original recorded-derivative alpha update',
    incomplete_selected_transaction='preserve evidence and stop before replacement',
    source_rule='g5t4096', dimension=1931, new_material_integrations=0)


def retained_gradient_refs(previous):
    refs = []
    audit = previous.get('decision_gradient_sources', {})
    for item in audit.get('bindings', []):
        refs.append(item['source'])
        refs.extend(item['trial_gradients'])
    refs.extend(audit.get('uncommitted_trial_gradients', []))
    return refs


def write_immutable_inputs(root, stem, owner, **arrays):
    import numpy as np
    payload = {key: legacy.module(DIAGONAL).raw(value) for key, value in arrays.items()}
    memory = BytesIO()
    np.savez_compressed(memory, metadata=np.array(json.dumps(dict(owner=owner, payload=payload),
                         separators=(',', ':'), allow_nan=False)), **arrays)
    data = memory.getvalue()
    path = root / BINDINGS / (stem + '_' + sha256(data).hexdigest() + '.npz')
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        check(path.read_bytes() == data, 'Changed immutable live-gradient input')
    else:
        temp = path.with_suffix('.tmp')
        temp.write_bytes(data)
        temp.replace(path)
    return reference(path, root)


class SavedCandidate:
    """Separate one received candidate owner from its actual decision gradient."""

    def __init__(self, a, ref, p, inner, c, previous):
        self.a, self.ref, self.p, self.inner, self.previous = a, ref, p, inner, previous
        self.native = module(PAIRED)
        self.iteration = len(previous['accepted_updates'])
        pending = [row for row in previous['paired_search']
                   if row['namespace'] == inner.EPOCH and row['iteration'] == self.iteration]
        check(len(pending) <= 1, 'Ambiguous received active candidate')
        self.pending = pending[0] if pending else None
        self.owner, self.live, self.binding, self.recorded = None, None, None, {}
        self.rejected = {}
        self.creator = dict(request=ref, run_id=int(os.environ['GITHUB_RUN_ID']),
            source_commit=os.environ['GITHUB_SHA'], run_attempt=int(os.environ.get('GITHUB_RUN_ATTEMPT', '1')))

    def candidate_owner(self, path, current, g):
        import numpy as np
        if self.pending is None or current['iteration'] != self.iteration:
            return current
        row = self.pending
        check(reference(path, self.a.out) == row['direction'] and current['parent'] == row['parent'] ==
              self.previous['current_x_d'], 'Different received active direction or parent')
        metadata = self.native.metadata(path)
        saved = metadata['owner']
        check(set(saved) == set(current) and
              saved == dict(current, projected=saved['projected']) and
              current['projected'] == self.native.raw(g) and
              isinstance(saved['projected'], str) and len(saved['projected']) == 64,
              'A saved candidate differs in more than the projected-gradient identity')
        data = self.native.previous.read_bank(path, saved)
        check(set(data) == {'delta'} and data['delta'].shape == (1931,) and
              np.isfinite(data['delta']).all() and self.native.raw(data['delta']) == row['delta'],
              'Different received delta payload')
        if row.get('choice'):
            choice_path = self.a.out / row['choice']['source'][0]
            check(reference(choice_path, self.a.out) == row['choice']['source'] and
                  json.loads(choice_path.read_bytes()) == row['choice']['stored'] and
                  row['choice']['stored']['projected_sha256'] == saved['projected'],
                  'Different saved proposal-gradient provenance')
        # These are checked before any continuation of the accumulator.
        for trial in row['trials']:
            for item in (trial['points_member'], trial['source']['member']):
                check(reference(self.a.out / item[0], self.a.out) == item,
                      'Different received candidate coordinates or material prefix')
            pm = self.native.metadata(self.a.out / trial['points_member'][0])
            anchor, key = pm['owner'], pm['owner']['trial']
            self.native.previous.read_bank(self.a.out / trial['points_member'][0], anchor)
            check(anchor['parent'] == saved and key['parent'] == saved['parent'] and
                  key['projected'] == saved['projected'] and key['gradient'] == saved['material'] and
                  key['frame'] == saved['frame'] and key['request'] == saved['origin'] and
                  key['direction'] == row['delta'] and key['points'] == trial['points'] and
                  key['alphas'] == trial['alphas'], 'Different received material-candidate owner')
        for trial in row['trials']:
            decisions = trial.get('decisions', [])
            selection = trial.get('selection_result')
            if not decisions and selection is None:
                continue
            check(trial['source']['done'] == trial['source']['total'] == 2218 and
                  trial.get('completed_material_group'), 'A recorded decision lacks completed material')
            records = []
            for item in decisions:
                path0 = self.a.out / item['member'][0]
                check(reference(path0, self.a.out) == item['member'] and
                      json.loads(path0.read_bytes()) == item['observation'],
                      'Changed received rejection record')
                records.append(item['observation'])
            with np.load(self.a.out / trial['source']['member'][0], allow_pickle=False) as z:
                valid = [bool(v) for v in z['valid']]
            check(len(records) == sum(valid) and all(rec['accepted'] is False for rec in records),
                  'Saved decision installation is incomplete; no old decision is overwritten')
            if selection is not None:
                path0 = self.a.out / selection['source'][0]
                check(reference(path0, self.a.out) == selection['source'] and
                      json.loads(path0.read_bytes()) == selection['stored'] and
                      selection['stored']['selected_index'] is None and
                      selection['stored']['valid'] == valid and
                      [item['observation'] for item in selection['stored']['candidates']] == records,
                      'A selected or incomplete previous transaction needs its original installation')
            alpha = trial['alphas'][0]
            cuts = []
            for rec in records:
                slope = rec['slope_Nmm']
                curvature = (rec['directional_derivative_Nmm'] - slope) / rec['alpha']
                if np.isfinite(curvature) and curvature > 0:
                    cuts.append(-slope / curvature)
            group = int(Path(trial['points_member'][0]).parent.name)
            self.rejected[group] = dict(points=trial['points'], alpha=alpha,
                next_alpha=min([alpha / 4.] + cuts), decisions=[v['member'] for v in decisions],
                selection_result=None if selection is None else selection['source'])
        self.owner, self.live = saved, current
        return saved

    def bind(self, sub, owner, g, delta, slope, state, x, d):
        import numpy as np
        if self.owner is None or owner['iteration'] != self.iteration:
            return None
        check(owner == self.owner and self.native.raw(g) == self.live['projected'] and
              self.native.raw(delta) == self.pending['delta'] and
              [self.native.raw(x), self.native.raw(d)] == owner['parent'] and
              g.shape == (1931,) and x.shape == (1935,) and d.shape == (2,) and
              np.isfinite(g).all() and math.isfinite(slope) and slope < 0,
              'Different live decision-parent inputs')
        obs = state[2]
        check([obs['x_sha256'], obs['d_sha256']] == owner['parent'] and
              obs['operator_identity'] == owner['frame']['operator'] and obs['source_rule'] == 'g5t4096',
              'Different actual decision-parent source')
        record = dict(schema=BINDING_SCHEMA, policy=BINDING_POLICY, creator=self.creator,
            iteration=self.iteration, received=self.p['received'],
            parent_archive=self.previous['archive'], candidate_direction=self.pending['direction'],
            candidate_owner=self.owner, live_owner=self.live,
            original_choice=self.pending.get('choice', {}).get('source'),
            received_trials=[dict(points=trial['points_member'], work=trial['source']['member'],
                                 done=trial['source']['done'], total=trial['source']['total'])
                             for trial in self.pending['trials']],
            retained_complete_rejections=[dict(group=k, **v) for k,v in sorted(self.rejected.items())],
            delta=self.native.raw(delta), actual_slope_Nmm=float(slope),
            parent_observation=obs, parent_energy_Nmm=float(state[0]),
            projected_hashes_equal=self.owner['projected'] == self.live['projected'],
            all_other_owner_fields_exact=True, saved_candidate_arrays_unchanged=True,
            runtime_gradient_source='Original ctrl.read state passed to the unchanged paired search',
            numerical_scope='Signed runtime arrays and recorded dot; no error-size or bitwise replay claim',
            new_material_integrations=0)
        self.binding = write_immutable_inputs(self.a.out, 'binding_%03d' % self.iteration,
                                              record, x=x, d=d, g=g)
        self.recorded[tuple(self.binding)] = record
        return self.binding

    def rejected_group(self, sub, group, alpha, visited):
        if self.owner is None or int(sub.name) != self.iteration or group not in self.rejected:
            return None
        old = self.rejected[group]
        check(alpha == old['alpha'], 'Different original rejected-group step sequence')
        visited.update(tuple(point) for point in old['points'])
        return old['next_alpha']

    def annotate(self, rec, binding, other, point, alpha):
        if binding is None:
            return
        record = self.recorded[tuple(binding)]
        check(rec['slope_Nmm'] == record['actual_slope_Nmm'] and
              [rec['parent_x'], rec['parent_d']] == record['candidate_owner']['parent'] and
              [rec['x'], rec['d']] == [self.native.raw(point[0]), self.native.raw(point[1])] and
              rec['projected_sha256'] == self.native.raw(other[1]) and rec['alpha'] == alpha,
              'Different actual paired decision or derivative')
        owner = dict(schema=BINDING_SCHEMA, binding=binding, creator=self.creator,
                     iteration=self.iteration, alpha=alpha,
                     point=[self.native.raw(point[0]), self.native.raw(point[1])],
                     projected=self.native.raw(other[1]))
        source = write_immutable_inputs(self.a.out, 'trial_%03d' % self.iteration,
                                       owner, g=other[1])
        rec.update(candidate_projected_sha256=record['candidate_owner']['projected'],
                   decision_parent_projected_sha256=record['live_owner']['projected'],
                   decision_gradient_binding=binding, decision_trial_gradient=source)

    def accepted_parent(self, key, parent_gradient, delta, rec):
        binding = rec.get('decision_gradient_binding')
        if binding is None:
            check(self.native.raw(parent_gradient) == key['projected'], 'Different accepted parent gradient')
            return
        check(tuple(binding) in self.recorded, 'Unregistered actual decision gradient')
        record = self.recorded[tuple(binding)]
        candidate, live = record['candidate_owner'], record['live_owner']
        check(key['parent'] == candidate['parent'] and key['projected'] == candidate['projected'] and
              key['gradient'] == candidate['material'] and key['frame'] == candidate['frame'] and
              key['request'] == candidate['origin'] and key['direction'] == record['delta'] ==
              self.native.raw(delta) and self.native.raw(parent_gradient) == live['projected'] and
              rec['candidate_projected_sha256'] == candidate['projected'] and
              rec['decision_parent_projected_sha256'] == live['projected'] and
              rec['slope_Nmm'] == record['actual_slope_Nmm'],
              'Different candidate owner or actual total-secant parent gradient')

    def translate(self, source):
        before = "        matrix=old.shell_matrix(ctrl,x,d,guard)\n        for row in moves[-4:]:\n            v,_=unpack(work/row['step_file'],row['step_key']);matrix=old.secant_update(matrix,v['s'],v['y'])"
        after = "        matrix=old.shell_matrix(ctrl,x,d,guard)\n        candidate_source.proposer.ctrl=ctrl\n        if (sub/'direction.npz').exists():\n            for row in moves[-4:]:\n                v,_=unpack(work/row['step_file'],row['step_key']);matrix=old.secant_update(matrix,v['s'],v['y'])"
        check(source.count(before)==1,'Changed original unmodified contact and reference matrix')
        source=source.replace(before,after)
        edits = [
            ("        for j in range(13):\n            guard();alphas=[alpha,alpha/2]",
             "        for j in range(13):\n            rejected_alpha=candidate_source.rejected_group(sub,j,alpha,visited)\n            if rejected_alpha is not None:\n                alpha=rejected_alpha\n                continue\n            guard();alphas=[alpha,alpha/2]"),
            ("        if path.exists():\n            delta=previous.read_bank(path,owner)['delta']",
             "        if path.exists():\n            owner=candidate_source.candidate_owner(path,owner,g)\n            delta=previous.read_bank(path,owner)['delta']"),
            ("        slope=float(g@delta);check(delta.shape==(1931,) and np.isfinite(slope) and slope<0,'No physical descent')",
             "        slope=float(g@delta);check(delta.shape==(1931,) and np.isfinite(slope) and slope<0,'No physical descent')\n        decision_binding=candidate_source.bind(sub,owner,g,delta,slope,state,x,d)"),
            ("            base=dict(request=a.short_sha,frame=frame,parent=parent,gradient=current_g,projected=raw(g),",
             "            base=dict(request=a.short_sha,frame=frame,parent=parent,gradient=current_g,projected=owner['projected'],"),
            ("                if policy_ref is None:\n                    save(loc/('decision_'+str(n)+'.json'),rec)",
             "                candidate_source.annotate(rec,decision_binding,other,point,t)\n                candidate_source.proposer.record_rejected(rec,other,point,t,raw,i)\n                if policy_ref is None:\n                    save(loc/('decision_'+str(n)+'.json'),rec)")
        ]
        for before, after in edits:
            check(source.count(before) == 1, 'Changed saved-candidate source anchor')
            source = source.replace(before, after)
        return source

    def publisher(self, original):
        source = inspect.getsource(original)
        old = "    check(raw(parent_gradient)==key['projected'],'Different accepted parent gradient')"
        check(source.count(old) == 1, 'Changed original total-secant parent check')
        source = source.replace(old, '    candidate_source.accepted_parent(key,parent_gradient,delta,rec)')
        scope = dict(original.__globals__, candidate_source=self)
        exec(compile(source, str(HERE) + '::original_total_secant_with_explicit_parent', 'exec'), scope)
        return scope['publish_step']


@contextmanager
def installed_direction(inner, proposal, candidate_source):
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
    translation = "    exec(compile(code, str(HERE) + '::epoch_group_numbers', 'exec'), scope)"
    check(body.count(translation) == 1, 'Changed original candidate-source scope')
    body = body.replace(translation, "    code = candidate_source.translate(code)\n"
        "    scope.update(candidate_source=candidate_source, publish_step=candidate_source.publisher(inner.publish_step))\n"
        + translation)
    scope = dict(original.__globals__, full_proposal=proposal, candidate_source=candidate_source)
    exec(compile(body, str(HERE) + '::new_direction_only', 'exec'), scope)
    translated = scope['run']

    def live_run(*args, **kwargs):
        # The verified parent and historical-member callbacks are installed by
        # the unchanged 501 run after this context is entered.
        active = dict(original.__globals__, full_proposal=proposal, candidate_source=candidate_source)
        call = FunctionType(translated.__code__, active, original.__name__,
                            original.__defaults__, original.__closure__)
        call.__kwdefaults__ = original.__kwdefaults__
        return call(*args, **kwargs)

    with patch.object(inner, 'run', live_run):
        yield


def run(a):
    ref = [str(a.plan.resolve().relative_to(BASE)), a.plan_sha256]
    p, inner, core, c, value, previous = context(ref)
    proposal = rays.Directions(a,ref,p,inner,(module(PAIRED),module(DIRECTION).direction))
    candidate_source = SavedCandidate(a, ref, p, inner, c, previous)
    candidate_source.proposer=proposal
    phase = module(PHASE_ACCESS)
    check(phase.REQUEST == PHASE_REQUEST, 'Different original phase-summary source')
    with installed_direction(inner, proposal, candidate_source), phase.original_phase_summary_access(a.out):
        return _run(a)


# Only the five published 501 functions that resolve outer identity or these
# explicit callbacks use a shared copied namespace. Their bytecode is unchanged.
# Context-managed historical/cycle access remains the published implementation.
_scope = dict(legacy.__dict__, HERE=HERE, SCHEMA=SCHEMA, ORIGIN=ORIGIN,
              RESTORED=RESTORED, STOP=STOP, PARENT_READERS=PARENT_READERS,
              selection_context=selection_context, context=context, origin=origin, members=members,
              expand_received=expand_received)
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
