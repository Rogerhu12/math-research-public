"""Continue only the two unfinished original R1511 b12 budgets.
The two b10 cases have already completed and are deliberately not executed.
This wrapper replaces cancellation-prone evaluations by the same real
six-uniform rounded trapezoid and logistic blend; every physical parameter,
seed, bound, optimizer limit, ODE method and tolerance remains frozen.
Numerical execution is restricted to native Actions.
"""
import builtins,hashlib,json,math,os,time
from decimal import Decimal,localcontext
from pathlib import Path
import numpy as np
PARENT=Path(__file__).with_name("actual_r1511_outer.py")
raw=PARENT.read_bytes()
assert len(raw)==14032
assert hashlib.sha1(b"blob 14032\0"+raw).hexdigest()=="0a70e12a293c8ae62aef4a8cd343c671a1e160f9"
marker='\ncase=os.environ.get("SCIENCE_INPUT","n4-b10")'
text=raw.decode()
assert text.count(marker)==1
prefix=text.split(marker)[0]
anchor='                cache.update(key=key,res=res,jac=jac,sol=sols)\n'
assert prefix.count(anchor)==1
prefix=prefix.replace(anchor,anchor+'                _checkpoint_eval(alpha,res,jac,word,seed)\n')
anchor2='    for word,seed in enumerate(seeds):\n'
assert prefix.count(anchor2)==1
prefix=prefix.replace(anchor2,anchor2+'        if word not in _active_words: continue\n')
ns={"__file__":str(PARENT),"__name__":"r1511_original_continuation"}
exec(compile(prefix,str(PARENT)+"[unchanged-budget-with-checkpoints]","exec"),ns)
original_hump=ns["hump"]
original_step=ns["step"]
OUT=ns["OUT"]
active_words=tuple(int(x) for x in os.environ.get("ORIGINAL_WORDS","0,1,2").split(","))
assert len(set(active_words))==len(active_words) and set(active_words)<=set(range(3))
ns["_active_words"]=active_words
case=os.environ.get("SCIENCE_INPUT","")
assert case in ("n3-b12","n4-b12")
n0=int(case.split("-")[0][1:])
base=1e-12
evals={}
def atomic_json(name,data):
    p=OUT/name
    tmp=p.with_suffix(p.suffix+".tmp")
    tmp.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")
    tmp.replace(p)
def checkpoint_eval(alpha,res,jac,word,seed):
    count=evals.get(word,0)+1
    evals[word]=count
    rec=dict(case=case,word=word,original_seed=seed,evaluation=count,
             alpha=alpha.tolist(),residual=res.tolist(),jacobian=jac.tolist(),
             wall_seconds=time.perf_counter()-ns["START"],
             scope="Checkpoint of an unfinished original word, not a returned optimizer result.")
    atomic_json("word%d-latest-evaluation.json"%word,rec)
    if count==1 or count%20==0:
        builtins.print("ORIGINAL_EVALUATION",json.dumps({k:rec[k] for k in
            ("case","word","evaluation","alpha","residual","wall_seconds")}),flush=True)
ns["_checkpoint_eval"]=checkpoint_eval

STABLE_DEFINITIONS=r'''
def stable_step_pair(x):
    x=np.asarray(x,float)
    s=np.zeros_like(x);c=np.ones_like(x);ds=np.zeros_like(x)
    s[x>=1]=1;c[x>=1]=0
    good=(x>0)&(x<1)
    t=x[good]
    a=-1/t+1/(1-t)
    u=np.exp(-np.abs(a))
    den=1+u
    s[good]=np.where(a>=0,1/den,u/den)
    c[good]=np.where(a>=0,u/den,1/den)
    ds[good]=(u/(den*den))*(1/t**2+1/(1-t)**2)
    return s,c,ds

def step(x):
    s,c,ds=stable_step_pair(x)
    return s,ds

def rounded_relu(x):
    x=np.asarray(x,float)
    ax=np.abs(x)
    # Evaluate only the negative half of the six-uniform convolution.
    # R(x)=x+R(-x), R'(x)=1-R'(-x) for x>=0.
    z=3*np.maximum(DELTA-ax,0)/DELTA
    vv=np.zeros_like(z);dd=np.zeros_like(z)
    for k in range(3):
        t=np.maximum(z-k,0)
        vv+=(-1)**k*math.comb(6,k)*t**7
        dd+=(-1)**k*math.comb(6,k)*t**6
    negative=(DELTA/3)*vv/math.factorial(7)
    negative_d=dd/math.factorial(6)
    return np.where(x>=0,x+negative,negative),np.where(x>=0,1-negative_d,negative_d)

def hump(r):
    r=np.asarray(r,float)
    val=np.zeros_like(r);der=np.zeros_like(r)
    c1=.615;c2=.615+.96/2.68
    c3=1.403-.96/2.68;c4=1.403
    # These are the four exact real corners 123/200,123/200+24/67,
    # 1403/1000-24/67,1403/1000. Values near a zero are never
    # obtained by subtracting plateau-sized terms.
    left=r<=(c1+c4)/2
    edge=np.where(left,r-c1,c4-r)
    upper=np.where(left,c2-r,r-c3)
    slope=np.where(left,1.,-1.)
    low=edge<DELTA
    peak=(~low)&(upper<DELTA)
    linear=(~low)&(~peak)
    v,d=rounded_relu(edge[low])
    val[low]=2.68*v;der[low]=slope[low]*2.68*d
    val[linear]=2.68*edge[linear];der[linear]=slope[linear]*2.68
    v,d=rounded_relu(upper[peak])
    val[peak]=.96-2.68*v;der[peak]=slope[peak]*2.68*d
    return val,der

def stable_profile_values(self,r,alpha=None):
    r=np.atleast_1d(r).astype(float)
    h,hd=hump(r)
    s,c,sd=stable_step_pair((r-.601)/.008);sd/=.008
    clipped=np.minimum(r,.609)
    _,w0,k0,n0,nd0=core(clipped)
    nu=c*n0+s*self.base+h
    nud=c*nd0+sd*(self.base-n0)+hd
    assert np.all(nu>0) and np.all(nu<1)
    lw=np.log(nu)-.5*np.log1p(-nu*nu)
    k=nud/(nu*(1-nu*nu))
    t,tc,td=stable_step_pair((r-(1.403+DELTA))/(RT-(1.403+DELTA)))
    td/=RT-(1.403+DELTA)
    n=self.L/(R-r)
    el,ed=self.ell(n)
    lw+=t*el
    k+=td*el+t*ed*n*n/self.L
    if alpha is not None:
        b,d=bumps(r);lw+=b@alpha;k+=d@alpha
    w=np.exp(np.maximum(lw,-745))
    return w,k
Profile.values=stable_profile_values
'''
exec(compile(STABLE_DEFINITIONS,"same-physical-profile-stable-evaluation","exec"),ns)

def audit():
    # Independent 90-digit evaluation of the original defining convolution,
    # at fixed nodes including the two rounded zeros and both plateau corners.
    with localcontext() as ctx:
        ctx.prec=90
        D=Decimal
        delta=D("0.0002");slope=D("2.68");height=D(".96")
        corners=[D(".615"),D(".615")+height/slope,
                 D("1.403")-height/slope,D("1.403")]
        def rr(x):
            if x<=-delta:return D(0),D(0)
            if x>=delta:return x,D(1)
            z=3*(x+delta)/delta
            v=d=D(0)
            for j in range(7):
                t=max(z-j,D(0));coef=D((-1)**j*math.comb(6,j))
                v+=coef*t**7;d+=coef*t**6
            return (delta/3)*v/D(math.factorial(7)),d/D(math.factorial(6))
        nodes=[]
        offsets=[D(-2),D(-1),D("-.9"),D("-.5"),D(0),D(".5"),D(".9"),D(1),D(2)]
        for power in range(1,13):
            u=D(10)**(-power)
            offsets.extend([-1+u,1-u,-u,u])
        for corner in corners:
            nodes.extend(float(corner+delta*u) for u in offsets)
        r=np.unique(np.array(nodes,float))
        truev=[];trued=[]
        for rf in r:
            q=D.from_float(float(rf));v=d=D(0)
            for coefficient,corner in zip([1,-1,-1,1],corners):
                a,b=rr(q-corner);v+=slope*coefficient*a;d+=slope*coefficient*b
            truev.append(float(v));trued.append(float(d))
        truev=np.array(truev);trued=np.array(trued)
        goodv,goodd=ns["hump"](r)
        oldv,oldd=original_hump(r)
        denom=1e-12+np.abs(truev)
        exactk=trued/((1e-12+truev)*(1-(1e-12+truev)**2))
        goodk=goodd/((1e-12+goodv)*(1-(1e-12+goodv)**2))
        oldk=oldd/((1e-12+oldv)*(1-(1e-12+oldv)**2))
        rec=dict(nodes=len(r),precision_decimal_digits=90,
            stable_value_absolute=float(np.max(np.abs(goodv-truev))),
            stable_value_relative_to_b12=float(np.max(np.abs(goodv-truev)/denom)),
            stable_derivative_absolute=float(np.max(np.abs(goodd-trued))),
            stable_log_derivative_scaled=float(np.max(np.abs(goodk-exactk)/(1+np.abs(exactk)))),
            original_value_relative_to_b12=float(np.max(np.abs(oldv-truev)/denom)),
            original_log_derivative_scaled=float(np.max(np.abs(oldk-exactk)/(1+np.abs(exactk)))))
        assert rec["stable_value_relative_to_b12"]<2e-8,rec
        assert rec["stable_log_derivative_scaled"]<2e-7,rec
        x=np.array(sorted(set([0.,1.,.5]+[a for p in range(1,14) for a in
            (10.**(-p),1-10.**(-p))]+[.97,.975,.98,.985,.99,.995,.998,.999])),float)
        ss,cc,dd=ns["stable_step_pair"](x)
        oldss,olddd=original_step(x)
        cv=[];dv=[]
        for xf in x:
            if xf<=0:cv.append(1.);dv.append(0.);continue
            if xf>=1:cv.append(0.);dv.append(0.);continue
            t=D.from_float(float(xf));aa=-1/t+1/(1-t)
            u=(-abs(aa)).exp() if abs(aa)<10000 else D(0)
            den=1+u
            cv.append(float(u/den if aa>=0 else 1/den))
            dv.append(float(u/(den*den)*(1/t**2+1/(1-t)**2)))
        cv=np.array(cv);dv=np.array(dv)
        scale=np.maximum(cv,1e-300);dscale=np.maximum(dv,1e-300)
        rec["blend"]=dict(nodes=len(x),
            stable_complement_scaled=float(np.max(np.abs(cc-cv)/scale)),
            stable_derivative_scaled=float(np.max(np.abs(dd-dv)/dscale)),
            original_complement_scaled=float(np.max(np.abs((1-oldss)-cv)/scale)),
            original_derivative_scaled=float(np.max(np.abs(olddd-dv)/dscale)))
        assert rec["blend"]["stable_complement_scaled"]<2e-10,rec
        assert rec["blend"]["stable_derivative_scaled"]<2e-10,rec
    atomic_json("stable-evaluation-audit.json",rec)
    builtins.print("STABLE_EVALUATION_AUDIT",json.dumps(rec),flush=True)
    return rec

progress_count=0
original_natural=ns["Profile"].natural
original_propagate=ns["Profile"].propagate
def trace_record(record,display=False):
    record["wall_seconds"]=time.perf_counter()-ns["START"]
    with (OUT/"all-original-stage-checkpoints.jsonl").open("a") as fp:
        fp.write(json.dumps(record,allow_nan=False)+"\n")
    if display:builtins.print("ORIGINAL_STAGE",json.dumps(record),flush=True)
def natural(self,j,cut):
    trace_record(dict(stage="natural_start",j=j,cut=cut),True)
    sol=original_natural(self,j,cut)
    trace_record(dict(stage="natural_return",j=j,cut=cut,nfev=int(sol.nfev),
        end=sol.y[:,-1].tolist()),True)
    return sol
def propagate(self,j,start,end,initial,alpha=None,sens=False,dense=False):
    global progress_count
    progress_count+=1;number=progress_count
    show=number<=8 or number%20==0
    trace_record(dict(stage="propagate_start",number=number,j=j,start=start,end=end,sens=sens),show)
    sol=original_propagate(self,j,start,end,initial,alpha,sens,dense)
    trace_record(dict(stage="propagate_return",number=number,j=j,nfev=int(sol.nfev),
        end=sol.y[:,-1].tolist()),show)
    return sol
ns["Profile"].natural=natural
ns["Profile"].propagate=propagate
finished=[]
def checkpoint_print(*args,**kwargs):
    if args and args[0] in ("ACTUAL_WORD","ACTUAL_WORD_FAILURE"):
        finished.append(json.loads(args[1]))
        atomic_json("completed-original-words.json",finished)
    return builtins.print(*args,**kwargs)
ns["print"]=checkpoint_print
report=dict(input=case,original_words=list(active_words),
    parent_source_blob="0a70e12a293c8ae62aef4a8cd343c671a1e160f9",
    parent_source_sha256=hashlib.sha256(raw).hexdigest(),
    continuation_source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    original_interruption=dict(run=48476900892,jobs={"n3-b12":148914582204,"n4-b12":148914581491},
        reason="Original 85 minute runner limit; neither b12 job returned a complete seed.",
        original_artifacts={"n3-b12":16374155379,"n4-b12":16372769173},
        original_artifact_sha256="48eb2610dc8270761747fc72b866a4c05a966ee3e351c632b094697ec1123fe0"),
    frozen_core=dict(A=ns["A"],a=ns["AA"],T=ns["T"],q_fraction=.25,
        right_physical_radius=.6,physical_slope_scale=.48,left_normalized_slope=.25,
        lambda_value=ns["lam"],left_physical_radius=float(.6*ns["left"][0]),right_q=ns["qright"]),
    changed_evaluation="Symmetric negative-half six-uniform convolution; four stable local trapezoid pieces; logistic complementary weight and derivative evaluated directly. This is an algebraically equivalent evaluation of the intended real profile, not a claim to replay cancellation-corrupted floating-point steps.",
    unchanged_budget="n3-b12 and n4-b12 only; all three original seeds, bounds [-10,10], max_nfev=100, original DOP853 tolerances and max_step, original complete original-word diagnostics.",
    scope="Two low modes and finite first fields only; no completed nonlinear cap, closed tube or full metric movie claimed.")
try:
    report["evaluation_audit"]=audit()
    report["result"]=ns["run_case"](n0,base)
except Exception as exc:
    report["natural_failure"]=dict(type=type(exc).__name__,message=str(exc))
    raise
finally:
    report["wall_seconds"]=time.perf_counter()-ns["START"]
    report["completed_words"]=len(finished)
    path=OUT/"complete-original-continuation-return.json"
    atomic_json(path.name,report)
    builtins.print("ORIGINAL_CONTINUATION_RECEIPT",json.dumps(dict(
        bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        completed_words=len(finished),wall_seconds=report["wall_seconds"])),flush=True)
