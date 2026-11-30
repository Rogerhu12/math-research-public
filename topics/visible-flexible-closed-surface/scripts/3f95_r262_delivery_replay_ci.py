"""Rebuild the original R262 fields, three physical STLs and this field's full certificate."""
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
SCIENCE = '24731b16a85b6025b2efaeed656a59794d4f8216'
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
    root = Path(os.environ['RUNNER_TEMP']) / 'actual-r262-recovery'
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
    next_pull = time.monotonic() + 40 * 60
    git(PUBLIC, 'fetch', '--depth=1', '--filter=blob:none', 'origin', SCIENCE)
    if git(PUBLIC, 'rev-parse', 'FETCH_HEAD', capture=True) != SCIENCE:
        raise ValueError('Incorrect scientific source')
    frozen = root / 'science'
    frozen.mkdir()
    checkout = root / PUBLIC.split('/')[-1]
    with subprocess.Popen(['git', '-C', str(checkout), 'archive', SCIENCE, TOPIC],
            stdout=subprocess.PIPE, env=envs[PUBLIC]) as source:
        subprocess.run(['tar', '-x', '-C', str(frozen)], stdin=source.stdout, check=True)
        source.stdout.close()
        if source.wait():
            raise RuntimeError('Frozen science archive failed')
    scripts = frozen / TOPIC / 'scripts'
    work = root / 'fields'
    final = work / 'h2-c2-m48-g12-04r1'
    mesh, certificate = root / 'stls', root / 'certificate'
    seen = set()

    def fields():
        ledger = work / 'regenerated-fields.json'
        if not ledger.is_file():
            return []
        try:
            rows = read(ledger)
        except json.JSONDecodeError:
            return []
        for row in rows:
            if row['stage'] in seen:
                continue
            filename = Path(row['field'])
            if sha(filename) != row['field_sha256'] or row['accepted_steps'] != 1:
                raise ValueError('Invalid accepted field ledger')
            seen.add(row['stage'])
            emit('accepted-field', name=row['stage'], sha256=row['field_sha256'],
                 historical_match=row['historical_bytes_matched'],
                 independent_peak=row['independent_observer_after']['metric_peak'])
        return rows

    def command(name, *args):
        nonlocal next_pull
        script = scripts / name
        cmd = [sys.executable, '-u', str(script), '--scripts', str(scripts), *map(str, args)]
        log = root / (script.stem + '.log')
        emit('scientific-command', command=cmd, script_sha256=sha(script))
        with log.open('w') as output:
            with subprocess.Popen(cmd, stdout=output, stderr=subprocess.STDOUT,
                    env=science_env, start_new_session=True) as proc:
                try:
                    while proc.poll() is None:
                        if time.monotonic() >= next_pull:
                            pull_rules()
                            next_pull = time.monotonic() + 40 * 60
                        fields()
                        time.sleep(4)
                except BaseException:
                    if proc.poll() is None:
                        os.killpg(proc.pid, signal.SIGTERM)
                    raise
        emit('scientific-command-ended', script=name, returncode=proc.returncode, log_sha256=sha(log))
        if proc.returncode:
            with log.open('rb') as output:
                output.seek(max(0, log.stat().st_size - 2500))
                print(output.read().decode(errors='replace'), flush=True)
            raise RuntimeError('Scientific step failed: ' + name)

    import numpy
    import scipy
    emit('runtime', science=SCIENCE, driver_sha256=sha(Path(__file__)), trigger=os.environ['GITHUB_SHA'],
         python=sys.version, numpy=numpy.__version__, scipy=scipy.__version__)
    command('3f95_r262_reconstruct.py', '--directory', work)
    rows = fields()
    if len(rows) != 4:
        raise ValueError('Four actual accepted fields required')
    field = sha(final / 'result.json.field.npz')
    if rows[-1]['field_sha256'] != field or read(final / 'result.json')['field_sha256'] != field:
        raise ValueError('Fourth result/ledger/physical archive disagree')
    command('3f95_r262_export_meshes.py', '--work', work, '--field-dir', final, '--out', mesh)
    identity = read(mesh / 'identity.json')
    if identity['field_sha256'] != field or set(identity['mesh_sha256']) != {'0', '1/4', '1/2'}:
        raise ValueError('Export not bound to three fourth-field meshes')
    emit('actual-three-meshes', **identity)
    command('3f95_r262_certify.py', '--work', work, '--field-dir', final, '--out', certificate)
    result = read(certificate / 'summary.json')
    if result['field_sha256'] != field or result['grid_sha256'] != sha(final / 'grid.json'):
        raise ValueError('Certificate does not certify the actual recovered fourth field')
    emit('same-field-continuous-certificate', **result)
    emit('complete', historical_final_field=(field == HISTORICAL),
         all_three_historical_meshes=all(identity['historical_mesh_equal'].values()),
         field=field, grid=result['grid_sha256'], mesh_receipt_sha256=sha(mesh / 'identity.json'),
         own_full_certificate_sha256=sha(certificate / 'summary.json'))
    pull_rules()


if __name__ == '__main__':
    main()
