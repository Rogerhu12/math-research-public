"""Remove only layout whitespace from old JSON definitions; preserve their exact tokens.

The old bytes remain in the recorded ordinary git parent. This does not
evaluate any scientific script or alter any string, numeric token, key order,
array order, or parameter. A skip-ci commit prevents obsolete request paths
from replaying their former native experiments.
"""
import hashlib,json,os,re,subprocess,sys,time
from decimal import Decimal
from pathlib import Path

PROJECT="topics/visible-flex-new-mechanism"
OUT=Path("native-december-json-layout-receipt")
TOKEN=os.environ.get("GH_TOKEN","")
AUTH=None
if TOKEN:
    import base64
    AUTH=base64.b64encode(("x-access-token:"+TOKEN).encode()).decode()

def safe(text):
    if TOKEN:text=text.replace(TOKEN,"[redacted]")
    if AUTH:text=text.replace(AUTH,"[redacted]")
    return text

def git(args,data=None,allow_failure=False):
    cmd=["git"]
    if AUTH:cmd+=["-c","credential.helper=","-c","http.https://github.com/.extraheader=AUTHORIZATION: basic "+AUTH]
    began=time.monotonic();print("NATIVE_GIT_BEGIN",args[0],flush=True)
    p=subprocess.run(cmd+args,input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=600)
    print("NATIVE_GIT_END",args[0],p.returncode,round(time.monotonic()-began,3),flush=True)
    if p.returncode and not allow_failure:
        raise RuntimeError("git "+args[0]+" failed: "+safe(p.stderr.decode(errors="replace"))[:1200])
    return p

def outgit(args):
    return git(args).stdout

def blob(path,ref="HEAD"):
    return outgit(["rev-parse",ref+":"+path]).decode().strip()

def byte_hash(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()

def compact(data):
    # JSON permits these four whitespace bytes only outside string literals.
    # No decode/re-encode changes a number or a Unicode/string representation.
    result=bytearray();quoted=False;escaped=False
    for c in data:
        if quoted:
            result.append(c)
            if escaped:escaped=False
            elif c==92:escaped=True
            elif c==34:quoted=False
        elif c==34:
            quoted=True;result.append(c)
        elif c not in (9,10,13,32):
            result.append(c)
    if quoted or escaped:raise ValueError("Incomplete JSON string")
    result=bytes(result)+b"\n"
    # Decimal comparison adds a semantic check without rounding numeric values.
    def pairs(xs):return xs
    a=json.loads(data,parse_float=Decimal,parse_int=Decimal,parse_constant=lambda s:("exact_nonfinite_literal",s),object_pairs_hook=pairs)
    b=json.loads(result,parse_float=Decimal,parse_int=Decimal,parse_constant=lambda s:("exact_nonfinite_literal",s),object_pairs_hook=pairs)
    if a!=b:raise ArithmeticError("JSON semantic identity failed")
    if compact_again(result)!=result:raise ArithmeticError("Layout transform was not idempotent")
    return result

def compact_again(data):
    result=bytearray();quoted=False;escaped=False
    for c in data:
        if quoted:
            result.append(c)
            if escaped:escaped=False
            elif c==92:escaped=True
            elif c==34:quoted=False
        elif c==34:quoted=True;result.append(c)
        elif c not in (9,10,13,32):result.append(c)
    return bytes(result)+b"\n"

SIZE_BY_SHA={}
TOPIC_ENTRIES=[]

def prime_topic_size_cache(ref):
    global TOPIC_ENTRIES
    # Tree API metadata supplies sizes without materializing every promised blob.
    # ls-tree -l on a partial clone would fetch thousands of unrelated objects.
    tree=outgit(["rev-parse",ref+":"+PROJECT]).decode().strip()
    endpoint="repos/"+os.environ["GITHUB_REPOSITORY"]+"/git/trees/"+tree+"?recursive=1"
    for attempt in range(3):
        if attempt:
            pause=720 if b"403" in p.stderr or b"rate limit" in p.stderr.lower() else 30
            print("NATIVE_METADATA_BACKOFF_SECONDS",pause,flush=True)
            for _ in range(pause//30):time.sleep(30)
        p=subprocess.run(["gh","api",endpoint],capture_output=True,timeout=120)
        if p.returncode==0:break
    if p.returncode:raise RuntimeError("Topic tree metadata unavailable: "+safe(p.stderr.decode(errors="replace"))[:600])
    data=json.loads(p.stdout)
    if data.get("truncated"):raise ArithmeticError("A truncated tree cannot establish the directory size")
    TOPIC_ENTRIES=data["tree"]
    count=0
    for entry in data["tree"]:
        if entry["type"]=="blob":
            size=entry.get("size")
            if not isinstance(size,int):raise ArithmeticError("Missing exact blob size")
            SIZE_BY_SHA[entry["sha"]]=size;count+=1
    print("NATIVE_EXACT_TOPIC_TREE_METADATA",tree,count,flush=True)

def tree_bytes(ref):
    # No -l: only tree metadata, never a lazy blob download for unchanged files.
    raw=outgit(["ls-tree","-rz",ref,"--",PROJECT])
    shas=[]
    for record in raw.split(b"\0"):
        if not record:continue
        meta,path=record.split(b"\t",1)
        mode,kind,sha=meta.split()
        if kind==b"blob":shas.append(sha.decode())
    missing=sorted(set(shas)-set(SIZE_BY_SHA))
    if missing:
        # All changed staged blobs exist locally. Suppress lazy fetching so an
        # unexpected remote object cannot turn a size check into a large read.
        env=dict(os.environ);env["GIT_NO_LAZY_FETCH"]="1"
        p=subprocess.run(["git","cat-file","--batch-check=%(objectname) %(objecttype) %(objectsize)"],
            input=("\n".join(missing)+"\n").encode(),capture_output=True,env=env,timeout=120)
        if p.returncode:raise RuntimeError("Local changed-blob size check failed")
        for line in p.stdout.splitlines():
            parts=line.decode().split()
            if len(parts)==3 and parts[1]=="blob":SIZE_BY_SHA[parts[0]]=int(parts[2])
        if set(shas)-set(SIZE_BY_SHA):
            prime_topic_size_cache(ref)
    if set(shas)-set(SIZE_BY_SHA):raise ArithmeticError("Incomplete size metadata")
    return sum(SIZE_BY_SHA[sha] for sha in shas)

def check_rules(cfg,old=None):
    now=outgit(["rev-parse","HEAD"]).decode().strip()
    pairs=[("README.md",cfg["root_readme_blob"]),(PROJECT+"/README.md",cfg["topic_readme_blob"])]
    for path,want in pairs:
        actual=blob(path)
        if actual!=want:
            if old:
                patch=outgit(["diff",old,"HEAD","--",path])
                (OUT/("changed-"+Path(path).name)).write_bytes(patch)
            raise RuntimeError("README changed: "+path+" "+actual+"; retain the receipt for the active session to read the exact diff")
    return now

def metadata(data):
    return dict(bytes=len(data),git_blob=byte_hash(data),sha256=hashlib.sha256(data).hexdigest())

def main():
    OUT.mkdir(exist_ok=True)
    cfg_path=Path(sys.argv[1]);cfg_raw=cfg_path.read_bytes();cfg=json.loads(cfg_raw);source_raw=Path(__file__).read_bytes()
    trigger=os.environ["GITHUB_SHA"];note_path=PROJECT+"/notes/2026-12-08-preserve-all-earlier-december-json-parameters-without-layout-whitespace.md"
    fixed=["README.md",PROJECT+"/README.md",PROJECT+"/HANDOFF.md",PROJECT+"/log.md",note_path,cfg["source_script"],cfg["configuration_path"]]
    receipt=dict(status="started",run=os.environ["GITHUB_RUN_ID"],trigger=trigger,source_blob=byte_hash(source_raw),
        config_sha256=hashlib.sha256(cfg_raw).hexdigest(),no_old_scientific_task_repeated=True)
    (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
    git(["config","user.name","Astra research maintenance"])
    git(["config","user.email","astra-research-maintenance@users.noreply.github.com"])
    git(["config","core.autocrlf","false"])
    git(["fetch","--filter=blob:none","origin","main"])
    git(["checkout","-B","main","FETCH_HEAD"])
    git(["sparse-checkout","set","--no-cone","--stdin"],data=("\n".join("/"+x for x in fixed)+"\n").encode())
    check_rules(cfg,trigger)
    attempts=0
    while True:
        attempts+=1;before=outgit(["rev-parse","HEAD"]).decode().strip()
        p=git(["pull","--rebase","origin","main"],allow_failure=True)
        if p.returncode:
            git(["rebase","--abort"],allow_failure=True);git(["fetch","--filter=blob:none","origin","main"]);git(["reset","--hard","FETCH_HEAD"])
        parent=check_rules(cfg,before);prime_topic_size_cache("HEAD");baseline=tree_bytes("HEAD")
        candidates=[dict(path=PROJECT+"/"+q["path"],blob=q["sha"],bytes=q["size"]) for q in TOPIC_ENTRIES
            if q["type"]=="blob" and q["path"].startswith("computations/") and q["path"].endswith(".json")
            and re.search(r"2026120[1-6]",q["path"]) and q["size"]>=cfg["minimum_input_bytes"]]
        if not candidates:
            receipt.update(status="no_old_december_candidates",topic_bytes=baseline)
            (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
            print("ACTUAL_DECEMBER_JSON_LAYOUT_RESULT",json.dumps(receipt),flush=True);return
        git(["sparse-checkout","set","--no-cone","--stdin"],data=("\n".join("/"+x for x in fixed+[v["path"] for v in candidates])+"\n").encode())
        rows=[];changed=[];skipped=[]
        for item in candidates:
            path=item["path"];data=Path(path).read_bytes();current=blob(path)
            if current!=item["blob"] or byte_hash(data)!=current:
                raise ArithmeticError("The selected old definition changed before its lexical comparison")
            try:new=compact(data)
            except (ValueError,ArithmeticError) as exc:
                skipped.append(dict(path=path,original_blob=current,reason=str(exc)));continue
            if len(new)>=len(data):continue
            Path(path).write_bytes(new);changed.append(path);rows.append(dict(path=path,old=metadata(data),new=metadata(new)))
        gain=sum(x["old"]["bytes"]-x["new"]["bytes"] for x in rows)
        if gain<cfg["minimum_gain_bytes"]:
            git(["reset","--hard","HEAD"])
            receipt.update(status="no_large_unchanged_layout_gain",topic_bytes=baseline,candidates=len(candidates),gain=gain,skipped=skipped)
            (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
            print("ACTUAL_DECEMBER_JSON_LAYOUT_RESULT",json.dumps(receipt),flush=True);return
        now=time.strftime("%Y-%m-%d %H:%M:%S UTC",time.gmtime())
        note=("# 保留较早12月全部JSON参数，只去掉字符串外排版空白\n\n"
            f"维护于{now}，实际pull父提交{parent}；根README与本题README均和已读blob一致。"
            f"自动选择2026-12-01至06日期的{len(candidates)}份旧请求，"
            f"其中{len(rows)}份可无损去掉排版空白，回收{gain}B。"
            "所有字符串、数字原始词法、键次序和数组次序逐字保留，并用Decimal完整解析复核；"
            "不完整旧JSON原字节保留，未删除任何唯一物形、源或参数。原始全部字节仍在上述普通git父提交。"
            "未重算科学任务，提交带skip-ci避免旧请求路径重触发。\n\n"
            f"原生run {os.environ['GITHUB_RUN_ID']}，触发{trigger}，源blob {byte_hash(source_raw)}，"
            f"配置SHA256 {hashlib.sha256(cfg_raw).hexdigest()}。"
            "每个旧/新blob、SHA256和字节数，以及跳过文件，保存在同一原生回执。"
            "全题总字节以真实git树的API大小元数据计算，未通过partial clone惰性取全库blob。\n")
        Path(note_path).parent.mkdir(parents=True,exist_ok=True)
        Path(note_path).write_text(note);changed.append(note_path)
        handoff=Path(PROJECT+"/HANDOFF.md");h=handoff.read_text()
        h=re.sub(r"公开最近成功的终端 pull／双 README 检查为 \*\*.*?\*\*。",
            "公开最近成功的终端 pull／双 README 检查为 **"+now+" / "+parent+"**。",h,count=1)
        if len(h.encode())>=10000:raise ArithmeticError("HANDOFF size gate")
        handoff.write_text(h);changed.append(str(handoff))
        log=Path(PROJECT+"/log.md");log.write_text(log.read_text()+
            f"\n- {now} / Astra-new-mechanism-4fe8b2c7-20261202：实际partial pull并核双README后，只紧排{len(rows)}份12月1–6日旧JSON，回收{gain}B；完整参数/原字节/源和历史全保，维护run {os.environ['GITHUB_RUN_ID']}，零旧科学重算，继续整域g与法管。\n")
        changed.append(str(log));git(["add","--sparse","--"]+sorted(set(changed)))
        tree=outgit(["write-tree"]).decode().strip();after=tree_bytes(tree)
        if after>=cfg["maximum_topic_bytes"] or after>=baseline:
            raise ArithmeticError(("Topic size gate",baseline,after))
        git(["commit","-m","Preserve earlier December JSON definitions without layout whitespace [skip ci]"])
        receipt.update(status="ready",parent=parent,topic_bytes_before=baseline,topic_bytes_after=after,
            compacted_files=len(rows),saved_bytes=baseline-after,candidates=len(candidates),skipped=skipped,
            attempts=attempts,all_numeric_and_string_tokens_preserved=True)
        (OUT/"files.json").write_text(json.dumps(rows,indent=2)+"\n")
        (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
        pushed=git(["push","origin","HEAD:main"],allow_failure=True)
        if pushed.returncode==0:
            receipt.update(status="completed",pushed_commit=outgit(["rev-parse","HEAD"]).decode().strip())
            (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
            print("ACTUAL_DECEMBER_JSON_LAYOUT_RESULT",json.dumps(receipt),flush=True);return
        print("NONFASTFORWARD_OR_NETWORK_RETRY",safe(pushed.stderr.decode(errors="replace"))[:500],flush=True)
        old=outgit(["rev-parse","HEAD"]).decode().strip()
        rebased=git(["pull","--rebase","origin","main"],allow_failure=True)
        if rebased.returncode==0:
            check_rules(cfg,old)
            head=outgit(["rev-parse","origin/main"]).decode().strip()
            h=handoff.read_text();stamp=time.strftime("%Y-%m-%d %H:%M:%S UTC",time.gmtime())
            h=re.sub(r"公开最近成功的终端 pull／双 README 检查为 \*\*.*?\*\*。",
                "公开最近成功的终端 pull／双 README 检查为 **"+stamp+" / "+head+"**。",h,count=1)
            handoff.write_text(h);git(["add","--sparse",str(handoff)]);git(["commit","--amend","--no-edit"])
            check_rules(cfg,head)
            retry=git(["push","origin","HEAD:main"],allow_failure=True)
            if retry.returncode==0:
                receipt.update(status="completed",pushed_commit=outgit(["rev-parse","HEAD"]).decode().strip(),
                    topic_bytes_after=tree_bytes("HEAD"),actual_pull_rebase_used=True)
                (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
                print("ACTUAL_DECEMBER_JSON_LAYOUT_RESULT",json.dumps(receipt),flush=True);return
        git(["rebase","--abort"],allow_failure=True);git(["fetch","--filter=blob:none","origin","main"])
        git(["reset","--hard","FETCH_HEAD"]);check_rules(cfg,old);time.sleep(min(60,2*attempts))
if __name__=="__main__":main()
