"""Restore the signed original 639-coordinate face in isolated frozen-matrix diagnostics."""
import argparse
from contextlib import ExitStack
from copy import copy, deepcopy
from hashlib import sha256
import importlib
import inspect
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import traceback
from types import FunctionType
from unittest.mock import patch

# Captured before importing the old reader or any numerical module.
WORKFLOW_ENV = dict(os.environ)
BASE = Path(__file__).resolve().parents[1]
SCHEMA = 'q151-isolated-signed-old-face-projection-preflight-v1'
RECEIPT = 'q151-isolated-frozen-projection-process-v1'
OUT = 'H080_signed_i12_direction_and_isolated_projected_shell_model_preflight.json'
HOOK = '_q151_signed_original_639_face_for_projection_preflight'
FACE_LINES = ("    level=read_level(sh,[('loaded',18,stats,x,d)],48,512)[0]\n"
              "    face=dict(grid=[48,512],envelope=envelope(level),coordinates=level['extrema'])\n")


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def signed_bytes(ref, size):
    path = BASE / ref[0]
    data = path.read_bytes()
    check(len(data) == size and sha256(data).hexdigest() == ref[1],
          'Different signed diagnostic input ' + ref[0])
    return data


def save(path, value):
    data = (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode()
    check(len(data) < 95000, 'Diagnostic receipt exceeds limit')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def configuration(a):
    check(a.plan and a.plan_sha256 and a.out and a.grid_dir and a.cache,
          'Missing signed wrapper plan or paths')
    check(digest(a.plan) == a.plan_sha256, 'Different wrapper plan')
    q = json.loads(a.plan.read_bytes())
    check(q['schema'] == SCHEMA and 60 <= q['role_timeout_seconds'] <= 1800,
          'Different bounded isolated diagnostic contract')
    for key in ('legacy_script', 'legacy_plan', 'upstream', 'original_face'):
        signed_bytes(q[key], q[key + '_bytes'])
    return q


def legacy_reader(q):
    path = BASE / q['legacy_script'][0]
    module = importlib.import_module(path.stem)
    check(Path(module.__file__).resolve() == path.resolve() and module.BASE.resolve() == BASE,
          'Different original diagnostic module')
    return module


def child(a, q, legacy):
    # This function runs in a new interpreter with its environment already supplied.
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    old_plan = json.loads(signed_bytes(q['legacy_plan'], q['legacy_plan_bytes']))
    face_report = json.loads(signed_bytes(q['original_face'], q['original_face_bytes']))
    for name, signature in legacy.SOURCES.items():
        check(digest(BASE / 'scripts' / (name + '.py')) == signature, 'Changed source ' + name)
    fine = importlib.import_module(legacy.FINE)
    native = importlib.import_module(legacy.NATIVE)
    check(native.physical is importlib.import_module(legacy.REPLAY), 'Different replay module')
    upstream_path = BASE / q['upstream'][0]
    upstream = importlib.import_module(upstream_path.stem)
    check(Path(upstream.__file__).resolve() == upstream_path.resolve(), 'Different upstream producer module')
    target = old_plan['old_hashes_in_key_order']
    ref = old_plan['request_' + a.role]
    original = upstream.local_response
    text = inspect.getsource(original)
    check(text.count(FACE_LINES) == 1 and original.__closure__ is None and
          HOOK not in original.__globals__, 'Different original face callback')
    audit = dict(signed_face=q['original_face'], received_report_verified=False, cache_uses=0,
                 new_face_samples=0, original_peak_windows_preserved=True)

    def cached_face(p, state, x, d, ctrl, identity):
        original_field = face_report['original_639']
        current = dict(x_sha256=native.raw(x), d_sha256=native.raw(d),
                       operator_identity=ctrl.operator_identity)
        check(audit['received_report_verified'] and all(
              current[k] == original_field[k] for k in current),
              'Different field or operator for the signed original 639 face')
        face = face_report['original_face']
        origin = dict(index=18, theta_deg=90., endpoint=state['endpoint'],
                      parent=state['source_predecessor'], model=identity,
                      original_step_sha256=p['source_step'],
                      original_639_operator=ctrl.operator_identity)
        check(face['grid'] == [48, 512] and len(face['envelope']) == 11 and
              len(face['coordinates']) == 6 and origin == face_report['origin'],
              'Different original face grid, extrema or physical owner')
        audit.update(cache_uses=audit['cache_uses'] + 1, original_639=current, origin=origin)
        return deepcopy(face)

    def checked_compliant(args, p, report):
        check(p['received'] == q['original_face'] and report == face_report and
              p['producer'] == q['upstream'] and
              report['originating_windows']['accepted_windows'] == p['sites'] and len(p['sites']) == 4,
              'Different signed replay report or original four material windows')
        audit['received_report_verified'] = True
        return original_compliant(args, p, report)

    replacement_text = text.replace(FACE_LINES, '    face=' + HOOK + '(p,state,x,d,ctrl,identity)\n')
    namespace = dict(original.__globals__)
    exec(compile(replacement_text, original.__code__.co_filename + '::signed_face_preflight', 'exec'),
         namespace)
    # Keep the live module globals: REPLAY subsequently patches this module's correct().
    compiled = namespace[original.__name__]
    replacement = FunctionType(compiled.__code__, original.__globals__, original.__name__,
                               original.__defaults__, original.__closure__)
    replacement.__kwdefaults__ = original.__kwdefaults__
    replacement.__module__ = original.__module__
    replacement.__qualname__ = original.__qualname__
    original_compliant = native.physical.compliant
    row = {}
    a.plan, a.plan_sha256 = BASE / q['legacy_plan'][0], q['legacy_plan'][1]
    a.tile_rings, a.kernel_cache_mib, a.minutes = 4, 0., 270.
    try:
        with ExitStack() as stack:
            stack.enter_context(patch.object(upstream, HOOK, cached_face, create=True))
            stack.enter_context(patch.object(upstream, 'local_response', replacement))
            stack.enter_context(patch.object(native.physical, 'compliant', checked_compliant))
            legacy.capture(a, a.role, ref, native, fine, row, target)
    except (legacy.Blocked, Exception) as exc:
        row.update(status='blocked', error=type(exc).__name__, reason=str(exc),
                   trace=traceback.format_exc()[-3000:])
    row['signed_original_face_replay'] = audit
    fields = (*legacy.THREADS, 'OPENBLAS_CORETYPE', 'NPY_DISABLE_CPU_FEATURES')
    document = dict(schema=RECEIPT, role=a.role, request=ref, target=target,
                    environment_before_numerical_import={k: WORKFLOW_ENV.get(k) for k in fields},
                    row=row)
    save(a.out / (a.role + '_isolated_frame_capture.json'), document)


def copy_attachment(item, source, destination):
    name = item['file']
    check(isinstance(name, str) and Path(name).name == name and name not in ('.', '..'),
          'Invalid diagnostic attachment name')
    before, after = source / name, destination / name
    check(before.is_file() and before.stat().st_size == item['bytes'] and digest(before) == item['sha256'],
          'Different isolated diagnostic attachment ' + name)
    if after.exists():
        check(after.stat().st_size == item['bytes'] and digest(after) == item['sha256'],
              'Different pre-existing diagnostic attachment ' + name)
    else:
        shutil.copyfile(before, after)
    check(after.stat().st_size == item['bytes'] and digest(after) == item['sha256'],
          'Different copied diagnostic attachment ' + name)


def run(a, q, legacy):
    wrapper_plan, wrapper_hash = a.plan.resolve(), a.plan_sha256
    outer = copy(a)
    outer.plan, outer.plan_sha256 = BASE / q['legacy_plan'][0], q['legacy_plan'][1]

    def isolated_capture(args, role, ref, native, fine, out, target):
        work = args.grid_dir / ('isolated_' + role)
        work.mkdir(parents=True, exist_ok=False)
        grid, folder = work / 'grid', work / 'out'
        grid.mkdir()
        folder.mkdir()
        command = [sys.executable, str(Path(__file__).resolve()),
                   '--plan', str(wrapper_plan), '--plan-sha256', wrapper_hash,
                   '--cache', str(args.cache.resolve()), '--grid-dir', str(grid.resolve()),
                   '--out', str(folder.resolve()), '--role', role]
        try:
            proc = subprocess.run(command, env=dict(WORKFLOW_ENV), capture_output=True, text=True,
                                  timeout=q['role_timeout_seconds'])
        except subprocess.TimeoutExpired:
            raise legacy.Blocked('Isolated ' + role + ' frame diagnostic timed out') from None
        if proc.returncode:
            raise legacy.Blocked('Isolated ' + role + ' process exited ' + str(proc.returncode) +
                                 ': ' + proc.stderr[-1200:])
        receipt = folder / (role + '_isolated_frame_capture.json')
        check(receipt.is_file() and receipt.stat().st_size < 95000, 'Missing isolated frame receipt')
        value = json.loads(receipt.read_bytes())
        check(value['schema'] == RECEIPT and value['role'] == role and value['request'] == ref and
              value['target'] == target, 'Different isolated frame request or target')
        row = value['row']
        check(row['status'] in ('captured', 'blocked'), 'Unexpected isolated frame status')
        if row['status'] == 'captured':
            check(len(row['actual']) == 4 and row['matches_432'] == (row['actual'] == target) and
                  row['signed_original_face_replay']['received_report_verified'] and
                  row['signed_original_face_replay']['cache_uses'] == 1,
                  'Different captured model comparison or face replay')
            check('hit' not in row or row['matches_432'], 'Projection saved without all four exact hashes')
            copy_attachment(row['input'], folder, args.out)
            if 'hit' in row:
                copy_attachment(row['hit'], folder, args.out)
        record = dict(file=receipt.name, bytes=receipt.stat().st_size, sha256=digest(receipt))
        copy_attachment(record, folder, args.out)
        out.update(row)
        out['isolated_process'] = dict(receipt=record, exit_code=proc.returncode,
            environment_before_numerical_import=value['environment_before_numerical_import'],
            inherited_workflow_environment=True)

    # Only diagnostic dispatch/output changes; the old direction, guards, products and profiles remain.
    with patch.object(legacy, 'capture', isolated_capture), patch.object(legacy, 'OUT', OUT):
        legacy.run(outer)
    dest = a.out / OUT
    doc = json.loads(dest.read_bytes())
    doc['isolated_signed_face_wrapper'] = dict(schema=SCHEMA,
        wrapper_plan=dict(file=str(wrapper_plan.relative_to(BASE)), sha256=wrapper_hash),
        legacy_script=q['legacy_script'], legacy_plan=q['legacy_plan'], upstream=q['upstream'],
        original_face=q['original_face'], original_face_bytes=q['original_face_bytes'],
        source_commits=q['source_commits'], role_processes='one fresh interpreter per original request',
        face_policy='Use only the exact signed original 639-field 48x512 face and preserve original windows.',
        success_policy='The unchanged original four matrix hashes must all match exactly.',
        old_reader_guards_preserved=True)
    save(dest, doc)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'out', 'cache', 'grid-dir'):
        parser.add_argument('--' + key, type=Path)
    parser.add_argument('--plan-sha256')
    parser.add_argument('--role', choices=('432', '446'))
    args = parser.parse_args()
    config = configuration(args)
    original_reader = legacy_reader(config)
    if args.role:
        child(args, config, original_reader)
    else:
        run(args, config, original_reader)
