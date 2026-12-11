"""The physical family with both mirror lengths, area and total mean curvature imposed."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import CubicSpline
import json,sys,hashlib
import r940_free_the_actual_material_angle_with_its_necessary_waist_jet_and_optimize_three_relative_gram_components as free
import r940_price_both_actual_mirror_lengths_against_the_same_common_profile_and_build_physical_corrections as axes
driver=free.driver
w=free.w
log=free.log

weighted=free.weighted
class InwardGeometry:
    """Use only the true physical graph. No obsolete auxiliary meridian chart or its guards."""
    def __init__(self,grid,cfg,t):
        self.grid=grid;self.cfg=cfg;self.time=t;self.body=self
        self.y=grid.y;self.ix=grid.ix
        self.n=grid.n;self.p=grid.ops[0].shape[1];self.k=0
    def evaluate(self,h,jac=False,info=False):
        o=self.grid;cfg=self.cfg
        H,U,A,B,C,AA=np.stack([O@h for O in o.ops[:6]])+o.base[:6]
        Z=o.vertical[0];V=o.vertical[2];T=o.vertical[5]
        rho=H+AA
        if np.min(rho)<=0:raise ValueError("horizontal convex section")
        speed=np.hypot(V,U)
        c=V/(rho*speed);b=C/speed;tau=(U*T-B*V)/speed**3
        s12=-c*b;s22=tau+c*b*b
        middle=.5*(c+s22);gap=np.hypot(.5*(c-s22),s12)
        radius=np.sqrt(H*H+A*A+Z*Z);R=cfg["R"]
        if info:
            def peak(x):
                j=int(np.argmax(x));iy,ia=divmod(j,len(self.ix))
                return [float(x[j]),float(self.y[iy]),float(self.ix[ia])]
            return dict(focal=peak(R*(abs(middle)+gap)),nest=peak(R*abs(tau)),radius=peak(radius),
                horizontal=float(np.min(rho/np.repeat(np.cos(np.pi*self.y/2),len(self.ix)))),
                pole=[cfg["height"],cfg["height"]/cfg["pole"]**2])
        vals=[];rows=[]
        def push(excess,weight,sharp,coeff):
            width=sharp*cfg["shoulder"]
            r=np.hypot(excess,width)
            value=np.where(excess>=0,.5*(r+excess),.5*width*width/np.maximum(r-excess,1.e-35))
            vals.append(weight*value)
            if jac:
                gain=weight*value/r
                rows.append(sum(weighted(o.ops[i],gain*x) for i,x in coeff.items()))
        def form(dc,db,dt):
            dr=-dc*c/rho
            return {0:dr,5:dr,1:-(dc*c+db*b+3*dt*tau)*U/speed**2+dt*T/speed**3,
                3:-dt*V/speed**3,4:db/speed}
        angle=.5*np.arctan2(2*s12,c-s22)
        zero=np.zeros(self.n)
        for sign in [1,-1]:
            m,n=np.cos(angle),np.sin(angle)
            if sign<0:m,n=-n,m
            e=m-b*n
            push(sign*R*(middle+sign*gap)-cfg["focus"],cfg["bend"],cfg["hinge"],
                form(sign*R*e*e,-2*sign*R*c*e*n,sign*R*n*n))
            push(sign*R*tau-cfg["focus"],cfg["bend"],cfg["hinge"],
                form(zero,zero,sign*R+zero))
        if self.time==0:
            push(radius-cfg["outer"],cfg["price"],cfg["radial_soft"],{0:H/radius,2:A/radius})
        if not jac:return np.concatenate(vals)
        M=sp.vstack(rows,format="csr");M.eliminate_zeros()
        return np.concatenate(vals),M

def restore_charts(o,x):
    """Reduce only in the actual local material fields, with physical and common data frozen."""
    from scipy.linalg import cho_factor,cho_solve
    cfg=o.cfg
    assert np.all(np.asarray(o.times)==np.asarray(cfg["scalar_times"]))
    x=x.copy()
    q=o.f.obj[0].q
    for i,patch in enumerate(o.f.obj):
        v=o.physical(x,i)[0]
        before=patch.evaluate(v,info=True)
        mu=.00002;history=[]
        for j in range(cfg["chart_steps"]):
            f,A=patch.evaluate(v,True)
            U=A[:,-q:]
            H=(U.T@U).toarray();g=U.T@f
            s=np.sqrt(np.maximum(np.diag(H),1.e-13))
            H=(H/s[:,None])/s[None,:]
            c=f@f
            accepted=False
            for trial in range(8):
                d=cho_solve(cho_factor(H+mu*np.eye(q),lower=True),-g/s)/s
                u=v.copy();u[-q:]+=d
                try:b=patch.evaluate(u)
                except ValueError:mu*=7;continue
                if b@b<c:
                    accepted=True;v=u;history.append(float(b@b));mu=max(.25*mu,1.e-10);break
                mu*=7
            if not accepted:break
        offset=len(x)-(len(o.times)-i)*q
        x[offset:offset+q]=v[-q:]
        assert np.max(abs(o.physical(x,i)[0]-v))<1.e-8
        log("ACTUAL_CHART_ONLY",time=float(o.times[i]),before=before,after=patch.evaluate(v,info=True),cost=history)
    return x

def normal(A,f,B,J,M,D,k,p):
    # Local layout for E is A, b, S, h, potential, angle.
    active=np.diff(A.indptr)>0
    A=A[active].tocsr();f=f[active]
    d=A.shape[1]+1;front=k+1+p
    assert B.shape==(p,4) and D.shape==(4,k+1)
    response=np.linalg.solve(M,np.hstack([D,-J]))
    H=np.zeros((d,d));g=np.zeros(d)
    U=A[:,k+p:].tocsr()
    H[front:,front:]=(U.T@U).toarray()
    g[front:]=np.asarray(U.T@f).ravel()
    for start in range(0,len(f),3072):
        end=min(start+3072,len(f));P=A[start:end,:k+p]
        L=np.asarray(P[:,k:]@B)
        Y=L@response
        Y[:,:k]+=P[:,:k].toarray()
        Y[:,k+1:]+=P[:,k:].toarray()
        H[:front,:front]+=Y.T@Y
        H[front:,:front]+=np.asarray(U[start:end].T@Y)
        g[:front]+=Y.T@f[start:end]
    H[:front,front:]=H[front:,:front].T
    return H,g

class Family(driver.Family):
    def physical(self,x,i):
        t=self.times[i];k=self.k;p=self.p
        target,D=self.integrals.target.all(x)
        v=self.maps[i]@x
        z,lam,J,M,err=self.integrals.correct(v[k:k+p],t,target,self.integrals.B,self.warm[i])
        self.warm[i]=lam;v[k:k+p]=z
        return v,lam,J,M,err
    def evaluate(self,x,jac=False,info=False):
        total=0.;worst=0.;rows=[]
        if jac:
            H=np.zeros((len(x),len(x)));gradient=np.zeros(len(x))
            D=self.integrals.target.all(x)[1]
        for i,(o,T) in enumerate(zip(self.f.obj,self.maps)):
            v,lam,J,M,err=self.physical(x,i)
            raw=o.evaluate(v,jac,info)
            if info:
                rows.append(raw);continue
            if jac:f,A=raw
            else:f=raw
            total+=float(f@f);worst=max(worst,float(np.max(abs(f))))
            if not jac:continue
            local_h,local_g=normal(A,f,self.integrals.B,J,M,D,self.k,self.p)
            E=driver.clock.augmented_map(T,self.k,self.k)
            h,g=driver.clock.transport_normal(local_h,local_g,E)
            H+=h;gradient+=g
        if info:return rows
        if jac:return total,worst,gradient,H
        return total,worst

def initialize(data,o,integral,cfg):
    if "angle_modes" in data:return free.reg.refine_times(data,o)
    X=data["X"];k=o.k;p=o.p;q0=o.f.obj[0].nphi
    nh=len(data["physical_times"]);nf=len(data["scalar_times"])
    phi=CubicSpline(data["scalar_times"],X[k+1+nh*p:].reshape(nf,q0),axis=0)
    H=CubicSpline(data["times"],data["restored"],axis=0)
    controls=H(o.f.physical_times)
    assert np.all(np.isfinite(controls))
    pieces=[]
    for t in o.f.scalar_times:
        scalar=phi(t)
        actual=H(t)
        angle=free.fit_angle(cfg,t,data["seed"],np.r_[X[:k],actual,scalar])
        pieces.append(np.r_[scalar,angle])
    return np.r_[X[:k+1],controls.ravel(),*pieces]

def audit(o,x):
    v=np.random.default_rng(741).normal(size=len(x));v/=np.linalg.norm(v)
    i=int(len(o.times)//2)
    loc,q,J,M,err=o.physical(x,i);f,A=o.f.obj[i].evaluate(loc,True)
    target,D=o.integrals.target.all(x)
    T=o.maps[i];k=o.k;p=o.p
    dv=T@v
    response=np.linalg.solve(M,D@v[:k+1]-J@dv[k:k+p])
    dv[k:k+p]+=o.integrals.B@response
    exact=A@dv
    local_h,local_g=normal(A,f,o.integrals.B,J,M,D,k,p)
    E=driver.clock.augmented_map(T,k,k)
    H,g=driver.clock.transport_normal(local_h,local_g,E)
    report=[]
    for step in [1.e-6,1.e-7,1.e-8]:
        try:
            plus=o.physical(x+step*v,i)[0];minus=o.physical(x-step*v,i)[0]
            fd=(o.f.obj[i].evaluate(plus)-o.f.obj[i].evaluate(minus))/(2*step)
            report.append(dict(step=step,error=float(np.linalg.norm(fd-exact)/np.linalg.norm(exact))))
        except ValueError as ex:report.append(dict(step=step,guard=str(ex)))
    log("FOUR_IMPLICIT_DERIVATIVE",time=float(o.times[i]),rows=report,
        normal_form=float(v@H@v),direct_form=float(exact@exact),
        derivative=float(g@v),direct_derivative=float(f@exact),root_error=err.tolist())
    if min(r["error"] for r in report if "error" in r)>3.e-5:raise ValueError("four implicit derivative audit")

def checks(cfg,x,seed,integral):
    fine=dict(cfg,angles=19,shift=.715,off=[.173,.689])
    independent=axes.Four(cfg,32,96)
    target,D=independent.target.all(x)
    y=np.unique(np.r_[w.a.s.hits(np.array(cfg["knots"]),[.033,.243,.419,.677,.877,.974]),
        cfg["ys"],.00001,.0002,.998,.99997])
    angles=np.unique(np.r_[0.,np.pi/2,np.pi/2*(np.arange(151)+.329)/151])
    rows=[]
    for t in np.arange(9)/8:
        o=Family(fine,[t],seed,integral)
        local,lam,J,M,err=o.physical(x,0)
        values=[]
        for yy in np.array_split(y,7):
            patch=free.Patch(cfg,t,yy,angles,(1-t)*seed[0]+t*seed[1])
            values.append(patch.evaluate(local,info=True))
        worst=max(values,key=lambda z:z["registered"])
        h=local[o.k:o.k+o.p];diff=independent.value(h,t)-target
        row=dict(time=float(t),registered=worst["registered"],registered_at=worst["registered_at"],
            root_singular=float(np.linalg.svd(M,compute_uv=False)[-1]),root_residual=err.tolist(),
            independent_integral_error=diff.tolist(),target=target.tolist())
        for z in ["focus","nest","radius","relative_norm","angle_cross","angle_norm","upper","lower"]:
            row[z]=max(r[z] for r in values)
        for z in ["jacobian","horizontal","monotone"]:
            row[z]=min(r[z] for r in values)
        rows.append(row)
    return rows
def main():
    free.install_geometry();w.Patch=free.Patch;w.Family=free.Family
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    file=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(file,allow_pickle=False);seed=data["seed"]
    if cfg.get("source_basis"):
        extended=free.refine_space(dict(X=data["X"],B=data["B4"],axes=np.arange(4),seed=data["seed"],
            angle_modes=data["angle_modes"],physical_times=data["physical_times"],scalar_times=data["scalar_times"]),cfg)
        extended["B4"]=extended.pop("B")
        assert np.linalg.matrix_rank(extended["B4"])==4
        data=extended
    if cfg.get("shoulder"):free.PhysicalGeometry=InwardGeometry
    integral=axes.Four(cfg,cfg["radial_order"],cfg["angular_order"])
    integral.B=data["B4"]
    x=None;rows=[]
    def save(path,z,**kw):
        temp=out/"four-current.tmp"
        with temp.open("wb") as handle:
            np.savez_compressed(handle,X=z,seed=seed,B4=integral.B,implicit_four=True,
                quad=np.array([cfg["radial_order"],cfg["angular_order"]]),
                physical_times=np.array(cfg["physical_times"]),scalar_times=np.array(cfg["scalar_times"]),
                angle_modes=cfg["angle_modes"],**kw)
        temp.replace(path)
        return hashlib.sha256(path.read_bytes()).hexdigest()
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage);o=Family(cfg,cfg["times"],seed,integral)
        if x is None:
            x=initialize(data,o,integral,cfg)
            assert len(x)==o.total
            if cfg.get("chart_steps"):
                x=restore_charts(o,x)
                log("ACTUAL_CHART_RESTORED",sha=save(out/"chart-restored.npz",x))
            log("FOUR_INPUT",sha=save(out/"four-input.npz",x),unknowns=len(x),sites=o.n)
            initial=o.evaluate(x,info=True)
            log("FOUR_ACTUAL_BASELINE",checks=initial)
            free.audit(o.f.obj[0],o.physical(x,0)[0])
            audit(o,x)
        def checkpoint(z,iteration,cost,mu):
            sha=save(out/"four-live.npz",z,stage=j,iteration=iteration,cost=cost,mu=mu)
            log("PHYSICAL_CHECKPOINT",stage=j,iteration=iteration,cost=cost,mu=mu,sha=sha)
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=driver.clock.solve(o,x)
        sha=save(out/f"four-angle-{j}.npz",x)
        del o
        check=checks(cfg,x,seed,integral)
        row=dict(stage=j,sha=sha,checks=check)
        rows.append(row);log("FOUR_REGISTERED_CAP",**row)
        (out/"four-actual.json").write_text(json.dumps(rows))
        for r in check:
            for y,a in [r["registered_at"],r["focus"][1:3],r["nest"][1:3]]:
                if not np.any(np.isclose(cfg["ys"],y,atol=.0003)):cfg["ys"].append(y)
                if not np.any(np.isclose(cfg["xs"],a,atol=.001)):cfg["xs"].append(a)
if __name__=="__main__":main()
