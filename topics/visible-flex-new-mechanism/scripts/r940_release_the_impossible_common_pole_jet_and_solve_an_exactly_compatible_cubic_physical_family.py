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
    u[1]=p+q*c;u[2]=p-q*c;u[-1]=q*s
    if not jac:return u
    M=sp.eye(len(x),format="lil")
    for i in [1,2,len(x)-1]:M[i,:]=0.
    M[1,1]=q+p*c;M[2,1]=q-p*c;M[-1,1]=p*s
    M[1,2]=-2*q*s;M[2,2]=2*q*s;M[-1,2]=2*q*c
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

def install_target():
    old=cap.Block
    s=textwrap.dedent(inspect.getsource(old.evaluate))
    assert "b=self.T@x[:k];" in s
    s=s.replace("b=self.T@x[:k];","b=self.T@x[:k]+self.offset;")
    g=cap.__dict__.copy();exec(s,g);old.evaluate=g["evaluate"]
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

def main():
    global K,KBASE,ORIENT
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    p=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    v=np.load(p,allow_pickle=False);cap.sh.seeds=v["seed"];K=float(cfg["pole_curvature"]);KBASE=reference_curvature(cfg,cap.sh.seeds[0]);install_target()
    Z=v["X"].copy()
    before=[]
    if K>0 and Z[0,1]+Z[0,2]<0:ORIENT=-1.
    if ORIENT<0:Z[:,[1,2,-1]]*=-1.
    for a in Z:
        H=np.array([[a[1],a[-1]],[a[-1],a[2]]])
        val,U=np.linalg.eigh(H)
        before.append(val.tolist())
        t=U[:,-1]
        a[1]=.5*np.log(max(abs(val[-1]),1e-8)/max(abs(val[0]),1e-8)) if K!=0 else np.log(max(abs(val[-1]),1e-8))
        a[2]=np.arctan2(t[1],t[0]);a[-1]=0.
    Z[:,2]=np.unwrap(2*Z[:,2])/2
    x=np.r_[v["M"],Z.ravel()];rows=[]
    log("EXACT_GAUSS_START",K=float(K),old_eigenvalues=before,controls=Z[:,:3].tolist())
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        y=hits(np.array(cfg["knots"]),cfg["off"]);y=np.unique(np.r_[y,cfg["ys"]])
        n=cfg["nodes"];s=n/2*cfg["offset"]/cfg["angles"]
        idx=np.unique(np.r_[0,n//4,np.rint((n//2*np.arange(cfg["angles"])/cfg["angles"]+s)%(n//2)),
                      np.rint(np.array(cfg["xs"])*n/8)]).astype(int)
        o=cap.Block(cfg,y,idx)
        x=cap.solve(o,x)
        X=x[o.k:].reshape(4,-1);M=x[:o.k];times=o.times
        del o
        p=out/f"compatible-pole-{j}.npz"
        np.savez_compressed(p,X=X,M=M,seed=cap.sh.seeds,times=times,K=K,KBASE=KBASE)
        clocks=np.arange(9)/8;F=CubicSpline(times,X,axis=0)(clocks)
        V,det=cap.inspect(cfg,clocks,F,16,M)
        for r,a in zip(V,CubicSpline(times,X,axis=0)(np.arange(17)/16)):
            u=transform(a)
            r["pole"]=u[:3].tolist();r["mixed"]=float(u[-1])
        row=dict(stage=j,sha=hashlib.sha256(p.read_bytes()).hexdigest(),checks=V,det=det,K=float(K))
        rows.append(row);log("COMPATIBLE_POLE",**row)
        (out/"compatible.json").write_text(json.dumps(rows))
        for key in ["spec","focus"]:
            for _,y,p in sorted([q[key] for q in V],reverse=True)[:4]:
                cfg["ys"].append(y);cfg["xs"].append(p)
if __name__=="__main__":main()
