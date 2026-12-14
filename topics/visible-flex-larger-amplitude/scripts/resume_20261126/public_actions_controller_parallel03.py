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
    return _routine_formulas_v4.small_body_v6_16_utc(datetime)


def event(kind,**kwargs):
    print(json.dumps(dict(event=kind,**kwargs),ensure_ascii=False),flush=True)


class Publisher:
    def __init__(self,repo,source_commit,request,request_path):
        return _routine_formulas_v4.small_body_v6_0_init(TOPIC, __file__, digest, os, self, repo, source_commit, request, request_path)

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
        return _routine_formulas_v4.small_body_v6_3_write_parallel_handoff(Path, TOPIC, utc, self, status, exit_code)

    def publish(self,status,exit_code=None,force=False):
        return _routine_formulas_v4.publish(TOPIC, event, json, self, status, exit_code, force)


def main():
    return _routine_formulas_v4.public_actions_controller_parallel03_main(HISTORICAL, Path, Publisher, RULES, TOPIC, __doc__, argparse, digest, event, importlib, json, os, signal, subprocess, sys, time)


if __name__=='__main__':
    main()
