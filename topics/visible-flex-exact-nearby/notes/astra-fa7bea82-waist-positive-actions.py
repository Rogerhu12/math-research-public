"""Authenticated provider input and continuous true positive-prefix pilot records."""
import argparse
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import time
from pathlib import Path


BASE='topics/visible-flex-exact-nearby/'
NOTES=BASE+'notes/astra-fa7bea82-waist-'
THIS=NOTES+'positive-actions.py'
SCI=NOTES+'positive-residual.py'
WF='.github/workflows/visible-exact-r200-positive-prefixes.yml'
PILOT=((32,40,0,32),(256,288,96,128),(1536,1568,0,32),(4384,4416,0,2))


def module(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod


def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--work',type=Path,required=True)
    p.add_argument('--slice',nargs=4,type=int,required=True);a=p.parse_args()
    start,stop,j0,j1=a.slice;repo,work=a.repo.resolve(),a.work.resolve();work.mkdir(exist_ok=True,parents=True)
    old=module(repo/(NOTES+'negative-actions.py'),'negative_io');restore=module(repo/old.RESTORE,'restore');scientific=module(repo/SCI,'positive_coefficients')
    old.checked(tuple(a.slice) in PILOT and os.environ['GITHUB_REPOSITORY']==old.REPO and stop<=min(scientific.CUTS[j0:j1]),'declared disjoint new positive prefix probe')
    paths=(THIS,SCI,WF,NOTES+'negative-actions.py',old.SCIENCE,old.RESTORE,'README.md',BASE+'README.md',*(BASE+'scripts/fourfold_codazzi_'+v+'.py' for v in ('complete192_first_root_residual','complete_cayley192_trial','finite_whole_cayley_waist','cayley_anchor_first_volume','negative_dense192','finite_negative_root_five_columns')))
    event=os.environ['GITHUB_SHA']
    def rules():
        old.git(repo,'pull','--rebase','origin','main');head=old.git(repo,'rev-parse','HEAD')
        for path in paths:old.checked(old.git(repo,'rev-parse',event+':'+path)==old.git(repo,'rev-parse',head+':'+path),'governing or scientific source changed '+path)
        print('WAIST_POSITIVE_RULES',event,head,flush=True)
    rules()
    for donor in old.DONORS:old.download(work,*donor)
    def fetch(commit):
        if subprocess.run(['git','-C',str(repo),'cat-file','-e',commit+'^{commit}'],capture_output=True).returncode:
            old.git(repo,'fetch','--no-tags','--filter=blob:none','--depth=1','origin',commit)
    fetch(restore.PIN)
    parent=restore.manifest(repo,restore.PARENT,restore.PARENT_SHA)
    for rev in sorted({z['commit'] for z in parent['historical_inputs']+parent['input_restoration']['original_rows'] if 'commit' in z}):fetch(rev)
    for step in ('git','native','graph'):
        subprocess.run([sys.executable,'-u',str(repo/old.RESTORE),'--repo',str(repo),'--work',str(work),'--stage',step],check=True)
    env=os.environ.copy();env.pop('GITHUB_TOKEN',None)
    proc=subprocess.Popen([sys.executable,'-u',str(repo/SCI),'--repo',str(repo),'--work',str(work),'--start',str(start),'--stop',str(stop),'--columns',str(j0),str(j1)],env=env)
    target=work/'residual'/('positive-%d-%d-%d-%d.jsonl'%tuple(a.slice));cursor=start;offset=0;next_check=time.monotonic()+1500;dig=hashlib.sha256()
    try:
        while True:
            done=proc.poll() is not None
            if target.exists():
                with target.open('rb') as rows:
                    rows.seek(offset)
                    while line:=rows.readline():
                        if not line.endswith(b'\n'):break
                        value=json.loads(line);old.checked(value['cell']==cursor and value['columns']==[j0,j1] and all(len(q)==j1-j0 for q in value['source'].values()),'full new continuous positive-source record')
                        print('WAIST_POSITIVE_ROW',line.decode().rstrip(),flush=True);cursor+=1;offset=rows.tell();dig.update(line)
            if done:break
            if time.monotonic()>=next_check:rules();next_check=time.monotonic()+1500
            time.sleep(2)
        old.checked(proc.returncode==0 and cursor==stop,'full signed positive source in all prescribed cells and columns')
    finally:
        if proc.poll() is None:proc.terminate();proc.wait()
    rules();receipt=target.with_suffix('.receipt.json').read_bytes();v=json.loads(receipt)
    old.checked(v['range']==[start,stop] and v['columns']==[j0,j1] and v['whole_partial_log_sha256']==dig.hexdigest(),'positive complete source chain and physical dual')
    print('WAIST_POSITIVE_TERMINAL',json.dumps({'run':os.environ['GITHUB_RUN_ID'],'attempt':os.environ['GITHUB_RUN_ATTEMPT'],'event':event,'slice':a.slice,'source_sha256':hashlib.sha256((repo/SCI).read_bytes()).hexdigest(),'bytes':len(receipt),'sha256':hashlib.sha256(receipt).hexdigest(),'receipt':v},sort_keys=True,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()
