"""Observe the original H080 free-265 candidate-bank identity at the 472 restore check."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import runpy
import sys
import traceback

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
DISPATCH = {'OPENBLAS_CORETYPE': 'Zen', 'OPENBLAS_NUM_THREADS': '1', 'OMP_NUM_THREADS': '1',
            'MKL_NUM_THREADS': '1', 'BLIS_NUM_THREADS': '1',
            'NPY_DISABLE_CPU_FEATURES': 'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
OUT = 'H080_free265_actual_saved_and_runtime_candidate_identities.json'
DIFFERENT = 'Different material-candidate checkpoint identity'
SCHEMA = 'q151-h080-free265-original-candidate-identity-diagnostic-v1'


def check(ok, why):
    if not ok:
        raise ValueError(why)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def signed(ref):
    path = (BASE / ref[0]).resolve()
    check(path.is_relative_to(BASE), 'Path leaves the engineering directory')
    data = path.read_bytes()
    check(digest(data) == ref[1], 'Different signed input ' + ref[0])
    return data


def identity(path):
    if not path.is_file():
        return None
    data = path.read_bytes()
    return dict(bytes=len(data), sha256=digest(data))


def save(path, record):
    data = (json.dumps(record, separators=(',', ':'), allow_nan=False)+'\n').encode()
    check(len(data) < 60000, 'Unexpectedly large diagnostic receipt')
    temp = path.with_suffix('.tmp')
    temp.write_bytes(data)
    temp.replace(path)


def display(value):
    out = dict(value=value, type=type(value).__name__)
    if isinstance(value, float):
        out['binary64_hex'] = value.hex()
    return out


def difference(old, current):
    if not isinstance(old, dict) or not isinstance(current, dict):
        return [dict(saved=display(old), runtime=display(current))]
    rows = []
    for key in sorted(set(old) | set(current)):
        left, right = key in old, key in current
        if (left != right or old.get(key) != current.get(key) or
                type(old.get(key)) is not type(current.get(key))):
            rows.append(dict(field=key, saved=display(old[key]) if left else dict(missing=True),
                             runtime=display(current[key]) if right else dict(missing=True)))
    return rows


class EndAtBank(BaseException):
    """Stop after the original unpack result or before creating a different bank."""


def run(a):
    q = json.loads(signed([str(a.plan), a.plan_sha256]))
    check(q['schema'] == SCHEMA and q['entry'] == [str(HERE.relative_to(BASE)),digest(HERE.read_bytes())],
          'Different source diagnostic')
    raw_job = signed(q['physical_job'])
    job = json.loads(raw_job)
    physical = BASE / q['physical_entry'][0]
    shared = BASE / q['shared'][0]
    signed(q['physical_entry'])
    signed(q['shared'])
    signed(q['physical_plan'])
    signed(q['physical_resume'])
    baseline = signed(q['prior_readback'])
    failure = signed(q['failed_472_receipt'])
    stop = json.loads(failure)
    check(stop['type'] == 'ValueError' and stop['error'] == DIFFERENT and
          shared.name+'::six_membrane_directions' in stop['trace'] and 'unpack' in stop['trace'],
          'Different original stopped restore')
    old = q['failed_472_archive']
    check([old[k] for k in ('run_id','job_id','source_commit')] == q['execution'] and
          old['archive_name'] == 'q151-extension-'+str(old['run_id'])+'-1-'+job['name'] and
          job['script'] == physical.name and job['args'] == [
              '--plan','{task}/'+q['physical_plan'][0],'--plan-sha256',q['physical_plan'][1],
              '--cache','{cache}','--grid-dir','{grid}','--out','{out}','--minutes','270',
              '--tile-rings','2','--kernel-cache-mib','14000','--resume','{task}/'+q['physical_resume'][0],
              '--resume-sha256',q['physical_resume'][1]],
          'Different original job, physical plan or numerical arguments')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    native = a.grid_dir/'original_472_restore'
    native.mkdir(exist_ok=False)
    grid, out = native/'grid', native/'out'
    grid.mkdir(); out.mkdir()
    rc = a.out/OUT
    candidate, progress = q['candidate'], q['progress']
    bank = (out/candidate[0]).resolve()
    progress_path = out/progress[0]
    record = dict(schema=SCHEMA,diagnostic_entry=q['entry'],diagnostic_plan=[str(a.plan.resolve().relative_to(BASE)),a.plan_sha256],
        original_physical_entry=q['physical_entry'],original_shared_source=q['shared'],original_job=q['physical_job'],
        original_plan=q['physical_plan'],original_resume=q['physical_resume'],original_failure=q['failed_472_receipt'],
        failed_archive_registration=old,failed_archive_read=False,stop_source_bytes=len(failure),
        signed_prior_readback=q['prior_readback'],prior_readback_bytes=len(baseline),original_candidate=candidate,
        original_progress=progress,dispatch={k:os.environ.get(k) for k in DISPATCH},
        search_entered=False,candidate_file_verified=False,unpack_entered=False,original_identity_check='unobserved',
        original_payload_check='unobserved',diagnostic_complete=False)
    save(rc, record)
    check(record['dispatch'] == DISPATCH,'Different original numerical startup environment')
    original_argv = sys.argv[:]
    previous_trace = sys.gettrace()
    shared_file = str(shared.resolve())
    translated = shared_file+'::six_membrane_directions'
    translated_frame = None
    target_frame = None

    def search_event(frame, event, arg):
        # The original code creates group/bank, then tests bank.exists() before
        # it can construct another tangent, candidate or tile. Leave that code intact.
        if event == 'line' and not record['candidate_file_verified'] and 'bank' in frame.f_locals:
            values = frame.f_locals
            actual = Path(values['bank']).resolve()
            record['runtime_search_identity'] = values['key']
            record['runtime_bank'] = actual.relative_to(out.resolve()).as_posix() if actual.is_relative_to(out.resolve()) else actual.name
            record['saved_candidate_bytes'] = identity(bank)
            record['restored_progress'] = identity(progress_path)
            record['prior_progress_bytes_match'] = record['restored_progress'] == dict(bytes=progress[1],sha256=progress[2])
            identified = record['saved_candidate_bytes'] == dict(bytes=candidate[1],sha256=candidate[2])
            if actual != bank or not identified:
                if identified:
                    # A changed parent would cause the live solver to create a different bank.
                    # Read only the archived identity from the verified old member and stop here.
                    with sys.modules['numpy'].load(bank,allow_pickle=False) as archive:
                        saved = json.loads(archive['metadata'].item())['identity']
                    record['saved_identity'] = saved
                    record['differences'] = difference(saved,values['key'])
                record['status'] = 'different_or_missing_registered_bank_before_original_branch'
                save(rc, record)
                raise EndAtBank()
            record['candidate_file_verified'] = True
        if event == 'return' and not record['unpack_entered']:
            record['status']='original_search_returned_before_the_registered_bank'
            save(rc, record)
            raise EndAtBank()
        return search_event

    def unpack_event(frame, event, arg):
        if event == 'exception':
            exc = arg[1]
            if not (isinstance(exc,ValueError) and str(exc)==DIFFERENT):
                return unpack_event
            values = frame.f_locals
            stored, expected = values['meta']['identity'], values['identity']
            record.update(original_identity_check='failed', original_exception=dict(type=type(exc).__name__,error=str(exc)),
                saved_identity=stored,runtime_identity=expected,python_identity_equal=(stored==expected),
                differences=difference(stored,expected),declared_payload_hashes=values['meta']['payload'],
                diagnostic_complete=True,status='original_identity_check_failed')
            save(rc,record)
            # Preserve the original ValueError and traceback, including the original native stop handler.
        elif event == 'return' and arg is not None:
            arrays, meta = arg
            values = frame.f_locals
            saved, expected = meta['identity'], values['identity']
            record.update(original_identity_check='passed',original_payload_check='passed',saved_identity=saved,
                runtime_identity=expected,python_identity_equal=(saved==expected),differences=difference(saved,expected),
                original_payload_hashes=meta['payload'],restored_array_names=sorted(arrays),
                diagnostic_complete=True,status='original_unpack_passed_and_stopped_before_new_trials')
            save(rc,record)
            raise EndAtBank()
        return unpack_event

    def observe(frame, event, arg):
        nonlocal translated_frame, target_frame
        if event != 'call':
            return None
        code = frame.f_code
        if code.co_name == 'search' and code.co_filename == translated:
            if translated_frame is not None:
                record['status']='additional_translated_search_before_capture'
                save(rc,record)
                raise EndAtBank()
            translated_frame = frame
            record['search_entered'] = True
            return search_event
        if code.co_name == 'unpack' and frame.f_back is translated_frame and translated_frame is not None:
            check(code.co_filename == shared_file and Path(frame.f_locals['path']).resolve()==bank and
                  record['candidate_file_verified'] and target_frame is None,'Different live unpack frame')
            target_frame=frame
            record['unpack_entered']=True
            return unpack_event
        return None

    replacements = {'{task}':str(BASE),'{cache}':str(a.cache.resolve()),'{grid}':str(grid.resolve()),'{out}':str(out.resolve())}
    args = []
    for raw in job['args']:
        for key,path in replacements.items():
            raw = raw.replace(key,path)
        args.append(raw)
    try:
        sys.argv=[str(physical),*args]
        sys.settrace(observe)
        runpy.run_path(str(physical),run_name='__main__')
    except EndAtBank:
        if not record['diagnostic_complete']:
            raise ValueError(record.get('status','Original candidate identity was not observed')) from None
    except BaseException as exc:
        record['outer_exception']=dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-3500:])
        if not record['diagnostic_complete']:
            record['status']='original_execution_stopped_before_candidate_identity'
        save(rc,record)
        if isinstance(exc,SystemExit) and exc.code in (None,0) and not record['diagnostic_complete']:
            raise ValueError('Original physical process exited before the diagnostic capture') from exc
        raise
    finally:
        sys.settrace(previous_trace)
        sys.argv=original_argv
    check(record['diagnostic_complete'], 'Original restore did not reach the registered candidate check')


if __name__=='__main__':
    if any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
        env=os.environ.copy()
        env.update(DISPATCH)
        os.execve(sys.executable,[sys.executable,str(HERE),*sys.argv[1:]],env)
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
