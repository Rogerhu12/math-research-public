"""The complete Cartesian metric equations on an implicit area and mean-curvature branch."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
import json,sys,hashlib
import r940_exact_cartesian_area_and_total_mean_curvature_with_two_physical_corrections as a
import r940_couple_the_true_material_fourier_tensor_to_a_global_cubic_family_of_physical_caps as clock
p=a.p

class Family:
    def __init__(self,cfg,times,seed,integrals):
        self.cfg=cfg;self.times=times;self.f=a.regular.joined.Joined(cfg,times,seed)
        self.k=self.f.k;self.p=self.f.obj[0].p;self.q=self.f.obj[0].q
        self.n=self.N=self.f.n;self.total=len(self.f.keep)+1;self.integrals=integrals
        self.warm=[None]*len(times)
    def raw(self,x,i,jac=False):
        if jac:
            y,D=self.f.expanded(x[:-1],True)
            T=sp.hstack([self.f.maps[i]@D,sp.csr_matrix((self.k+self.p+self.q,1))],format="csr")
            return self.f.maps[i]@y,T
        return self.f.maps[i]@self.f.expanded(x[:-1])
    def physical(self,x,i,jac=False):
        if jac:v,T=self.raw(x,i,True)
        else:v=self.raw(x,i)
        h,q,J,M,r=self.integrals.correct(v[self.k:self.k+self.p],self.times[i],
            np.array([x[0],x[-1]]),self.warm[i])
        self.warm[i]=q;v[self.k:self.k+self.p]=h
        return (v,q,J,M,r,T) if jac else (v,q,J,M,r)
    def evaluate(self,x,jac=False,info=False):
        cost=0.;worst=0.;info_rows=[]
        if jac:H=np.zeros((len(x),len(x)));gradient=np.zeros(len(x))
        for i,o in enumerate(self.f.obj):
            if jac:v,q,J,M,r,T=self.physical(x,i,True)
            else:v,q,J,M,r=self.physical(x,i)
            raw=o.evaluate(v,jac,info)
            if info:
                B,geom,phi=o.split(v);Y=o.g.jets(geom)[0][0]
                info_rows.append([raw["potential_hessian"],raw["potential_norm"],raw["focal"][0],
                    float(np.max(p.norm(Y))),float(np.linalg.svd(M,compute_uv=False)[-1])])
                continue
            if jac:f,A=raw
            else:f=raw
            cost+=float(f@f);worst=max(worst,float(np.max(abs(f))))
            if not jac:continue
            G=A@T;L=np.asarray(A[:,self.k:self.k+self.p]@self.integrals.B)
            R=-np.linalg.solve(M,np.asarray(T[self.k:self.k+self.p].T@J.T).T)
            R[:,0]+=np.linalg.solve(M,np.array([1.,0.]))
            R[:,-1]+=np.linalg.solve(M,np.array([0.,1.]))
            GL=np.asarray(G.T@L);cross=GL@R
            H+=(G.T@G).toarray()+cross+cross.T+R.T@(L.T@L)@R
            gradient+=np.asarray(G.T@f).ravel()+R.T@(L.T@f)
        if info:return info_rows
        if jac:return cost,worst,gradient,H
        return cost,worst

def inspect_family(cfg,seed,x,integrals):
    y=p.hits(np.array(cfg["knots"]),[.043,.297,.573,.814,.967])
    y=np.unique(np.r_[y,.00001,.0002,.998,.99997])
    n=cfg["nodes"];idx=np.unique(np.r_[0,n//4,5:n//4:16]).astype(int)
    times=np.arange(9)/8;o=Family(cfg,times,seed,integrals)
    fine=a.Integrals(cfg,seed,24,128)
    rows=[]
    for i,t in enumerate(times):
        local,q,J,M,r=o.physical(x,i);checks=[]
        maxrad=0.
        for yy in np.array_split(y,12):
            z=p.Patch(cfg,t,yy,idx,(1-t)*seed[0]+t*seed[1])
            info=z.evaluate(local,info=True)
            _,h,_=z.split(local);X=z.g.jets(h)[0][0]
            maxrad=max(maxrad,float(np.max(p.norm(X))))
            checks.append(info)
        h=max(checks,key=lambda z:z["potential_hessian"])
        f=max(checks,key=lambda z:z["focal"][0])
        diff=fine.value(local[o.k:o.k+o.p],t)-np.array([x[0],x[-1]])
        rows.append(dict(t=float(t),hess=h["potential_hessian"],hess_at=h["potential_at"],
            norm=max(v["potential_norm"] for v in checks),focus=f["focal"],radius=maxrad,
            monotone=min(v["potential_monotone"] for v in checks),area=float(x[0]),
            mean_curvature=float(x[-1]),pole=h["pole"],root=q.tolist(),root_residual=r.tolist(),
            root_singular=float(np.linalg.svd(M,compute_uv=False)[-1]),independent_integral_error=diff.tolist()))
    return rows

def main():
    a.regular.joined.locate();p.inactive_geometry()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    file=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(file,allow_pickle=False);seed=data["seed"];X=data["X"]
    integral=a.Integrals(cfg,seed);integral.B=data["B"];integral.axes=data["axes"].tolist()
    x=None;rows=[]
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage);o=Family(cfg,cfg["phases"],seed,integral)
        if x is None:
            if "cartesian_implicit" in data:x=X.copy()
            else:
                target=data["target"];x=np.r_[o.f.pack(X),target[1]];x[0]=target[0]
                try:o.evaluate(x)
                except ValueError:
                    x[0]=X[0];o.warm=[None]*len(o.times)
                    o.evaluate(x)
                p.log("CARTESIAN_SHARED_GLOBALS",old_area=float(X[0]),area=float(x[0]),mean_curvature=float(x[-1]))
        p.log("CARTESIAN_IMPLICIT_START",stage=j,actual=o.evaluate(x,info=True),unknowns=len(x),sites=o.N)
        x=clock.solve(o,x)
        file=out/f"cartesian-implicit-{j}.npz"
        np.savez_compressed(file,X=x,seed=seed,B=integral.B,axes=np.array(integral.axes),
            cartesian_implicit=True,quad=np.array([12,64]))
        checks=inspect_family(cfg,seed,x,integral)
        row=dict(stage=j,sha=hashlib.sha256(file.read_bytes()).hexdigest(),checks=checks)
        rows.append(row);p.log("CARTESIAN_IMPLICIT_METRIC",**row)
        (out/"cartesian-implicit.json").write_text(json.dumps(rows))
        for q in checks:
            for y,angle in [q["hess_at"],q["focus"][1:3]]:
                if not np.any(np.isclose(cfg["ys"],y,atol=.0003)):cfg["ys"].append(y)
                if not np.any(np.isclose(cfg["xs"],angle,atol=.001)):cfg["xs"].append(angle)
if __name__=="__main__":main()
