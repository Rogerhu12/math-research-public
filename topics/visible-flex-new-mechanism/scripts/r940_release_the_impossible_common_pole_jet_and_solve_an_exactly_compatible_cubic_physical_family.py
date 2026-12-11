"""An analytic determinant-preserving polar Hessian throughout the entire physical time interval."""
import numpy as np
from scipy import sparse as sp
from pathlib import Path
import sys,json,hashlib,inspect,textwrap
import r940_couple_the_true_material_fourier_tensor_to_a_global_cubic_family_of_physical_caps as cap
import r940_impose_the_same_actual_polar_gaussian_jet_on_the_cubic_material_tensor_family as seed
from r940_couple_the_true_material_fourier_tensor_to_a_global_cubic_family_of_physical_caps import hits,log,CubicSpline
Base=cap.Whole
K=None
KBASE=None
ORIENT=1.
def transform(x,jac=False):
    u=x.copy();a,b=x[1],x[2]
    if abs(a)>80:raise ValueError("numerical polar range")
    p=np.sqrt(abs(K))*(np.cosh(a) if K>0 else np.sinh(a));q=np.sqrt(abs(K))*(np.sinh(a) if K>0 else np.cosh(a));c=np.cos(2*b);s=np.sin(2*b)
    if K==0:p=q=.5*np.exp(a)
    p*=ORIENT;q*=ORIENT
    u[1]=p+q*c;u[2]=p-q*c;u[-1]=2*q*s
    if not jac:return u
    M=sp.eye(len(x),format="lil")
    for i in [1,2,len(x)-1]:M[i,:]=0.
    M[1,1]=q+p*c;M[2,1]=q-p*c;M[-1,1]=2*p*s
    M[1,2]=-2*q*s;M[2,2]=2*q*s;M[-1,2]=4*q*c
    return u,M.tocsr()
class Polar:
    def __init__(self,*args,**kw):self.inner=Base(*args,**kw)
    def __getattr__(self,k):return getattr(self.inner,k)
    def jets(self,x):return self.inner.jets(transform(x))
    def evaluate(self,x,jac=False,info=False,points=False):
        if jac:
            u,D=transform(x,True)
            f,A=self.inner.evaluate(u,True,info,points)
            return f,A@D
        return self.inner.evaluate(transform(x),False,info,points)
    def physical(self,x,jac):
        if jac:
            u,D=transform(x,True)
            f,A=self.inner.physical(u,True)
            return f,A@D
        return self.inner.physical(transform(x),False)
cap.Whole=Polar

def reference_curvature(cfg,x):
    from fractions import Fraction as F
    from math import comb
    from r940_enclose_the_fixed_polar_metric_curvature_and_compare_it_with_the_required_reach import spline_last
    B=spline_last(cfg["knots"])
    q=sum(F(float(x[3+i]))*b[3] for i,b in enumerate(B))
    p=cfg["power"];d=F(1)
    for i in range(1,p+1):d*=F(2*i,2*i+1)
    m=F(str(cfg["gap"]))/(d-F(1,2*p+1))
    C=F(str(cfg["base"]))+m*F(comb(2*p,p),4**p)
    L=F(str(cfg["scale"]));kk=F(str(cfg["start_K"]))
    v=float(-6*(10*C-C*kk*L*L/2-6*L)/L**3)-float(24*q/L**3)/np.pi
    log("RELEASED_POLAR_PROFILE",old_curvature=v,new_curvature=float(K),cutoff=cfg["polar_fade"])
    return v

def offset(cfg,y,idx):
    r=1-y
    a=-(K-KBASE)*cfg["scale"]**2/3*r*r*y**3*np.exp(-cfg["polar_fade"]*r)
    a=np.repeat(a,len(idx));z=0*a
    return np.r_[a,z,z]

def expand_tensor(M,cfg):
    old=cfg.get("source_modes",cfg["modes"])
    m=cfg["modes"];assert m>=old
    if m==old:return M
    tensor=M.reshape(3,len(cfg["radial"])-2,2*old+1)
    expanded=np.zeros((3,tensor.shape[1],2*m+1))
    expanded[:,:,:old+1]=tensor[:,:,:old+1]
    expanded[:,:,m+1:m+1+old]=tensor[:,:,old+1:]
    ys=np.linspace(.001,.999,153)
    idx=np.unique(np.r_[0,cfg["nodes"]//4,5:cfg["nodes"]//2:43]).astype(int)
    T0=cap.target(dict(cfg,modes=old),ys,idx)
    T1=cap.target(cfg,ys,idx)
    diff=T1@expanded.reshape(3,-1).T-T0@tensor.reshape(3,-1).T
    error=float(np.max(abs(diff)))
    log("COMMON_TENSOR_PROLONGATION",before=old,after=m,error=error)
    if error>1.e-13:raise ValueError("common tensor prolongation")
    return expanded.ravel()

def spectral_gate(self,C,q,b,d,jac):
    # Two exact generalized eigenvalues of (G-H,H) and their spectral gradients.
    cfg=self.cfg;n=self.n;k=self.k
    r,s,t=b.reshape(3,n)
    a=1+r;h=s/np.sqrt(2);c=1+t
    root=np.sqrt(a);ell=h/root;other=np.sqrt(c-ell*ell)
    p,v,z=q.reshape(3,n);v=v/np.sqrt(2)
    d11=p/a;d12=(v-ell*p/root)/(root*other)
    d22=(z-2*ell*v/root+ell*ell*d11)/(other*other)
    angle=.5*np.arctan2(2*d12,d11-d22)
    vals=[cfg['price']*q]
    if jac:rows=[cfg['price']*C]
    peak=0.
    for sign in [1,-1]:
        u,w=np.cos(angle),np.sin(angle)
        if sign<0:u,w=-w,u
        y=w/other;x=(u-ell*y)/root
        D=[x*x,np.sqrt(2)*x*y,y*y]
        eigen=sum(r*s for r,s in zip(q.reshape(3,n),D))
        e=sign*eigen
        peak=max(peak,float(np.max(e)))
        excess=np.maximum(e-cfg['goal'],0.)
        sharp=cfg['sharp']
        vals.append(cfg['high']*np.where(excess<sharp,excess*excess/(2*sharp),excess-sharp/2))
        if jac:
            weight=sign*cfg['high']*np.minimum(excess/sharp,1.)
            row=sum(cap.weighted(C[i*n:(i+1)*n],weight*v) for i,v in enumerate(D))
            target=sum(cap.weighted(self.T[i*n:(i+1)*n],-eigen*weight*v) for i,v in enumerate(D))
            rows.append(row+sp.hstack([target,sp.csr_matrix((n,d))],format="csr"))
    return vals,rows if jac else None,peak

def install_target():
    old=cap.Block
    s=textwrap.dedent(inspect.getsource(old.evaluate))
    assert "b=self.T@x[:k];" in s
    s=s.replace("b=self.T@x[:k];","b=self.T@x[:k]+self.offset;")
    s=s[:s.index("    def gate(C,q,b):")]+s[s.index("    for p,o in zip(self.P,self.U):"):]
    s=s.replace("vals,rows=gate(C,q,b)","vals,rows,gpeak=spectral_gate(self,C,q,b,d,jac)\n        worst=max(worst,gpeak)")
    g=cap.__dict__.copy();g["spectral_gate"]=spectral_gate
    exec(s,g);old.evaluate=g["evaluate"]
    class Lifted(old):
        def __init__(self,cfg,y,idx):
            super().__init__(cfg,y,idx)
            self.offset=offset(cfg,y,idx)
    cap.Block=Lifted
    s=inspect.getsource(cap.inspect)
    old='H=(target(cfg,ys,idx)@coeff.reshape(3,-1).T)*np.array([1.,1/np.sqrt(2.),1.])+np.array([1.,0.,1.])'
    assert old in s
    s=s.replace(old,old+'\n        H+=offset(cfg,ys,idx).reshape(3,-1).T*np.array([1.,1/np.sqrt(2.),1.])')
    g=cap.__dict__.copy();g["offset"]=offset
    exec(s,g);cap.inspect=g["inspect"]

def polar_audit(cfg,X,times):
    clocks=np.arange(17)/16
    U=CubicSpline(times,X,axis=0)(clocks)
    err=0.;det=0.
    for t,u in zip(clocks,U):
        n=cfg["nodes"]
        ix=(np.array([0,n//8,n//4])-round(t*n/4))%n
        g=cap.Whole(cfg,float(t),np.array([1.]),ix.astype(int),False)
        z=-g.jets(u)[0][5,:,2]/cfg["scale"]**2
        aa,bb,cc=z[0],z[1]-.5*(z[0]+z[2]),z[2]
        v=transform(u)
        err=max(err,float(max(abs(np.array([aa,cc,bb])-np.array([v[1],v[2],v[-1]/2])))))
        det=max(det,float(abs(aa*cc-bb*bb-K)))
    log("CARTESIAN_POLAR_JET",error=err,determinant_error=det,mixed_basis_factor=2,clocks=len(clocks))
    assert err<1.e-10 and det<1.e-10

def main():
    global K,KBASE,ORIENT
    source=textwrap.dedent(inspect.getsource(cap.sh.cap.Grid.evaluate))
    source=source.replace("return weight*s*np.logaddexp(t/s,0.),weight*np.exp(-np.logaddexp(-t/s,0.))",
        "r=np.hypot(t,s)\n        f=np.where(t>=0,.5*(t+r),.5*s*s/np.maximum(r-t,1.e-36))\n        return weight*f,weight*f/r")
    namespace=cap.sh.cap.__dict__.copy();exec(source,namespace);cap.sh.cap.Grid.evaluate=namespace["evaluate"]
    raw=textwrap.dedent(inspect.getsource(Base.physical))
    assert "m=norm(X)-self.cfg['cap_diam']/2" in raw
    raw=raw.replace("u=super().evaluate(x,jac)","u=Grid.evaluate(self,x,jac)")
    raw=raw.replace("np.maximum(0.,m)",".5*(m+np.hypot(m,.0012))")
    raw=raw.replace("(m>0)","(.5+.5*m/np.hypot(m,.0012))")
    scope=cap.sh.__dict__.copy();exec(raw,scope);Base.physical=scope["physical"]
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    p=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    v=np.load(p,allow_pickle=False);cap.sh.seeds=v["seed"];K=float(cfg["pole_curvature"]);KBASE=reference_curvature(cfg,cap.sh.seeds[0]);install_target()
    Z=v["X"].copy();before=[]
    encoded="K" in v
    factor=int(v["mixed_factor"]) if "mixed_factor" in v else 1
    unchanged=encoded and factor==2 and float(v["K"])==K
    if encoded and not unchanged:
        k=float(v["K"]);ori=float(v["orientation"]) if "orientation" in v else 1.
        for row in Z:
            eta,theta=row[1:3]
            pp=np.sqrt(abs(k))*(np.cosh(eta) if k>0 else np.sinh(eta))
            qq=np.sqrt(abs(k))*(np.sinh(eta) if k>0 else np.cosh(eta))
            if k==0:pp=qq=.5*np.exp(eta)
            row[1]=ori*(pp+qq*np.cos(2*theta));row[2]=ori*(pp-qq*np.cos(2*theta))
            row[-1]=ori*factor*qq*np.sin(2*theta)
    if not unchanged:
        if K>0 and Z[0,1]+Z[0,2]<0:ORIENT=-1.
        if ORIENT<0:Z[:,[1,2,-1]]*=-1.
        for row in Z:
            H=np.array([[row[1],row[-1]/2],[row[-1]/2,row[2]]])
            val,U=np.linalg.eigh(H);before.append(val.tolist());u=U[:,-1]
            row[1]=.5*np.log(max(abs(val[-1]),1e-8)/max(abs(val[0]),1e-8)) if K!=0 else np.log(max(abs(val[-1]),1e-8))
            row[2]=np.arctan2(u[1],u[0]);row[-1]=0.
        Z[:,2]=np.unwrap(2*Z[:,2])/2
    elif "orientation" in v:ORIENT=float(v["orientation"])
    polar_audit(cfg,Z,np.linspace(0,1,4))
    if cfg.get("audit_only",False):return
    x=np.r_[expand_tensor(v["M"],cfg),Z.ravel()];rows=[]
    log("EXACT_GAUSS_START",K=float(K),old_eigenvalues=before,controls=Z[:,:3].tolist())
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        y=hits(np.array(cfg["knots"]),cfg["off"]);y=np.unique(np.r_[y,cfg["ys"]])
        n=cfg["nodes"];s=n/2*cfg["offset"]/cfg["angles"]
        idx=np.unique(np.r_[0,n//4,np.rint((n//2*np.arange(cfg["angles"])/cfg["angles"]+s)%(n//2)),
                      np.rint(np.array(cfg["xs"])*n/8)]).astype(int)
        o=cap.Block(cfg,y,idx)
        def checkpoint(z,iteration,cost,mu):
            path=out/"compatible-pole-live.npz";temp=out/"compatible-pole-live.tmp"
            with temp.open("wb") as handle:
                np.savez_compressed(handle,X=z[o.k:].reshape(4,-1),M=z[:o.k],seed=cap.sh.seeds,
                    times=o.times,K=K,KBASE=KBASE,mixed_factor=2,orientation=ORIENT,
                    stage=j,iteration=iteration,cost=cost,mu=mu,modes=cfg["modes"])
            temp.replace(path)
            log("PHYSICAL_CHECKPOINT",stage=j,iteration=iteration,cost=cost,mu=mu,
                sha=hashlib.sha256(path.read_bytes()).hexdigest())
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=cap.solve(o,x)
        X=x[o.k:].reshape(4,-1);M=x[:o.k];times=o.times
        del o
        polar_audit(cfg,X,times)
        p=out/f"compatible-pole-{j}.npz"
        np.savez_compressed(p,X=X,M=M,seed=cap.sh.seeds,times=times,K=K,KBASE=KBASE,mixed_factor=2,orientation=ORIENT,modes=cfg["modes"])
        clocks=np.arange(9)/8;F=CubicSpline(times,X,axis=0)(clocks)
        V,det=cap.inspect(cfg,clocks,F,16,M)
        for r,a in zip(V,CubicSpline(times,X,axis=0)(np.arange(17)/16)):
            u=transform(a)
            r["pole"]=u[:3].tolist();r["mixed"]=float(u[-1]/2);r["mixed_coefficient"]=float(u[-1])
        row=dict(stage=j,sha=hashlib.sha256(p.read_bytes()).hexdigest(),checks=V,det=det,K=float(K))
        rows.append(row);log("COMPATIBLE_POLE",**row)
        (out/"compatible.json").write_text(json.dumps(rows))
        for key in ["spec","focus"]:
            for _,y,p in sorted([q[key] for q in V],reverse=True)[:4]:
                cfg["ys"].append(y);cfg["xs"].append(p)
if __name__=="__main__":main()
