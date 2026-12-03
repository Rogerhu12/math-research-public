"""Restore the completed native projection prefix and resolve hard entropy duals globally before the genuine cut."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import brentq
from scipy.special import logsumexp

import torsion_helix_actual_full_analytic_exterior_leaves as original
from torsion_helix_entropic_graft_shoulders import Soft as OriginalSoft


PREVIOUS="12efe5ebd4ecbc620207e058be9eb3a4a6efa22173a72c77ec60b2c08cf2cc51"
MODEL="aa66140aaa82203d0a87e81e25bc0e2c9c383fdc6f8981d82b6bed160ec5a46c"
REPORT={}
WRITER=None


def sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


class FullSiteSoft(OriginalSoft):
    def __init__(self,c,q,tau):
        super().__init__(c,q,tau)
        self.cc=self.c-self.c[0];self.dd=self.d-self.d[0]
        self.min_c=self.c.min(axis=0);self.max_c=self.c.max(axis=0)
    def quantities(self,a,t):
        score=self.cc@a-self.dd;lp=(score-np.max(score))/t
        lp-=logsumexp(lp);p=np.exp(lp);p/=p.sum()
        y=p@self.c;v=self.c-y
        return p,lp,y,(v.T*p)@v
    def full_root(self,q,seed,lam=0.):
        # For lam=0 this is the genuine entropy dual. For nonzero lam this is the exactly eliminated normal-foot dual.
        aa=1+2*lam;bb=1-2*lam;rhs=2*q
        if min(aa,bb)<=0:raise ArithmeticError("Nonpositive full-site dual Hessian coefficient")
        a=np.array(seed,dtype=float);best=(np.inf,a.copy())
        def at(a,t):
            p,lp,y,C=self.quantities(a,t);g=aa*a+bb*y-rhs
            return g,aa*np.eye(3)+bb*C/t
        def descend(a,t,maxit,tolerance):
            for _ in range(maxit):
                g,K=at(a,t);ng=float(np.linalg.norm(g))
                if t==self.t and ng<best[0]:best[:]=[ng,a.copy()]
                if ng<tolerance:return a,True
                d=-np.linalg.solve(K,g)
                if not np.all(np.isfinite(d)) or d@g>=0:d=-g
                def phi(v):
                    p,lp,y,C=self.quantities(a+v*d,t)
                    return float(d@(aa*(a+v*d)+bb*y-rhs))
                # Exact line minimization when the unit Newton step overshoots.
                # Using directional derivatives avoids subtracting close objective values.
                slope=phi(1.)
                if slope>0:
                    z=brentq(phi,0.,1.,xtol=3e-15,rtol=1e-14,maxiter=85)
                else:z=1.
                a2=a+z*d
                if np.array_equal(a,a2):break
                a=a2
            return a,False
        best=[np.inf,a.copy()]
        a,ok=descend(a,self.t,24,8e-8)
        if not ok:
            a=np.array(seed,dtype=float)
            values=[t for t in (.04,.012,.003,.0008,.0002,.00005,.00001,.000002,.0000004,.00000008) if t>self.t]+[self.t]
            for t in values:
                a,ok=descend(a,t,55,max(t*3e-5,6e-8))
        if not ok and best[0]>2e-7:
            # Eliminate a_0, then a_1, then a_2. A partially minimized strongly convex
            # function is again aa-strongly convex. Each scalar root lies inside this
            # unconditional per-coordinate box, for every value of the other coordinates.
            REPORT["nested_scalar_profile_calls"]+=1
            lo=(rhs-bb*self.max_c)/aa-2e-12;hi=(rhs-bb*self.min_c)/aa+2e-12
            def root(k,f):
                left=float(lo[k]);right=float(hi[k]);fl=f(left);fr=f(right)
                if fl>0 or fr<0:raise ArithmeticError("Eliminated entropy dual lost its global coordinate bracket")
                return brentq(f,left,right,xtol=8e-16,rtol=1e-15,maxiter=130)
            def second(z2):
                def first(z1):
                    def first_derivative(z0):
                        y=self.quantities(np.array([z0,z1,z2]),self.t)[2]
                        return aa*z0+bb*y[0]-rhs[0]
                    return root(0,first_derivative)
                def middle_derivative(z1):
                    z0=first(z1);y=self.quantities(np.array([z0,z1,z2]),self.t)[2]
                    return aa*z1+bb*y[1]-rhs[1]
                z1=root(1,middle_derivative);return np.array([first(z1),z1,z2])
            def last_derivative(z2):
                v=second(z2);y=self.quantities(v,self.t)[2]
                return aa*z2+bb*y[2]-rhs[2]
            z2=root(2,last_derivative);a=second(z2)
            a,_=descend(a,self.t,15,4e-8)
        if best[0]<np.linalg.norm(at(a,self.t)[0]):a=best[1]
        residual=float(np.linalg.norm(at(a,self.t)[0]))
        REPORT["max_rescued_dual_residual"]=max(REPORT["max_rescued_dual_residual"],residual)
        if not np.isfinite(residual) or residual>2e-6:
            raise ArithmeticError("Independent all-site entropy dual residual "+str(residual))
        return a
    def read(self,x,a):
        p,lp,y,C=self.quantities(a,self.t)
        value=float((x-y)@(x-y)+np.trace(C)/2-p@self.q+self.t*(p@lp))
        dual=float(-.5*(a@a)+2*(x@a)-x@x-self.t*logsumexp((self.c@a-self.d)/self.t))
        grad=2*(a-x);H=4*np.linalg.inv(np.eye(3)+C/self.t)-2*np.eye(3)
        res=float(np.linalg.norm(a+y-2*x));gap=abs(value-dual)
        return value,grad,H,res,gap
    def batch(self,x,seed):
        try:
            return super().batch(x,seed)
        except (ArithmeticError,np.linalg.LinAlgError) as exc:
            REPORT["rejected_fast_batches"]+=1
            if "first_rejected_fast_batch" not in REPORT:
                REPORT["first_rejected_fast_batch"]=dict(source=str(exc),size=len(x),x=x.tolist(),seed=seed.tolist())
            result=[]
            for point,start in zip(x,seed,strict=True):
                a=self.full_root(point,start);v,g,H,r,gap=self.read(point,a)
                if r>3e-6 or not np.isfinite([v,r,gap]).all():raise ArithmeticError("Rescued entropy site failed the original residual gate")
                self.maxres=max(self.maxres,r);self.maxgap=max(self.maxgap,gap)
                REPORT["full_site_rescued_queries"]+=1
                result.append((v,g,H,a))
            return [np.asarray(items) for items in zip(*result,strict=True)]
    def normal_foot(self,q,n):
        seed=q+.24*n;cache={}
        def evaluate(lam):
            if lam not in cache:
                if cache:initial=cache[min(cache,key=lambda x:abs(x-lam))][3]
                else:initial=seed
                a=self.full_root(q,initial,lam)
                p=(q-2*lam*a)/(1-2*lam);S,g,H,r,gap=self.read(p,a)
                cache[lam]=(S,p,g,a,r,gap)
            return cache[lam]
        def level(lam):return evaluate(lam)[0]
        for k in (.125,.25,.375):
            if level(-k)>=0>=level(k):break
        else:raise ArithmeticError("The eliminated normal foot has no verified numerical scalar bracket")
        lam=brentq(level,-k,k,xtol=9e-13,rtol=1e-13,maxiter=80)
        S,p,g,a,r,gap=evaluate(lam);rr=max(abs(S),float(np.linalg.norm(p-q+lam*g)));disp=float(np.linalg.norm(p-q))
        if rr>3e-6 or r>3e-6 or disp>.047 or np.linalg.norm(g)<.30:
            raise ArithmeticError("The scalar physical normal foot failed the original surface/KKT/distance gates")
        return p,g/np.linalg.norm(g),rr,disp


class RecoveryProjector(original.Projector):
    def points(self,x,n):
        try:return super().points(x,n)
        except (ArithmeticError,np.linalg.LinAlgError) as exc:
            REPORT["coupled_projection_rescues"]+=1
            if len(x)>1:
                mid=len(x)//2
                left=self.points(x[:mid],n[:mid]);right=self.points(x[mid:],n[mid:])
                return tuple(np.concatenate((a,b),axis=0) for a,b in zip(left,right,strict=True))
            point=x[0];normal=n[0]
            REPORT["current_hard_native_point"]=dict(x=point.tolist(),initial_normal=normal.tolist(),coupled_error=repr(exc))
            try:
                y,g,r,d=self.soft.normal_foot(point,normal)
            except Exception:
                if WRITER:WRITER()
                raise
            REPORT["scalar_normal_foot_recoveries"]+=1
            return y[None,:],g[None,:],np.array([r]),np.array([d])
    def all(self,p,f,out,save):
        path=out/"projected_native_vertices.npz"
        if not path.is_file():raise ValueError("A genuine previous projection prefix is compulsory")
        with np.load(path,allow_pickle=False) as z:
            sign=original.ADDR["native"]+"-"+original.ADDR["regular"]+"-"+original.ADDR["degree"]
            if str(z["signature"])!=sign or not np.array_equal(z["faces"],f):raise ValueError("A projection prefix belongs to another torus")
            y=z["y"];n=z["normal"];rr=z["residual"];dist=z["distance"];done=int(z["done"])
        if not (done==REPORT["old_projected_vertices"] and 0<done<=len(p) and
              y.shape==n.shape==p.shape and rr.shape==dist.shape==(len(p),) and
              np.all(np.isfinite([y[:done],n[:done]])) and np.all(np.isfinite([rr[:done],dist[:done]])) and
              np.max(rr[:done])<=3e-6 and np.max(dist[:done])<=.047):
            raise ValueError("Invalid physical projection prefix or previous report count")
        tri=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]])
        normal=np.zeros_like(p)
        for k in range(3):np.add.at(normal,f[:,k],tri)
        normal=original.normal_rows(normal)
        def checkpoint():
            original.atomic_npz(path,signature=np.array(sign),faces=f,y=y,normal=n,residual=rr,distance=dist,done=done)
            save(dict(projected_vertices=done,native_vertices=len(p),maximum_kkt_residual=float(rr[:done].max()),
                      maximum_normal_shift=float(dist[:done].max()),projection_recovery=REPORT))
            if WRITER:WRITER()
        while done<len(p):
            end=min(len(p),done+96)
            try:
                yn,nn,rn,dn=self.points(p[done:end],normal[done:end])
            except Exception as exc:
                REPORT["failed_native_batch"]=[done,end]
                # Preserve every additional individually completed physical point in the hard block.
                for i in range(done,end):
                    try:v,w,r,d=self.points(p[i:i+1],normal[i:i+1])
                    except Exception:
                        REPORT["unresolved_native_index"]=i;checkpoint();raise
                    y[i],n[i],rr[i],dist[i]=v[0],w[0],r[0],d[0];done=i+1
                checkpoint();continue
            y[done:end],n[done:end],rr[done:end],dist[done:end]=yn,nn,rn,dn;done=end
            if done%384==0 or done==len(p):checkpoint()
        return y,n,path


def main():
    global WRITER
    ap=argparse.ArgumentParser(add_help=False)
    ap.add_argument("--previous-return",type=Path,required=True)
    ap.add_argument("--official-prefix",type=Path,required=True)
    meta,rest=ap.parse_known_args()
    if sha(meta.previous_return)!=PREVIOUS or sha(original.__file__)!=MODEL:
        raise ValueError("The failed return or the addressed physical model changed")
    before=json.loads(meta.previous_return.read_bytes())
    if (before.get("status")!="partial" or before.get("inputs")!=original.ADDR or
        "full-site gradient residual" not in before.get("error","") or before.get("source_sha256")!=MODEL):
        raise ValueError("This continuation requires the measured full-site dual failure")
    with np.load(meta.official_prefix,allow_pickle=False) as z:done=int(z["done"])
    if done!=int(before["projected_vertices"]) or done<=0:raise ValueError("No matching completed projection prefix")
    prefixsha=sha(meta.official_prefix)
    out=Path(rest[rest.index("--output")+1]);out.mkdir(parents=True,exist_ok=True)
    REPORT.update(previous_summary_sha256=PREVIOUS,official_prefix_sha256=prefixsha,
          official_prefix_bytes=meta.official_prefix.stat().st_size,old_projected_vertices=done,
          prior_projection_science_ns=before["science_ns"],new_projection_start_index=done,
          rejected_fast_batches=0,full_site_rescued_queries=0,nested_scalar_profile_calls=0,
          max_rescued_dual_residual=0.,coupled_projection_rescues=0,scalar_normal_foot_recoveries=0)
    def report():
        tmp=out/"recovery.tmp";tmp.write_text(json.dumps(REPORT,allow_nan=False,separators=(",",":"))+"\n")
        tmp.replace(out/"projection_recovery.json")
    WRITER=report;report()
    print("TRUE_EXTERIOR_PREFIX_RESTORED "+json.dumps(REPORT),flush=True)
    original.Soft=FullSiteSoft;original.Projector=RecoveryProjector
    sys.argv=[sys.argv[0],*rest,"--resume-projection",str(meta.official_prefix),"--resume-sha",prefixsha]
    try:
        original.main()
    finally:
        report()
        data=out/"return.json"
        if data.exists():
            doc=json.loads(data.read_bytes());doc["projection_recovery"]=REPORT
            doc["model_source_sha256"]=MODEL;doc["recovery_source_sha256"]=sha(Path(__file__))
            tmp=out/"return_recovery.tmp";tmp.write_text(json.dumps(doc,allow_nan=False,separators=(",",":"))+"\n")
            tmp.replace(data)
        print("TRUE_EXTERIOR_RECOVERY "+json.dumps(REPORT),flush=True)


if __name__=="__main__":
    main()
