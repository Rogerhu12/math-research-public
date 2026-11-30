import base64,datetime,json,os,re,subprocess,sys
from pathlib import Path
from zoneinfo import ZoneInfo
REPO=Path(__file__).parent/"public"
TOPIC="topics/invariant-subspace-problem/"
SESSION="Astra-ISP-8542378f-20261127"
EXPECTED={"README.md":"99c5ad8d06e939e6cfbbab1afdeffa5463f15f18",TOPIC+"README.md":"5fbd905291dd044c88d35bd9c07ac0e586ff795a"}
spec=json.loads(Path(sys.argv[1]).read_text());secret=sys.argv[2]
PULLS=[]
auth=base64.b64encode(("x-access-token:"+secret).encode()).decode()
prefix=["git","-c","user.name="+SESSION,"-c","user.email=ai-assisted@users.noreply.github.com","-c","credential.helper=","-c","http.https://github.com/.extraHeader=AUTHORIZATION: basic "+auth]
def out(v):print(json.dumps(v,ensure_ascii=False,separators=(",",":")),flush=True)
def git(args,check=True):
 p=subprocess.run(prefix+args,cwd=REPO,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=dict(os.environ,GIT_TERMINAL_PROMPT="0",GIT_EDITOR="true"))
 if check and p.returncode:
  out({"operation":args[0],"returncode":p.returncode,"output":(p.stdout+p.stderr).replace(secret,"[redacted]").replace(auth,"[redacted]")});raise SystemExit(p.returncode)
 return p
def txt(args):return git(args).stdout.strip()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def pull():
 before=txt(["rev-parse","HEAD"])
 git(["pull","--rebase","origin","main"])
 local=txt(["rev-parse","HEAD"]);after=txt(["rev-parse","origin/main"])
 rules={p:txt(["rev-parse","origin/main:"+p]) for p in EXPECTED}
 for p,old in EXPECTED.items():
  if rules[p]!=old:
   out({"changed_rules":p,"old":old,"new":rules[p],"commit":after,"diff":txt(["diff",old,rules[p],"--"])});raise SystemExit(41)
 rec={"session":SESSION,"kind":"actual-local-git-pull-rebase","before":before,"after":after,"afterLocalHead":local,"utc":now(),"rules":rules,"rulesUnchanged":True,"partialCloneFilter":txt(["config","--get","remote.origin.partialclonefilter"])}
 PULLS.append(rec);out({"actual_pull":rec});return rec
def line(s,p,new):
 rows=s.splitlines();ix=[i for i,v in enumerate(rows) if v.startswith(p)]
 if len(ix)!=1:raise RuntimeError("nonunique line "+p)
 rows[ix[0]]=new;return "\n".join(rows)+"\n"
def once(s,a,b):
 if not a or s.count(a)!=1:raise RuntimeError("nonunique replacement")
 return s.replace(a,b,1)
def write(path,content):
 p=Path(path)
 if p.is_absolute() or ".." in p.parts:raise RuntimeError("unsafe path")
 if not(path.startswith(TOPIC) or re.fullmatch(r"\.github/workflows/invariant-subspace[-a-z0-9]+\.yml",path)):raise RuntimeError("outside topic")
 if path.endswith(".md") and len(content.encode())>=100000:raise RuntimeError("Markdown 100KB")
 dst=REPO/path;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(content)
def rulesline(h,r):
 return re.sub(r"^- \*\*最近实际 pull / 已读规则提交：\*\*[^\n]*$",lambda m:"- **最近实际 pull / 已读规则提交：** "+r["after"]+"（"+r["utc"]+"，本地真实pull --rebase，两README无差异）；全部已读提交见[本次pull记录](notes/local-terminal-pulls-8542/"+str(spec["number"])+".json)。",h,flags=re.M)
if txt(["status","--porcelain"]):raise RuntimeError("dirty publication checkout")
rec=pull();paths={"H":"HANDOFF.md","O":"open.md","I":"results.md","L":"log.md"}
body={k:(REPO/TOPIC/v).read_text() for k,v in paths.items()};files=[]
for key,field in [("H","archiveH"),("O","archiveOpen"),("I","archiveResults"),("L","archiveLog")]:
 if spec.get(field):files.append({"path":TOPIC+spec[field],"content":body[key]})
if spec.get("archiveLog"):
 chunks=[x for x in re.split(r"(?=^2026-\d\d-\d\d \d\d:\d\d Asia/Taipei)",body["L"],flags=re.M) if x.startswith("2026-")]
 body["L"]="# 研究日志\n\n此前全部日志见[完整快照]("+spec["archiveLog"]+")及其归档链。\n\n"+"".join(chunks[-10:])
if spec.get("archiveResults"):
 at=body["I"].index("## 新增结论")
 recent=re.split(r"\n\n(?=- )",body["I"][at+len("## 新增结论"):].strip())[:30]
 body["I"]=body["I"][:at]+"此前完整索引见[完整快照]("+spec["archiveResults"]+")及归档链。\n\n## 新增结论\n\n"+"\n\n".join(recent)+"\n"
for k,f in [("H","hLines"),("O","openLines")]:
 for p,n in spec.get(f,[]):body[k]=line(body[k],p,n)
for k,f in [("H","hReplacements"),("O","openReplacements"),("I","indexReplacements"),("L","logReplacements")]:
 for a,b in spec.get(f,[]):body[k]=once(body[k],a,b)
if spec.get("archiveH"):body["H"]=re.sub(r"^- 所有被压缩的精确结论/来源/失败身份保\[最新完整H\]\([^)]*\)","- 所有被压缩的精确结论/来源/失败身份保[最新完整H]("+spec["archiveH"]+")",body["H"],flags=re.M)
if spec.get("archiveOpen"):body["O"]=re.sub(r"此前全部原条目、来源、失败范围与开放接口保\[本次完整快照\]\([^)]*\)","此前全部原条目、来源、失败范围与开放接口保[本次完整快照]("+spec["archiveOpen"]+")",body["O"])
if spec.get("indexEntry"):body["I"]=once(body["I"],"## 新增结论\n","## 新增结论\n\n"+spec["indexEntry"]+"\n")
if len(spec.get("logLines",[]))>4:raise RuntimeError("log max four")
if spec.get("logLines"):
 date=datetime.datetime.now(ZoneInfo("Asia/Taipei")).strftime("%Y-%m-%d %H:%M")
 body["L"]=body["L"].rstrip()+"\n\n"+date+" Asia/Taipei｜"+SESSION+"\n"+"\n".join("- "+v for v in spec["logLines"])+"\n"
body["H"]=rulesline(body["H"],rec)
if len(body["H"].encode())>=10000:raise RuntimeError("HANDOFF 10KB")
for f in spec.get("files",[]):files.append({"path":f["path"],"content":f["content"] if "content" in f else Path(f["local"]).read_text()})
for k,p in paths.items():files.append({"path":TOPIC+p,"content":body[k]})
receipt=TOPIC+"notes/local-terminal-pulls-8542/"+str(spec["number"])+".json"
files.append({"path":receipt,"content":json.dumps({"session":SESSION,"pulls":PULLS},ensure_ascii=False,indent=2)+"\n"})
changed=[f["path"] for f in files]
if len(set(changed))!=len(changed):raise RuntimeError("duplicate paths")
for f in files:write(f["path"],f["content"])
git(["add","--sparse","--",*changed]);staged=txt(["diff","--cached","--name-only"]).splitlines()
if not set(staged)<=set(changed):raise RuntimeError("unexpected staged path")
git(["commit","-m",spec["message"]])
attempt=0
while True:
 attempt+=1;p=git(["push","origin","HEAD:main"],False)
 if p.returncode==0:
  out({"status":"pushed","commit":txt(["rev-parse","HEAD"]),"utc":now(),"attempts":attempt,"number":spec["number"],"lastRulesReadCommit":rec["after"],"files":len(staged),"Hbytes":len((REPO/TOPIC/"HANDOFF.md").read_bytes()),"Obytes":len((REPO/TOPIC/"open.md").read_bytes())});break
 out({"pushRejected":True,"attempt":attempt,"output":(p.stdout+p.stderr).replace(secret,"[redacted]").replace(auth,"[redacted]")})
 rec=pull();h=rulesline((REPO/TOPIC/"HANDOFF.md").read_text(),rec)
 if len(h.encode())>=10000:raise RuntimeError("HANDOFF 10KB after rebase")
 write(TOPIC+"HANDOFF.md",h);write(receipt,json.dumps({"session":SESSION,"pulls":PULLS},ensure_ascii=False,indent=2)+"\n")
 git(["add","--sparse","--",TOPIC+"HANDOFF.md",receipt]);git(["commit","--amend","--no-edit"])
