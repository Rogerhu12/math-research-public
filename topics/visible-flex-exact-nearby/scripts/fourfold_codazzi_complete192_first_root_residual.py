"""Directed true-root volume from the first complete 192-mode regular mixed positive graph."""
import argparse
import hashlib
import importlib.util
import json
import os
import platform
import signal
import threading
from fractions import Fraction as F
from importlib.metadata import version
from pathlib import Path
from types import SimpleNamespace

TOP="topics/visible-flex-exact-nearby"
PRE=TOP+"/scripts/"
VOL=PRE+"fourfold_codazzi_cayley_anchor_first_volume.py"
DENSE=PRE+"fourfold_codazzi_negative_dense192.py"
LIB=PRE+"fourfold_codazzi_cayley_volume_log_receipt.py"
OWN=PRE+"fourfold_codazzi_complete192_first_root_residual.py"
CFG=TOP+"/notes/2026-11-30-complete192-first-root-inputs.json"
NOTE=TOP+"/notes/2026-11-30-complete192-first-root-residual.md"
WF=".github/workflows/visible-exact-r150-complete192-first-root.yml"

def module(path,name):
    s=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m

def reflected(c,tc,coeff):
    n=192;cols=coeff[0].lo.shape[1]
    one,two=(c.zeros((tc.GRID,len(coeff),cols)) for _ in range(2))
    for i,x in enumerate(coeff):
        a,b=c.sqrt_half*x[:n],c.sqrt_half*x[n+1:]
        one[1:n+1,i],one[-n:,i]=c.CBox(0.,-a),c.CBox(0.,a[::-1])
        two[1:n+1,i],two[-n:,i]=c.CBox(b),c.CBox(b[::-1])
        two[0,i]=c.CBox(x[n])
    return tuple(tc.BatchRadialFourier.from_fourier(c,h,n,0.,0) for h in (one,two))

def closed_centers(v,b,c,tc,op,start,end,width,sign):
    """An interior numerical proposal; the supplied signed endpoints are exact dyadics."""
    proxy=SimpleNamespace(GRID=tc.GRID,HEAD=192);h=float(width)*sign/7
    snap=[start];tau0=-sign
    left=b.proposal_rhs(c,proxy,op,tau0)
    for k in range(7):
        middle=b.proposal_rhs(c,proxy,op,sign*float(F(2*k+1,7)-1))
        right=b.proposal_rhs(c,proxy,op,sign*float(F(2*k+2,7)-1))
        x=snap[-1];a=left(x);f=middle(x+h*a/2);g=middle(x+h*f/2);d=right(x+h*g)
        snap.append(x+h/6*(a+2*f+2*g+d));left=right
    mismatch=end-snap[-1]
    for j in range(1,7):snap[j]=snap[j]+(j/7)*mismatch
    snap[-1]=end
    v.need(all(c.np.isfinite(x).all() for x in snap),"all fixed dyadic internal nodes")
    return snap

def root_shift(v,c,nodes,vertices,root,aroot):
    ref=c.Box(vertices[0]);gap=root-ref
    for i,x in enumerate(nodes[1:],1):
        card=c.Box(1.)
        for j,y in enumerate(nodes):
            if j!=i:card=card*(aroot-c.box(y))/c.box(x-y)
        gap=gap-card*(c.Box(vertices[i])-ref)
    den=c.box(nodes[-1])-aroot
    v.need(float(den.lo)>0 or float(den.hi)<0,"root-to-real-end nonzero")
    return gap/den

def poly(c,tc,w,states,dr,mid,end,shift,l,r):
    ref=c.Box(states[0][:,l:r]);d=[c.Box(x[:,l:r])-ref for x in states[1:]]
    coeff=[]
    for j in range(8):
        u=ref if j==0 else c.Box(c.np.zeros(ref.lo.shape))
        for i,x in enumerate(d,1):u=u+c.box(w[i][j])*x
        if shift is not None and j<2:
            u=u+c.box(end-mid if j==0 else -dr)*shift[:,l:r]
        coeff.append(u)
    return reflected(c,tc,coeff)

def modal_masks(c):
    ns=c.np.abs(c.modes)
    return dict(whole=ns<=384,low64=(ns>=1)&(ns<=64),high65=ns>=65,mean=ns==0,
                tail129=ns>=129,tail193=ns>=193,mixed=ns<=384,tent=(ns>=1)&(ns<=96))

def modal_costs(v,c,tc,defect,ms,weights):
    np=c.np
    ret={k:[] for k in ms}
    for row,p in enumerate(defect):
        ell=c.legendre_coefficients(p.Fourier())
        sq=tc._square(c,ell.real)+tc._square(c,ell.imag)
        for lab,mask in ms.items():
            special=lab in ("mixed","tent")
            if row==1 and lab=="tent":
                ret[lab].append(([F(0)]*sq.lo.shape[-1],[F(0)]*sq.lo.shape[-1]));continue
            a=sq[mask]
            if special:a=a*weights[0 if lab=="tent" else row][mask][:,None,None]
            ss=c.reduce_box(a,axis=0);q=c.Box(0.)
            for i in range(ss.lo.shape[0]):q=q+ss[i]*c.box(F(1,2*i+1))
            # Remainder is l1 over angular Fourier modes, with the displayed exact physical output support and parity.
            minmode=(1 if row==0 else 0) if lab=="mixed" else (1 if lab=="tent" else 0)
            charge=p.error
            if special and minmode:charge=c.mul_upper(charge,c.arb_box((c.exact(17).log()*(-2 if row==0 else -3)/6).exp()))
            ub=c.add_upper(c.sqrt_upper(c.upper(q)),charge)
            lo=np.atleast_1d(ss[0].lo)
            lb=[max(F(0),v.rootdown(max(F(0),F(float(t))))-F(float(e))) for t,e in zip(lo,np.broadcast_to(charge.hi,lo.shape))]
            ret[lab].append(([F(float(y)) for y in np.atleast_1d(ub.hi)],lb))
    return {name:([v.rootup(x*x+y*y) for x,y in zip(p[0][0],p[1][0])],
                  [v.rootdown(x*x+y*y) for x,y in zip(p[0][1],p[1][1])]) for name,p in ret.items()}
def receive(v,lib,cfg,side,n):
    """Stream and verify the complete proposal and selected 385-row real arrays, without recalculating it."""
    import base64,gzip,re
    run,job=cfg["run"],cfg["job"]
    a=lib.meta("/actions/runs/"+str(run));b=lib.meta("/actions/jobs/"+str(job))
    v.need(a["conclusion"]=="success" and a["run_attempt"]==1 and a["head_sha"]==cfg["event"] and
           b["conclusion"]=="success" and b["run_id"]==run,"complete immutable science event")
    wanted={(side+"_state_192",i) for i in range(n+1)}|{("common_root_lower_192",0),("common_root_upper_192",0)}
    wh=hashlib.sha256();hh=hashlib.sha256();size=0;count=0
    head=key=final=doc=None;saved={}
    pat=re.compile(rb"^(?:\xef\xbb\xbf)?[0-9T:.\-]+Z (R150_CAYLEY_ARRAY_(?:HEADER|CHUNK)|R150_COMPLETE192_(?:INPUT|TERMINAL)) (.+?)\r?\n?$")
    with lib.req("/actions/jobs/"+str(job)+"/logs") as stream:
        for line in stream:
            size+=len(line);wh.update(line);m=pat.match(line)
            if not m:continue
            tag,p=m.groups()
            if tag.endswith(b"_INPUT"):
                v.need(doc is None,"single new proposal input");doc=json.loads(p)
                v.need(doc["source_sha256"]==cfg["source_sha256"] and doc["event"]==cfg["event"] and doc["head"]==192 and doc["all_physical_columns"]==128,"new full graph input units")
            elif tag.endswith(b"_HEADER"):
                v.need(head is None,"complete previous payload")
                h=json.loads(p);chunks=h.pop("chunks");hh.update(v.canon(h));count+=1
                if (h["role"],h["index"]) in wanted:
                    key=h["role"],h["index"];head=h;parts=[]
                    v.need(key not in saved and h["shape"]==[385,128],"one exact complete physical state")
            elif tag.endswith(b"_CHUNK") and head is not None:
                role,i,k,cs,data=p.split(b" ",4)
                v.need((role.decode(),int(i),int(k),int(cs))==(*key,len(parts),chunks),"ordered selected payload")
                parts.append(data)
                if len(parts)==chunks:
                    z=base64.b64decode(b"".join(parts),validate=True);raw=gzip.decompress(z)
                    v.need(len(z)==head["gzip_bytes"] and v.sha(z)==head["gzip_sha256"] and len(raw)==head["bytes"]==385*128*8
                           and v.sha(raw)==head["raw_sha256"],"whole original signed physical bytes")
                    saved[key]=raw;head=None
            elif tag.endswith(b"_TERMINAL"):
                p=json.loads(p);v.need(final is None,"single full proposal terminal");final=p["actual"]
                v.need(v.sha(v.canon(final))==p["actual_sha256"] and final["complete_proposal"] and not final["whole_positive_and_negative_residual_paid"],"real proposal terminal")
    v.need(doc and final and set(saved)==wanted and head is None and final["scientific_source_sha256"]==cfg["source_sha256"] and
           final["whole_array_header_chain"]==hh.hexdigest() and final["number_full_arrays"]==count,"complete original array/metadata streams")
    return saved,{"run":run,"job":job,"event":cfg["event"],"bytes":size,"sha256":wh.hexdigest(),"header_chain":hh.hexdigest(),
                  "scientific_actual_sha256":v.sha(v.canon(final)),"selected_nodes":len(saved)}

def work(v,b,t,old,side,halt,cfg):
    d=v.module(t/DENSE,"root192_dense")
    lib=v.module(t/LIB,"root192_receipt")
    stages=32
    archive,receipt=receive(v,lib,cfg,side,stages)
    par=json.loads((t/v.PARAM).read_bytes());relay=v.module(t/v.RELAY,"root192_native")
    inp,tmp,manifest,roles,admitted=relay.admitted_portable(b,old,par)
    import numpy as np
    import flint
    flint.ctx.prec=320
    c,tc,pos,_,helper,base,direction,offs,rows,read,chosen,ident=b.make_context(np,flint,inp,tmp,manifest,roles,admitted)
    src=b.module(inp/roles["wss_carrier"]["path"],"root192_grid")
    plan=src.partition(helper,rows,base,direction)
    v.need(len(plan)==7728 and v.sha(v.canon([[i,k,str(a),str(z)] for i,k,a,z in plan]))=="1d5b40e32b82f1db5e82a6a66c15b7dc9eb4f43a335c61e7ff27a5101300711f","physical cells")
    pp=[x for x in plan if x[2]>=helper.ROOT[1]];nn=list(reversed(chosen));a0,a1=helper.ROOT
    vv={k:np.frombuffer(raw,dtype="<f8").reshape(385,128) for k,raw in archive.items()}
    nodes={i:vv[side+"_state_192",i] for i in range(stages+1)}
    low=vv["common_root_lower_192",0];hi=vv["common_root_upper_192",0]
    v.need(np.array_equal((low+hi)/2,nodes[0]) and np.array_equal(low[193:289],np.eye(128)[:96]) and
           np.array_equal(low[192:],hi[192:]) and (low<=hi).all(),"same established dyadic root representing every given input")
    for j in range(97,193):
        for k in range(128):
            ve=F(low[192+j,k])-int(j-1==k)
            v.need((4*j)*F(low[j-1,k])**3<=ve**3<=(4*j)*F(hi[j-1,k])**3,"all physical high cube intervals")
    root=c.Box(low,hi);aroot=c.arb_box(c.exact(a0).union(c.exact(a1)))
    angular=b.Angular(c,tc);ms=modal_masks(c)
    # Weight the squared physical residual of each component before angular summation.
    def weight(p):
        val=[c.arb_box((c.exact(1+16*int(j)**2).log()*p).exp()) for j in c.modes]
        return c.Box(np.array([float(h.lo) for h in val]),np.array([float(h.hi) for h in val]))
    weights=[weight(c.exact(-2)/3),weight(c.exact(-1))]
    sign=1 if side=="positive" else -1;first=0 if sign==1 else 1;ordinary=pp if sign==1 else nn
    chain=hashlib.sha256()
    counts={k:[F(0)]*128 for k in ms};single={k:[F(0)]*128 for k in ms}
    J2=[F(0)]*128;direct=[F(0)]*128;weak=[F(0)]*128
    count=0
    v.emit("R150_JOINT192_ROOT_INPUT",{"received":receipt,"side":side,"source_sha256":v.sha((t/OWN).read_bytes()),
        "native":v.sha(v.canon(ident)),"exact_root":[str(a0),str(a1)],"actual_common_port":True})
    for i in range(first,stages):
        v.need(not halt.is_set(),"fresh rules throughout")
        row,piece,l,r=ordinary[i]
        op=angular.coeffs(pos,helper,base,direction,offs,rows[row],piece,l,r,read)
        start,end=(l,r) if sign==1 else (r,l)
        snap=closed_centers(v,b,c,tc,op,nodes[i],nodes[i+1],r-l,sign)
        xx=[start+(end-start)*F(j,7) for j in range(8)]
        sh=root_shift(v,c,xx,snap,root,aroot) if i==first else None
        # A single mathematical polynomial on the bridge and first regular cell; only the true generator changes.
        actual=[(i,(row,piece,l,r),op,False)]
        if i==first:
            rb,pb,lb,ub=nn[0]
            bridge=angular.coeffs(pos,helper,base,direction,offs,rows[rb],pb,lb,ub,read)
            actual.insert(0,(-1 if sign==1 else 0,nn[0],bridge,True))
        d.state_packet(v,np,side+"_local_vertices",i+1,end,np.stack(snap[1:]))
        for index,(ri,pi,lo,rr),trueop,part in actual:
            mid,h=(lo+rr)/2,(rr-lo)/2
            w=v.lagrange(xx,mid,h);band={k:[[],[]] for k in ms}
            for k in range(0,128,8):
                pair=poly(c,tc,w,snap,h,mid,end,sh,k,k+8)
                der=[p.radial_derivative(c.exact(1/h)) for p in pair]
                act=angular.apply(trueop,pair)
                dif=tuple(angular.add(par,x,-y) for par,x,y in zip((-1,1),der,act))
                v.need(all(p.degree<=384 and p.error_degree<=384 for p in dif),"true full selected DF support")
                for name,(u,bottom) in modal_costs(v,c,tc,dif,ms,weights).items():
                    band[name][0].extend(u);band[name][1].extend([F(0)]*len(bottom) if part else bottom)
            length=rr-lo;scale=1<<128
            ints={name:[[int(y*scale) for y in a] for a in bb] for name,bb in band.items()}
            for name,bb in band.items():
                for j,(u,ls) in enumerate(zip(*bb)):
                    v.need(u==F(ints[name][0][j],scale) and ls==F(ints[name][1][j],scale),"exact dyadic residual")
                    counts[name][j]+=length*(u*u if sign==1 else u);single[name][j]+=length*(ls*ls if sign==1 else ls)
            for j in range(128):
                lowv,hm,me=(band[name][0][j] for name in ("low64","high65","mean"))
                if sign==1:
                    if rr<=helper.POSITIVE_CUT:q2=F(81,64)/F(".83")*(lowv*lowv+hm*hm)+F(".500576")**2*me*me/27
                    else:
                        v.need(lo>=helper.POSITIVE_CUT,"exact collar cut")
                        q2=(F("2.88918")*hm)**2+(F("4.62436")*lowv+F(".84164")*me)**2
                    J2[j]+=length*q2;direct[j]+=length*band["tent"][0][j]
                else:weak[j]+=length*band["mixed"][0][j]
            raw=v.canon(ints);rec={"index":index,"cell":[ri,pi,str(lo),str(rr)],"partial":part,"cost_sha256":v.sha(raw)}
            chain.update(v.canon(rec));v.emit("R150_JOINT192_ROOT_ROW",dict(rec,chain=chain.hexdigest(),whole=b.packet(raw)));count+=1
    allfees=[F("7.83")*(F("3.877496")*v.rootup(z)+d0) for z,d0 in zip(J2,direct)] if sign==1 else [F("7.83")*x for x in weak]
    grouped={}
    for k,a in counts.items():
        xs=a if sign==1 else [x*x for x in a];ls=[v.rootdown(x) for x in single[k]] if sign==1 else single[k]
        grouped[k]={"HS_96_32":[str(v.rootup(sum(g))) for g in (xs[:96],xs[96:])],"single_lower":str(max(ls)),"column":1+ls.index(max(ls))}
    actual={"complete":True,"received":receipt,"side":side,"cells":count,"common_true_root":True,"independent_jumps":0,"bands":grouped,
            "unscaled_root_corrections_96_32":[str(v.rootup(sum(y*y for y in g))/F(".73524916")) for g in (allfees[:96],allfees[96:])],
            "cell_chain":chain.hexdigest(),"whole_response_proved":False}
    v.emit("R150_JOINT192_ROOT_TERMINAL",{"actual":actual,"actual_sha256":v.sha(v.canon(actual))})
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--repo",type=Path,required=True)
    p.add_argument("--original",type=Path,required=True)
    p.add_argument("--side",choices=("positive","negative"),required=True)
    a=p.parse_args();t=a.repo.resolve();old=a.original.resolve()
    v=module(t/VOL,"dense192_fixed_receivers")
    b=v.module(t/v.BASE,"dense192_original_differential")
    thedeps={VOL:"6549bb5ec052619a6954807bb800a49a3800252fccbca5d6aa2104e6b0920d1f",
             DENSE:"bc551e035256cc97a109106ab0396dd83b1a0a7c74e9ebea685f06b497a0e224",
             LIB:"939557e429faa8c5c5e97525ab1fd47c5780a79a2dafa97037ac117b1d876b9b",
             v.BASE:"bd7caf54ae1b6ed219fa5e6dba6b5629005ae64ece1e3e4ca7b39e0394819e8a",
             v.RELAY:"2b61774f08520ff55db2823876af44501c8e4563f1162d0d4a5cbf73b1175009"}
    v.need(all(v.sha((t/k).read_bytes())==val for k,val in thedeps.items()),"immutable installed source algebra")
    v.need(os.environ.get("GITHUB_REPOSITORY")=="Rogerhu12/math-research-public" and os.environ.get("GITHUB_RUN_ATTEMPT")=="1"
           and platform.python_version()=="3.12.14" and version("numpy")=="2.3.5" and version("python-flint")=="0.9.0"
           and os.environ.get("OPENBLAS_CORETYPE")=="Haswell" and all(os.environ.get(k)=="1" for k in
           ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS")),"admitted read-only directed ABI")
    flags=set(next(s.split(":",1)[1] for s in Path("/proc/cpuinfo").read_text().splitlines() if s.startswith("flags")).split())
    v.need({"avx2","fma"}<=flags,"actual Haswell kernel")
    paths=dict(b.RULES);ev=os.environ["GITHUB_SHA"]
    for name in [OWN,WF,CFG,NOTE,v.PARAM,*thedeps]:paths[name]=b.sub("rev-parse",ev+":"+name,cwd=t).strip()
    halt=threading.Event();done=threading.Event()
    def check():
        before=b.sub("rev-parse","HEAD",cwd=t).strip();b.sub("pull","--rebase","origin","main",cwd=t)
        after=b.sub("rev-parse","HEAD",cwd=t).strip();actual={k:b.sub("rev-parse",after+":"+k,cwd=t).strip() for k in paths}
        v.emit("R150_JOINT192_ROOT_GOVERNING",{"before":before,"after":after,"blobs":actual})
        v.need(actual==paths,"all governing sources")
    def watch():
        while not done.wait(1800):
            try:check()
            except Exception:halt.set();os.kill(os.getpid(),signal.SIGTERM);return
    check();threading.Thread(target=watch,daemon=True).start()
    try:work(v,b,t,old,a.side,halt,json.loads((t/CFG).read_bytes()));check()
    finally:done.set()
if __name__=="__main__":main()
