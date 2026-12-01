"""Actual bearing-controlled open-annulus certificate; only small progress and pull receipts persist."""
import datetime, hashlib, json, os, shutil, subprocess, time
from pathlib import Path
ROOT=Path(os.environ["RUNNER_TEMP"])/"visible-flex-bearing-3f95"
PUB,PRI=ROOT/"public",ROOT/"private"
TOP="topics/visible-flexible-closed-surface/"
NOTE=TOP+"notes/2026-12-01-3f95-bearing-spacetime-proof-live.md"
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
  data={"run":os.environ["GITHUB_RUN_ID"],"source_head":source_head,"status":status,"pulls":pulls,"completed_layers":reports,"coverage_scope":"outward radius, material angle and time on the bounded annulus [.64,1] on both sides; see completed side receipts","closed_surface_completed":False}
  fence=chr(96)*3
  body="# Bearing-controlled bounded annulus proofs and literal pull receipts\n\nBounded annulus only. Reproduce with node scripts/3f95_strong_waist_bearing_spacetime_production.cjs OUTPUT_DIRECTORY. Arrays remain temporary; no artifacts, caches or releases.\n\n"+fence+"json\n"+json.dumps(data,ensure_ascii=False,indent=2)+"\n"+fence+"\n"
  if len(body.encode())>=60000:raise RuntimeError("summary unexpectedly large")
  (PUB/NOTE).parent.mkdir(parents=True,exist_ok=True);(PUB/NOTE).write_text(body)
  git(PUB,"add",NOTE)
  if git(PUB,"diff","--cached","--quiet",check=False).returncode:git(PUB,"commit","-m","Record actual bearing-controlled continuous Gram proof and dual pull receipts")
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
 frozen=ROOT/"frozen-source";(frozen/"scripts").mkdir(parents=True)
 required=["3f95_strong_waist_moving_equator_physical_cauchy.cjs","3f95_strong_waist_equator_bearing_physical.cjs","3f95_strong_waist_outer_metric_panel_taylor.cjs","3f95_strong_waist_equator_bearing_continuous_gram.cjs","3f95_short_waist_r433_opening_volterra.cjs","3f95_short_waist_d2_equator_metric_taylor.cjs","3f95_strong_waist_bearing_spacetime_production.cjs"]
 for file in required:(frozen/"scripts"/file).write_text(git(PUB,"show",source_head+":"+TOP+"scripts/"+file).stdout)
 out=ROOT/"physical";out.mkdir()
 command=["node",str(frozen/"scripts/3f95_strong_waist_bearing_spacetime_production.cjs"),str(out)]
 status="running the actual two whole-domain bearing refinements";last_sync=time.monotonic()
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
