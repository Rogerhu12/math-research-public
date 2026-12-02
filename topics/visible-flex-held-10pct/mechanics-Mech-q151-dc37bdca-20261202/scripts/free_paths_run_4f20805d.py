"""Run/resume free amplitude and phase paths, then independently read saved fields."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

HERE=Path(__file__).resolve().parent

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--budget-minutes',type=float,default=300.)
    p.add_argument('--readback-nr',type=int,default=32)
    p.add_argument('--readback-nt',type=int,default=128)
    p.add_argument('--no-readback',action='store_true')
    p.add_argument('--smoke',action='store_true')
    p.add_argument('solver_args',nargs=argparse.REMAINDER)
    args=p.parse_args()
    args.out=args.out.resolve()
    args.out.mkdir(parents=True,exist_ok=True)
    rest=args.solver_args[1:] if args.solver_args[:1]==['--'] else args.solver_args
    if any(v.split('=')[0] in ('--cache','--out','--grid-dir','--checkpoint-dir') for v in rest):
        p.error('Set common directories before the solver argument separator')
    paths=HERE/'amplitude_paths_4f20805d.py'
    reader=HERE/'free_paths_readback_4f20805d.py'
    receipt=dict(source_revision=os.getenv('GITHUB_SHA'),
        argv=sys.argv[1:],status='running',phase='solver',
        scripts_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                        for p in (Path(__file__),paths,reader)})
    target=args.out/'free_paths_run.json'
    def save():
        temporary=target.with_suffix('.tmp')
        temporary.write_text(json.dumps(receipt,indent=2,allow_nan=False)+'\n')
        temporary.replace(target)
    deadline=time.monotonic()+60*args.budget_minutes
    def run(argv):
        left=deadline-time.monotonic()
        if left<=0:
            raise TimeoutError('numerical time budget exhausted')
        subprocess.run(list(map(str,argv)),check=True,timeout=left)
    solver=[sys.executable,paths,'--cache',args.cache,'--out',args.out,
            '--checkpoint-dir',args.out/'states']
    if args.grid_dir:
        solver+=['--grid-dir',args.grid_dir]
    solver+=rest
    save()
    try:
        run(solver)
        found=sorted(args.out.glob('4f20805d-*.json'))
        if not found:
            raise ValueError('No amplitude or cycle JSON was written')
        receipt['paths']=[dict(file=p.name,kind=json.loads(p.read_text())['kind'],
                              states=len(json.loads(p.read_text())['states'])) for p in found]
        if args.smoke:
            receipt['phase']='checkpoint replay'
            save()
            before={p.name:json.loads(p.read_text())['states'] for p in found}
            run(solver)
            for path in found:
                doc=json.loads(path.read_text())
                if doc['states']!=before[path.name] or doc['restored_states']!=len(doc['states']):
                    raise ValueError('Checkpoint replay changed or re-solved a saved state')
            receipt['exact_checkpoint_replay']=True
        if not args.no_readback:
            receipt['phase']='independent fixed-field readback'
            save()
            for path in found:
                command=[sys.executable,reader,'--path',path,
                         '--checkpoint-dir',args.out/'states','--cache',args.cache,
                         '--out',args.out/(path.stem+'-readback.json.gz'),
                         '--csv',args.out/(path.stem+'-readback.csv'),
                         '--nr',args.readback_nr,'--nt',args.readback_nt,'--order',4]
                if args.grid_dir:
                    command+=['--grid-dir',args.grid_dir]
                if args.smoke:
                    command+=['--indices','0,1','--batch-size',2]
                run(command)
        receipt.update(status='completed',phase='done')
        save()
        return 0
    except (subprocess.TimeoutExpired,TimeoutError,subprocess.CalledProcessError,
            OSError,ValueError,KeyError) as exc:
        receipt.update(status='incomplete',diagnostic=str(exc),
                       returncode=getattr(exc,'returncode',None))
        save()
        return 124 if isinstance(exc,(subprocess.TimeoutExpired,TimeoutError)) else int(getattr(exc,'returncode',1) or 1)

if __name__=='__main__':
    sys.exit(main())
