"""Observe the single original R1180 full-domain interval process and publish its natural returns."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import traceback
from importlib.metadata import version

import observe_science_output_identities as identities
import observe_finite_terminal_receipt as receipt
import publish_r734_exact_conclusion as rules
from observe_run48_readme_publications import (
    TOPIC, REPOSITORY, READ_SINCE_PUBLICATION, LiveLog, blob_at, checked_pull,
    file_info, freeze_source, git, observation, timestamp,
)

runner=identities.runner
rules.RULES[TOPIC+'/README.md']='03103037acd3f9b90750be108629a6369ef130265839c51644ce4b5f9e54d446'
rules.RULES['README.md']='539f1ea02feb8a63c5aa734ed560ab6ecbf3ff7f570212e46788413bb072f444'
OUTPUTS=('stage-0.json','stage-1.json','stage-2.json','final-tube-certificate.json')


def documents(value,note):
    out=Path(value['command'][-1])
    result={'schema':'run149-full-domain-interval-returns-v1','original_reports':{}}
    for name in OUTPUTS:
        data=observation(out/name)
        if data:
            result['original_reports'][name]=data
    event=value.get('latest_observed_scalar_line')
    if isinstance(event,dict) and isinstance(event.get('original'),dict):
        result['latest_original_subdivision_event']=event
    return result,{}


def publish_terminal(value,note):
    while True:
        try:
            if runner.publish(value,note):
                return
        except Exception as error:
            fatal=('Changed README at ','foreign attempt owns','terminal record cannot be replaced',
                   'Duplicate scientific run','Unexpected local change')
            if any(word in str(error) for word in fatal):
                raise
            print(json.dumps({'terminal_publication_retry':str(error),'utc':timestamp()}),flush=True)
        time.sleep(20)


def supervise(request_path,setup):
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY')!=REPOSITORY:
        raise RuntimeError('Expected the designated public Actions repository')
    repo=Path(os.environ['GITHUB_WORKSPACE']).resolve()
    os.chdir(repo)
    trigger=os.environ['GITHUB_SHA']
    request_relative=str(request_path.resolve().relative_to(repo))
    raw=blob_at(trigger,request_relative)
    req=json.loads(raw)
    run,attempt=os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_RUN_ATTEMPT']
    stamp=req['attempt_note_prefix']+'-'+run+'-'+attempt
    work=Path(os.environ['RUNNER_TEMP'])/stamp
    work.mkdir()
    frozen=work/'source'
    out=work/'proof'
    note=TOPIC+'/notes/'+stamp+'.json'
    inputs=req['scientific_inputs']
    script=inputs['script']['path'].removeprefix(TOPIC+'/')
    params=inputs['parameters']['path'].removeprefix(TOPIC+'/')
    command=[sys.executable,'-u',script,'--parameters',params,'--out',str(out)]
    digest=lambda data:hashlib.sha256(data).hexdigest()
    binding=json.dumps({'commit':trigger,'inputs':inputs,'argv':command,'cwd':TOPIC},
                        sort_keys=True,separators=(',',':'),allow_nan=False).encode()
    git('config','user.name','math-research Actions')
    git('config','user.email','41898282+github-actions[bot]@users.noreply.github.com')
    base=checked_pull()
    READ_SINCE_PUBLICATION.append([timestamp(),base])
    value=dict(schema=req['actual_observation_schema'],run_number=req['run_number'],run=run,attempt=attempt,
        source_commit=trigger,initial_readme_checked_commit=base,handoff_marker=req['handoff_marker'],
        command_identity_sha256=digest(binding),command=command,scientific_cwd=TOPIC,
        request={'path':request_relative,'bytes':len(raw),'sha256':digest(raw)},scientific_inputs=inputs,
        actual_frozen_inputs=None,runner_scope='public ubuntu-latest, one original scientific PID',
        setup_python_step=setup,python=sys.version,actual_logical_cpu_count=os.cpu_count(),
        actual_cpu_affinity=sorted(os.sched_getaffinity(0)),run_started_utc=timestamp(),
        phase='initialization',terminal=False,child_started=False,child_pid=None,child_returncode=None,
        latest_observed_scalar_line=None,scientific_summary=None,whole_runner_field_files=None)
    process=log=None
    final=out/OUTPUTS[-1]
    try:
        value['actual_frozen_inputs']=freeze_source(trigger,frozen,inputs)
        if setup!='success':raise RuntimeError('Pinned Python setup returned '+setup)
        env=dict(os.environ)
        for key in ('GITHUB_TOKEN','GH_TOKEN','ACTIONS_RUNTIME_TOKEN','ACTIONS_ID_TOKEN_REQUEST_TOKEN'):
            env.pop(key,None)
        env.update(req['scientific_environment'])
        env['GITHUB_WORKSPACE']=str(frozen)
        install=[sys.executable,'-m','pip','install','--disable-pip-version-check','--no-input',
                 '--only-binary=:all:',*req['dependencies']]
        value.update(phase='installing-declared-numerical-dependencies',dependency_command=install)
        runner.publish_live(value,note)
        dep=subprocess.run(install,cwd=frozen/TOPIC,env=env,check=False)
        value['dependency_returncode']=dep.returncode
        if dep.returncode:raise RuntimeError('Declared NumPy install returned '+str(dep.returncode))
        value['actual_numeric_versions']={'numpy':version('numpy')}
        value['scientific_environment']=req['scientific_environment']
        process=subprocess.Popen(command,cwd=frozen/TOPIC,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        log=LiveLog(process.stdout,work/'complete-scientific-stdout-stderr.log')
        log.thread.start()
        value.update(phase='scientific-entry',child_started=True,child_pid=process.pid,child_started_utc=timestamp())
        runner.publish_live(value,note)
        previous=(-1,());published=synced=time.monotonic()
        while process.poll() is None:
            time.sleep(req['observe_period_seconds'])
            now=time.monotonic()
            number,line,_=log.sample()
            stages=tuple(name for name in OUTPUTS if (out/name).is_file())
            changed=stages!=previous[1] and now-published>=req['minimum_publish_retry_seconds']
            progress=number!=previous[0] and now-published>=req['live_scalar_publish_period_seconds']
            check=now-synced>=req['readme_pull_period_seconds']
            if changed or progress or check:
                value.update(phase=('readme-maintenance' if check else ('candidate-return' if changed else 'live-scalar')),
                    latest_observed_scalar_line=line,original_scalar_line_count=number,observed_utc=timestamp())
                if runner.publish_live(value,note):
                    previous=(number,stages);synced=now
                published=now
        log.thread.join()
        process.stdout.close()
        count,line,tail=log.sample()
        value.update(phase='scientific-return',child_returncode=process.returncode,child_returned_utc=timestamp(),
            latest_observed_scalar_line=line,original_scalar_line_count=count,scientific_summary=observation(final),
            stdout_stderr=file_info(log.path),complete_scientific_stdout_and_runner_field_retained=True)
        if process.returncode:value['returned_terminal_log_lines']=tail
        if log.error:value['stdout_capture_error']=log.error
    except BaseException as error:
        if process is not None and process.poll() is None:
            process.terminate()
            try:process.wait(timeout=15)
            except subprocess.TimeoutExpired:process.kill();process.wait()
        if log is not None:
            log.thread.join(timeout=30)
            if log.path.exists():value['stdout_stderr']=file_info(log.path)
        value.update(phase='runner-or-entry-error',returned_utc=timestamp(),scientific_summary=observation(final),
            child_returncode=None if process is None else process.returncode,
            exception=dict(type=type(error).__name__,message=str(error),traceback=traceback.format_exc()))
    value.update(terminal=True,final_observed_utc=timestamp())
    publish_terminal(value,note)
    code=value['child_returncode']
    if code is not None and code!=0:return code if code>0 else 128-code
    return 0 if value['phase']=='scientific-return' and value['scientific_summary'] is not None else 1


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--request',required=True,type=Path)
    cli.add_argument('--setup-conclusion',required=True)
    args=cli.parse_args()
    receipt.install(runner,identities,documents)
    raise SystemExit(supervise(args.request,args.setup_conclusion))
