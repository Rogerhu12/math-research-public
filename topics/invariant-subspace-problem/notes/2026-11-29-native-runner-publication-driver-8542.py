#!/usr/bin/env python3
"""ISP 8542 native runner publication. No mathematical computation.
The workflow's standard GITHUB_TOKEN stays only in runtime environment/argv.
Only one prewritten conclusion is applied after an actual partial-clone pull.
"""
import base64,datetime,hashlib,json,os,re,signal,subprocess,sys,urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo
REPO=Path(sys.argv[1]).resolve()
SPEC_PATH=Path(sys.argv[2])
secret=os.environ["GITHUB_TOKEN"]
auth=base64.b64encode(("x-access-token:"+secret).encode()).decode()
GP=["git","-c","user.name=Astra-ISP-8542378f-20261127","-c","user.email=ai-assisted@users.noreply.github.com","-c","credential.helper=","-c","http.https://github.com/.extraHeader=AUTHORIZATION: basic "+auth]
TOPIC="topics/invariant-subspace-problem/"
SESSION="Astra-ISP-8542378f-20261127"
EXPECTED={"README.md":"7995ed481ede27c17bd5bc67b80604612403a328",TOPIC+"README.md":"5fbd905291dd044c88d35bd9c07ac0e586ff795a"}
spec_text=SPEC_PATH.read_text()
spec=json.loads(spec_text)
PULLS=[]
def emit(x):print(json.dumps(x,ensure_ascii=False,separators=(",",":")),flush=True)
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def git(args,check=True):
 p=subprocess.Popen(GP+args,cwd=REPO,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True)
 try:
  out,err=p.communicate(timeout=90)
 except subprocess.TimeoutExpired:
  os.killpg(p.pid,signal.SIGKILL);out,err=p.communicate()
  emit({"git_operation":args[0],"timeoutSeconds":90,"utc":now(),"output":(out+err).replace(secret,"[redacted]").replace(auth,"[redacted]")[-3000:]})
  raise SystemExit(42)
 r=subprocess.CompletedProcess(args,p.returncode,out,err)
 if check and r.returncode:
  emit({"git_operation":args[0],"returncode":r.returncode,"output":(r.stdout+r.stderr).replace(secret,"[redacted]").replace(auth,"[redacted]")})
  raise SystemExit(r.returncode)
 return r
def txt(args):return git(args).stdout.strip()
TOPIC_SIZE_CACHE={}
TOPIC_PATH_METADATA_CACHE={}
def audit_committed_topic():
 published_tree=txt(["rev-parse","origin/main:"+TOPIC.rstrip("/")])
 if published_tree not in TOPIC_SIZE_CACHE:
  url="https://api.github.com/repos/Rogerhu12/math-research-public/git/trees/"+published_tree+"?recursive=1"
  request=urllib.request.Request(url,headers={"Authorization":"Bearer "+secret,"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"})
  with urllib.request.urlopen(request,timeout=60) as response:metadata=json.load(response)
  if metadata.get("truncated"):raise RuntimeError("truncated topic metadata")
  TOPIC_SIZE_CACHE[published_tree]={item["sha"]:int(item["size"]) for item in metadata["tree"] if item["type"]=="blob"}
  TOPIC_PATH_METADATA_CACHE[published_tree]=[{"path":item["path"],"sha":item["sha"],"bytes":int(item["size"])} for item in metadata["tree"] if item["type"]=="blob"]
 if spec.get("capacityReport"):
  candidates=[item for item in TOPIC_PATH_METADATA_CACHE[published_tree] if item["path"].lower().endswith((".json",".jsonl",".csv",".txt",".gz",".bin",".npz",".dat"))]
  candidates.sort(key=lambda item:(-item["bytes"],item["path"]))
  emit({"capacityCandidateMetadata":candidates[:30],"metadataOnly":True,"filesNotRead":True})
 sizes=TOPIC_SIZE_CACHE[published_tree]
 records=git(["ls-tree","-r","-z","HEAD","--",TOPIC]).stdout.split("\0")
 count=0;total=0;largest_md={"path":None,"bytes":0};violations=[]
 for record in records:
  if not record:continue
  meta,path=record.split("\t",1)
  mode,kind,sha=meta.split()
  if kind!="blob":continue
  amount=sizes[sha] if sha in sizes else int(txt(["cat-file","-s",sha]))
  count+=1;total+=amount
  if path.endswith(".md"):
   if amount>largest_md["bytes"]:largest_md={"path":path,"bytes":amount}
   if amount>=100000:violations.append({"path":path,"bytes":amount})
 audit={"commit":txt(["rev-parse","HEAD"]),"utc":now(),"publishedMetadataTree":published_tree,"files":count,"bytes":total,"limitBytes":200000000,"largestMarkdown":largest_md,"markdownViolations":violations}
 emit({"topicMetadataAudit":audit})
 if total>=200000000 or violations:raise RuntimeError("topic committed-file capacity limit")
 return audit
def pull():
 before=txt(["rev-parse","HEAD"])
 git(["pull","--rebase","origin","main"])
 after=txt(["rev-parse","origin/main"])
 actual={p:txt(["rev-parse","origin/main:"+p]) for p in EXPECTED}
 for p,sha in EXPECTED.items():
  if actual[p]!=sha:
   emit({"changed_rules":p,"old":sha,"new":actual[p],"commit":after,"diff":txt(["diff",sha,actual[p],"--"])})
   raise SystemExit(41)
 rec={"session":SESSION,"kind":"actual-actions-publication-git-pull-rebase","before":before,"after":after,"afterLocalHead":txt(["rev-parse","HEAD"]),"utc":now(),"rules":actual,"rulesUnchanged":True,"partialCloneFilter":txt(["config","--get","remote.origin.partialclonefilter"]),"actionsRunId":os.environ["GITHUB_RUN_ID"],"actionsRunAttempt":os.environ["GITHUB_RUN_ATTEMPT"],"publisherPin":os.environ["ISP_PIN"]}
 PULLS.append(rec);emit({"actual_pull":rec});return rec
def valid(path):
 p=Path(path)
 if p.is_absolute() or ".." in p.parts or not path.startswith(TOPIC):raise RuntimeError("outside authorized topic publication")
def write(path,s):
 valid(path)
 if path.endswith(".md") and len(s.encode())>=100000:raise RuntimeError("Markdown 100KB")
 p=REPO/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
def replace_once(s,a,b,label):
 if not a or s.count(a)!=1:raise RuntimeError("nonunique "+label)
 return s.replace(a,b,1)
def replace_line(s,prefix,new,label):
 rows=s.splitlines();hits=[i for i,r in enumerate(rows) if r.startswith(prefix)]
 if len(hits)!=1:raise RuntimeError("nonunique line "+label)
 rows[hits[0]]=new;return "\n".join(rows)+"\n"
def h_rules(h,rec):
 line="- **最近实际 pull / 已读规则提交：** "+rec["after"]+"（"+rec["utc"]+"，本题runner真实pull --rebase，两README无差异）；全部已读提交见[本次pull记录](notes/native-runner-pulls-8542/"+str(spec["number"])+".json)。"
 return re.sub(r"^- \*\*最近实际 pull / 已读规则提交：\*\*[^\n]*$",lambda m:line,h,flags=re.M)
def blob(sha,expected=None):
 if not re.fullmatch("[0-9a-f]{40}",sha):raise RuntimeError("bad immutable blob id")
 req=urllib.request.Request("https://api.github.com/repos/Rogerhu12/math-research-public/git/blobs/"+sha,headers={"Authorization":"Bearer "+secret,"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"})
 with urllib.request.urlopen(req,timeout=60) as f:r=json.load(f)
 if r.get("encoding")!="base64":raise RuntimeError("unexpected blob encoding")
 data=base64.b64decode(r["content"])
 actual=hashlib.sha1(("blob "+str(len(data))+"\0").encode()+data).hexdigest()
 if actual!=sha or r["sha"]!=sha:raise RuntimeError("blob hash mismatch")
 if expected and hashlib.sha256(data).hexdigest()!=expected:raise RuntimeError("source SHA256 mismatch")
 return data.decode("utf-8")
def refresh_before_push():
 before=txt(["rev-parse","HEAD"])
 rec=pull()
 already=git(["merge-base","--is-ancestor",before,"origin/main"],check=False).returncode==0
 h=h_rules((REPO/TOPIC/"HANDOFF.md").read_text(),rec)
 if len(h.encode())>=10000:raise RuntimeError("HANDOFF 10KB after rebase")
 write(TOPIC+"HANDOFF.md",h)
 write(receipt_path,json.dumps({"session":SESSION,"pulls":PULLS},ensure_ascii=False,indent=2)+"\n")
 git(["add","--sparse","--",TOPIC+"HANDOFF.md",receipt_path])
 if already:
  git(["commit","-m","ISP record actual rules read after published conclusion "+str(spec["number"])])
 else:
  git(["commit","--amend","--no-edit"])
 return rec

if txt(["status","--porcelain"]):raise RuntimeError("clean checkout required")
rec=pull()
body={k:(REPO/TOPIC/v).read_text() for k,v in {"H":"HANDOFF.md","O":"open.md","I":"results.md","L":"log.md"}.items()}
files=[]
for key,field in [("H","archiveH"),("O","archiveOpen"),("I","archiveResults"),("L","archiveLog")]:
 if spec.get(field):files.append((TOPIC+spec[field],body[key]))
if spec.get("archiveLog"):
 chunks=re.split(r"(?=^2026-\d\d-\d\d \d\d:\d\d Asia/Taipei)",body["L"],flags=re.M)
 chunks=[v for v in chunks if v.startswith("2026-")]
 body["L"]="# 研究日志\n\n此前全部日志见[完整快照]("+spec["archiveLog"]+")及其归档链。\n\n"+"".join(chunks[-10:])
if spec.get("archiveResults"):
 marker="## 新增结论";at=body["I"].index(marker)
 recent=re.split(r"\n\n(?=- )",body["I"][at+len(marker):].strip())[:30]
 body["I"]=body["I"][:at]+"此前完整索引见[完整快照]("+spec["archiveResults"]+")及归档链。\n\n"+marker+"\n\n"+"\n\n".join(recent)+"\n"
for key,field in [("H","hLines"),("O","openLines")]:
 for prefix,new in spec.get(field,[]):body[key]=replace_line(body[key],prefix,new,field)
for key,field in [("H","hReplacements"),("O","openReplacements"),("I","indexReplacements"),("L","logReplacements")]:
 for a,b in spec.get(field,[]):body[key]=replace_once(body[key],a,b,field)
if spec.get("archiveH"):
 body["H"]=re.sub(r"^- 所有被压缩的精确结论/来源/失败身份保\[最新完整H\]\([^)]*\)","- 所有被压缩的精确结论/来源/失败身份保[最新完整H]("+spec["archiveH"]+")",body["H"],flags=re.M)
if spec.get("archiveOpen"):
 body["O"]=re.sub(r"此前全部原条目、来源、失败范围与开放接口保\[本次完整快照\]\([^)]*\)","此前全部原条目、来源、失败范围与开放接口保[本次完整快照]("+spec["archiveOpen"]+")",body["O"])
if spec.get("indexEntry"):body["I"]=replace_once(body["I"],"## 新增结论\n","## 新增结论\n\n"+spec["indexEntry"]+"\n","index")
if len(spec.get("logLines",[]))>4:raise RuntimeError("max four log bullets")
if spec.get("logLines"):
 date=datetime.datetime.now(ZoneInfo("Asia/Taipei")).strftime("%Y-%m-%d %H:%M")
 body["L"]=body["L"].rstrip()+"\n\n"+date+" Asia/Taipei｜"+SESSION+"\n"+"\n".join("- "+v for v in spec["logLines"])+"\n"
body["H"]=h_rules(body["H"],rec)
if len(body["H"].encode())>=10000:raise RuntimeError("HANDOFF 10KB")
for f in spec.get("files",[]):files.append((f["path"],f["content"] if "content" in f else blob(f["blob"],f.get("sha256"))))
for key,name in {"H":"HANDOFF.md","O":"open.md","I":"results.md","L":"log.md"}.items():files.append((TOPIC+name,body[key]))
receipt_path=TOPIC+"notes/native-runner-pulls-8542/"+str(spec["number"])+".json"
files.append((receipt_path,json.dumps({"session":SESSION,"pulls":PULLS},ensure_ascii=False,indent=2)+"\n"))
files.append((TOPIC+"notes/native-publish-requests-8542/"+str(spec["number"])+".json",spec_text))
compactions=[]
for request in spec.get("compactJsonIndent",[]):
 path=request["path"];valid(path)
 if not path.endswith(".json"):raise RuntimeError("JSON indentation only")
 actual=txt(["rev-parse","HEAD:"+path])
 if actual!=request["blob"]:raise RuntimeError("metadata source changed")
 original=blob(actual)
 parsed=json.loads(original)
 identity=request.get("identity")
 if identity is None:identity={"format":request["format"]}
 if not isinstance(parsed,dict) or not isinstance(identity,dict) or not identity or any(k not in parsed or parsed[k]!=v for k,v in identity.items()):raise RuntimeError("unexpected metadata identity")
 compacted="\n".join(line.lstrip(" \t") for line in original.split("\n"))
 if json.loads(compacted)!=parsed:raise RuntimeError("JSON values changed")
 before_bytes=original.encode("utf-8");after_bytes=compacted.encode("utf-8")
 if len(after_bytes)>=len(before_bytes):raise RuntimeError("no indentation reduction")
 files.append((path,compacted))
 compactions.append({"path":path,"beforeBlob":actual,"beforeBytes":len(before_bytes),"beforeSHA256":hashlib.sha256(before_bytes).hexdigest(),"afterBytes":len(after_bytes),"afterSHA256":hashlib.sha256(after_bytes).hexdigest(),"bytesSaved":len(before_bytes)-len(after_bytes),"jsonValuesUnchanged":True,"allNonIndentationCharactersUnchanged":True,"metadataIdentity":identity,"catalogueFormat":parsed.get("format")})
if compactions:
 compact_receipt=spec["compactJsonReceipt"];valid(compact_receipt)
 files.append((compact_receipt,json.dumps({"session":SESSION,"utc":now(),"sourceCommit":rec["after"],"method":"remove only leading spaces and tabs on LF-delimited valid JSON lines; preserve every other character","mathematicsExecuted":False,"files":compactions},ensure_ascii=False,indent=2)+"\n"))
 emit({"jsonIndentCompaction":compactions,"mathematicsExecuted":False})
for path,content in files:write(path,content)
changed=[p for p,c in files]
if len(changed)!=len(set(changed)):raise RuntimeError("duplicate path")
git(["add","--sparse","--",*changed])
staged=txt(["diff","--cached","--name-only"]).splitlines()
if not set(staged)<=set(changed):raise RuntimeError("unexpected stage")
git(["-c","user.name="+SESSION,"-c","user.email=ai-assisted@users.noreply.github.com","commit","-m",spec["message"]])
attempt=0
rec=refresh_before_push()
while True:
 attempt+=1
 audit_committed_topic()
 p=git(["push","origin","HEAD:main"],check=False)
 if p.returncode==0:
  result={"status":"pushed","commit":txt(["rev-parse","HEAD"]),"utc":now(),"attempts":attempt,"number":spec["number"],"lastRulesReadCommit":rec["after"],"files":len(staged),"Hbytes":len((REPO/TOPIC/"HANDOFF.md").read_bytes()),"Obytes":len((REPO/TOPIC/"open.md").read_bytes())}
  emit(result)
  Path(os.environ["RUNNER_TEMP"],"isp-publication-result.json").write_text(json.dumps(result))
  break
 emit({"pushRejected":True,"attempt":attempt,"output":(p.stdout+p.stderr).replace(secret,"[redacted]").replace(auth,"[redacted]")})
 rec=refresh_before_push()
