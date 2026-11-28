#!/usr/bin/env python3
"""One unique new local exact input; preserve real source outcome and small mathematical records."""
import argparse,datetime,hashlib,importlib.metadata,json,os,resource,subprocess,sys,time
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument("--source",required=True);p.add_argument("--sha256",required=True)
p.add_argument("--blob",required=True);p.add_argument("--receipt",required=True)
p.add_argument("--stdout",required=True);p.add_argument("--seconds",type=int,default=135)
a=p.parse_args()
src=Path(a.source);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()==a.sha256
assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==a.blob
assert sys.version_info[:3]==(3,12,14)
assert importlib.metadata.version("python-flint")=="0.9.0"
repo=Path("/workspace/scratch/8542378f2b73/public")
def git(*args):
 return subprocess.check_output(["git",*args],cwd=repo,text=True).strip()
pin=git("rev-parse","HEAD")
expected={"README.md":"99c5ad8d06e939e6cfbbab1afdeffa5463f15f18",
"topics/invariant-subspace-problem/README.md":"5fbd905291dd044c88d35bd9c07ac0e586ff795a"}
rules={k:git("rev-parse","HEAD:"+k) for k in expected}
assert rules==expected
env=os.environ.copy()
for k in ["OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","FLINT_NUM_THREADS"]:env[k]="1"
start=datetime.datetime.now(datetime.timezone.utc).isoformat();t=time.perf_counter()
timedout=False
try:
 r=subprocess.run([sys.executable,"-u",str(src)],cwd=repo,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=a.seconds)
 out,err,rc=r.stdout,r.stderr,r.returncode
except subprocess.TimeoutExpired as ex:
 timedout=True;out=ex.stdout or b"";err=ex.stderr or b"";rc=None
elapsed=time.perf_counter()-t
finished=datetime.datetime.now(datetime.timezone.utc).isoformat()
Path(a.stdout).write_bytes(out)
records=[];unparsed=[]
for line in out.decode("utf-8",errors="replace").splitlines():
 try:
  v=json.loads(line)
  if isinstance(v,dict) and "stage" in v:records.append(v)
  else:unparsed.append(line)
 except Exception:unparsed.append(line)
rec={"schema":"isp-8542-unique-local-exact-execution-v1","session":"Astra-ISP-8542378f-20261127",
"executionKind":"local Linux terminal Python","actionsRun":None,"sourceBasename":src.name,
"sourceBytes":len(raw),"sourceSHA256":a.sha256,"sourceGitBlob":a.blob,"sourceCommit":pin,
"startedUTC":start,"finishedUTC":finished,"elapsedSeconds":elapsed,"sourceExitCode":rc,
"outerTimeout":timedout,"outerSeconds":a.seconds,
"maxChildRSSKiB":resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
"pythonVersion":sys.version,"pythonFlintVersion":importlib.metadata.version("python-flint"),
"rulesGitBlobsRead":rules,"readCommit":pin,"thisDriverPerformsNoPull":True,
"stdoutBytes":len(out),"stdoutSHA256":hashlib.sha256(out).hexdigest(),
"stderrBytes":len(err),"stderrSHA256":hashlib.sha256(err).hexdigest(),
"stderr":err.decode("utf-8",errors="replace"),"unparsedStdout":unparsed,
"mathematicalRecords":records,"ordinaryISPClaim":False,"sourceInvocations":1}
Path(a.receipt).write_text(json.dumps(rec,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({k:v for k,v in rec.items() if k not in ["mathematicalRecords","stderr","unparsedStdout"]},ensure_ascii=False),flush=True)
for v in records:print(json.dumps(v,ensure_ascii=False,separators=(",",":")),flush=True)
if err:print(err.decode("utf-8",errors="replace"),file=sys.stderr,flush=True)
sys.exit(0 if rc==0 and not timedout else 1)
