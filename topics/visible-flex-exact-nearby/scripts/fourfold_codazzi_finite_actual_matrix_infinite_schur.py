"""Signed finite Schur form plus a proved true infinite-tail form on the physical positive body."""
import argparse
import base64
import hashlib
import gzip
import json
import math
import os
from fractions import Fraction as F
from pathlib import Path
import sys
import subprocess
import time
import threading
import tempfile

import fourfold_codazzi_finite_signed_low193_energy as old
import fourfold_codazzi_finite_signed_unbounded_positive_energy as base
import fourfold_codazzi_finite_positive_mean_and_trace_gauge as exact

N = 65
BANDS = (1, 2, 5, 9, 17, 25, 33, 49)
LAM = (32, 128, 512)
SHARDS = 12
RATIOS = (F(1,2),F(1),F(3,2),F(7,4),F(31,16))
C = F(1,512)
ORDER = tuple((c,j) for j in range(1,129) for c in range(2))
LOW = 128


def upper(rec,k):
    return exact.up(base.interval(rec[k])[1])


def row_constants(row):
    lo,hi = map(F,row["interval"])
    r = row["complete_delta_bounds"]
    c = row["original_complete_repaired_bounds"]
    f = row["complete_delta_fees"]
    intr = row["original_intrinsic_enclosure"]
    Kl,Ku = exact.hull(intr["K"])
    Kl,Ku = max(F(1,2000),exact.down(Kl)),min(F(4),exact.up(Ku))
    eta = exact.down(base.interval(r["radial_speed"])[0])
    beta = exact.hull(intr["beta"])
    B = exact.up(max(map(abs,beta)))
    gamma = exact.up(exact.absup(intr["gamma"]))
    E0,E1 = (exact.up(base.interval(row[x])[1]) for x in ("full_delta_A0","full_delta_angular_A0"))
    em = exact.up(base.interval(row["independent_mean_variation_bound"])[1])
    U,V,U1,V1=(upper(c,k) for k in ("U_A0","V_A0","U_phi_A0","V_phi_A0"))
    ds=exact.up(2*(U+Ku*V)*E0+(1+Ku)*E0**2)
    dp=exact.up(B*(2*E1*(U+E0+Ku*(V+E0))+(U1+V1)*(1+Ku)*E0)/2)
    dc=exact.up(B*(ds+2*Ku*em*(2*V+em)))
    dm=exact.up(2*B*(V*(1+Ku)*E0+em*(U+E0+Ku*(V+E0))))
    da,de,dl,dd=(upper(f,k) for k in ("local_a","local_e","local_b","drift_phi"))
    s0=exact.hull(r["full_S_mean"])
    base.require(max(s0[0],0)<=s0[1] and eta>0 and Kl>0,"positive physical body geometry")
    prod=[4*x*y for x in beta for y in (max(0,s0[0]),s0[1])]
    tau=(exact.down(min(prod)),exact.up(max(prod)))
    tl,th=lo-base.HIGH_ROOT,hi-base.LOW_ROOT
    rho=C/8
    bm=exact.up(C*th/((rho+th)*(1+16*tl)))
    db=exact.down(C*rho/((rho+th)**2*(1+16*th))-16*C*th/((rho+th)*(1+16*tl)**2))
    blo=exact.down(C*tl/((rho+tl)*(1+16*th)))
    dbhi=exact.up(C*rho/((rho+tl)**2*(1+16*tl)))
    err=exact.up(2*(1+bm)*(da+de+(1+Ku)*dl+dp+gamma*(1+Ku)*E1+dm+dc)+(2+bm)*dd)
    A,E,L,D1=(upper(r,k) for k in ("local_a_sup","local_e_sup","local_b_sup","drift_phi_A0"))
    p=min(upper(r,"primitive_raw_L2"),upper(c,"primitive_raw_L2")/(N-32)+dp)
    Uf,Vf,uf,vf=U+E0,V+E0,U1+E1,V1+E1
    for k in (4,8,12,16,24,32,48):
        p=min(p,B*(uf+vf)*((Uf+Ku*Vf)/k+(uf+Ku*vf)/(4*(N-k+1)))/2)
    P2=exact.up(2*(1+bm)*p)
    high={}
    for gauge in (0,1):
        T=max(map(abs,tau))
        O=exact.up(min((1-gauge)*T+3*D1+da+de,A+E+D1+gauge*T)+bm*L+dd)
        D=exact.up(2*bm*O+O**2/(eta*4*N))
        loss=P2+2*Ku*dl+bm*(2*E+D1)-min(0,bm*gauge*tau[0])
        trials=[]
        for rat in RATIOS:
            c0=exact.down(eta*(2*Kl-bm*bm/rat))
            if c0<=0:
                continue
            cu=exact.down((2-rat)*eta-(P2+2*dl)/(4*N))
            d=exact.down(db-loss-D/rat)
            score=min(4*N*cu,d+4*N*c0)
            trials.append((score,cu,d,c0))
        high[gauge]=max(trials,key=lambda z:z[0]) if trials else None
    return dict(tl=tl,th=th,b=(blo,bm),db=(db,dbhi),tau=tau,ds=ds,err=err,high=high,length=hi-lo)


def signed_form(prov,packet,row,cons,flint):
    api,collar,km=prov.api,prov.collar,prov.km
    zero=api.zero
    def q(x):
        x=F(x)
        return api.rational(x.numerator,x.denominator)
    def iv(ab):
        return api.interval(q(ab[0]),q(ab[1]))
    b,db=iv(cons["b"]),iv(cons["db"])
    # Isolate only the original ordered primitive. Its right mean-input
    # column remains; the physical scalar output is reconstructed below.
    prim_packet=dict(packet,la={},le={},d={},ell={},Kell={},eta=zero,gamma=zero)
    prim=prov._signed_matrix(prim_packet,ORDER,ORDER+((1,0),)).values
    ell,dr,la,le=packet["ell"],packet["d"],packet["la"],packet["le"]
    eta,K,beta=packet["eta"],packet["K"],packet["beta"]
    def prim_q(i,j):
        return prim[i^1][j]+(b*prim[i][j] if i%2 else zero)
    def entry(i,j):
        ic,k=ORDER[i]; jc,n=ORDER[j]
        if ic==1 and jc==0:
            return entry(j,i)
        l,h=k-n,k+n
        eh=ell.get(h,zero)
        D=(eta*4*k if k==n else zero)
        if ic==jc==0:
            raw=2*D-2*eh
        elif ic==jc==1:
            raw=2*K*(D-eh)+2*b*(le.get(l,zero)+le.get(h,zero))+4*b*(l*dr.get(l,zero)+h*dr.get(h,zero))+(db if k==n else zero)
        else:
            # Zero-lag trace is inserted with the true gauge below, paid as
            # (s-1)4 beta S_c + 4s beta (S_true-S_c) before intervalization.
            toe= -12*l*dr.get(l,zero) if l else zero
            raw=toe+(le.get(h,zero)-la.get(h,zero))-4*l*dr.get(h,zero)+b*(D-ell.get(l,zero)-eh)
        return raw+prim_q(i,j)+prim_q(j,i)
    low_values=[[zero]*LOW for _ in range(LOW)]
    for i in range(LOW):
        for j in range(i,LOW):
            low_values[i][j]=low_values[j][i]=entry(i,j)
    cross=flint.arb_mat([[entry(i,j) for j in range(LOW,256)] for i in range(LOW)])
    nm0=[prim[i][-1]+collar._local_signed_entry(packet,co,(1,0),prov.original.sqrt_two,zero)
         for i,co in enumerate(ORDER[:LOW])]
    left=[nm0[i^1]+(b*nm0[i] if i%2 else zero) for i in range(LOW)]
    right=[collar._centre_mean_row(packet,co,prov.original.sqrt_two,zero) for co in ORDER[:LOW]]
    return low_values,cross,left,right,b,iv,q


def rigorous_scalar_borders(H,g,left,right,packet,con,gauge,np,flint,iv,q):
    if g<=0:
        return {l:None for l in LAM},None
    tl,th=con["tl"],con["th"]
    beta,K,mc=packet["beta"],packet["K"],packet["mc"]
    ds=iv((-con["ds"],con["ds"]))
    full=packet["S_mean"]
    # 2 A00 + s T, with the common trace and mean correlation preserved.
    rate=2*beta*(1+(2*gauge-1)*full-2*K*mc*mc+2*gauge*ds)
    bs=[]; diags=[]
    for l in LAM:
        w=iv((32*tl/(1+l*tl),32*th/(1+l*th)))
        dw=iv((32/(1+l*th)**2,32/(1+l*tl)**2))
        bs.append([x+w*y for x,y in zip(left,right)])
        diags.append(dw+w*rate-q(con["err"]))
    mid=np.array([[float(v.mid()) for v in row] for row in H])
    bs.extend((left,right))
    rhs=np.array([[float(v.mid()) for v in col] for col in bs]).T
    try:
        Z=np.linalg.solve(mid,rhs)
    except np.linalg.LinAlgError:
        Z=np.zeros_like(rhs)
    z=flint.arb_mat([[float(v) for v in row] for row in Z])
    hz=flint.arb_mat(H)*z
    out={}
    for k,l in enumerate(LAM):
        col=[z[j,k] for j in range(len(H))]
        delta=(diags[k]+sum((v*(hz[j,k]-2*bs[k][j]) for j,v in enumerate(col)),flint.arb(0))).lower()
        err2=sum((abs(bs[k][j]-hz[j,k]).upper()**2 for j in range(len(col))),flint.arb(0)).upper()
        det=(flint.arb(g)*delta-err2).lower()
        if delta<=0 or det<=0:
            out[l]=None
        else:
            norm=sum((v*v for v in col),flint.arb(0)).sqrt().upper()
            low=(det/((flint.arb(g)+delta)*(1+norm)**2)).lower()
            out[l]=math.nextafter(float(low),-math.inf) if low>0 else None
    # Two signed columns retain the complete scalar-mean Schur polynomial.
    # For every actual G: B^t G^-1 B = Z^t B+B^t Z-Z^t G Z+R^t G^-1 R.
    roots=[]
    for i in (len(LAM),len(LAM)+1):
        norm2=sum((abs(bs[i][k]-hz[k,i]).upper()**2 for k in range(len(H))),flint.arb(0))
        roots.append(norm2.sqrt().upper())
    gram=[]
    for i,j in ((0,0),(0,1),(1,1)):
        a0,b0=len(LAM)+i,len(LAM)+j
        t=sum((z[k,a0]*bs[b0][k]+z[k,b0]*bs[a0][k]-z[k,a0]*hz[k,b0]
               for k in range(len(H))),flint.arb(0))
        val=(t+roots[i]*roots[j]/flint.arb(g)).upper()
        gram.append(math.nextafter(float(val),math.inf).hex())
    gram.extend((math.nextafter(float(rate.lower()),-math.inf).hex(),
                 math.nextafter(float(q(con['err']).upper()),math.inf).hex(),g.hex()))
    return out,gram


def test_gauge(flint,np,pr,packet,con,form,gauge):
    low,B,left,right,b,iv,q=form
    ans={(n,k):None for n in BANDS for k in (0,)+LAM}
    trial=con["high"][gauge]
    err=con["err"]
    tail_evidence=None if trial is None else base.outward(trial[0]-2*err)
    evidence={n:[tail_evidence,None] for n in BANDS}
    grams={}
    if trial is None or trial[0]<=2*err:
        return ans,evidence,grams
    score,cu,d,c=trial
    # Retain half the complete tail after paying both full perturbations.
    # For j>128 the centre cross is exactly zero.
    weights=[]
    for component,j in ORDER[LOW:]:
        a=cu*4*j if component==0 else d+c*4*j
        weights.append(q(2/(a-2*err)))
    BW=flint.arb_mat([[B[i,j]*weights[j] for j in range(LOW)] for i in range(LOW)])
    fee=BW*B.transpose()
    T=iv(con["tau"])
    beta=packet["beta"]
    ds=iv((-con["ds"],con["ds"]))
    dc=4*beta*((gauge-1)*packet["S_mean"]+gauge*ds)
    H=[]
    for i in range(LOW):
        row=[]
        for j in range(LOW):
            x=low[i][j]-fee[i,j]
            if j==i:
                x-=q(err)
                if i%2:
                    x+=b*gauge*T
            elif j==(i^1):
                x+=dc
            row.append(x)
        H.append(row)
    g=-math.inf
    tail=math.nextafter(float((score-2*err)/2),-math.inf)
    for n in BANDS:
        index=2*(n-1)
        sub=[row[index:] for row in H[index:]]
        if g<=0:
            g=max(g,old.lower_bound(flint,np,sub,1))
        evidence[n][1]=g.hex()
        if g>0:
            ans[n,0]=min(g,tail)
            borders,grams[n]=rigorous_scalar_borders(sub,g,left[index:],right[index:],packet,con,gauge,np,flint,iv,q)
            grams[n].append(tail.hex())
            for k,lower in borders.items():
                if lower is not None:
                    ans[n,k]=min(lower,tail)
    return ans,evidence,grams


class SavedRows:
    def __init__(self, shard, first, end):
        self.shard, self.first, self.end = shard, first, end
        self.lines = []
        self.posted = 0
        self.receipt = None

    def __enter__(self):
        return self

    def add(self, data):
        self.lines.append(json.dumps(data,sort_keys=True,separators=(",",":")).encode()+b"\n")
        if len(self.lines)-self.posted>=8:
            self.flush()

    def flush(self):
        if self.posted==len(self.lines):
            return
        raw=b"".join(self.lines[self.posted:])
        gz=gzip.compress(raw,mtime=0)
        token=base64.b64encode(gz).decode("ascii")
        parts=[token[k:k+4800] for k in range(0,len(token),4800)]
        for j,part in enumerate(parts):
            print("R150_MATRIX_GRAM_CHUNK",self.shard,self.first+self.posted,self.first+len(self.lines),
                  base.sha(raw),base.sha(gz),j,len(parts),part,flush=True)
        self.posted=len(self.lines)

    def save(self,reason):
        self.flush()
        raw=b"".join(self.lines)
        compressed=gzip.compress(raw,mtime=0)
        self.receipt=dict(first=self.first,end_completed=self.first+len(self.lines),end_planned=self.end,
             complete=reason is None and self.first+len(self.lines)==self.end,reason=reason,native=base.WHOLE,
             layout=["index","left","right","tau_interval","gauge0_grams","gauge1_grams","fixed_profile_results"],
             gram_columns=["A_upper","B_upper","D_upper","rate_lower","epsilon_upper","finite_G_lower","remaining_tail_lower"],
             target_order=[[n,k] for n in BANDS for k in (0,)+LAM],
             bytes=len(raw),sha256=base.sha(raw),compressed_bytes=len(compressed),
             compressed_sha256=base.sha(compressed))
        print("R150_MATRIX_SAVED_ROWS",json.dumps(self.receipt,sort_keys=True,separators=(",",":")),flush=True)
        return self.receipt

    def __exit__(self,typ,value,tb):
        if self.receipt is None:
            self.save(None if typ is None else str(value)[:600])
        return False


class CurrentRules:
    def __init__(self):
        self.root=Path.cwd()
        self.last=0.
        self.done=threading.Event()
        self.lock=threading.Lock()
        self.issue=None
        self.event=os.environ["GITHUB_SHA"]
        self.paths=["README.md",str(old.TOP/"README.md"),str(Path(__file__).resolve().relative_to(self.root)),
              *(str(Path(mod.__file__).resolve().relative_to(self.root)) for mod in (old,base,exact)),
              ".github/workflows/visible-exact-r150-finite-physical-matrix-schur.yml"]
        if subprocess.run(["git","cat-file","-e",self.event+"^{commit}"],capture_output=True).returncode:
            self.git("fetch","--quiet","--no-tags","--depth=1","--filter=blob:none","origin",self.event)
        self.frozen=[self.git("rev-parse",self.event+":"+p) for p in self.paths]
        base.require(self.frozen[:2]==["99c5ad8d06e939e6cfbbab1afdeffa5463f15f18",
                     "7e2b93d66ee7dc61b0962cd6f2545dceb01daf12"],"current root/topic rule blobs")
        self.check(force=True)
        self.worker=threading.Thread(target=self.monitor,daemon=True)
        self.worker.start()

    def __enter__(self):
        return self

    def __exit__(self,typ,value,tb):
        self.done.set()
        self.worker.join()
        return False

    def git(self,*args):
        return subprocess.check_output(["git",*args],cwd=self.root,text=True,timeout=300).strip()

    def monitor(self):
        while not self.done.wait(max(1.,1800-(time.monotonic()-self.last))):
            try:
                self.check()
            except Exception as exc:
                with self.lock:
                    self.issue=str(exc)
                return

    def check(self,force=False):
        with self.lock:
            if self.issue is not None:
                raise RuntimeError(self.issue)
            try:
                self.verify(force)
            except Exception as exc:
                self.issue=str(exc)
                raise

    def verify(self,force):
        if not force and time.monotonic()-self.last<1800:
            return
        self.git("pull","--rebase","--no-tags","origin","main")
        now=[self.git("rev-parse","HEAD:"+p) for p in self.paths]
        base.require(now==self.frozen,"rules, source or workflow changed; stopping after completed prefix")
        for path,blob in zip(self.paths[:-1],self.frozen[:-1]):
            base.require(self.git("hash-object","--",path)==blob,"current worktree contents "+path)
        self.last=time.monotonic()
        print("R150_CURRENT_RULES",self.git("rev-parse","HEAD"),now[0],now[1],flush=True)


def main():
    import numpy as np
    p=argparse.ArgumentParser()
    p.add_argument("--original-repo",type=Path,required=True)
    p.add_argument("--shard",type=int,required=True)
    a=p.parse_args()
    base.require(0<=a.shard<SHARDS and np.__version__=="2.3.5","same backend and disjoint shard")
    root=a.original_repo.resolve()
    sys.path.insert(0,str(root/old.TOP/"scripts"))
    first,end=4650*a.shard//SHARDS,4650*(a.shard+1)//SHARDS
    with SavedRows(a.shard,first,end) as saved, CurrentRules() as rules, tempfile.TemporaryDirectory(dir=os.environ.get("RUNNER_TEMP")) as td:
        flint,api,head,ctx,prov,roots=old.original_context(root,Path(td))
        admitted=prov.admitted['admission']
        base.require(admitted['all_current_and_native_inputs_verified_before_science'] and
            admitted['native_sha256']==base.WHOLE and admitted['native_bytes']==25507783 and
            admitted['inflated_rows']==4650 and admitted['interfaces']==3594,'whole original actual-family carrier')
        rows=prov.rows
        base.require(tuple(roots)==(base.LOW_ROOT,base.HIGH_ROOT) and len(rows)==4650 and
                     sum(r["original_right_interface"] is not None for r in rows)==3594,"same 4650 true rows and interfaces")
        rules.check()
        keys=[(n,k) for n in BANDS for k in (0,)+LAM]
        stats={key:dict(passed=0,minimum=math.inf,failed=[],first_failure=None,gauge=[0,0],gl=F(0),gh=F(0),mn=F(0),mx=F(0)) for key in keys}
        chain=hashlib.sha256(b"R150-physical-signed-infinite-complete-schur-v1").digest()
        for i in range(first,end):
            rules.check()
            row=rows[i]
            lo,hi=map(F,row["interval"])
            base.require(row["index"]==i and lo<hi and
               lo==(base.BODY if i==0 else F(rows[i-1]["interval"][1])) and
               (i!=4649 or hi==base.R),"complete immutable ordered signed rows")
            con=row_constants(row)
            packet=prov._body_packet(i,lo,hi,True)
            form=signed_form(prov,packet,row,con,flint)
            c0,d0,grams0=test_gauge(flint,np,prov,packet,con,form,0)
            c1,d1,grams1=test_gauge(flint,np,prov,packet,con,form,1)
            cases=(c0,c1)
            record=[]
            for key in keys:
                st=stats[key]
                selected=0 if cases[0][key] is not None else 1
                value=cases[selected][key]
                if value is None:
                    if st['first_failure'] is None:
                        st['first_failure']=[i,d0[key[0]],d1[key[0]]]
                    runs=st["failed"]
                    if runs and runs[-1][1]==i:
                        runs[-1][1]=i+1
                    else:
                        runs.append([i,i+1])
                    selected=0
                else:
                    st["passed"]+=1
                    st["minimum"]=min(st["minimum"],value)
                st["gauge"][selected]+=1
                low,high=(selected*con["length"]*v for v in con["tau"])
                al,ah=exact.down(low),exact.up(high)
                st["mn"]=min(st["mn"],st["gl"]+min(0,al))
                st["mx"]=max(st["mx"],st["gh"]+max(0,ah))
                st["gl"]+=al; st["gh"]+=ah
                record.append([selected,value.hex() if value is not None else None])
            rules.check()
            saved.add([i,str(lo),str(hi),[str(v) for v in con["tau"]],grams0,grams1,record])
            chain=hashlib.sha256(chain+json.dumps([i,record],separators=(",",":")).encode()).digest()
            if (i-first+1)%25==0:
                print("R150 finite/high Schur rows",i+1,flush=True)
        out=dict(first=first,end=end,shard=a.shard,rows=end-first,chain=chain.hex(),native=base.WHOLE,targets={})
        for key,st in stats.items():
            val=st["minimum"]
            out["targets"][str(key)]=dict(passed=st["passed"],lower=val.hex() if math.isfinite(val) else None,
                failed=st["failed"],first_failure=st["first_failure"],gauge=st["gauge"],log=[str(st[k]) for k in ("mn","mx","gl","gh")])
        rules.check(force=True)
        out['continuous_mean_grams']=saved.save(None)
        raw=json.dumps(out,sort_keys=True,separators=(",",":"))
        print("R150_PHYSICAL_FULL_SCHUR",raw,flush=True)
        print("R150_PHYSICAL_FULL_SCHUR_SHA256",base.sha(raw.encode()),flush=True)


if __name__=="__main__":
    certs=((old,"e0b555d9f83cce1e8075ba4930a453974a0c14dc32a9e35d19746ef8b1f40413"),(base,"91c7262f2f7955ee22446971596740dd5c09a8343e83f7ee362a9e1b5e855bbf"),
           (exact,"619507a5a8fe9cc86cf78de86458b33411c935285a2cde617bca4ceb5e8b7234"))
    for mod,identity in certs:
        base.require(base.sha(Path(mod.__file__).read_bytes())==identity,"immutable original receiver "+mod.__name__)
    main()
