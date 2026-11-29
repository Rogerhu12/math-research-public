#!/usr/bin/env python3
"""One native invocation of the published H9/C9 source; no retry or math import."""
import datetime, hashlib, importlib.metadata, json, os, resource, subprocess, sys, time
from pathlib import Path

SOURCE_SHA = '07fde4b37d9e882067805498b50a70aaeac275fa546d199e9bb414fcb4f2bec1'
INPUT_SHA = '5a8e55695e268f4fa2fbb612ecafb4aba0d54518483a6e92e11d3aacea30bc2d'
INVOCATION = 'ISP-8542-20261129-H9C9-3505-first'
STEM = '2026-11-29-unit1111-zero-degree-two-H9-C9-seven-original-QQ-field-first-8542'
repo = Path(sys.argv[1])
published_commit = sys.argv[2]
notes = repo / 'topics/invariant-subspace-problem/notes'
runtime = Path('/workspace/scratch/8542378f2b73/runtime-deps')
staging = Path('/workspace/scratch/8542378f2b73/staging')
run_dir = Path('/tmp/isp-8542-git-storage-20261129') / INVOCATION
source = (notes / (STEM + '.py')).read_bytes()
input_bytes = (notes / (STEM + '-input.md')).read_bytes()
if hashlib.sha256(source).hexdigest() != SOURCE_SHA:
    raise SystemExit('published source identity differs; not invoked')
if hashlib.sha256(input_bytes).hexdigest() != INPUT_SHA:
    raise SystemExit('published input identity differs; not invoked')
sys.path.insert(0, str(runtime))
if importlib.metadata.version('python-flint') != '0.9.0':
    raise SystemExit('runtime distribution identity differs; not invoked')
run_dir.mkdir(parents=True, exist_ok=True)
frozen_source = run_dir / (STEM + '.py')
frozen_source.write_bytes(source)
frozen_source.chmod(0o444)
stdout_path = run_dir / 'first.stdout'
stderr_path = run_dir / 'first.stderr'
receipt_path = staging / (INVOCATION + '-execution.json')
def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()
def emit(data):
    print(json.dumps(data, ensure_ascii=False, separators=(',', ':')), flush=True)
env = dict(os.environ)
env['PYTHONPATH'] = str(runtime) + (os.pathsep + env['PYTHONPATH'] if env.get('PYTHONPATH') else '')
env['PYTHONUNBUFFERED'] = '1'
# This exclusive marker is acquired only after all nonmathematical preparation.
fd = os.open(run_dir / 'invoked.once', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
os.write(fd, b'One mathematical invocation; never restart this identity.\n')
os.close(fd)
start_utc = utc()
started = time.perf_counter()
base = {'invocation': INVOCATION, 'kind': 'one-native-terminal-mathematical-invocation',
        'publishedCommit': published_commit, 'sourceSha256': SOURCE_SHA,
        'sourceBytes': len(source), 'inputSha256': INPUT_SHA, 'inputBytes': len(input_bytes),
        'python': sys.version.split()[0], 'pythonFlint': '0.9.0',
        'mathematicalWallLimitSeconds': 120, 'addressSpaceLimitBytes': 1024**3,
        'externalWallLimitSeconds': 135, 'startUTC': start_utc, 'attempt': 1}
emit(dict(base, status='running'))
timed_out = False
with stdout_path.open('wb') as out, stderr_path.open('wb') as err:
    try:
        proc = subprocess.run([sys.executable, '-u', str(frozen_source)],
                              cwd=run_dir, env=env, stdout=out, stderr=err, timeout=135)
        returncode = proc.returncode
    except subprocess.TimeoutExpired:
        timed_out = True
        returncode = -9
elapsed = time.perf_counter() - started
stdout = stdout_path.read_bytes()
stderr = stderr_path.read_bytes()
records = []
for line in stdout.decode('utf-8', errors='replace').splitlines():
    try:
        item = json.loads(line)
    except json.JSONDecodeError:
        continue
    if isinstance(item, dict) and 'stage' in item:
        records.append(item)
last = records[-1] if records else {}
terminal = [r for r in records if r.get('stage') == 'new_whole_QQ_field_literal_old_unit_original_return']
final = [r for r in records if r.get('stage') in
         ('new_degree_two_seven_original_complete_outcome', 'new_entire_degree_two_original_unit')]
stage_counts = {}
for r in records:
    stage_counts[r['stage']] = stage_counts.get(r['stage'], 0) + 1
result = dict(base, endUTC=utc(), elapsedSeconds=elapsed, returncode=returncode,
              externalTimeout=timed_out, peakRSSKiB=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
              stdoutBytes=len(stdout), stdoutSha256=hashlib.sha256(stdout).hexdigest(),
              stderrBytes=len(stderr), stderrSha256=hashlib.sha256(stderr).hexdigest(),
              returnedRecords=len(records), returnedStageCounts=stage_counts,
              lastReturnedStage=last.get('stage'), completedOrdinaryFieldTerminals=len(terminal),
              finalOutcomeReturned=bool(final),
              entireNamedDegreeTwoChartExcluded=bool(final and final[-1].get('entireNamedDegreeTwoChartExcluded')),
              noRestart=True, unreturnedWorkFrozen=True,
              rawOutputsTemporaryOnly=True)
receipt_path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
emit({'execution': result, 'temporaryStdout': str(stdout_path), 'temporaryStderr': str(stderr_path),
      'receipt': str(receipt_path)})
if final:
    emit({'returnedFinalOutcome': final[-1]})
if stderr:
    emit({'stderrTail': stderr.decode('utf-8', errors='replace')[-4000:]})
