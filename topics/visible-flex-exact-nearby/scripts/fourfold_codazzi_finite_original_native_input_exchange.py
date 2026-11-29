"""One exact original native input relay and its portable whole-byte reader, without physical target calls."""
from __future__ import annotations
import argparse, ast, base64, hashlib, importlib.util, inspect, json, os, platform, signal, sys
import threading, traceback, urllib.request
from pathlib import Path

TOP="topics/visible-flex-exact-nearby"
OWN=TOP+"/scripts/fourfold_codazzi_finite_original_native_input_exchange.py"
WF=".github/workflows/visible-exact-r150-finite-original-native-input-exchange.yml"
NOTE=TOP+"/notes/2026-11-29-R150-finite-original-native-input-exchange.md"
BASE=TOP+"/scripts/fourfold_codazzi_finite_negative_root_five_columns.py"
BASE_SHA="bd7caf54ae1b6ed219fa5e6dba6b5629005ae64ece1e3e4ca7b39e0394819e8a"
REPO="Rogerhu12/math-research-public"
def require(ok,why):
    if not ok:raise ValueError(why)
def sha(x):return hashlib.sha256(x).hexdigest()
def canon(x):return (json.dumps(x,separators=(",",":"),sort_keys=True)+"\n").encode()
def emit(label,obj):print(label,canon(obj).decode().rstrip(),flush=True)
def load_base(tree):
    p=tree/BASE
    require(sha(p.read_bytes())==BASE_SHA,"exact original admitted input reader")
    spec=importlib.util.spec_from_file_location("_whole_native_base",p)
    r=importlib.util.module_from_spec(spec);sys.modules[spec.name]=r;spec.loader.exec_module(r)
    return r
def expected(b,old):
    raw=b.sub("show",b.OLD+":"+b.PARENT,cwd=old,bin=True)
    require(sha(raw)==b.PARENT_SHA,"original whole 184+32 parent")
    d=json.loads(raw)["input_restoration"]
    items=d["generated_direction_inputs"]
    require(d["expected_direction_shards"]==len(items)==14 and all(v["role"]=="direction_part%03d"%j and
        v["path"].startswith(TOP+"/data/body_regular_nodal_resume_20261114/response-full-part") and
        v["reconstruct_only"] and not v["restore_only"] and v["encoding"]=="gzip-npz" for j,v in enumerate(items)),
        "original ordered immutable 14 inputs")
    return items
def produce(b,old,halt):
    spec=expected(b,old)
    root,tmp,m,roles,admitted=b.previous_inputs(old)
    require(not any(k in sys.modules for k in ("numpy","flint","scipy")),"complete source admission, no scientific numeric import")
    record=hashlib.sha256();pack=hashlib.sha256();size=0
    for i,entry in enumerate(spec):
        require(not halt.is_set(),"stop before new source part")
        p=root/entry["path"];raw=p.read_bytes()
        require(len(raw)==entry["bytes"] and sha(raw)==entry["sha256"],"whole original generated input "+str(i))
        cap=18000;count=(len(raw)+cap-1)//cap
        desc={k:entry[k] for k in ("role","path","bytes","sha256")}
        emit("R150_NATIVE_INPUT_HEADER",dict(desc,index=i,chunks=count));record.update(canon(desc));pack.update(raw);size+=len(raw)
        for j in range(count):
            print("R150_NATIVE_INPUT_CHUNK",i,j,count,base64.b64encode(raw[cap*j:cap*(j+1)]).decode("ascii"),flush=True)
    doc={"event":os.environ["GITHUB_SHA"],"run":os.environ["GITHUB_RUN_ID"],"attempt":1,"complete":True,
        "parts":len(spec),"total_bytes":size,"ordered_source_sha256":record.hexdigest(),"concatenated_parts_sha256":pack.hexdigest(),
        "original_source_sha256":BASE_SHA,"original_historical_checkout":b.OLD,"original_manifest_sha256":b.PARENT_SHA,
        "relay_source_sha256":sha(Path(__file__).read_bytes()),"original_scientific_targets_called":0,"new_scientific_targets_called":0}
    emit("R150_NATIVE_INPUT_TERMINAL",{"actual":doc,"actual_sha256":sha(canon(doc))})

def api(path):
    class Redirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,req,fp,code,msg,headers,newurl):
            v=super().redirect_request(req,fp,code,msg,headers,newurl)
            if v is not None:v.remove_header("Authorization")
            return v
    headers={"Authorization":"Bearer "+os.environ["GITHUB_TOKEN"],"User-Agent":"R150-exact-native-input-reader","X-GitHub-Api-Version":"2022-11-28"}
    return urllib.request.build_opener(Redirect).open(urllib.request.Request("https://api.github.com/repos/"+REPO+"/actions/"+path,headers=headers),timeout=180)

def receive(b,old,params):
    """Read the exact entire prior donor stream; no native producer and no numerical import."""
    entries=expected(b,old)
    with api("runs/"+str(params["run"])+"/attempts/1") as h:rr=json.load(h)
    with api("jobs/"+str(params["job"])) as h:jj=json.load(h)
    require(rr["id"]==jj["run_id"]==params["run"] and rr["run_attempt"]==1 and
        rr["head_sha"]==jj["head_sha"]==params["event"] and rr["status"]==jj["status"]=="completed"
        and rr["conclusion"]==jj["conclusion"]=="success","complete first native donor run and job")
    digest=hashlib.sha256();total=0;record=hashlib.sha256();pack=hashlib.sha256();out=[];p=None;offset=0;tmp=bytearray();doc=None
    def seal():
        nonlocal p,offset,tmp
        if p is None:return
        item=entries[len(out)]
        require(offset==p["chunks"] and len(tmp)==item["bytes"] and sha(tmp)==item["sha256"],"complete exact original compressed npz payload")
        out.append(bytes(tmp));pack.update(tmp);record.update(canon({k:item[k] for k in ("role","path","bytes","sha256")}));p=None;tmp=bytearray()
    with api("jobs/"+str(params["job"])+"/logs") as handle:
        for by in handle:
            total+=len(by);digest.update(by);line=by.decode("utf-8-sig").rstrip("\r\n")
            if " R150_NATIVE_INPUT_HEADER " in line:
                seal();p=json.loads(line.split(" R150_NATIVE_INPUT_HEADER ",1)[1]);i=len(out);offset=0
                require(i<14 and p["index"]==i and 0<p["chunks"]<512 and all(p[k]==entries[i][k]
                    for k in ("role","path","bytes","sha256")),"full original source descriptor")
            elif " R150_NATIVE_INPUT_CHUNK " in line:
                i,k,n,encoded=line.split(" R150_NATIVE_INPUT_CHUNK ",1)[1].split()
                require(p and (int(i),int(k),int(n))==(len(out),offset,p["chunks"]),"ordered individual source bytes")
                tmp.extend(base64.b64decode(encoded,validate=True));offset+=1
            elif " R150_NATIVE_INPUT_TERMINAL " in line:
                seal();require(doc is None,"one donor terminal");doc=json.loads(line.split(" R150_NATIVE_INPUT_TERMINAL ",1)[1])
    seal();require(total==params["log_bytes"] and digest.hexdigest()==params["log_sha256"] and
        len(out)==14 and doc and sha(canon(doc["actual"]))==doc["actual_sha256"]==params["actual_sha256"],"whole donor log, 14 inputs, actual SHA")
    v=doc["actual"]
    require(v["event"]==params["event"] and int(v["run"])==params["run"] and v["attempt"]==1 and v["complete"] and
        v["total_bytes"]==sum(map(len,out)) and v["concatenated_parts_sha256"]==pack.hexdigest() and
        v["ordered_source_sha256"]==record.hexdigest() and v["original_manifest_sha256"]==b.PARENT_SHA and
        v["original_source_sha256"]==BASE_SHA and v["original_historical_checkout"]==b.OLD
        and v["relay_source_sha256"]==params["source_sha256"] and v["original_scientific_targets_called"]==v["new_scientific_targets_called"]==0,
        "same whole original bytes and one input-only donor")
    return entries,out
def admitted_portable(b,old,params):
    """All of the original symbolic admission data; only substitute the 14 byte deliveries in the old input-only scope."""
    entries,native=receive(b,old,params)
    require(not any(x in sys.modules for x in ("numpy","scipy","flint")),"input-only donor before new scientific imports")
    def receive_bytes(dest):
        for item,raw in zip(entries,native):
            rel=Path(item["path"]);require(not rel.is_absolute() and ".." not in rel.parts,"original topic path")
            f=dest/rel;f.parent.mkdir(parents=True,exist_ok=True)
            if not f.exists():f.write_bytes(raw)
            restored=f.read_bytes();require(len(restored)==item["bytes"] and sha(restored)==item["sha256"],"materialized exact previous input")
    node=ast.parse(inspect.getsource(b.previous_inputs))
    fn,=node.body
    require(isinstance(fn,ast.FunctionDef) and fn.name=="previous_inputs","exact old input-only path")
    tails=[a for a in ast.walk(fn) if isinstance(a,ast.Constant) and isinstance(a.value,str)
        and "\nreconstruct_direction()\nreturn inputs_root" in a.value]
    require(len(tails)==1,"one prior input-only reconstruction call")
    tail=tails[0].value
    require(tail.strip().splitlines()==["materialize_current(entry_head)","restore_history()","restore_rows()","reconstruct_direction()",
        "return inputs_root, rows_index, temporary, checked_bytes, atomic"],"all original input materialization and admission roles")
    tails[0].value=tail.replace("\nreconstruct_direction()\n","\nreceive_native_input(inputs_root)\n")
    assignments=[n for n in fn.body if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id=="scope"]
    require(len(assignments)==1 and ast.unparse(assignments[0].value)=="dict(worker.__dict__)","frozen nested worker scope")
    fn.body.insert(fn.body.index(assignments[0])+1,ast.parse('scope["receive_native_input"]=receive_native_input').body[0])
    sc=dict(b.__dict__);sc["receive_native_input"]=receive_bytes
    exec(compile(ast.fix_missing_locations(node),str(Path(__file__))+"#original-whole-received-inputs","exec"),sc)
    return sc["previous_inputs"](old)

def main():
    ap=argparse.ArgumentParser();ap.add_argument("--repo",type=Path,required=True);ap.add_argument("--original",type=Path,required=True)
    args=ap.parse_args();tree=args.repo.resolve();old=args.original.resolve();b=load_base(tree)
    require(os.environ.get("GITHUB_ACTIONS")=="true" and os.environ.get("GITHUB_REPOSITORY")==REPO and
        os.environ.get("GITHUB_RUN_ATTEMPT")=="1" and platform.python_version()=="3.12.14" and
        os.environ.get("OPENBLAS_CORETYPE")=="Haswell" and all(os.environ.get(k)=="1" for k in
            ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS")),"first public input donor on original runtime")
    event=os.environ["GITHUB_SHA"];checks=dict(b.RULES)
    for name in (OWN,BASE,WF,NOTE):checks[name]=b.sub("rev-parse",event+":"+name,cwd=tree).strip()
    def check():
        before=b.sub("rev-parse","HEAD",cwd=tree).strip();b.sub("pull","--rebase","origin","main",cwd=tree)
        after=b.sub("rev-parse","HEAD",cwd=tree).strip()
        actual={n:b.sub("rev-parse",after+":"+n,cwd=tree).strip() for n in checks}
        emit("R150_NATIVE_RULES",{"before":before,"after":after,"whole_blobs":actual})
        require(actual==checks and Path(__file__).read_bytes()==b.sub("show",event+":"+OWN,cwd=tree,bin=True),"same governing sources")
    check();halt=threading.Event();stop=threading.Event()
    def interrupt(*x):raise InterruptedError("preserve complete input log prefix")
    def watch():
        while not stop.wait(1800):
            try:check()
            except BaseException:
                halt.set();traceback.print_exc();os.kill(os.getpid(),signal.SIGUSR1);return
    signal.signal(signal.SIGUSR1,interrupt);signal.signal(signal.SIGTERM,interrupt)
    threading.Thread(target=watch,daemon=True).start()
    try:
        cpu=Path("/proc/cpuinfo").read_text().split("\n\n",1)[0].splitlines()
        flags=next((l.split(":",1)[1].split() for l in cpu if l.startswith("flags")),[])
        require({"avx512f","avx512dq","avx512bw","avx512vl"}.issubset(flags),"genuine AVX512 donor required; zero physical science")
        produce(b,old,halt);check()
    finally:stop.set()
if __name__=="__main__":main()
