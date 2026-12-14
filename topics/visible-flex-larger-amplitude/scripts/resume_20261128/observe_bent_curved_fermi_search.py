#!/usr/bin/env python3
"""Run both full curved Fermi families, publishing each original stage and both terminal geometry indices."""
from __future__ import annotations
from pathlib import Path as _routine_path_v4
import importlib.util as _routine_loader_v4
_routine_spec_v4 = _routine_loader_v4.spec_from_file_location("_resume_20261128_material_formulas", _routine_path_v4(__file__).with_name("shared_actions_routines.py"))
_routine_formulas_v4 = _routine_loader_v4.module_from_spec(_routine_spec_v4)
_routine_spec_v4.loader.exec_module(_routine_formulas_v4)
import argparse
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time
import traceback

from run36_bent_disk_actions import (
    CREDENTIAL, HANDOFF, LIMIT, REPOSITORY, TOPIC, LiveLog, PUBLIC_TEXT_LIMIT, blob_at,
    checked_pull, collect_fields, complete_tree_bytes, file_info, freeze_source, git, observation,
    optional_blob, revision, sha, timestamp,
)
import run36_bent_disk_actions as _formula_common

def handoff_marker(base,note,run_number,mark):
    return _formula_common.shared_handoff_marker(HANDOFF, Path, blob_at, base, note, run_number, mark)


def scalar_packet(path):
    return _formula_common.shared_scalar_packet(PUBLIC_TEXT_LIMIT, json, os, sha, path)


def scientific_documents(value, note):
    """Take immutable per-call byte snapshots. A phase mesh or coordinate array never enters git."""
    directory=Path(value["command"][-1])
    documents={}
    records={}
    base_note=note[:-5]
    summary=directory/"summary.json"
    phase_index=directory/"closed-geometry-index.json"
    shift_index=directory/"original-shift"/"closed-geometry-index.json"
    for name,path in (("summary",summary),("geometry",phase_index),("original-shift-geometry",shift_index)):
        if not path.is_file():
            continue
        stat,raw=scalar_packet(path)
        records[name]=dict(file=stat)
        if raw is None:
            records[name]["scope"]="immutable whole runner file identity; scientific-source stage documents carry the individual finite returns"
            continue
        git_path=base_note+"-"+name+".json"
        documents[git_path]=raw
        records[name]["public_path"]=git_path
        if name=="summary":
            obj=json.loads(raw)
            records[name]["stage_count"]=len(obj.get("stages",[]))
            records[name]["status"]=obj.get("status")
    for path in sorted(directory.glob("stage-*-return.json")):
        stat,raw=scalar_packet(path)
        key=path.stem
        records[key]=dict(file=stat)
        if raw is not None:
            git_path=base_note+"-"+path.name
            documents[git_path]=raw
            records[key]["public_path"]=git_path
    return records,documents


def publish(value, note):
    'Publish the original small scientific documents and the parent observation on one current base.'
    return _formula_common.shared_publish(CREDENTIAL, HANDOFF, LIMIT, PUBLIC_TEXT_LIMIT, Path, TOPIC, checked_pull, complete_tree_bytes, git, handoff_marker, json, optional_blob, revision, scientific_documents, sha, value, note)


def publish_live(value,note):
    try:
        return publish(value,note)
    except Exception as error:
        if "Changed README at " in str(error):
            raise
        value["last_live_publication_error"]=dict(utc=timestamp(),type=type(error).__name__,message=str(error))
        print(json.dumps(value["last_live_publication_error"],ensure_ascii=False),flush=True)
        return False


def supervise(request_path,setup_conclusion):
    return _routine_formulas_v4.supervise(LiveLog, PUBLIC_TEXT_LIMIT, Path, REPOSITORY, TOPIC, blob_at, checked_pull, collect_fields, file_info, freeze_source, git, json, observation, os, platform, publish, publish_live, revision, sha, subprocess, sys, time, timestamp, traceback, request_path, setup_conclusion)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",required=True,type=Path)
    parser.add_argument("--setup-conclusion",required=True)
    args=parser.parse_args()
    raise SystemExit(supervise(args.request,args.setup_conclusion))
