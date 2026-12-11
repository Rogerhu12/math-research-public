"""Solve for a physical support, two regular conformal disk fields and a common scalar density."""
from pathlib import Path
import hashlib,sys,json
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline,CubicSpline
from scipy.linalg import cho_factor,cho_solve
import r940_correct_the_focal_extrema_of_the_returned_four_integral_caps_and_preserve_both_true_mirror_lengths as shape
joint=shape.joint
axes=joint.axes
free=joint.free
w=free.w
log=free.log
W=free.weighted

def profile_basis(kn,left,right):
    return BSpline(np.r_[[0.]*5,kn,[1.]*5],np.eye(len(kn)+4)[:,left:-right],5)

class Density:
    """g = exp(2 lambda(q)) (dr^2 + r^2 dTheta^2), q=r^2."""
    def __init__(self,cfg):
        self.spline=profile_basis(cfg["density_knots"],2,3)
        self.k=self.spline.c.shape[1]+1
        self.C=w.a.s.oval(cfg,0.,np.array([0.]))[0]
        self.lp=np.log(cfg["pole"]*np.pi/2)
        self.Kp=cfg["height"]**2/cfg["pole"]**4
        self.K0=cfg["start_K"]
    def fields(self,x,q):
        l0=self.lp+x[0]
        b=l0-np.log(2*self.C);d=self.Kp*np.exp(2*l0)/4
        h=1+3*b-d;a=(1-self.K0*self.C*self.C)/8
        p=1-q
        S=self.spline(q)
        z=np.log(2*self.C/(1+q))+(b+h*q)*p**3+a*q*q*p*p+S@x[1:self.k]
        dz=-1/(1+q)+h*p**3-3*(b+h*q)*p*p+2*a*q*p*(p-q)+self.spline(q,1)@x[1:self.k]
        dx=np.column_stack([(1+(3-2*d)*q)*p**3,S])
        return z,dz,dx

class Targets(Density):
    def __init__(self,cfg,order):
        super().__init__(cfg)
        self.r,self.weights=axes.gauss(np.sqrt(cfg["density_knots"]),order)
    def all(self,x):
        lam,_,D=self.fields(x,self.r**2)
        E=self.weights*np.exp(lam)
        area=E*np.exp(lam)*self.r
        L=np.sum(E);A=np.sum(area)
        J=np.zeros((4,self.k+1))
        J[0,:-1]=2*area@D
        J[1,-1]=1.
        J[2:,:-1]=E@D
        return np.array([A,x[self.k],L,L]),J

def integral(cfg,m,n,B):
    o=axes.Four(cfg,m,n);o.target=Targets(cfg,m);o.B=B
    return o

def scalar(cfg,y,a):
    # ell=-log(1-u)+U. U(1)=c is shared with the density.
    f=2*np.arange(cfg["conformal_modes"]+1)
    spl=profile_basis(cfg["conformal_knots"],3,2)
    C=w.a.s.oval(cfg,0.,np.array([0.]))[0];D=cfg["height"]*np.pi/2
    first=np.polynomial.Polynomial([0,1,0,-6,8,-3])
    second=np.polynomial.Polynomial([0,0,.5,-1,.5])
    p=(D/C-1)*first-second
    c=np.polynomial.Polynomial([0,0,0,10,-15,6])
    base=[];ops=[];common=[]
    for i,j in [(0,0),(1,0),(0,1)]:
        A=np.cos(np.outer(a,f)+i*np.pi/2)*(f**i)[None,:]
        ops.append(sp.kron(sp.csr_matrix(spl(y,j)),sp.csr_matrix(A),format="csr"))
        base.append(np.repeat((1-i)*p.deriv(j)(y),len(a)))
        common.append(np.repeat((1-i)*c.deriv(j)(y),len(a)))
    return np.array(base),np.array(common),ops

class Patch:
    def __init__(self,cfg,t,y,a,seed=None):
        self.cfg=cfg;self.t=t
        self.grid=g=shape.Grid(cfg,y,a);g.object(t)
        self.geometry=joint.InwardGeometry(g,cfg,t)
        self.density=Density(cfg);self.y=np.repeat(1-y,len(a))
        self.base,self.common,self.ops=scalar(cfg,y,a)
        self.abase,self.aops=free.angle_basis(cfg,t,y,a)
        self.n=g.n;self.p=g.ops[0].shape[1];self.k=self.density.k-1
        self.nu=self.ops[0].shape[1];self.na=self.aops[0].shape[1]
        self.q=self.nu+self.na
    def physical(self,h):
        g=self.grid
        H,U,A,B,C,AA=g.base+np.stack([O@h for O in g.ops])
        rho=H+AA
        if np.min(rho)<=0:raise ValueError("physical horizontal section")
        w=np.hypot(U,g.vertical[2])
        return U,rho,w,C/w
    def initial(self,h):
        # Linear Cauchy-Riemann system on the actual corrected surface.
        _,rho,w,b=self.physical(h)
        y=self.y;r=y/rho
        ca=W(sp.hstack([sp.csr_matrix(self.common[1][:,None]),self.ops[1]],format="csr"),r)
        aa=W(sp.hstack([sp.csr_matrix(self.common[2][:,None]),self.ops[2]],format="csr"),y/w)-W(ca,b)
        da=W(self.aops[1],r);ba=W(self.aops[2],y/w)-W(da,b)
        c=r*self.base[1];d=r*self.abase[1]
        a=(1+y*self.base[2])/w-b*c;z=y*self.abase[2]/w-b*d
        A=sp.bmat([[aa,-da],[ca,ba]],format="csr")
        rhs=-np.r_[a-d,z+c]
        weight=np.sqrt(rho*w/np.maximum(y,1.e-14))
        A=W(A,np.tile(weight,2));rhs=rhs*np.tile(weight,2)
        H=(A.T@A).toarray();g=np.asarray(A.T@rhs).ravel()
        u=H[1:,1:];s=np.sqrt(np.maximum(np.diag(u),1.e-22))
        F=cho_factor((u/s[:,None])/s[None,:]+1.e-12*np.eye(self.q),lower=True)
        X=cho_solve(F,np.column_stack([g[1:],-H[1:,0]])/s[:,None])/s[:,None]
        return X,float(H[0,0]+H[0,1:]@X[:,1]),float(g[0]-H[0,1:]@X[:,0])
    def chart(self,x):
        k=self.k+1;p=self.p
        h=x[k:k+p];s=x[k+p:k+p+self.nu];theta=x[-self.na:]
        U,Ua,Uu=self.base+x[0]*self.common+np.stack([O@s for O in self.ops])
        T,Ta,Tu=self.abase+np.stack([O@theta for O in self.aops])
        hu,rho,w,bend=self.physical(h)
        y=self.y
        c=y*Ua/rho;d=y*Ta/rho
        a=(1+y*Uu)/w-bend*c;b=y*Tu/w-bend*d
        m=a*d-b*c
        r=y*np.exp(-U)
        if min(m)<=0 or np.min(1+y*Uu)<=0 or np.max(r)>=1 or not np.isfinite(m).all():
            raise ValueError("disk folded or outside unit circle")
        return U,Uu,hu,rho,w,bend,a,b,c,d,m,r
    def evaluate(self,x,jac=False,info=False):
        k=self.k+1;p=self.p;n=self.n;cfg=self.cfg;y=self.y
        U,Uu,hu,rho,w,t,a,b,c,d,m,r=self.chart(x)
        lam,dq,dl=self.density.fields(x,r*r)
        alpha=(a-d)/np.sqrt(m);beta=(b+c)/np.sqrt(m)
        e=2*(lam-U)+np.log(m);dev=np.hypot(alpha,beta)
        l=2*np.arcsinh(dev/2)
        # Signed log eigenvalues of the physical metric relative to g are -e +/- l.
        upr=np.expm1(-e+l);low=-np.expm1(-e-l)
        h=x[k:k+p]
        if info:
            spec=np.maximum(upr,low);z=int(np.argmax(spec));i,j=divmod(z,len(self.grid.ix))
            obs=self.geometry.evaluate(h,info=True)
            return dict(registered=float(spec[z]),registered_at=[float(self.grid.y[i]),float(self.grid.ix[j])],
                focus=obs["focal"],nest=obs["nest"],radius=obs["radius"],jacobian=float(np.exp(e).min()),
                min_radial=float(np.min(1+y*Uu)),conformal=float(l.max()),log_area=float(np.max(abs(e))),
                horizontal=obs["horizontal"])
        raw=self.geometry.evaluate(h,jac,False)
        cr=cfg["conformal"];ar=cfg["log_area"]
        values=[raw[0] if jac else raw,cr*alpha,cr*beta,ar*e]
        if jac:
            def row(A,B,C,D,extra=None,common=None):
                # Linear form A da + B db + C dc + D dd + extra dU + common.
                F=C-A*t;G=D-B*t
                H=self.grid.ops
                M=W(H[1],-(A*a+B*b)*hu/w**2)-W(H[4],(A*c+B*d)/w)-W(H[0]+H[5],(F*c+G*d)/rho)
                z=F*y/rho;v=A*y/w
                common=np.zeros((n,k)) if common is None else common.copy()
                common[:,0]+=z*self.common[1]+v*self.common[2]
                S=W(self.ops[1],z)+W(self.ops[2],v)
                if extra is not None:
                    S=S+W(self.ops[0],extra);common[:,0]+=self.common[0]*extra
                T=W(self.aops[1],G*y/rho)+W(self.aops[2],B*y/w)
                return sp.hstack([sp.csr_matrix(common),M,S,T],format="csr")
            geometry=sp.hstack([sp.csr_matrix((len(raw[0]),k)),raw[1],sp.csr_matrix((len(raw[0]),self.q))],format="csr")
            v=1/np.sqrt(m);f=.5*alpha/m;g=.5*beta/m
            J1=row(v-f*d,f*c,f*b,-v-f*a)
            J2=row(-g*d,v+g*c,v+g*b,-g*a)
            J3=row(d/m,-c/m,-b/m,a/m,-2-4*r*r*dq,2*dl)
            matrices=[geometry,cr*J1,cr*J2,ar*J3]
        if cfg["strain_weight"]>0:
            for direction,s,z in [(1,upr,1+upr),(-1,low,1-low)]:
                u=np.maximum(s-cfg["strain_goal"],0.)
                sharp=cfg["strain_sharp"];price=cfg["strain_weight"]
                values.append(price*np.where(u<sharp,u*u/(2*sharp),u-.5*sharp))
                if jac:
                    gain=price*np.minimum(u/sharp,1)*z
                    slope=gain/(np.maximum(dev,1.e-20)*np.sqrt(1+.25*dev**2))
                    matrices.append(W(J1,slope*alpha)+W(J2,slope*beta)-W(J3,direction*gain))
        if not jac:return np.concatenate(values)
        Z=sp.vstack(matrices,format="csr");Z.eliminate_zeros()
        return np.concatenate(values),Z

class Family(free.reg.LocalFamily):
    def __init__(self,cfg,times,seed):
        self.cfg=cfg;self.times=times
        y=np.unique(np.r_[w.a.s.hits(np.array(cfg["knots"]),cfg["off"]),cfg["ys"]])
        a=np.unique(np.r_[0.,np.pi/2,np.pi/2*(np.arange(cfg["angles"])+cfg["shift"])/cfg["angles"],cfg["xs"]])
        self.obj=[Patch(cfg,t,y,a) for t in times]
        o=self.obj[0];self.k=o.k+1;self.p=o.p;self.q=o.q
        self.n=sum(q.n for q in self.obj)
        self.physical_times=np.array(cfg["physical_times"]);self.scalar_times=np.array(cfg["scalar_times"])
        self.total=self.k+len(self.physical_times)*self.p+len(self.scalar_times)*self.q
        self.maps=[self.mapping(t) for t in times]

def initialize(data,o,integrals,cfg):
    if "log_conformal" in data:return free.reg.refine_times(data,o)
    target=data["target"];k=o.k;p=o.p
    assert np.all(data["physical_times"]==np.array(o.times))
    H=data["restored"][np.rint((len(data["times"])-1)*np.array(o.times)).astype(int)]
    pieces=[obj.initial(h) for obj,h in zip(o.f.obj,H)]
    c=sum(rhs for _,_,rhs in pieces)/sum(lhs for _,lhs,_ in pieces)
    coords=[X[:,0]+c*X[:,1] for X,_,_ in pieces]
    v=np.zeros(k+1);v[0]=c;v[-1]=target[1]
    # Conformal scale for the actual normalized chart, initially unconstrained.
    H0=np.zeros((k-1,k-1));rhs=np.zeros(k-1)
    reports=[]
    for obj,h,z in zip(o.f.obj,H,coords):
        trial=np.r_[v[:k],h,z]
        U,_,_,_,_,_,a,b,m,n,det,r=obj.chart(trial)
        lam,_,mat=obj.density.fields(trial,r*r)
        S=mat[:,1:];H0+=S.T@S;rhs+=S.T@(U-.5*np.log(det)-lam)
        reports.append(dict(discrepancy=float(np.max(np.hypot(a-n,b+m)/np.sqrt(det))),det=float(det.min())))
    H0+=np.eye(k-1)*1.e-8
    v[1:k]=np.linalg.solve(H0,rhs)
    before=integrals.target.all(v)[0]
    # Equality-constrained fit of the common area and both lengths.
    for iteration in range(25):
        T,J=integrals.target.all(v)
        e=(T-target)[[0,2]]
        if np.max(abs(e))<5.e-14:break
        J=J[[0,2],1:k]
        Y=np.linalg.solve(H0,J.T)
        v[1:k]-=Y@np.linalg.solve(J@Y,e)
    after=integrals.target.all(v)[0]
    assert np.max(abs(after-target))<2.e-11
    log("CONFORMAL_INITIAL",reports=reports,shared_pole_constant=float(c),before=before.tolist(),after=after.tolist())
    return np.r_[v,H.ravel(),np.concatenate(coords)]

def checks(cfg,x,seed,integ):
    fine=dict(cfg,angles=17,shift=.732,off=[.13,.71])
    test=integral(cfg,32,113,integ.B)
    target=test.target.all(x)[0]
    y=np.unique(np.r_[w.a.s.hits(np.array(cfg["knots"]),[.031,.137,.365,.537,.743,.981]),
                    cfg["ys"],.00001,.0002,.998,.99997])
    theta=np.unique(np.r_[0.,np.pi/2,np.pi/2*(np.arange(163)+.352)/163])
    rows=[]
    for t in np.arange(9)/8:
        o=joint.Family(fine,[t],seed,integ)
        v,lam,J,M,err=o.physical(x,0)
        values=[Patch(cfg,t,yy,theta).evaluate(v,info=True) for yy in np.array_split(y,7)]
        worst=max(values,key=lambda q:q["registered"])
        row=dict(time=float(t),registered=worst["registered"],registered_at=worst["registered_at"],
            independent_error=(test.value(v[o.k:o.k+o.p],t)-target).tolist(),target=target.tolist(),
            min_root=float(np.linalg.svd(M,compute_uv=False)[-1]))
        for key in ["conformal","log_area","focus","nest","radius"]:row[key]=max(vv[key] for vv in values)
        for key in ["jacobian","horizontal","min_radial"]:row[key]=min(vv[key] for vv in values)
        rows.append(row)
    return rows

def envelope(cfg,x,seed,integ):
    # Compare extrema only after inverting to one common disk radius.
    r,wt=axes.gauss(np.sqrt(cfg["density_knots"]),5)
    theta=np.linspace(0.,np.pi/2,53)
    Y=np.full(len(r),-np.inf);Z=np.full(len(r),np.inf)
    at_y=np.zeros((len(r),3));at_z=np.zeros((len(r),3))
    top=0.;inv_error=0.
    fine=dict(cfg,angles=9,shift=.611,off=[.23,.86])
    for t in np.arange(9)/8:
        o=joint.Family(fine,[t],seed,integ)
        v=o.physical(x,0)[0]
        k=o.k;nu=o.f.obj[0].nu
        control=v[k+o.p:k+o.p+nu].reshape(-1,cfg["conformal_modes"]+1)
        C=w.a.s.oval(cfg,0.,np.array([0.]))[0];D=cfg["height"]*np.pi/2
        p=(D/C-1)*np.polynomial.Polynomial([0,1,0,-6,8,-3])-np.polynomial.Polynomial([0,0,.5,-1,.5])
        p+=x[0]*np.polynomial.Polynomial([0,0,0,10,-15,6])
        knots=cfg["conformal_knots"]
        for a in theta:
            c=control@np.cos(2*a*np.arange(control.shape[1]))
            U=BSpline(np.r_[[0.]*5,knots,[1.]*5],np.r_[np.zeros(3),c,np.zeros(2)],5)
            lo=np.zeros_like(r);hi=np.ones_like(r)
            for _ in range(53):
                q=.5*(lo+hi);active=(1-q)*np.exp(-p(q)-U(q))>r
                lo=np.where(active,q,lo);hi=np.where(active,hi,q)
            u=(.5*(lo+hi))[::-1]
            patch=Patch(cfg,t,u,np.array([a]))
            z,zu,_,_,_,_,A,B,E,F,m,actual=patch.chart(v)
            inv_error=max(inv_error,float(np.max(abs(actual-r[::-1]))))
            l=2*np.arcsinh(np.hypot(A-F,B+E)/(2*np.sqrt(m)))
            top=max(top,float(np.max(l)))
            b=2*z-np.log(m)
            upper=(b+l)[::-1];lower=(b-l)[::-1]
            position=np.column_stack([np.full(len(r),t),np.full(len(r),a),u[::-1]])
            at_y[upper>Y]=position[upper>Y]
            at_z[lower<Z]=position[lower<Z]
            Y=np.maximum(Y,upper);Z=np.minimum(Z,lower)
    if inv_error>1.e-11:raise ValueError("paired radius cross-check")
    eps=np.tanh(.5*(Y-Z))
    i=int(np.argmax(eps));T=integ.target.all(x)[0]
    def windows(error):
        lo=np.exp(.5*Y)/np.sqrt(1+error);hi=np.exp(.5*Z)/np.sqrt(1-error)
        if np.max(lo-hi)>0:return False,dict(pointwise=False)
        low=wt@lo;high=wt@hi
        result=dict(pointwise=True,minimum_L=float(low),maximum_L=float(high))
        L=T[2]
        if L<low or L>high:return False,result
        left=0.;right=np.max(hi*r)
        for _ in range(62):
            c=.5*(left+right)
            if wt@np.clip(c/r,lo,hi)<L:left=c
            else:right=c
        amin=(wt*r)@np.clip(right/r,lo,hi)**2
        rank=np.argsort(-r*(lo+hi))
        measure=(wt*(hi-lo))[rank]
        used=np.minimum(measure,np.maximum(0.,L-low-np.r_[0,np.cumsum(measure)[:-1]]))
        amax=(wt*r)@(lo*lo)+used@(r*(lo+hi))[rank]
        result.update(minimum_A=float(amin),maximum_A=float(amax))
        return bool(amin<=T[0]<=amax),result
    left=float(eps[i]);right=.999
    feasible,_=windows(right)
    if feasible:
        for _ in range(53):
            mid=.5*(left+right)
            if windows(mid)[0]:right=mid
            else:left=mid
    lam=integ.target.fields(x,r*r)[0]
    best=np.maximum(np.expm1(Y-2*lam),-np.expm1(Z-2*lam))
    return dict(radius=float(r[i]),upper=at_y[i].tolist(),lower=at_z[i].tolist(),inversion=inv_error,
        same_radius_floor=float(eps[i]),conformal_floor=float(np.tanh(top)),actual_profile=float(np.max(best)),
        target=T.tolist(),moment_threshold=right if feasible else None,window=windows(right)[1])

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    S=cfg["sources"][0];file=Path(S["input"]);assert hashlib.sha256(file.read_bytes()).hexdigest()==S["sha"]
    data=np.load(file,allow_pickle=False);seed=data["seed"]
    w.Family=Family
    integ=integral(cfg,cfg["radial_order"],cfg["angular_order"],data["B4"])
    def save(file,x,**kw):
        temp=out/"disk-current.tmp"
        with temp.open("wb") as handle:
            np.savez_compressed(handle,X=x,B4=integ.B,seed=seed,log_conformal=True,
                physical_times=cfg["physical_times"],scalar_times=cfg["scalar_times"],
                quad=np.array([cfg["radial_order"],cfg["angular_order"]]),**kw)
        temp.replace(file)
        return hashlib.sha256(file.read_bytes()).hexdigest()
    x=None;rows=[]
    for stage,settings in enumerate(cfg["schedule"]):
        cfg.update(settings);o=joint.Family(cfg,cfg["times"],seed,integ)
        if x is None:
            x=initialize(data,o,integ,cfg)
            assert len(x)==o.total
            log("CHART_FIELD",sha=save(out/"conformal-start.npz",x),checks=o.evaluate(x,info=True))
            free.audit(o.f.obj[0],o.physical(x,0)[0])
            joint.audit(o,x)
            if cfg.get("chart_steps"):
                x=joint.restore_charts(o,x)
                log("CHART_RESTORE",sha=save(out/"conformal-chart.npz",x))
        def checkpoint(x,iteration,cost,mu):
            sha=save(out/"conformal-live.npz",x,stage=stage,iteration=iteration,cost=cost,mu=mu)
            log("PHYSICAL_CHECKPOINT",stage=stage,iteration=iteration,cost=cost,mu=mu,sha=sha)
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=joint.driver.clock.solve(o,x)
        del o
        sha=save(out/f"conformal-{stage}.npz",x)
        result=checks(cfg,x,seed,integ)
        row=dict(stage=stage,sha=sha,checks=result)
        log("CONFORMAL_PHYSICAL",**row);rows.append(row)
        try:
            row["envelope"]=envelope(cfg,x,seed,integ)
            log("SAME_RADIUS_ENVELOPE",stage=stage,**row["envelope"])
        except (ValueError,FloatingPointError,np.linalg.LinAlgError) as error:
            log("ENVELOPE_OUTSIDE_CHART",reason=str(error))
        (out/"conformal.json").write_text(json.dumps(rows))
        for q in result:
            for u,a in [q["registered_at"],q["focus"][1:],q["nest"][1:]]:
                if not np.any(np.isclose(cfg["ys"],u,atol=.0003)):cfg["ys"].append(u)
                if not np.any(np.isclose(cfg["xs"],a,atol=.001)):cfg["xs"].append(a)
if __name__=="__main__":main()
