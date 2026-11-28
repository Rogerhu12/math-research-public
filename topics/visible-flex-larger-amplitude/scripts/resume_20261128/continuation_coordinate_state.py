"""Keep full optimizer and field state on the current scientific runner."""
import hashlib
import json
import os
import time
from pathlib import Path

import numpy as np

def canonical(obj):
    return json.dumps(obj,sort_keys=True,ensure_ascii=True,separators=(",",":"),allow_nan=False).encode("ascii")

def sha(data):return hashlib.sha256(data).hexdigest()

def filehash(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for data in iter(lambda:f.read(1048576),b""):h.update(data)
    return h.hexdigest()

def write(path,data):
    tmp=path.with_name(path.name+".pending")
    with open(tmp,"wb") as f:
        f.write(data);f.flush();os.fsync(f.fileno())
    os.replace(tmp,path)

def encode(x,arrays):
    if isinstance(x,np.ndarray):
        if x.dtype.hasobject or x.dtype.fields:raise TypeError("Unexpected numerical dtype")
        k="array_%06d"%len(arrays);arrays[k]=x
        return ["array",k,x.dtype.str,list(x.shape),sha(x.tobytes(order="C"))]
    if isinstance(x,np.generic):return encode(x.item(),arrays)
    if isinstance(x,bytes):return ["bytes",encode(np.frombuffer(x,dtype=np.uint8),arrays)]
    if isinstance(x,dict):return ["dict",[[encode(k,arrays),encode(v,arrays)] for k,v in x.items()]]
    if isinstance(x,(list,tuple)):return ["tuple" if isinstance(x,tuple) else "list",[encode(v,arrays) for v in x]]
    if isinstance(x,float):return ["float",x.hex()]
    if x is None or isinstance(x,(str,int,bool)):return ["scalar",x]
    raise TypeError(type(x).__name__)

def decode(tree,archive):
    kind=tree[0]
    if kind=="array":
        _,name,dtype,shape,expected=tree
        a=archive[name]
        if a.dtype.str!=dtype or list(a.shape)!=shape or sha(a.tobytes(order="C"))!=expected:
            raise ValueError("Full numerical array identity mismatch")
        return a
    if kind=="bytes":return decode(tree[1],archive).tobytes()
    if kind=="dict":return {decode(k,archive):decode(v,archive) for k,v in tree[1]}
    if kind=="tuple":return tuple(decode(v,archive) for v in tree[1])
    if kind=="list":return [decode(v,archive) for v in tree[1]]
    if kind=="float":return float.fromhex(tree[1])
    if kind=="scalar":return tree[1]
    raise ValueError("Unknown state record")

class Journal:
    def __init__(self,out,identity):
        self.out=Path(out)
        self.run=os.environ["GITHUB_RUN_ID"];self.attempt=os.environ["GITHUB_RUN_ATTEMPT"]
        self.identity=dict(frozen=identity,run=self.run,attempt=self.attempt,source_commit=os.environ["GITHUB_SHA"])
        self.dir=self.out.parent/"same-attempt-state";self.dir.mkdir(exist_ok=True)
        self.pointer=self.dir/"current.json"
        self.state={};self.last=0.;self.seq=0;self.receipt=None
        if self.pointer.exists():
            info=json.loads(self.pointer.read_bytes())
            if info["identity"]!=self.identity:raise ValueError("Same-attempt source identity mismatch")
            loc=self.dir/("generation-%d.npz"%int(info["sequence"]))
            if loc.stat().st_size!=info["bytes"] or filehash(loc)!=info["sha256"]:raise ValueError("Whole checkpoint identity mismatch")
            with np.load(loc,allow_pickle=False) as data:
                root=json.loads(data["manifest"].tobytes())
                if root["identity"]!=self.identity or root["sequence"]!=info["sequence"]:raise ValueError("Manifest mismatch")
                self.state=decode(root["state"],data)
            self.receipt=info;self.seq=info["sequence"]
            for name,value in self.state.get("public_documents",{}).items():
                path=(self.out/name).resolve()
                if not path.is_relative_to(self.out.resolve()):raise ValueError("Unsafe report name")
                path.parent.mkdir(exist_ok=True,parents=True);write(path,value)
    def remember(self,key,fn):
        if key not in self.state:self.state[key]=fn()
        return self.state[key]
    def document(self,path):
        path=Path(path)
        self.state.setdefault("public_documents",{})[str(path.relative_to(self.out))]=path.read_bytes()
    def persist(self,where,force=False):
        if not force and self.last and time.monotonic()-self.last<240:return
        self.seq+=1;arrays={}
        root=dict(identity=self.identity,sequence=self.seq,state=encode(self.state,arrays))
        arrays["manifest"]=np.frombuffer(canonical(root),dtype=np.uint8)
        final=self.dir/("generation-%d.npz"%self.seq);tmp=self.dir/"next.npz"
        with open(tmp,"wb") as f:
            np.savez(f,**arrays);f.flush();os.fsync(f.fileno())
        os.replace(tmp,final)
        self.receipt=dict(sequence=self.seq,identity=self.identity,where=where,bytes=final.stat().st_size,
                          sha256=filehash(final),retention="current runner and attempt only")
        write(self.pointer,canonical(self.receipt))
        write(self.out/"checkpoint-latest.json",canonical(self.receipt))
        for old in self.dir.glob("generation-*.npz"):
            if old!=final:old.unlink()
        self.last=time.monotonic()

def solve_lbfgs(journal,key,fun,x0,options,extra_state):
    """Reverse communication for the two unbounded analytic-gradient SciPy 1.17.0 calls."""
    from scipy.optimize import OptimizeResult,_lbfgsb
    n=x0.size;m=options["maxcor"];maxiter=options["maxiter"];maxls=options["maxls"]
    i32=lambda size:np.zeros(size,dtype=np.int32)
    native=key+"/lbfgsb"
    if native not in journal.state:
        journal.state[native]=dict(x=np.array(x0,dtype=np.float64),f=np.array(0.,dtype=np.float64),
            g=np.zeros(n),wa=np.zeros(2*m*n+5*n+11*m*m+8*m),iwa=i32(3*n),task=i32(2),
            ln_task=i32(2),lsave=i32(4),isave=i32(44),dsave=np.zeros(29),nit=0,nfev=0,
            next="setulb",options=dict(options))
    z=journal.state[native]
    if z["options"]!=options or z["x"].shape!=x0.shape:raise ValueError("Optimizer state mismatch")
    lo=np.zeros(n);hi=np.zeros(n);nbd=i32(n)
    while z["next"]!="done":
        if z["next"]=="objective":
            if "last_x" in z and np.array_equal(z["x"],z["last_x"]):
                z["f"]=z["last_f"].copy();z["g"]=z["last_g"].copy()
            else:
                f,g=fun(z["x"])
                z["f"]=np.array(f,dtype=np.float64);z["g"]=np.asarray(g,dtype=np.float64)
                z["last_x"]=z["x"].copy();z["last_f"]=z["f"].copy();z["last_g"]=z["g"].copy()
                z["nfev"]+=1
            z["next"]="setulb"
        else:
            _lbfgsb.setulb(m,z["x"],lo,hi,nbd,z["f"],z["g"],options["ftol"]/np.finfo(float).eps,
                options["gtol"],z["wa"],z["iwa"],z["task"],z["lsave"],z["isave"],z["dsave"],maxls,z["ln_task"])
            task=z["task"]
            if task[0]==3:z["next"]="objective"
            elif task[0]==1:
                z["nit"]+=1
                if z["nit"]>=maxiter:task[:]=[5,504]
                elif z["nfev"]>15000:task[:]=[5,502]
            else:z["next"]="done"
        journal.state[key+"/objective_state"]=extra_state()
        journal.persist({"solver":key,"nit":z["nit"],"nfev":z["nfev"],"next":z["next"],
                         "task":z["task"].tolist(),"line_search_task":z["ln_task"].tolist()})
    status=0 if z["task"][0]==4 else 1 if z["nfev"]>15000 or z["nit"]>=maxiter else 2
    result=OptimizeResult(x=z["x"].copy(),fun=float(z["f"]),jac=z["g"].copy(),
                          nit=z["nit"],nfev=z["nfev"],status=status)
    return result

def run_worker(main):
    """An interrupted worker can continue inside its original job from its last committed state."""
    import signal
    import subprocess
    import sys
    if os.environ.get("VISIBLE_CONTINUATION_WORKER")=="1":return main()
    args=sys.argv[1:];out=Path(args[args.index("--out")+1]);out.mkdir(parents=True,exist_ok=True)
    ptr=out.parent/"same-attempt-state"/"current.json"
    events=[];restarted=set();child=None;stopping=False
    def terminate(signum,frame):
        nonlocal stopping
        stopping=True
        if child is not None and child.poll() is None:child.send_signal(signum)
    signal.signal(signal.SIGTERM,terminate);signal.signal(signal.SIGINT,terminate)
    def report():write(out/"worker-events.json",canonical(events))
    while not stopping:
        child=subprocess.Popen([sys.executable,"-u",os.path.abspath(sys.argv[0]),*args],
                               env=dict(os.environ,VISIBLE_CONTINUATION_WORKER="1"))
        event={"pid":child.pid,"start_utc_seconds":time.time(),"resume_sha256":None}
        if ptr.exists():event["resume_sha256"]=json.loads(ptr.read_bytes())["sha256"]
        events.append(event);report()
        code=child.wait();event["returncode"]=code;event["end_utc_seconds"]=time.time();report()
        if code not in (-signal.SIGKILL,-signal.SIGBUS) or stopping or not ptr.exists():return code if code>=0 else 128-code
        ident=json.loads(ptr.read_bytes())["sha256"]
        if ident in restarted:return 128-code
        restarted.add(ident)
    return 143
