"""Disjoint full remainder of R200 negative primitive and independent mean receipts."""
import argparse
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import time
from pathlib import Path


SUFFIX='astra-fa7bea82-waist-'
TOP='topics/visible-flex-exact-nearby/'
N=TOP+'notes/'+SUFFIX
WORKFLOW='.github/workflows/visible-exact-r200-negative-full-grid.yml'
LOCKS=(N+'negative-actions.py',N+'negative-residual.py',N+'restore-inputs.py',N+'negative-grid.py',
       WORKFLOW,'README.md',TOP+'README.md',*(TOP+'scripts/fourfold_codazzi_'+v+'.py' for v in
       ('complete192_first_root_residual','cayley_anchor_first_volume','negative_dense192',
        'finite_negative_root_five_columns','finite_whole_cayley_waist')))
EXCLUDED=((0,32),(32,40),(256,288),(1536,1568),(3008,3040),(3040,3046))


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(SUFFIX+name+'.py'))
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def plan():
    anchors=set(range(0,3074,32))|set(range(65))|set(range(3039,3074))
    used=set().union(*(set(range(a,b)) for a,b in EXCLUDED))
    todo=set(range(3073))-used
    jobs=[]
    while todo:
        left=min(todo)
        stop=left+1
        while stop in todo and stop<left+64:
            stop+=1
        right=max(x for x in anchors if left<x<=stop)
        if left not in anchors:
            raise ValueError('missing actual restart anchor')
        jobs.append({'start':left,'stop':right})
        todo-=set(range(left,right))
    enc=[(i,j) for t in jobs for i in range(t['start'],t['stop']) for j in range(128)]
    check=set(enc)
    if len(check)!=len(enc) or any((i,j) in check for i in used for j in range(128)) or len(check)!=(3073-len(used))*128:
        raise ValueError('whole original negative complement row/column partition')
    return jobs


def action(repo,work,start,stop):
    old=module('negative-actions')
    restore=module('restore-inputs')
    old.checked({'start':start,'stop':stop} in plan() and os.environ['GITHUB_REPOSITORY']==old.REPO,'original disjoint whole-grid plan')
    work.mkdir(parents=True,exist_ok=True)
    event=os.environ['GITHUB_SHA']
    def rules():
        old.git(repo,'pull','--rebase','origin','main')
        head=old.git(repo,'rev-parse','HEAD')
        for path in LOCKS:
            old.checked(old.git(repo,'rev-parse',event+':'+path)==old.git(repo,'rev-parse',head+':'+path),'governing or science file changed '+path)
        print('WAIST_GRID_RULES',event,head,flush=True)
    rules()
    for donor in old.DONORS:
        old.download(work,*donor)
    def fetch(commit):
        if subprocess.run(['git','-C',str(repo),'cat-file','-e',commit+'^{commit}'],capture_output=True).returncode:
            old.git(repo,'fetch','--no-tags','--filter=blob:none','--depth=1','origin',commit)
    fetch(restore.PIN)
    parent=restore.manifest(repo,restore.PARENT,restore.PARENT_SHA)
    for rev in sorted({x['commit'] for x in parent['historical_inputs']+parent['input_restoration']['original_rows'] if 'commit' in x}):
        fetch(rev)
    for stage in ('git','native','graph'):
        subprocess.run([sys.executable,'-u',str(repo/old.RESTORE),'--repo',str(repo),'--work',str(work),'--stage',stage],check=True)
    old.checked(hashlib.sha256((repo/old.SCIENCE).read_bytes()).hexdigest()=='05de73dfd9108c3c7d1fc5b408201ad80986c02dc2fa5ecfe3e104ba1b125a6a','identical reviewed negative science')
    env=os.environ.copy()
    env.pop('GITHUB_TOKEN',None)
    next_check=time.monotonic()+1500
    terminal=[]
    for col in range(0,128,32):
        end=col+32
        cmd=[sys.executable,'-u',str(repo/old.SCIENCE),'--repo',str(repo),'--work',str(work),'--start',str(start),'--stop',str(stop),'--columns',str(col),str(end)]
        proc=subprocess.Popen(cmd,env=env)
        dest=work/'residual'/('negative-%d-%d-%d-%d.jsonl'%(start,stop,col,end))
        offset=0
        cursor=start
        dig=hashlib.sha256()
        try:
            while True:
                done=proc.poll() is not None
                if dest.exists():
                    with dest.open('rb') as stream:
                        stream.seek(offset)
                        while line:=stream.readline():
                            if not line.endswith(b'\n'):
                                break
                            row=json.loads(line)
                            old.checked(row['cell']==cursor and all(len(q)==32 for q in row['source'].values()),'whole signed ordered new group')
                            print('WAIST_GRID_ROW',col,end,line.decode().rstrip(),flush=True)
                            dig.update(line);cursor+=1;offset=stream.tell()
                if done:
                    break
                if time.monotonic()>=next_check:
                    rules();next_check=time.monotonic()+1500
                time.sleep(2)
            old.checked(proc.returncode==0 and cursor==stop,'all new cells in this column group')
        finally:
            if proc.poll() is None:
                proc.terminate();proc.wait()
        receipt=dest.with_suffix('.receipt.json').read_bytes()
        saved=json.loads(receipt)
        old.checked(saved['range']==[start,stop] and saved['columns']==[col,end] and saved['whole_partial_log_sha256']==dig.hexdigest(),'complete scientific receipt and exact streamed group chain')
        row={'range':[start,stop],'columns':[col,end],'bytes':len(receipt),'sha256':hashlib.sha256(receipt).hexdigest(),'row_chain':dig.hexdigest()}
        print('WAIST_GRID_GROUP',json.dumps(dict(row,receipt=saved),sort_keys=True,separators=(',',':')),flush=True)
        terminal.append(row)
    rules()
    print('WAIST_GRID_TERMINAL',json.dumps({'groups':terminal,'event':event,'attempt':os.environ['GITHUB_RUN_ATTEMPT'],'run':os.environ['GITHUB_RUN_ID']},sort_keys=True,separators=(',',':')),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--plan',action='store_true')
    parser.add_argument('--repo',type=Path);parser.add_argument('--work',type=Path)
    parser.add_argument('--start',type=int);parser.add_argument('--stop',type=int)
    a=parser.parse_args()
    if a.plan:
        print(json.dumps({'include':plan()},separators=(',',':')))
    else:
        action(a.repo.resolve(),a.work.resolve(),a.start,a.stop)
