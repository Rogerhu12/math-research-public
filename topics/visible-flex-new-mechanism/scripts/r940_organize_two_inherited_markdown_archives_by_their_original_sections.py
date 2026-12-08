"""Move two inherited oversized Markdown archives into their logical sections.

All mathematical prose is retained. Only relative in-document links are
redirected through the original-path index; no scientific computation runs.
"""
import hashlib,json,os,re,subprocess,sys,time
from datetime import datetime,timezone
from pathlib import Path

PROJECT="topics/visible-flex-new-mechanism"
OUT=Path("native-section-archive-receipt")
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


def headings(text):
    result=[];offset=0;fence=None
    for line in text.splitlines(keepends=True):
        match=re.match(r"^[ \t]{0,3}("+chr(96)+r"{3,}|~{3,})",line)
        if match:
            token=match.group(1)
            if fence is None:fence=(token[0],len(token))
            elif token[0]==fence[0] and len(token)>=fence[1]:fence=None
        elif fence is None:
            match=re.match(r"^(#{1,6})[ \t]+(.+?)[ \t]*(?:\r?\n)?$",line)
            if match:result.append((offset,len(match.group(1)),line.rstrip("\r\n")))
        offset+=len(line)
    return result

def sections(text,maximum):
    hs=headings(text);candidates=[h for h in hs if h[0]>0]
    if not candidates:raise ArithmeticError("No natural Markdown section exists")
    level=min(h[1] for h in candidates)
    cuts=[h[0] for h in candidates if h[1]<=2]
    if not cuts:cuts=[h[0] for h in candidates if h[1]==level]
    prefix=text[:cuts[0]];parts=[text[a:b] for a,b in zip(cuts,cuts[1:]+[len(text)])]
    answer=[]
    for part in parts:
        if len(part.encode())<maximum:answer.append(part);continue
        sub=headings(part);deeper=[h[0] for h in sub if h[0]>0]
        if not deeper:raise ArithmeticError("One natural section exceeds the text cap; mathematical subdivision is required")
        sublevel=min(h[1] for h in sub if h[0]>0)
        boundaries=[h[0] for h in sub if h[0]>0 and h[1]==sublevel]
        boundaries=[0]+boundaries[1:]+[len(part)]
        pieces=[part[a:b] for a,b in zip(boundaries,boundaries[1:])]
        if any(len(p.encode())>=maximum for p in pieces):
            raise ArithmeticError("A natural subsection still exceeds the cap; retain it without arbitrary data chunks")
        answer.extend(pieces)
    if len(prefix.encode())>=maximum or prefix+"".join(answer)!=text:raise ArithmeticError("Natural-section reconstruction failed")
    return prefix,answer

def links_via_original(text,name):
    lines=[];fence=None;count=0
    for line in text.splitlines(keepends=True):
        match=re.match(r"^[ \t]{0,3}("+chr(96)+r"{3,}|~{3,})",line)
        if match:
            token=match.group(1)
            if fence is None:fence=(token[0],len(token))
            elif token[0]==fence[0] and len(token)>=fence[1]:fence=None
        elif fence is None:
            line,n=re.subn(r"\]\((#[^)\s]+)\)",lambda m:"]("+name+m.group(1)+")",line);count+=n
            line,n=re.subn(r"^(\s*\[[^]]+\]:\s*)(#[^\s]+)",lambda m:m.group(1)+name+m.group(2),line);count+=n
        lines.append(line)
    return "".join(lines),count

def record_pull(cfg,old,receipt):
    checked=check_rules(cfg,old);remote=outgit(["rev-parse","refs/remotes/origin/main"]).decode().strip()
    stamp=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    hpath=Path(PROJECT+"/HANDOFF.md");text=hpath.read_text()
    pattern=r"公开最近成功的终端 pull／双 README 检查为 \*\*[^*]*\*\*。"
    replacement="公开最近成功的终端 pull／双 README 检查为 **"+stamp+" / "+remote+"**。"
    text,n=re.subn(pattern,lambda m:replacement,text,count=1)
    if n!=1:raise ArithmeticError("Current handoff synchronization record changed; preserve its contents")
    if len(text.encode())>=10000:raise ArithmeticError("Handoff cap")
    hpath.write_text(text)
    receipt.setdefault("actual_pull_checks",[]).append(dict(at=stamp,checked_head=checked,public_main=remote,
        root_readme=cfg["root_readme_blob"],topic_readme=cfg["topic_readme_blob"]))
    print("ACTUAL_ARCHIVE_PULL_RULE_CHECK",json.dumps(receipt["actual_pull_checks"][-1]),flush=True)
    (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
    return remote

def main():
    OUT.mkdir(exist_ok=True);cfgpath=Path(sys.argv[1]);cfgbytes=cfgpath.read_bytes();cfg=json.loads(cfgbytes)
    trigger=os.environ["GITHUB_SHA"];source=Path(__file__).read_bytes()
    receipt=dict(run=os.environ["GITHUB_RUN_ID"],trigger=trigger,source_blob=byte_hash(source),
        config_sha256=hashlib.sha256(cfgbytes).hexdigest(),status="started",no_scientific_computation_repeated=True)
    (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
    paths=["README.md",PROJECT+"/README.md",PROJECT+"/HANDOFF.md",PROJECT+"/log.md",
        cfg["source_script"],cfg["configuration_path"],cfg["note_path"]]+[x["path"] for x in cfg["archives"]]
    pinned={}
    for item in cfg["archives"]:pinned[item["path"]]=blob(item["path"],trigger)
    git(["config","user.name","Astra research maintenance"])
    git(["config","user.email","astra-research-maintenance@users.noreply.github.com"])
    git(["config","core.autocrlf","false"])
    git(["fetch","--filter=blob:none","origin","main"]);git(["checkout","-B","main","FETCH_HEAD"])
    git(["sparse-checkout","set","--no-cone","--stdin"],data=("\n".join("/"+p for p in paths)+"\n").encode())
    check_rules(cfg,trigger);attempt=0
    while True:
        attempt+=1;before=outgit(["rev-parse","HEAD"]).decode().strip()
        pulled=git(["pull","--rebase","origin","main"],allow_failure=True)
        if pulled.returncode:
            git(["rebase","--abort"],allow_failure=True);time.sleep(min(60,attempt*3));continue
        parent=record_pull(cfg,before,receipt)
        prime_topic_size_cache("HEAD");baseline=tree_bytes("HEAD")
        changed=[PROJECT+"/HANDOFF.md"];rows=[]
        for item in cfg["archives"]:
            path=Path(item["path"]);raw=path.read_bytes()
            if byte_hash(raw)!=pinned[str(path)]:
                raise ArithmeticError("Archive changed since trigger; inspect its difference: "+str(path))
            if len(raw)!=item["expected_bytes"]:raise ArithmeticError("Inherited archive size changed: "+str(path))
            text=raw.decode("utf-8")
            print("ACTUAL_ARCHIVE_NATURAL_HEADINGS",json.dumps(dict(path=str(path),bytes=len(raw),
                first_heading_positions=[(x[0],x[1]) for x in headings(text)[:12]],heading_count=len(headings(text)))),flush=True)
            prefix,parts=sections(text,cfg["maximum_section_bytes"])
            records=[]
            if len(prefix.encode())>30000:
                intro=path.with_name(path.stem+"-overview.md")
                body,link_changes=links_via_original(prefix,path.name)
                content="[回到本历史文稿的完整目录]("+path.name+")\n\n"+body
                if len(content.encode())>=100000:raise ArithmeticError("The single original introductory section is still oversized")
                if intro.exists():raise ArithmeticError("An existing original overview would be overwritten")
                intro.write_text(content);changed.append(str(intro))
                title=headings(prefix)[0][2] if headings(prefix) else "# 原历史文稿"
                index=title+"\n\n[原文的完整总述与早期记录]("+intro.name+")\n\n"
                records.append(dict(path=str(intro),original_section_sha256=hashlib.sha256(prefix.encode()).hexdigest(),
                    new=metadata(content.encode()),fragment_links_redirected=link_changes,
                    the_entire_original_introduction_is_one_unchanged_logical_section=True))
            else:index=prefix.rstrip()+"\n\n"
            index+="此历史文稿按原有数学章节整理。下列标题保留原锚点，每节正文及原相对路径含义均保留；原完整字节见提交 "+parent+" 的同一路径。\n\n"
            for i,part in enumerate(parts,1):
                dest=path.with_name(path.stem+"-chapter-"+str(i).zfill(3)+".md")
                body,link_changes=links_via_original(part,path.name)
                content="[回到本历史文稿的完整目录]("+path.name+")\n\n"+body
                if len(content.encode())>=100000:raise ArithmeticError("Natural section is still oversized")
                if dest.exists():raise ArithmeticError("An existing chapter would be overwritten")
                dest.write_text(content);changed.append(str(dest))
                for _,_,heading in headings(part):index+=heading+"\n\n[本节全文]("+dest.name+")\n\n"
                records.append(dict(path=str(dest),original_section_sha256=hashlib.sha256(part.encode()).hexdigest(),
                    new=metadata(content.encode()),fragment_links_redirected=link_changes))
            if len(index.encode())>=100000:raise ArithmeticError("Original-path section index is oversized")
            path.write_text(index);changed.append(str(path))
            rows.append(dict(original_path=str(path),old=metadata(raw),index=metadata(index.encode()),chapters=records,
                original_text_exactly_reconstructed_from_natural_sections=True))
        note=("# 两份历史长文按原数学章节整理\n\n"
            "原路径现在是保留全部原标题锚点的目录；每节正文放在同目录的独立章节文件，相对引用的路径层级不变。"
            "唯一文本变化是页内片段链接转经原目录，公式、参数和结论均未改。没有传输大文件到对话，没有把证书数据切块，也没有重做旧计算。\n\n"
            f"原生run {os.environ['GITHUB_RUN_ID']}，触发 {trigger}，源blob {byte_hash(source)}；"
            f"配置SHA256 {hashlib.sha256(cfgbytes).hexdigest()}。原始完整字节在直接父提交 {parent} 的原路径。"
            "原生回执保存每节来源哈希、当前git blob、大小及目录映射，按顺序重新连接原章节与导言精确等于旧全文。\n")
        Path(cfg["note_path"]).write_text(note);changed.append(cfg["note_path"])
        stamp=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        line=f"\n- {stamp} / Astra-new-mechanism-4fe8b2c7-20261202：两份历史长文按原数学章节整理，正文全保留，原路径变完整目录；native {os.environ['GITHUB_RUN_ID']}，未重科学计算，继续全域共同g与法管。\n"
        log=Path(PROJECT+"/log.md");log.write_text(log.read_text()+line);changed.append(str(log))
        git(["add","--sparse","--"]+changed)
        tree=outgit(["write-tree"]).decode().strip();after=tree_bytes(tree)
        if after>=cfg["maximum_topic_bytes"]:raise ArithmeticError(("Topic cap",after))
        git(["commit","-m","Organize two inherited Markdown archives by their original mathematical sections [skip ci]"])
        receipt.update(status="ready",parent=parent,topic_bytes_before=baseline,topic_bytes_after=after,archive_count=len(rows),
            chapter_count=sum(len(x["chapters"]) for x in rows),all_new_markdown_below_100000_bytes=True)
        (OUT/"sections.json").write_text(json.dumps(rows,indent=2)+"\n")
        while True:
            pushed=git(["push","origin","HEAD:main"],allow_failure=True)
            if pushed.returncode==0:
                receipt.update(status="completed",pushed_commit=outgit(["rev-parse","HEAD"]).decode().strip())
                (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
                print("ACTUAL_NATURAL_SECTION_ARCHIVE_RESULT",json.dumps(receipt),flush=True);return
            before=outgit(["rev-parse","HEAD"]).decode().strip()
            rebased=git(["pull","--rebase","origin","main"],allow_failure=True)
            if rebased.returncode==0:
                record_pull(cfg,before,receipt)
                git(["add","--",PROJECT+"/HANDOFF.md"]);git(["commit","--amend","--no-edit"])
                prime_topic_size_cache("refs/remotes/origin/main");receipt["topic_bytes_after"]=tree_bytes("HEAD")
                if receipt["topic_bytes_after"]>=cfg["maximum_topic_bytes"]:raise ArithmeticError("Fresh topic cap")
                continue
            git(["rebase","--abort"],allow_failure=True)
            (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
            git(["fetch","--filter=blob:none","origin","main"]);git(["reset","--hard","FETCH_HEAD"])
            check_rules(cfg,before);time.sleep(min(60,3*attempt));break

if __name__=="__main__":main()
