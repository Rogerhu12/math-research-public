"""Correct the actual support with the four physical targets and comparison profile frozen."""
from pathlib import Path
import json,sys,hashlib
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import CubicSpline
import r940_solve_the_complete_registered_metric_on_the_four_integral_physical_branch as joint
free=joint.free
driver=free.driver
axes=joint.axes
a=free.w.a
log=free.log

class Grid:
    def __init__(self,cfg,y,theta):
        _,ops,b=a.support(cfg,0.,y,theta)
        self.ops=ops[:6];self.base0=b[:6]
        _,_,after=a.support(cfg,1.,y,theta)
        self.change=after[:6]-self.base0;self.cfg=cfg
        self.y=y;self.ix=theta;self.n=len(y)*len(theta)
        u=np.repeat(y,len(theta));l=np.pi/2
        h=cfg["height"]
        self.vertical={0:h*np.sin(l*u),2:l*h*np.cos(l*u),5:-l*l*h*np.sin(l*u)}
    def object(self,t):
        self.base=self.base0+t*self.change
        return free.PhysicalGeometry(self,self.cfg,t)

class Family:
    def __init__(self,cfg,grid,times,abscissas,integral,B,target,raw):
        self.cfg=cfg;self.grid=grid;self.times=times;self.integral=integral;self.B=B;self.target=target
        self.P=CubicSpline(abscissas,np.eye(len(abscissas)),axis=0)(times)
        self.raw=raw.copy();self.p=B.shape[0]
        self.n=self.N=grid.n*len(times)
        self.warm=[None]*len(times)
        freq=2*np.arange(cfg["modes"]+1)
        self.price=np.tile(cfg["stay"]*(1+freq*freq),len(raw)//len(freq))
    def evaluate(self,x,jac=False):
        e=self.price*(x-self.raw);cost=float(e@e);peak=0.
        if jac:H=np.diag(self.price*self.price);gradient=self.price*e
        for i,t in enumerate(self.times):
            b=self.P[i];p=self.p
            v=b@x.reshape(-1,p)
            h,lam,J,M,err=self.integral.correct(v,t,self.target,self.B,self.warm[i])
            self.warm[i]=lam
            z=self.grid.object(t)
            val=z.evaluate(h,jac)
            if jac:r,A=val
            else:r=val
            peak=max(peak,float(np.max(abs(r))));cost+=float(r@r)
            if not jac:continue
            nz=np.flatnonzero(r)
            if len(nz)==0:continue
            T=A[nz].toarray()
            T-=(T@self.B)@np.linalg.solve(M,J)
            mat=T.T@T;g=T.T@r[nz]
            for j,c in enumerate(b):
                if c==0:continue
                I=slice(j*p,(j+1)*p)
                gradient[I]+=c*g
                for l,d in enumerate(b):
                    if d!=0:H[I,l*p:(l+1)*p]+=c*d*mat
        if jac:return cost,peak,gradient,H
        return cost,peak

def independent(cfg,x,abscissas,integral,B,target,clocks):
    y=np.unique(np.r_[a.s.hits(np.array(cfg["knots"]),np.linspace(.029,.973,9)),.000002,.999997,cfg["ys"]])
    theta=np.unique(np.r_[0.,np.pi/2,(np.arange(187)+.373)*np.pi/374])
    grids=[Grid(cfg,q,theta) for q in np.array_split(y,9)]
    values=CubicSpline(abscissas,x.reshape(len(abscissas),-1),axis=0)(clocks)
    rows=[];restored=[];roots=[]
    for t,v in zip(clocks,values):
        h,lam,J,M,err=integral.correct(v,t,target,B)
        restored.append(h);roots.append(lam)
        r=[g.object(t).evaluate(h,info=True) for g in grids]
        row=dict(time=float(t),root_singular=float(np.linalg.svd(M,compute_uv=False)[-1]),
            root_residual=err.tolist(),horizontal=min(q["horizontal"] for q in r))
        for key in ["focal","nest","radius"]:row[key]=max(q[key] for q in r)
        rows.append(row)
    return rows,np.stack(restored),np.stack(roots)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    inp=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(inp.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(inp,allow_pickle=False)
    X=data["X"].copy();B=data["B4"];p=B.shape[0]
    abscissas=data["physical_times"];n=len(abscissas)
    integral=axes.Four(cfg,16,72);fine=axes.Four(cfg,28,104)
    target=fine.target.all(X)[0];k=fine.target.k
    raw=X[k+1:k+1+n*p].copy();x=raw.copy()
    if cfg.get("dense"):
        fine.B=B
        clocks=np.arange(257)/256
        vals=CubicSpline(abscissas,x.reshape(n,p),axis=0)(clocks)
        rows=[];roots=[];rhs=[];singular=[]
        for i,(t,v) in enumerate(zip(clocks,vals)):
            h,lam,J,M,err=fine.correct(v,t,target,B)
            if i%8==0:
                assert np.max(abs(h-data["restored"][i//8]))<1.e-11
                h=data["restored"][i//8].copy()
                lam=data["lambdas"][i//8].copy()
            rows.append(h);roots.append(lam);rhs.append(err)
            singular.append(np.linalg.svd(M,compute_uv=False)[-1])
        file=out/"dense-actual.npz"
        np.savez_compressed(file,X=X,seed=data["seed"],B4=B,physical_times=abscissas,
            scalar_times=data["scalar_times"],angle_modes=data["angle_modes"],quad=np.array([28,104]),
            target=target,times=clocks,restored=np.stack(rows),lambdas=np.stack(roots))
        log("DENSE_ACTUAL",sha=hashlib.sha256(file.read_bytes()).hexdigest(),slabs=256,
            max_error=float(np.max(np.abs(rhs))),min_singular=float(min(singular)),target=target.tolist())
        free.install_geometry();joint.w.Patch=free.Patch;joint.w.Family=free.Family
        cfg.update(cfg["evaluation"])
        checks=joint.checks(cfg,X,data["seed"],fine)
        log("REPAIRED_SPECTRUM",checks=checks)
        (out/"actual-spectrum.json").write_text(json.dumps(checks))
        return
    rows=[]
    def save(file,z,**kw):
        full=X.copy();full[k+1:k+1+n*p]=z
        temp=out/"repair.tmp"
        with temp.open("wb") as handle:
            np.savez_compressed(handle,X=full,B4=B,target=target,seed=data["seed"],
                physical_times=abscissas,scalar_times=data["scalar_times"],angle_modes=data["angle_modes"],**kw)
        temp.replace(file)
        return hashlib.sha256(file.read_bytes()).hexdigest()
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        y=np.unique(np.r_[a.s.hits(np.array(cfg["knots"]),cfg["off"]),cfg["ys"]])
        theta=np.unique(np.r_[0.,np.pi/2,(np.arange(cfg["angles"])+cfg["shift"])*np.pi/(2*cfg["angles"]),cfg["xs"]])
        o=Family(cfg,Grid(cfg,y,theta),cfg["times"],abscissas,integral,B,target,raw)
        def checkpoint(v,iteration,cost,mu):
            sha=save(out/"shape-live.npz",v,stage=j,iteration=iteration,cost=cost,mu=mu)
            log("PHYSICAL_CHECKPOINT",stage=j,iteration=iteration,cost=cost,mu=mu,sha=sha)
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=driver.clock.solve(o,x)
        del o
        clocks=np.arange(cfg["slabs"]+1)/cfg["slabs"]
        checks,values,roots=independent(cfg,x,abscissas,fine,B,target,clocks)
        sha=save(out/f"four-geometry-{j}.npz",x,restored=values,times=clocks,lambdas=roots,quad=np.array([28,104]))
        peak=max(checks,key=lambda q:q["focal"][0]);tmax=max(checks,key=lambda q:q["nest"][0])
        row=dict(stage=j,sha=sha,initial=checks[0],last=checks[-1],worst=peak,worst_nest=tmax,
            target=target.tolist(),max_correction=float(np.max(abs(x-raw))),
            min_root=min(q["root_singular"] for q in checks),min_horizontal=min(q["horizontal"] for q in checks),
            root_error=max(max(map(abs,q["root_residual"])) for q in checks))
        log("FOUR_PHYSICAL_GUARDS",**row);rows.append(dict(row,checks=checks))
        (out/"four-geometry.json").write_text(json.dumps(rows))
        for r in checks:
            for q in [r["focal"],r["nest"]]:
                if not np.any(np.isclose(cfg["ys"],q[1],atol=.0003)):cfg["ys"].append(q[1])
                if not np.any(np.isclose(cfg["xs"],q[2],atol=.001)):cfg["xs"].append(q[2])
if __name__=="__main__":main()
