"""Actual closed return fit; only small progress and pull receipts persist."""
import datetime, hashlib, json, os, shutil, subprocess, time
from pathlib import Path
ROOT=Path(os.environ["RUNNER_TEMP"])/"visible-flex-bearing-joint-response-3f95"
PUB,PRI=ROOT/"public",ROOT/"private"
TOP="topics/visible-flexible-closed-surface/"
NOTE=TOP+"notes/2026-12-01-3f95-full-bearing-response-live.md"
EXPECTED=("7995ed481ede27c17bd5bc67b80604612403a328","0fcd0958b4c11d310601a8add083087d6c038b90","ed9da425aff9f33396e31bb43abfdf086c20f3f7")
HELPER='!f() { printf "username=x-access-token\\npassword=%s\\n" "$VISIBLE_SYNC_TOKEN"; }; f'
pulls,reports=[],{}
status,source_head="preparing",None
def git(repo,*args,private=False,check=True):
 token=os.environ.get("MR_TOKEN" if private else "GITHUB_TOKEN","")
 command=["git","-c","gc.auto=0","-c","maintenance.auto=false","-c","pack.threads=1","-c","credential.helper="+HELPER]
 if repo is not None:command+=["-C",str(repo)]
 r=subprocess.run(command+list(args),text=True,capture_output=True,env={**os.environ,"VISIBLE_SYNC_TOKEN":token,"GIT_EDITOR":"true"})
 if check and r.returncode:raise RuntimeError("git "+args[0]+": "+r.stderr[-1800:])
 return r
def check_blob(repo,path,expected,private=False):
 actual=git(repo,"rev-parse","HEAD:"+path,private=private).stdout.strip()
 if actual!=expected:
  print("CHANGED_README",path,actual,("new private instructions require authorized inspection" if private else git(repo,"diff",expected,actual,check=False).stdout),flush=True)
  raise RuntimeError("changed instructions require current research review")
def sync():
 record={"utc":datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),"runner":os.environ["GITHUB_RUN_ID"]}
 if os.environ.get("MR_TOKEN"):
  try:
   if not PRI.exists():
    git(None,"clone","--filter=blob:none","--sparse","--depth=1","--no-tags","https://github.com/Rogerhu12/math-research.git",str(PRI),private=True)
    git(PRI,"sparse-checkout","set","--no-cone","/README.md","/QUEUE.md",private=True)
   git(PRI,"pull","--rebase","--no-tags","origin","main",private=True)
   check_blob(PRI,"README.md",EXPECTED[2],True)
   own=[line for line in (PRI/"QUEUE.md").read_text().splitlines() if "visible-flexible-closed-surface" in line]
   if len(own)!=1 or "进行中（Astra-visible-flex-3f95e8ce-20261129 / 2026-11-29）" not in own[0]:raise RuntimeError("own private QUEUE status changed")
   record["private"]=git(PRI,"rev-parse","HEAD",private=True).stdout.strip()
  except Exception as e:
   if "changed" in str(e):raise
   record["private_error"]="private synchronization failed; no private pull claimed"
 else:record["private_error"]="MR_TOKEN unavailable; no private pull claimed"
 git(PUB,"pull","--rebase","--no-tags","origin","main")
 check_blob(PUB,"README.md",EXPECTED[0]);check_blob(PUB,TOP+"README.md",EXPECTED[1])
 record["public"]=git(PUB,"rev-parse","origin/main").stdout.strip();record["README_blobs"]=EXPECTED
 pulls.append(record);print("ACTUAL_RESEARCH_PULL",json.dumps(record,ensure_ascii=False),flush=True)
def publish():
 while True:
  sync()
  data={"run":os.environ["GITHUB_RUN_ID"],"source_head":source_head,"status":status,"pulls":pulls,"completed_layers":reports,"coverage_scope":"numerical observations of all six charts and independent times, with both bounded wings held","closed_surface_completed":False}
  fence=chr(96)*3
  body="# Joint moving-bearing and full return solves and literal pull receipts\n\nThe complete six-chart field is observed at all listed grid points. Reconstruct the literal two collar traces with the trace exporter, then run the two-bearing-rims normal solver. Arrays stay temporary.\n\n"+fence+"json\n"+json.dumps(data,ensure_ascii=False,indent=2)+"\n"+fence+"\n"
  if len(body.encode())>=90000:raise RuntimeError("summary unexpectedly large")
  (PUB/NOTE).parent.mkdir(parents=True,exist_ok=True);(PUB/NOTE).write_text(body)
  git(PUB,"add",NOTE)
  if git(PUB,"diff","--cached","--quiet",check=False).returncode:git(PUB,"commit","-m","Record actual full waist return fit and dual pull receipts")
  result=git(PUB,"push","origin","HEAD:main",check=False)
  if result.returncode==0:print("PUBLISHED",git(PUB,"rev-parse","HEAD").stdout.strip(),flush=True);return
  if any(x in result.stderr for x in ("[rejected]","non-fast-forward","fetch first","cannot lock ref")):
   print("Non-fast-forward; immediately rebase and retry.",flush=True);continue
  raise RuntimeError("push failed: "+result.stderr[-1800:])
def main():
 global status,source_head
 ROOT.mkdir(parents=True,exist_ok=True)
 git(None,"clone","--filter=blob:none","--sparse","--depth=1","--no-tags","https://github.com/Rogerhu12/math-research-public.git",str(PUB))
 git(PUB,"sparse-checkout","set","topics/visible-flexible-closed-surface")
 git(PUB,"config","user.name","Astra visible-flex hosted")
 git(PUB,"config","user.email","41898282+github-actions[bot]@users.noreply.github.com")
 publish();source_head=os.environ["GITHUB_SHA"]
 git(PUB,"fetch","--depth=1","--no-tags","origin",source_head)
 import sys
 frozen=ROOT/"frozen-source";frozen.mkdir()
 # Extract only scientific sources, exactly at the triggering public commit.
 archive=subprocess.Popen(["git","-C",str(PUB),"archive",source_head,TOP+"scripts"],stdout=subprocess.PIPE)
 subprocess.run(["tar","-xf","-","-C",str(frozen)],stdin=archive.stdout,check=True)
 archive.stdout.close()
 if archive.wait()!=0:raise RuntimeError("exact public source archive failed")
 sci=frozen/TOP/"scripts";out=ROOT/"physical";out.mkdir()
 subprocess.run([sys.executable,"-m","pip","install","--disable-pip-version-check","--quiet","--only-binary=:all:","numpy==2.2.6","scipy==1.15.3"],check=True)
 subprocess.run(["node",str(sci/"3f95_strong_waist_closed_bearing_trace_io.cjs"),str(out)],check=True)
 manifest=json.loads((out/"parents.json").read_text());reports["actual-collar-inputs"]={"result":manifest}
 bound=subprocess.run(["node",str(sci/"3f95_strong_waist_closed_bearing_initial_support.cjs"),str(out)],check=True,text=True,stdout=subprocess.PIPE)
 reports["initial-physical-diameter"]={"result":json.loads(bound.stdout)}
 command=[sys.executable,"-u",str(sci/"3f95_strong_waist_bearing_response_stages.py"),str(sci),str(out)]
 status="running complete physical contact exchange with real moving-bearing responses";publish();last_sync=time.monotonic()
 with (out/"compute.log").open("w") as stream:
  process=subprocess.Popen(command,cwd=frozen,stdout=stream,stderr=subprocess.STDOUT)
  try:
   while process.poll() is None:
    time.sleep(10);changed=False
    for path in sorted(out.glob("layer-*.json")):
     if path.name not in reports:
      raw=path.read_bytes();reports[path.name]={"sha256":hashlib.sha256(raw).hexdigest(),"result":json.loads(raw)};changed=True
    if changed or time.monotonic()-last_sync>=2700:publish();last_sync=time.monotonic()
   status="completed" if process.returncode==0 else "failed with exit "+str(process.returncode)
   for path in sorted(out.glob("layer-*.json")):
    raw=path.read_bytes();reports[path.name]={"sha256":hashlib.sha256(raw).hexdigest(),"result":json.loads(raw)}
   publish()
   if process.returncode:
    print((out/"compute.log").read_text()[-9000:],flush=True);raise RuntimeError(status)
  finally:
   if process.poll() is None:process.terminate();process.wait(timeout=30)
if __name__=="__main__":main()
