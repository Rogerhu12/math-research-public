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
OUT=Path("native-json-layout-receipt")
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

def prime_topic_size_cache(ref):
    # Tree API metadata supplies sizes without materializing every promised blob.
    # ls-tree -l on a partial clone would fetch thousands of unrelated objects.
    tree=outgit(["rev-parse",ref+":"+PROJECT]).decode().strip()
    endpoint="repos/"+os.environ["GITHUB_REPOSITORY"]+"/git/trees/"+tree+"?recursive=1"
    for delay in (0,2,5,15,30):
        time.sleep(delay)
        p=subprocess.run(["gh","api",endpoint],capture_output=True,timeout=120)
        if p.returncode==0:break
    if p.returncode:raise RuntimeError("Topic tree metadata unavailable: "+safe(p.stderr.decode(errors="replace"))[:600])
    data=json.loads(p.stdout)
    if data.get("truncated"):raise ArithmeticError("A truncated tree cannot establish the directory size")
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
    cfg_path=Path(sys.argv[1]);cfg_bytes=cfg_path.read_bytes();cfg=json.loads(cfg_bytes)
    trigger=os.environ["GITHUB_SHA"]
    source_data=Path(__file__).read_bytes()
    receipt=dict(trigger=trigger,source_blob=byte_hash(source_data),config_sha256=hashlib.sha256(cfg_bytes).hexdigest(),
        run=os.environ["GITHUB_RUN_ID"],attempt=os.environ.get("GITHUB_RUN_ATTEMPT","1"),
        status="started",scientific_computations_repeated=False)
    (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
    paths=["README.md",PROJECT+"/README.md",cfg["source_script"],cfg["configuration_path"],
           PROJECT+"/log.md",PROJECT+"/notes/2026-12-08-retain-every-november-json-definition-without-layout-whitespace.md"]
    removed=cfg["generated_output_to_remove"]
    paths += [removed["path"],removed["note_path"],removed["config_path"]]
    paths += [x["path"] for x in cfg["files"]]
    git(["config","user.name","Astra research maintenance"])
    git(["config","user.email","astra-research-maintenance@users.noreply.github.com"])
    git(["config","core.autocrlf","false"])
    git(["fetch","--filter=blob:none","origin","main"])
    git(["checkout","-B","main","FETCH_HEAD"])
    git(["sparse-checkout","set","--no-cone","--stdin"],data=("\n".join("/"+p for p in paths)+"\n").encode())
    first=check_rules(cfg,trigger)
    logline=None
    attempts=0
    while True:
        attempts+=1
        # This is a real terminal pull; every successful pull is followed by the
        # exact two README identities and a difference on any changed identity.
        before=outgit(["rev-parse","HEAD"]).decode().strip()
        pulled=git(["pull","--rebase","origin","main"],allow_failure=True)
        if pulled.returncode:
            git(["rebase","--abort"],allow_failure=True)
            git(["fetch","--filter=blob:none","origin","main"])
            git(["reset","--hard","FETCH_HEAD"])
        parent=check_rules(cfg,before)
        prime_topic_size_cache("HEAD")
        baseline=tree_bytes("HEAD")
        changed=[];rows=[];skipped=[]
        for item in cfg["files"]:
            path=item["path"]
            current=blob(path)
            data=Path(path).read_bytes()
            if byte_hash(data)!=current:raise ArithmeticError("Unstaged old request changed: "+path)
            if current!=item["blob"]:
                # A concurrent substantive change is never overwritten.
                skipped.append(dict(path=path,expected=item["blob"],actual=current))
                continue
            try:
                new=compact(data)
            except (ValueError,ArithmeticError) as exc:
                # Some historical request blobs are not complete JSON. Preserve
                # those original bytes exactly, record the path, and continue.
                skipped.append(dict(path=path,expected=item["blob"],actual=current,
                    reason="Original bytes cannot be losslessly compacted as complete JSON: "+str(exc)))
                print("NATIVE_ORIGINAL_DEFINITION_PRESERVED",path,str(exc),flush=True)
                continue
            if len(new)>len(data):new=data
            if new==data:continue
            Path(path).write_bytes(new);changed.append(path)
            rows.append(dict(path=path,old=metadata(data),new=metadata(new)))
        deletion=None
        original_output=git(["rev-parse","HEAD:"+removed["path"]],allow_failure=True)
        if original_output.returncode==0 and original_output.stdout.decode().strip()==removed["blob"]:
            raw=Path(removed["path"]).read_bytes();data=json.loads(raw)
            got=data["receipt"];art=data["artifact"]
            if str(got["run"])!=str(removed["run"]) or got["trigger"]!=removed["trigger"] or got["source_blob"]!=removed["source_blob"]:
                raise ArithmeticError("Reproducible result provenance changed")
            if got["config_sha256"]!=removed["config_sha256"] or art["sha256"]!=removed["output_artifact_sha256"]:
                raise ArithmeticError("Reproducible result hashes changed")
            config_data=Path(removed["config_path"]).read_bytes()
            if hashlib.sha256(config_data).hexdigest()!=removed["config_sha256"]:
                raise ArithmeticError("Reproduction configuration no longer has its original bytes")
            # Source is retained as a genuine git object; never rerun it here.
            if outgit(["cat-file","-t",removed["source_blob"]]).strip()!=b"blob":
                raise ArithmeticError("Original scientific source is unavailable")
            note=Path(removed["note_path"]).read_text()
            old="[机器结果](../computations/20261207-fifty-nine-general-coordinate-updates-on-the-new-complete-carrier-result.json)同时记录双端谱，下一步从这些真实字段恢复，不重复59步。"
            new=("完整机器结果按根规矩15移出当前树；原字节在 "+parent+
                 " 的 computations/20261207-fifty-nine-general-coordinate-updates-on-the-new-complete-carrier-result.json，"
                 "以及上列同一SHA256原生工件内。全部源、配置和真实参数均保留；下一步从这些真实字段恢复，不重复59步。")
            if old not in note:raise ArithmeticError("Original result note changed; review it before deletion")
            Path(removed["note_path"]).write_text(note.replace(old,new))
            Path(removed["path"]).unlink()
            changed += [removed["note_path"],removed["path"]]
            deletion=dict(path=removed["path"],old=metadata(raw),run=removed["run"],
                source_blob=removed["source_blob"],config_sha256=removed["config_sha256"],
                output_artifact_sha256=removed["output_artifact_sha256"])
        gain=sum(x["old"]["bytes"]-x["new"]["bytes"] for x in rows)+(deletion["old"]["bytes"] if deletion else 0)
        if gain<cfg["minimum_gain_bytes"]:
            git(["reset","--hard","HEAD"])
            receipt.update(status="no_large_unmodified_layout_gain",parent=parent,gain=gain,skipped=skipped)
            (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
            print("ACTUAL_JSON_LAYOUT_RESULT",json.dumps(receipt),flush=True);return
        text=("# 保留全部旧JSON定义，只去掉排版空白\n\n"
              "本次只处理11月旧请求的JSON字符串外空格、制表符及换行；字符串、数字原始词法、键和数组次序逐字保留，"
              "另以Decimal解析核对语义不变。未执行任何旧科学任务，提交使用skip-ci以免旧请求路径重触实验。\n\n"
              f"直接父提交 {parent} 保留全部原始字节；需完全字节一致复现时，使用 git show {parent}:<原路径>。"
              f"本次{len(rows)}个请求减少{gain-(deletion['old']['bytes'] if deletion else 0)}字节，"
              "并删除一个已经由原始源码、原参数、run及输出SHA256完整定位的可重算机器结果。"
              "该结果的原笔记已保留原始字节的历史入口；唯一物形系数没有被删除。\n\n"
              f"维护run {os.environ['GITHUB_RUN_ID']}，触发 {trigger}，源blob {byte_hash(source_data)}，"
              f"配置SHA256 {hashlib.sha256(cfg_bytes).hexdigest()}。每个旧/新文件的git blob、SHA256和字节数在同一原生回执。"
              "普通快进提交，不重写历史；其他课题未变。\n")
        note_path=paths[5];Path(note_path).parent.mkdir(parents=True,exist_ok=True);Path(note_path).write_text(text)
        changed.append(note_path)
        logline=(f"\n- 2026-12-08 / Astra-new-mechanism-4fe8b2c7-20261202：仅去掉{len(rows)}份11月JSON请求的词法空白，"
                 f"全部参数原样、旧字节见{parent}；按根§15移出1份可重算结果，总计回收{gain}B；"
                 f"维护run {os.environ['GITHUB_RUN_ID']}，未重放旧科学任务，继续全域共同度量与法管。\n")
        log=Path(PROJECT+"/log.md");log.write_text(log.read_text()+logline);changed.append(str(log))
        git(["add","--sparse","--"]+sorted(set(changed)))
        tree=outgit(["write-tree"]).decode().strip();after=tree_bytes(tree)
        if after>=cfg["maximum_topic_bytes"] or after>=baseline:
            raise ArithmeticError(("Topic size did not fall below the required cap",baseline,after))
        git(["commit","-m","Retain old JSON parameter tokens without layout whitespace and remove one reproducible result [skip ci]"])
        commit=outgit(["rev-parse","HEAD"]).decode().strip()
        receipt.update(status="ready",parent=parent,first_checked_parent=first,commit=commit,
            attempts=attempts,topic_bytes_before=baseline,topic_bytes_after=after,
            source_files_unchanged=True,parameters_and_numeric_tokens_unchanged=True,
            compacted_files=len(rows),saved_bytes=baseline-after,skipped=skipped,
            deleted_reproducible_output=deletion)
        (OUT/"files.json").write_text(json.dumps(rows,indent=2)+"\n")
        (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
        pushed=git(["push","origin","HEAD:main"],allow_failure=True)
        if pushed.returncode==0:
            receipt.update(status="completed",pushed=True,pushed_commit=commit)
            (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
            print("ACTUAL_JSON_LAYOUT_RESULT",json.dumps(receipt),flush=True);return
        print("NONFASTFORWARD_OR_NETWORK_RETRY",safe(pushed.stderr.decode(errors="replace"))[:500],flush=True)
        # First try the user's required ordinary pull --rebase and push.
        old=outgit(["rev-parse","HEAD"]).decode().strip()
        rebased=git(["pull","--rebase","origin","main"],allow_failure=True)
        if rebased.returncode==0:
            check_rules(cfg,old)
            retry=git(["push","origin","HEAD:main"],allow_failure=True)
            if retry.returncode==0:
                receipt.update(status="completed",pushed=True,pushed_commit=outgit(["rev-parse","HEAD"]).decode().strip(),
                    topic_bytes_after=tree_bytes("HEAD"),replayed_on_fresh_main_by_real_pull_rebase=True)
                (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
                print("ACTUAL_JSON_LAYOUT_RESULT",json.dumps(receipt),flush=True);return
        git(["rebase","--abort"],allow_failure=True)
        # The immutable old blobs and configuration survive; rebuild only
        # still-identical requests against fresh main after an append conflict.
        git(["fetch","--filter=blob:none","origin","main"])
        git(["reset","--hard","FETCH_HEAD"])
        check_rules(cfg,old)
        time.sleep(min(60,2*attempts))

if __name__=="__main__":main()
