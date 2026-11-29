"""All 128 common physical waist columns, with exact selected root, exterior and high-output accounts.

The untrusted Cayley graph is constructed with a cheap full reflected Galerkin
proposal.  Only the a posteriori whole-operator tests give mathematical bounds.
"""
from __future__ import annotations
import argparse, base64, hashlib, importlib.util, json, math, os, platform
import signal, sys, threading, traceback
from fractions import Fraction as F
from importlib.metadata import version
from pathlib import Path

TOP="topics/visible-flex-exact-nearby"
BASE=TOP+"/scripts/fourfold_codazzi_finite_negative_root_five_columns.py"
BASE_SHA="bd7caf54ae1b6ed219fa5e6dba6b5629005ae64ece1e3e4ca7b39e0394819e8a"
OWN=TOP+"/scripts/fourfold_codazzi_finite_whole_cayley_waist.py"
WF=".github/workflows/visible-exact-r150-finite-whole-cayley-waist.yml"
CONTRACT=TOP+"/notes/2026-11-29-R150-finite-whole-cayley-waist-contract.md"
N=128
BATCH=4

def require(ok,message):
    if not ok:raise ValueError(message)

def load_base(tree):
    p=tree/BASE
    require(hashlib.sha256(p.read_bytes()).hexdigest()==BASE_SHA,"fresh worker's exact certified algebra/input source")
    sp=importlib.util.spec_from_file_location("_cayley_physical",p)
    mod=importlib.util.module_from_spec(sp);sys.modules[sp.name]=mod;sp.loader.exec_module(mod)
    return mod

def reflect(c,tc,coeffs):
    cols=coeffs[0].lo.shape[1]
    z=c.zeros((tc.GRID,len(coeffs),cols));w=c.zeros((tc.GRID,len(coeffs),cols))
    for k,rows in enumerate(coeffs):
        w[0,k]=c.CBox(rows[N])
        odd,even=c.sqrt_half*rows[:N],c.sqrt_half*rows[N+1:]
        z[1:N+1,k],z[-N:,k]=c.CBox(0.,-odd),c.CBox(0.,odd[::-1])
        w[1:N+1,k],w[-N:,k]=c.CBox(even),c.CBox(even[::-1])
    return tuple(tc.BatchRadialFourier.from_fourier(c,v,N,0.,0) for v in (z,w))

class Nominal:
    """Unvalidated midpoint of the original scalar jets and entire repaired base; no scientific conclusion uses its accuracy."""
    grid=512
    def __init__(self,np,rows,base,offs,helper,read):
        self.np,self.base=np,base
        self.alpha=float(helper.ALPHA)
        self.offset=(offs["base"]["lower"]+offs["base"]["upper"])/2
        self.nodes=base["radial_nodes"]
        self.center=np.zeros(len(rows));self.scalar=np.zeros((len(rows),4,3))
        self.k=4*np.arange(1,N+1)
        self.signs=np.fft.fftfreq(self.grid)*self.grid
        self.der=4j*self.signs[:,None];self.inv=np.zeros_like(self.der)
        self.inv[1:]=1/self.der[1:];self.inv[self.grid//2]=0.
        g=2*np.pi*np.arange(self.grid)/self.grid
        self.sin=np.sin(np.arange(1,33)[:,None]*g)
        self.cos=np.cos(np.arange(1,33)[:,None]*g)
        for j,row in enumerate(rows):
            aa,bb=map(F,row["interval"]);self.center[j]=float((aa+bb)/2)
            for ix,key in enumerate(("beta","K","gamma","s")):
                self.scalar[j,ix]=[float(read(row["intrinsic_midpoint_jets"][key+(str(k) if k else "")]).mid())/math.factorial(k) for k in range(3)]
    def fields(self,piece,row,r):
        np=self.np
        z=r-self.center[row]
        be,K,ga,s=self.scalar[row]@np.array([1.,z,z*z])
        dr=r-self.nodes[piece]
        co=self.base["piece_coefficients"][:,piece,:]
        state=self.alpha*(((co[0]*dr+co[1])*dr+co[2])*dr+co[3])+self.offset[piece]
        u=state[:32]@self.sin;v=state[33:]@self.cos+(s+state[32]);m=s+state[32]
        up=(4*np.arange(1,33)*state[:32])@self.cos
        vp=-(4*np.arange(1,33)*state[33:])@self.sin
        S=u*u+K*v*v
        d=-be*np.fft.ifft(self.inv[:,0]*np.fft.fft(S)).real
        return dict(d=d,speed12=np.broadcast_to(ga*m*K,d.shape),speed21=np.broadcast_to(-ga*m,d.shape),
            l11=-be*(1+3*u*u+K*v*v),l12=-2*be*K*u*v,l21=-2*be*u*v,
            l22=be*(1-u*u-3*K*v*v),inner1=u,inner2=K*v,
            nonlocal1=-2*be*up,nonlocal2=-2*be*vp,mean1=ga*K*vp,mean2=-ga*up)
    def action(self,op,h):
        np=self.np;g=self.grid
        u,v=(np.zeros((g,h.shape[1]),dtype=np.complex128) for _ in (0,1))
        u[1:N+1]=-1j*np.sqrt(.5)*h[:N];v[1:N+1]=np.sqrt(.5)*h[N+1:]
        u[-N:]=np.conj(u[N:0:-1]);v[-N:]=np.conj(v[N:0:-1]);v[0]=h[N]
        u0,v0,up,vp=(np.fft.ifft(z,axis=0).real*g for z in (u,v,self.der*u,self.der*v))
        p={name:x[:,None] for name,x in op.items()}
        it=np.fft.ifft(self.inv*np.fft.fft(p["inner1"]*u0+p["inner2"]*v0,axis=0),axis=0).real
        f=p["d"]*up+p["speed12"]*vp+p["l11"]*u0+p["l12"]*v0+p["nonlocal1"]*it+p["mean1"]*h[N]
        q=p["d"]*vp+p["speed21"]*up+p["l21"]*u0+p["l22"]*v0+p["nonlocal2"]*it+p["mean2"]*h[N]
        f,q=(np.fft.fft(z,axis=0)/g for z in (f,q))
        return np.vstack((-np.sqrt(2)*f[1:N+1].imag,q[:1].real,np.sqrt(2)*q[1:N+1].real))
    def matrix(self,piece,row,r):
        """Real multiplication matrices by exact signed convolution pattern of the nominal polynomials."""
        np=self.np
        a=self.fields(piece,row,r)
        a={k:np.fft.fft(v)/self.grid for k,v in a.items()}
        def mult(name,sin_in,sin_out,maximum_in,maximum_out):
            i=np.arange(int(sin_out),maximum_out+1)[:,None]
            j=np.arange(int(sin_in),maximum_in+1)[None,:]
            source=a[name]
            if sin_in:
                v=(-1j/np.sqrt(2))*(source[(i-j)%self.grid]-source[(i+j)%self.grid])
            else:
                v=(source[(i-j)%self.grid]+source[(i+j)%self.grid])/np.sqrt(2)
                v[:,0]=source[i[:,0]%self.grid]
            if sin_out:return -np.sqrt(2)*v.imag
            out=np.sqrt(2)*v.real;out[0]=v[0].real
            return out
        D=np.zeros((N+1,N));D[1:]=np.diag(self.k)
        C=-D.T
        K=N+32
        U=mult("inner1",True,False,N,K)[1:]/(4*np.arange(1,K+1)[:,None])
        V=mult("inner2",False,False,N,K)[1:]/(4*np.arange(1,K+1)[:,None])
        F=mult("nonlocal1",True,True,K,N);G=mult("nonlocal2",True,False,K,N)
        A=mult("d",False,True,N,N)@D+mult("l11",True,True,N,N)+F@U
        B=mult("speed12",True,True,N,N)@C+mult("l12",False,True,N,N)+F@V
        L=mult("speed21",False,False,N,N)@D+mult("l21",True,False,N,N)+G@U
        R=mult("d",True,False,N,N)@C+mult("l22",False,False,N,N)+G@V
        B[:,0]+=-np.sqrt(2)*a["mean1"][1:N+1].imag
        R[:,0]+=np.r_[a["mean2"][0].real,np.sqrt(2)*a["mean2"][1:N+1].real]
        return np.block([[A,B],[L,R]])

def cayley_initial(np,p):
    # s=(v-u)/sqrt(2), t=(v+u)/sqrt(2); a graph stores t,z with s=I.
    return np.vstack((np.eye(N)*(1-p)/(1+p),np.zeros((1,N))))

def chart_state(np,chart,s):
    t=chart[:N]@s
    return np.vstack(((t-s)/np.sqrt(2),chart[N:]@s,(s+t)/np.sqrt(2)))

def transport_chart(np,expm,solve,nom,cell,chart):
    row,piece,lo,hi=cell;h=float(hi-lo)
    left,right=float(lo),float(hi)
    def magnus(a,b):
        length=b-a;mid=(a+b)/2;d=length/(2*math.sqrt(3))
        A=nom.matrix(piece,row,mid-d);B=nom.matrix(piece,row,mid+d)
        return expm(-(length/2)*(A+B)+((math.sqrt(3)/12)*length**2)*(A@B-B@A))
    mid=(left+right)/2
    coarse=magnus(left,right)
    fine=magnus(left,mid)@magnus(mid,right)
    P=fine+(fine-coarse)/15
    Z=P@chart_state(np,chart,np.eye(N))
    S=(Z[N+1:]-Z[:N])/np.sqrt(2)
    G=np.vstack(((Z[N+1:]+Z[:N])/np.sqrt(2),Z[N:N+1]))
    inv=solve(S,np.eye(N),check_finite=False)
    new=G@inv
    require(np.isfinite(new).all() and np.isfinite(inv).all(),"finite new common Cayley proposal")
    return new,inv

def exact_root_fields(c,estimate,indices):
    # The definition uses real cube roots. Only enclosing its exact coordinates costs rounding.
    np=c.np
    lower,upper=estimate.copy(),estimate.copy()
    target=np.eye(N)[:,indices]
    lower[N+1:N+97]=target[:96];upper[N+1:N+97]=target[:96]
    for j in range(97,N+1):
        factor=c.arb_box((-c.exact(4*j).log()/3).exp())
        value=factor*(c.Box(estimate[N+j])-c.Box(target[j-1]))
        lower[j-1]=value.lo;upper[j-1]=value.hi
    return c.Box(lower,upper)

def common_positive_graph(b,c,tc,nom,plan,tmp,indices,halt,save):
    np=c.np
    from scipy.linalg import expm,solve
    n=len(plan)
    graph=np.lib.format.open_memmap(tmp/"new-cayley-graphs.npy",mode="w+",dtype="<f8",shape=(n+1,N+1,N))
    links=np.lib.format.open_memmap(tmp/"new-cayley-right-input-links.npy",mode="w+",dtype="<f8",shape=(n,N,N))
    row,piece,_,rr=plan[-1]
    raw=nom.base["piece_coefficients"][:,piece,32]
    dr=float(rr)-nom.nodes[piece]
    z=float(rr)-nom.center[row]
    m=(nom.scalar[row,3]@np.array([1.,z,z*z])+nom.alpha*np.polyval(raw,dr)+nom.offset[piece,32])
    require(m<0,"actual-base terminal mean proposal")
    graph[n]=cayley_initial(np,-1/m)
    cuts=breaks(n);cutset=set(cuts)
    save("positive_chart",n,graph[n])
    jump=np.eye(N);panel_links={};right=n;reverse_hash=hashlib.sha256()
    for j in reversed(range(n)):
        require(not halt.is_set(),"preserve last complete saved reverse panel")
        graph[j],links[j]=transport_chart(np,expm,solve,nom,plan[j],graph[j+1])
        jump=jump@links[j]
        if j in cutset:
            # These two complete arrays, with the already saved right chart, are enough to restart
            # earlier reverse panels and propagate every later anchor after the true root is fixed.
            panel_links[j]=jump.copy()
            save("positive_chart",j,graph[j]);save("positive_forward_panel_link",j,jump)
            desc={"left":j,"right":right,"original_positive_pieces":n,"complete_saved_from":j,
                "chart_sha256":b.sha(np.ascontiguousarray(graph[j],dtype="<f8").tobytes()),
                "panel_link_sha256":b.sha(np.ascontiguousarray(jump,dtype="<f8").tobytes())}
            reverse_hash.update(b.canonical(desc))
            b.emit("R150_CAYLEY_REVERSE_PANEL",dict(desc,prefix_sha256=reverse_hash.hexdigest()))
            jump=np.eye(N);right=j
    b.emit("R150_CAYLEY_REVERSE_COMPLETE",{"panels":len(cuts)-1,"cells":n,"full_prefix_sha256":reverse_hash.hexdigest()})
    root_basis=chart_state(np,graph[0],np.eye(N))
    port=root_basis[N+1:].copy()
    port[96:]-=(4*np.arange(97,N+1))[:,None]**(1/3)*root_basis[96:N]
    coefficients=solve(port,np.eye(N)[:,indices],check_finite=False)
    root=exact_root_fields(c,root_basis@coefficients,indices)
    endpoints=np.zeros((n+1,2*N+1,len(indices)))
    endpoints[0]=(root.lo+root.hi)/2
    save("positive_state",0,endpoints[0])
    for a,z in zip(cuts,cuts[1:]):
        coeff_left=coefficients.copy()
        for j in range(a,z-1):
            coefficients=links[j]@coefficients
            endpoints[j+1]=chart_state(np,graph[j+1],coefficients)
        coefficients=panel_links[a]@coeff_left
        endpoints[z]=chart_state(np,graph[z],coefficients)
        save("positive_state",z,endpoints[z])
    require(np.isfinite(endpoints).all(),"every proposed physical endpoint")
    # Temporary data are not external artifacts. The common graph receipt allows reproduction.
    chain=hashlib.sha256()
    for j in range(n,0,-1):
        chain.update(np.ascontiguousarray(graph[j],dtype="<f8").tobytes())
        chain.update(np.ascontiguousarray(links[j-1],dtype="<f8").tobytes())
    chain.update(np.ascontiguousarray(graph[0],dtype="<f8").tobytes())
    sha=chain.hexdigest()
    del graph,links
    (tmp/"new-cayley-graphs.npy").unlink();(tmp/"new-cayley-right-input-links.npy").unlink()
    return root,endpoints,sha

SPAN=32
def breaks(n):
    return sorted(set(range(0,n+1,SPAN))|{n})

def save_arrays(b,np):
    """Compressed complete arrays in the log; no release, artifact or output commit."""
    import gzip
    whole=hashlib.sha256()
    seen=set()
    def save(role,index,value):
        key=(role,index)
        require(key not in seen,"no duplicate proposal input")
        seen.add(key)
        x=np.ascontiguousarray(value,dtype="<f8")
        raw=x.tobytes();z=gzip.compress(raw,compresslevel=5,mtime=0)
        rec={"role":role,"index":index,"shape":list(x.shape),"bytes":len(raw),"raw_sha256":b.sha(raw),
             "gzip_bytes":len(z),"gzip_sha256":b.sha(z)}
        whole.update(b.canonical(rec));encoded=base64.b64encode(z).decode("ascii")
        cap=24000;count=(len(encoded)+cap-1)//cap
        b.emit("R150_CAYLEY_ARRAY_HEADER",dict(rec,chunks=count))
        for k in range(count):
            print("R150_CAYLEY_ARRAY_CHUNK",role,index,k,count,encoded[cap*k:cap*(k+1)],flush=True)
    return save,whole,seen

def negative_step(np,nom,cell,right):
    from scipy.integrate._ivp.rk import DOP853
    row,piece,lo,hi=cell
    h=float(lo-hi);r=float(hi)
    ks=[]
    for i,x in enumerate(DOP853.C):
        u=right.copy()
        for j in range(i):
            coeff=DOP853.A[i,j]
            if coeff:u+=(h*coeff)*ks[j]
        ks.append(nom.action(nom.fields(piece,row,r+h*x),u))
    left=right.copy()
    for weight,value in zip(DOP853.B,ks):
        if weight:left+=(h*weight)*value
    require(np.isfinite(left).all(),"finite negative proposal on the whole common cell")
    return left

RELAY=TOP+"/scripts/fourfold_codazzi_finite_original_native_input_exchange.py"

def proposal_run(b,tree,old,halt,native_params):
    # The historical admission explicitly precedes import of numerical libraries.
    if native_params is None:
        inputs,tmp,m,roles,admitted=b.previous_inputs(old)
    else:
        desc=json.loads(native_params.read_bytes())
        require(b.sha((tree/RELAY).read_bytes())==desc["source_sha256"],"exact installed native input reader")
        relay=b.module(tree/RELAY,"_cayley_original_native_portable")
        inputs,tmp,m,roles,admitted=relay.admitted_portable(b,old,desc)
    import numpy as np
    import flint
    flint.ctx.prec=320
    c,tc,positive,nu,helper,base,direction,offs,rows,read,chosen,ident=b.make_context(np,flint,inputs,tmp,m,roles,admitted)
    field=b.module(inputs/roles["wss_carrier"]["path"],"_coupled_whole_plan")
    whole=field.partition(helper,rows,base,direction)
    pri=json.loads((inputs/roles["wss_actual"]["path"]).read_bytes())
    raw=b.canonical([[i,k,str(l),str(r)] for i,k,l,r in whole])
    require(len(whole)==7728 and len(raw)==pri["plan"]["bytes"] and b.sha(raw)==pri["plan"]["canonical_sha256"],"original whole plan, before own proposal")
    pos=[x for x in whole if x[2]>=helper.ROOT[1]]
    neg=list(reversed(chosen))
    require(len(pos)+len(neg)==len(whole) and pos[0][2]==neg[0][3]==helper.ROOT[1] and
        neg[0][2]==helper.ROOT[0] and pos[-1][3]==F(25,8) and neg[-1][2]==0,"both sides, same exact root bracket")
    save,whole_hash,seen=save_arrays(b,np)
    indices=np.arange(N)
    b.emit("R150_CAYLEY_INPUT",{"event":os.environ["GITHUB_SHA"],"original":b.OLD,"original_184_32":ident,
        "plan_sha256":b.sha(raw),"pos_strict":len(pos),"negative_including_shared_bracket":len(neg),
        "indices":N,"high_t":"v_j-M^(1/3)u_j, j=97..128","original_stable_zero_after":N,
        "source_sha256":b.sha(Path(__file__).read_bytes()),"original_target_calls":0})
    nom=Nominal(np,rows,base,offs,helper,read)
    # An implementation self-test of two independent nominal representations, not a new PDE certificate.
    for idx in (0,len(pos)//2,len(pos)-1):
        j,k,l,r=pos[idx];t=float((l+r)/2)
        x=np.zeros((2*N+1,4));x[[0,N,N+1,2*N],np.arange(4)]=1.
        ref=nom.action(nom.fields(k,j,t),x)
        delta=np.max(np.abs(nom.matrix(k,j,t)@x-ref))
        require(delta<2e-10*(1+np.max(np.abs(ref))),"nominal generator matrix agrees with original reflected Fourier action")
    root,endpoints,common=common_positive_graph(b,c,tc,nom,pos,tmp,indices,halt,save)
    right=endpoints[0].copy()
    save("root_lower",0,root.lo);save("root_upper",0,root.hi)
    eh=hashlib.sha256()
    for h in endpoints:eh.update(np.ascontiguousarray(h,dtype="<f8").tobytes())
    del endpoints
    save("negative_state",0,right)
    final=set(breaks(len(neg)));nh=hashlib.sha256()
    nh.update(np.ascontiguousarray(right,dtype="<f8").tobytes())
    for j,cell in enumerate(neg,1):
        require(not halt.is_set(),"interrupted before complete proposal")
        if cell[2]<helper.ROOT[0]:right=negative_step(np,nom,cell,right)
        nh.update(np.ascontiguousarray(right,dtype="<f8").tobytes())
        if j in final:save("negative_state",j,right)
    # A proposed preconditioner only. Any future directed gate must include all errors.
    odd=right[:N]
    y=-odd[:96,:96]/(4*np.arange(1,97)[:,None])
    try:inv=np.linalg.inv(y)
    except np.linalg.LinAlgError:inv=None
    if inv is not None and np.isfinite(inv).all():save("low_raw_proposed_left_inverse",0,inv)
    else:inv=None
    out={"complete_input_only":True,"method":"paired normalized Cayley; Richardson-extrapolated two-point Magnus; negative DOP853",
        "group_count":len(seen),"whole_header_chain":whole_hash.hexdigest(),"positive_common_chart_links_sha256":common,
        "full_positive_endpoints_257x128_sha256":eh.hexdigest(),"full_negative_endpoints_257x128_sha256":nh.hexdigest(),
        "positive_breaks":breaks(len(pos)),"negative_breaks":breaks(len(neg)),"event":os.environ["GITHUB_SHA"],
        "actual_finite_inverse_proved":False,"proposed_left_inverse_stored":inv is not None,"original_full_high_gate_proved":False,
        "complete_128_inputs_include_both_crosses":True,"original_selected_projection_and_height_must_be_charged":True,
        "original_source_five_columns_recomputed":False,"source_sha256":b.sha(Path(__file__).read_bytes())}
    b.emit("R150_CAYLEY_PROPOSAL_TERMINAL",{"actual":out,"actual_sha256":b.sha(b.canonical(out))})

def main():
    p=argparse.ArgumentParser();p.add_argument("--repo",type=Path,required=True);p.add_argument("--original",type=Path,required=True)
    p.add_argument("--native-params",type=Path)
    args=p.parse_args();tree,old=args.repo.resolve(),args.original.resolve();b=load_base(tree)
    native=args.native_params.resolve() if args.native_params else None
    require(os.environ.get("GITHUB_ACTIONS")=="true" and os.environ.get("GITHUB_REPOSITORY")=="Rogerhu12/math-research-public"
        and os.environ.get("GITHUB_RUN_ATTEMPT")=="1","one original authorized public attempt")
    require(platform.python_version()=="3.12.14" and version("numpy")=="2.3.5" and version("scipy")=="1.17.0"
        and version("python-flint")=="0.9.0" and os.environ.get("OPENBLAS_CORETYPE")=="Haswell"
        and all(os.environ.get(k)=="1" for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS")),"fixed complete numerical ABI")
    event=os.environ["GITHUB_SHA"];checks=dict(b.RULES)
    frozen=[OWN,BASE,WF,CONTRACT]
    if native:frozen.extend((RELAY,str(native.relative_to(tree))))
    for name in frozen:checks[name]=b.sub("rev-parse",event+":"+name,cwd=tree).strip()
    def check():
        before=b.sub("rev-parse","HEAD",cwd=tree).strip()
        b.sub("pull","--rebase","origin","main",cwd=tree)
        head=b.sub("rev-parse","HEAD",cwd=tree).strip()
        actual={n:b.sub("rev-parse",head+":"+n,cwd=tree).strip() for n in checks}
        b.emit("R150_CAYLEY_RULES",{"before":before,"after":head,"whole_blobs":actual})
        require(actual==checks and Path(__file__).read_bytes()==b.sub("show",event+":"+OWN,cwd=tree,bin=True),"changed governing rules or executing source")
    check();halt=threading.Event();stop=threading.Event()
    def interrupt(*args):raise InterruptedError("preserve complete logged prefix")
    def watch():
        while not stop.wait(1800):
            try:check()
            except BaseException:
                halt.set();traceback.print_exc();os.kill(os.getpid(),signal.SIGUSR1);return
    signal.signal(signal.SIGUSR1,interrupt);signal.signal(signal.SIGTERM,interrupt)
    threading.Thread(target=watch,daemon=True).start()
    try:
        lines=Path("/proc/cpuinfo").read_text().split("\n\n",1)[0].splitlines()
        flags=next((l.split(":",1)[1].split() for l in lines if l.startswith("flags")),[])
        if native is None:
            require({"avx512f","avx512dq","avx512bw","avx512vl"}.issubset(flags),"genuine historical SkylakeX restore required; no scientific cells")
        else:
            require({"avx2","fma"}.issubset(flags),"Haswell scientific kernel, whole original received native inputs")
        proposal_run(b,tree,old,halt,native);check()
    finally:stop.set()
if __name__=="__main__":main()
