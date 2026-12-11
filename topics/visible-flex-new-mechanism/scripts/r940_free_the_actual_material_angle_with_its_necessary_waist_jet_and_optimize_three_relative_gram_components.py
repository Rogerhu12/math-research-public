"""Three actual relative Gram components with the full waist jets and a free polar angle."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline,CubicSpline
import json,sys,hashlib
import r940_fit_all_three_registered_gram_components_with_the_integrated_actual_angle_jacobian as reg
driver=reg.driver
chart=reg.chart
w=reg.w
gn=reg.gn
mul=gn.mul
proj=gn.proj
weighted=gn.p.weighted
log=w.a.s.log

def angle_basis(cfg,t,y,a):
    C,S,_,rho=w.a.s.oval(cfg,t,a)
    D=cfg["height"]*np.pi/2
    K=cfg["start_K"]
    knots=cfg["angle_knots"]
    spl=BSpline(np.r_[[0.]*5,knots,[1.]*5],np.eye(len(knots)+4)[:,3:-2],5)
    f=2*np.arange(1,cfg["angle_modes"]+1)
    ops=[];base=[]
    for i,j in [(0,0),(1,0),(0,1)]:
        F=(f**i)[None,:]*np.sin(a[:,None]*f[None,:]+i*np.pi/2)
        ops.append(sp.kron(sp.csr_matrix(spl(y,j)),sp.csr_matrix(F),format="csr"))
        A=S-a if not i else rho[0]/C-1.
        B=-K*D*D*rho[i+1]/C
        q=np.outer(w.a.s.piece(y,0,j),A)+np.outer(w.a.s.piece(y,2,j),B)
        if i==1:q+=1.
        if i==0 and j==0:q+=a[None,:]
        base.append(q.ravel())
    return np.stack(base),ops

class PhysicalGeometry:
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
            u=np.maximum(excess,0.)
            vals.append(weight*np.where(u<sharp,u*u/(2*sharp),u-sharp/2))
            if jac:
                gain=weight*np.minimum(u/sharp,1.)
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

def install_geometry():
    # Grid.scales were used by legacy Hessian prices. They play no role in the registered loss.
    class Geometry:
        def __init__(self,cfg,t,y,a,seed):
            self.k=0;self.p=(len(cfg["knots"])-2)*(cfg["modes"]+1)
    w.a.Geometry=Geometry

class Patch(reg.BasePatch):
    def __init__(self,cfg,t,y,a,seed):
        p=(len(cfg["knots"])-2)*(cfg["modes"]+1)
        super().__init__(cfg,t,y,a,np.zeros(p))
        self.domain=PhysicalGeometry(self.g,cfg,t)
        self.angle_base,self.angle_ops=angle_basis(cfg,t,y,a)
        self.nphi=self.q;self.nangle=self.angle_ops[0].shape[1]
        self.q+=self.nangle
    def split(self,x):
        k=self.k+1
        return x[:k],x[k:k+self.p],x[k+self.p:k+self.p+self.nphi]
    def evaluate(self,x,jac=False,info=False):
        d=gn.fields(self,x)
        cfg=self.cfg;W=d["W0"];Wp=d["W1"]
        if d["A"]<=0 or min(np.min(d["z"]),np.min(d["delta"]),np.min(d["zy"]))<=0:
            raise ValueError("signed physical potential")
        theta,ta,tu=self.angle_base+np.stack([O@x[-self.nangle:] for O in self.angle_ops])
        orient=(ta*d["zy"]-tu*d["zx"])/d["area"]
        if orient.min()<=0:raise ValueError("physical angular graph")
        a1=d["ia"]*ta+d["ib"]*tu;a2=d["ib"]*ta+d["ic"]*tu
        V=mul(a1,d["U"])+mul(a2,d["V"])
        norm=proj(V,V)
        q=d["Q"]/W
        cross=d["q1"]*ta+d["q2"]*tu
        z=W*norm
        mid=.5*(q+z);gap=np.hypot(.5*(q-z),cross)
        high=mid+gap;low=orient*orient/high
        upper=1-1/high;lower=1/low-1
        spec=np.maximum(upper,lower)
        if info:
            raw=self.domain.evaluate(d["h"],info=True)
            j=int(np.argmax(spec));iy,ia=divmod(j,len(self.g.ix))
            return dict(registered=float(spec[j]),registered_at=[float(self.g.y[iy]),float(self.g.ix[ia])],
                jacobian=float(orient.min()),relative_norm=float(np.max(abs(q-1))),
                angle_cross=float(np.max(abs(cross))),angle_norm=float(np.max(abs(z-1))),
                upper=float(upper.max()),lower=float(lower.max()),focus=raw["focal"],
                nest=raw["nest"],radius=raw["radius"],horizontal=raw["horizontal"],
                monotone=float(d["zy"].min()))
        raw=self.domain.evaluate(d["h"],jac,False)
        price=cfg["registered"];target=cfg["strain_goal"];penalty=cfg["strain_weight"]
        sharp=cfg["strain_sharp"]
        n=self.n;k=self.k+1
        values=[raw[0] if jac else raw,price*(q-1),price*np.sqrt(2)*cross,price*(z-1)]
        if jac:
            geometry=sp.hstack([sp.csr_matrix((len(raw[0]),k)),raw[1][:,self.ids],
                sp.csr_matrix((len(raw[0]),self.q))],format="csr")
            q1=d["q1"];q2=d["q2"];grad=d["grad"]
            O=self.ops;T=self.angle_ops
            def row(first,common,one,two,scalar,angle):
                H=self.g.assemble({1:one,2:two},None,None)[:,self.ids]
                return sp.hstack([sp.csr_matrix(first[:,None]),sp.csr_matrix(common),
                    H,scalar,angle],format="csr")
            Qj=row((2*q1*self.unit[1]+2*q2*self.unit[2]-q*d["total0"])/W,
                -(q/W)[:,None]*d["Z0"],mul(-2*q1/W,grad),mul(-2*q2/W,grad),
                weighted(O[1],2*q1/W)+weighted(O[2],2*q2/W)-weighted(O[0],q*Wp/W),
                sp.csr_matrix((n,self.nangle)))
            Cj=row(a1*self.unit[1]+a2*self.unit[2],np.zeros((n,self.k)),
                -mul(q1,V)-mul(a1,grad),-mul(q2,V)-mul(a2,grad),
                weighted(O[1],a1)+weighted(O[2],a2),weighted(T[1],q1)+weighted(T[2],q2))
            Zj=row(norm*d["total0"],norm[:,None]*d["Z0"],
                mul(-2*W*a1,V),mul(-2*W*a2,V),weighted(O[0],norm*Wp),
                weighted(T[1],2*W*a1)+weighted(T[2],2*W*a2))
            matrices=[geometry,price*Qj,price*np.sqrt(2)*Cj,price*Zj]
            alpha=.5*np.arctan2(2*cross,q-z)
        if penalty>0:
            for sign,e,lam in [(1,upper,high),(-1,lower,low)]:
                excess=np.maximum(e-target,0.)
                values.append(penalty*np.where(excess<sharp,excess*excess/(2*sharp),excess-sharp/2))
                if jac:
                    c=np.cos(alpha);s=np.sin(alpha)
                    if sign<0:c,s=-s,c
                    weight=sign*penalty*np.minimum(excess/sharp,1.)/(lam*lam)
                    matrices.append(weighted(Qj,weight*c*c)+weighted(Cj,2*weight*c*s)+weighted(Zj,weight*s*s))
        if not jac:return np.concatenate(values)
        A=sp.vstack(matrices,format="csr");A.eliminate_zeros()
        return np.concatenate(values),A

class Family(reg.LocalFamily):
    def __init__(self,cfg,times,seed):
        self.cfg=cfg;self.times=times
        y=np.unique(np.r_[w.a.s.hits(np.array(cfg["knots"]),cfg["off"]),cfg["ys"]])
        a=np.unique(np.r_[0.,np.pi/2,np.pi/2*(np.arange(cfg["angles"])+cfg["shift"])/cfg["angles"],cfg["xs"]])
        self.obj=[Patch(cfg,t,y,a,(1-t)*seed[0]+t*seed[1]) for t in times]
        o=self.obj[0]
        self.k=o.k+1;self.p=o.p;self.q=o.q;self.n=sum(z.n for z in self.obj)
        self.physical_times=np.array(cfg["physical_times"]);self.scalar_times=np.array(cfg["scalar_times"])
        self.total=self.k+len(self.physical_times)*self.p+len(self.scalar_times)*self.q
        self.maps=[self.mapping(t) for t in times]

def fit_angle(cfg,t,seed,local):
    # Independent chart evaluation from the recovered actual cap, with exact waist flux.
    knots=cfg["knots"];subdiv=12
    full=np.r_[np.linspace(knots[0],knots[1],subdiv+1),
        np.concatenate([np.linspace(a,b,subdiv+1)[1:] for a,b in zip(knots[1:-1],knots[2:])])]
    y=full[1:-1]
    angles=np.linspace(0.,np.pi/2,81)
    p=(len(cfg["knots"])-2)*(cfg["modes"]+1)
    o=reg.BasePatch(cfg,t,y,angles,np.zeros(p))
    o.domain=PhysicalGeometry(o.g,cfg,t)
    d=gn.fields(o,local);n=len(y);m=len(angles)
    C,S,_,rho=w.a.s.oval(cfg,t,angles)
    edge=np.zeros((1,m))
    curl=np.vstack([edge,d["curl"].reshape(n,m),edge])
    omega=np.vstack([edge,d["wu"].reshape(n,m),edge])
    forward=chart.integrate(full,curl)
    back=chart.integrate(1-full[::-1],curl[::-1])[::-1]
    primitive=chart.integrate(full,omega)
    diff=S+primitive[-1]-angles
    r=1-y;width=cfg["registration_pole_cutoff"]/2
    z=np.clip((r-width)/width,0.,1.)
    tau=(1-z**3*(10-15*z+6*z*z))[:,None]
    tau_r=(-30*z*z*(1-z)*(1-z)/width)[:,None]
    theta=S[None,:]+primitive[1:-1]-tau*diff[None,:]
    ta=d["wa"].reshape(n,m)+(1-tau)*forward[1:-1]-tau*back[1:-1]
    tu=omega[1:-1]+tau_r*diff[None,:]
    base,ops=angle_basis(cfg,t,y,angles)
    rhs=np.stack([theta.ravel(),ta.ravel(),tu.ravel()])-base
    weights=[1.,.4,.22]
    M=sp.vstack([A*h for A,h in zip(ops,weights)],format="csr")
    b=np.concatenate([v*h for v,h in zip(rhs,weights)])
    H=(M.T@M).toarray();dscale=np.sqrt(np.maximum(np.diag(H),1.e-25))
    coeff=np.linalg.solve((H/dscale[:,None])/dscale[None,:],np.asarray(M.T@b).ravel()/dscale)/dscale
    fit=[float(np.max(abs(A@coeff-v))) for A,v in zip(ops,rhs)]
    log("FREE_ANGLE_INITIAL_PROJECTION",time=t,angle_and_first_errors=fit,coefficients=len(coeff))
    return coeff

def refine_space(data,cfg):
    if "source_basis" not in cfg:return data
    old=cfg["source_basis"]
    if "angle_modes" not in data:raise ValueError("the free angle field is required for nested refinement")
    rows=[]
    def transform(name,width,old_modes,modes):
        knots=old[name];fine=cfg[name]
        left,right=width
        assert set(knots)<=set(fine) and modes>=old_modes
        base=BSpline(np.r_[[0.]*5,knots,[1.]*5],np.eye(len(knots)+4)[:,left:-right],5)
        refined=base
        for u in sorted(set(fine)-set(knots)):refined=refined.insert_knot(u)
        assert len(refined.c)==len(fine)+4
        assert np.max(abs(refined.c[:left]))<1.e-14 and np.max(abs(refined.c[-right:]))<1.e-14
        T=refined.c[left:-right]
        test=np.unique(np.r_[fine,np.linspace(0.,1.,511)])
        after=BSpline(np.r_[[0.]*5,fine,[1.]*5],np.eye(len(fine)+4)[:,left:-right],5)
        errors=[float(np.max(abs(after(test,j)@T-base(test,j)))/max(1.,np.max(abs(base(test,j))))) for j in range(3)]
        if max(errors)>2.e-12:raise ValueError("spatial spline inclusion")
        rows.append(dict(name=name,from_modes=old_modes,to_modes=modes,jet_errors=errors))
        return sp.kron(sp.csr_matrix(T),sp.eye(modes,old_modes,format="csr"),format="csr")
    H=transform("knots",(3,3),old["modes"]+1,cfg["modes"]+1)
    F=transform("potential_knots",(4,4),old["potential_modes"]+1,cfg["potential_modes"]+1)
    T=transform("angle_knots",(3,2),old["angle_modes"],cfg["angle_modes"])
    P=transform("profile_knots",(3,3),1,1)
    U=sp.block_diag([F,T],format="csr")
    x=data["X"];nh=len(data["physical_times"]);nf=len(data["scalar_times"])
    k=1+P.shape[1];p=H.shape[1]
    physical=x[k+1:k+1+nh*p].reshape(nh,p)
    scalar=x[k+1+nh*p:].reshape(nf,U.shape[1])
    z=np.r_[x[0],P@x[1:k],x[k],(H@physical.T).T.ravel(),(U@scalar.T).T.ravel()]
    B=H@data["B"]
    log("EXACT_SPATIAL_INCLUSION",basis=rows,unknowns_before=len(x),unknowns_after=len(z),
        correction_columns=B.shape[1],correction_rank=int(np.linalg.matrix_rank(B)))
    return dict(X=z,B=B,axes=data["axes"],seed=data["seed"],physical_times=data["physical_times"],
                scalar_times=data["scalar_times"],angle_modes=cfg["angle_modes"])

def initialize(data,o,integral,cfg):
    X=data["X"];k=o.k;p=o.p;q0=o.f.obj[0].nphi
    if "angle_modes" in data:
        assert int(data["angle_modes"])==cfg["angle_modes"]
        return reg.refine_times(data,o)
    old_h=data["physical_times"] if "physical_times" in data else np.array([0.,1.])
    old_f=data["scalar_times"] if "scalar_times" in data else np.array([0.,.5,1.])
    H=CubicSpline(old_h,X[k+1:k+1+len(old_h)*p].reshape(len(old_h),p),axis=0)
    F=CubicSpline(old_f,X[k+1+len(old_h)*p:].reshape(len(old_f),q0),axis=0)
    hs=H(o.f.physical_times)
    pieces=[]
    for t in o.f.scalar_times:
        h,lam,J,M,err=integral.correct(H(t),t,np.array([X[0],X[k]]))
        scalar=F(t)
        angle=fit_angle(cfg,t,data["seed"],np.r_[X[:k],h,scalar])
        pieces.append(np.r_[scalar,angle])
    return np.r_[X[:k+1],hs.ravel(),*pieces]

def check(cfg,x,seed,integral):
    fine=dict(cfg,angular=121,angles=19,shift=.731,off=[.19,.77])
    rows=[]
    dense=driver.g.Integrals(cfg,28,96)
    for t in np.arange(9)/8:
        o=driver.Family(fine,[t],seed,integral)
        local,lam,J,M,err=o.physical(x,0)
        y=np.unique(np.r_[w.a.s.hits(np.array(cfg["knots"]),[.037,.137,.349,.617,.857,.977]),
            cfg["ys"],.00001,.0002,.998,.99997])
        a=np.unique(np.r_[0.,np.pi/2,np.pi/2*(np.arange(161)+.311)/161])
        checks=[]
        for yy in np.array_split(y,8):
            q=Patch(cfg,t,yy,a,(1-t)*seed[0]+t*seed[1])
            checks.append(q.evaluate(local,info=True))
        worst=max(checks,key=lambda z:z["registered"])
        diff=dense.value(local[o.k:o.k+o.p],t)-np.array([x[0],x[o.k]])
        row=dict(time=float(t),registered=worst["registered"],registered_at=worst["registered_at"],
            root_singular=float(np.linalg.svd(M,compute_uv=False)[-1]),root_residual=err.tolist(),
            independent_integral_error=diff.tolist(),area=float(x[0]),mean_curvature=float(x[o.k]))
        for z in ["focus","nest","radius","relative_norm","angle_cross","angle_norm","upper","lower"]:
            row[z]=max(r[z] for r in checks)
        for z in ["jacobian","horizontal","monotone"]:
            row[z]=min(r[z] for r in checks)
        rows.append(row)
        del o
    return rows

def audit(o,x):
    f,A=o.evaluate(x,True)
    v=np.random.default_rng(596).normal(size=len(x));v/=np.linalg.norm(v)
    ad=A@v;rows=[];n=o.n
    count=n*(5 if o.cfg["strain_weight"]>0 else 3)
    for h in [1.e-6,1.e-7,1.e-8]:
        try:
            fd=(o.evaluate(x+h*v)-o.evaluate(x-h*v))/(2*h)
            rows.append(dict(h=h,all_rows=float(np.linalg.norm(fd-ad)/np.linalg.norm(ad)),
                gram=float(np.linalg.norm((fd-ad)[-count:])/np.linalg.norm(ad[-count:]))))
        except ValueError as e:rows.append(dict(h=h,error=str(e)))
    log("FREE_ANGLE_DERIVATIVE",rows=rows)
    assert min(r["gram"] for r in rows if "gram" in r)<2.e-5

def main():
    install_geometry();w.Patch=Patch;w.Family=Family
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    file=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=refine_space(np.load(file,allow_pickle=False),cfg);seed=data["seed"]
    integral=driver.g.Integrals(cfg,cfg.get("radial_order",16),cfg.get("angular_order",64))
    integral.B=data["B"];integral.axes=data["axes"].tolist()
    x=None;rows=[]
    def save(path,z,**kw):
        temp=out/"angle-current.tmp"
        with temp.open("wb") as handle:
            np.savez_compressed(handle,X=z,seed=seed,B=integral.B,axes=np.array(integral.axes),
                implicit=True,quad=np.array([cfg.get("radial_order",16),cfg.get("angular_order",64)]),physical_times=np.array(cfg["physical_times"]),
                scalar_times=np.array(cfg["scalar_times"]),angle_modes=cfg["angle_modes"],**kw)
        temp.replace(path)
        return hashlib.sha256(path.read_bytes()).hexdigest()
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage);o=driver.Family(cfg,cfg["times"],seed,integral)
        if x is None:
            x=initialize(data,o,integral,cfg)
            assert len(x)==o.total
            log("FREE_ANGLE_INPUT",sha=save(out/"angle-initial.npz",x),unknowns=len(x),sites=o.n)
            audit(o.f.obj[0],o.physical(x,0)[0])
        def checkpoint(z,iteration,cost,mu):
            sha=save(out/"free-angle-live.npz",z,stage=j,iteration=iteration,cost=cost,mu=mu)
            log("PHYSICAL_CHECKPOINT",stage=j,iteration=iteration,cost=cost,mu=mu,sha=sha)
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=driver.clock.solve(o,x)
        sha=save(out/f"free-angle-{j}.npz",x)
        del o
        checks=check(cfg,x,seed,integral)
        row=dict(stage=j,sha=sha,checks=checks)
        rows.append(row);log("FREE_ANGLE_CAP",**row)
        (out/"free-angle.json").write_text(json.dumps(rows))
        for r in checks:
            for y,a in [r["registered_at"],r["focus"][1:3],r["nest"][1:3]]:
                if not np.any(np.isclose(cfg["ys"],y,atol=.0003)):cfg["ys"].append(y)
                if not np.any(np.isclose(cfg["xs"],a,atol=.001)):cfg["xs"].append(a)
if __name__=="__main__":main()
