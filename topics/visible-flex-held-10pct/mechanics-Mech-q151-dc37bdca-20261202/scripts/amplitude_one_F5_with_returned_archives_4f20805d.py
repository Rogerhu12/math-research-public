"""Run independent receipt-only stages and one signed physical calculation; retain every stage result."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path,data):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
    tmp.replace(path)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    a=p.parse_args()
    base=Path(__file__).resolve().parents[1]
    if not a.plan.is_absolute():
        a.plan=base/a.plan
    if sha(a.plan)!=a.plan_sha:
        p.error('Numerical stage plan digest differs')
    plan=json.loads(a.plan.read_bytes())
    jobs=plan['stages']
    if (len({s['name'] for s in jobs})!=len(jobs) or len({s['subdirectory'] for s in jobs})!=len(jobs)
            or sum(s['kind']=='physical' for s in jobs)!=1):
        p.error('Expected distinct output locations and exactly one physical calculation')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    records=[]
    for stage in jobs:
        start=time.monotonic()
        record=dict(name=stage['name'],kind=stage['kind'],output=stage['subdirectory'])
        records.append(record)
        try:
            name=stage['script']
            folder=stage['subdirectory']
            if (Path(name).name!=name or not name.endswith('.py') or
                    (folder!='.' and (folder in ('','..') or Path(folder).name!=folder)) or
                    stage['kind'] not in ('receipt_only','physical')):
                raise ValueError('Unexpected signed script or output location')
            script=base/'scripts'/name
            code=sha(script)
            if code!=stage['script_sha256']:
                raise ValueError('Frozen stage code differs: '+name)
            for filename,want in stage.get('inputs_sha256',{}).items():
                f=Path(filename)
                if f.is_absolute() or '..' in f.parts or sha(base/f)!=want:
                    raise ValueError('Frozen input differs: '+filename)
            target=(a.out/folder).resolve()
            target.mkdir(parents=True,exist_ok=True)
            grid=a.grid_dir/stage['name']
            grid.mkdir(parents=True,exist_ok=True)
            slots={'{cache}':str(a.cache.resolve()),'{grid}':str(grid.resolve()),'{out}':str(target)}
            argv=[slots.get(v,v) for v in stage['args']]
            if any('{' in v or '}' in v for v in argv):
                raise ValueError('Unknown stage argument placeholder')
            record.update(script=name,script_sha256=code,requested_arguments=stage['args'])
            cp=subprocess.run([sys.executable,str(script),*argv],cwd=base)
            record['exit_code']=cp.returncode
            if stage['kind']=='physical':
                file=target/'one_F5.json'
                if file.exists():
                    numerical=json.loads(file.read_bytes())
                    record.update(numerical_receipt_sha256=sha(file),numerical_status=numerical.get('status'),
                        numerical_complete=bool(numerical.get('complete')),three_gradient_gates=numerical.get('three_complete_gradient_gates'))
        except Exception as e:
            record.update(exit_code=1,exception=type(e).__name__,message=str(e))
        record['wall_seconds']=time.monotonic()-start
        save(a.out/'stage_receipt.json',dict(plan_sha256=a.plan_sha,stages=records,all_programs_finished=len(records)==len(jobs),
            numerical_qualification='Consult each signed numerical receipt for convergence and source gates.'))
    return 0 if all(row['exit_code']==0 for row in records) else 1


if __name__=='__main__':
    raise SystemExit(main())
