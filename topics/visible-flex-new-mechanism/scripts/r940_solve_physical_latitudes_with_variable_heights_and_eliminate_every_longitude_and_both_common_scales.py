"""The physical latitude itself has a variable height. Eliminate longitude by its full arclength."""
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline,CubicSpline
from scipy.linalg import cho_solve,cho_factor
from math import comb
from pathlib import Path
import sys,json,hashlib,time

def log(label,**kw):
    print(label,json.dumps(kw),flush=True)

def marks(cfg,off):
    knots=np.array(cfg["knots"])
    return np.unique(np.r_[(knots[:-1,None]+np.outer(np.diff(knots),off)).ravel(),cfg["ys"]])

def periodic(n):
    a=np.linspace(0.,np.pi/2,n+1)
    w=np.ones(n+1)/n;w[[0,-1]]*=.5
    f=2*np.arange(1,n+1)
    B=2*np.cos(np.outer(f,a))*w;B[-1]*=.5
    I=(np.sin(np.outer(a,f))/f)@B
    I[[0,-1]]=0.
    assert np.max(abs(I@np.ones(n+1)))<1.e-12
    return a,w,I

class Latitude:
    def __init__(self,cfg,y,n):
        self.cfg=cfg;self.u=y;self.ny=len(y);self.na=n+1
        a,self.w,self.primitive=periodic(n)
        self.a=a;self.n=len(a)*len(y)
        self.y=np.repeat(1-y,self.na)
        knots=np.asarray(cfg["knots"])
        spl=BSpline(np.r_[[0.]*5,knots,[1.]*5],np.eye(len(knots)+4)[:,3:-3],5)
        modes=cfg["modes"]+1
        self.p=modes*spl.c.shape[1];self.d=2*self.p+2
        freq=2*np.arange(modes)
        ops=[]
        self.ij=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(2,1),(1,2),(0,3)]
        for i,j in self.ij:
            A=np.cos(np.outer(a,freq)+j*np.pi/2)*freq**j
            ops.append(sp.kron(sp.csr_matrix(spl(y,i)),sp.csr_matrix(A),format="csr"))
        self.O=ops+ops[:6]
        H=cfg["height"];P=cfg["pole"];L=np.pi/2
        self.B=[]
        M=cfg["gap"]/(4**10/(21*comb(20,10))-1/21)
        F=2*np.arange(12)
        base=np.array([cfg["base"]+M*comb(20,10)/4**10]+
            [M*2*(-1)**j*comb(20,10+j)/4**10 for j in range(1,11)]+[0.])
        motion=np.zeros(12);motion[[2,4,6]]=np.array([25,-168,143])*cfg["motion"]/336
        R=np.polynomial.Polynomial
        origin=R([1,0,0,-10,15,-6]);pole=R([0,0,0,4,-7,3])
        fade=R([0,0,.5,-1,.5])*(1-R([0,1])**8);rate=cfg["fade"]
        radial=R([1,-1])
        # Evaluate the polar endpoint polynomials in 1-v to avoid loss.
        origin=origin(radial);pole=pole(radial);fade=fade(radial)
        for waist,s in [(base,1),(motion,0)]:
            rows=[]
            for i,j in self.ij:
                trig=np.cos(np.outer(a,F)+j*np.pi/2)*F**j
                p=origin.deriv(i)(1-y)*(-1)**i
                g=pole.deriv(i)(1-y)*(-1)**i
                e=fade
                for _ in range(i):e=-e.deriv()-rate*e
                E=-cfg["start_K"]*(H*L)**2*e(1-y)*np.exp(-rate*y)
                h=np.outer(p,trig@(waist/(1-F**2)))+np.outer(E,trig@waist)
                if j==0:h+=s*P*L*g[:,None]
                rows.append(h.ravel())
            for i,j in self.ij[:6]:
                z=s*H*L**i*np.cos(L*(1-y)-i*np.pi/2) if j==0 else 0.*y
                rows.append(np.repeat(z,len(a)))
            self.B.append(np.stack(rows))
        # Preserve the Hessian determinant and allow both actual pole heights.
        self.jets0=[]
        h=R([1,0,0,-10,15,-6])
        e=R([0,0,.5,-1.5,1.5,-.5])
        for i,j in self.ij[:6]:
            a0=(-1)**i*h.deriv(i)(1-y)
            a1=-H*L*L*(-1)**i*e.deriv(i)(1-y)
            v0=np.full(len(a),float(j==0))
            v1=2**j*np.cos(2*a+j*np.pi/2)
            self.jets0.append(np.stack([np.outer(a0,v0).ravel(),np.outer(a1,v0).ravel(),np.outer(a1,v1).ravel()]))
        self.jets0=np.stack(self.jets0)
        self.omega=np.sqrt(len(self.w)*self.w)
    def jets(self,t,x):
        eta=x[-1]
        if abs(eta)>3:raise ValueError("height shear")
        C=np.cosh(eta);S=np.sinh(eta)
        X=self.B[0]+t*self.B[1]+np.stack([O@(x[:self.p] if i<9 else x[self.p:-2]) for i,O in enumerate(self.O)])
        X[9:]+=np.einsum("ijk,j->ik",self.jets0,[x[-2],C-1,S])
        self.tail=np.stack([self.jets0[:,0],S*self.jets0[:,1]+C*self.jets0[:,2]],axis=-1)
        return X
    def local(self,x,initial,info=False):
        cfg=self.cfg
        H,U,A,V,B,T,C,D,E,Z,W,Q,Y,J,L=x
        rho=H+T
        p=rho*W-Q*B;q=Q*U;s=-rho*U
        det=p*p+q*q+s*s;area=np.sqrt(det)
        lam=np.sqrt(rho*rho+Q*Q);lv=(rho*(U+D)+Q*J)/lam
        along=(rho*B+Q*W)/lam
        speed=area/lam
        g11=U*U+B*B+W*W;g12=B*rho+W*Q;g22=lam*lam
        l=-(p*V+q*C+s*Y)/area
        m=-(q*(U+D)+s*J)/area
        n=-(-p*rho+q*(A+E)+s*L)/area
        az=n/g22;sh=(m-along*n/lam)/(speed*lam)
        mer=(l-2*m*g12/g22+n*(g12/g22)**2)/speed**2
        mean=.5*(az+mer)
        split=np.sqrt(.25*(az-mer)**2+sh*sh+1.e-22)
        k=(l*n-m*m)/det
        horizontal=(Q*Q*l-2*W*Q*m+W*W*n)/(p*p+q*q)
        if not np.iscomplexobj(x) and min(np.min(lam/self.y),np.min(area/self.y))<.02:
            raise ValueError("degenerate latitude")
        R=cfg["R"];hi=R*(mean+split);lo=R*(split-mean)
        radius=np.sqrt(H*H+A*A+Z*Z)
        if info:
            def peak(z):
                h=int(np.argmax(z));i,j=divmod(h,self.na)
                return [float(z[h]),float(self.u[i]),float(self.a[j])]
            return dict(radius=peak(radius),focus=peak(np.maximum(hi,lo)),nest=peak(abs(R*k)/np.maximum(abs(horizontal),1.e-15)),
                min_rho=float(np.min(rho/self.y)),min_z=float(np.min(W/self.y)),
                min_radial=float(np.min(p/self.y**2)),min_horizontal=float(np.min(horizontal)))
        def cost(x,rate,sharp):return .5*rate*(x+np.sqrt(x*x+sharp**2))
        guards=[cost(z-cfg["focus"],cfg["bend"],cfg["hinge"]) for z in [hi,lo]]
        guards.extend(cost(z-cfg["focus"]*horizontal,cfg["bend"]*.67,cfg["hinge"]) for z in [R*k,-R*k])
        guards.extend(cost(z,cfg["orient"],.005) for z in [.20-rho/self.y,.53-W/self.y,
            .18-p/self.y**2,.089-horizontal])
        if initial:guards.append(cost(radius-cfg["outer"],cfg["price"],cfg["radial_soft"]))
        return np.stack([np.log(speed),lam,lv,along,*guards])
    def integrate(self,V):
        return np.einsum("ij,rjk->rik",self.primitive,V,optimize=True)
    def mean(self,V):
        return np.einsum("i,rik->rk",self.w,V,optimize=True)[:,None,:]
    def evaluate(self,t,x,jac=False,info=False):
        X=self.jets(t,x);cfg=self.cfg
        base=self.local(X,t==0.)
        m,n=self.ny,self.na
        u,l,p,b=base[:4].reshape(4,m,n,1)
        f=self.mean(l);g=self.mean(p);a=self.integrate(l)
        S=b-self.integrate(p)+a*(g/f);V=S*np.exp(-u)
        if info:
            return u[:,:,0],np.log(f[:,0,0]),S[:,:,0],self.local(X,t==0.,True)
        # Replicate the single log-circumference residual across all longitudes.
        vals=np.r_[cfg["speed"]*(self.omega[None,:,None]*u).ravel(),cfg["circumference"]*np.repeat(np.log(f).ravel(),n),
                   cfg["shear"]*V.ravel(),base[4:].ravel()]
        if not jac:return vals
        derivatives=[]
        for i in range(len(X)):
            trial=X.astype(complex)
            trial[i]+=1.e-24j
            derivatives.append(np.imag(self.local(trial,t==0.))*1.e24)
        derivatives=np.stack(derivatives,axis=1)
        def linear(j):
            O=self.O
            def weighted(i):return O[i].multiply(derivatives[j,i,:,None])
            R=sp.hstack([sum(weighted(i) for i in range(9)),sum(weighted(i) for i in range(9,15)),sp.csr_matrix(np.einsum("ij,ijk->jk",derivatives[j,9:],self.tail))],format="csr")
            return R
        du,dl,dp,db=[linear(i).toarray().reshape(m,n,self.d) for i in range(4)]
        df=self.mean(dl);dg=self.mean(dp)
        dS=db-self.integrate(dp)+self.integrate(dl)*(g/f)+a*((dg-g/f*df)/f)
        dV=np.exp(-u)*(dS-S*du)
        matrices=[cfg["speed"]*(self.omega[None,:,None]*du).reshape(-1,self.d),
            cfg["circumference"]*np.repeat((df/f)[:,0,:],n,axis=0),
            cfg["shear"]*dV.reshape(-1,self.d)]
        # Accumulate geometry separately without densifying its derivative.
        Z=sp.vstack([linear(j) for j in range(4,len(base))],format="csr")
        H=(Z.T@Z).toarray();gradient=Z.T@base[4:].ravel()
        local=[]
        for i,M in enumerate(matrices):
            H+=M.T@M
            gradient+=M.T@vals[i*self.n:(i+1)*self.n]
            if i<2:local.append(np.mean(M.reshape(m,n,self.d)*(self.omega[None,:,None] if i==0 else 1.),axis=1))
        return vals,H,gradient,np.vstack(local)

class Family:
    def __init__(self,cfg,y,n,times,kn):
        self.cfg=cfg;self.times=times;self.o=Latitude(cfg,y,n)
        self.P=CubicSpline(kn,np.eye(len(kn)),axis=0)(times)
        self.n=self.N=self.o.n*len(times);self.d=self.o.d
    def evaluate(self,x,jac=False):
        o=self.o;n=o.n;d=o.d
        values=[];J=[]
        if jac:
            H=np.zeros((len(x),len(x)));gradient=np.zeros((len(self.P.T),d))
        for b,t in zip(self.P,self.times):
            result=o.evaluate(t,b@x.reshape(-1,d),jac)
            if jac:
                f,A,g,h=result
                gradient+=np.outer(b,g)
                H+=np.kron(np.outer(b,b),A)
                J.append(np.hstack([c*h for c in b]))
            else:f=result
            values.append(f)
        m=len(values)*o.na
        projector=np.vstack([np.tile(o.omega,(o.ny,1)),np.ones((o.ny,o.na))])
        mean=np.mean([(z[:2*n].reshape(2*o.ny,o.na)*projector).mean(axis=1) for z in values],axis=0)
        if jac:
            D=np.mean(J,axis=0)
            H-=m*(D.T@D)
            gradient=gradient.ravel()-m*(D.T@mean)
        residual=(mean[:,None]*projector).ravel()
        for f in values:f[:2*n]-=residual
        y=np.concatenate(values)
        loss=float(y@y);peak=float(np.max(abs(y)))
        if jac:return loss,peak,gradient,H
        return loss,peak

def audit(o,x):
    c,w,g,H=o.evaluate(x,True)
    v=np.random.default_rng(7193).normal(size=len(x));v/=np.linalg.norm(v)
    rows=[]
    for step in o.cfg['derivative_steps']:
        try:
            fd=(o.evaluate(x+step*v)[0]-o.evaluate(x-step*v)[0])/(2*step)
            rows.append(dict(step=step,fd=fd,directional=float(2*g@v),
                error=float(abs(fd-2*g@v)/max(1,abs(2*g@v)))))
        except ValueError:pass
    log("VARIABLE_HEIGHT_DERIVATIVE",rows=rows,cost=c,peak=w,variables=len(x),positions=o.N)
    if not rows or min(z["error"] for z in rows)>1.e-4:raise ValueError("differential audit")

def report(cfg,x,kn,clocks,angular,off,fit_clocks):
    y=marks(cfg,off);o=Latitude(cfg,y,angular)
    interpolator=CubicSpline(kn,x.reshape(-1,o.d),axis=0)
    values={t:o.evaluate(t,interpolator(t),info=True) for t in np.unique(np.r_[clocks,fit_clocks])}
    L=np.exp(np.mean([values[t][0]@o.w for t in fit_clocks],axis=0))
    J=np.exp(np.mean([values[t][1] for t in fit_clocks],axis=0))
    rows=[]
    for t in clocks:
        u,f,S,stats=values[t]
        A=np.exp(u)/L[:,None];B=S/L[:,None];C=np.exp(f[:,None])/J[:,None]
        E=A*A+B*B;F=B*C;G=C*C
        spec=abs(.5*(E+G)-1)+np.hypot(.5*(E-G),F)
        i,j=np.unravel_index(int(np.argmax(spec)),spec.shape)
        rows.append(dict(time=float(t),relative=float(spec[i,j]),at=[float(y[i]),float(o.a[j])],
            speed=float(np.max(abs(A-1))),shear=float(np.max(abs(B))),
            length=float(np.max(abs(C-1))),**stats))
    return rows,y,L,J

def solve(o,x):
    cfg=o.cfg;mu=cfg["mu"];start=time.monotonic()
    for j in range(cfg["steps"]):
        c,w,g,H=o.evaluate(x,True)
        diag=np.maximum(np.diag(H),o.N*1.e-6)
        scaling=np.sqrt(diag)
        matrix=(H/scaling[:,None])/scaling[None,:]
        matrix=np.tril(matrix)+np.tril(matrix,-1).T
        rhs=-g/scaling
        ix=np.diag_indices_from(matrix)
        if j==0:
            v=np.random.default_rng(8).normal(size=len(x));v/=np.linalg.norm(v);h=1.e-6
            fd=(o.evaluate(x+h*v)[0]-o.evaluate(x-h*v)[0])/(2*h)
            log("CUBIC_START",cost=c,peak=w,fd=fd,computed=float(2*g@v),n=o.N,d=len(x))
        ok=False
        for trial in range(14):
            damped=matrix.copy();damped[ix]+=mu
            try:
                z=cho_solve(cho_factor(damped,lower=True,check_finite=False),rhs,check_finite=False)
            except np.linalg.LinAlgError:
                log("NORMAL_DAMPING",iteration=j,trial=trial,mu=float(mu))
                mu=max(8*mu,1.e-8)
                continue
            d=z/scaling
            pred=d@(mu*diag*d-g)
            for i in range(12):
                step=.5**i
                try:cost,peak=o.evaluate(x+step*d)
                except (ValueError,FloatingPointError,np.linalg.LinAlgError):continue
                if np.isfinite(cost) and cost<c:
                    rel=(c-cost)/max(pred,1.e-20)
                    mu=np.clip(mu*(.47 if rel>.7 else 1.2 if rel>.23 else 3.7),1.e-9,1.e8)
                    x=x+step*d;ok=True
                    if hasattr(o,"checkpoint"):o.checkpoint(x,j+1,float(cost),float(mu))
                    break
            if ok:break
            mu*=8
        if not ok:
            log("NORMAL_STATIONARY",iteration=j,cost=float(c),peak=float(w),mu=float(mu))
            break
        if j%5==0 or j==cfg["steps"]-1:
            log("CUBIC_STEP",j=j,cost=cost,peak=peak,mu=float(mu),seconds=time.monotonic()-start)
    return x

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    s=cfg["sources"][0];path=Path(s["input"])
    assert hashlib.sha256(path.read_bytes()).hexdigest()==s["sha"]
    data=np.load(path,allow_pickle=False);kn=np.array(cfg["physical_times"])
    if "variable_height" in data:
        x=CubicSpline(data["physical_times"],data["X"].reshape(len(data["physical_times"]),-1),axis=0)(kn).ravel()
    else:
        idx=np.rint(kn*(len(data["times"])-1)).astype(int)
        assert np.max(abs(data["times"][idx]-kn))<1.e-14
        h=data["restored"][idx]
        x=np.hstack([h,np.zeros_like(h)]).ravel()
    if "pole_release" not in data:x=np.column_stack([x.reshape(len(kn),-1),np.zeros((len(kn),2))]).ravel()
    def save(file,x,**kw):
        temp=out/"height.tmp"
        with temp.open("wb") as f:
            np.savez_compressed(f,X=x,physical_times=kn,variable_height=True,pole_release=True,
                fit_clocks=np.array(cfg["times"]),**kw)
        temp.replace(file);return hashlib.sha256(file.read_bytes()).hexdigest()
    reports=[]
    for j,st in enumerate(cfg["schedule"]):
        cfg.update(st);o=Family(cfg,marks(cfg,cfg["off"]),cfg["angles"],cfg["times"],kn)
        if j==0:
            info=report(cfg,x,kn,np.arange(9)/8,97,[.113,.373,.619,.893],cfg["times"])[0]
            log("LATITUDE_BASELINE",rows=info,sha=save(out/"latitude-input.npz",x))
            audit(o,x)
        def checkpoint(z,iteration,cost,mu):
            sha=save(out/"latitude-live.npz",z,iteration=iteration,cost=cost,mu=mu,stage=j)
            log("PHYSICAL_CHECKPOINT",stage=j,iteration=iteration,cost=cost,mu=mu,sha=sha)
        o.checkpoint=checkpoint
        checkpoint(x,0,o.evaluate(x)[0],cfg["mu"])
        x=solve(o,x)
        del o
        clocks=np.arange(17)/16
        alpha=[.0093,.116,.295,.431,.578,.736,.864,.944,.991]
        rows,y,L,J=report(cfg,x,kn,clocks,161,alpha,cfg["times"])
        other=report(cfg,x,kn,clocks,241,alpha,cfg["times"])
        z=x.reshape(len(kn),-1)
        row=dict(stage=j,rows=rows,comparison=other[0],height_change=float(np.max(abs(z[:,(z.shape[1]-2)//2:-2]))),pole=z[:,-2:].tolist(),
            L_diff=float(np.max(abs(other[2]-L))),J_diff=float(np.max(abs(other[3]-J))),
            sha=save(out/f"latitude-{j}.npz",x,profile_sites=y,L=L,J=J))
        reports.append(row);log("VARIABLE_HEIGHT_ACTUAL",**row)
        (out/"height.json").write_text(json.dumps(reports))
        for q in other[0]:
            for v in [q["at"][0],q["focus"][1],q["nest"][1]]:
                if not np.any(np.isclose(cfg["ys"],v,atol=.00012)):cfg["ys"].append(v)
if __name__=="__main__":main()
