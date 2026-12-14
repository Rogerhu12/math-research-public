#!/usr/bin/env python3
"""Run the declared research recipe in public Actions with its own HANDOFF slot.

Scientific arrays and complete logs stay in RUNNER_TEMP.  The executable source
tree is a detached partial worktree, so publication pulls cannot change a live
scientific module.  No token is written to a file or to a command argument.
"""
from pathlib import Path as _actions_path_v2
import importlib.util as _actions_loader_v2
_actions_spec_v2 = _actions_loader_v2.spec_from_file_location("_resume_20261126_material_formulas", _actions_path_v2(__file__).with_name("shared_actions_controller_formulas.py"))
_actions_formulas_v2 = _actions_loader_v2.module_from_spec(_actions_spec_v2)
_actions_spec_v2.loader.exec_module(_actions_formulas_v2)
import argparse
import datetime
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import time

TOPIC='topics/visible-flex-larger-amplitude'
RULES=['README.md',TOPIC+'/README.md']
HISTORICAL='60321451c058c6a51da58c37ae5ec6f2d1145f74'


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def utc():
    return _actions_formulas_v2.utc(datetime)


def event(kind,**kwargs):
    print(json.dumps(dict(event=kind,**kwargs),ensure_ascii=False),flush=True)


class Publisher:
    def __init__(self,repo,source_commit,request,request_path):
        self.repo=repo
        self.source_commit=source_commit
        self.controller_sha=digest(__file__)
        self.request=request
        self.request_sha=digest(request_path)
        self.rule_commit=request['rules_read_commit']
        self.run_id=os.environ['GITHUB_RUN_ID']
        self.attempt=os.environ.get('GITHUB_RUN_ATTEMPT','1')
        self.run_url=f'https://github.com/Rogerhu12/math-research-public/actions/runs/{self.run_id}'
        self.note=f'{TOPIC}/notes/2026-11-28-public-actions-{self.run_id}-{self.attempt}.md'
        self.last_pull=0.
        self.last_snapshot=None

    def git(self,*args,capture=True,check=True):
        return subprocess.run(['git',*args],cwd=self.repo,check=check,
            text=True,stdout=subprocess.PIPE if capture else None,
            stderr=subprocess.PIPE if capture else None)

    def sync(self):
        return _actions_formulas_v2.sync(RULES, event, time, utc, self)

    def render(self,status,exit_code):
        return _actions_formulas_v2.public_actions_controller_parallel27_geometry_locations_render(Path, hashlib, json, utc, self, status, exit_code)

    def write_parallel_handoff(self,status,exit_code):
        """Replace only this run slot; the primary controller retains it."""
        handoff=self.repo/TOPIC/'HANDOFF.md'
        text=handoff.read_text()
        begin='<!-- visible-larger-parallel-26:start -->'
        end='<!-- visible-larger-parallel-26:end -->'
        if (begin in text)!=(end in text) or text.count(begin)>1 or text.count(end)>1:
            raise RuntimeError('Malformed independent parallel run HANDOFF slot')
        section='\n'.join([begin,
            f'Actions26：[run {self.run_id}/{self.attempt}]({self.run_url})；[全阶段记录](notes/{Path(self.note).name})。{status.get("state","not_reported")}；已返{len(status.get("completed",[]))}，exit={exit_code if exit_code is not None else "未返"}。',
            f'并行26规则核查：{utc()}，真实pull至`{self.rule_commit}`，双README无变化。',end])
        if begin in text:
            a=text.index(begin);b=text.index(end,a)+len(end)
            text=text[:a]+section+text[b:]
        else:
            marker='\n## 当前公开Actions执行\n'
            at=text.index(marker) if marker in text else len(text)
            text=text[:at].rstrip()+'\n\n'+section+'\n'+text[at:]
        if len(text.encode())>=10000:
            raise RuntimeError('HANDOFF must be condensed before independent run publication')
        handoff.write_text(text)

    def publish(self,status,exit_code=None,force=False):
        return _actions_formulas_v2.publish(TOPIC, event, json, self, status, exit_code, force)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo',type=Path,required=True)
    p.add_argument('--work',type=Path,required=True)
    p.add_argument('--request',type=Path,required=True)
    args=p.parse_args()
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY')!='Rogerhu12/math-research-public':
        raise RuntimeError('Scientific execution is restricted to the authorized public Actions repository')
    began=time.monotonic()
    repo=args.repo.resolve();work=args.work.resolve();work.mkdir(parents=True,exist_ok=True)
    request=json.loads(args.request.read_text())
    if work==repo or repo in work.parents:
        raise ValueError('All reproducible computation outputs must stay outside the Git checkout')
    source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip()
    subprocess.run(['git','switch','-C','main',source_commit],cwd=repo,check=True)
    for key,value in [('gc.auto','0'),('gc.autoPackLimit','0'),('maintenance.auto','false'),
                      ('user.name','visible-larger research Actions'),('user.email','actions@users.noreply.github.com')]:
        subprocess.run(['git','config',key,value],cwd=repo,check=True)
    publisher=Publisher(repo,source_commit,request,args.request)
    publisher.sync()
    source=work/'source'
    subprocess.run(['git','worktree','add','--no-checkout','--detach',str(source),source_commit],cwd=repo,check=True)
    subprocess.run(['git','sparse-checkout','set','--cone',TOPIC],cwd=source,check=True)
    subprocess.run(['git','reset','--hard',source_commit],cwd=source,check=True)
    subprocess.run(['git','fetch','--filter=blob:none','--depth=1','origin',HISTORICAL],cwd=repo,check=True)
    followups=None
    if request.get('followup_file'):
        followup_path=source/TOPIC/'scripts/resume_20261126/public_actions_followups_with_geometry_location_progress.py'
        spec=importlib.util.spec_from_file_location('pinned_public_actions_followups',followup_path)
        followups=importlib.util.module_from_spec(spec);sys.modules[spec.name]=followups
        spec.loader.exec_module(followups)
    for name,expected in request['rules_sha256'].items():
        if name not in RULES or digest(source/name)!=expected:
            raise RuntimeError('The pinned source rule bytes differ from the request actually read by the research agent')
    if request.get('bootstrap_mode')=='followups_only':
        if followups is None:
            raise ValueError('A direct full-input execution requires its complete followup queue')
        runwork=work/'research';runwork.mkdir()
        status=dict(stage='complete_fixed_input_pending',state='running',completed=[])
        publisher.publish(status)
        followups.run_followups(repo,work,runwork,publisher,status,request,began)
        return
    recipe=source/request['recipe']
    if source not in recipe.resolve().parents:
        raise ValueError('Recipe must be in the pinned source repository')
    runwork=work/'research';runwork.mkdir()
    command=[sys.executable,'-u',str(recipe),'--repo',str(source),'--work',str(runwork),
             '--stop-after',request['stop_after']]
    environment={key:value for key,value in os.environ.items()
                 if key not in ('GITHUB_TOKEN','GH_TOKEN','TASK_GITHUB_TOKEN')}
    environment.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',
                       NUMEXPR_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1',PYTHONUNBUFFERED='1')
    status=dict(stage='recipe_start',state='running',completed=[])
    publisher.publish(status)
    log=work/'complete-research.log'
    with log.open('w') as output:
        child=subprocess.Popen(command,cwd=source,env=environment,stdout=output,
                               stderr=subprocess.STDOUT,start_new_session=True)
        try:
            while True:
                path=runwork/'status.json'
                if path.exists():
                    try:
                        status=json.loads(path.read_text())
                    except json.JSONDecodeError:
                        pass
                code=child.poll()
                publisher.publish(status,code)
                if code is not None:
                    break
                if time.monotonic()-publisher.last_pull>=3000:
                    publisher.publish(status,force=True)
                time.sleep(10)
        except BaseException:
            if child.poll() is None:
                os.killpg(child.pid,signal.SIGINT)
                try:
                    child.wait(timeout=30)
                except subprocess.TimeoutExpired:
                    os.killpg(child.pid,signal.SIGTERM);child.wait(timeout=30)
            raise
    event('public_scientific_recipe_returned',exit_code=code,log_sha256=digest(log),
          status_sha256=digest(runwork/'status.json') if (runwork/'status.json').exists() else None)
    if code:
        # Authentication variables were excluded from the scientific child.
        print(''.join(log.read_text(errors='replace').splitlines(keepends=True)[-70:]),flush=True)
        failed_log=status.get('failed',{}).get('log')
        if failed_log and Path(failed_log).is_file():
            content=Path(failed_log).read_text(errors='replace')
            event('failed_scientific_log_excerpt',path=failed_log,sha256=digest(failed_log),
                  complete=len(content.encode())<=64000)
            print(content if len(content.encode())<=64000 else content[-32000:],flush=True)
        raise SystemExit(code)
    if followups is not None:
        followups.run_followups(repo,work,runwork,publisher,status,request,began)


if __name__=='__main__':
    main()
