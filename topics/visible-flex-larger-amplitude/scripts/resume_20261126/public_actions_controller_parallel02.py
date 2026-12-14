#!/usr/bin/env python3
"""Run the declared research recipe in public Actions with its own HANDOFF slot.

Scientific arrays and complete logs stay in RUNNER_TEMP.  The executable source
tree is a detached partial worktree, so publication pulls cannot change a live
scientific module.  No token is written to a file or to a command argument.
"""
from pathlib import Path as _routine_path_v4
import importlib.util as _routine_loader_v4
_routine_spec_v4 = _routine_loader_v4.spec_from_file_location("_resume_20261126_material_formulas", _routine_path_v4(__file__).with_name("shared_actions_routines.py"))
_routine_formulas_v4 = _routine_loader_v4.module_from_spec(_routine_spec_v4)
_routine_spec_v4.loader.exec_module(_routine_formulas_v4)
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
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')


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
        self.note=f'{TOPIC}/notes/2026-11-26-public-actions-{self.run_id}-{self.attempt}.md'
        self.last_pull=0.
        self.last_snapshot=None

    def git(self,*args,capture=True,check=True):
        return subprocess.run(['git',*args],cwd=self.repo,check=check,
            text=True,stdout=subprocess.PIPE if capture else None,
            stderr=subprocess.PIPE if capture else None)

    def sync(self):
        return _routine_formulas_v4.sync(RULES, event, time, utc, self)

    def render(self,status,exit_code):
        return _routine_formulas_v4.public_actions_controller_parallel03_render(Path, json, utc, self, status, exit_code)

    def write_parallel_handoff(self,status,exit_code):
        """Replace only this run slot; the primary controller retains it."""
        handoff=self.repo/TOPIC/'HANDOFF.md'
        text=handoff.read_text()
        begin='<!-- visible-larger-parallel-02:start -->'
        end='<!-- visible-larger-parallel-02:end -->'
        if (begin in text)!=(end in text) or text.count(begin)>1 or text.count(end)>1:
            raise RuntimeError('Malformed independent parallel run HANDOFF slot')
        section='\n'.join([begin,
            f'并行公开Actions02：[run {self.run_id}/{self.attempt}]({self.run_url})；[实际记录](notes/{Path(self.note).name})。阶段`{status.get("stage","not_reported")}`/{status.get("state","not_reported")}；已返{len(status.get("completed",[]))}，exit={exit_code if exit_code is not None else "未返"}。',
            f'并行02规则核查：{utc()}，真实pull至`{self.rule_commit}`，双README无变化。',end])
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
        return _routine_formulas_v4.publish(TOPIC, event, json, self, status, exit_code, force)


def main():
    return _routine_formulas_v4.public_actions_controller_parallel03_main(HISTORICAL, Path, Publisher, RULES, TOPIC, __doc__, argparse, digest, event, importlib, json, os, signal, subprocess, sys, time)


if __name__=='__main__':
    main()
