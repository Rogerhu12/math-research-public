"""Continue the single-field H060 measurement using a separately registered primary replay."""
import argparse
from hashlib import sha256
import importlib
import inspect
import json
import os
from pathlib import Path
import sys
import traceback
from types import FunctionType
from zipfile import ZipFile

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
CORE = 'contact_H060_fixed_free80_finish_the_independent_rules_on_the_committed_8192_field_4f20805d'
READBACK = 'read_H060_fixed_free80_original_contact_anchor_sequence_and_projected_force_4f20805d'
CORE_SHA = 'b1cdb0aa6f95121a0f68495584ec9bb3c408b9a92555bb7f7e0135850113e8e1'
CORE_PLAN_SHA = 'f294eda648416d0a7646fcbab439ec4146d15844d64d13b1e209f6131b67ed56'
READBACK_SHA = '3ac3c2f0de74b4bb945dde6a08b6bb97ff1c9313ec88668d0b5a7a2a488599b5'
SCHEMA = 'q151-H060-single-field-replay-after-458-v1'
OUTER = 'H060_committed_field_replay_producer.json'
VERIFIED = 'H060_original_primary_check_after_measured_replay.json'
STOP = 'H060_committed_field_replay_stop.json'


def check(value, message):
    if not value:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def read(ref):
    path, expected = ref
    data = (BASE / path).read_bytes()
    check(digest(data) == expected, 'Different signed source ' + path)
    return data


def document(ref):
    return json.loads(read(ref))


def registered_module(name, sha):
    module = importlib.import_module(name)
    path = HERE.with_name(name + '.py')
    check(Path(module.__file__).resolve() == path and digest(path.read_bytes()) == sha,
          'Different registered code ' + name)
    return module


def checked_request(ref):
    q = document(ref)
    replay = q['replay_458']
    check(replay['schema'] == SCHEMA and replay['core'] == ['scripts/' + CORE + '.py', CORE_SHA]
          and replay['core_plan'] == ['parameters/' + CORE + '.json', CORE_PLAN_SHA]
          and replay['diagnostic_worker'] == ['scripts/' + READBACK + '.py', READBACK_SHA],
          'Different replay registration')
    core_plan = document(replay['core_plan'])
    check(core_plan['continued'] is None and
          {k:v for k,v in q.items() if k not in ('continued','replay_458')} ==
          {k:v for k,v in core_plan.items() if k != 'continued'},
          'Different accepted source, field or physical request')
    read(replay['diagnostic_worker'])
    return q


def registration(ref):
    q = checked_request(ref)
    path = Path(ref[0])
    relative = str(path.with_name(path.stem + '_job.json'))
    source = (BASE / relative).read_bytes()
    job = json.loads(source)
    expected = ['--plan','{task}/' + ref[0],'--plan-sha256',ref[1],
                '--cache','{cache}','--grid-dir','{grid}','--out','{out}','--minutes','270']
    check(job['script'] == HERE.name and job['args'] == expected,
          'Different physical job or complete arguments')
    replay = q['replay_458']
    return dict(schema=SCHEMA, entry=[str(HERE.relative_to(BASE)),digest(HERE.read_bytes())],
                request=ref, job=[relative,digest(source)], case=job['name'],
                core=replay['core'], core_plan=replay['core_plan'],
                diagnostic_worker=replay['diagnostic_worker'], diagnostic=replay['diagnostic'],
                selection=replay['selection'])


def origin(ref,run,source,attempt):
    return dict(registration(ref),run_id=int(run),source_commit=source,run_attempt=int(attempt))


def select_replay(a, native, diagnostic, evidence, selected):
    label='z_x0_x1'
    measured=evidence['sequences'][label]['uninstrumented']
    check(selected==label and evidence['original_check_on']==label and
          evidence['native_sequences_matching_434']==[label] and evidence['original_check']=='passed' and
          evidence['traversals']==0 and evidence['layout_tests']==[] and
          measured['matches_434'] and measured['allowed'] and measured['energy_matches'] and
          measured['projected']==evidence['target'] and
          evidence['new_equilibria']==evidence['new_independent_source_tiles']==evidence['new_surface_samples']==0,
          'Different exact original production replay')

    def warm(folder,proof,seed,origin,contract,high,ctrl,x,d,g,m,q,identity,raw):
        z,x0=diagnostic.original_points(native,folder,proof,seed,origin,contract,raw)
        check(identity==evidence['identity'] and [raw(z[0]),raw(x0[0]),raw(x)]==
              [evidence['z'],evidence['x0'],evidence['x1']] and
              raw(z[1])==raw(x0[1])==raw(d)==m['d'] and raw(g)==m['g'] and
              m['projected']==q['projected_total']==evidence['target'] and high.traversals==0,
              'Different contact anchors, body, field or source')
        for point,travel in (z,x0):
            ctrl.cp.value(point,ctrl.theta,travel,ctrl.p.penalty)
        return z,x0
    return warm


def run(a):
    native = registered_module(CORE,CORE_SHA)
    # Execute the original recorded profile, re-entering this wrapper if it changes the process.
    FunctionType(native.profile.__code__,dict(native.profile.__globals__,HERE=HERE))()
    diagnostic = registered_module(READBACK,READBACK_SHA)
    ref = [str(a.plan.resolve().relative_to(BASE)),a.plan_sha256]
    q = checked_request(ref)
    rec = origin(ref,os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_SHA'],os.environ['GITHUB_RUN_ATTEMPT'])
    cfg = q['replay_458']
    evidence = document(cfg['diagnostic'])
    warm = select_replay(a,native,diagnostic,evidence,cfg['selection'])
    native.put(a.out/OUTER,rec)
    inherited = FunctionType(native.restore.__code__,dict(native.restore.__globals__,HERE=HERE))

    def restore(args, request, baseline, receipt, marker):
        prev = inherited(args,request,baseline,receipt,marker)
        if request['continued']:
            prior = request['continued']; arc = prior['archive']
            with ZipFile(args.grid_dir/'signed_postprocessing_source.zip') as z:
                old = json.loads(z.read(OUTER))
            check(old == origin(prior['request'],arc['run_id'],arc['source_commit'],1) and
                  old['job'] == prior['job'], 'Different continued outer producer')
        return prev

    def record_verified_primary(state,m,identity,high):
        # Reached only after the unmodified four-part original check returns.
        check(high.traversals == 0 and native.digest(a.out/OUTER) == digest(
              (json.dumps(rec,separators=(',',':'),allow_nan=False)+'\n').encode()),
              'Different measured source or outer registration')
        native.put(a.out/VERIFIED,dict(schema=SCHEMA,origin=rec,
            current=[m['x'],m['d'],m['g']],identity=identity,raw_projected=m['projected'],
            orthogonal_residual=state[2]['projected_inf'],potential_J=state[0]/1000,
            primary_source=state[2]['source_rule'],new_8192_material_tiles=high.traversals,
            original_primary_check_passed=True))

    body = inspect.getsource(native.run)
    check(body.count(diagnostic.CALL) == body.count(diagnostic.CHECK) == 1,
          'Changed primary replay boundary')
    # warm() prepares the measured input path; ctrl.read and the complete original guard stay in scope.
    body = body.replace(diagnostic.CALL,
        '                replay_anchors=warm(folder,proof,seed,origin,contract,high,ctrl,x,d,g,m,q,identity,raw)\n'
        + diagnostic.CALL)
    body = body.replace(diagnostic.CHECK,diagnostic.CHECK+'            record_verified_primary(state,m,identity,high)\n')
    scope = dict(native.run.__globals__,HERE=HERE,restore=restore,warm=warm,record_verified_primary=record_verified_primary)
    exec(compile(body,str(HERE)+'::registered_single_field','exec'),scope)
    return scope['run'](a)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    args = parser.parse_args()
    try:
        sys.exit(run(args))
    except Exception as exc:
        out = registered_module(CORE,CORE_SHA)
        out.put(args.out/STOP,dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5000:]))
        raise
