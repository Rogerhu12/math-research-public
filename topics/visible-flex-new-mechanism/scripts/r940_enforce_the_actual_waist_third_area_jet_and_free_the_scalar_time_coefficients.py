"""The necessary full angular waist jet and three independent scalar time controls."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline
import json,sys,hashlib
import r940_solve_the_common_area_potential_directly_on_the_full_horizontally_convex_moving_sphere as a
Base=a.Patch
POLY=np.r_[np.zeros(3),np.array([1.,-5.,10.,-10.,5.,-1.])/6]
def free(cfg):
    kn=cfg["potential_knots"]
    return BSpline(np.r_[[0.]*5,kn,[1.]*5],np.eye(len(kn)+4)[:,4:-4],5)
class Patch(Base):
    def __init__(self,cfg,t,y,theta,seed):
        super().__init__(cfg,t,y,theta,seed)
        f=free(cfg);m=cfg["potential_modes"];r=2*np.arange(m+1)
        self.ops=[]
        C=self.z;D=cfg["height"]*a.l;P=cfg["pole"]*a.l;K=cfg["start_K"]
        _,_,_,rho=a.s.oval(cfg,t,theta)
        third=[C*D**3*(K*K*rho[0]**2-K)-C*D*a.l**2,
          2*C*D**3*K*K*rho[0]*rho[1],
          2*C*D**3*K*K*(rho[1]**2+rho[0]*rho[2])]
        for pos,(i,j) in enumerate([(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]):
            b=r[None,:]**i*np.cos(theta[:,None]*r+i*a.l)
            self.ops.append(sp.kron(sp.csr_matrix(f(y,j)),sp.csr_matrix(b),format="csr"))
            q=np.polynomial.polynomial.polyval(y,np.polynomial.polynomial.polyder(POLY,j))
            offset=third[i]+((60*C*D+12*P*P) if i==0 else 0.)
            self.base[pos]+=np.outer(q,offset).ravel()
            if i==0:self.unit[pos]-=np.repeat(120*q,len(theta))
        self.q=self.ops[0].shape[1]
a.Patch=Patch

class Family:
    def __init__(self,cfg,times,seed):
        self.cfg=cfg;self.times=times
        y=np.unique(np.r_[a.s.hits(np.array(cfg["knots"]),cfg["off"]),cfg["ys"]])
        theta=np.unique(np.r_[0.,a.l,a.l*(np.arange(cfg["angles"])+cfg["shift"])/cfg["angles"],cfg["xs"]])
        self.obj=[Patch(cfg,t,y,theta,(1-t)*seed[0]+t*seed[1]) for t in times]
        o=self.obj[0];self.k=o.k+1;self.p=o.p;self.q=o.q
        self.n=sum(z.n for z in self.obj);self.total=self.k+2*self.p+3*self.q
        self.maps=[self.mapping(t) for t in times]
    def mapping(self,t):
        k,p,q=self.k,self.p,self.q
        rows=list(range(k));cols=list(range(k));data=[1.]*k
        for j,v in enumerate([1-t,t]):
            rows.extend(range(k,k+p));cols.extend(range(k+j*p,k+(j+1)*p));data.extend([v]*p)
        for j,v in enumerate([2*(t-.5)*(t-1),4*t*(1-t),2*t*(t-.5)]):
            rows.extend(range(k+p,k+p+q));cols.extend(range(k+2*p+j*q,k+2*p+(j+1)*q));data.extend([v]*q)
        return sp.csr_matrix((data,(rows,cols)),shape=(k+p+q,self.total))
    def evaluate(self,x,jac=False,info=False):
        v=[o.evaluate(M@x,jac,info) for o,M in zip(self.obj,self.maps)]
        if info:return [[d["potential_hessian"],d["potential_norm"],d["focal"][0],d["nest"][0],d["radius"][0]] for d in v]
        if jac:return np.concatenate([q[0] for q in v]),sp.vstack([q[1]@M for q,M in zip(v,self.maps)],format="csr")
        return np.concatenate(v)
    def initial(self,X,seed):
        cfg=self.cfg;k=self.k;p=self.p
        old=dict(cfg,potential_modes=cfg["source_potential_modes"])
        d=(len(X)-k)//2;controls=[]
        y=np.unique(np.r_[np.linspace(0,1,257),cfg["knots"]])
        theta=np.linspace(0,a.l,65)
        U=np.cos(2*np.outer(theta,np.arange(cfg["potential_modes"]+1)))
        F=free(cfg)(y)
        for t in [0.,.5,1.]:
            v=(1-t)*X[k:k+d]+t*X[k+d:]
            s=(1-t)*seed[0]+t*seed[1]
            before=Base(old,t,y,theta,s)
            after=Patch(cfg,t,y,theta,s)
            scalar=before.ops[0]@v[p:]+before.base[0]+X[0]*before.unit[0]
            scalar-=after.base[0]+X[0]*after.unit[0]
            modes=np.linalg.lstsq(U,scalar.reshape(len(y),len(theta)).T,rcond=1.e-13)[0].T
            coeff=np.linalg.lstsq(F,modes,rcond=1.e-13)[0]
            controls.append(coeff.ravel())
        return np.r_[X[:k],X[k:k+p],X[k+d:k+d+p],*controls]

def inspect_family(cfg,seed,x):
    o=Family(cfg,[0,1],seed)
    y=np.unique(np.r_[a.s.hits(np.array(cfg["knots"]),[.043,.297,.573,.814,.967]),.00001,.0002,.998,.99997])
    theta=np.unique(np.r_[0.,a.l,a.l*(np.arange(177)+.381)/177]);rows=[]
    for t in np.arange(9)/8:
        X=o.mapping(t)@x;r=[]
        for yy in np.array_split(y,12):
            z=Patch(cfg,t,yy,theta,(1-t)*seed[0]+t*seed[1]);r.append(z.evaluate(X,info=True))
        h=max(r,key=lambda q:q["potential_hessian"])
        rows.append(dict(t=float(t),hess=h["potential_hessian"],hess_at=h["potential_at"],
            norm=max(q["potential_norm"] for q in r),monotone=min(q["potential_monotone"] for q in r),
            focus=max(q["focal"] for q in r),nest=max(q["nest"] for q in r),radius=max(q["radius"] for q in r),
            horizontal=min(q["horizontal"] for q in r),period=float(x[0])))
    return rows

def main():
    a.install();a.install_patch()
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    v=np.load(f,allow_pickle=False);seed=v["seed"];X=v["X"];x=X if "waist_jet" in v else None;rows=[]
    for j,st in enumerate(cfg["schedule"]):
        cfg.update(st);o=Family(cfg,cfg["times"],seed)
        if x is None:x=o.initial(X,seed)
        a.s.log("WAIST_AREA_START",stage=j,actual=o.evaluate(x,info=True),sites=o.n,unknowns=len(x))
        x=a.s.solve(o,x,cfg)
        f=dest/f"waist-potential-{j}.npz"
        np.savez_compressed(f,X=x,seed=seed,waist_jet=True,scalar_times=np.array([0.,.5,1.]))
        checks=inspect_family(cfg,seed,x)
        row=dict(stage=j,sha=hashlib.sha256(f.read_bytes()).hexdigest(),checks=checks)
        a.s.log("WAIST_AREA",**row);rows.append(row)
        (dest/"waist-area.json").write_text(json.dumps(rows))
        for q in checks:
            for y,b in [q["hess_at"],q["focus"][1:],q["nest"][1:]]:
                if not np.any(np.isclose(cfg["ys"],y,atol=.0003)):cfg["ys"].append(y)
                if not np.any(np.isclose(cfg["xs"],b,atol=.001)):cfg["xs"].append(b)
if __name__=="__main__":main()
