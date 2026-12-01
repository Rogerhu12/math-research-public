#!/usr/bin/env python3
"""Execute the six original publication212 payloads in root's already-owned partial clone."""
import datetime,hashlib,importlib.util,json,os,sys,time
from pathlib import Path
ROOT=Path("/tmp/visible-larger-e4e2a2bf-local211")
REPO=Path("/tmp/visible-larger-e4e2a2bf-public211")
SOURCE=ROOT/".github/publication/visible-larger/publish-local-subtree.py"
BATCH=ROOT/".github/publication/visible-larger/batch212.json"
assert len(SOURCE.read_bytes())==99750 and hashlib.sha256(SOURCE.read_bytes()).hexdigest()=="146dfb1e0b68722077441f970b3815cab39b1942519d74a4a2c3a408d4b2a453"
assert len(BATCH.read_bytes())==23976 and hashlib.sha256(BATCH.read_bytes()).hexdigest()=="51634eac66aec756b9ee63d2035f37d786388f1c9837f3da7085cca29dddc37a"
os.environ.update(ROOT_PUBLICATION_TOKEN=os.environ["GH_TOKEN"],ROOT_PUBLICATION_METADATA_TOKEN=os.environ["GH_TOKEN"],ROOT_PUBLICATION_AUTH_KIND="explicit_user_pat_local_cli",ROOT_PUBLICATION_WORKSPACE=str(ROOT),ROOT_PUBLICATION_CONTEXT="local-cli/Astra-larger-e4e2a2bf-20261126/212-complete-immutable-subtree-census")
log=(ROOT/"actual-local-publication212.log").open("w",encoding="utf8")
class Tee:
    def __init__(self,stream):self.stream=stream
    def write(self,s):self.stream.write(s);log.write(s);log.flush();return len(s)
    def flush(self):self.stream.flush();log.flush()
sys.stdout=Tee(sys.stdout);sys.stderr=Tee(sys.stderr)
spec=importlib.util.spec_from_file_location("publication212_admin",SOURCE)
M=importlib.util.module_from_spec(spec);sys.modules[spec.name]=M;spec.loader.exec_module(M)
M.TREE_BYTES=json.loads((ROOT/".github/publication/visible-larger/immutable-tree-sizes.json").read_text())
plan=json.loads(BATCH.read_bytes());M.ACKNOWLEDGED_RULE_CHANGES=plan.get("acknowledged_readme_changes",{})
items=M.get_input(plan,ROOT)
M.emit("actual_local_existing_clone_start",utc=M.timestamp(),repository=str(REPO),driver_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),publisher_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),same_original_batch_sha256=hashlib.sha256(BATCH.read_bytes()).hexdigest(),science_executed=False)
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
head,when,reads=M.pull(REPO)
M.emit("initial_true_pull",head=head,utc=when,reads=reads)
while M.call(REPO,"merge-base","--is-ancestor",base,head,safe=False).returncode:
    M.call(REPO,"fetch","--filter=blob:none","--deepen=256","origin","main")
    head,when,reads=M.pull(REPO)
    M.emit("complete_publication_history_true_pull",head=head,utc=when,reads=reads)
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
M.emit("local212_all_six_items_returned",utc=M.timestamp(),science_executed=False,completion_claimed=False)
