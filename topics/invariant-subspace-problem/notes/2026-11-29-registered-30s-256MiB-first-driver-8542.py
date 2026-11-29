#!/usr/bin/env python3
"""Invoke one registered first source once; this driver contains no mathematical preflight."""
import datetime, hashlib, importlib.metadata, json, os, resource, subprocess, sys, time
from pathlib import Path
repo, commit, stem, source_sha, input_sha, invocation, runtime = sys.argv[1:]
repo, runtime = Path(repo), Path(runtime)
topic = 'topics/invariant-subspace-problem/notes/'
def git_bytes(path):
    return subprocess.run(['git', 'show', commit+':'+path], cwd=repo,
                          check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout
source = git_bytes(topic+stem+'.py')
input_bytes = git_bytes(topic+stem+'-input.md')
if hashlib.sha256(source).hexdigest() != source_sha:
    raise SystemExit('registered source bytes differ; no mathematical invocation')
if hashlib.sha256(input_bytes).hexdigest() != input_sha:
    raise SystemExit('registered input bytes differ; no mathematical invocation')
sys.path.insert(0, str(runtime))
if importlib.metadata.version('python-flint') != '0.9.0':
    raise SystemExit('runtime version differs; no mathematical invocation')
run_dir = Path('/tmp/isp-8542-first-runs')/invocation
run_dir.mkdir(parents=True, exist_ok=True)
frozen = run_dir/(stem+'.py')
frozen.write_bytes(source)
frozen.chmod(0o444)
def utc(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def emit(item): print(json.dumps(item, ensure_ascii=False, separators=(',', ':')), flush=True)
env = dict(os.environ)
env['PYTHONPATH'] = str(runtime)+(os.pathsep+env['PYTHONPATH'] if env.get('PYTHONPATH') else '')
env['PYTHONUNBUFFERED'] = '1'
base = dict(invocation=invocation, kind='registered-unique-half-four-dimensional-first-invocation', publishedCommit=commit,
            sourceSha256=source_sha, sourceBytes=len(source), inputSha256=input_sha,
            inputBytes=len(input_bytes), python=sys.version.split()[0], pythonFlint='0.9.0',
            innerWallLimitSeconds=30, addressSpaceLimitBytes=256*1024**2, outerWallLimitSeconds=35,
            attempt=1, rawOutputsTemporaryOnly=True)
fd = os.open(run_dir/'invoked.once', os.O_CREAT|os.O_EXCL|os.O_WRONLY, 0o600)
os.write(fd, b'One mathematical invocation; do not restart this identity.\n')
os.close(fd)
base['startUTC'] = utc()
emit(dict(base, status='running'))
start = time.perf_counter()
out_path, err_path = run_dir/'first.stdout', run_dir/'first.stderr'
external_timeout = False
with out_path.open('wb') as out, err_path.open('wb') as err:
    try:
        child = subprocess.run([sys.executable, '-u', str(frozen)], cwd=run_dir,
                               env=env, stdout=out, stderr=err, timeout=35)
        code = child.returncode
    except subprocess.TimeoutExpired:
        external_timeout, code = True, -9
elapsed = time.perf_counter()-start
out, err = out_path.read_bytes(), err_path.read_bytes()
receipt = dict(base, endUTC=utc(), elapsedSeconds=elapsed, returncode=code,
               externalTimeout=external_timeout,
               peakRSSKiB=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
               stdoutBytes=len(out), stdoutSha256=hashlib.sha256(out).hexdigest(),
               stderrBytes=len(err), stderrSha256=hashlib.sha256(err).hexdigest(),
               noRestart=True, unreturnedWorkFrozen=True)
receipt_path = run_dir/'execution.json'
receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2)+'\n')
emit(dict(execution=receipt, temporaryStdout=str(out_path), temporaryStderr=str(err_path),
          receipt=str(receipt_path)))
if err:
    emit(dict(stderrTail=err.decode('utf-8', errors='replace')[-4000:]))
