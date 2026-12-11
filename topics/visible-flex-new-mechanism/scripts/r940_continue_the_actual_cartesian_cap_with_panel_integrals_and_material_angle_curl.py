"""Continue the attained Cartesian cap with panel integrals and an actual material-angle equation."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
import json,sys,hashlib
import r940_control_the_complete_material_metric_by_the_potential_norm_and_angular_curl as gn
import r940_integrate_the_actual_cartesian_curvature_on_each_spline_panel as panel
c=gn.c
a=c.a
p=a.p
class FineIntegrals(panel.Integrals):
    def __init__(self,cfg,seed,radial=12,angular=64):
        super().__init__(cfg,seed,radial,angular//4)
a.Integrals=FineIntegrals

class Family(c.Family):
    def evaluate(self,x,jac=False,info=False):
        if not info:return super().evaluate(x,jac,False)
        rows=[]
        for i,o in enumerate(self.f.obj):
            local,q,J,M,r=self.physical(x,i)
            v=o.evaluate(local,info=True)
            rows.append([v["relative_norm"],v["potential_norm"],v["potential_hessian"],v["focal"][0]])
        return rows

def inspect_family(cfg,seed,x,integral):
    y=p.hits(np.array(cfg["knots"]),[.043,.297,.573,.814,.967])
    y=np.unique(np.r_[y,.00001,.0002,.998,.99997])
    n=cfg["nodes"];idx=np.unique(np.r_[0,n//4,5:n//4:16]).astype(int)
    times=np.arange(9)/8;o=Family(cfg,times,seed,integral)
    fine=a.Integrals(cfg,seed,24,128);rows=[]
    for i,t in enumerate(times):
        local,q,J,M,r=o.physical(x,i);checks=[];maxrad=0.
        for yy in np.array_split(y,12):
            z=p.Patch(cfg,t,yy,idx,(1-t)*seed[0]+t*seed[1])
            v=z.evaluate(local,info=True);_,h,_=z.split(local)
            maxrad=max(maxrad,float(np.max(p.norm(z.g.jets(h)[0][0]))));checks.append(v)
        h=max(checks,key=lambda z:z["potential_hessian"]);f=max(checks,key=lambda z:z["focal"][0])
        g=max(checks,key=lambda z:z["angle_curl"])
        error=fine.value(local[o.k:o.k+o.p],t)-np.array([x[0],x[-1]])
        rows.append(dict(t=float(t),angle_curl=g["angle_curl"],relative_norm=g["relative_norm"],angle_curl_at=g["angle_curl_at"],
            hess=h["potential_hessian"],hess_at=h["potential_at"],norm=max(v["potential_norm"] for v in checks),
            focus=f["focal"],radius=maxrad,monotone=min(v["potential_monotone"] for v in checks),
            area=float(x[0]),mean_curvature=float(x[-1]),pole=h["pole"],root=q.tolist(),
            root_residual=r.tolist(),root_singular=float(np.linalg.svd(M,compute_uv=False)[-1]),
            independent_integral_error=error.tolist()))
    return rows

def main():
    a.regular.joined.locate();p.inactive_geometry()
    gn.old_evaluate=p.Patch.evaluate;p.Patch.evaluate=gn.evaluate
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
                    x[0]=X[0];o.warm=[None]*len(o.times);o.evaluate(x)
            local=o.physical(x,0)[0];gn.derivative_audit(o.f.obj[0],local)
        p.log("CARTESIAN_CURL_START",stage=j,actual=o.evaluate(x,info=True),unknowns=len(x),sites=o.N)
        def checkpoint(z,iteration,cost,mu):
            target=out/"cartesian-curl-live.npz";temp=out/"cartesian-curl-live.tmp"
            with temp.open("wb") as handle:
                np.savez_compressed(handle,X=z,seed=seed,B=integral.B,axes=np.array(integral.axes),
                    cartesian_implicit=True,quad=np.array([12,16]),nodes=cfg["nodes"],
                    stage=j,iteration=iteration,cost=cost,mu=mu)
            temp.replace(target)
            p.log("PHYSICAL_CHECKPOINT",stage=j,iteration=iteration,cost=cost,mu=mu,
                sha=hashlib.sha256(target.read_bytes()).hexdigest())
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=c.clock.solve(o,x)
        file=out/f"cartesian-curl-{j}.npz"
        np.savez_compressed(file,X=x,seed=seed,B=integral.B,axes=np.array(integral.axes),
            cartesian_implicit=True,quad=np.array([12,16]),nodes=cfg['nodes'])
        checks=inspect_family(cfg,seed,x,integral)
        row=dict(stage=j,sha=hashlib.sha256(file.read_bytes()).hexdigest(),checks=checks)
        rows.append(row);p.log("CARTESIAN_CURL_METRIC",**row)
        (out/"cartesian-curl.json").write_text(json.dumps(rows))
        for q in checks:
            for y,angle in [q["angle_curl_at"],q["hess_at"],q["focus"][1:3]]:
                if not np.any(np.isclose(cfg["ys"],y,atol=.0003)):cfg["ys"].append(y)
                if not np.any(np.isclose(cfg["xs"],angle,atol=.001)):cfg["xs"].append(angle)
if __name__=="__main__":main()
