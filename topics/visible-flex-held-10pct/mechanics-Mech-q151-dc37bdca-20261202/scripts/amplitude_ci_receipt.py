"""Publish small engineering receipts; physical arrays remain Actions artifacts."""
import argparse,datetime,hashlib,json,os,re,shutil,subprocess,time
from pathlib import Path

def command(*a,check=True,env=None):
    return subprocess.run(a,check=check,text=True,stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT,env=env)

def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--stage',choices=['start','progress','finish'],required=True)
    p.add_argument('--case',required=True);p.add_argument('--level',required=True)
    p.add_argument('--mode',required=True);p.add_argument('--label')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--states',type=Path,required=True)
    a=p.parse_args()
    task=Path(__file__).resolve().parents[1]
    run=os.environ['GITHUB_RUN_ID'];source=os.environ['GITHUB_SHA']
    label=a.label or a.case+'-'+a.level+'-'+a.mode
    if not re.fullmatch(r'[A-Za-z0-9_.-]+',label):
        raise ValueError('unsafe receipt label')
    if a.stage=='progress' and run=='46933018738' and label=='fold-H150-a30-P-F24-L12x16':
        try:
            from amplitude_oneoff_selfcheck_c813950b import maybe_run
            maybe_run(a.out,a.states,label)
        except Exception as err:
            # Optional software verification must never interrupt frozen mechanics.
            print(json.dumps(dict(event='software_check_not_completed',
                                  error_type=type(err).__name__)),flush=True)
    dest=task/'results'/'amplitude_c813950b'/'runs'/run/label
    dest.mkdir(parents=True,exist_ok=True)
    hashes={};expected_states={};copied=[]
    if a.stage!='start':
        for f in sorted(a.out.glob('*')):
            if not f.is_file() or f.suffix not in ('.json','.csv') or f.stat().st_size>=1000000:
                continue
            raw=f.read_bytes()
            if f.suffix=='.json':
                try:
                    data=json.loads(raw)
                except (ValueError,UnicodeDecodeError):
                    continue  # A concurrent incomplete progress write is not a receipt.
                for row in data.get('records',[]) if isinstance(data,dict) else []:
                    state=row.get('state',{})
                    if 'file' in state and 'sha256' in state:
                        expected_states[state['file']]=state['sha256']
            hashes[f.name]=hashlib.sha256(raw).hexdigest()
            (dest/f.name).write_bytes(raw);copied.append(f.name)
        for name,expected in expected_states.items():
            f=a.states/name
            if f.is_file():
                actual=digest(f)
                if actual!=expected:
                    raise ValueError('state hash mismatch: '+name)
                hashes['states/'+name]=actual
    before=command('git','rev-parse','HEAD:README.md').stdout.strip()
    rec=dict(run_id=run,source_commit=source,label=label,stage=a.stage,
             at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
             status='running' if a.stage!='finish' else
                    'read each numerical receipt; no automatic acceptance',
             root_readme_blob=before,hashes=hashes,copied_small_files=copied)
    (dest/'run.json').write_text(json.dumps(rec,indent=2)+'\n')
    status=task/'results'/'amplitude_c813950b'/'status'/(label+'.json')
    status.parent.mkdir(parents=True,exist_ok=True)
    status.write_text(json.dumps(rec,indent=2)+'\n')
    command('git','config','user.name','q151 amplitude Actions c813950b')
    command('git','config','user.email','q151-mechanics@users.noreply.github.com')
    command('git','add',str(dest),str(status))
    if command('git','diff','--cached','--quiet',check=False).returncode:
        print(command('git','commit','-m',
            f'q151 amplitude {label} {a.stage} run {run}').stdout,flush=True)
    attempt=0
    while True:
        attempt+=1
        pull=command('git','pull','--rebase','--no-stat','origin','main',check=False)
        print(pull.stdout,flush=True)
        if pull.returncode:
            conflicts=command('git','diff','--name-only','--diff-filter=U').stdout.splitlines()
            # The current-run receipt can supersede its own earlier heartbeat.
            owned={str(status.relative_to(Path.cwd()))}
            owned.update(str(f.relative_to(Path.cwd())) for f in dest.glob('*') if f.is_file())
            if conflicts and set(conflicts)<=owned:
                command('git','checkout','--theirs','--',*conflicts)
                command('git','add','--',*conflicts)
                env=dict(os.environ,GIT_EDITOR='true')
                resumed=command('git','rebase','--continue',check=False,env=env)
                print(resumed.stdout,flush=True)
                if resumed.returncode:
                    raise RuntimeError('owned receipt rebase remains unresolved')
            elif conflicts:
                raise RuntimeError('unowned rebase conflict: '+repr(conflicts))
            else:
                time.sleep(min(30,2*attempt));continue
        after=command('git','rev-parse','HEAD:README.md').stdout.strip()
        if after!=before:
            diff=command('git','diff',before,after).stdout
            (dest/'root_rules_changed.diff').write_text(diff)
            rec.update(root_readme_blob=after,root_rules_changed=True,
                       previous_root_readme_blob=before)
            for f in (dest/'run.json',status):
                f.write_text(json.dumps(rec,indent=2)+'\n')
            command('git','add',str(dest),str(status))
            command('git','commit','-m',f'q151 root rule change requires review run {run}')
            print('ROOT RULE CHANGE; REVIEW BEFORE CONTINUING:\n'+diff,flush=True)
        push=command('git','push','origin','HEAD:main',check=False)
        print(push.stdout,flush=True)
        if push.returncode==0:
            if after!=before:
                raise SystemExit(75)
            break
        time.sleep(min(30,2*attempt))

if __name__=='__main__':
    main()
