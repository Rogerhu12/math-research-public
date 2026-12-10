"""Continue the original H080 sync657 owner with bounded spline-value reuse.

Only an execution wrapper is new. The numerical request, pending tile owner,
paired arithmetic, directions, fields and original acceptance checks are
delegated unchanged. A real continuation receipt must be bound before use.
"""
import argparse
from contextlib import ExitStack, contextmanager
from copy import copy
from hashlib import sha256
import inspect
import json
import os
from pathlib import Path
import traceback
from unittest.mock import patch

import contact_H080_sync657_with_saved_basis_and_original_capture_containers_4f20805d as delegate
import reuse_original_H040_shoulder_spline_coefficients_in_the_existing_scalar_traversal_4f20805d as coefficients

HERE = Path(__file__).resolve()
BASE = delegate.BASE
SCHEMA = 'q151-H080-sync657-original-uniform-spline-cache-v1'
DELEGATE = ['scripts/contact_H080_sync657_with_saved_basis_and_original_capture_containers_4f20805d.py',
            '420dc4c77603707f90f1e3fd2bbf1a27bc2d9cde8d41824aa535ded5cf98df9a']
REQUEST = ['parameters/contact_H080_sync657_with_saved_basis_and_original_capture_containers_4f20805d.json',
           '41d18308739a98082a8144cade50b8cf914a4d8796ef694e7542c2757707ec33']
READER = ['scripts/read_H080_sync657_saved_positive32_with_verified_reduction_replay_4f20805d.py',
          '6e085064aa710315c3ef344bb52f3e6dcf2c47cede8e2117a7b1c59715482423']
PAIR = ['scripts/pair_H080_sync657_in_the_saved_allowed_basis_without_a_natural_reference_4f20805d.py',
        'b03722ce5302d45b55d29e84ca44ad70f8da9d1be7a8c30d92c1ba003aa4c3d2']
COEFFICIENTS = ['scripts/reuse_original_H040_shoulder_spline_coefficients_in_the_existing_scalar_traversal_4f20805d.py',
                '07d0593563780e9ccbc213a4eb0d1e5e71724adf78c124a2c12c891fa20a7e64']
RUN_BODY_SHA256 = 'ddc0038c0795e7077d50ea7c02d10fb7f368064f310397464e06a07bc4194775'
UNIFORM_BODY_SHA256 = 'fac25b3f86d0d953f32694ba89f8a6ec18e164695c5bbcf3d581e4b7c9cbfd7e'
RUN_FROM = '            xx,dd,data,v,result=epoch.run()\n'
RUN_TO = ('            with cache_original_uniform_calls(epoch):\n'
          '                xx,dd,data,v,result=epoch.run()\n')
SCOPE = 'one original uniform_pair call; original scalar evaluate and numerical owner unchanged'
check = delegate.check
signed = delegate.signed


def encoded(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode('utf-8')


def self_ref():
    return [HERE.relative_to(BASE).as_posix(), sha256(HERE.read_bytes()).hexdigest()]


def module_ref(value):
    path = Path(value.__file__).resolve()
    return [path.relative_to(BASE).as_posix(), sha256(path.read_bytes()).hexdigest()]


def normalized_function(function):
    return inspect.getsource(function).rstrip() + '\n'


def save(path, value, immutable=False):
    data = encoded(value)
    check(len(data) < 100000, 'Oversized whole execution-layer JSON')
    path.parent.mkdir(parents=True, exist_ok=True)
    if immutable and path.is_file():
        check(path.read_bytes() == data, 'Changed original execution-layer evidence')
        return
    temporary = path.with_name(path.name + '.partial')
    try:
        temporary.write_bytes(data)
        temporary.replace(path)
    finally:
        try:
            temporary.unlink()
        except FileNotFoundError:
            pass


def execution_name(execution):
    check(type(execution['run_id']) is int and execution['run_id'] > 0 and
          type(execution['attempt']) is int and execution['attempt'] > 0,
          'Different actual execution identity')
    return str(execution['run_id']) + '_' + str(execution['attempt'])


def origin_name(execution):
    return delegate.INPUTS + '/execution_wrappers/' + execution_name(execution) + '.json'


def observation_prefix(execution):
    return delegate.INPUTS + '/spline_cache_observations/' + execution_name(execution) + '/'


def expected_job(request_ref, registration):
    return dict(name=registration['case'], script=HERE.name, args=[
        '--plan', '{task}/' + request_ref[0], '--plan-sha256', request_ref[1],
        '--cache', '{cache}', '--grid-dir', '{grid}', '--out', '{out}',
        '--tile-rings', '4', '--minutes', '270', '--kernel-cache-mib', '0'])


def registered_request(ref):
    registration = json.loads(signed(ref))
    check(registration['schema'] == SCHEMA and registration['entry'] == self_ref() and
          registration['delegate_worker'] == DELEGATE and registration['delegate_request'] == REQUEST and
          registration['delegate_reader'] == READER and registration['paired_helper'] == PAIR and
          registration['coefficient_helper'] == COEFFICIENTS and registration['scope'] == SCOPE,
          'Different original-uniform execution registration')
    check(module_ref(delegate) == DELEGATE and module_ref(coefficients) == COEFFICIENTS,
          'Different loaded delegate or coefficient helper')
    for source in (REQUEST, READER, PAIR):
        signed(source)
    original = json.loads(signed(REQUEST))
    check(original['entry'] == DELEGATE and original['paired_helper'] == PAIR and
          registration['case'] == original['case'], 'Different original numerical owner or case')
    previous = registration['continued']
    check(isinstance(previous, list) and len(previous) == 2 and
          isinstance(previous[0], str) and isinstance(previous[1], str),
          'Unbound actual continuation receipt')
    prior = json.loads(signed(previous))
    check(prior['schema'] == delegate.SCHEMA + '/restore' and prior['entry'] == DELEGATE and
          prior['plan'] == REQUEST and prior['natural_reference'] is None and
          prior['original_W_retained'] is True and prior['original_members_unchanged'] is True,
          'Different original numerical continuation owner')
    return registration, original, prior


def restoration_identity(prior):
    return {key: prior[key] for key in (
        'entry', 'plan', 'archive', 'current_point', 'accepted_count',
        'members', 'inventory_sha256')}


def workflow_job(ref, registration):
    check((Path(os.environ['GITHUB_WORKSPACE'])/os.environ['TASK']).resolve() == BASE and
          os.environ['CASE'] == registration['case'], 'Different actual workflow case')
    name = os.environ.get('REQUEST', 'extension_jobs_4f20805d.json')
    check(Path(name).name == name and name.endswith('.json'), 'Different workflow request filename')
    path = BASE / 'parameters' / name
    body = path.read_bytes()
    jobs = [job for job in json.loads(body)['jobs'] if job['name'] == registration['case']]
    expected = expected_job(ref, registration)
    check(jobs == [expected], 'Different actual execution-wrapper job')
    return [path.relative_to(BASE).as_posix(), len(body), sha256(body).hexdigest()], expected


def original_uniform_identity(pair, function):
    try:
        path = (BASE / PAIR[0]).resolve()
        if (module_ref(pair) != PAIR or function.__name__ != 'uniform_pair' or
                function.__globals__ is not vars(pair) or
                Path(function.__code__.co_filename).resolve() != path or
                sha256(normalized_function(function).encode()).hexdigest() != UNIFORM_BODY_SHA256):
            return False, 'Original uniform callable or source differed'
    except (AttributeError, OSError, TypeError, ValueError) as exc:
        return False, type(exc).__name__ + ': ' + str(exc)
    return True, None


@contextmanager
def cache_original_uniform_calls(epoch, evidence, output):
    # This point is after the delegate's original frozen-context setup and
    # Epoch construction. No numerical import is performed before that setup.
    pair = epoch.pair
    original = pair.uniform_pair
    eligible, source_reason = original_uniform_identity(pair, original)
    counter = 0

    def uniform_pair(directory, ctrl, rule, parent_x, parent_d, trial_x, trial_d,
                     source_epoch, guard):
        nonlocal counter
        counter += 1
        sequence = counter
        cache = None
        reason = source_reason
        point = None
        result = None
        outcome = 'raised'
        failure = None
        stack = ExitStack()
        try:
            try:
                point = dict(parent=[pair.raw(parent_x), pair.raw(parent_d)],
                             trial=[pair.raw(trial_x), pair.raw(trial_d)])
                if eligible:
                    found, reason = coefficients.coefficient_cache(rule.stream)
                    if found is not None:
                        geometry, candidate = found
                        stack.enter_context(patch.object(geometry, 'rep', candidate))
                        cache = candidate
            except (AttributeError, OSError, TypeError, ValueError) as exc:
                stack.close()
                cache = None
                reason = type(exc).__name__ + ': ' + str(exc)
            # Exactly one call. A material exception is propagated; it never
            # triggers a fallback call or a second traversal.
            result = original(directory, ctrl, rule, parent_x, parent_d, trial_x, trial_d,
                              source_epoch, guard)
            outcome = 'returned'
            return result
        except BaseException as exc:
            failure = type(exc).__name__
            raise
        finally:
            stack.close()
            # Performance evidence is optional and cannot change, retry or
            # mask a numerical return or exception.
            try:
                stats = cache.stats() if cache is not None else dict(active=False, reason=reason)
                record = dict(schema=SCHEMA + '/observation', execution=evidence['execution'],
                    execution_wrapper=evidence['entry'], execution_request=evidence['request'],
                    numerical_delegate=DELEGATE, numerical_request=REQUEST,
                    paired_helper=PAIR, coefficient_helper=COEFFICIENTS, sequence=sequence,
                    scope=SCOPE, point=point, outcome=outcome, exception_type=failure,
                    checkpoint=result['checkpoint'] if result is not None else None,
                    uniform_owner=result['owner'] if result is not None else None,
                    cache=stats, numerical_values_modified=False,
                    performance_evidence_is_a_scientific_gate=False)
                save(output / (observation_prefix(evidence['execution']) +
                               'uniform_' + str(sequence).zfill(5) + '.json'), record)
            except Exception:
                pass

    with patch.object(pair, 'uniform_pair', uniform_pair):
        yield


def run(args):
    ref = [args.plan.resolve().relative_to(BASE).as_posix(), args.plan_sha256]
    registration, original, prior = registered_request(ref)
    check((args.tile_rings, args.minutes, args.kernel_cache_mib) == (4, 270., 0.),
          'Different original numerical runtime arguments')
    workflow, job = workflow_job(ref, registration)
    body = normalized_function(delegate.run)
    check(sha256(body.encode()).hexdigest() == RUN_BODY_SHA256 and body.count(RUN_FROM) == 1,
          'Different exact original numerical run function')
    changed = body.replace(RUN_FROM, RUN_TO)
    check(changed.replace(RUN_TO, RUN_FROM) == body and changed.count(RUN_TO) == 1,
          'Nonlocal execution-wrapper change')
    execution = delegate.execution()
    evidence = dict(schema=SCHEMA + '/execution', entry=self_ref(), request=ref,
        delegate_worker=DELEGATE, delegate_request=REQUEST, delegate_reader=READER,
        paired_helper=PAIR, coefficient_helper=COEFFICIENTS, execution=execution,
        workflow_request=workflow, job=job, continued=registration['continued'],
        restored_state=restoration_identity(prior), scope=SCOPE,
        delegate_run_body_sha256=RUN_BODY_SHA256,
        uniform_pair_body_sha256=UNIFORM_BODY_SHA256,
        numerical_owner_unchanged=True, current_and_pending_work_relabelled=False)
    args.out.mkdir(parents=True, exist_ok=True)
    save(args.out / origin_name(execution), evidence, immutable=True)
    child = copy(args)
    child.plan = BASE / REQUEST[0]
    child.plan_sha256 = REQUEST[1]
    child.resume = BASE / registration['continued'][0]
    child.resume_sha256 = registration['continued'][1]
    scope = dict(delegate.run.__globals__,
        cache_original_uniform_calls=lambda epoch: cache_original_uniform_calls(epoch, evidence, args.out))
    exec(compile(changed, str(HERE) + '::original_numerical_run_with_spline_context', 'exec'), scope)
    return scope['run'](child)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'cache', 'grid-dir', 'out'):
        cli.add_argument('--' + key, type=Path, required=True)
    cli.add_argument('--plan-sha256', required=True)
    cli.add_argument('--tile-rings', type=int, default=4)
    cli.add_argument('--minutes', type=float, default=270.)
    cli.add_argument('--kernel-cache-mib', type=float, default=0.)
    args = cli.parse_args()
    try:
        run(args)
    except Exception as exc:
        args.out.mkdir(parents=True, exist_ok=True)
        save(args.out / delegate.STOP, dict(schema=delegate.SCHEMA + '/stop',
            entry=self_ref(), numerical_delegate=DELEGATE, execution=delegate.execution(),
            type=type(exc).__name__, message=str(exc), trace=traceback.format_exc()[-8000:],
            original_accepted_prefix=48, natural_reference=None,
            actual_new_progress_requires_readback=True))
        raise
