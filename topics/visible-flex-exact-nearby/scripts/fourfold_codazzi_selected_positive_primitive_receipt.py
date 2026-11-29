"""Read-only full receipt of the first selected positive primitive job."""
from fractions import Fraction as F
from pathlib import Path
from urllib.request import Request, urlopen
import base64, gzip, hashlib, json, math, os, re, signal, subprocess, threading, traceback

REPO="Rogerhu12/math-research-public"
RUN=46278338016
JOB=141394585515
EVENT="ed4634b41fde5d2ebbf8c514dd2f40276cd287dd"
TOP="topics/visible-flex-exact-nearby"
S=TOP+"/scripts/"
MATH=S+"fourfold_codazzi_selected_positive_primitive_math.py"
OWNER=S+"fourfold_codazzi_selected_positive_primitive_owner.py"
SCI={MATH:("31edd8f73e3c155583bdaa6db585f65ae9572de8","468dc79dc22fda4531c52840a2c4ba4cce306d98fc9343bff281841394b391e1"),
     OWNER:("58f5be1c18b3a9f801c6b526ade3b4a8332e6994","e6cb45c02af1639d6933366ca5f94b1d96e11a1af15b26792c0cc2485a7d5e00")}
OWN=S+"fourfold_codazzi_selected_positive_primitive_receipt.py"
WF=".github/workflows/visible-exact-r150-positive-primitive-receipt.yml"
NOTE=TOP+"/notes/2026-11-29-R150-first-positive-primitive-log-receipt.md"
DONOR_WF=".github/workflows/visible-exact-r150-positive-primitive.yml"
DONOR_NOTE=TOP+"/notes/2026-11-29-R150-first-true-positive-pinned-primitives.md"
RULES={"README.md":"99c5ad8d06e939e6cfbbab1afdeffa5463f15f18",TOP+"/README.md":"7e2b93d66ee7dc61b0962cd6f2545dceb01daf12"}
N=4656
D=1<<112
ACTUAL=F(4684129926501,50000000000000000000000)
SCALE=F(1,10**10)
Y=ACTUAL/SCALE
LINE=re.compile(rb"^(?:\xef\xbb\xbf)?(?:[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:.]+Z[ ]+)?(R150_PRIMITIVE_[A-Z_]+) (.*)$")

def need(ok,why):
    if not ok:raise ValueError(why)
def canonical(x):return (json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
def sha(x):return hashlib.sha256(x).hexdigest()
def git(*args):return subprocess.run(["git",*args],capture_output=True,check=True).stdout
def obj(ref,p):return git("rev-parse",ref+":"+p).decode().strip()
def output(k,v):print(k,canonical(v).decode().rstrip(),flush=True)
def api(path):
    rq=Request("https://api.github.com/repos/"+REPO+path,headers={"Accept":"application/vnd.github+json","User-Agent":"R150-original-positive-moment-receipt","X-GitHub-Api-Version":"2022-11-28"})
    # Authentication stays on the first API request. urllib's redirects copy
    # only regular headers, excluding the unredirected bearer header.
    rq.add_unredirected_header("Authorization","Bearer "+os.environ["GITHUB_TOKEN"])
    return urlopen(rq,timeout=180)
def get(path):
    with api(path) as res:return json.load(res)
def payload(p):
    z=base64.b64decode(p["base64"],validate=True)
    need(sha(z)==p["gzip_sha256"],"complete compressed packet")
    raw=gzip.decompress(z);need(len(raw)==p["bytes"] and sha(raw)==p["sha256"],"complete uncompressed packet")
    data=json.loads(raw);need(canonical(data)==raw,"original canonical JSON bytes")
    return data,raw
def chain(h,raw):return hashlib.sha256(h+hashlib.sha256(raw).digest()).digest()
def zero():return [[0]*577 for _ in range(4)]
def four(C,E):
    need(isinstance(C,list) and isinstance(E,list) and len(C)==len(E)==4,"all four powers")
    for a,b in zip(C,E):
        need(len(a)==len(b)==577 and all(type(x) is int for x in a)
             and all(type(x) is int and x>=0 for x in b),"all 577 signed coordinates and directed radii")
def add(t,v):
    for a,b in zip(t,v):
        for j,x in enumerate(b):a[j]+=x
def positive_list(v,n):return isinstance(v,list) and len(v)==n and all(type(x) is int and x>=0 for x in v)
def first_witness(C,E,ix,lo,hi):
    # Integral = sum_{k=0}^3 y^k(C_k + [-E_k,E_k])/2^112, same |y|<=Y.
    # Use exact integer arithmetic with the common power denominator.
    p,q=Y.numerator,Y.denominator
    q3=q**3;weights=(q3,p*q*q,p*p*q,p**3)
    for j in range(577):
        n=C[0][j]*q3
        rad=E[0][j]*q3+sum(weights[k]*(abs(C[k][j])+E[k][j]) for k in (1,2,3))
        if abs(n)>rad:
            return {"ordinal":ix,"interval":[str(lo),str(hi)],"coordinate_0_to_576":j,
                    "coefficient":"odd positive imaginary" if j<288 else "even mean" if j==288 else "even positive real",
                    "harmonic":j+1 if j<288 else j-288,"moment_centres":[x[j] for x in C],
                    "moment_radii":[x[j] for x in E],"common_y_abs_upper":str(Y),
                    "signed_integral_lower":str(F(n-rad,D*q3)),"signed_integral_upper":str(F(n+rad,D*q3))}
    return None
def budget():
    return {"sup_A0":0,"sup_dphi_A0":0,"sup_A1":0,"sup_A3":0,"remaining_sup_A0":0,"upper_sq":F(0),"lower_sq":F(0)}
def tally(b,state,up,low,h):
    for k,x in zip(("sup_A0","sup_dphi_A0","sup_A1","sup_A3","remaining_sup_A0"),
                   (state[0],state[1],state[0]+state[1],state[2],up)):
        b[k]=max(b[k],x)
    b["upper_sq"]+=h*up**2;b["lower_sq"]+=h*low**2
def finish(b):
    x=b.pop("upper_sq");lo=b.pop("lower_sq");v=math.isqrt(x.numerator//x.denominator)
    b["remaining_L2_upper"]=v+(v*v*x.denominator<x.numerator)
    b["remaining_raw_L2_lower"]=math.isqrt(lo.numerator//lo.denominator)
    b["state_in_TNB_A1_A3_R_zero"]=10**9*b["sup_A1"]<=2*D and 10**7*b["sup_A3"]<=D
    return b

def receive(halt):
    run=get("/actions/runs/"+str(RUN))
    job=get("/actions/jobs/"+str(JOB))
    need((run["id"],run["run_attempt"],run["head_sha"],run["conclusion"],run["event"])==(RUN,1,EVENT,"success","push")
         and run["repository"]["full_name"]==REPO and run["path"]==DONOR_WF,"pinned successful original workflow")
    need((job["id"],job["run_id"],job["head_sha"],job["name"],job["conclusion"])==(JOB,RUN,EVENT,"pinned-positive","success") and job.get("run_attempt",1)==1,"same successful original job")
    rules={**RULES,**{k:obj(EVENT,k) for k in (*SCI,DONOR_WF,DONOR_NOTE)}}
    for p,(oid,h) in SCI.items():need(rules[p]==oid and sha(git("show",EVENT+":"+p))==h,"original whole source identities")
    stream=hashlib.sha256();size=lines=0;mcount=ccount=0;scount=0;rulecount=0
    input_id=actual=terminal_sha=wit=None;mc=cc=bytes(32);last=None
    spans=[];counts=[0,0,0];totals=[(zero(),zero()) for _ in range(2)];bud=[budget(),budget()]
    with api("/actions/jobs/"+str(JOB)+"/logs") as res:
        for line in res:
            stream.update(line);size+=len(line);lines+=1
            need(not halt.is_set(),"governing sources")
            m=LINE.match(line.rstrip(b"\r\n"))
            if m is None:continue
            label=m.group(1).decode()[len("R150_PRIMITIVE_"):];row=json.loads(m.group(2))
            if label=="RULES":
                need(row["whole_blobs"]==rules,"donor checked both original rules and all scientific source blobs")
                rulecount+=1
            elif label=="INPUT":
                need(input_id is None and mcount==ccount==0 and rulecount>=1
                     and row["positive_cells"]==N and row["full_plan"]==7728
                     and row["historical_checkout"]=="35c012f749d84448a64ddfa8ac15a34e3fa7cd20"
                     and row["original_materializer_event"]=="4f0e06dd777e62e3e0f6b8945562553cd0aa4c48"
                     and row["reader_sha256"]=="bd7caf54ae1b6ed219fa5e6dba6b5629005ae64ece1e3e4ca7b39e0394819e8a"
                     and row["original_manifest_sha256"]=="1f6734a0decbaa7eabe8236723a0b3929908176811854cabba5b189b0e73f04c"
                     and (row["math_sha256"],row["owner_sha256"])==(SCI[MATH][1],SCI[OWNER][1])
                     and F(row["actual_delta_bound"])==ACTUAL and F(row["moment_delta_scale"])==SCALE,"complete actual source input")
                input_id=sha(canonical(row))
            elif label=="MOMENT":
                need(input_id is not None and mcount<N and not scount and not ccount and row["ordinal"]==mcount,"ordered genuine moment")
                data,raw=payload(row["record"]);need(len(data)==11,"complete moment fields")
                ix,j,k,l,r,seg,C,E,b,g,cap=data;lo,hi=F(l),F(r)
                need(ix==mcount and type(j) is int and 0<=j<7721 and type(k) is int and 0<=k<6144
                     and seg in (-1,0,1) and lo<hi and (last is None or lo==last)
                     and (not spans or seg>=spans[-1][2]) and positive_list(b,3) and positive_list(g,3) and positive_list(cap,4),"full ordered original span")
                four(C,E);last=hi;spans.append((lo,hi,seg));counts[seg+1]+=1
                if seg>=0:
                    add(totals[seg][0],C);add(totals[seg][1],E)
                    if wit is None:wit=first_witness(C,E,ix,lo,hi)
                mc=chain(mc,raw);need(row["chain"]==mc.hex(),"each original moment-chain edge")
                mcount+=1
            elif label=="SIGNED_SEGMENT":
                need(mcount==N and scount<2 and ccount==0 and row["segment"]==scount,"two complete segment moments")
                data,_=payload(row["signed_four_full_moments"]);positions=[(l,r) for l,r,s in spans if s==scount]
                need(data==list(totals[scount]) and row["range"]==[str(positions[0][0]),str(positions[-1][1])],"all original signed cubic-parameter totals")
                scount+=1
            elif label=="CORRECTION":
                need(mcount==N and scount==2 and ccount<N and row["ordinal"]==ccount and actual is None,"ordered two original correction receipts")
                ix,seg,states,upper,lower=row["row"];lo,hi,s=spans[ccount]
                need(ix==ccount and s==seg and len(states)==2 and all(positive_list(x,3) for x in states)
                     and positive_list(upper,2) and positive_list(lower,2) and all(l<=u for l,u in zip(lower,upper)),
                     "both complete original state and defect budgets")
                if seg<0:need(states==[[0,0,0],[0,0,0]] and lower==[0,0],"whole uncertain root bracket pinned")
                for b,st,u,l in zip(bud,states,upper,lower):tally(b,st,u,l,hi-lo)
                cc=chain(cc,canonical(row["row"]));need(cc.hex()==row["chain"],"each original correction-chain edge")
                ccount+=1
            elif label=="TERMINAL":
                need(actual is None and mcount==ccount==N and scount==2,"unique terminal after every original receipt")
                actual=row["actual"];terminal_sha=row["actual_sha256"]
                need(actual=={"complete":True,"counts_bracket_inner_outer":counts,"moment_chain":mc.hex(),
                    "correction_chain":cc.hex(),"integer_denominator":D,"cell_bubbles":finish(bud[0]),
                    "two_whole_segment_bridges":finish(bud[1]),"root_bracket_cut_R_value":[0,0,0],
                    "original_scientific_targets_rerun":0} and sha(canonical(actual))==terminal_sha,"complete independently tallied original terminal")
            else:raise ValueError("unexpected donor scientific record "+label)
    need(actual is not None and min(counts)>0 and spans[-1][1]==F(25,8)
         and next(l for l,r,s in spans if s==1)==F(9,10),"whole completed selection and true endpoints")
    return {"donor_run":RUN,"attempt":1,"job":JOB,"event":EVENT,"science_sha256":SCI[MATH][1],"owner_sha256":SCI[OWNER][1],
            "all_original_job_log_bytes":size,"all_original_job_log_lines":lines,"all_original_job_log_sha256":stream.hexdigest(),
            "complete_input_sha256":input_id,"all_4656_packet_hashes_and_chains_pass":True,"all_4656_correction_rows_and_chains_pass":True,
            "both_signed_segment_totals_pass":True,"original_governing_checks":rulecount,"actual":actual,
            "terminal_actual_sha256":terminal_sha,"first_strictly_positive_side_signed_nonzero_source_moment_or_null":wit,
            "scientific_producer_calls":0}

def main():
    need(os.environ.get("GITHUB_ACTIONS")=="true" and os.environ.get("GITHUB_REPOSITORY")==REPO and os.environ.get("GITHUB_RUN_ATTEMPT")=="1","first read-only receipt")
    ref=os.environ["GITHUB_SHA"];checks={**RULES,**{p:obj(ref,p) for p in (OWN,WF,NOTE)}};stop=threading.Event();halt=threading.Event()
    def check():
        before=git("rev-parse","HEAD").decode().strip();git("pull","--rebase","origin","main")
        after=git("rev-parse","HEAD").decode().strip();now={p:obj(after,p) for p in checks}
        output("R150_MOMENT_RECEIPT_RULES",{"before":before,"after":after,"whole_blobs":now})
        need(now==checks and all(Path(p).read_bytes()==git("show",ref+":"+p) for p in checks),"all governing instructions and frozen receiver")
    def watch():
        while not stop.wait(1800):
            try:check()
            except BaseException:
                halt.set();traceback.print_exc();os.kill(os.getpid(),signal.SIGUSR1);return
    def interrupt(*_):raise InterruptedError("governing-input check failed")
    signal.signal(signal.SIGUSR1,interrupt);check();threading.Thread(target=watch,daemon=True).start()
    try:
        result=receive(halt)
        output("R150_POSITIVE_PRIMITIVE_SMALL_COMPLETE_RECEIPT",{"receipt_sha256":sha(canonical(result)),"receipt":result})
    finally:stop.set()
if __name__=="__main__":main()
