"""Joint 192-mode regular positive Cayley graph into a continuous 128-column physical negative trial."""
import argparse
import hashlib
import importlib.util
import json
import math
import os
import platform
import signal
import threading
from fractions import Fraction as F
from importlib.metadata import version
from pathlib import Path

TOP="topics/visible-flex-exact-nearby"
OWN=TOP+"/scripts/fourfold_codazzi_complete_cayley192_trial.py"
OLD=TOP+"/scripts/fourfold_codazzi_finite_whole_cayley_waist.py"
RELAY=TOP+"/scripts/fourfold_codazzi_finite_original_native_input_exchange.py"
PARAM=TOP+"/notes/2026-11-29-R150-finite-native-received-inputs.json"
NOTE=TOP+"/notes/2026-11-30-complete-cayley192-continuous-trial.md"
WF=".github/workflows/visible-exact-r150-complete-cayley192-trial.yml"
HEAD=192
COLS=128

def module(path,name):
    s=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m

def cuts(n,side):
    # Preserve all central and waist cells for subsequent dense validation, plus every global junction.
    selected=set(range(0,n+1,32))|{n}|set(range(min(65,n+1)))
    if side=="negative":selected.update(range(max(0,n-34),n+1))
    else:selected.update(range(max(0,n-16),n+1))
    return sorted(selected)

def reverse_one(q,np,expm,solve,nom,cell,right):
    row,piece,lo,hi=cell
    h=float(hi-lo);mid=float((lo+hi)/2);v=h/(2*math.sqrt(3))
    a=nom.matrix(piece,row,mid-v);b=nom.matrix(piece,row,mid+v)
    generator=-(h/2)*(a+b)+(math.sqrt(3)/12*h*h)*(a@b-b@a)
    propagated=expm(generator)@q.chart_state(np,right,np.eye(HEAD))
    denominator=(propagated[HEAD+1:]-propagated[:HEAD])/math.sqrt(2)
    numerator=np.vstack(((propagated[HEAD+1:]+propagated[:HEAD])/math.sqrt(2),propagated[HEAD:HEAD+1]))
    link=solve(denominator,np.eye(HEAD),check_finite=False)
    left=numerator@link
    q.require(np.isfinite(left).all() and np.isfinite(link).all(),"finite full dimension signed chart and link")
    return left,link

def positive(q,b,c,nom,plan,save,halt):
    from scipy.linalg import solve,expm
    np=c.np;n=len(plan);pp=cuts(n,"positive");selected=set(pp)
    row,piece,_,r=plan[-1]
    dr=float(r)-nom.nodes[piece];z=float(r)-nom.center[row]
    m=nom.scalar[row,3]@np.array([1.,z,z*z])+nom.alpha*np.polyval(nom.base["piece_coefficients"][:,piece,32],dr)+nom.offset[piece,32]
    q.require(m<0,"true-sign base terminal proposal")
    chart=q.cayley_initial(np,-1/m)
    save("positive_chart_192",n,chart)
    charts={n:chart};links={};link=np.eye(HEAD);right=n;chain=hashlib.sha256()
    for i in reversed(range(n)):
        q.require(not halt.is_set(),"fresh governing state throughout reverse solve")
        chart,step=reverse_one(q,np,expm,solve,nom,plan[i],chart)
        link=link@step
        if i in selected:
            save("positive_chart_192",i,chart);save("forward_link_192",i,link)
            desc={"left":i,"right":right,"chart":b.sha(chart.astype("<f8").tobytes()),"link":b.sha(link.astype("<f8").tobytes())}
            chain.update(b.canonical(desc));b.emit("R150_COMPLETE192_REVERSE",dict(desc,chain=chain.hexdigest()))
            charts[i]=chart;links[i]=link;link=np.eye(HEAD);right=i
    basis=q.chart_state(np,charts[0],np.eye(HEAD))
    port=basis[HEAD+1:].copy()
    port[96:]-=(4*np.arange(97,HEAD+1))[:,None]**(1/3)*basis[96:HEAD]
    target=np.eye(HEAD)[:,:COLS]
    coef=solve(port,target,check_finite=False)
    root=q.exact_root_fields(c,basis@coef,np.arange(COLS))
    q.require(np.array_equal(root.lo[HEAD+1:HEAD+97],target[:96]) and
              np.array_equal(root.lo[HEAD:],root.hi[HEAD:]),"exact given 96 low even and free high/mean proposal")
    for j in range(97,HEAD+1):
        for k in range(COLS):
            ve=F(root.lo[HEAD+j,k])-int(j-1==k)
            q.require((4*j)*F(root.lo[j-1,k])**3<=ve**3<=(4*j)*F(root.hi[j-1,k])**3,"the original signed root cube on every high row")
    center=(root.lo+root.hi)/2
    save("common_root_lower_192",0,root.lo);save("common_root_upper_192",0,root.hi)
    save("positive_state_192",0,center)
    hc=hashlib.sha256(center.astype("<f8").tobytes())
    for l,r in zip(pp,pp[1:]):
        coef=links.pop(l)@coef
        state=q.chart_state(np,charts[r],coef)
        q.require(np.isfinite(state).all(),"finite positive physical solution choice")
        save("positive_state_192",r,state);hc.update(state.astype("<f8").tobytes())
    return center,{"cuts":pp,"signed_physical_chain":hc.hexdigest(),"reverse_chain":chain.hexdigest(),"terminal_p":float(-1/m).hex()}

def work(q,b,tree,old,halt):
    desc=json.loads((tree/PARAM).read_bytes());relay=module(tree/RELAY,"complete192_native")
    inputs,tmp,m,roles,admitted=relay.admitted_portable(b,old,desc)
    import numpy as np
    import flint
    flint.ctx.prec=320
    c,tc,_,_,helper,base,direction,offs,rows,read,chosen,ident=b.make_context(np,flint,inputs,tmp,m,roles,admitted)
    field=b.module(inputs/roles["wss_carrier"]["path"],"complete192_partition")
    allcells=field.partition(helper,rows,base,direction)
    digest=b.sha(b.canonical([[i,k,str(lo),str(hi)] for i,k,lo,hi in allcells]))
    pos=[x for x in allcells if x[2]>=helper.ROOT[1]]
    neg=list(reversed(chosen))
    q.require(digest=="1d5b40e32b82f1db5e82a6a66c15b7dc9eb4f43a335c61e7ff27a5101300711f" and
              len(pos)==4655 and len(neg)==3073 and pos[0][2]==neg[0][3]==helper.ROOT[1] and
              neg[0][2]==helper.ROOT[0] and pos[-1][3]==F(25,8) and neg[-1][2]==0,"original bilateral physical partition")
    # This module instance is used only for general Galerkin primitives; no old target entry is called.
    q.N=HEAD
    class Nominal192(q.Nominal):
        grid=1024
    nom=Nominal192(np,rows,base,offs,helper,read)
    for idx in (0,len(pos)//2,len(pos)-1):
        i,k,l,r=pos[idx];x=np.zeros((2*HEAD+1,7));x[[0,95,127,191,192,193,384],np.arange(7)]=1
        t=float((l+r)/2);ref=nom.action(nom.fields(k,i,t),x)
        q.require(np.max(abs(nom.matrix(k,i,t)@x-ref))<2e-10*(1+np.max(abs(ref))),"independently reflected 192-mode action")
    save,hh,seen=q.save_arrays(b,np)
    b.emit("R150_COMPLETE192_INPUT",{"source_sha256":b.sha(Path(__file__).read_bytes()),"event":os.environ["GITHUB_SHA"],"original":b.OLD,
        "inputs":b.sha(b.canonical(ident)),"plan":digest,"actual_root":[str(x) for x in helper.ROOT],"head":HEAD,"all_physical_columns":COLS,
        "root_port":"given v1:96, t97:128, zero incoming t129:infinity; independent z and outgoing components free","old_scientific_calls":0})
    h,positive_receipt=positive(q,b,c,nom,pos,save,halt)
    b.emit("R150_COMPLETE192_POSITIVE",positive_receipt)
    save("negative_state_192",0,h)
    hs=hashlib.sha256(h.astype("<f8").tobytes());cc=cuts(len(neg),"negative");allowed=set(cc)
    # The bracket has its own nonconstant signed proposal. The common exact value at the unknown root
    # will be imposed through the degree-seven first-panel correction on both sides at validation.
    for i,cell in enumerate(neg,1):
        q.require(not halt.is_set(),"preserve last fully saved physical negative prefix")
        h=q.negative_step(np,nom,cell,h)
        hs.update(h.astype("<f8").tobytes())
        if i in allowed:save("negative_state_192",i,h)
    out={"complete_proposal":True,"scientific_source_sha256":b.sha(Path(__file__).read_bytes()),"original_plan":digest,"head":HEAD,
         "inputs":COLS,"positive":positive_receipt,"negative_cuts":cc,"negative_all_endpoint_chain":hs.hexdigest(),
         "whole_array_header_chain":hh.hexdigest(),"number_full_arrays":len(seen),"bracket_in_negative_nominal":True,
         "negative_midcourse_resets":0,"whole_positive_and_negative_residual_paid":False,"infinite_feedback_paid":False}
    b.emit("R150_COMPLETE192_TERMINAL",{"actual":out,"actual_sha256":b.sha(b.canonical(out))})
def main():
    p=argparse.ArgumentParser();p.add_argument("--repo",type=Path,required=True);p.add_argument("--original",type=Path,required=True)
    a=p.parse_args()
    t=a.repo.resolve();old=a.original.resolve()
    q=module(t/OLD,"fresh_cayley192_physical_helpers")
    b=q.load_base(t)
    q.require(b.sha((t/OLD).read_bytes())=="cb8e3e5e30658f45a147db0ff825f3fc81b04bf45507d191607d548d48b4e569" and
              b.sha((t/RELAY).read_bytes())=="2b61774f08520ff55db2823876af44501c8e4563f1162d0d4a5cbf73b1175009","immutable tested numerical helpers")
    q.require(os.environ.get("GITHUB_REPOSITORY")=="Rogerhu12/math-research-public" and os.environ.get("GITHUB_RUN_ATTEMPT")=="1"
              and platform.python_version()=="3.12.14" and version("numpy")=="2.3.5" and version("python-flint")=="0.9.0"
              and version("scipy")=="1.17.0" and os.environ.get("OPENBLAS_CORETYPE")=="Haswell"
              and all(os.environ.get(k)=="1" for k in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS")),"authorized first complete 192 positive graph")
    cpu=set(next(x.split(":",1)[1] for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("flags")).split())
    q.require({"avx2","fma"}<=cpu,"true Haswell ABI")
    paths=dict(b.RULES);ev=os.environ["GITHUB_SHA"]
    for pth in (OWN,WF,NOTE,OLD,q.BASE,RELAY,PARAM):paths[pth]=b.sub("rev-parse",ev+":"+pth,cwd=t).strip()
    halt=threading.Event();done=threading.Event()
    def check():
        before=b.sub("rev-parse","HEAD",cwd=t).strip();b.sub("pull","--rebase","origin","main",cwd=t)
        after=b.sub("rev-parse","HEAD",cwd=t).strip();actual={pth:b.sub("rev-parse",after+":"+pth,cwd=t).strip() for pth in paths}
        b.emit("R150_COMPLETE192_GOVERNING",{"before":before,"after":after,"whole_blobs":actual})
        q.require(actual==paths,"entire governing and numerical source set")
    def watch():
        while not done.wait(1800):
            try:check()
            except Exception:halt.set();os.kill(os.getpid(),signal.SIGTERM);return
    check();threading.Thread(target=watch,daemon=True).start()
    try:work(q,b,t,old,halt);check()
    finally:done.set()
if __name__=="__main__":main()
