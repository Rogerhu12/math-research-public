"""Resume the original H080 solver with its exactly recovered signed projection."""
import argparse
from contextlib import contextmanager, ExitStack
from copy import copy, deepcopy
from hashlib import sha256
from io import BytesIO
import importlib
import inspect
import json
from pathlib import Path
import textwrap
import traceback
from types import FunctionType
from unittest.mock import patch
from zipfile import ZipFile

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
ENTRY = 'scripts/contact_H080_soft_sync90_resume_the_signed_i12_with_the_exact_recovered_projection_4f20805d.py'
FINE = 'contact_held_surface_curvature_trial_directions_with_the_registered_fine_natural_gram_4f20805d'
INNER = ['scripts/' + FINE + '.py', '184a1ac6161fd9bc39219b08fdd496f4e2269482cf46dccfe111ab4040f40f75']
SCHEMA = 'q151-h080-exact-projection-wrapper-v1'
MARKER_SCHEMA = 'q151-h080-exact-projection-wrapper-origin-v1'
VERIFY_SCHEMA = 'q151-h080-exact-projection-verification-v1'
MARKER = 'exact_projection_wrapper_source_origin.json'
VERIFY = 'exact_projection_wrapper_verified_model_and_original_checkpoint.json'
STOP = 'exact_projection_wrapper_stop.json'
KEYS = ('original_projected_H0', 'retained_shell_block', 'fine_new_block', 'shell_direction_model')
FACE_HOOK = '_q151_exact_projection_signed_original_639_face'
FACE_LINES = ("    level=read_level(sh,[('loaded',18,stats,x,d)],48,512)[0]\n"
              "    face=dict(grid=[48,512],envelope=envelope(level),coordinates=level['extrema'])\n")


def check(value, message):
    if not value:
        raise ValueError(message)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def signed(ref):
    path = BASE / ref[0]
    data = path.read_bytes()
    check(sha256(data).hexdigest() == ref[1], 'Different signed input ' + ref[0])
    return json.loads(data)


def save(path, value):
    data = (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode()
    check(len(data) < 95000, 'Wrapper receipt exceeds limit')
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix('.tmp')
    temp.write_bytes(data)
    temp.replace(path)


def attachment(path):
    return dict(file=path.name, bytes=path.stat().st_size, sha256=digest(path))


def read_plan(ref):
    q = signed(ref)
    check(q['schema'] == SCHEMA and q['wrapper_entry'] == [ENTRY, digest(HERE)] and
          q['inner_worker'] == INNER, 'Different exact-projection wrapper or inner worker')
    check(digest(BASE / INNER[0]) == INNER[1], 'Changed original 425 worker')
    p = signed(q['inner_request'])
    check(p['shape'] == [654, 647, 3] and p['primary'] == 'g5t512_rect8' and
          p['uniform_rule'] == 'g5t512', 'Different H080 physical source or displacement space')
    report = signed(q['projection_diagnostic'])
    contract = signed(q['projection_contract'])
    face = signed(q['face_replay_plan'])
    run = signed(q['projection_run'])
    job = signed(q['projection_job'])
    archive = q['projection_archive']
    check(report['hash_keys'] == list(KEYS) and report['expected_432'] == contract['old_hashes_in_key_order'] and
          report['requests'] == [contract['request_432'], contract['request_446']] and
          report['exact_old_projection_recovered'] is True, 'Different exact original projection report')
    rows = [report['frame_runs'][role] for role in ('432', '446')]
    check(all(r['status'] == 'captured' and r['frame'] == p['frame'] and r['operator'] == p['operator'] for r in rows)
          and rows[0]['input_raw'] == rows[1]['input_raw'], 'Different signed projection inputs or physical frame')
    matching = [t for v in report['profiles'] if v['profile'] == 'Zen_1' for t in v['trials']
                if t['W'] == t['H0'] == 'C' and t['matches_432'] is True]
    check(len(matching) == 1 and matching[0]['actual'] == report['expected_432'] and
          matching[0]['hit'] == q['projection_member'], 'Different actual four-hash recovery')
    check(run['run_id'] == str(archive['run_id']) and run['source_sha'] == archive['source_commit'] and
          run['job'] == job and run['solver_step'] == 'success' and
          archive['archive_name'] == 'q151-extension-' + str(archive['run_id']) + '-1-' + job['name'] and
          job['args'][:4] == ['--plan', '{task}/' + q['face_replay_plan'][0], '--plan-sha256', q['face_replay_plan'][1]],
          'Different real projection execution or job')
    witness = report['isolated_signed_face_wrapper']
    check(witness['wrapper_plan'] == dict(file=q['face_replay_plan'][0], sha256=q['face_replay_plan'][1]) and
          witness['legacy_plan'] == q['projection_contract'] and witness['original_face'] == face['original_face'] and
          witness['upstream'] == face['upstream'], 'Different signed face recovery or projection contract')
    check(digest(BASE / 'scripts' / job['script']) == run['script_sha256'], 'Changed actual diagnostic worker')
    member = q['projection_member']
    actual = run['outputs'][member['file']]
    check({k: actual[k] for k in ('bytes', 'sha256')} == {k: member[k] for k in ('bytes', 'sha256')} and
          run['outputs'][Path(q['projection_diagnostic'][0]).name]['sha256'] == q['projection_diagnostic'][1],
          'Different registered diagnostic arrays or report')
    check(actual['npy_raw_payload_sha256']['P.npy'] == report['expected_432'][0] and
          actual['npy_raw_payload_sha256']['H.npy'] == report['expected_432'][-1],
          'Different signed recovered P or symmetric model')
    return q


def expected_marker(ref, fine):
    q = read_plan(ref)
    return dict(schema=MARKER_SCHEMA, entry=q['wrapper_entry'], plan=ref,
                inner_worker=q['inner_worker'], inner_request=q['inner_request'],
                inner_marker=fine.origin(signed(q['inner_request'])),
                projection_diagnostic=q['projection_diagnostic'], projection_archive=q['projection_archive'],
                projection_member=q['projection_member'], face_replay_plan=q['face_replay_plan'])


def validate_outer_producer(producer, receipt, job=None):
    """Validate the actual outer job; return its actual inner request body."""
    fine = importlib.import_module(FINE)
    q = read_plan(producer['physical_request'])
    actual_job = signed(producer['physical_job']) if job is None else job
    wrapper = receipt['exact_projection_wrapper']
    marker = expected_marker(producer['physical_request'], fine)
    check(wrapper['marker'] == marker and wrapper['marker_source']['file'] == MARKER and
          wrapper['verification_source']['file'] == VERIFY, 'Different actual wrapper marker or verification source')
    marker_bytes = (json.dumps(marker, separators=(',', ':'), allow_nan=False) + '\n').encode()
    check(wrapper['marker_source']['bytes'] == len(marker_bytes) and
          wrapper['marker_source']['sha256'] == sha256(marker_bytes).hexdigest(), 'Different outer marker bytes')
    v = wrapper['verification']
    verification_bytes = (json.dumps(v, separators=(',', ':'), allow_nan=False) + '\n').encode()
    check(wrapper['verification_source']['bytes'] == len(verification_bytes) and
          wrapper['verification_source']['sha256'] == sha256(verification_bytes).hexdigest(),
          'Different verified checkpoint receipt bytes')
    report = signed(q['projection_diagnostic'])
    check(v['schema'] == VERIFY_SCHEMA and v['marker_sha256'] == wrapper['marker_source']['sha256'] and
          v['model_verified'] is True and v['original_verify_current_passed'] is True and
          v['hash_keys'] == list(KEYS) and v['expected'] == v['actual'] == report['expected_432'] and
          v['input_raw'] == report['frame_runs']['432']['input_raw'] and
          v['checkpoint']['initial_model'] == report['expected_432'][-1],
          'Original 425 model or checkpoint verification did not actually complete')
    check(actual_job['script'] == Path(q['wrapper_entry'][0]).name and
          actual_job['args'][:4] == ['--plan', '{task}/' + producer['physical_request'][0],
                                     '--plan-sha256', producer['physical_request'][1]],
          'Different real outer wrapper job')
    check(receipt['fine_gram_origin'] == marker['inner_marker'] and
          producer['original_source_members_verified'] is True, 'Different unchanged inner 425 origin')
    return signed(q['inner_request'])


def provenance_constructor(fine):
    """Adapt only real producer/inner-request provenance for later wrapper archives."""
    original = inspect.getsource(fine.Continuation.__init__)
    first = "body=signed(producer['physical_request'])"
    second = ("ownjob['script']==Path(__file__).name and ownjob['args'][:4]==['--request',\n"
              "                  '{task}/'+producer['physical_request'][0],'--request-sha256',producer['physical_request'][1]]")
    check(original.count(first) == original.count(second) == 1, 'Different original producer clauses')

    def producer_body(producer, receipt):
        if 'exact_projection_wrapper' in receipt:
            return validate_outer_producer(producer, receipt)
        return fine.signed(producer['physical_request'])

    def producer_job(producer, receipt, job):
        if 'exact_projection_wrapper' in receipt:
            validate_outer_producer(producer, receipt, job)
            return True
        return (job['script'] == Path(fine.__file__).name and
                job['args'][:4] == ['--request', '{task}/' + producer['physical_request'][0],
                                   '--request-sha256', producer['physical_request'][1]])

    body = original.replace(first, 'body=actual_producer_body(producer,r)').replace(
        second, 'actual_producer_job(producer,r,ownjob)')
    scope = dict(fine.__dict__, actual_producer_body=producer_body, actual_producer_job=producer_job)
    exec(compile(textwrap.dedent(body), str(HERE) + '::actual_outer_provenance', 'exec'), scope)
    return scope['__init__']


def load_projection(a, q, native):
    import numpy as np
    report = signed(q['projection_diagnostic'])
    spec = q['projection_archive']
    pack = a.grid_dir / 'signed_453_exact_projection.zip'
    native.physical.download(spec, pack)
    check(pack.stat().st_size == spec['archive_bytes'] and digest(pack) == spec['archive_sha256'],
          'Different signed projection archive')
    member = q['projection_member']
    with ZipFile(pack) as z:
        check(len(z.namelist()) == len(set(z.namelist())), 'Duplicate projection archive member')
        witness = z.read(Path(q['projection_diagnostic'][0]).name)
        check(sha256(witness).hexdigest() == q['projection_diagnostic'][1] and json.loads(witness) == report,
              'Different archived projection diagnostic')
        check(z.getinfo(member['file']).file_size == member['bytes'], 'Different projection member size')
        data = z.read(member['file'])
        check(sha256(data).hexdigest() == member['sha256'], 'Different projection member bytes')
    with np.load(BytesIO(data), allow_pickle=False) as f:
        check(set(f.files) == {'P', 'H', 'native_H_before_symmetry'}, 'Different projection array schema')
        P, H, original = (f[k].copy() for k in ('P', 'H', 'native_H_before_symmetry'))
    target = report['expected_432']
    check(P.shape == H.shape == original.shape == (647, 647) and
          all(np.isfinite(v).all() for v in (P, H, original)) and
          [native.raw(P), native.raw(original[:-3, :-3]), native.raw(original[-3:, -3:]),
           native.raw((original + original.T) / 2)] == target and native.raw(H) == target[-1],
          'Different exact recovered four-matrix identities')
    run = signed(q['projection_run'])
    check(native.raw(original) == run['outputs'][member['file']]['npy_raw_payload_sha256']['native_H_before_symmetry.npy'],
          'Different exact unsymmetrized returned model')
    P.setflags(write=False)
    H.setflags(write=False)
    original.setflags(write=False)
    return P, H, original, report


@contextmanager
def signed_original_face(q, native, verification, write_verification):
    config = signed(q['face_replay_plan'])
    ref = config['upstream']
    check(digest(BASE / ref[0]) == ref[1], 'Changed original 639-field producer')
    upstream = importlib.import_module(Path(ref[0]).stem)
    face_ref = config['original_face']
    check((BASE / face_ref[0]).stat().st_size == config['original_face_bytes'], 'Different original face receipt size')
    face_report = signed(face_ref)
    original = upstream.local_response
    source = inspect.getsource(original)
    check(source.count(FACE_LINES) == 1 and original.__closure__ is None and FACE_HOOK not in original.__globals__,
          'Different exact original face callback')
    audit = dict(signed_face=face_ref, received_report_verified=False, cache_uses=0,
                 new_face_samples=0, original_peak_windows_preserved=True)
    verification['original_face_replay'] = audit

    def cached_face(p, state, x, d, ctrl, identity):
        current = dict(x_sha256=native.raw(x), d_sha256=native.raw(d), operator_identity=ctrl.operator_identity)
        face = face_report['original_face']
        origin = dict(index=18, theta_deg=90., endpoint=state['endpoint'], parent=state['source_predecessor'],
                      model=identity, original_step_sha256=p['source_step'], original_639_operator=ctrl.operator_identity)
        check(audit['received_report_verified'] and all(current[k] == face_report['original_639'][k] for k in current) and
              face['grid'] == [48, 512] and len(face['envelope']) == 11 and len(face['coordinates']) == 6 and
              origin == face_report['origin'], 'Different exact original face field, grid or owner')
        audit.update(cache_uses=audit['cache_uses'] + 1, original_639=current, origin=origin)
        write_verification()
        return deepcopy(face)

    original_compliant = native.physical.compliant

    def compliant(args, p, report):
        check(p['received'] == face_ref and report == face_report and p['producer'] == ref and
              report['originating_windows']['accepted_windows'] == p['sites'] and len(p['sites']) == 4,
              'Different signed original report or material windows')
        audit['received_report_verified'] = True
        return original_compliant(args, p, report)

    source = source.replace(FACE_LINES, '    face=' + FACE_HOOK + '(p,state,x,d,ctrl,identity)\n')
    namespace = dict(original.__globals__)
    exec(compile(source, original.__code__.co_filename + '::signed_639_face', 'exec'), namespace)
    compiled = namespace[original.__name__]
    replacement = FunctionType(compiled.__code__, original.__globals__, original.__name__,
                               original.__defaults__, original.__closure__)
    replacement.__kwdefaults__ = original.__kwdefaults__
    with ExitStack() as stack:
        stack.enter_context(patch.object(upstream, FACE_HOOK, cached_face, create=True))
        stack.enter_context(patch.object(upstream, 'local_response', replacement))
        stack.enter_context(patch.object(native.physical, 'compliant', compliant))
        yield


def run(a):
    reference = [str(a.plan.resolve().relative_to(BASE)), a.plan_sha256]
    q = read_plan(reference)
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    fine = importlib.import_module(FINE)
    p = signed(q['inner_request'])
    native = importlib.import_module(Path(p['original_entry'][0]).stem)
    check(digest(BASE / p['original_entry'][0]) == p['original_entry'][1], 'Changed physical native entry')
    marker = expected_marker(reference, fine)
    save(a.out / MARKER, marker)
    verification = dict(schema=VERIFY_SCHEMA, marker_sha256=digest(a.out / MARKER),
                        model_verified=False, original_verify_current_passed=False,
                        hash_keys=list(KEYS), expected=None, actual=None, input_raw=None, checkpoint=None)

    def write_verification():
        save(a.out / VERIFY, verification)

    write_verification()
    P, Hsym, Hnative, report = load_projection(a, q, native)
    target = report['expected_432']
    required_inputs = report['frame_runs']['432']['input_raw']
    verification['expected'] = target
    verification['projection_member'] = q['projection_member']
    original_model = fine.Continuation.model_matrix
    original_verify = fine.Continuation.verify_current
    owner = []

    def exact_model(self, ctrl, native_projected):
        check(self.p['frame'] == report['frame_runs']['432']['frame'] and self.p['operator'] == report['frame_runs']['432']['operator'] and
              native.raw(ctrl.W) == required_inputs['W'] and native.raw(ctrl.shell._reference) == required_inputs['H0'],
              'Different actual frame inputs for recovered P')
        # Run the unchanged original validator and builder, supplying P (never Hsym).
        H = original_model(self, ctrl, P)
        actual = [self.model[k] for k in KEYS]
        inputs = dict(W=native.raw(ctrl.W), H0=native.raw(ctrl.shell._reference),
                      local=self.model['local']['raw'], gram=self.model['gram']['raw'])
        check(inputs == required_inputs and actual == target and native.raw(H) == native.raw(Hnative) and
              native.raw((H + H.T) / 2) == native.raw(Hsym), 'Different original model from exact P and signed Gram inputs')
        owner[:] = [self]
        verification.update(model_verified=True, actual=actual, input_raw=inputs,
                            current_runtime_projected_product=native.raw(native_projected),
                            actual_returned_unsymmetrized_model=native.raw(H),
                            model_record=attachment(self.a.out / 'fine_natural_gram_direction_model.json'))
        write_verification()
        return H

    def verified_current(self, x, d, v, updates):
        # The original check runs first; failures propagate without a passed marker.
        original_verify(self, x, d, v, updates)
        check(owner == [self] and verification['model_verified'] and [self.model[k] for k in KEYS] == target,
              'Different verified current model owner')
        verification.update(original_verify_current_passed=True,
            checkpoint=dict(point=[native.raw(x), native.raw(d)], force_sha=native.raw(v[1]),
                            accepted_count=len(updates), initial_model=self.model['shell_direction_model']))
        write_verification()

    child = copy(a)
    child.request, child.request_sha256 = BASE / q['inner_request'][0], q['inner_request'][1]
    with ExitStack() as stack:
        stack.enter_context(patch.object(fine.Continuation, '__init__', provenance_constructor(fine)))
        stack.enter_context(patch.object(fine.Continuation, 'model_matrix', exact_model))
        stack.enter_context(patch.object(fine.Continuation, 'verify_current', verified_current))
        stack.enter_context(signed_original_face(q, native, verification, write_verification))
        result = fine.run(child)
    check(verification['model_verified'] and verification['original_verify_current_passed'],
          'Original 425 checkpoint verification was not reached')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'cache', 'grid-dir', 'out'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--tile-rings', type=int, default=4)
    parser.add_argument('--minutes', type=float, default=270.)
    parser.add_argument('--kernel-cache-mib', type=float, default=0.)
    args = parser.parse_args()
    try:
        run(args)
    except Exception as exc:
        args.out.mkdir(parents=True, exist_ok=True)
        save(args.out / STOP, dict(type=type(exc).__name__, error=str(exc), trace=traceback.format_exc()[-6000:]))
        raise
