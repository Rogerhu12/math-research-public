#!/usr/bin/env python3
"""ISP 8542 local publication: real partial-clone pull, rule diff, own commit, rebase/push loop.
Authentication is received only as a command-line argument and is never written.
No mathematics is executed by this driver. Each manifest publishes one conclusion.
"""
import base64,datetime,json,re,subprocess,sys,time
from pathlib import Path
from zoneinfo import ZoneInfo
REPO=Path("/workspace/scratch/8542378f2b73/public")
TOPIC="topics/invariant-subspace-problem/"
SESSION="Astra-ISP-8542378f-20261127"
EXPECTED={"README.md":"99c5ad8d06e939e6cfbbab1afdeffa5463f15f18",
          TOPIC+"README.md":"5fbd905291dd044c88d35bd9c07ac0e586ff795a"}
manifest_path=Path(sys.argv[1])
secret=sys.argv[2]
auth=base64.b64encode(("x-access-token:"+secret).encode()).decode()
git_prefix=["git","-c","http.https://github.com/.extraHeader=AUTHORIZATION: basic "+auth]
spec=json.loads(manifest_path.read_text())
def output(v):
 print(json.dumps(v,ensure_ascii=False,separators=(",",":")),flush=True)
def git(args,check=True):
 p=subprocess.run(git_prefix+args,cwd=REPO,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 if check and p.returncode:
  output({"git_operation":args[0],"returncode":p.returncode,
          "output":(p.stdout+p.stderr).replace(secret,"[redacted]").replace(auth,"[redacted]")})
  raise SystemExit(p.returncode)
 return p
def txt(args):return git(args).stdout.strip()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def pull():
 before=txt(["rev-parse","HEAD"])
 git(["pull","--rebase","origin","main"])
 after_head=txt(["rev-parse","HEAD"])
 after=txt(["rev-parse","origin/main"])
 current={p:txt(["rev-parse","origin/main:"+p]) for p in EXPECTED}
 for path,old in EXPECTED.items():
  if current[path]!=old:
   diff=txt(["diff",old,current[path],"--"])
   output({"changed_rules":path,"old":old,"new":current[path],"commit":after,"diff":diff})
   raise SystemExit(41)
 rec={"session":SESSION,"kind":"actual-local-git-pull-rebase",
      "before":before,"after":after,"afterLocalHead":after_head,"utc":now(),"rules":current,
      "rulesUnchanged":True,"partialCloneFilter":txt(["config","--get","remote.origin.partialclonefilter"])}
 output({"actual_pull":rec})
 return rec
def replace_once(s,a,b,label):
 if not isinstance(a,str) or not a or s.count(a)!=1:raise RuntimeError("nonunique "+label)
 return s.replace(a,b,1)
def replace_line(s,prefix,new,label):
 rows=s.splitlines()
 hit=[i for i,v in enumerate(rows) if v.startswith(prefix)]
 if len(hit)!=1:raise RuntimeError("nonunique line "+label)
 rows[hit[0]]=new
 return "\n".join(rows)+"\n"
def valid_path(path):
 p=Path(path)
 if p.is_absolute() or ".." in p.parts:raise RuntimeError("path traversal")
 if not (path.startswith(TOPIC) or re.fullmatch(r"\.github/workflows/invariant-subspace[-a-z0-9]+\.yml",path)):
  raise RuntimeError("outside authorized topic path")
def write(path,content):
 valid_path(path)
 if path.endswith(".md") and len(content.encode())>=100000:raise RuntimeError("Markdown 100KB")
 p=REPO/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(content)
def h_rules(H,rec):
 line="- **最近实际 pull / 已读规则提交：** "+rec["after"]+"（"+rec["utc"]+"，本地终端真实pull --rebase成功，两README无差异）。"
 H=re.sub(r"^- \*\*最近实际 pull / 已读规则提交：\*\*[^\n]*$",lambda m:line,H,flags=re.M)
 H=re.sub(r"^- \*\*终端(?:断开|恢复)：\*\*[^\n]*$",
   "- **终端恢复：** 2026-11-28 21:56 UTC已恢复；本地公私重新blob:none部分克隆并真实pull。旧Actions执行身份全部保留，不重算数学。",H,flags=re.M)
 H=re.sub(r"^- \*\*终端断开后远端已读：\*\*[^\n]*\n","",H,flags=re.M)
 if spec.get("privatePull"):
  p=spec["privatePull"]
  H=re.sub(r"^- 私库QUEUE本会话进行中已实际核验；[^\n]*$",
    "- 私库QUEUE本会话进行中已实际核验；最近本地真实pull为"+p["utc"]+"/"+p["after"]+"，根README diff无变。公私均部分克隆blob:none。",H,flags=re.M)
 return H
if txt(["status","--porcelain"]):raise RuntimeError("publication requires clean own checkout")
rec=pull()
paths={"H":"HANDOFF.md","O":"open.md","I":"results.md","L":"log.md"}
body={k:(REPO/TOPIC/v).read_text() for k,v in paths.items()}
files=[]
for key,field in [("H","archiveH"),("O","archiveOpen"),("I","archiveResults"),("L","archiveLog")]:
 if spec.get(field):
  files.append({"path":TOPIC+spec[field],"content":body[key]})
if spec.get("archiveLog"):
 chunks=re.split(r"(?=^2026-\d\d-\d\d \d\d:\d\d Asia/Taipei)",body["L"],flags=re.M)
 chunks=[v for v in chunks if v.startswith("2026-")]
 body["L"]="# 研究日志\n\n此前全部日志见[完整快照]("+spec["archiveLog"]+")及其归档链。\n\n"+"".join(chunks[-10:])
if spec.get("archiveResults"):
 marker="## 新增结论"
 at=body["I"].index(marker)
 recent=re.split(r"\n\n(?=- \[)",body["I"][at+len(marker):].strip())[:30]
 body["I"]=body["I"][:at]+"此前完整索引见[完整快照]("+spec["archiveResults"]+")及归档链。\n\n"+marker+"\n\n"+"\n\n".join(recent)+"\n"
for key,field in [("H","hLines"),("O","openLines")]:
 for line_prefix,new in spec.get(field,[]):
  body[key]=replace_line(body[key],line_prefix,new,field)
for key,field in [("H","hReplacements"),("O","openReplacements"),("I","indexReplacements"),("L","logReplacements")]:
 for a,b in spec.get(field,[]):body[key]=replace_once(body[key],a,b,field)
if spec.get("archiveH"):
 body["H"]=re.sub(r"^- 所有被压缩的精确结论/来源/失败身份保\[最新完整H\]\([^)]*\)",
   "- 所有被压缩的精确结论/来源/失败身份保[最新完整H]("+spec["archiveH"]+")",body["H"],flags=re.M)
if spec.get("archiveOpen"):
 body["O"]=re.sub(r"此前全部原条目、来源、失败范围与开放接口保\[本次完整快照\]\([^)]*\)",
   "此前全部原条目、来源、失败范围与开放接口保[本次完整快照]("+spec["archiveOpen"]+")",body["O"])
if spec.get("indexEntry"):
 body["I"]=replace_once(body["I"],"## 新增结论\n","## 新增结论\n\n"+spec["indexEntry"]+"\n","index")
if len(spec.get("logLines",[]))>4:raise RuntimeError("log max four bullets")
if spec.get("logLines"):
 date=datetime.datetime.now(ZoneInfo("Asia/Taipei")).strftime("%Y-%m-%d %H:%M")
 body["L"]=body["L"].rstrip()+"\n\n"+date+" Asia/Taipei｜"+SESSION+"\n"+"\n".join("- "+v for v in spec["logLines"])+"\n"
body["H"]=h_rules(body["H"],rec)
if len(body["H"].encode())>=10000:raise RuntimeError("HANDOFF 10KB")
for f in spec.get("files",[]):
 files.append({"path":f["path"],"content":f["content"] if "content" in f else Path(f["local"]).read_text()})
for key,path in paths.items():files.append({"path":TOPIC+path,"content":body[key]})
receipt_path=TOPIC+"notes/local-terminal-pulls-8542/"+str(spec["number"])+".json"
files.append({"path":receipt_path,"content":json.dumps(rec,ensure_ascii=False,indent=2)+"\n"})
for f in files:write(f["path"],f["content"])
changed=[f["path"] for f in files]
if len(set(changed))!=len(changed):raise RuntimeError("duplicate manifest paths")
git(["add","--sparse","--",*changed])
staged=txt(["diff","--cached","--name-only"]).splitlines()
if not set(staged)<=set(changed):raise RuntimeError("unexpected staged paths")
git(["-c","user.name="+SESSION,"-c","user.email=ai-assisted@users.noreply.github.com",
     "commit","-m",spec["message"]])
attempt=0
while True:
 attempt+=1
 p=git(["push","origin","HEAD:main"],check=False)
 if p.returncode==0:
  output({"status":"pushed","commit":txt(["rev-parse","HEAD"]),"utc":now(),"attempts":attempt,
          "number":spec["number"],"lastRulesReadCommit":rec["after"],
          "files":len(staged),"Hbytes":len((REPO/TOPIC/"HANDOFF.md").read_bytes()),
          "Obytes":len((REPO/TOPIC/"open.md").read_bytes())})
  break
 output({"pushRejected":True,"attempt":attempt,"output":(p.stdout+p.stderr).replace(secret,"[redacted]").replace(auth,"[redacted]")})
 rec=pull()
 H=h_rules((REPO/TOPIC/"HANDOFF.md").read_text(),rec)
 if len(H.encode())>=10000:raise RuntimeError("HANDOFF 10KB after rebase")
 write(TOPIC+"HANDOFF.md",H)
 write(receipt_path,json.dumps(rec,ensure_ascii=False,indent=2)+"\n")
 git(["add","--sparse","--",TOPIC+"HANDOFF.md",receipt_path])
 git(["-c","user.name="+SESSION,"-c","user.email=ai-assisted@users.noreply.github.com",
      "commit","--amend","--no-edit"])

