"""Publish only this session's small software-check receipts; never a mechanics result."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import time

BASE = Path(__file__).resolve().parents[1]
REQUEST = BASE/'parameters/software_checks_request_4f20805d.json'


def command(*args, check=True):
    return subprocess.run([str(x) for x in args], cwd=BASE, check=check,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def write(path, record):
    staging = path.with_suffix('.tmp')
    staging.write_text(json.dumps(record,indent=2,allow_nan=False)+'\n')
    staging.replace(path)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',required=True,type=Path)
    a=p.parse_args()
    run=os.environ['GITHUB_RUN_ID']
    attempt=os.environ['GITHUB_RUN_ATTEMPT']
    if not run.isdecimal() or not attempt.isdecimal():
        raise ValueError('Invalid run identity')
    if os.environ.get('GITHUB_REPOSITORY')!='Rogerhu12/math-research-public':
        raise ValueError('Unexpected repository')
    source=os.environ['GITHUB_SHA']
    actual=command('git','rev-parse','HEAD').stdout.strip()
    if actual!=source:
        raise ValueError('Software checkout changed before publication')
    repo=Path(command('git','rev-parse','--show-toplevel').stdout.strip())
    dest=BASE/'results/software_4f20805d'/run/('attempt-'+attempt)
    dest.mkdir(parents=True,exist_ok=True)
    files={}
    if a.out.is_dir():
        for entry in sorted(a.out.rglob('*')):
            if (not entry.is_file() or entry.is_symlink() or entry.suffix not in ('.json','.csv','.txt')
                    or entry.stat().st_size>=1_000_000):
                continue
            rel=entry.relative_to(a.out)
            target=dest/'output'/rel
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(entry,target)
            files[str(rel)]=dict(bytes=entry.stat().st_size,sha256=sha(entry))
    request=json.loads(REQUEST.read_bytes())
    before=command('git','rev-parse','HEAD:README.md').stdout.strip()
    topic='topics/visible-flex-held-10pct/README.md'
    topic_before=command('git','rev-parse','HEAD:'+topic).stdout.strip()
    expected=request['expected_rule_blobs']
    rules_changed=(before!=expected['root'] or topic_before!=expected['topic'])
    record=dict(schema='q151-software-publication-4f20805d-v1',
        session='Mech-q151-4f20805d-20261202',run_id=run,attempt=attempt,
        source_sha=source,actual_checkout_sha=actual,
        check_step=os.environ.get('SOFTWARE_STATUS','unknown'),
        scope='Only small-output reproduction and manufactured software checks; no new physical equilibrium or field integration.',
        source_request_sha256=sha(REQUEST),suite_script_sha256=sha(BASE/'scripts/software_suite_4f20805d.py'),
        publisher_sha256=sha(Path(__file__)),requirements_sha256=sha(BASE/'requirements.txt'),
        outputs=files,at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        root_readme_blob=before,topic_readme_blob=topic_before,
        rules_need_review=rules_changed,new_physical_results_accepted=False)
    if rules_changed:
        for label,old,new in [('root',expected['root'],before),('topic',expected['topic'],topic_before)]:
            if old!=new:
                diff=command('git','diff',old,new,check=False).stdout
                (dest/(label+'_rules_initial.diff')).write_text(diff)
                print(label+' rules differ from the reviewed request:\n'+diff,flush=True)
    receipt=dest/'run.json'
    write(receipt,record)
    command('git','config','user.name','q151 engineering software')
    command('git','config','user.email','q151-mechanics@users.noreply.github.com')
    owned=str(dest.relative_to(repo))
    command('git','add','--',owned)
    if command('git','diff','--cached','--quiet',check=False).returncode:
        print(command('git','commit','-m',f'q151 isolated software receipts {run}/{attempt}').stdout,flush=True)
    count=0
    while True:
        count+=1
        pull=command('git','pull','--rebase','--no-stat','origin','main',check=False)
        print(pull.stdout,flush=True)
        if pull.returncode:
            conflicts=command('git','diff','--name-only','--diff-filter=U').stdout.splitlines()
            if conflicts:
                raise RuntimeError('Rebase conflict retained for recovery: '+repr(conflicts))
            time.sleep(min(30,2*count))
            continue
        after=command('git','rev-parse','HEAD:README.md').stdout.strip()
        topic_after=command('git','rev-parse','HEAD:'+topic).stdout.strip()
        if after!=before or topic_after!=topic_before:
            for label,old,new in [('root',before,after),('topic',topic_before,topic_after)]:
                if old!=new:
                    diff=command('git','diff',old,new).stdout
                    (dest/(label+'_rules_changed.diff')).write_text(diff)
                    print(label+' rules changed; review required:\n'+diff,flush=True)
            rules_changed=True
            record.update(root_readme_blob=after,topic_readme_blob=topic_after,rules_need_review=True)
            write(receipt,record)
            command('git','add','--',owned)
            if command('git','diff','--cached','--quiet',check=False).returncode:
                command('git','commit','-m',f'q151 software rules changed {run}/{attempt}')
            before,topic_before=after,topic_after
        pushed=command('git','push','origin','HEAD:main',check=False)
        print(pushed.stdout,flush=True)
        if pushed.returncode==0:
            return 75 if rules_changed else 0
        time.sleep(min(30,2*count))


if __name__=='__main__':
    raise SystemExit(main())
