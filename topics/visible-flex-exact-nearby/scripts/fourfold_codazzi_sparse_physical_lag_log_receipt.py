"""Consume the original sparse joint physical-lag source stream and independently reassemble all complete scalar options."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,os,re
import fourfold_codazzi_cayley_volume_log_receipt as io

RUN=46391264819;JOB=141753993565;EVENT="4816fc9a6d4cf527ec656d84146b8d0fac0669f9"
SRC="2d46ef0561d1efc608063889a894f9629fa398026c7e7c9371ff56c1e7cf12ee"
MAN="60d9734c5dd8253d7fa5722f276129fd1a661de2b3e6719c0f7e634289a8e471"
S=1<<200;CUT=(12,24,32,40,48,64);DEN=(256,128,64,32,16)
def arb_ends(s):
    s=s.strip("[] ")
    if "+/-" in s:
        mid,rad=s.split("+/-");c=F(mid.strip() or "0");r=F(rad.strip())
        return c-r,c+r
    q=F(s);return q,q

def radical(v,k):
    n=(v.numerator*S**k+v.denominator-1)//v.denominator
    l=0;h=1
    while h**k<n:h*=2
    while h-l>1:
        m=(l+h)//2
        if m**k>=n:h=m
        else:l=m
    return F(h,S) if n else F(0)

def main():
    io.need(os.environ.get("GITHUB_REPOSITORY")==io.REPO and os.environ.get("GITHUB_RUN_ATTEMPT")=="1","first read-only receiver")
    r=io.meta("/actions/runs/"+str(RUN));j=io.meta("/actions/jobs/"+str(JOB))
    io.need(r["run_attempt"]==1 and r["head_sha"]==EVENT and r["conclusion"]=="success" and j["run_id"]==RUN and j["conclusion"]=="success","completed original job")
    pat=re.compile(rb"^(?:\xef\xbb\xbf)?[0-9T:.\-]+Z SIGNED_PHYSICAL_LAG_RECEIPT (\d+) ([a-f0-9]{64}) (.+?)\r?\n?$")
    chain=hashlib.sha256();whole=hashlib.sha256();size=0;prefix=[];terminal=None
    with io.req("/actions/jobs/"+str(JOB)+"/logs") as stream:
        for line in stream:
            size+=len(line);whole.update(line);m=pat.match(line)
            if not m:continue
            n,ss,b=m.groups();raw=b+b"\n";d=json.loads(raw)
            # The true producer sorted these original integer keys numerically while serializing.
            # JSON restores object keys as strings; reconstruct this one typed map before comparing bytes.
            io.need(set(d["danger_counts"])==set(map(str,DEN)),"original five integer threshold labels")
            d["danger_counts"]={int(k):n for k,n in d["danger_counts"].items()}
            io.need(int(n)==len(raw) and ss.decode()==io.sha(raw) and raw==io.can(d),"complete original canonical prefix")
            io.need(d["event"]==EVENT and d["run"]==str(RUN) and d["attempt"]==1 and d["source_sha256"]==SRC and d["manifest_sha256"]==MAN,"immutable complete original identities")
            io.need(terminal is None and d["completed_slabs"]==(16 if d["complete"] else len(prefix)),"all 16 successive mathematical stages and one terminal")
            if d["completed_slabs"]:
                a=d["core_danger_accumulated"]
                io.need(len(a)==6 and all(len(z)==5 for z in a) and all(arb_ends(t)[1]>=0 for z in a for t in z),"every one of 30 actual cutoff/threshold bounds")
            if d["complete"]:terminal=d;actual_sha=io.sha(raw);actual_bytes=len(raw)
            else:prefix.append(ss.decode())
            chain.update(raw)
    io.need(terminal and len(prefix)==17 and re.fullmatch("[0-9a-f]{40}",terminal["terminal_pull_head"]),"whole scientific terminal and final rule pull")
    upper=lambda s:arb_ends(s)[1]
    B=F("2.936765")*F("4.394308");w=radical(F(1,388),3)
    dJ=upper(terminal["analytic_error_operator"]);alpha=upper(terminal["finite_alpha_weak_correction"])
    stated=upper(terminal["total_error_waist"]);ownleft=F("10.611")*B*w*(dJ+alpha)
    io.need(abs(stated-ownleft)<F(1,10**40),"complete old residual and new alpha derivative charge")
    tail=upper(terminal["analytic_tail_accumulated"]);opts=[]
    for t,cut in enumerate(CUT):
        for i,d in enumerate(DEN):
            safe=B*w*F("1.013")/d
            risk=upper(terminal["core_danger_accumulated"][t][i])+tail*F("4.394308")*w*F("1.013")*F(".573")
            fee=F("10.611")*radical(safe*safe+risk*risk,2)+ownleft
            opts.append((fee,cut,d))
    best,cut,d=min(opts)
    stated=upper(terminal["finite_natural_from_full_original_input"])
    io.need(abs(stated-best)<F(1,10**40) and terminal["selected_cut"] in CUT and
         terminal["selected_threshold"] in {"1/"+str(d) for d in DEN} and
         upper(terminal["received_high_and_infinite_bound"])==F("2.633882607"),"independent complete 30 original scalar comparisons")
    old=best+F("2.633882607");new=best+F("2.347571329")
    io.need(abs(upper(terminal["whole_local_bound"])-old)<F(1,10**40) and terminal["below_5p5"]==(old<F("5.5")),"whole historical charged target")
    def updecimal(x):
        k=-((-x*10**12).__floor__());return str(k//10**12)+"."+str(k%10**12).zfill(12)
    out={"run":RUN,"job":JOB,"event":EVENT,"source_sha256":SRC,"manifest_sha256":MAN,"science_actual":terminal,"science_actual_sha256":actual_sha,
       "science_actual_bytes":actual_bytes,"whole_log_sha256":whole.hexdigest(),"whole_log_bytes":size,"all_18_prefixes_chain":chain.hexdigest(),
       "reader_sha256":io.sha(Path(__file__).read_bytes()),"original_reassembled_finite":updecimal(best),"original_reassembled_total":updecimal(old),
       "R206_total":updecimal(new),"R206_below_5p5":new<F("5.5"),"other_sources_and_infinite_Schur_paid":False}
    print("SPARSE_COMPLETE_SMALL_RECEIPT",io.can({"receipt":out,"receipt_sha256":io.sha(io.can(out))}).decode().rstrip())
if __name__=="__main__":main()
