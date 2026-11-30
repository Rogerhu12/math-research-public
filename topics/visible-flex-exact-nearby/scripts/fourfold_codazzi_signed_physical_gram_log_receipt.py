"""Read the complete first signed physical Gram stream and reassemble all 18 certified charges."""
import hashlib,json,os,re
from fractions import Fraction as F
from pathlib import Path
import fourfold_codazzi_cayley_volume_log_receipt as io
from fourfold_codazzi_sparse_physical_lag_log_receipt import arb_ends,radical

RUN,JOB=46398932426,141780032707
EVENT="b8713941c337de8f376645663dc97434a16644db"
SRC="e6de75073732936ff8ddf9368f85e9bede554f959fceefdbaeccffc1a7fb7ca4"
MAN="d932835fb468fd3fe42758263067403614961460f8bf4dea747d0823aecbb5d6"
KEYS=[(m,d) for m in (24,32,40,48,64,96) for d in (64,32,16)]
RHO={F(1,64),F(1,16),F(1,4),F(1),F(4),F(16),F(64)}
STEP=(F(2383968743003,10**13)-F(76285779072683,320000000000000))/16


def updec(x):
    d=10**12;k=(x.numerator*d+x.denominator-1)//x.denominator
    return str(k//d)+"."+str(k%d).zfill(12)


def main():
    io.need(os.environ.get("GITHUB_REPOSITORY")==io.REPO and os.environ.get("GITHUB_RUN_ATTEMPT")=="1","first read-only receiver")
    run=io.meta("/actions/runs/"+str(RUN));job=io.meta("/actions/jobs/"+str(JOB))
    io.need(run["run_attempt"]==1 and run["head_sha"]==EVENT and run["conclusion"]=="success" and job["run_id"]==RUN and job["conclusion"]=="success","exact successful first science")
    pat=re.compile(rb"^(?:\xef\xbb\xbf)?[0-9T:.\-]+Z SIGNED_PHYSICAL_ROW_GRAM_(SLAB|ACTUAL) (.+?)\r?\n?$")
    sums={k:[F(0),F(0),F(0)] for k in KEYS};size=stages=0
    whole=hashlib.sha256();chain=io.sha(b"");terminal=None
    with io.req("/actions/jobs/"+str(JOB)+"/logs") as stream:
        for line in stream:
            size+=len(line);whole.update(line);match=pat.match(line)
            if not match:continue
            kind,content=match.groups()
            if kind==b"SLAB": n,digest,prefix,body=content.split(b" ",3)
            else:n,digest,body=content.split(b" ",2)
            raw=body+b"\n";doc=json.loads(raw)
            io.need(terminal is None and int(n)==len(raw) and digest.decode()==io.sha(raw) and io.can(doc)==raw,"entire original canonical")
            if kind==b"ACTUAL":
                terminal=doc;actual_sha=io.sha(raw);actual_bytes=len(raw);continue
            chain=io.sha(chain.encode()+raw)
            io.need(stages==doc["index"] and doc["native_count"]==37 and chain==prefix.decode() and [(x[0],x[1]) for x in doc["tests"]]==KEYS,"entire ordered Gram slab")
            for m,d,rho,a,b,c in doc["tests"]:
                vals=list(map(lambda x:F(float.fromhex(x)),(a,b,c)))
                io.need(F(rho) in RHO and min(vals)>=0 and vals[0]>=vals[1]+vals[2],"certified central Gram and disk error")
                for k,x in enumerate(vals):sums[m,d][k]+=STEP*x
            stages+=1
    t=terminal
    io.need(stages==16 and t and t["complete"] and t["slab_chain"]==chain and t["number_full_slabs"]==16 and t["event"]==EVENT and t["run"]==str(RUN) and t["source_sha256"]==SRC and t["manifest_sha256"]==MAN and len(set(t["signed_original_indices"]))==37 and t["old_scientific_targets_repeated"]==0 and t["old_full_source_norm_targets_repeated"]==0 and not t["other_sources_and_infinite_graph_paid"],"all 16 complete radial slabs, actual input columns and real source identity")
    upper=lambda s:arb_ends(s)[1];tol=F(1,10**40);wt=radical(F(1,388),3)
    B=F("2.936765")*F("4.394308");err=F(".041542169460820");strip=F(".000000003099335239487")*F("4.394308")*wt*F("1.013")*F(".573")
    opts={}
    io.need([(x[0],x[1]) for x in t["all_tested_finite"]]==KEYS,"each true original comparison")
    for m,d,y in t["all_tested_finite"]:
        u=sums[m,d][0]+strip;n=B*wt*F("1.013")/d
        f=F("10.611")*radical(u*u+n*n,2)+err
        io.need(abs(upper(y)-f)<tol,"reconstructed signed physical Gram fee")
        opts[m,d]=f
    key=(t["selected_cut"],t["selected_denominator"]);best=min(opts.values())
    io.need(abs(opts[key]-best)<tol and abs(upper(t["finite"])-best)<tol and
        all(abs(upper(t[name])-sums[key][i])<tol for i,name in enumerate(("integrated_gram_whole_bound","integrated_gram_center_bound","integrated_gram_uncertainty_bound"))),"independent all-pair minimum and decomposition")
    orig=best+F("1.151452957");new=best+F(".610102478818")
    io.need(t["original_high_and_infinite"]=="1.151452957" and abs(upper(t["whole_local_bound"])-orig)<tol and t["local_below_5p5"]==(orig<F("5.5")),"entire historical gate")
    out=dict(run=RUN,job=JOB,event=EVENT,source_sha256=SRC,manifest_sha256=MAN,reader_sha256=io.sha(Path(__file__).read_bytes()),
             whole_log_bytes=size,whole_log_sha256=whole.hexdigest(),science_actual_bytes=actual_bytes,science_actual_sha256=actual_sha,science_actual=t,
             complete_chain=chain,finite=updec(best),whole_original=updec(orig),whole_R222=updec(new),R222_below_5p5=new<F("5.5"),
             other_sources_or_infinite_schur_paid=False)
    print("SIGNED_PHYSICAL_GRAM_SMALL",io.can({"receipt":out,"receipt_sha256":io.sha(io.can(out))}).decode().rstrip())


if __name__=="__main__":main()
