#!/usr/bin/env python3
"""Execute the five unchanged publication210 payloads in root's already-owned partial clone."""
import datetime,hashlib,importlib.util,json,os,sys,time
from pathlib import Path
ROOT=Path("/workspace/scratch/e4e2a2bf3430/local210-final")
REPO=Path("/workspace/scratch/e4e2a2bf3430/public-root210")
SOURCE=ROOT/".github/publication/visible-larger/publish-local.py"
BATCH=ROOT/".github/publication/visible-larger/batch.json"
assert len(SOURCE.read_bytes())==99724 and hashlib.sha256(SOURCE.read_bytes()).hexdigest()=="3a61221a062e891bec76378853ea8bcc39148198e697821d6305e0af81ea837f"
assert len(BATCH.read_bytes())==62246 and hashlib.sha256(BATCH.read_bytes()).hexdigest()=="5eac9166e42e24cfa90d5894865dc60cac8a9018b7e8205af0d6e22d00b46a33"
os.environ.update(ROOT_PUBLICATION_TOKEN=os.environ["GH_TOKEN"],ROOT_PUBLICATION_METADATA_TOKEN=os.environ["GH_TOKEN"],ROOT_PUBLICATION_AUTH_KIND="explicit_user_pat_local_cli",ROOT_PUBLICATION_WORKSPACE=str(ROOT),ROOT_PUBLICATION_CONTEXT="local-cli/Astra-larger-e4e2a2bf-20261126/210-existing-clone")
log=(ROOT/"actual-local-publication210-attempt2.log").open("w",encoding="utf8")
class Tee:
    def __init__(self,stream):self.stream=stream
    def write(self,s):self.stream.write(s);log.write(s);log.flush();return len(s)
    def flush(self):self.stream.flush();log.flush()
sys.stdout=Tee(sys.stdout);sys.stderr=Tee(sys.stderr)
spec=importlib.util.spec_from_file_location("publication210_admin",SOURCE)
M=importlib.util.module_from_spec(spec);sys.modules[spec.name]=M;spec.loader.exec_module(M)
plan=json.loads(BATCH.read_bytes());M.ACKNOWLEDGED_RULE_CHANGES=plan.get("acknowledged_readme_changes",{})
items=M.get_input(plan,ROOT)
M.emit("actual_local_existing_clone_start",utc=M.timestamp(),repository=str(REPO),driver_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),publisher_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),same_original_batch_sha256=hashlib.sha256(BATCH.read_bytes()).hexdigest(),old_transport_lost_before_any_observed_publication=True,science_executed=False)
if M.line(REPO,"remote","get-url","origin")!="https://github.com/Rogerhu12/math-research-public.git":raise RuntimeError("Unexpected owned clone remote")
if M.line(REPO,"branch","--show-current")!="main":raise RuntimeError("Owned clone is not on main")
if M.line(REPO,"status","--porcelain"):raise RuntimeError("Preserve unexpected worktree changes before publication")
M.call(REPO,"config","merge.stat","false")
M.call(REPO,"config","user.name","ChatGPT AI (Astra-larger-e4e2a2bf-20261126)")
M.call(REPO,"config","user.email","astra-larger-e4e2a2bf-20261126@users.noreply.github.com")
paths=set(M.RULES)
for item in items:
    M.prepare_formats(item)
    paths.update(M.path_ok(x["path"]) for x in item.get("files",[])+item.get("edits",[]))
M.call(REPO,"sparse-checkout","set","--no-cone","--stdin",data="".join("/"+x+"\n" for x in sorted(paths)).encode())
base=plan["base_main"]
if M.call(REPO,"cat-file","-e",base+"^{commit}",safe=False).returncode:
    M.call(REPO,"fetch","--filter=blob:none","--depth=1","origin",base)
# This root-owned clone was actually made before publication210's control existed.
# Thus every possible210 commit is on the subsequently fetched main history.
# The separately fetched original baseline is only the existing payload-log exclusion.
for item in items:
    key=M.sha(json.dumps(item,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode())
    attempt=0
    while True:
        attempt+=1
        head,when,reads=M.pull(REPO)
        previous=M.previous(REPO,base,head,key)
        if previous:
            M.emit("already_published",item=item["id"],commit=previous,pull_head=head,pull_utc=when,reads=reads)
            break
        M.emit("readme_after_true_pull",item=item["id"],attempt=attempt,head=head,utc=when,reads=reads)
        n,delta=M.install(REPO,item,head,when)
        if M.call(REPO,"diff","--cached","--quiet",safe=False).returncode==0:
            M.emit("already_satisfied",item=item["id"],head=head);break
        M.call(REPO,"commit","-m",item["message"],"-m","Visible-Larger-Payload: "+key)
        commit=M.line(REPO,"rev-parse","HEAD")
        result=M.call(REPO,"push","--porcelain","origin","HEAD:refs/heads/main",safe=False)
        text=(result.stdout+result.stderr).decode(errors="replace")
        if result.returncode==0:
            M.emit("published",item=item["id"],source=commit,parent=head,attempt=attempt,pull_utc=when,topic_before=n,topic_after=n+delta,execution_context=M.publication_context)
            break
        if any(x in text.lower() for x in ("non-fast-forward","fetch first","cannot lock ref","failed to update ref","stale info")):
            M.emit("non_fast_forward",item=item["id"],candidate=commit,attempt=attempt)
            continue
        if any(x in text.lower() for x in ("connection reset","could not resolve host","unable to access","http 502","http 503","http 504","unexpected disconnect")) and not any(x in text.lower() for x in ("403","401","denied","protected branch")):
            M.emit("transport_retry_after_checking_main",item=item["id"],candidate=commit)
            time.sleep(min(20,2*attempt));continue
        raise RuntimeError("ordinary Git push failed for "+item["id"]+": "+text[-2200:])
M.emit("local210_all_five_items_returned",utc=M.timestamp(),science_executed=False,completion_claimed=False)
