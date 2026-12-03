"""Run the signed F1.875 sampling diagnosis and two independent, read-only original receptions."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

BASE=Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('out','grid-dir','cache','plan'):
        ap.add_argument('--'+name,required=True,type=Path)
    ap.add_argument('--plan-sha',required=True)
    args=ap.parse_args()
    plan=BASE/args.plan
    if sha(plan)!=args.plan_sha:
        raise ValueError('Original source or sampling plan differs')
    with plan.open() as f:
        cfg=json.load(f)
    args.out.mkdir(parents=True,exist_ok=True)
    status={'schema':'q151-independent-F1-raw-M7-and-fold-archives-v1','plan_sha256':args.plan_sha,'stages':{},'complete':False}
    dest=args.out/'stages.json'
    def save():
        tmp=dest.with_suffix('.tmp')
        tmp.write_text(json.dumps(status,indent=2,allow_nan=False)+'\n')
        tmp.replace(dest)
    save()
    for stage in cfg['stages']:
        label=stage['name']
        path=BASE/'scripts'/stage['script']
        started=time.monotonic()
        row={'completed':False,'exit_code':None}
        status['stages'][label]=row
        try:
            row['script_sha256']=sha(path)
            if row['script_sha256']!=stage['script_sha256']:
                raise ValueError('Frozen stage source changed')
            target=args.out/label
            mapping={'{cache}':str(args.cache),'{grid}':str(args.grid_dir/label),'{out}':str(target)}
            argv=[mapping.get(v,v) for v in stage['args']]
            rc=subprocess.run([sys.executable,str(path),*argv],cwd=BASE).returncode
            row['exit_code']=rc
            if rc==0:
                receipt=target/stage['receipt']
                row['signed_output']=str(receipt.relative_to(args.out))
                row['signed_output_sha256']=sha(receipt)
                row['completed']=True
        except Exception as exc:
            row.update(exception=type(exc).__name__,reason=str(exc))
        row['elapsed_seconds']=time.monotonic()-started
        save()
    status['complete']=all(row['completed'] for row in status['stages'].values())
    save()
    if not status['complete']:
        raise SystemExit(1)


if __name__=='__main__':
    main()
