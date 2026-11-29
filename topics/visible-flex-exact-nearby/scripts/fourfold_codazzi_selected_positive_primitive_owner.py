"""First all-positive signed radial moments and pinned primitive corrections."""
from fractions import Fraction as F
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
import argparse, base64, gzip, hashlib, json, math, multiprocessing, os, platform
import signal, subprocess, sys, threading, traceback
import fourfold_codazzi_selected_positive_primitive_math as M

TOP="topics/visible-flex-exact-nearby"
S=TOP+"/scripts/"
OWN=S+"fourfold_codazzi_selected_positive_primitive_owner.py"
MATH=S+"fourfold_codazzi_selected_positive_primitive_math.py"
WF=".github/workflows/visible-exact-r150-positive-primitive.yml"
NOTE=TOP+"/notes/2026-11-29-R150-first-true-positive-pinned-primitives.md"
FIVE=S+"fourfold_codazzi_finite_negative_root_five_columns.py"
READER="4f0e06dd777e62e3e0f6b8945562553cd0aa4c48"
READER_SHA="bd7caf54ae1b6ed219fa5e6dba6b5629005ae64ece1e3e4ca7b39e0394819e8a"
RULES={"README.md":"99c5ad8d06e939e6cfbbab1afdeffa5463f15f18",
       TOP+"/README.md":"7e2b93d66ee7dc61b0962cd6f2545dceb01daf12"}
CTX=None

def require(ok, why):
    if not ok:raise ValueError(why)
def canonical(x):
    return (json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
def sha(x):
    return hashlib.sha256(x).hexdigest()
def emit(label,body):
    print(label,canonical(body).decode().rstrip(),flush=True)
def git(tree,*args):
    return subprocess.run(["git",*args],cwd=tree,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True).stdout
def oid(tree,ref):
    return git(tree,"rev-parse",ref).decode().strip()
def packet(raw):
    z=gzip.compress(raw,compresslevel=3,mtime=0)
    return {"bytes":len(raw),"sha256":sha(raw),"gzip_sha256":sha(z),"base64":base64.b64encode(z).decode("ascii")}
def zero():
    return [[0]*577 for _ in range(4)]
def addto(to,src):
    for t,s in zip(to,src):
        for j,x in enumerate(s):t[j]+=x
def upper_sqrt(x):
    n=math.isqrt(x.numerator//x.denominator)
    return n if n*n*x.denominator==x.numerator else n+1

def selfcheck():
    z=M.Field(1,[[0,0,0,0]]*3,[0]*3)
    z.rows=[[-M.ONE,0,0,0],[0]*4,[M.ONE,0,0,0]]
    probe=z.primitive().derivative()
    require(probe.rows==z.rows and probe.e==z.e,"odd physical derivative/primitive")
    square=z*z
    require(square.rows[0]==[-M.ONE,0,0,0] and square.rows[2]==[2*M.ONE,0,0,0],
            "signed physical Fourier product and zero mode")
    p=M.Field(0,[[0,0,M.ONE,0]],[0])
    r=p*p
    require(r.rows==[[0]*4] and r.e==[M.ONE],"discarded radial degree four paid once")
    scalar=M.Field(0,[[M.ONE,3*M.ONE,3*M.ONE,3*M.ONE]],[M.ONE])
    zero_odd=M.Field(1,[[0]*4],[0])
    cs,es,b,g=M.cell_moments(((zero_odd,scalar),),F(2))
    require(cs[0][288]==4*M.LOG_ONE and es[0][288]==2*M.LOG_ONE and b[0]>=2*M.LOG_ONE,
            "true constant angle signed moment, varying remainder, and nonconstant bubble")

def worker(item):
    index,(row,piece,left,right)=item
    helper,base,direction,offs,rows,read=CTX
    columns,cap=M.sources(helper,base,direction,offs,rows[row],piece,left,right,read)
    C,E,b,g=M.cell_moments(columns,right-left)
    seg=-1 if right<=helper.ROOT[1] else 0 if right<=F(9,10) else 1
    require(seg==-1 or left>=helper.ROOT[1],"actual bracket seam")
    require(seg!=1 or left>=F(9,10),"original physical selected cut seam")
    # The four independently signed moments have ONE common y=delta_*/DELTA.
    rec=[index,row,piece,str(left),str(right),seg,C,E,b,g,cap]
    raw=canonical(rec)
    return index,raw

def endpoint(C,E,TC,TE,x):
    # (1-x)P-x(T-P) uses each same uncertain integral exactly once in its error.
    n,d=x.numerator,x.denominator
    cc=[];ee=[]
    for old,err,total,te in zip(C,E,TC,TE):
        signed=[];rad=[]
        for a,u,t,v in zip(old,err,total,te):
            q=d*a-n*t;m=M.nearest(q,d)
            signed.append(m)
            rad.append(M.roundup((d-n)*u+n*(v-u)+abs(q-d*m),d))
        cc.append(signed);ee.append(rad)
    return M.norms(cc,ee)

def mean_lower(C,E,h):
    # Plancherel gives raw L2 >= each physical complex Fourier coefficient.
    value=max(0,max(abs(C[0][j])-E[0][j]-sum(abs(c[j])+e[j] for c,e in zip(C[1:],E[1:]))
                    for j in range(577)))
    return (value*h.denominator)//h.numerator

def fresh_budget():
    return {"sup_A0":0,"sup_dphi_A0":0,"sup_A1":0,"sup_A3":0,
            "remaining_sup_A0":0,"remaining_L2sq_in_integer_units":F(0),"lower_integrated_square":F(0)}
def update(budget,state,remaining,lower,length):
    for name,v in zip(("sup_A0","sup_dphi_A0","sup_A1","sup_A3","remaining_sup_A0"),
                      (state[0],state[1],state[0]+state[1],state[2],remaining)):
        budget[name]=max(budget[name],v)
    budget["remaining_L2sq_in_integer_units"]+=length*remaining**2
    budget["lower_integrated_square"]+=length*lower**2
def finish(b):
    x=b.pop("remaining_L2sq_in_integer_units")
    b["remaining_L2_upper"]=upper_sqrt(x)
    y=b.pop("lower_integrated_square");b["remaining_raw_L2_lower"]=math.isqrt(y.numerator//y.denominator)
    b["state_in_TNB_A1_A3_R_zero"]=(10**9*b["sup_A1"]<=2*M.LOG_ONE and
                                      10**7*b["sup_A3"]<=M.LOG_ONE)
    return b

def consume(plan,temp,workers,halt,endpoints):
    ranges=((endpoints[1],F(9,10)),(F(9,10),endpoints[2]))
    totals=[(zero(),zero()) for _ in ranges]
    chain=bytes(32); seen=[0,0,0];N=len(plan)
    with ProcessPoolExecutor(max_workers=workers,mp_context=multiprocessing.get_context("fork")) as pool:
        for want,(ix,raw) in enumerate(pool.map(worker,enumerate(plan),chunksize=2)):
            require(want==ix and not halt.is_set(),"complete ordered first receipt")
            rec=json.loads(raw);seg=rec[5]
            seen[seg+1]+=1
            if seg>=0:
                addto(totals[seg][0],rec[6]);addto(totals[seg][1],rec[7])
            z=gzip.compress(raw,compresslevel=3,mtime=0)
            (temp/str(ix)).write_bytes(z)
            chain=hashlib.sha256(chain+hashlib.sha256(raw).digest()).digest()
            emit("R150_PRIMITIVE_MOMENT",{"ordinal":ix,"chain":chain.hex(),"record":packet(raw)})
    require(sum(seen)==N and min(seen)>0,"both true segments and full bracket")
    avg=[];avglo=[]
    for s,(a,b) in enumerate(ranges):
        C,E=totals[s];h=b-a
        avg.append(M.ceilq(F(M.norms(C,E)[0],1)/h));avglo.append(mean_lower(C,E,h))
        emit("R150_PRIMITIVE_SIGNED_SEGMENT",{"segment":s,"range":[str(a),str(b)],
             "signed_four_full_moments":packet(canonical([C,E]))})
    prefixes=[(zero(),zero()) for _ in ranges]
    current=[[0]*3 for _ in ranges]
    candidates=[fresh_budget(),fresh_budget()];chain2=bytes(32);again=bytes(32)
    for i,(_,_,lo,hi) in enumerate(plan):
        require(not halt.is_set(),"governing check")
        raw=gzip.decompress((temp/str(i)).read_bytes())
        again=hashlib.sha256(again+hashlib.sha256(raw).digest()).digest()
        ix,j,k,l,r,seg,C,E,bub,g,cap=json.loads(raw);h=hi-lo
        require(ix==i and [j,k,l,r]==[plan[i][0],plan[i][1],str(lo),str(hi)],"same signed receipt")
        if seg<0:
            states=[[0]*3,[0]*3];remaining=[g[0],g[0]];lower=[0,0]
        else:
            a,b=ranges[seg];P,PE=prefixes[seg];T,TE=totals[seg]
            old=current[seg]
            addto(P,C);addto(PE,E)
            new=endpoint(P,PE,T,TE,(hi-a)/(b-a));current[seg]=new
            if hi==b:
                require(P==T and PE==TE and new==[0,0,0],"actual pinned segment endpoint")
            states=[bub,[v+max(x,y) for v,x,y in zip(bub,old,new)]]
            means=[M.ceilq(F(M.norms(C,E)[0],1)/h),avg[seg]]
            fees=[M.recv(state,cap) for state in states]
            remaining=[v+f for v,f in zip(means,fees)]
            lower=[max(0,v-f) for v,f in zip((mean_lower(C,E,h),avglo[seg]),fees)]
        for budget,state,rem,low in zip(candidates,states,remaining,lower):
            update(budget,state,rem,low,h)
        record=canonical([i,seg,states,remaining,lower])
        chain2=hashlib.sha256(chain2+hashlib.sha256(record).digest()).digest()
        emit("R150_PRIMITIVE_CORRECTION",{"ordinal":i,"chain":chain2.hex(),"row":json.loads(record)})
    require(chain==again and all(current[s]==[0,0,0] for s in (0,1)),"same complete science stream")
    return {"complete":True,"counts_bracket_inner_outer":seen,"moment_chain":chain.hex(),
            "correction_chain":chain2.hex(),"integer_denominator":M.LOG_ONE,
            "cell_bubbles":finish(candidates[0]),"two_whole_segment_bridges":finish(candidates[1]),
            "root_bracket_cut_R_value":[0,0,0],"original_scientific_targets_rerun":0}

def main():
    p=argparse.ArgumentParser();p.add_argument("--repo",type=Path,required=True);p.add_argument("--original",type=Path,required=True)
    args=p.parse_args();tree=args.repo.resolve();old=args.original.resolve()
    require(os.environ.get("GITHUB_ACTIONS")=="true" and os.environ.get("GITHUB_REPOSITORY")=="Rogerhu12/math-research-public"
            and os.environ.get("GITHUB_RUN_ATTEMPT")=="1","first registered science execution")
    require(platform.python_version()=="3.12.14" and version("numpy")=="2.3.5" and version("python-flint")=="0.9.0"
            and os.environ.get("OPENBLAS_CORETYPE")=="Haswell"
            and all(os.environ.get(k)=="1" for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS")),
            "fixed original reader runtime")
    event=os.environ["GITHUB_SHA"];checks=dict(RULES)
    for path in (OWN,MATH,WF,NOTE):checks[path]=oid(tree,event+":"+path)
    halt=threading.Event();stop=threading.Event()
    def check():
        before=oid(tree,"HEAD");git(tree,"pull","--rebase","origin","main");after=oid(tree,"HEAD")
        actual={k:oid(tree,after+":"+k) for k in checks}
        emit("R150_PRIMITIVE_RULES",{"before":before,"after":after,"whole_blobs":actual})
        require(actual==checks and all((tree/k).read_bytes()==git(tree,"show",event+":"+k) for k in checks),
                "both complete governing rules and every frozen new source")
    def watch():
        while not stop.wait(1800):
            try:check()
            except BaseException:
                halt.set();traceback.print_exc();os.kill(os.getpid(),signal.SIGUSR1);return
    def interrupt(*unused):
        raise InterruptedError("preserve all already logged signed receipts")
    signal.signal(signal.SIGUSR1,interrupt);signal.signal(signal.SIGTERM,interrupt)
    check();threading.Thread(target=watch,daemon=True).start()
    try:
        cpu=Path("/proc/cpuinfo").read_text().split("\n\n",1)[0].splitlines()
        flags=next((x.split(":",1)[1].split() for x in cpu if x.startswith("flags")),[])
        require({"avx512f","avx512dq","avx512bw","avx512vl"}.issubset(flags),"original input reconstruction requires SkylakeX")
        source=git(tree,"show",READER+":"+FIVE)
        require(sha(source)==READER_SHA,"exact successful immutable input-only reader")
        ns={"__name__":"_r150_primitive_five_input_only","__file__":str(tree/FIVE)}
        exec(compile(source,FIVE,"exec"),ns)
        inputs,tmp,m,roles,admitted=ns["previous_inputs"](old)
        import numpy as np
        import flint
        flint.ctx.prec=320
        c,tc,pos,pm,helper,base,direction,off,rows,read,neg,ident=ns["make_context"](np,flint,inputs,tmp,m,roles,admitted)
        require((tc.HEAD,tc.GRID,tc.DIMENSION,tc.MAX_RESIDUAL_DEGREE)==(96,1024,193,288),"unchanged actual trigonometric conventions")
        field=ns["module"](inputs/roles["wss_carrier"]["path"],"_r150_primitive_fixed_grid")
        all_cells=field.partition(helper,rows,base,direction)
        plan=[x for x in all_cells if x[2]>=helper.ROOT[0]]
        require(len(all_cells)==7728 and len(neg)==3073 and plan[0][2]==helper.ROOT[0]
                and plan[-1][3]==helper.OUTER and all(x[3]==y[2] for x,y in zip(plan,plan[1:]))
                and helper.ROOT[1] in {x[3] for x in plan} and F(9,10) in {x[3] for x in plan},"whole actual positive cover")
        selfcheck()
        global CTX
        CTX=(helper,base,direction,off,rows,read)
        dest=tmp/"new-positive-pinned-primitive";dest.mkdir(exist_ok=False)
        n=min(4,len(os.sched_getaffinity(0)))
        emit("R150_PRIMITIVE_INPUT",{"original_materializer_event":READER,"reader_sha256":READER_SHA,"historical_checkout":ns["OLD"],
             "original_manifest_sha256":ns["MAN_SHA"],"original_identity":ident,"full_plan":7728,"positive_cells":len(plan),
             "actual_delta_bound":str(helper.DELTA),"moment_delta_scale":str(M.DELTA),"workers":n,"math_sha256":sha((tree/MATH).read_bytes()),"owner_sha256":sha((tree/OWN).read_bytes())})
        answer=consume(plan,dest,n,halt,(*helper.ROOT,helper.OUTER))
        emit("R150_PRIMITIVE_TERMINAL",{"actual_sha256":sha(canonical(answer)),"actual":answer})
    finally:
        stop.set()
if __name__=="__main__":
    main()
