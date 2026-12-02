"""Publish only small engineering receipts from this session's Actions jobs."""
import argparse,datetime,hashlib,json,os,shutil,subprocess,time
from pathlib import Path
def command(*a,check=True):
    return subprocess.run(a,check=check,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--stage',choices=['start','finish'],required=True)
    p.add_argument('--case',required=True);p.add_argument('--level',required=True);p.add_argument('--mode',required=True)
    p.add_argument('--out',type=Path,required=True);p.add_argument('--states',type=Path,required=True)
    a=p.parse_args()
    task=Path(__file__).resolve().parents[1]
    run=os.environ['GITHUB_RUN_ID'];source=os.environ['GITHUB_SHA']
    label=a.case+'-'+a.level+'-'+a.mode
    dest=task/'results'/'amplitude_c813950b'/'runs'/run/label
    dest.mkdir(parents=True,exist_ok=True)
    hashes={}
    if a.stage=='finish':
        for f in a.out.glob('*'):
            if f.is_file():
                hashes[f.name]=hashlib.sha256(f.read_bytes()).hexdigest()
                if f.suffix in ('.json','.csv') and f.stat().st_size<1000000:
                    shutil.copy2(f,dest/f.name)
        for f in a.states.glob('*.npy'):
            hashes['states/'+f.name]=hashlib.sha256(f.read_bytes()).hexdigest()
    rec=dict(run_id=run,source_commit=source,label=label,stage=a.stage,
             at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
             status='running' if a.stage=='start' else 'read each numerical receipt; no automatic acceptance',
             hashes=hashes)
    (dest/'run.json').write_text(json.dumps(rec,indent=2)+'\n')
    status=task/'results'/'amplitude_c813950b'/'status'/(label+'.json')
    status.parent.mkdir(parents=True,exist_ok=True)
    status.write_text(json.dumps(rec,indent=2)+'\n')
    command('git','config','user.name','q151 amplitude Actions c813950b')
    command('git','config','user.email','q151-mechanics@users.noreply.github.com')
    command('git','add',str(dest),str(status))
    if command('git','diff','--cached','--quiet',check=False).returncode==0:return
    print(command('git','commit','-m',f'q151 amplitude {label} {a.stage} run {run}').stdout,flush=True)
    attempt=0
    while True:
        attempt+=1
        pull=command('git','pull','--rebase','--no-stat','origin','main',check=False)
        print(pull.stdout,flush=True)
        if pull.returncode:
            time.sleep(min(30,2*attempt));continue
        diff=command('git','diff',source,'origin/main','--','README.md')
        if diff.stdout:
            print('ROOT RULE CHANGE SINCE RUN SOURCE:\n'+diff.stdout,flush=True)
        push=command('git','push','origin','HEAD:main',check=False)
        print(push.stdout,flush=True)
        if push.returncode==0:break
        time.sleep(min(30,2*attempt))
if __name__=='__main__':main()
