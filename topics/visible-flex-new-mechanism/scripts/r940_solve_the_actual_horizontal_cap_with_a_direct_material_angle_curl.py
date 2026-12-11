"""Actual nonlinear physical time, two implicit invariants and the full common metric equations."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
import json,sys,hashlib
import r940_enforce_the_actual_waist_third_area_jet_and_free_the_scalar_time_coefficients as w
import r940_control_the_complete_material_metric_by_the_potential_norm_and_angular_curl as gn
import r940_implicit_area_and_total_mean_curvature_constraints_on_the_actual_horizontal_sphere as g
import r940_couple_the_true_material_fourier_tensor_to_a_global_cubic_family_of_physical_caps as clock

class Family:
    def __init__(self,cfg,times,seed,global_integrals):
        self.cfg=cfg;self.times=times;self.f=w.Family(cfg,times,seed)
        self.k=self.f.k;self.p=self.f.p;self.q=self.f.q
        self.n=self.N=self.f.n;self.total=self.f.total+1;self.integrals=global_integrals
        k=self.k;n=self.f.total
        E=sp.csr_matrix((np.ones(n),(np.arange(n),np.r_[0:k,k+1:n+1])),shape=(n,n+1))
        self.maps=[T@E for T in self.f.maps];self.warm=[None]*len(times)
    def physical(self,x,i):
        T=self.maps[i];v=T@x;k=self.k
        z,lam,J,M,err=self.integrals.correct(v[k:k+self.p],self.times[i],np.array([x[0],x[k]]),self.warm[i])
        self.warm[i]=lam;v[k:k+self.p]=z
        return v,lam,J,M,err
    def evaluate(self,x,jac=False,info=False):
        total=0.;worst=0.;data=[]
        if jac:H=np.zeros((len(x),len(x)));gradient=np.zeros(len(x))
        for i,(o,T) in enumerate(zip(self.f.obj,self.maps)):
            v,lam,J,M,err=self.physical(x,i)
            raw=o.evaluate(v,jac,info)
            if info:
                data.append([raw["angle_curl"],raw["relative_norm"],raw["potential_hessian"],raw["potential_norm"],raw["focal"][0],raw["nest"][0],raw["radius"][0]])
                continue
            if jac:f,A=raw
            else:f=raw
            total+=float(f@f);worst=max(worst,float(np.max(abs(f))))
            if not jac:continue
            G=A@T
            L=np.asarray(A[:,self.k:self.k+self.p]@self.integrals.B)
            R=-np.linalg.solve(M,np.asarray(T[self.k:self.k+self.p].T@J.T).T)
            R[:,0]+=np.linalg.solve(M,np.array([1.,0.]))
            R[:,self.k]+=np.linalg.solve(M,np.array([0.,1.]))
            GL=np.asarray(G.T@L);cross=GL@R
            H+=(G.T@G).toarray()+cross+cross.T+R.T@(L.T@L)@R
            gradient+=np.asarray(G.T@f).ravel()+R.T@(L.T@f)
        if info:return data
        if jac:return total,worst,gradient,H
        return total,worst

def inspect_family(cfg,seed,x,integrals):
    fine=g.Integrals(cfg,28,96)
    y=np.unique(np.r_[w.a.s.hits(np.array(cfg["knots"]),[.043,.297,.573,.814,.967]),.00001,.0002,.998,.99997])
    theta=np.unique(np.r_[0.,w.a.l,w.a.l*(np.arange(177)+.381)/177]);rows=[]
    times=np.arange(9)/8;o=Family(cfg,times,seed,integrals)
    for i,t in enumerate(times):
        X,lam,J,M,err=o.physical(x,i);r=[]
        for yy in np.array_split(y,12):
            z=w.Patch(cfg,t,yy,theta,(1-t)*seed[0]+t*seed[1]);r.append(z.evaluate(X,info=True))
        h=max(r,key=lambda q:q["potential_hessian"])
        integral_error=fine.value(X[o.k:o.k+o.p],t)-np.array([x[0],x[o.k]])
        rows.append(dict(t=float(t),angle_curl=max(q["angle_curl"] for q in r),relative_norm=max(q["relative_norm"] for q in r),angle_curl_at=max(r,key=lambda q:q["angle_curl"])["angle_curl_at"],hess=h["potential_hessian"],hess_at=h["potential_at"],
            norm=max(q["potential_norm"] for q in r),monotone=min(q["potential_monotone"] for q in r),
            focus=max(q["focal"] for q in r),nest=max(q["nest"] for q in r),radius=max(q["radius"] for q in r),
            horizontal=min(q["horizontal"] for q in r),period=float(x[0]),mean_curvature=float(x[o.k]),
            root=lam.tolist(),root_residual=err.tolist(),independent_integral_error=integral_error.tolist(),
            root_singular=float(np.linalg.svd(M,compute_uv=False)[-1])))
    return rows

def main():
    w.a.install();w.a.install_patch()
    gn.old_evaluate=w.Patch.evaluate;w.Patch.evaluate=gn.evaluate
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    file=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    v=np.load(file,allow_pickle=False);seed=v["seed"];X=v["X"]
    global_integrals=g.Integrals(cfg)
    x=None;rows=[]
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        o=Family(cfg,cfg["times"],seed,global_integrals)
        k,p=o.k,o.p
        if x is None:
            if "implicit" in v:
                x=X.copy();global_integrals.B=v["B"];global_integrals.axes=v["axes"].tolist()
            else:
                h0=X[k:k+p];h1=X[k+p:k+2*p]
                global_integrals.prepare(h0)
                f0=global_integrals.value(h0,0.);f1=global_integrals.value(h1,1.)
                target=(f0+f1)/2
                x=np.r_[X[:k],target[1],X[k:]];x[0]=target[0]
                try:o.evaluate(x)
                except ValueError:
                    x[0]=X[0];o.warm=[None]*len(o.times)
                    o.evaluate(x)
                w.a.s.log("SHARED_GLOBAL_TARGETS",old_area=float(X[0]),area=float(x[0]),
                    total_mean=float(x[k]),old_endpoints=[f0.tolist(),f1.tolist()])
        if j==0:
            gn.derivative_audit(o.f.obj[0],o.physical(x,0)[0])
            if cfg.get("derivative_only",False):return
        w.a.s.log("SUPPORT_CURL_START",stage=j,actual=o.evaluate(x,info=True),sites=o.n,unknowns=len(x))
        def checkpoint(z,iteration,cost,mu):
            target=out/"support-curl-live.npz";temp=out/"support-curl-live.tmp"
            with temp.open("wb") as handle:
                np.savez_compressed(handle,X=z,seed=seed,B=global_integrals.B,
                    axes=np.array(global_integrals.axes),implicit=True,quad=np.array([16,64]),
                    scalar_times=np.array([0.,.5,1.]),stage=j,iteration=iteration,cost=cost,mu=mu)
            temp.replace(target)
            w.a.s.log("PHYSICAL_CHECKPOINT",stage=j,iteration=iteration,cost=cost,mu=mu,
                sha=hashlib.sha256(target.read_bytes()).hexdigest())
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=clock.solve(o,x)
        file=out/f"support-curl-{j}.npz"
        np.savez_compressed(file,X=x,seed=seed,B=global_integrals.B,axes=np.array(global_integrals.axes),
            implicit=True,quad=np.array([16,64]),scalar_times=np.array([0.,.5,1.]))
        checks=inspect_family(cfg,seed,x,global_integrals)
        row=dict(stage=j,sha=hashlib.sha256(file.read_bytes()).hexdigest(),checks=checks)
        w.a.s.log("SUPPORT_CURL_METRIC",**row);rows.append(row)
        (out/"support-curl.json").write_text(json.dumps(rows))
        for q in checks:
            for y,a in [q["angle_curl_at"],q["hess_at"],q["focus"][1:],q["nest"][1:]]:
                if not np.any(np.isclose(cfg["ys"],y,atol=.0003)):cfg["ys"].append(y)
                if not np.any(np.isclose(cfg["xs"],a,atol=.001)):cfg["xs"].append(a)
if __name__=="__main__":main()
