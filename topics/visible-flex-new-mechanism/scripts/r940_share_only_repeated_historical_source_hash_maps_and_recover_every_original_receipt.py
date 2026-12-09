"""Share repeated historical source-hash metadata, with exact-byte reconstruction.

Only notes/actions-*/receipt.json source_files maps are encoded. Every run,
output hash, request, conclusion, and all bytes outside that map stay unchanged.
The decoder below restores every original receipt exactly. No scientific output,
unique input, source, or historical commit is deleted.
"""
import hashlib,importlib.util,json,os,re,sys,time
from pathlib import Path
PROJECT="topics/visible-flex-new-mechanism"
OUT=Path("native-shared-old-source-metadata")
HELPER=Path(PROJECT+"/scripts/r940_preserve_all_old_notes_json_tokens_while_removing_only_layout_whitespace.py")
MARK="$shared_source_map_v1"

def sha(b):return hashlib.sha256(b).hexdigest()
def dumps(x):return json.dumps(x,ensure_ascii=False,separators=(",",":"),allow_nan=False)
def maptext(m):return dumps(m)
def span(text):
    # Each selected receipt is first parsed and its one top-level map confirmed.
    hits=list(re.finditer(r'"source_files"\s*:\s*',text))
    if len(hits)!=1:raise ValueError("Ambiguous source_files token")
    start=hits[0].end();val,end=json.JSONDecoder().raw_decode(text,start)
    if val!=json.loads(text)["source_files"]:raise ValueError("Not the top-level map")
    return start,end,val

def decode_map(path,reader=None,cache=None,stack=None):
    """Return the exact expanded source_files map; accepts a filesystem reader."""
    reader=reader or (lambda p:Path(p).read_text())
    cache={} if cache is None else cache;stack=set() if stack is None else stack
    if path in cache:return cache[path]
    if path in stack:raise ValueError("Cyclic source metadata")
    stack.add(path);text=reader(path);_,_,value=span(text)
    if list(value)==[MARK]:
        d=value[MARK];base=d["base"]
        if not re.fullmatch(re.escape(PROJECT)+r"/notes/actions-[0-9]+-[0-9]+-[^/]+/receipt.json",base):
            raise ValueError("Source-map reference outside the selected historical receipts")
        original=decode_map(base,reader,cache,stack)
        if sha(maptext(original).encode())!=d["base_sha256"]:raise ValueError("Changed source-map base")
        value=dict(original)
        for key in d["remove"]:
            if key not in value:raise ValueError("Missing removal")
            del value[key]
        value.update(d["set"])
        tail=d["order_tail"]
        if len(tail)!=len(set(tail)) or any(k not in value for k in tail):raise ValueError("Invalid exact source-map key order")
        value={k:value[k] for k in sorted(value) if k not in tail}|{k:value[k] for k in tail}
        if sha(maptext(value).encode())!=d["expanded_sha256"]:raise ValueError("Expanded source-map hash")
    stack.remove(path);cache[path]=value;return value

def expand_receipt(path,reader=None,cache=None):
    """Restore the original UTF-8 bytes, including all original outside tokens."""
    reader=reader or (lambda p:Path(p).read_text())
    text=reader(path);start,end,value=span(text)
    if list(value)!=[MARK]:return text.encode()
    return (text[:start]+maptext(decode_map(path,reader,cache))+text[end:]).encode()

def main():
    OUT.mkdir(exist_ok=True)
    cfgpath=Path(sys.argv[1]);cfgraw=cfgpath.read_bytes();cfg=json.loads(cfgraw)
    raw=HELPER.read_bytes()
    blob=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    if blob!=cfg["helper_blob"]:raise ValueError("Exact native partial-clone helper changed")
    spec=importlib.util.spec_from_file_location("exact_native_metadata_helper",HELPER)
    H=importlib.util.module_from_spec(spec);spec.loader.exec_module(H);H.OUT=OUT
    src=Path(__file__).read_bytes();trigger=os.environ["GITHUB_SHA"]
    note=PROJECT+"/notes/2026-12-09-share-repeated-historical-source-metadata-with-exact-reconstruction.md"
    fixed=["README.md",PROJECT+"/README.md",PROJECT+"/HANDOFF.md",PROJECT+"/log.md",
           note,str(HELPER),cfg["source_script"],cfg["configuration_path"]]
    H.git(["config","user.name","Astra research maintenance"])
    H.git(["config","user.email","astra-research-maintenance@users.noreply.github.com"])
    H.git(["config","core.autocrlf","false"])
    H.git(["fetch","--filter=blob:none","origin","main"])
    H.git(["checkout","-B","main","FETCH_HEAD"])
    H.git(["sparse-checkout","set","--no-cone","--stdin"],
          data=("\n".join("/"+p for p in fixed)+"\n").encode())
    H.check_rules(cfg,trigger);H.initialize_exact_baseline(cfg)
    attempt=0
    while True:
        attempt+=1;before=H.outgit(["rev-parse","HEAD"]).decode().strip()
        answer=H.git(["pull","--rebase","origin","main"],allow_failure=True)
        if answer.returncode:
            H.git(["rebase","--abort"],allow_failure=True)
            H.git(["fetch","--filter=blob:none","origin","main"])
            H.git(["reset","--hard","FETCH_HEAD"])
        parent=H.check_rules(cfg,before);entries=H.raw_topic_entries("HEAD")
        selected={p:s for p,s in entries.items()
          if re.fullmatch(re.escape(PROJECT)+r"/notes/actions-[0-9]+-[0-9]+-[^/]+/receipt.json",p)
          and H.BASELINE_ENTRIES.get(p)==s}
        H.ensure_blob_sizes(selected.values());size_before=H.tree_bytes("HEAD")
        H.git(["sparse-checkout","set","--no-cone","--stdin"],
          data=("\n".join("/"+p for p in fixed+sorted(selected))+"\n").encode())
        original={};maps={};spans={};tails={};skipped=[]
        for path,want in sorted(selected.items()):
            data=Path(path).read_bytes()
            if H.byte_hash(data)!=want:raise ValueError("Selected receipt changed")
            try:
                text=data.decode();a,b,m=span(text)
                if not isinstance(m,dict) or MARK in m:continue
                if any(not isinstance(k,str) or not isinstance(v,dict)
                   or not isinstance(v.get("bytes"),int)
                   or not re.fullmatch("[0-9a-f]{64}",v.get("sha256",""))
                   for k,v in m.items()):continue
                if maptext(m)!=text[a:b]:continue
                keys=list(m);prefix=len(keys)
                while prefix and keys[:prefix]!=sorted(keys[:prefix]):prefix-=1
                if len(keys)-prefix>8:continue
                tails[path]=keys[prefix:]
            except (ValueError,TypeError,KeyError) as exc:
                skipped.append(dict(path=path,reason=str(exc)));continue
            original[path]=data;maps[path]=m;spans[path]=(a,b)
        ordered=sorted(maps,key=lambda p:(len(maps[p]),p))
        rewritten={};rows=[];prior=[]
        for path in ordered:
            m=maps[path];a,b=spans[path];old=original[path];best=None
            for base in prior:
                bm=maps[base]
                changes={k:m[k] for k in m if k not in bm or bm[k]!=m[k]}
                removed=[k for k in bm if k not in m]
                delta={MARK:dict(base=base,base_sha256=sha(maptext(bm).encode()),
                    expanded_sha256=sha(maptext(m).encode()),set=changes,remove=removed,order_tail=tails[path])}
                encoded=dumps(delta)
                if best is None or len(encoded)<len(best):best=encoded
            oldtext=old.decode()
            if best is not None and len(best.encode())+cfg["minimum_file_gain"]<b-a:
                new=(oldtext[:a]+best+oldtext[b:]).encode()
                rewritten[path]=new
                rows.append(dict(path=path,old=H.metadata(old),new=H.metadata(new)))
            prior.append(path)
        def reader(p):return rewritten.get(p,original[p]).decode()
        cache={}
        for path,data in original.items():
            if expand_receipt(path,reader,cache)!=data:
                raise ArithmeticError("Original full receipt bytes were not recovered: "+path)
        gain=sum(x["old"]["bytes"]-x["new"]["bytes"] for x in rows)
        if gain<cfg["minimum_gain_bytes"]:
            receipt=dict(status="no_sufficient_lossless_metadata_sharing",gain=gain,
                original_receipts=len(original),changed=len(rows),skipped=skipped)
            (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
            print("ACTUAL_SHARED_SOURCE_METADATA_RESULT",dumps(receipt),flush=True);return
        for path,data in rewritten.items():Path(path).write_bytes(data)
        now=time.strftime("%Y-%m-%d %H:%M:%S UTC",time.gmtime())
        note_text=("# 历史来源哈希元数据共享与原回执逐字恢复\n\n"
          f"实际pull父提交{parent}，维护{now}，run {os.environ['GITHUB_RUN_ID']}。\n"
          f"根README§15限制课题总大小并要求只留来源/参数/run/输出SHA；"
          f"本次在{len(original)}份旧Actions回执间共享重复的source_files映射，"
          f"{len(rows)}份使用显式{MARK}表示，减少{gain}B。"
          "每个来源文件名、SHA256、字节数都保留；所有run、输出SHA、request、结论和"
          "source_files外的字节保持原样。没有删除旧输入、脚本、结论或改写历史。\n\n"
          "读取这种映射须用本次脚本的decode_map；expand_receipt返回原始UTF-8全文。"
          "标记只含先前回执的完整路径、其展开映射SHA256、替换项、删除项和本映射展开SHA256；"
          "引用构成有限有向无环图，每次展开同时检查两端SHA。未编码回执仍是直接映射。"
          "原生任务对每份回执逐字恢复并与修改前bytes比较，全部相同，才普通提交。"
          "原始版本也仍在上述git父提交中。此处不存计算输出，不把证书分块。\n\n"
          f"来源{cfg['source_script']}，blob {H.byte_hash(src)}；"
          f"配置{cfg['configuration_path']}，SHA256 {sha(cfgraw)}；触发{trigger}。"
          "逐文件前后blob/SHA256/字节数及全题实际Git树大小保留于原生工件。"
          "元数据共享不改变任何科学结论或准入状态。\n")
        Path(note).write_text(note_text)
        hp=Path(PROJECT+"/HANDOFF.md");h=hp.read_text()
        h=re.sub(r"公开最近成功的终端 pull／双 README 检查为 \*\*.*?\*\*。",
          "公开最近成功的终端 pull／双 README 检查为 **"+now+" / "+parent+"**。",h,count=1)
        if len(h.encode())>=10000:raise ValueError("HANDOFF size")
        hp.write_text(h)
        lp=Path(PROJECT+"/log.md");lp.write_text(lp.read_text()+
          f"\n- {now} / Astra-new-mechanism-4fe8b2c7-20261202：实际partial pull且双README未变；"
          f"共享{len(rows)}份历史来源哈希映射，原回执逐字恢复全通过，回收{gain}B；"
          f"run {os.environ['GITHUB_RUN_ID']}。输入、证明、脚本、run及输出SHA全保留，继续同物全g与宏下界。\n")
        H.git(["add","--sparse","--"]+sorted(list(rewritten)+[note,str(hp),str(lp)]))
        tree=H.outgit(["write-tree"]).decode().strip();size_after=H.tree_bytes(tree)
        if size_after>=cfg["maximum_topic_bytes"] or size_after>=size_before:
            raise ArithmeticError(("Actual full-tree size",size_before,size_after))
        H.git(["commit","-m","Share repeated historical source metadata with exact receipt recovery [skip ci]"])
        receipt=dict(status="ready",run=os.environ["GITHUB_RUN_ID"],trigger=trigger,
          source_blob=H.byte_hash(src),config_sha256=sha(cfgraw),parent=parent,
          original_receipts=len(original),changed=len(rows),raw_source_map_gain=gain,
          topic_bytes_before=size_before,topic_bytes_after=size_after,
          all_original_receipts_byte_identical=True,skipped=skipped,attempts=attempt)
        (OUT/"files.json").write_text(json.dumps(rows,indent=2)+"\n")
        (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
        pushed=H.git(["push","origin","HEAD:main"],allow_failure=True)
        if pushed.returncode==0:
            receipt.update(status="completed",pushed_commit=H.outgit(["rev-parse","HEAD"]).decode().strip())
            (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
            print("ACTUAL_SHARED_SOURCE_METADATA_RESULT",dumps(receipt),flush=True);return
        print("NONFASTFORWARD_OR_NETWORK_RETRY",H.safe(pushed.stderr.decode(errors="replace"))[:400],flush=True)
        old=H.outgit(["rev-parse","HEAD"]).decode().strip()
        rebased=H.git(["pull","--rebase","origin","main"],allow_failure=True)
        if rebased.returncode==0:
            H.check_rules(cfg,old)
            current=H.outgit(["rev-parse","origin/main"]).decode().strip()
            h=hp.read_text();stamp=time.strftime("%Y-%m-%d %H:%M:%S UTC",time.gmtime())
            h=re.sub(r"公开最近成功的终端 pull／双 README 检查为 \*\*.*?\*\*。",
              "公开最近成功的终端 pull／双 README 检查为 **"+stamp+" / "+current+"**。",h,count=1)
            hp.write_text(h);H.git(["add","--sparse",str(hp)]);H.git(["commit","--amend","--no-edit"])
            if H.tree_bytes("HEAD")>=cfg["maximum_topic_bytes"]:raise ArithmeticError("Rebased size")
            pushed=H.git(["push","origin","HEAD:main"],allow_failure=True)
            if pushed.returncode==0:
                receipt.update(status="completed",pushed_commit=H.outgit(["rev-parse","HEAD"]).decode().strip(),
                  topic_bytes_after=H.tree_bytes("HEAD"),actual_pull_rebase_used=True)
                (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
                print("ACTUAL_SHARED_SOURCE_METADATA_RESULT",dumps(receipt),flush=True);return
        H.git(["rebase","--abort"],allow_failure=True)
        H.git(["fetch","--filter=blob:none","origin","main"])
        H.git(["reset","--hard","FETCH_HEAD"]);H.check_rules(cfg,old)
        time.sleep(min(60,2*attempt))

if __name__=="__main__":main()
