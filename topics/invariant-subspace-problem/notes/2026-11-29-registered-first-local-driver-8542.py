#!/usr/bin/env python3
"""Run a registered source with its fixed stdin; retain explicit transport-failure accounting."""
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
repair_tag = 'ISP-8542-20261201-unit311-pzero-qopen-chi-zero-nine-original-S12-first-stdin-repair'
prior_elapsed, process_attempt, child_timeout = 0.0, 1, 135.0
transport_repair = None
if invocation == repair_tag:
    transport_repair = json.loads(git_bytes('topics/invariant-subspace-problem/notes/2026-12-01-unit311-chi-zero-4206-input-transport-failure-and-fixed-budget-continuation-8542.json'))
    prior = transport_repair['execution']
    assert transport_repair['kind'] == 'pre-mathematical-input-transport-failure'
    assert prior['invocation'] == 'ISP-8542-20261201-unit311-pzero-qopen-chi-zero-nine-original-S12-first'
    assert prior['sourceSha256'] == source_sha and prior['inputSha256'] == input_sha
    assert prior['returncode'] == 1 and prior['stdoutBytes'] == 0
    assert prior['stderrSha256'] == '5c5f8b4f992b5a613b3e5472ba3d5799900491f585535b205656cfc66cb3b591'
    assert transport_repair['error']['sourceLine'] == 30
    assert transport_repair['sourceConstructionStarted'] is False
    assert transport_repair['mathematicalCheckpoints'] == 0
    prior_elapsed = prior['elapsedSeconds']
    assert prior_elapsed == 0.06406494600000201
    process_attempt, child_timeout = 2, 120.0-prior_elapsed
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
base = dict(invocation=invocation, kind='unique-native-first-invocation', publishedCommit=commit,
            sourceSha256=source_sha, sourceBytes=len(source), inputSha256=input_sha,
            inputBytes=len(input_bytes), python=sys.version.split()[0], pythonFlint='0.9.0',
            innerWallLimitSeconds=120, addressSpaceLimitBytes=1024**3, outerWallLimitSeconds=135,
            attempt=process_attempt, rawOutputsTemporaryOnly=True,
            fixedParameterTransport='hash-verified bytes passed directly to stdin',
            precedingInputFailureSeconds=prior_elapsed,
            effectiveChildTimeoutSeconds=child_timeout,
            cumulativeChildWallLimitSeconds=120 if transport_repair else None,
            initializedMathematicalAttempt=1)
fd = os.open(run_dir/'invoked.once', os.O_CREAT|os.O_EXCL|os.O_WRONLY, 0o600)
os.write(fd, b'One invocation of this registered execution identity; do not restart.\n')
os.close(fd)
base['startUTC'] = utc()
emit(dict(base, status='running'))
start = time.perf_counter()
out_path, err_path = run_dir/'first.stdout', run_dir/'first.stderr'
external_timeout = False
with out_path.open('wb') as out, err_path.open('wb') as err:
    try:
        child = subprocess.run([sys.executable, '-u', str(frozen)], cwd=run_dir,
                               env=env, input=input_bytes, stdout=out, stderr=err, timeout=child_timeout)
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
               noRestart=True, unreturnedWorkFrozen=True,
               combinedChildElapsedSeconds=prior_elapsed+elapsed,
               processAttempt=process_attempt,
               precedingInputFailureRun=46590987401 if transport_repair else None)
receipt_path = run_dir/'execution.json'
receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2)+'\n')
emit(dict(execution=receipt, temporaryStdout=str(out_path), temporaryStderr=str(err_path),
          receipt=str(receipt_path)))
if err:
    emit(dict(stderrTail=err.decode('utf-8', errors='replace')[-4000:]))
