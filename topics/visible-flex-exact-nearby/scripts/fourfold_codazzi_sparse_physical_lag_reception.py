"""First joint physical-lag receiver for actual original inputs with large model divisors."""
import argparse, json, os, platform, sys, tempfile, threading
from fractions import Fraction as F
from importlib.metadata import version
from pathlib import Path

import fourfold_codazzi_r177_unit_disk_natural_reception as base

TOP=base.TOP
OLD=TOP+"/notes/2026-11-30-unit-disk-natural-reception-inputs.json"
PARENT="cf0092f1c7d413a9ecc623979d2d0231761acf15"
OLD_SHA="84bb749ed2efa5a4bf585f0d87af0f107170b634ab4caee8cda8d2555d7bd762"
BASE_SHA="35e1d323ffe17faf1131a5ec8da08fc53e34ef4ad1094c8cc22f92945bc8da9e"
CUTOFFS=(12,24,32,40,48,64)
GAINS=("4.451603","4.083652","4.039211","4.030121","4.028426","4.028063")
DENOMS=(256,128,64,32,16)
def upper(z):
    return z.upper().str(88)

def carrier(data,private):
    import flint
    from flint import arb
    bfp=data["BFP_context"]; old=bfp["original_OT"];ot=bfp["UACT"]["admitted"]["owner"]
    api=ot.directed_api(flint)
    api.midpoint_real=lambda z:z.mid()
    api.midpoint_complex=lambda z:api.acb(z.real.mid(),z.imag.mid())
    def report(label,fields):print("SPARSE_CARRIER",label,json.dumps(fields,sort_keys=True),flush=True)
    grid0,_=data["carriers"].restore_IR_grid_only(api,old,ot,private,report)
    grid=data["pure"].complete_new_grid(api,grid0,old["states"][1],old["prior"]["K_sines"],old["prior"]["K_cosines"])
    raw=base.encode({"kind":"DCP_complete_8192_inverse_density_grid_v1","original4096_sha256":old["IR"]["actual"]["private_grid_receipt"]["sha256"],
            "all_balls":[x.str(110) for x in grid]})
    base.require(len(raw)==879740 and base.sha(raw)=="f42e79d60ed2cdf6d76587d7da10fd64c1eb85dec7c2d59ac27dcc3652b06225","whole original 8192 grid")
    model,_,m=data["carriers"].restore_original_model(api,old,ot,bfp["UACT"]["admitted"]["actual"],private)
    base.require(m["sha256"]=="037354a0b051a4a251e0d4be858e49e897c1b924d2e92b8c7e67c4fad05f4ae1","whole original OT2240")
    g={k:min((abs(model[k-1])/(4*k)).upper(),arb(".573")) for k in range(97,2241)}
    return [arb(x) for x in json.loads(raw)["all_balls"]],g

def direct(grid,g,clock):
    from flint import arb,acb
    # The two signed diagonal entries of the composition kernel are conjugates.
    # Only |K_jk| is used after the exact Fourier pairing.
    selected=[k for k in g if not g[k]<=arb(1)/max(DENOMS)]
    N=8192
    J=list(range(97,1024));ej=[(arb(j)/64).exp() for j in J]
    rows={d:[arb(0) for j in J] for d in DENOMS}
    counts={d:0 for d in DENOMS}
    for index,k in enumerate(selected):
        y=[acb(0,4*k*x).exp() for x in grid]
        tr=acb.dft(y)
        alias=2*((-arb(N)+arb("1.026")*k)/64).exp()/(1-(-arb(N)/64).exp())
        fees=[((abs(tr[j]/N)+alias*e).upper()*g[k]).upper()**2 for j,e in zip(J,ej)]
        for d in DENOMS:
            if g[k]<=arb(1)/d:continue
            counts[d]+=1
            rows[d]=[(a+b).upper() for a,b in zip(rows[d],fees)]
        if (index+1)%8==0:clock()
    return rows,counts,selected

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("repo",type=Path);ap.add_argument("manifest",type=Path);ap.add_argument("manifest_sha")
    a=ap.parse_args();repo=a.repo.resolve()
    raw=a.manifest.read_bytes();cfg=json.loads(raw)
    base.require(base.sha(raw)==a.manifest_sha and base.sha(Path(__file__).read_bytes())==cfg["source_sha256"] and
        base.sha(Path(base.__file__).read_bytes())==BASE_SHA,"entire new configuration and frozen admission/transport")
    base.require(os.environ.get("GITHUB_REPOSITORY")=="Rogerhu12/math-research-public"
        and os.environ.get("GITHUB_RUN_ATTEMPT")=="1" and os.environ.get("GITHUB_ACTIONS")=="true","first original public entry")
    base.require(platform.python_version()=="3.12.14" and {k:version(k) for k in ("python-flint","numpy","scipy")}==
                 {"python-flint":"0.9.0","numpy":"2.3.5","scipy":"1.17.0"},"pinned directed runtime")
    event=os.environ["GITHUB_SHA"]
    own_path=Path(__file__).resolve().relative_to(repo).as_posix()
    manifest_path=a.manifest.resolve().relative_to(repo).as_posix()
    proof_path=TOP+"/notes/2026-11-30-sparse-physical-lag-contract.md"
    workflow=".github/workflows/visible-exact-sparse-physical-lag.yml"
    tracked=[own_path,manifest_path,proof_path,workflow,base.SOURCE,
             TOP+"/results/R199-lower-physical-cutoffs-in-the-negative-scalar-receiver.md",
             TOP+"/results/R203-unrestricted-projected-physical-pre-J-receiver.md"]
    base.require(cfg["source_path"]==own_path and base.sha((repo/proof_path).read_bytes())==cfg["contract_sha256"],
                 "complete entry source, definition, and actual executed manifest")
    entry_blobs={p:base.git(repo,"rev-parse",event+":"+p).decode().strip() for p in tracked}
    def pull():
        before=base.git(repo,"rev-parse","HEAD").decode().strip()
        h=base.pull(repo)
        actual={p:base.git(repo,"rev-parse",h+":"+p).decode().strip() for p in tracked}
        base.require(actual==entry_blobs,"event-matched complete science, inputs, contract, workflow and physical receipts")
        print("SPARSE_ACTUAL_PULL_HEAD",before,h,json.dumps(actual,sort_keys=True),flush=True)
        return h
    head=pull()
    failed=[];wake=threading.Event()
    def govern():
        while not wake.wait(1500):
            try:pull()
            except BaseException as err:
                failed.append(str(err));wake.set();return
    threading.Thread(target=govern,daemon=True).start()
    def clock():
        base.require(not failed,"live repository rule check: "+" ".join(failed))
    folder=Path(tempfile.mkdtemp(prefix="signed-physical-lag-",dir=os.environ["RUNNER_TEMP"]))
    inputs=folder/"inputs";private=folder/"private";private.mkdir()
    aglw=base.read(repo,PARENT,TOP+"/notes/genuine_collar_laurent_ci/run-46146513475-1/whole-scientific-conclusion.json",{head})
    base.require(len(aglw)==1830 and base.sha(aglw)=="034c7d25da0149f16dd5270d4daf1a3a11c052976b2bc2e3427fdddf851ea260","authentic complete original GLW scalar receipt")
    ag=json.loads(aglw)
    base.require(ag["proved"] and ag["complete"] and ag["completed_subpieces"]==656 and ag["finite_inputs"]==[97,1048576]
        and ag["physical_output_zero_exactly_removed"] and ag["reference_columns"][0]=="terminal_Ai_only"
        and F(ag["full_completed_slab_integral_L1"][0])<F("2.936765"),"whole terminal Ai joint integral and original projected scalar")
    oldraw=base.read(repo,PARENT,OLD,{head});base.require(base.sha(oldraw)==OLD_SHA,"old immutable parent as admission only")
    m=json.loads(oldraw);base.stage(repo,inputs,m,head)
    own={s["role"]:s for s in m["files"]}
    cfc=base.load(inputs/own["cfc"]["path"],"_sparse_source_input")
    parent=cfc.completed_parent(inputs,m["DCP"])
    base.require(parent["actual"]["identity"]["run_id"]=="46124617641" and parent["actual"]["saved_record_count"]==18,"all18 original inputs")
    data=parent["owner"].admit_complete_inputs(parent["contents"],parent["specs"],parent["manifest"],parent["paths"])
    sys.path.insert(0,str(inputs/TOP/"scripts"))
    from flint import arb,ctx
    import numpy as np
    import fourfold_codazzi_collar_laurent_owner as O
    ctx.prec,ctx.cap=320,9
    grid,g=carrier(data,private);clock()
    rows,counts,selected=direct(grid,g,clock)
    def fup(z):
        y=np.nextafter(float(z.upper()),np.inf)
        base.require(np.isfinite(y) and y>=0,"finite nonnegative directed binary64 operand")
        return y
    def up(x):return np.nextafter(x,np.inf)
    def dotup(a,b):
        # Every nonnegative dot has at most 927 products. This guard also covers
        # gradual underflow or a BLAS flush-to-zero on the final product/sum.
        value=a@b
        base.require(np.isfinite(value).all(),"finite guarded positive product sums")
        return up(up(value*(1+2.0**-39))+2.0**-980)
    # A separate absolute allowance below also covers discarded subnormal operands within a positive dot.
    def hs(a,sv):
        # |a| and |sv| below 2^400 make discarding any subnormal operand harmless at the 2^-590 absolute guard.
        base.require(np.max(a)<2.0**400 and np.max(sv)<2.0**400,"bounded directed product operands")
        v=up(a*a)
        base.require(np.max(v)<2.0**400,"bounded squared input before the reductions")
        return up(np.sqrt(up(dotup(v,sv)+2.0**-590)))
    state=dict(event=os.environ["GITHUB_SHA"],run=os.environ["GITHUB_RUN_ID"],attempt=1,head=head,
         source_sha256=cfg["source_sha256"],manifest_sha256=a.manifest_sha,received_original_manifest_sha256=OLD_SHA,
         danger_counts=counts,danger_minimum_threshold_original_indices=selected,completed_slabs=0,
         scientific_ancestor_norms_recomputed=0,complete=False)
    def save():
        r=base.encode(state);base.require(len(r)<65000,"complete compact prefix")
        print("SIGNED_PHYSICAL_LAG_RECEIPT",len(r),base.sha(r),r.decode().rstrip(),flush=True)
    save()
    known={head,PARENT}
    c,arr,major,num,tail,outer,ids=O.receive(lambda co,p:base.read(repo,co,p,known))
    base.require(len(ids)==112 and O.DEGREE==128 and O.RAD==16,"entire GLW source")
    lo_root,hi_root=map(F,O.ROOT);step=O.exact((hi_root-O.CUT)/16)
    levels=[q for q in O.bands() if q[1]<=1023]
    J=np.arange(97,1024);lags=np.arange(-128,129)[:,None]
    outs=(np.abs(J[None,:]+lags),np.abs(-J[None,:]+lags))
    # Mode zero is already the exact projected zero scalar.
    w=np.array([0.]+[fup((arb(1+16*p*p)**(-arb(5)/6))) for p in range(1,1152)])
    ws=np.array([0.]+[fup((arb(1+16*p*p)**(-arb(1)/3))) for p in range(1,1152)])
    nwt=np.array([fup(arb(int(4*j))**(arb(7)/6)) for j in J])
    vrows=np.array([[fup(x) for x in rows[d]] for d in DENOMS]).T.copy()
    sums=[[arb(0) for d in DENOMS] for mcut in CUTOFFS];remainder=arb(0)
    for r in range(16):
        clock()
        rho=O.exact((lo_root-O.CUT)*F(r,16)).union(O.exact((hi_root-O.CUT)*F(r+1,16)))
        geom=O.T.geometry(arr,major,num,tail[O.WIDTH],outer,rho)
        aa=[np.zeros((257,927),dtype=np.float64) for sign in (1,-1)]
        errors=[[arb(0),arb(0)] for t in O.W.SPLITS]
        for lo,hi in levels:
            signed,_=O.T.rows(geom,c,lo,hi)
            er=max(x[0].error for x in signed).upper()
            for b,t in enumerate(O.W.SPLITS):
                near,far=O.W.error_weights(lo,hi,t)
                errors[b][0]=max(errors[b][0],(near*er).upper())
                errors[b][1]=(errors[b][1]+far*er**2).upper()
            for a0,fields in zip(aa,signed):
                cap=np.array([fup(abs(fields[0].coeff(h))) for h in range(-128,129)])
                a0[:,lo-97:hi-96]=cap[:,None]
        z=(-4*O.exact(O.WIDTH)).exp()
        strip=min((n*(1+z)/(1-z)+f.sqrt()).upper() for n,f in errors)
        remainder=(remainder+step*strip).upper()
        aa=[up(up(a0*nwt)+2.0**-950) for a0 in aa]
        for t,(mcut,gain) in enumerate(zip(CUTOFFS,GAINS)):
            def part(weights,high):
                sides=[np.where(p>=mcut if high else (p<mcut)&(p!=0),up(up(a0*weights[p])+2.0**-940),0.) for a0,p in zip(aa,outs)]
                a0=np.maximum(*sides)
                return hs(a0,vrows)
            low=part(ws,False);high=part(w,True)
            for i in range(len(DENOMS)):
                # Exact conversion of the directed binary64 upper before summation.
                l=sum((O.exact(F(float(x))) for x in low[:,i]),arb(0))
                h=sum((O.exact(F(float(x))) for x in high[:,i]),arb(0))
                sums[t][i]=(sums[t][i]+step*(arb(".0262")*l+arb(gain)*h)).upper()
        state.update(completed_slabs=r+1,core_danger_accumulated=[[upper(x) for x in row] for row in sums],
                     analytic_tail_accumulated=upper(remainder))
        save()
    B=arb("2.936765")*arb("4.394308");w0=arb(388)**(-arb(1)/3)
    GL=max((4*k*g[k]).upper() for k in g)
    dj=(arb(".000053")*(1+arb("1.43")/4)*arb("1.28")+arb("1.013")*arb(".348")/388*arb("1.28")
        +arb(".0000064")*(1+arb(".491")/4)*arb("1.28")+arb("1.013")*arb(".0000002211")*(GL+arb(".491")*arb("1.28"))).upper()
    alph=(arb("1.026").sqrt()*arb(".491")*arb(".573")/388).upper()
    leftover=(arb("10.611")*B*w0*(dj+alph)).upper()
    fees=[]
    for t,mcut in enumerate(CUTOFFS):
        for i,d in enumerate(DENOMS):
            safe=B*w0*arb("1.013")/d
            risk=sums[t][i]+remainder*arb("4.394308")*w0*arb("1.013")*arb(".573")
            total=(arb("10.611")*(safe**2+risk**2).sqrt()+leftover).upper()
            fees.append((total,mcut,d))
    best,mcut,d=min(fees,key=lambda z:float(z[0]))
    high=arb("2.633882607")
    state.update(complete=True,selected_cut=mcut,selected_threshold="1/"+str(d),finite_natural_from_full_original_input=upper(best),
            analytic_error_operator=upper(dj),finite_alpha_weak_correction=upper(alph),total_error_waist=upper(leftover),
            received_high_and_infinite_bound="2.633882607",whole_local_bound=upper(best+high),
            below_5p5=bool(best+high<arb("5.5")),whole_pde_and_other_sources_paid=False)
    clock();state["terminal_pull_head"]=pull();clock();save();wake.set()
if __name__=="__main__":main()
