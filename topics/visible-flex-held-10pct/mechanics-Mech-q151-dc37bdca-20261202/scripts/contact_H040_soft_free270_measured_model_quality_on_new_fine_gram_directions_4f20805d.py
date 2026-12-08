"""Continue the physical H040 free270 search and measure the model quality of newly generated directions."""
import argparse
from copy import copy
from hashlib import sha256
import importlib
import json
import math
import os
from pathlib import Path
from types import FunctionType
from unittest.mock import patch
import traceback

import contact_H040_soft_free270_continue_the_verified_git_cycle_field_and_material_search_4f20805d as transport

HERE = Path(__file__).resolve()
BASE = transport.BASE
SCHEMA = 'q151-H040-free270-new-direction-model-quality-v1'
KEY = 'free270_unshifted_quadratic_model'
MODE = 'shifted fine natural Gram and measured shell secants'
ENGINE = ['scripts/contact_H040_soft_free270_continue_the_verified_git_cycle_field_and_material_search_4f20805d.py',
          '7361ad77e0dc513dc4df5156175427fa98f7cb605299f4128749e80de20e56b4']
METHOD = ['scripts/contact_H040_soft_free270_two_surface_curvature_directions_at_the_measured_2447_field_4f20805d.py',
          '97b83d6d0a7a65a78de6d43850209c1ed84b30b88836e4d0290c38214d5d8114']
CORRECT = ['scripts/contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d.py',
           '6cc2e81bc3e4a28fa5b027f74afabf45edda4943aa60c63ef7e60ef69f73dfed']
FEEDBACK = ['scripts/contact_H040_return105_measured_model_quality_radius_4f20805d.py',
            'be5a44fa9dc1a4c91d97f971148afdc6f2789293cce3fddb684ac1d323163441']
POLICY = ['parameters/contact_H040_return105_measured_model_quality_radius_policy_4f20805d.json',
          'c2a3ee0e1273e3c7cd4aab89dcc7baf5fede7d1c7e9de994f7327e9ccf460ebd']
ORIGIN, CYCLE_RECEIPT, FIRST_READER = transport.ORIGIN, transport.CYCLE_RECEIPT, transport.FIRST_READER
canonical, signed, digest, check = transport.canonical, transport.signed, transport.digest, transport.check
RADIUS = ('                if alpha<.5:radius=max(1e-8,radius*.5)\n'
          '                elif alpha==1 and np.linalg.norm(delta)>=.65*radius:radius=min(100.,2*radius)')


def self_ref():
    return [str(HERE.relative_to(BASE)), digest(HERE)]


def in_scope(original, **changes):
    return FunctionType(original.__code__, dict(original.__globals__, **changes),
                        original.__name__, original.__defaults__, original.__closure__)


def source_implementation(entry):
    if entry == self_ref():
        import sys
        return sys.modules[__name__]
    return transport.source_implementation(entry)


def expected_origin(outer_ref):
    q = signed(outer_ref)
    check(q['schema'] == SCHEMA and q['entry'] == self_ref() and q['engine'] == ENGINE and
          q['feedback'] == FEEDBACK and q['policy'] == POLICY and q.get('transport_plan'),
          'Different signed H040 direction policy or unbound material request')
    for path, signature in (ENGINE, METHOD, CORRECT, FEEDBACK, POLICY):
        check(digest(BASE/path) == signature, 'Changed signed H040 input '+path)
    reg = transport.expected_origin(q['transport_plan'])
    p = signed(reg['inner_request'])
    check(p['original_entry'] == p['search_method'] == METHOD and p['primary'] == 'g5t4096' and
          p['shape'] == [2457, 2451, 6], 'Different original 2453-direction material space')
    epoch = dict(schema=SCHEMA, producer=self_ref(), search=METHOD, corrector=CORRECT,
                 feedback=FEEDBACK, policy=POLICY, frame=p['frame'], operator=p['operator'])
    return dict(reg, entry=self_ref(), request=outer_ref, transport=ENGINE, transport_plan=q['transport_plan'],
                prior_producers=[*reg['prior_producers'], self_ref()], quality_epoch=epoch)


def verified_source_request(receipt):
    return in_scope(transport.verified_source_request, source_implementation=source_implementation)(receipt)


def constructor(core):
    return in_scope(transport.continuation_constructor(core), verified_source_request=verified_source_request)


def signed_feedback():
    check(digest(BASE/FEEDBACK[0]) == FEEDBACK[1] and digest(BASE/POLICY[0]) == POLICY[1],
          'Different measured model-quality rule')
    mod = importlib.import_module(Path(FEEDBACK[0]).stem)
    check(Path(mod.__file__).resolve() == (BASE/FEEDBACK[0]).resolve(), 'Different loaded feedback functions')
    return mod, signed(POLICY)


def direction_owner(meta):
    return {k:meta[k] for k in ('i','plan','endpoint','operator','x','d','g','radius','potential_Nmm')}


def quality_record(epoch, meta, matrix, step, raw, norm, shift):
    curvature = float(step @ (matrix @ step))
    return dict(schema=SCHEMA+'/direction', epoch=epoch, owner=direction_owner(meta), delta=raw(step),
                unshifted_matrix_sha256=raw(matrix), matrix_shape=list(matrix.shape),
                curvature_Nmm=curvature if math.isfinite(curvature) else None,
                direction_norm=float(norm), generated_shift=float(shift))


def record_name(i, alpha, run, attempt):
    return ('surface_search/'+str(i)+'/quality_'+float(alpha).hex()+'_'+run+'_'+attempt+'.json')


class Feedback:
    def __init__(self, a, epoch):
        self.a, self.epoch = a, epoch
        self.functions, self.policy = signed_feedback()
        self.mode = None
        self.run = os.environ.get('GITHUB_RUN_ID', 'local')
        self.attempt = os.environ.get('GITHUB_RUN_ATTEMPT', '1')

    def make(self, owner, matrix, step, raw, norm, shift):
        return quality_record(self.epoch,owner,matrix,step,raw,norm,shift)

    def open_direction(self, path, i, delta, raw):
        import numpy as np
        with np.load(path, allow_pickle=False) as saved:
            meta = json.loads(saved['metadata'].item())
        self.mode = meta.get(KEY)
        if self.mode is not None:
            check(self.mode['schema'] == SCHEMA+'/direction' and self.mode['epoch'] == self.epoch and
                  self.mode['owner'] == direction_owner(meta) and self.mode['delta'] == raw(delta) and
                  self.mode['generated_shift'] == meta['shift'] and meta['i'] == i,
                  'Different stored H040 model or original direction owner')
            self.vector = [str(path.relative_to(self.a.out)), path.stat().st_size, digest(path)]

    def observation(self, i, alpha, slope, delta, v, other, nx, nd, ok, radius, raw):
        if self.mode is None:
            return
        import numpy as np
        model = self.functions.scalar_model(alpha, float(slope), self.mode['curvature_Nmm'],
                                            float(v[0]), float(other[0]))
        norm = float(np.linalg.norm(delta))
        next_radius, why = (self.functions.quality_radius(self.policy, MODE, alpha, norm, radius, model)
                            if ok else (None, None))
        self.next_radius = next_radius
        rec = dict(schema=SCHEMA+'/trial', direction=self.vector, i=i, alpha=float(alpha),
                   run_id=self.run, attempt=self.attempt, parent=self.mode['owner'],
                   delta=self.mode['delta'], trial=[raw(nx), raw(nd)], accepted=bool(ok),
                   slope_Nmm=float(slope), curvature_Nmm=self.mode['curvature_Nmm'],
                   parent_Nmm=float(v[0]), trial_Nmm=float(other[0]), model=model,
                   direction_norm=norm, tested_step_norm=float(np.linalg.norm(alpha*delta)),
                   radius_before=float(radius), radius_after=next_radius, radius_reason=why)
        path = self.a.out / record_name(i,alpha,self.run,self.attempt)
        if path.exists():
            check(json.loads(path.read_bytes()) == rec, 'Different repeated model observation in this run')
        else:
            transport.save(path, rec)


def run(a):
    outer = [str(a.plan.resolve().relative_to(BASE)), a.plan_sha256]
    reg = expected_origin(outer)
    core = transport.inner_module()
    original_transform = core.Continuation.transform
    original_edits = core.Continuation.solver_edits
    feedback = Feedback(a,reg['quality_epoch'])

    def edits(c):
        c.quality = feedback
        return original_edits(c) + [
            ('            delta,shift=direction(h,v[1],radius)',
             '            unshifted=h.copy()\n            delta,shift=direction(h,v[1],radius)'),
            ('dict(owner,shift=float(shift),proposal_model=gram_model.direction_meta(i,h))',
             'dict(owner,shift=float(shift),proposal_model=gram_model.direction_meta(i,h),'
             + KEY + '=gram_model.quality.make(owner,unshifted,delta,raw,np.linalg.norm(delta),shift))'),
            ('        return delta,shift\n    def trial(',
             '        gram_model.quality.open_direction(path,i,delta,raw)\n        return delta,shift\n    def trial(')
        ]

    def transformed(c, body):
        body = original_transform(c, body)
        old = '                if not ok:continue'
        body = core.replace_once(body, old,
            '                gram_model.quality.observation(it,alpha,slope,delta,v,other,nx,nd,ok,radius,raw)\n'+old)
        nested = '\n'.join('    '+line for line in RADIUS.splitlines())
        return core.replace_once(body,RADIUS,
            '                if gram_model.quality.mode is not None:radius=gram_model.quality.next_radius\n'
            '                else:\n'+nested)

    child = copy(a)
    child.plan, child.plan_sha256 = BASE/reg['transport_plan'][0], reg['transport_plan'][1]

    def actual_origin(ref):
        check(ref == reg['transport_plan'], 'Different forwarded physical transport plan')
        return reg

    with patch.object(core.Continuation,'solver_edits',edits), patch.object(core.Continuation,'transform',transformed):
        return in_scope(transport.run, expected_origin=actual_origin, continuation_constructor=constructor)(child)


if __name__ == '__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=cli.parse_args()
    try:
        run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        transport.save(a.out/'fine_gram_material_search_stop.json',
            dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:],
                 outer_entry=self_ref()[0],outer_entry_sha256=self_ref()[1]))
        raise
