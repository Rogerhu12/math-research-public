"""Compare new sync657 proposals on the same 2bc ray within the selected radius.

Only the first unstored direction may initialize the radius once from three
accepted TOTAL secants. Original radius feedback, saved directions, work and
acceptance checks remain intact. The 2bc solve uses the incoming radius.
All new proposals retain their underlying unscaled step in the same journal.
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
SCHEMA = 'q151-H080-sync657-uniform-cache-and-one-local-scale-v1'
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
RUN_TO = ('            with cache_original_uniform_calls(epoch), same_ray_context(epoch,ray_evidence):\n'
          '                xx,dd,data,v,result=epoch.run()\n')
SCOPE = 'One original uniform_pair cache; future same-ray extensions preserve original scalar, work and scientific checks'
check = delegate.check
signed = delegate.signed


POLICY_SCHEMA = 'q151-H080-sync657-first-new-ray-local-scale-v1'
INITIALIZE = ["scripts/initialize_H080_sync657_first_new_ray_from_three_actual_TOTAL_secants_4f20805d.py","0840c9ac3e08091319804d3d48686f3b716fa3a9285ef946eb150f699c670a4a"]
SOLVER = ['scripts/continue_H080_sync657_in_its_saved_allowed_basis_from_positive32_sources_4f20805d.py',
          '7a990c7c80e4d2ebdbf015869854705f402d55bc3aa297ebd14ff6269a073abc']
RAY = ['scripts/propose_H080_sync657_along_the_original_shifted_direction_4f20805d.py',
       '787ec060f8883a700bda5a2d211e9911605cacd55343933786771031792428c0']
PREVIOUS = ['scripts/contact_H080_sync657_continue_original_uniform_work_with_spline_reuse_and_reduction_audit_4f20805d.py',
            '6f6c095a06453a5c1bc705f8a9e77de1198fbb3a44c77d35c3e5584164885be3']
BASIS_OBSERVATION = ['results/runs/48508920872/extension-1-inspect-H080-sync657-saved-652-models-and-W-step-scale/output/H080_sync657_actual_622_saved_models_and_same_ray_comparison.json',
                     '96234785d0e7c067ec0d64776e2fe43576bb57d8e96cdf9a8e2dcc6a62a41285']
POLICY = dict(schema=POLICY_SCHEMA, proposal=RAY, solver=SOLVER, prior_wrapper=PREVIOUS,
              initialization=INITIALIZE, local_scale='Permit a single radius initialization at the first unstored direction from three aligned accepted TOTAL secants',
              supporting_observation=BASIS_OBSERVATION, radius_cap_in_original_652_norm=True,
              boundary='Unstored directions only, after every retained direction including any pending trial',
              method='Solve 2bc at incoming R; compare greater model decrease on the same ray within the selected radius',
              shift_role='The recorded shift belongs only to original_shifted_delta, not the rescaled candidate',
              actual_acceptance='Unchanged original paired-work Armijo and pose checks',
              rule_if_ineligible='Retain the original step', original_radius_feedback_preserved=True)


def inherited_directions(registration,prior):
    # The complete signed continuation inventory is also verified by the numerical delegate.
    folder = Path(registration['continued'][0]).parent
    table = []
    for name,n,digest in prior['inventory_pages']:
        check(Path(name).name == name and 0 < n < 100000,'Unsafe continuation page')
        body = signed([(folder/name).as_posix(),digest])
        page = json.loads(body)
        check(len(body)==n and page['schema']==delegate.SCHEMA+'/inventory-page',
              'Different continuation page')
        table.extend(page['members'])
    check(table==sorted(table) and len({r[0] for r in table})==len(table)==prior['members'] and
          sha256(encoded(table)).hexdigest()==prior['inventory_sha256'],'Different complete prior inventory')
    saved = {}
    for ref in table:
        path = Path(ref[0])
        if path.parts[:2]==('saved_basis_positive32_epoch','surface_search') and path.name=='direction.npz':
            check(len(path.parts)==4 and str(int(path.parts[2]))==path.parts[2],'Unexpected direction path')
            saved[int(path.parts[2])] = ref
    ids = sorted(saved)
    count = prior['accepted_count']
    check(count>=52 and ids and ids==list(range(48,ids[-1]+1)) and ids[-1]>=52 and
          ids[-1] in (count-1,count),'Different retained or pending direction boundary')
    wrapper = prior['execution_wrapper']['entry']
    if wrapper==PREVIOUS:
        check('same_ray_epoch' not in prior,'Unexpected renewal of an existing search policy')
        first = ids[-1]+1
    else:
        old = prior['same_ray_epoch']
        first = old['first_eligible_index']
        check(wrapper==self_ref() and old['policy']==POLICY and
              type(first) is int and 53<=first<=ids[-1]+1,'Different inherited search policy')
    return saved,dict(policy=POLICY,first_eligible_index=first,
                      first_unstored_index=ids[-1]+1,prior_execution=wrapper,
                      prior_receipt=registration['continued'],prior_inventory=prior['inventory_sha256'],
                      retained_direction_references_sha256=sha256(encoded([saved[i] for i in ids])).hexdigest(),
                      last_retained_direction=saved[ids[-1]])


def ray_origin(proof):
    return dict(entry=proof['entry'], request=proof['request'], execution=proof['execution'],
                policy=POLICY_SCHEMA, helper=RAY, boundary=proof['same_ray_epoch']['first_unstored_index'])


@contextmanager
def same_ray_context(epoch,proof):
    # The new direction and its scale share one atomic journal. Existing directions
    # stay on the previous read branch with their own committed radius.
    core = delegate.module(SOLVER)
    ray = delegate.module(RAY)
    native = epoch.inner.native
    build = native.native_method
    prior_solver = epoch.solver
    check(core.DIRECTION==ray.DIRECTION and delegate.CORE==SOLVER and
          prior_solver.__func__ is core.Epoch.solver,'Different original numerical solver')
    who = ray_origin(proof)
    first = proof['same_ray_epoch']['first_eligible_index']
    initialization = delegate.module(INITIALIZE)
    old_radius = epoch.before_direction
    def get(name):
        return (epoch.root/delegate.safe(name)).read_bytes()
    def retained_radius(i,x,d,v,h,radius):
        prior = old_radius(i,x,d,v,h,radius)
        # Only a resumed, already committed first proposal can have a local
        # radius different from the incoming accepted-state radius. Never
        # compute another proposal or replace any accepted field here.
        where = 'surface_search/'+str(i)+'/direction.npz'
        if i!=first or not (epoch.root/where).exists():
            return prior
        meta,a = initialization.named(get(where))
        tag = meta['same_ray_proposal']
        setup = tag['local_initialization']
        check(setup is not None and setup['i']==first and setup['rule']==initialization.RULE and
              setup['previous_radius']==prior and setup['selected_radius']==meta['radius'] and
              setup['current_base_delta']==core.raw(a['original_shifted_delta']) and
              tag['selection']['radius']==meta['radius'] and meta['i']==i and
              meta['x']==core.raw(x) and meta['d']==core.raw(d) and meta['g']==core.raw(v[1]),
              'Changed committed first-direction radius or input')
        return setup['selected_radius']
    def compare(owner,h,g,initial,shift):
        check(owner['i'] >= who['boundary'] and owner['i']==epoch.coupled['i'] and
              owner['g']==core.raw(g) and owner['plan']==REQUEST[1],
              'Cannot replace an inherited direction')
        incoming = owner['radius']
        candidate,row = ray.proposal(h,g,initial,shift,incoming)
        setup = None
        if owner['i']==first:
            setup = initialization.initialize(get,first,owner['plan'],initial,incoming,row,epoch.policy)
            if setup['enlarged']:
                owner['radius'] = setup['selected_radius']
                candidate,row = ray.proposal(h,g,initial,shift,owner['radius'])
        return candidate,dict(issuer=who,selection=row,shift_role=POLICY['shift_role'],
                              original_solve_radius=incoming,local_initialization=setup)
    def ordered(path,name,edits,scope):
        check(Path(path).resolve()==(BASE/core.SEARCH[0]).resolve() and name=='solve' and
              scope['epoch'] is epoch and 'compare_ray' not in scope,'Different saved-search entry')
        signed(core.SEARCH)
        step = '            delta,shift=direction(h,v[1],radius)'
        save_old = ('journal.write_arrays(path,dict(owner,shift=float(shift),'
                    'positive32_coupled_model=epoch.model(owner,h,delta,shift)),x=x,d=d,g=v[1],delta=delta)')
        save_new = ('journal.write_arrays(path,dict(owner,shift=float(shift),'
                    'positive32_coupled_model=epoch.model(owner,h,delta,shift),'
                    'same_ray_proposal=ray_proof),x=x,d=d,g=v[1],delta=delta,'
                    'original_shifted_delta=original_shifted_delta)')
        extra = [(step,'            original_shifted_delta,shift=direction(h,v[1],radius)\n'
                       '            delta,ray_proof=compare_ray(owner,h,v[1],original_shifted_delta,shift)'),
                 (save_old,save_new)]
        # The old journal writes all five arrays with a single immutable direction
        # metadata payload and atomic replace. No separately committed ray choice.
        return build(path,name,list(edits)+extra,dict(scope,compare_ray=compare))
    def configured_solver():
        with patch.object(native,'native_method',ordered):
            return prior_solver()
    with (patch.object(epoch,'solver',configured_solver),
          patch.object(epoch,'before_direction',retained_radius)):
        yield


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
    check(registration['direction_policy']==POLICY and delegate.CORE==SOLVER,'Different registered shifted-ray policy')
    for source in (REQUEST, READER, PAIR, RAY, SOLVER, PREVIOUS, BASIS_OBSERVATION, INITIALIZE):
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



def load_previous_inventory(grid,ref):
    """Restore only the three signed page bodies of the last completed continuation."""
    expected=["results/runs/48568366750/extension-1-read-H080-sync657-measured-search-and-original-dot-product-checks/output/restore_H080_sync657_saved_basis_positive32_epoch.json","1658142bed75f6ad1e7da2209d6b19f3cc9eec92fbc985b3bd2aea742ade7846"]
    if ref!=expected:
        return
    from zipfile import ZipFile
    import read_H080_sync657_decision_dot_products_from_registered_uniform_archive_4f20805d as delivery
    check(module_ref(delivery)==["scripts/read_H080_sync657_decision_dot_products_from_registered_uniform_archive_4f20805d.py","1ebbcdbe46fd29804d71d0748699ca0482892424d699c69fb31bbb94e1862375"],'Different archived page access')
    request=json.loads(signed(["parameters/read_H080_sync657_decision_dot_products_from_registered_uniform_archive_4f20805d.json","e9709e7a1707bf72a57c5e326abf902035bdc409cf9a0174f05a775773cdf55c"]))
    prior=json.loads(signed(expected))
    here=(BASE/ref[0]).parent
    pages=prior['inventory_pages']
    check(len(pages)==3 and all(Path(k).name==k and k.startswith('H080_657_saved_basis32_inventory_')
               for k,n,h in pages),'Different inventory registration')
    if not all((here/k).is_file() for k,n,h in pages):
        with ZipFile(delivery.fetch(request,grid)) as pack:
            check(len(set(pack.namelist()))==len(pack.namelist()) and
                  pack.read(delivery.RESTORE)==signed(expected) and
                  delivery.member(pack,prior['readback'])==signed(["results/runs/48568366750/extension-1-read-H080-sync657-measured-search-and-original-dot-product-checks/output/actual_H080_sync657_saved_basis_positive32_epoch.json","c3c3807214af113648ef9f665b4a1ca23c28a999fa792cd6b1089bebd51e098b"]),
                  'Different native search summary')
            for item in pages:
                delivery.transport.write_exact(here/item[0],delivery.member(pack,item))
    for k,n,h in pages:
        check(len(signed([(Path(ref[0]).parent/k).as_posix(),h]))==n,'Different inventory length')


def run(args):
    ref = [args.plan.resolve().relative_to(BASE).as_posix(), args.plan_sha256]
    registration, original, prior = registered_request(ref)
    check((args.tile_rings, args.minutes, args.kernel_cache_mib) == (4, 270., 0.),
          'Different original numerical runtime arguments')
    load_previous_inventory(args.grid_dir,registration['continued'])
    _, boundary = inherited_directions(registration,prior)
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
        numerical_owner_unchanged=True, current_and_pending_work_relabelled=False,
        new_proposal_owner=self_ref(), same_ray_epoch=boundary)
    args.out.mkdir(parents=True, exist_ok=True)
    save(args.out / origin_name(execution), evidence, immutable=True)
    child = copy(args)
    child.plan = BASE / REQUEST[0]
    child.plan_sha256 = REQUEST[1]
    child.resume = BASE / registration['continued'][0]
    child.resume_sha256 = registration['continued'][1]
    scope = dict(delegate.run.__globals__,same_ray_context=same_ray_context,ray_evidence=evidence,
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
