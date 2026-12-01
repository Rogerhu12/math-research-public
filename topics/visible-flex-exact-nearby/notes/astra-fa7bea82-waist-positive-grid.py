"""Remaining positive prefixes, excluding previous root, taper, pilot and local work."""
import argparse
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import time
from pathlib import Path


STEM='astra-fa7bea82-waist-'
TOP='topics/visible-flex-exact-nearby/'
NOTES=TOP+'notes/'+STEM
WORKFLOW='.github/workflows/visible-exact-r200-positive-full-grid.yml'


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(STEM+name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod


def needed():
    proposal=module('positive-residual'); pilot=module('positive-actions')
    supplied=(*pilot.PILOT,(63,64,125,128))
    cuts=proposal.CUTS
    anchor=set(range(0,4656,32))|set(range(65))|set(range(4639,4656))
    special=sorted({32,*cuts,*(x for row in supplied for x in row[:2])})
    assert set(special)<=anchor
    rows=[]
    for begin,end in zip(special,special[1:]):
        start=begin
        while start<end:
            stop=max(i for i in anchor if start<i<=min(end,start+64))
            columns=[j for j,c in enumerate(cuts) if stop<=c and not any(s<=start<stop<=t and a<=j<b for s,t,a,b in supplied)]
            groups=[]
            for j in columns:
                if groups and groups[-1][1]==j and j-groups[-1][0]<32:groups[-1][1]+=1
                else:groups.append([j,j+1])
            if groups:rows.append({'start':start,'stop':stop,'groups':groups})
            start=stop
    pairs=[(i,j) for r in rows for i in range(r['start'],r['stop']) for a,b in r['groups'] for j in range(a,b)]
    ordered=set(pairs)
    reserved={(i,j) for s,t,a,b in supplied for i in range(s,t) for j in range(a,b)}
    assert len(reserved)==2371 and len(ordered)==len(pairs)==213948 and not ordered&reserved
    assert ordered|reserved=={(i,j) for j,c in enumerate(cuts) for i in range(32,c)}
    return rows


def action(args):
    old=module('negative-actions'); restore=module('restore-inputs'); pos=module('positive-actions')
    repo=args.repo.resolve();work=args.work.resolve();work.mkdir(parents=True,exist_ok=True)
    row,=[r for r in needed() if (r['start'],r['stop'])==(args.start,args.stop)]
    event=os.environ['GITHUB_SHA'];old.checked(os.environ['GITHUB_REPOSITORY']==old.REPO,'same original public project')
    locks=(WORKFLOW,NOTES+'positive-grid.py',pos.THIS,pos.SCI,NOTES+'negative-actions.py',old.SCIENCE,old.RESTORE,'README.md',TOP+'README.md',*(TOP+'scripts/fourfold_codazzi_'+v+'.py' for v in ('complete192_first_root_residual','complete_cayley192_trial','finite_whole_cayley_waist','cayley_anchor_first_volume','negative_dense192','finite_negative_root_five_columns')))
    def rules():
        old.git(repo,'pull','--rebase','origin','main');head=old.git(repo,'rev-parse','HEAD')
        for path in locks:old.checked(old.git(repo,'rev-parse',event+':'+path)==old.git(repo,'rev-parse',head+':'+path),'changed governing/physical source '+path)
        print('WAIST_POSGRID_RULES',event,head,flush=True)
    rules()
    for donor in old.DONORS:old.download(work,*donor)
    def fetch(commit):
        if subprocess.run(['git','-C',str(repo),'cat-file','-e',commit+'^{commit}'],capture_output=True).returncode:
            old.git(repo,'fetch','--no-tags','--filter=blob:none','--depth=1','origin',commit)
    fetch(restore.PIN);parent=restore.manifest(repo,restore.PARENT,restore.PARENT_SHA)
    for rev in sorted({z['commit'] for z in parent['historical_inputs']+parent['input_restoration']['original_rows'] if 'commit' in z}):fetch(rev)
    for stage in ('git','native','graph'):
        subprocess.run([sys.executable,'-u',str(repo/old.RESTORE),'--repo',str(repo),'--work',str(work),'--stage',stage],check=True)
    old.checked(hashlib.sha256((repo/pos.SCI).read_bytes()).hexdigest()=='50ab093b5aef31cc84f7604f9f29ec38b1ccbcad291d00ba72bc56d942ac7260','same physical positive worker')
    env=os.environ.copy();env.pop('GITHUB_TOKEN',None);next_check=time.monotonic()+1500;final=[]
    for j0,j1 in row['groups']:
        start,stop=args.start,args.stop
        proc=subprocess.Popen([sys.executable,'-u',str(repo/pos.SCI),'--repo',str(repo),'--work',str(work),'--start',str(start),'--stop',str(stop),'--columns',str(j0),str(j1)],env=env)
        target=work/'residual'/('positive-%d-%d-%d-%d.jsonl'%(start,stop,j0,j1));cursor=start;offset=0;dig=hashlib.sha256()
        try:
            while True:
                done=proc.poll() is not None
                if target.exists():
                    with target.open('rb') as rd:
                        rd.seek(offset)
                        while line:=rd.readline():
                            if not line.endswith(b'\n'):break
                            v=json.loads(line);old.checked(v['cell']==cursor and v['columns']==[j0,j1] and all(len(q)==j1-j0 for q in v['source'].values()),'whole signed positive group')
                            print('WAIST_POSGRID_ROW',line.decode().rstrip(),flush=True);cursor+=1;offset=rd.tell();dig.update(line)
                if done:break
                if time.monotonic()>=next_check:rules();next_check=time.monotonic()+1500
                time.sleep(2)
            old.checked(proc.returncode==0 and cursor==stop,'whole selected group')
        finally:
            if proc.poll() is None:proc.terminate();proc.wait()
        receipt=target.with_suffix('.receipt.json').read_bytes();v=json.loads(receipt)
        old.checked(v['range']==[start,stop] and v['columns']==[j0,j1] and v['whole_partial_log_sha256']==dig.hexdigest(),'single receipt and exact streamed file')
        item={'range':[start,stop],'columns':[j0,j1],'bytes':len(receipt),'sha256':hashlib.sha256(receipt).hexdigest(),'row_chain':dig.hexdigest()}
        print('WAIST_POSGRID_GROUP',json.dumps(dict(item,receipt=v),sort_keys=True,separators=(',',':')),flush=True);final.append(item)
    rules();print('WAIST_POSGRID_TERMINAL',json.dumps({'groups':final,'event':event,'attempt':os.environ['GITHUB_RUN_ATTEMPT'],'run':os.environ['GITHUB_RUN_ID']},sort_keys=True,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--plan',action='store_true');p.add_argument('--repo',type=Path);p.add_argument('--work',type=Path);p.add_argument('--start',type=int);p.add_argument('--stop',type=int);a=p.parse_args()
    if a.plan:print(json.dumps(needed(),separators=(',',':')))
    else:action(a)
