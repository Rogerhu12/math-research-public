#!/usr/bin/env python3
"""Compute the original G12 replay, STL, physical h488 step, and both certificates.

Use in one Actions job. Write generated files solely to RUNNER_TEMP, bind the
actual field identities, and print only compact summaries and output digests.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import threading
import time


def sha(path):
    with path.open('rb') as data:
        return hashlib.file_digest(data,'sha256').hexdigest()


def read(path):
    return json.loads(path.read_text())


def emit(stage, **fields):
    print(json.dumps({'stage':stage,**fields},allow_nan=False),flush=True)


def main():
    scripts=Path(__file__).resolve().parent
    run=Path(os.environ['RUNNER_TEMP'])/'3f95-r262'
    run.mkdir()
    w=run/'actual'
    m=run/'meshes-g12'
    h=run/'h488'
    cg=run/'certificate-g12'
    ch=run/'certificate-h488'
    g=w/'h2-c2-m48-g12-04r1'
    spec=importlib.util.spec_from_file_location('original_rule_checks',scripts/'2ecf-public-actions-research-runner.py')
    rules=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rules)
    if os.environ.get('MR_TOKEN'):
        rules.PRIVATE=run/'private-queue'
        subprocess.run(['git','clone','--filter=blob:none','--sparse','--single-branch',
            'https://github.com/Rogerhu12/math-research.git',str(rules.PRIVATE)],
            env=rules.auth_env(True),check=True)
        rules.git('sparse-checkout','set','--no-cone','/README.md','/QUEUE.md',cwd=rules.PRIVATE,private=True)
    rules.check_rules()
    halt=threading.Event()
    rule_failed=[]
    def check_periodically():
        while not halt.wait(45*60):
            try:
                rules.check_rules()
            except Exception as e:
                rule_failed.append(str(e))
                emit('rules-change-or-pull-failure',reason=str(e))
                return
    threading.Thread(target=check_periodically,daemon=True).start()
    env={k:v for k,v in os.environ.items() if k!='MR_TOKEN'}
    def command(label,name,*args):
        log=run/(label+'.log')
        cmd=[sys.executable,'-u',str(scripts/name),'--scripts',str(scripts),*map(str,args)]
        emit(label,script_sha256=sha(scripts/name),command=cmd)
        with log.open('w') as output:
            with subprocess.Popen(cmd,stdout=output,stderr=subprocess.STDOUT,env=env) as process:
                seen=set()
                while process.poll() is None:
                    if rule_failed:
                        process.terminate()
                        raise RuntimeError(rule_failed[0])
                    ledger=w/'regenerated-fields.json'
                    if label=='baseline' and ledger.is_file():
                        try:
                            rows=read(ledger)
                        except json.JSONDecodeError:
                            rows=[]
                        for row in rows:
                            if row['stage'] not in seen:
                                seen.add(row['stage'])
                                emit('accepted-field',name=row['stage'],sha256=row['field_sha256'],
                                    historical_equal=row['historical_bytes_matched'],
                                    metric_peak=row['independent_observer_after']['metric_peak'])
                    if label=='h488-refinement' and (h/'result.json.field.npz').is_file() and not seen:
                        try:
                            report=read(h/'result.json')
                            if 'accepted_steps_this_refinement' in report:
                                emit('h488-field',field_sha256=sha(h/'result.json.field.npz'),
                                    accepted_steps=report['accepted_steps_this_refinement'],
                                    independent_before=report['independent_observer_before']['metric_peak'],
                                    independent_after=report['independent_observer_after']['metric_peak'])
                                seen.add('field')
                        except (FileNotFoundError,json.JSONDecodeError):
                            pass
                    time.sleep(5)
        emit(label,exit_code=process.returncode,log_sha256=sha(log))
        if process.returncode:
            with log.open('rb') as data:
                data.seek(max(0,log.stat().st_size-1800))
                print(data.read().decode(errors='replace'),flush=True)
        return process.returncode
    def mesh(parent,field_dir,out):
        rc=command('meshes-'+parent,'3f95_r262_export_meshes.py','--work',w,'--field-dir',field_dir,'--out',out)
        if not rc:
            rec=read(out/'identity.json')
            emit(parent+'-mesh-identity',**rec)
        return rc
    def cert(parent,field_dir,out):
        rc=command('certificate-'+parent,'3f95_r262_certify.py','--work',w,'--field-dir',field_dir,'--out',out)
        if (out/'geometry.json').is_file():
            r=read(out/'geometry.json')
            emit(parent+'-continuous-geometry',field=r['field_sha256'],geometry=r['whole_geometry_conditions'],
                 quantities={k:v['display'] for k,v in r['rational_quantities'].items()},output_sha256=sha(out/'geometry.json'))
        if not rc:
            emit(parent+'-continuous-metric',**read(out/'summary.json'))
        return rc
    def child():
        rc=command('h488-refinement','3f95_r262_refine_peak.py','--work',w,'--out',h,'--no-bounded-packets')
        if (h/'ancestor-observer-union.json').is_file():
            r=read(h/'ancestor-observer-union.json')
            emit('h488-ancestor-union',before=r['union_before'],after=r['union_after'],
                 radial_points=r['total_union_radial_points'],sha256=sha(h/'ancestor-observer-union.json'))
        if (h/'result.json').is_file() and (h/'result.json.field.npz').is_file():
            r=read(h/'result.json')
            if r['field_sha256']!=sha(h/'result.json.field.npz') or r['accepted_steps_this_refinement']!=1:
                raise ValueError('Child field/step mismatch')
            emit('h488-parent-child',parent=read(g/'result.json')['field_sha256'],child=r['field_sha256'],
                 span=read(h/'grid.json')['actual_peak_radial_refinement']['selected_old_physical_elements'],
                 independent_before=r['independent_observer_before'],independent_after=r['independent_observer_after'])
            with ThreadPoolExecutor(max_workers=2) as downstream:
                futures=[downstream.submit(mesh,'h488',h,run/'meshes-h488'),downstream.submit(cert,'h488',h,ch)]
                rc=int(any([rc,*[f.result() for f in as_completed(futures)]]))
        return rc
    try:
        emit('source',workflow=os.environ['GITHUB_SHA'],ci_sha256=sha(Path(__file__)),python=sys.version)
        rc=command('baseline','3f95_r262_reconstruct.py','--directory',w)
        if rc:
            raise SystemExit(rc)
        with ThreadPoolExecutor(max_workers=3) as parallel:
            jobs=[parallel.submit(mesh,'g12',g,m),parallel.submit(cert,'g12',g,cg),parallel.submit(child)]
            codes=[job.result() for job in as_completed(jobs)]
        if any(codes) or rule_failed:
            raise SystemExit(1)
    finally:
        halt.set()


if __name__=='__main__':
    main()
