#!/usr/bin/env python3
"""Run the original complete worker startup with a bounded private point cache.

This one-shot port export owns a new source tree in scratch.  The published
shared source is not changed.  All original physical calculations and complete
linear modes run; only the private, read-only point(x) memo representation is
replaced.  No nonlinear tail or prefix BVP is requested.
"""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import time

HERE=Path(__file__).resolve().parent
SCRIPTS=HERE.parents[1]
ORIGINAL_RECALIBRATION='4a109f26b0e6c9741dfff678c0fe42da4935bfda9c605e55688e97848aef0dd6'
ORIGINAL_EXPORTER='d877903064fdee3760dde0e407c84b2500b21492b7365d4e6cf389d8a87cdddf'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def save(path,value):
    temporary=path.with_suffix(path.suffix+'.tmp')
    temporary.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')
    temporary.replace(path)


def numeric_same(left,right):
    if isinstance(left,(int,float)) and isinstance(right,(int,float)):
        return struct.pack('>d',float(left))==struct.pack('>d',float(right))
    if type(left) is not type(right):
        return False
    if isinstance(left,dict):
        return left.keys()==right.keys() and all(numeric_same(left[k],right[k]) for k in left)
    if isinstance(left,list):
        return len(left)==len(right) and all(numeric_same(a,b) for a,b in zip(left,right))
    return left==right


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-topic',type=Path,required=True)
    parser.add_argument('--config',type=Path,required=True)
    parser.add_argument('--baseline-port',type=Path,required=True)
    parser.add_argument('--outdir',type=Path,required=True)
    args=parser.parse_args()
    source=args.source_topic.resolve();out=args.outdir.resolve()
    config=args.config.resolve();baseline=args.baseline_port.resolve()
    exporter=SCRIPTS/'resume_m3/recovered_q021/export_original_worker_port.py'
    helper=HERE/'bounded_tail_point_cache.mjs'
    recalibration=source/'scripts/closing_recalibrated_tail.mjs'
    if sha(recalibration)!=ORIGINAL_RECALIBRATION or sha(exporter)!=ORIGINAL_EXPORTER:
        raise ValueError('The bound original port source changed')
    repository=SCRIPTS.parents[2]
    if out==repository or repository in out.parents:
        raise ValueError('The actual source clone and port must remain in scratch')
    cfg=json.loads(config.read_text());old=json.loads(baseline.read_text())
    if len(old['modes'])>=cfg['modes']:
        raise ValueError('The existing complete port must be a strict lower-mode comparison')
    text=recalibration.read_text()
    anchor='   const cache=new Map();entry.point=x=>{'
    if text.count(anchor)!=1:
        raise ValueError('The sole private original point-cache anchor changed')
    changed=("import {createBoundedPointCache} from './held10-bounded-point-cache.mjs';\n"
             +text.replace(anchor,'   const cache=createBoundedPointCache({capacity:2048});entry.point=x=>{',1))
    out.mkdir(parents=True,exist_ok=False)
    original_bindings={str(p.relative_to(source)):sha(p) for p in sorted(source.rglob('*'))
                       if p.is_file() and '__pycache__' not in p.parts}
    target=out/'source'
    shutil.copytree(source,target,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    target_recalibration=target/'scripts/closing_recalibrated_tail.mjs'
    target_recalibration.write_text(changed)
    shutil.copyfile(helper,target/'scripts/held10-bounded-point-cache.mjs')
    actual_bindings={str(p.relative_to(target)):sha(p) for p in sorted(target.rglob('*')) if p.is_file()}
    for path,digest in original_bindings.items():
        if path!='scripts/closing_recalibrated_tail.mjs' and actual_bindings[path]!=digest:
            raise ValueError('An original source other than the private point cache changed')
    port=out/'linear-port.json';cache_report=out/'point-cache-storage.json'
    command=[sys.executable,str(exporter),'--source-topic',str(target),
             '--config',str(config),'--out',str(port)]
    record=dict(kind='complete_original_port_with_bounded_point_cache_execution',
        started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        status='starting_original_complete_worker',
        original_source=str(source),actual_source=str(target),
        original_source_relative_sha256=original_bindings,
        actual_source_relative_sha256=actual_bindings,
        original_exporter=dict(path=str(exporter),sha256=sha(exporter)),
        entry=dict(path=str(Path(__file__).resolve()),sha256=sha(__file__)),
        cache_entry=dict(path=str(helper),sha256=sha(helper)),
        config=dict(path=str(config),sha256=sha(config)),
        baseline_port=dict(path=str(baseline),sha256=sha(baseline)),
        command=command,cache_capacity_per_entry=2048,
        maximum_packed_cache_bytes=64*2**20,
        original_point_miss_arithmetic_unchanged=True,
        original_physical_parameters_modes_and_linear_steps_unchanged=True,
        original_shared_source_unchanged=True,nonlinear_requests=0,
        source_role='complete_actual_linear_worker_startup_only',
        no_prefix_BVP_or_Jacobian=True)
    receipt=out/'execution.json';save(receipt,record)
    env=dict(os.environ,VISIBLE_FLEX_POINT_CACHE_REPORT=str(cache_report),PYTHONUNBUFFERED='1')
    started=time.monotonic()
    try:
        child=subprocess.run(command,env=env)
        record['actual_exporter_returncode']=child.returncode
        if child.returncode!=0:
            record['status']='actual_original_worker_did_not_return_complete_port'
            return child.returncode
        new=json.loads(port.read_text())
        count=len(old['modes'])
        checks=dict(parameters=numeric_same(old['parameters'],new['parameters']),
            cut=numeric_same(old['cut'],new['cut']),
            common_modes=numeric_same(old['modes'],new['modes'][:count]),
            common_linear_slopes=numeric_same(old['linearSlope'],new['linearSlope'][:count]),
            complete_target_modes=len(new['modes'])==cfg['modes'],
            complete_target_linear_slopes=len(new['linearSlope'])==cfg['modes'])
        record['actual_existing_lower_mode_compatibility']=checks
        record['complete_port']=dict(path=str(port),sha256=sha(port))
        exits=json.loads(port.with_suffix('.unused_worker_exit.json').read_text())
        record['original_worker_exit_events']=exits
        if not all(checks.values()):
            record['status']='complete_port_returned_but_existing_lower_mode_compatibility_failed'
            return 2
        if not cache_report.is_file():
            raise ValueError('The actual bounded-cache exit receipt is missing')
        cache=json.loads(cache_report.read_text())
        if cache['peak_packed_bytes']>64*2**20:
            raise ValueError('The actual private cache exceeded its declared packed storage bound')
        record['actual_cache_storage']=cache
        if any(e.get('returncode')!=0 or e.get('calls')!=0 for e in exits['events']):
            raise ValueError('The original one-shot worker did not close with zero nonlinear calls')
        record['status']='complete_actual_port_and_existing_common_modes_returned'
        return 0
    except BaseException as error:
        record.update(status='actual_port_storage_entry_interrupted_or_failed',
                      actual_exception=type(error).__name__+': '+str(error))
        raise
    finally:
        record.update(seconds=time.monotonic()-started,
                      finished_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
        save(receipt,record)
        print(json.dumps(dict(status=record['status'],receipt=str(receipt),sha256=sha(receipt))),flush=True)


if __name__=='__main__':
    sys.exit(main())
