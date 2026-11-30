"""Regenerate each twofold large-amplitude shoulder and verify its entire material annulus."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

TOPIC = 'topics/visible-flexible-closed-surface'
PUBLIC = 'Rogerhu12/math-research-public'
PRIVATE = 'Rogerhu12/math-research'
SCIENCE = '9d3db71cc527d67951a62e55340e713330d62521'
RULES = {
    PUBLIC: {'README.md': '99c5ad8d06e939e6cfbbab1afdeffa5463f15f18',
             TOPIC + '/README.md': '0fcd0958b4c11d310601a8add083087d6c038b90'},
    PRIVATE: {'README.md': '1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a'},
}
HISTORICAL = '5778bee4c19c6f878e2039876a9b250e940b7b4d0d9f949b1982bf6cebf5a5b8'


def emit(stage, **fields):
    stamp = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
    print(json.dumps(dict(stage=stage, utc=stamp, **fields), allow_nan=False), flush=True)


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def read(path):
    return json.loads(path.read_text())


def main():
    root = Path(os.environ['RUNNER_TEMP']) / 'r262-twofold-amplitudes'
    root.mkdir()
    token = os.environ.pop('MR_TOKEN')
    science_env = os.environ.copy()
    envs = {PUBLIC: dict(science_env), PRIVATE: dict(science_env)}
    envs[PRIVATE].update(GIT_TERMINAL_PROMPT='0', GIT_CONFIG_COUNT='2',
        GIT_CONFIG_KEY_0='credential.helper', GIT_CONFIG_VALUE_0='',
        GIT_CONFIG_KEY_1='credential.helper',
        GIT_CONFIG_VALUE_1='!f() { printf "username=x-access-token\\npassword=%s\\n" "$R262_PRIVATE_TOKEN"; }; f',
        R262_PRIVATE_TOKEN=token)
    del token

    def git(repo, *args, capture=False):
        loc = root / repo.split('/')[-1]
        result = subprocess.run(['git', '-C', str(loc), *map(str, args)], check=True,
                env=envs[repo], text=True, stdout=subprocess.PIPE if capture else (subprocess.DEVNULL if repo == PRIVATE else None),
                stderr=subprocess.DEVNULL if repo == PRIVATE else None)
        return result.stdout.strip() if capture else None

    for repo in RULES:
        location = root / repo.split('/')[-1]
        subprocess.run(['git', 'clone', '--depth=2', '--filter=blob:none', '--sparse',
            '--single-branch', '--branch', 'main', 'https://github.com/' + repo + '.git',
            str(location)], env=envs[repo], check=True,
            stdout=subprocess.DEVNULL if repo == PRIVATE else None,
            stderr=subprocess.DEVNULL if repo == PRIVATE else None)
        paths = ['/README.md', '/QUEUE.md'] if repo == PRIVATE else ['/README.md', '/' + TOPIC + '/README.md']
        git(repo, 'sparse-checkout', 'set', '--no-cone', *paths)

    def pull_rules():
        for repo, expected in RULES.items():
            git(repo, 'pull', '--rebase', 'origin', 'main')
            commit = git(repo, 'rev-parse', 'HEAD', capture=True)
            actual = {path: git(repo, 'rev-parse', 'HEAD:' + path, capture=True) for path in expected}
            info = dict(repository=repo, commit=commit, rule_blobs=actual)
            if repo == PRIVATE:
                queue = root / repo.split('/')[-1] / 'QUEUE.md'
                info['queue_blob'] = git(repo, 'rev-parse', 'HEAD:QUEUE.md', capture=True)
                info['session_in_queue'] = '3f95e8ce' in queue.read_text()
            emit('literal-pull-rebase', **info)
            if actual != expected:
                raise ValueError('Rules changed in ' + repo)

    pull_rules()
    last_pull = time.monotonic()
    scripts = Path(__file__).resolve().parent
    producer = scripts/'3f95_r262_waist_twofold_amplitudes.py'
    verifier = scripts/'3f95_r262_waist_twofold_large_whole.py'
    if sha(producer)!='dbbaf30fbe6517745cc8b9093190248510d11e9b5803ea6b48871eeb4e7c24c1':
        raise ValueError('Changed field producer')
    if sha(verifier)!='d0fb215854f7e93547cb9bebdd391dc40c5ca6899ba4f346d8584b348984a560':
        raise ValueError('Changed continuous verifier')
    historical = {
        '2/25':'a78bebddb9f7519cd66e1d6f593d2531864eea1de17b493a68cba1fd535c6baa',
        '9/50':'bce2e209b288ba0bfdd3ddf6a04f0c058c3fe2f13dd0355868a4e943ef9238d1',
        '23/100':'e990f2c6f38b2aa854fe13ce4b01f572e89ace283bde3c6853d8d011f6c17043',
    }
    def run(label,script,*extra):
        nonlocal last_pull
        cmd = [sys.executable,'-u',str(script),*map(str,extra)]
        out = root/(label+'.jsonl')
        emit('scientific-command', command=cmd, script_sha256=sha(script))
        with out.open('w') as f:
            with subprocess.Popen(cmd,stdout=f,env=science_env,start_new_session=True) as proc:
                try:
                    while proc.poll() is None:
                        if time.monotonic()-last_pull>=40*60:
                            pull_rules()
                            last_pull=time.monotonic()
                        time.sleep(3)
                except BaseException:
                    if proc.poll() is None:
                        os.killpg(proc.pid,signal.SIGTERM)
                    raise
        if proc.returncode:
            raise RuntimeError('Scientific calculation failed for '+label)
        rows = [json.loads(t) for t in out.read_text().splitlines()]
        emit('scientific-result', label=label, report_sha256=sha(out), rows=rows)
        return rows
    import numpy
    import scipy
    emit('runtime', science=SCIENCE, driver_sha256=sha(Path(__file__)), trigger=os.environ['GITHUB_SHA'],
         python=sys.version, numpy=numpy.__version__, scipy=scipy.__version__)
    for amplitude,reference in historical.items():
        folder=amplitude.replace('/','-')
        rows=run('generate-'+folder,producer,'--amplitude',amplitude,'--out',root/'fields',
                 '--mode',72,'--angles',304,'--cells',144,'--step','.00032','--observation',289,457)
        path=root/'fields'/folder/'compensated-m72.npz'
        field=sha(path)
        if len(rows)!=2 or any(row['field']!=field or row['amplitude']!=amplitude for row in rows):
            raise ValueError('Actual archive does not match producer')
        result=run('prove-'+folder,verifier,'--amplitude',amplitude,path)
        if len(result)!=1 or result[0]['field']!=field or result[0]['integration_sites']!=[144,21,8192]:
            raise ValueError('Geometry or coverage mismatch')
        emit('own-complete-shoulder', amplitude=amplitude, field=field, local_archive_matched=(reference==field),
             upper=result[0]['exact_upper'])
    pull_rules()


if __name__=='__main__':
    main()
