from __future__ import annotations
from fractions import Fraction as F
from importlib.metadata import version
from pathlib import Path
import argparse, ast, base64, gzip, hashlib, importlib.util, json, math, os, platform
import subprocess, sys, threading, time, traceback

TOP="topics/visible-flex-exact-nearby"
S=TOP+"/scripts/"
NOTES=TOP+"/notes/"
OLD="35c012f749d84448a64ddfa8ac15a34e3fa7cd20"
PARENT=NOTES+"2026-11-28-true-root-trial-complete2677-inputs.json"
PARENT_SHA="6b82d09170ed4ec780eccd0910cb69df98615390ef2f73237ed324d1e3f2c692"
MAN=NOTES+"2026-11-28-negative-signed-waists-inputs.json"
MAN_SHA="1f6734a0decbaa7eabe8236723a0b3929908176811854cabba5b189b0e73f04c"
NROOT=3073
def sha(x):return hashlib.sha256(x).hexdigest()
def require(ok,m):
    if not ok:raise ValueError(m)
def canonical(x):return (json.dumps(x,separators=(",",":"),sort_keys=True,allow_nan=False)+"\n").encode()
def module(p,n):
    spec=importlib.util.spec_from_file_location(n,p)
    m=importlib.util.module_from_spec(spec);sys.modules[n]=m;spec.loader.exec_module(m);return m
def sub(*args,cwd,bin=False):
    return subprocess.run(["git",*args],cwd=cwd,capture_output=True,check=True,text=not bin).stdout
def previous_inputs(old):
    """Only immutable previous input restoration; prior main targets are never called."""
    require(sub("rev-parse","HEAD",cwd=old).strip()==OLD,"whole fixed input checkout")
    get=lambda p:sub("show",OLD+":"+p,cwd=old,bin=True)
    mraw=get(MAN);require(sha(mraw)==MAN_SHA,"whole actual parent manifest")
    m=json.loads(mraw);roles={x["role"]:x for x in m["files"]}
    parent=old/S/"fourfold_codazzi_true_root_parallel_vector_public_worker.py"
    require(sha(parent.read_bytes())=="0d06ee5d40c86e74e97a803ce8a35a80be98151327db082f694acb691f396a3e","original raw worker")
    worker=module(parent,"_r150_orig_tc")
    tree=ast.parse(worker.patched_source());fn,=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=="main"]
    start=ast.parse("head=pull()").body[0];stops=[i for i,n in enumerate(fn.body) if isinstance(n,ast.Try) and n.body and ast.dump(n.body[0])==ast.dump(start)]
    require(len(stops)==1,"one original executable science boundary")
    tail='''
materialize_current(entry_head)
restore_history()
restore_rows()
reconstruct_direction()
return inputs_root, rows_index, temporary, checked_bytes, atomic
'''
    fn.body=fn.body[:stops[0]]+ast.parse(tail).body
    scope=dict(worker.__dict__)
    exec(compile(ast.fix_missing_locations(ast.Module(body=[fn],type_ignores=[])),str(parent)+"#fixed-input-only","exec"),scope)
    sv=sys.argv[:]
    try:
        sys.argv=[str(parent),"--repo",str(old),"--manifest",str(old/PARENT),"--manifest-sha",PARENT_SHA]
        inputs,index,tmp,checked,atomic=scope["main"]()
    finally:sys.argv=sv
    for role,v in roles.items():
        payload,_=checked(v,OLD);p=inputs/v["path"]
        if p.exists():require(p.read_bytes()==payload,"same whole closure "+role)
        else:atomic(p,payload)
    owner=module(inputs/roles["science"]["path"],"_r150_orig_asq23_admit")
    original=owner.admit(inputs,mraw,MAN_SHA,index)
    return inputs,tmp,m,roles,original[-1]
def make_context(np,flint,inputs,tmp,m,roles,admitted):
    def mod(k):return module(inputs/roles[k]["path"],"_r150_neg_"+k)
    core,positive,field,np_math=map(mod,("wss_raw_input_helper","wss_positive_signed_source","wss_carrier","nu_math"))
    desc,oldroles,raws,helper,prior,rows,ident=admitted
    tc=module(inputs/oldroles["trial_math"]["path"],"_r150_whole_tc_math")
    dest=tmp/"new-homogeneous-inputs";dest.mkdir(exist_ok=False)
    pri=json.loads((inputs/roles["wss_actual"]["path"]).read_bytes())
    def progress(n,d):print(n,json.dumps(d,separators=(",",":")),flush=True)
    base,direction,offsets,rows,r=core.raw_inputs(np,flint,admitted,inputs,dest,progress)
    require(r==pri["source_restoration"],"whole restored original cubics, repair and complete forty-part native")
    backend,br=helper.directed_backend(np,flint,raws[oldroles["box_math"]["path"]],raws[oldroles["fft_math"]["path"]])
    require(br==r["directed_backend"],"whole directed backend")
    c=tc.DirectedContext(np,flint.arb,backend["Box"],backend["CBox"],backend["zeros"],backend["arb_box"],backend["reduce_box"],backend["DirectedFFT"]())
    read=lambda r:field.historical_ball(flint,r)
    plan=field.partition(helper,rows,base,direction)
    raw=canonical([[j,k,str(a),str(b)] for j,k,a,b in plan])
    require(len(plan)==pri["plan"]["pieces"]==7728 and len(raw)==pri["plan"]["bytes"] and sha(raw)==pri["plan"]["canonical_sha256"],"whole selected family grid")
    chosen=[x for x in plan if x[2]<helper.ROOT[1]]
    require(len(chosen)==NROOT and chosen[0][2]==0 and chosen[-1][3]==helper.ROOT[1] and all(x[3]==y[2] for x,y in zip(chosen,chosen[1:])),"exact negative cover")
    return c,tc,positive,np_math,helper,base,direction,offsets,rows,read,chosen,ident


class Angular:
    def __init__(self,c,tc):self.c,self.tc=c,tc
    def center(self,p,parity,order=6):
        c,tc=self.c,self.tc; z=p.Fourier()
        cnt=min(z.real.lo.shape[1],order+1)
        h=c.zeros((tc.GRID,cnt,z.real.lo.shape[2]))
        raw=z.real if parity==1 else z.imag
        m=(raw.lo[:p.degree+1,:cnt]+raw.hi[:p.degree+1,:cnt])/2
        if parity==1:h[:p.degree+1]=c.CBox(c.Box(m))
        elif p.degree:h[1:p.degree+1]=c.CBox(0.,c.Box(m[1:]))
        if p.degree:
            neg=c.Box(m[1:][::-1])
            h[-p.degree:]=c.CBox(neg) if parity==1 else c.CBox(0.,-neg)
        err=c.add_upper(p.error,c.wiener(z[:,:cnt,:]-h))
        if cnt<z.real.lo.shape[1]:
            err=c.add_upper(err,c.wiener(z[:,cnt:,:]))
        return tc.BatchRadialFourier.from_fourier(c,h,p.degree,err,p.degree)
    def add(self,parity,*v):
        c,tc=self.c,self.tc
        z=[x.Fourier() for x in v]
        shape=(tc.GRID,max(x.real.lo.shape[1] for x in z),max(x.real.lo.shape[2] for x in z))
        summed=c.zeros(shape)
        for x in z:summed[:,:x.real.lo.shape[1],:]=summed[:,:x.real.lo.shape[1],:]+x
        degree=max(x.degree for x in v)
        total=tc.BatchRadialFourier.from_fourier(c,summed,degree,c.add_upper(*(x.error for x in v)),degree)
        return self.center(total,parity)
    def prod(self,x,y,parity):return self.center(x*y,parity)
    def scalar(self,x):return self.tc.BatchRadialFourier.scalar(self.c,[x])
    def uncertain_family(self,x,y,delta,parity):
        c,tc=self.c,self.tc
        t=self.center(x,parity)
        eps=c.add_upper(t.error,c.mul_upper(c.arb_box(c.exact(delta)).hi,c.add_upper(y.norm,y.error)))
        return tc.BatchRadialFourier.from_fourier(c,t.Fourier(),96,eps,96)
    def coeffs(self,positive,helper,base,direction,offs,row,piece,lo,hi,read):
        c,tc=self.c,self.tc
        ss={k:tc.scalar_taylor(c,row["intrinsic_midpoint_jets"],row["intrinsic_whole_third_jets"],k,*row["interval"],lo,hi,read) for k in ("beta","K","gamma","s")}
        on=(helper.CONTROL[0]<=lo and hi<=helper.CONTROL[1])
        require(on or hi<=helper.CONTROL[0] or lo>=helper.CONTROL[1],"compact seam")
        ss=tc.selected_intrinsic_fees(c,ss,row["intrinsic_whole_third_jets"],helper.DELTA,on,read)
        be,K,ga,s=(self.center(ss[k],1) for k in ("beta","K","gamma","s"))
        (U,W),_=positive.cubic_pair(c,tc,helper,base,offs["base"],piece,lo,hi,"base")
        (Z,V),_=positive.cubic_pair(c,tc,helper,direction,offs["direction"],piece,lo,hi,"direction")
        u=self.uncertain_family(U,Z,helper.DELTA,-1);v=self.add(1,self.uncertain_family(W,V,helper.DELTA,1),s)
        m=self.center(v.mean(),1);up=self.center(u.derivative(),1);vp=self.center(v.derivative(),-1)
        if lo==0:
            def left_point(field):
                val=tc.trial_value(c,field.coefficients,-1)[0,0]
                radius=float(c.np.max(field.error.hi))
                val=val+c.Box(-radius,radius)
                return c.arb(float(val.lo)).union(c.arb(float(val.hi)))
            K0,mean0=left_point(K),left_point(m)
            a0=read(row["intrinsic_whole_third_jets"]["a"])
            require(K0.upper()<0 and mean0.upper()<0 and a0.lower()>0,"true waist density denominators")
            self.waist_q_ng=((-K0).sqrt(),a0*a0/(mean0*mean0))
        prod,add=self.prod,self.add
        kv=prod(K,v,1);u2=prod(u,u,1);Kv2=prod(kv,v,1);uv=prod(u,v,-1)
        speed=prod(ga,m,1);b=-be
        return dict(d=prod(b,add(1,u2,Kv2).primitive(),-1),speed12=prod(speed,K,1),speed21=-speed,
              l11=prod(b,add(1,3*u2,Kv2,self.scalar(1)),1),l12=prod(2*b,prod(K,uv,-1),-1),
              l21=prod(2*b,uv,-1),l22=prod(be,add(1,self.scalar(1),-u2,-3*Kv2),1),
              inner1=u,inner2=kv,nonlocal1=prod(2*b,up,1),nonlocal2=prod(2*b,vp,-1),
              mean1=prod(prod(ga,K,1),vp,-1),mean2=prod(-ga,up,1))
    def apply(self,op,fields):
        a,b=fields;prod,add=self.prod,self.add
        ap=self.center(a.derivative(),1);bp=self.center(b.derivative(),-1)
        inside=self.center(add(1,prod(op["inner1"],a,1),prod(op["inner2"],b,1)).primitive(),-1)
        bm=self.center(b.mean(),1)
        return (add(-1,prod(op["d"],ap,-1),prod(op["speed12"],bp,-1),prod(op["l11"],a,-1),
                  prod(op["l12"],b,-1),prod(op["nonlocal1"],inside,-1),prod(op["mean1"],bm,-1)),
                add(1,prod(op["d"],bp,1),prod(op["speed21"],ap,1),prod(op["l21"],a,1),
                  prod(op["l22"],b,1),prod(op["nonlocal2"],inside,1),prod(op["mean2"],bm,1)))

def midpoint_angular(field, tau):
    a=field.coefficients[-1]
    value=(a.lo+a.hi)/2
    for coefficient in reversed(field.coefficients[:-1]):
        value=tau*value+(coefficient.lo+coefficient.hi)/2
    return value


def proposal_rhs(c, tc, operator, tau):
    """Unverified choices for Hermite endpoints; no subsequent bound trusts the RK step."""
    np=c.np
    op={key:midpoint_angular(value,tau) for key,value in operator.items()}
    grid,head=tc.GRID,tc.HEAD
    q=np.sqrt(.5)
    modes=np.fft.fftfreq(grid)*grid
    derivative=(4j*modes)[:,None]
    inverse=np.zeros((grid,1),dtype=np.complex128)
    inverse[1:,0]=1/derivative[1:,0]
    inverse[grid//2,0]=0.
    def raw(state):
        p=np.zeros((grid,state.shape[1]),dtype=np.complex128)
        s=np.zeros_like(p)
        p[1:head+1]=-1j*q*state[:head]
        s[1:head+1]=q*state[head+1:]
        p[-head:]=np.conjugate(p[head:0:-1])
        s[-head:]=np.conjugate(s[head:0:-1])
        s[0]=state[head]
        h1,h2=(np.fft.ifft(z,axis=0).real*grid for z in (p,s))
        h1p,h2p=(np.fft.ifft(derivative*z,axis=0).real*grid for z in (p,s))
        inside=np.fft.ifft(inverse*np.fft.fft(op["inner1"]*h1+op["inner2"]*h2,axis=0),axis=0).real
        f=op["d"]*h1p+op["speed12"]*h2p+op["l11"]*h1+op["l12"]*h2+op["nonlocal1"]*inside+op["mean1"]*state[head]
        g=op["d"]*h2p+op["speed21"]*h1p+op["l21"]*h1+op["l22"]*h2+op["nonlocal2"]*inside+op["mean2"]*state[head]
        f,g=(np.fft.fft(z,axis=0)/grid for z in (f,g))
        return np.vstack((-np.sqrt(2)*f[1:head+1].imag,g[:1].real,np.sqrt(2)*g[1:head+1].real))
    return raw


def trial(c,tc,op,lo,hi,right,constant_on_root):
    h=float(lo-hi)
    np=c.np
    if constant_on_root:
        left=right.copy()
        slope_l=slope_r=np.zeros_like(right)
    else:
        left_rhs,mid_rhs,right_rhs=(proposal_rhs(c,tc,op,t) for t in (-1.,0.,1.))
        slope_r=right_rhs(right)
        k2=mid_rhs(right+h*slope_r/2)
        k3=mid_rhs(right+h*k2/2)
        k4=left_rhs(right+h*k3)
        left=right+(h/6)*(slope_r+2*k2+2*k3+k4)
        slope_l=left_rhs(left)
    require(np.all(np.isfinite(left)) and np.all(np.isfinite(slope_l)) and np.all(np.isfinite(slope_r)),
            "all finite proposal columns")
    # These full binary64 endpoints are exact dyadics. The cubic has the exact
    # same joint endpoint as its neighbour, irrespective of derivative rounding.
    y0,y1=c.Box(left),c.Box(right)
    a0,a1=c.box(hi-lo)*c.Box(slope_l),c.box(hi-lo)*c.Box(slope_r)
    cs=[y0,a0,3*(y1-y0)-2*a0-a1,-2*(y1-y0)+a0+a1]
    cs=c.affine_polynomial(cs,F(1,2),F(1,2))
    fields=tc.reflection_polynomial(c,cs)
    return left,fields




LABELS=("u_sin4","v_cos4","u_sin8","v_cos8","v_mean")
INDEX=(0,97,1,98,96)
OWN=S+"fourfold_codazzi_finite_negative_root_five_columns.py"
WF=".github/workflows/visible-exact-r150-finite-negative-five-columns.yml"
CONTRACT=NOTES+"2026-11-29-R150-finite-five-physical-negative-root-columns.md"
RULES={"README.md":"99c5ad8d06e939e6cfbbab1afdeffa5463f15f18",
       TOP+"/README.md":"7e2b93d66ee7dc61b0962cd6f2545dceb01daf12"}
def emit(k,v):
    print(k,canonical(v).decode().rstrip(),flush=True)
def record(x):return [float(v).hex() for v in x]
def packet(raw):
    z=gzip.compress(raw,compresslevel=3,mtime=0)
    return {"bytes":len(raw),"sha256":sha(raw),"gzip_sha256":sha(z),"base64":base64.b64encode(z).decode("ascii")}
def ranges(c,tc,pair,root,weights):
    np=c.np
    costs=c.Box(0.)
    for p in pair:
        ell=c.legendre_coefficients(p.Fourier())
        sq=tc._square(c,ell.real)+tc._square(c,ell.imag)
        values=c.Box(0.)
        for j in range(sq.lo.shape[1]):
            t=c.reduce_box(sq[:,j,:]*weights[:,None],axis=0)
            values=values+t*c.box(F(1,2*j+1))
        inflation=(c.exact(1+16*p.error_degree**2).log()/6).exp() if root else c.arb(1)
        upper=c.add_upper(c.sqrt_upper(c.upper(values)),c.mul_upper(p.error,c.arb_box(inflation)))
        costs=c.add_upper(costs,c.mul_upper(upper,upper))
    return c.sqrt_upper(costs)
def window(c,root):
    if not root:return c.Box(c.np.ones(len(c.modes)))
    vals=[c.arb_box((c.exact(1+16*int(j)**2).log()/3).exp()) for j in c.modes]
    return c.Box(c.np.array([float(w.lo) for w in vals]),c.np.array([float(w.hi) for w in vals]))
def signed_densities(c,angular,waist):
    np=c.np
    q,ng=angular.waist_q_ng
    q,b=c.arb_box(q),c.arb_box(ng/(2*q).sqrt())
    mode=c.Box((4*np.arange(1,97,dtype=float))[:,None])
    odd,even,mean=c.Box(waist[:96]),c.Box(waist[97:]),c.Box(waist[96])
    arrays=[]
    for sign in (1,-1):
        for field in (-b*odd/mode,sign*b*q*even/mode,sign*b*q*mean):
            arrays.append(np.ascontiguousarray(np.stack((field.lo,field.hi)),dtype="<f8").tobytes())
    return {"order":"for plus then minus: normalized primitive cosine96x5, sine96x5, independent mean5; each whole lower then whole upper f64le",
            "centre_intervals":packet(b"".join(arrays)),"q":record([q.lo,q.hi]),"ng":record([c.arb_box(ng).lo,c.arb_box(ng).hi])}
def frobenius(c,mat):
    return c.sqrt_upper(c.upper(c.reduce_box(c.reduce_box(c.absolute(mat)*c.absolute(mat),axis=0),axis=0)))
def minor(c,waist,err):
    np=c.np
    m=waist[list(INDEX),:]
    try:inv=np.linalg.inv(m)
    except np.linalg.LinAlgError:return {"passed":False,"reason":"singular proposed centre"}
    if not np.all(np.isfinite(inv)):return {"passed":False,"reason":"nonfinite proposed inverse"}
    n=len(INDEX)
    terms=c.Box(np.eye(n))
    for j in range(n):terms=terms-c.Box(inv[:,j,None])*c.Box(m[None,j,:])
    B=frobenius(c,c.Box(inv))
    noise=c.sqrt_upper(c.upper(c.reduce_box(err*err,axis=0)))
    rho=c.add_upper(frobenius(c,terms),c.mul_upper(B,noise))
    out={"passed":bool(float(rho.hi)<1),"rho":float(rho.hi).hex(),"B_frobenius":float(B.hi).hex(),
         "inverse_proposal_f64le":packet(np.ascontiguousarray(inv,dtype="<f8").tobytes())}
    if out["passed"]:
        lower=(c.Box(1.)-rho)/B
        out["true_five_minor_sigma_lower"]=float(lower.lo).hex()
    return out

def main():
    import signal
    parser=argparse.ArgumentParser()
    parser.add_argument("--repo",required=True,type=Path)
    parser.add_argument("--original",required=True,type=Path)
    args=parser.parse_args();tree,old=args.repo.resolve(),args.original.resolve()
    require(os.environ.get("GITHUB_ACTIONS")=="true" and os.environ.get("GITHUB_REPOSITORY")=="Rogerhu12/math-research-public"
            and os.environ.get("GITHUB_RUN_ATTEMPT")=="1","first attempt on authorized repository")
    require(platform.python_version()=="3.12.14" and version("numpy")=="2.3.5" and version("python-flint")=="0.9.0"
        and os.environ.get("OPENBLAS_CORETYPE")=="Haswell"
        and all(os.environ.get(k)=="1" for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS")),
        "original native runtime")
    event=os.environ["GITHUB_SHA"];checks=dict(RULES)
    for k in (OWN,WF,CONTRACT):checks[k]=sub("rev-parse",event+":"+k,cwd=tree).strip()
    halted=threading.Event();stop=threading.Event()
    def check():
        before=sub("rev-parse","HEAD",cwd=tree).strip()
        sub("pull","--rebase","origin","main",cwd=tree)
        after=sub("rev-parse","HEAD",cwd=tree).strip()
        actual={k:sub("rev-parse",after+":"+k,cwd=tree).strip() for k in checks}
        emit("R150_FIVE_RULES",{"before":before,"after":after,"whole_blobs":actual})
        require(actual==checks and Path(__file__).resolve().read_bytes()==sub("show",event+":"+OWN,cwd=tree,bin=True),
            "current governing instructions and running source")
    check()
    def watch():
        while not stop.wait(1800):
            try:check()
            except BaseException:
                halted.set()
                traceback.print_exc()
                os.kill(os.getpid(),signal.SIGUSR1)
                return
    def interrupt(*unused):
        raise InterruptedError("preserve already logged completed rows")
    signal.signal(signal.SIGUSR1,interrupt)
    signal.signal(signal.SIGTERM,interrupt)
    threading.Thread(target=watch,daemon=True).start()
    try:
        flags=Path("/proc/cpuinfo").read_text().split("\n\n",1)[0].splitlines()
        cpu=next((line.split(":",1)[1].split() for line in flags if line.startswith("flags")),[])
        require({"avx512f","avx512dq","avx512bw","avx512vl"}.issubset(cpu),
            "original SkylakeX necessary input restoration unavailable on this runner; zero scientific cells")
        inputs,tmp,m,roles,admitted=previous_inputs(old)
        import numpy as np
        import flint
        flint.ctx.prec=320
        c,tc,positive,np_math,helper,base,direction,offs,rows,read,chosen,ident=make_context(np,flint,inputs,tmp,m,roles,admitted)
        require(tuple((tc.HEAD,tc.GRID,tc.DIMENSION,tc.MAX_RESIDUAL_DEGREE))==(96,1024,193,288),"same real basis")
        weights=[window(c,False),window(c,True)]
        angular=Angular(c,tc)
        right=np.zeros((193,len(LABELS)),dtype="<f8")
        right[list(INDEX),np.arange(len(INDEX))]=1.
        initial=right.copy()
        chain=bytes(32)
        total=[c.Box(np.zeros(len(LABELS))),c.Box(np.zeros(len(LABELS)))]
        emit("R150_FIVE_INPUT",{"whole_historical_commit":OLD,"manifest":MAN_SHA,"184_32":ident,"negative_cells":len(chosen),
            "labels":LABELS,"root_coordinates":INDEX,"source_sha256":sha(Path(__file__).read_bytes()),"no_historical_target_calls":True})
        for count,(row,piece,lo,hi) in enumerate(reversed(chosen),1):
            require(not halted.is_set() and (hi<=helper.NEGATIVE_CUT or lo>=helper.NEGATIVE_CUT)
                and (hi<=helper.ROOT[0] or lo>=helper.ROOT[0]),"entire strict and uncertain-root seams")
            bracket=(lo>=helper.ROOT[0]);root=(lo>=helper.NEGATIVE_CUT)
            if bracket:require(np.array_equal(right,initial),"same five exact data on whole uncertain bracket")
            op=angular.coeffs(positive,helper,base,direction,offs,rows[row],piece,lo,hi,read)
            left,h=trial(c,tc,op,lo,hi,right,bracket)
            applied=angular.apply(op,h)
            deriv=tuple(x.radial_derivative(c.exact(2/(hi-lo))) for x in h)
            residual=tuple(angular.add(p,x,-d) for p,x,d in zip((-1,1),applied,deriv))
            require(all(x.degree<=288 for x in residual),"whole true finite-support residual")
            local=c.mul_upper(c.box(hi-lo),ranges(c,tc,residual,root,weights[root]))
            total[root]=c.add_upper(total[root],local)
            raw=canonical({"ordinal":count,"cell":[row,piece,str(lo),str(hi)],"window":"root" if root else "strict",
                "individual_L1_upper":record(local.hi),"strict_prefix":record(total[0].hi),"root_prefix":record(total[1].hi),
                "left_193x5_f64le_base64":base64.b64encode(np.ascontiguousarray(left,dtype="<f8").tobytes()).decode("ascii")})
            chain=hashlib.sha256(chain+hashlib.sha256(raw).digest()).digest()
            emit("R150_FIVE_COMPLETE_ROW",{"ordinal":count,"chain":chain.hex(),"full":packet(raw)})
            right=left
        err=c.mul_upper(c.box(F("8.22")),c.add_upper(total[0],c.mul_upper(c.box(F("6.531704")),total[1])))
        final={"complete":True,"all_closed_cells":len(chosen),"chain":chain.hex(),"source_order":LABELS,"waist_raw_order":"normalized odd1:96, independent even mean, even1:96",
            "signed_waist_193x5_f64le":packet(np.ascontiguousarray(right,dtype="<f8").tobytes()),"full_infinite_raw_waist_radius":record(err.hi),
            "x_Theta_TinvTheta_each_physical_mean":{k:record(c.mul_upper(err,c.box(F(v))).hi) for k,v in
                {"x":".251","x_high":".025","Theta":".456","TinvTheta":".457","each_mean":".681"}.items()},
            "same_signed_old_circle_density_centres":signed_densities(c,angular,right),
            "actual_same_root_to_waist_five_coordinate_minor":minor(c,right,err),"zero_original_scientific_recomputations":True}
        payload=canonical(final);emit("R150_FIVE_TERMINAL",{"actual_sha256":sha(payload),"actual":final})
    finally:
        stop.set()
if __name__=="__main__":
    main()
