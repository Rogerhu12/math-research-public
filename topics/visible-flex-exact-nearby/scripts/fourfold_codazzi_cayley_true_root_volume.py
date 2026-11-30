"""First directed physical residuals on both root panels with the same exact Cauchy vertex."""
import argparse
import base64
import gzip
import hashlib
import importlib.util
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import signal
import threading
from fractions import Fraction as F

TOP="topics/visible-flex-exact-nearby"
S=TOP+"/scripts/"
VOL=S+"fourfold_codazzi_cayley_anchor_first_volume.py"
OWN=S+"fourfold_codazzi_cayley_true_root_volume.py"
WF=".github/workflows/visible-exact-r150-cayley-true-root-volume.yml"
NOTE=TOP+"/notes/2026-11-30-cayley-true-root-volume-contract.md"

def load(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod

def archive(v,cap,side):
    wanted={(side+"_state",i) for i in range(0,225,32)}|{("root_lower",0),("root_upper",0)}
    saved={};headhash=hashlib.sha256();whole=hashlib.sha256();size=0;rec=None;terminal=None
    with cap.request("/actions/jobs/"+str(cap.JOB)+"/logs") as stream:
        for line in stream:
            whole.update(line);size+=len(line);m=cap.LINE.match(line)
            if not m:continue
            name,p=m.groups()
            if name.endswith(b"ARRAY_HEADER"):
                v.need(rec is None,"complete prior anchor");d=json.loads(p);n=d.pop("chunks");headhash.update(v.canon(d))
                key=d["role"],d["index"]
                if key in wanted:
                    v.need(key not in saved and d["shape"]==[257,128],"one whole physical array");rec=d;parts=[]
            elif name.endswith(b"ARRAY_CHUNK") and rec is not None:
                r,i,j,n0,data=p.split(b" ",4)
                v.need((r.decode(),int(i))==key and int(j)==len(parts) and int(n0)==n,"ordered physical chunks")
                parts.append(data)
                if len(parts)==n:
                    z=base64.b64decode(b"".join(parts),validate=True)
                    v.need(len(z)==rec["gzip_bytes"] and v.sha(z)==rec["gzip_sha256"],"compressed physical array")
                    raw=gzip.decompress(z)
                    v.need(len(raw)==rec["bytes"]==257*128*8 and v.sha(raw)==rec["raw_sha256"],"physical array")
                    saved[key]=raw;rec=None
            elif name.endswith(b"PROPOSAL_TERMINAL"):
                obj=json.loads(p);v.need(terminal is None,"one terminal");terminal=obj["actual"]
                v.need(v.sha(v.canon(terminal))==obj["actual_sha256"]==cap.TERMINAL_SHA,"common original terminal")
    v.need(rec is None and set(saved)==wanted and size==134785385 and whole.hexdigest()==cap.LOG_SHA
           and headhash.hexdigest()==terminal["whole_header_chain"]==cap.HEADERS_SHA,"whole donor and root states")
    return saved

def correction(v,c,nodes,centres,true,abox):
    """Use the same true input matrix and true root on both sides. All coefficients are independent of r."""
    card=[]
    for i,x in enumerate(nodes):
        t=c.Box(1.)
        for j,y in enumerate(nodes):
            if i!=j:t=t*((abox-c.box(y))/c.box(x-y))
        card.append(t)
    v.need(float(card[0].lo)>0,"full nonvanishing root cardinal")
    ref=c.Box(centres[0])
    nom=ref
    for k in range(1,8):nom=nom+card[k]*(c.Box(centres[k])-ref)
    return (true-nom)/card[0],card[0]

def field(v,c,tc,weights,centres,delta,k,z):
    ref=c.Box(centres[0][:,k:z])
    diffs=[c.Box(x[:,k:z])-ref for x in centres[1:]]
    cs=[]
    for j in range(8):
        coeff=ref if j==0 else c.Box(c.np.zeros(ref.lo.shape))
        for i,d in enumerate(diffs,1):coeff=coeff+c.box(weights[i][j])*d
        cs.append(coeff+c.box(weights[0][j])*delta[:,k:z])
    return v.reflect128(c,tc,cs)

def bounds(v,c,tc,res,side,w):
    """Angular-banded negative H^(1/3) upper and raw positive upper, both with safe raw average lower."""
    if side=="positive":return v.values(c,tc,res)
    np=c.np;absj=np.abs(c.modes)
    bands=(absj<=320,(absj>0)&(absj<=64),absj==0,absj>=65,absj>=129)
    out={k:[] for k in v.LAB}
    for p in res:
        ell=c.legendre_coefficients(p.Fourier())
        sq=tc._square(c,ell.real)+tc._square(c,ell.imag)
        fee=c.arb_box((c.exact(1+16*p.error_degree**2).log()/6).exp())
        for name,mask in zip(v.LAB,bands):
            terms=c.reduce_box(sq[mask]*w[mask][:,None,None],axis=0)
            ss=c.Box(0.)
            for j in range(terms.lo.shape[0]):ss=ss+terms[j]*c.box(F(1,2*j+1))
            er=c.mul_upper(p.error,fee)
            u=c.add_upper(c.sqrt_upper(c.upper(ss)),er)
            a=np.atleast_1d(terms[0].lo)
            l=[max(F(0),v.rootdown(max(F(0),F(float(x))))-F(float(e))) for x,e in zip(a,np.broadcast_to(er.hi,a.shape))]
            out[name].append(([F(float(x)) for x in np.atleast_1d(u.hi)],l))
    return {k:([x*x+y*y for x,y in zip(vv[0][0],vv[1][0])],[x*x+y*y for x,y in zip(vv[0][1],vv[1][1])]) for k,vv in out.items()}

def work(v,b,tree,old,side,halt):
    cap=load(tree/v.CAP,"r150_frozen_cap_source")
    v.need(v.sha((tree/v.CAP).read_bytes())=="6d3294f03f59d57d98c8ac8001da22209895811e98084e56618b07a1cc120508","archive reader")
    raw=archive(v,cap,side)
    desc=json.loads((tree/v.PARAM).read_bytes())
    relay=load(tree/v.RELAY,"r150_frozen_native_input")
    inputs,tmp,manifest,roles,admitted=relay.admitted_portable(b,old,desc)
    import numpy as np
    import flint
    flint.ctx.prec=320
    c,tc,positive,_,helper,base,direction,offs,rows,read,chosen,ident=b.make_context(np,flint,inputs,tmp,manifest,roles,admitted)
    fieldsource=b.module(inputs/roles["wss_carrier"]["path"],"r150_root_original_plan")
    whole=fieldsource.partition(helper,rows,base,direction)
    v.need(len(whole)==7728 and v.sha(v.canon([[i,k,str(l),str(r)] for i,k,l,r in whole]))==
           "1d5b40e32b82f1db5e82a6a66c15b7dc9eb4f43a335c61e7ff27a5101300711f","original whole physical partition")
    a0,a1=helper.ROOT;mid=(a0+a1)/2
    v.need(a1-a0==F(9,10**13),"whole uncertain root")
    pp=[x for x in whole if x[2]>=a1];nn=list(reversed(chosen))
    # The same ordinary 8-anchor interpolant used away from the root has its own exact cut fee.
    cut=F(9,10);pis=v.steps(len(pp));pr=[a1 if i==0 else pp[i-1][3] for i in pis]
    pi=next(i for i in range(len(pis)-1) if pr[i]<=cut<=pr[i+1])
    keys=v.stencil(pis,pi);xr=[pr[pis.index(k)] for k in keys]
    v.need(pi>0 and xr[0]>a1,"the interior cut uses the uncorrected ordinary Lagrange panel")
    vc=[g[0] for g in v.lagrange(xr,cut,F(0))]
    cut_scalar={"cut":str(cut),"panel":[pis[pi],pis[pi+1]],"node_indices":keys,
                "true_radii":list(map(str,xr)),"cardinal_values":list(map(str,vc)),
                "lebesgue":str(sum(map(abs,vc))),"full_even_cut_trial_bound":str(F("9.960383")*sum(map(abs,vc)))}
    v.need(len(pp)==4655 and len(nn)==3073 and (nn[0][2],nn[0][3])==(a0,a1),"one original bracket")
    tail=[pp[i-1][3] if side=="positive" else nn[i-1][2] for i in range(32,225,32)]
    nodes=[mid]+tail
    v.need(all(x>a1 for x in tail) if side=="positive" else all(x<a0 for x in tail),"all seven other true anchors strictly off bracket")
    arrays={k:np.frombuffer(x,dtype="<f8").reshape(257,128) for k,x in raw.items()}
    centres=[arrays[side+"_state",i] for i in range(0,225,32)]
    lo,hi=arrays["root_lower",0],arrays["root_upper",0]
    v.need((lo<=hi).all() and np.array_equal(.5*(lo+hi),centres[0])
           and np.array_equal(lo[129:225],np.eye(128)[:96]) and np.array_equal(lo[128:],hi[128:]),"same exact true root ports")
    for j in range(97,129):
        for k in range(128):
            vv=F(lo[128+j,k])-int(k==j-1)
            v.need((4*j)*F(lo[j-1,k])**3<=vv**3<=(4*j)*F(hi[j-1,k])**3,"true high algebraic coordinates")
    abox=c.arb_box(c.exact(a0).union(c.exact(a1)))
    delta,card=correction(v,c,nodes,centres,c.Box(lo,hi),abox)
    cells=([(-1,nn[0])]+list(enumerate(pp[:32])) if side=="positive" else list(enumerate(nn[:32])))
    ng=b.Angular(c,tc);w=b.window(c,True) if side=="negative" else None;u={k:[F(0)]*128 for k in v.LAB};l={k:[F(0)]*128 for k in v.LAB}
    coll=[F(0)]*128;hh=hashlib.sha256()
    v.emit("R150_TRUE_ROOT_VOLUME_INPUT",{"side":side,"source_sha256":v.sha(Path(__file__).read_bytes()),"true_root_bounds":[str(a0),str(a1)],
          "nominal_reference_only":str(mid),"nodes":[str(x) for x in nodes],"cardinal_at_true_root":[float(card.lo).hex(),float(card.hi).hex()],
          "true_root_shift_F_upper":float(c.sqrt_upper(c.upper(c.reduce_box(c.reduce_box(c.absolute(delta)*c.absolute(delta),axis=0),axis=0))).hi).hex(),
          "complete_admit":v.sha(v.canon(ident))})
    for ci,(row,piece,lr,rr) in cells:
        v.need(not halt.is_set(),"governing change")
        h=rr-lr;bracket=(lr,rr)==(a0,a1)
        v.need(h>0 and (side=="positive" or lr>=helper.NEGATIVE_CUT) and (rr<=helper.POSITIVE_CUT or lr>=helper.POSITIVE_CUT),"root source norm and exact collar cut")
        weights=v.lagrange(nodes,(lr+rr)/2,h/2)
        for x,tau in [(lr,-1),(rr,1)]:
            if x in tail:
                v.need([sum(a*tau**j for j,a in enumerate(p)) for p in weights]==[int(x==n) for n in nodes],"exact outer common anchor")
        op=ng.coeffs(positive,helper,base,direction,offs,rows[row],piece,lr,rr,read)
        bands={k:[[],[]] for k in v.LAB}
        for begin in range(0,128,8):
            trial=field(v,c,tc,weights,centres,delta,begin,begin+8)
            der=[p.radial_derivative(c.exact(2/h)) for p in trial]
            applied=ng.apply(op,trial)
            defect=tuple(ng.add(par,d,-g) for par,d,g in zip((-1,1),der,applied))
            v.need(all(z.degree<=320 for z in defect),"complete exact angular support")
            for k,(a,d) in bounds(v,c,tc,defect,side,w).items():
                v.need(len(a)==len(d)==8,"all current columns")
                bands[k][0].extend(a);bands[k][1].extend(d)
        scaled={}
        for k,(us,ls) in bands.items():
            su=[int(v.rootup(x)*(1<<128)) for x in us]
            sl=[0 if bracket else int(v.rootdown(x)*(1<<128)) for x in ls]
            scaled[k]=[su,sl]
            for j,(up,low) in enumerate(zip(su,sl)):
                ub,lb=F(up,1<<128),F(low,1<<128)
                if side=="positive":
                    u[k][j]+=h*ub*ub;l[k][j]+=h*lb*lb
                    if k=="whole" and rr<=helper.POSITIVE_CUT:coll[j]+=h*ub*ub
                else:
                    u[k][j]+=h*ub;l[k][j]+=h*lb
        encoded=v.canon(scaled)
        record={"index":ci,"cell":[row,piece,str(lr),str(rr)],"partial_true_bracket":bracket,
                "complete128_by_five_upper_and_lower_scaled_2m128_sha256":v.sha(encoded)}
        hh.update(v.canon(record));v.emit("R150_TRUE_ROOT_VOLUME_CELL",dict(record,chain=hh.hexdigest(),whole=b.packet(encoded)))
    out={}
    for k in v.LAB:
        costs=u[k] if side=="positive" else [x*x for x in u[k]]
        small=[v.rootdown(x) for x in l[k]] if side=="positive" else l[k]
        out[k]={"HS_96_upper":str(v.rootup(sum(costs[:96]))),"HS_32_upper":str(v.rootup(sum(costs[96:]))),
                "single_column_lower":str(max(small)),"column_1based":small.index(max(small))+1}
    doc={"side":side,"complete":True,"cells":len(cells),"actual_common_root":True,"independent_jumps":0,"source_bands":out,
         "interior_lagrange_cut":cut_scalar,"chain":hh.hexdigest(),"positive_collar_HS_96_32":[str(v.rootup(sum(coll[:96]))),str(v.rootup(sum(coll[96:])))] if side=="positive" else None,
         "physical_128_inputs":True,"true_full_high_gate":False,"source_sha256":v.sha(Path(__file__).read_bytes())}
    v.emit("R150_TRUE_ROOT_VOLUME_TERMINAL",{"actual_sha256":v.sha(v.canon(doc)),"actual":doc})
def main():
    p=argparse.ArgumentParser();p.add_argument("--repo",type=Path,required=True);p.add_argument("--original",type=Path,required=True)
    p.add_argument("--side",choices=["positive","negative"],required=True);a=p.parse_args()
    t=a.repo.resolve();old=a.original.resolve()
    v=load(t/VOL,"r150_validated_anchor_method")
    v.need(v.sha((t/VOL).read_bytes())=="6549bb5ec052619a6954807bb800a49a3800252fccbca5d6aa2104e6b0920d1f","unchanged finite Fourier framework")
    b=load(t/v.BASE,"r150_five_original_interval")
    v.need(v.sha((t/v.BASE).read_bytes())=="bd7caf54ae1b6ed219fa5e6dba6b5629005ae64ece1e3e4ca7b39e0394819e8a"
           and v.sha((t/v.RELAY).read_bytes())=="2b61774f08520ff55db2823876af44501c8e4563f1162d0d4a5cbf73b1175009","fixed original source and relay")
    v.need(os.environ.get("GITHUB_REPOSITORY")=="Rogerhu12/math-research-public" and os.environ.get("GITHUB_RUN_ATTEMPT")=="1"
           and platform.python_version()=="3.12.14" and version("numpy")=="2.3.5" and version("python-flint")=="0.9.0"
           and os.environ.get("OPENBLAS_CORETYPE")=="Haswell" and all(os.environ.get(k)=="1" for k in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS")),"authorized actual runtime")
    cpu=set(next(x.split(":",1)[1] for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("flags")).split())
    v.need({"avx2","fma"}<=cpu,"exact numerical ABI")
    paths=dict(b.RULES);ev=os.environ["GITHUB_SHA"]
    for pth in (OWN,WF,NOTE,VOL,v.BASE,v.RELAY,v.CAP,v.PARAM):paths[pth]=b.sub("rev-parse",ev+":"+pth,cwd=t).strip()
    halt=threading.Event();end=threading.Event()
    def check():
        before=b.sub("rev-parse","HEAD",cwd=t).strip();b.sub("pull","--rebase","origin","main",cwd=t)
        after=b.sub("rev-parse","HEAD",cwd=t).strip();actual={pth:b.sub("rev-parse",after+":"+pth,cwd=t).strip() for pth in paths}
        v.emit("R150_TRUE_ROOT_GOVERNING",{"before":before,"after":after,"whole_blobs":actual})
        v.need(actual==paths,"all governing and numerical sources")
    def watch():
        while not end.wait(1800):
            try:check()
            except Exception:halt.set();os.kill(os.getpid(),signal.SIGTERM);return
    check();threading.Thread(target=watch,daemon=True).start()
    try:work(v,b,t,old,a.side,halt);check()
    finally:end.set()
if __name__=="__main__":main()
