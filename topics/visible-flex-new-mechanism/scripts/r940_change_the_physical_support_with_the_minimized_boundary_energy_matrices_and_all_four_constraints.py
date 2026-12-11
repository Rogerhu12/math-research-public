"""Full inverse relative Gram after harmonic registration with exact implicit harmonic and physical responses."""
from pathlib import Path
import hashlib,sys,json
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import CubicSpline,BSpline
from scipy.linalg import cho_factor,cho_solve
import r940_correct_the_focal_extrema_of_the_returned_four_integral_caps_and_preserve_both_true_mirror_lengths as shape
log=shape.log
free=shape.free
a=shape.a
driver=shape.driver
axes=shape.axes
Grid=shape.Grid

def quadrature(kn,m):
    u,w=np.polynomial.legendre.leggauss(m)
    r=np.diff(kn)*.5
    return (np.array(kn[:-1])[:,None]+np.outer(r,1+u)).ravel(),np.outer(r,w).ravel()

class Form:
    """Conforming zero-trace tensor product splines in physical normal angle."""
    def __init__(self,cfg,m,n):
        self.cfg=cfg
        kn=np.array(cfg["knots"])
        refine=cfg.get("refine",1)
        self.radial_knots=np.r_[(kn[:-1,None]+np.outer(np.diff(kn),np.arange(refine)/refine)).ravel(),1.]
        self.angular_knots=np.linspace(0.,np.pi/2,n+1)
        self.u,w=quadrature(self.radial_knots,m)
        self.a,v=quadrature(self.angular_knots,m)
        self.weights=4*np.outer(w,v).ravel()
        self.grid=shape.Grid(cfg,self.u,self.a)
        def pair(kn,u,sl):
            T=BSpline(np.r_[[kn[0]]*5,kn,[kn[-1]]*5],np.eye(len(kn)+4)[:,sl],5)
            return [sp.csr_matrix(T(u,j)) for j in (0,1)]
        R,Ru=pair(self.radial_knots,self.u,slice(1,-1))
        self.homogeneous=[]
        for sl in [slice(1,None),slice(None,-1)]:
            V,D=pair(self.angular_knots,self.a,sl)
            self.homogeneous.append((sp.kron(R,D,format="csr"),sp.kron(Ru,V,format="csr")))
    def geometry(self,t,h):
        g=self.grid;g.object(t)
        H,U,A,B,C,AA=g.base+np.stack([q@h for q in g.ops])
        self.w=np.hypot(g.vertical[2],U)
        self.rho=H+AA;self.U=U;self.C=C
        if self.rho.min()<=0:raise ValueError("concave horizontal support")
        self.M=self.weights*self.w/self.rho
        self.L=self.weights*self.rho/self.w
        self.shift=C/self.rho
    def prepare(self,t,mode,k):
        K,S,_,jets=shape.a.s.oval(self.cfg,t,self.a)
        freq=2*np.arange(k)+1
        scale=np.sqrt(freq*np.pi)
        b0=np.sin(np.outer(S,freq)+mode*np.pi/2)/scale
        b1=np.cos(np.outer(S,freq)+mode*np.pi/2)*freq/scale*jets[0][:,None]/K
        u=self.u;lam=self.cfg["height"]*np.pi/(2*K)
        z=(1-u)/(1+(lam-1)*u)
        dz=-lam/(1+(lam-1)*u)**2
        base=z[:,None]**freq
        dbase=dz[:,None]*freq*z[:,None]**(freq-1)
        A=(base[:,None,:]*b1[None,:,:]).reshape(-1,k)
        U=(dbase[:,None,:]*b0[None,:,:]).reshape(-1,k)
        return A,U,mode
    def form(self,t,h,block,grad=False,matrix=False):
        self.geometry(t,h)
        va,vu,mode=block
        vd=vu-self.shift[:,None]*va
        A,U=self.homogeneous[mode]
        D=U-A.multiply(self.shift[:,None])
        M=A.T@A.multiply(self.M[:,None])+D.T@D.multiply(self.L[:,None])
        rhs=A.T@(self.M[:,None]*va)+D.T@(self.L[:,None]*vd)
        Z=sp.linalg.splu(M.tocsc(),permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0.).solve(-rhs)
        fa=va+A@Z;fd=vd+D@Z
        E=fa.T@(self.M[:,None]*fa)+fd.T@(self.L[:,None]*fd)
        E=(E+E.T)/2
        if matrix:return E
        spec,P=np.linalg.eigh(E)
        if not grad:return spec
        fa=fa@P;fd=fd@P
        pm=self.M[:,None]*fa**2;pl=self.L[:,None]*fd**2
        dr=(pl-pm+2*(self.L*self.shift)[:,None]*fd*fa)/self.rho[:,None]
        dc=-2*(self.L/self.rho)[:,None]*fd*fa
        du=(pm-pl)*(self.U/self.w**2)[:,None]
        O=self.grid.ops
        J=(O[0].T@dr+O[5].T@dr+O[1].T@du+O[4].T@dc)
        return spec,np.asarray(J).T

from scipy.special import eval_jacobi

def zernike(x,y,degree):
    # Even angular numbers, real parity. Zero angular number comes first.
    z=x+1j*y;q=x*x+y*y
    rows=[];dx=[];dy=[];indices=[]
    for m in range(0,degree+1,2):
        real=(z**m).real
        dz=m*z**(m-1) if m else 0*z
        for j in range(1 if m==0 else 0,(degree-m)//2+1):
            n=m+2*j
            scale=np.sqrt((1+(m!=0))*(1+n))
            p=scale*eval_jacobi(j,0,m,2*q-1)
            dp=scale*(j+m+1)*eval_jacobi(j-1,1,m+1,2*q-1) if j else 0*q
            rows.append(p*real)
            dx.append(p*dz.real+2*x*dp*real)
            dy.append(-p*dz.imag+2*y*dp*real)
            indices.append([m,n])
    return np.array(rows).T,np.array(dx).T,np.array(dy).T,indices

class PhysicalMoments(Form):
    def __init__(self,cfg,m,n):
        super().__init__(cfg,m,n)
        def value(kn,x,sl):
            T=BSpline(np.r_[[kn[0]]*5,kn,[kn[-1]]*5],np.eye(len(kn)+4)[:,sl],5)
            return sp.csr_matrix(T(x))
        R=value(self.radial_knots,self.u,slice(1,-1))
        self.val=[sp.kron(R,value(self.angular_knots,self.a,sl),format="csr")
                  for sl in [slice(1,None),slice(None,-1)]]
    def blocks(self,t,k):
        K,S,_,_=shape.a.s.oval(self.cfg,t,self.a)
        l=self.cfg["height"]*np.pi/(2*K)
        r=(1-self.u)/(1+(l-1)*self.u)
        return [(*self.prepare(t,mode,k),np.outer(r,np.sin(S+mode*np.pi/2)).ravel())
                for mode in [0,1]]
    def polar(self,block):
        va,vu,mode,base=block
        vd=vu-self.shift[:,None]*va
        A,U=self.homogeneous[mode]
        D=U-A.multiply(self.shift[:,None])
        mass=A.T@A.multiply(self.M[:,None])+D.T@D.multiply(self.L[:,None])
        rhs=A.T@(self.M[:,None]*va)+D.T@(self.L[:,None]*vd)
        chol=sp.linalg.splu(mass.tocsc(),permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0.)
        Z=chol.solve(-rhs)
        fa=va+A@Z;fd=vd+D@Z
        E=fa.T@(self.M[:,None]*fa)+fd.T@(self.L[:,None]*fd)
        E=(E+E.T)/2
        value=base+np.sqrt(np.pi)*(self.val[mode]@Z[:,0])
        return dict(mode=mode,fa=fa,fd=fd,E=E,Y=value,V=self.val[mode],A=A,D=D,chol=chol)
def profile_basis(kn,left,right):
    return BSpline(np.r_[[0.]*5,kn,[1.]*5],np.eye(len(kn)+4)[:,left:-right],5)

class Density:
    """g = exp(2 lambda(q)) (dr^2 + r^2 dTheta^2), q=r^2."""
    def __init__(self,cfg):
        self.spline=profile_basis(cfg["density_knots"],2,3)
        self.k=self.spline.c.shape[1]+1
        self.C=a.s.oval(cfg,0.,np.array([0.]))[0]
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


def product(M,v):
    return M.multiply(v[:,None]).tocsr()

class Fit(PhysicalMoments):
    def harmonic(self,t,h):
        self.geometry(t,h)
        sy,cx=[self.polar(b) for b in self.blocks(t,1)]
        self.fields=[cx,sy]
        self.x=np.stack([o["Y"] for o in self.fields])
        self.fa=np.sqrt(np.pi)*np.stack([o["fa"][:,0] for o in self.fields])
        self.fd=np.sqrt(np.pi)*np.stack([o["fd"][:,0] for o in self.fields])
        self.q=np.sum(self.x**2,axis=0)
        a,b=self.fa/self.rho;c,d=self.fd/self.w
        self.jac=a*d-b*c
        if self.jac.min()<=.012 or self.q.max()>1.015:raise ValueError("harmonic coordinates")
    def response(self):
        # The basis and trace on each physical normal-angle disk are fixed.
        # Differentiate the entire zero-boundary Galerkin equation.
        op=self.grid.ops
        dr=product(op[0]+op[5],1./self.rho)
        dw=product(op[1],self.U/self.w**2)
        ds=product(op[4],1./self.rho)-product(dr,self.shift)
        self.moves=(dr,dw,ds)
        self.z=[]
        for o,a,b in zip(self.fields,self.fa,self.fd):
            d0=product(dw-dr,self.M*a)-product(ds,self.L*b)
            d1=product(dr-dw,self.L*b)-product(ds,self.L*a)
            rhs=o["A"].T@d0+o["D"].T@d1
            self.z.append(o["chol"].solve(-rhs.toarray()))
    def compare(self,t,h,T,z,der=False,check=False):
        self.harmonic(t,h)
        lam,dq,dz=T.fields(z,self.q)
        if np.max(abs(lam))>3:raise ValueError("common density")
        scale=np.exp(lam)
        A=self.fa*(scale/self.rho);B=self.fd*(scale/self.w)
        a=np.sum(A*A,axis=0);b=np.sum(A*B,axis=0);c=np.sum(B*B,axis=0)
        det=a*c-b*b
        u=c/det;v=-b/det;w=a/det
        m=.5*(u+w)-1.;n=.5*(u-w)
        s=np.sqrt(n*n+v*v+1.e-26)
        if check:
            def site(f):
                i=np.argmax(f);i,j=divmod(i,len(self.a))
                return [float(np.max(f)),float(self.u[i]),float(self.a[j])]
            return dict(time=float(t),spec=site(abs(m)+s),upper=site(m+s),lower=site(s-m),
                min_jac=float(np.min(self.jac)),max_r=float(np.sqrt(self.q.max())),
                anisotropy=site(s/(1+m)),area=float(np.sum(self.weights*self.w*self.rho)),
                energy=float(sum(o["E"][0,0] for o in self.fields)/2-1))
        cfg=self.cfg;rt=np.sqrt(2)
        residual=[cfg["gram_price"]*(u-1),cfg["gram_price"]*rt*v,cfg["gram_price"]*(w-1)]
        coeff=[]
        for sign in (1.,-1.):
            r=sign*m+s-cfg["gram_goal"]
            a0=np.hypot(r,cfg["gram_width"])
            residual.append(.5*cfg["gram_peak"]*(r+a0))
            coeff.append(.5*cfg["gram_peak"]*(1+r/a0))
        cost=float(sum(f@f for f in residual));peak=float(np.max(abs(m)+s))
        if not der:return cost,peak
        self.response()
        p=len(h);k=len(z)
        gradient=np.zeros(p+k);H=np.zeros((p+k,p+k))
        for base in range(0,len(self.q),2048):
            I=slice(base,base+2048)
            dr,dw,ds=[q[I].toarray() for q in self.moves]
            du=np.stack([o["V"][I]@r for r,o in zip(self.z,self.fields)])
            da=np.stack([o["A"][I]@r for r,o in zip(self.z,self.fields)])
            db=np.stack([o["D"][I]@r for r,o in zip(self.z,self.fields)])-self.fa[:,I,None]*ds
            def dot(x,y):return np.einsum("ij,ijk->jk",x[:,I],y)
            dl=2*dq[I,None]*dot(self.x,du)
            da=da*(scale[I]/self.rho[I])[:,None]+A[:,I,None]*(dl-dr)
            db=db*(scale[I]/self.w[I])[:,None]+B[:,I,None]*(dl-dw)
            D=2*dot(A,da);E=dot(B,da)+dot(A,db);F=2*dot(B,db)
            l1,l2,l3=[y[I,None] for y in (u,v,w)]
            # Differentiate the inverse comparison matrix. Densities use
            # the first k-1 columns of the scalar block, total mean the last.
            def full(Y,l):
                return np.column_stack([Y,-2*l*dz[I],np.zeros(len(Y))])
            U=full(-l1*l1*D-2*l1*l2*E-l2*l2*F,l1)
            V=full(-l1*l2*D-(l1*l3+l2*l2)*E-l2*l3*F,l2)
            W=full(-l2*l2*D-2*l2*l3*E-l3*l3*F,l3)
            J=[cfg["gram_price"]*u0 for u0 in [U,rt*V,W]]
            ds0=(.5*n[I,None]*(U-W)+v[I,None]*V)/s[I,None]
            for sign,r in zip([1.,-1.],coeff):J.append(r[I,None]*(.5*sign*(U+W)+ds0))
            for matrix,f in zip(J,residual):
                H+=matrix.T@matrix;gradient+=matrix.T@f[I]
        return cost,peak,gradient,H

class DensitySystem:
    def __init__(self,cfg,times,knots,B,raw,T,integral):
        self.cfg=cfg;self.times=times;self.B=B;self.T=T;self.integral=integral
        self.P=CubicSpline(knots,np.eye(len(knots)),axis=0)(times)
        self.p=B.shape[0];self.warm=[None]*len(times)
        self.o=Fit(cfg,cfg["radial_quadrature"],cfg["angular_quadrature"])
        y=np.unique(np.r_[a.s.hits(np.array(cfg["knots"]),cfg["off"]),cfg["ys"]])
        theta=np.unique(np.r_[0.,np.pi/2,(np.arange(cfg["angles"])+cfg["shift"])*np.pi/(2*cfg["angles"]),cfg["xs"]])
        self.grid=Grid(cfg,y,theta)
        self.n=self.N=len(times)*len(self.o.weights)
        freq=2*np.arange(cfg["modes"]+1)
        self.price=np.tile(cfg["stay"]*(1+freq*freq),len(raw)//len(freq))
        self.raw=raw
    def evaluate(self,x,jac=False):
        p=self.p;n=len(self.raw);z=x[n:]
        e=self.price*(x[:n]-self.raw);cost=float(e@e);peak=0.
        if jac:
            H=np.diag(np.r_[self.price**2,np.zeros(len(z))])
            gradient=np.r_[self.price*e,np.zeros(len(z))]
        target,dt=self.T.all(z)
        for i,t in enumerate(self.times):
            b=self.P[i]
            h,lam,J,M,err=self.integral.correct(b@x[:n].reshape(len(b),p),t,target,self.B,self.warm[i])
            self.warm[i]=lam
            metric=self.o.compare(t,h,self.T,z,jac)
            geo=self.grid.object(t).evaluate(h,jac)
            s=geo[0] if jac else geo
            cost+=metric[0]+float(s@s);peak=max(peak,metric[1])
            if not jac:continue
            Z=metric[3];g=metric[2]
            D=sp.csr_matrix(geo[1])
            Z[:p,:p]+=(D.T@D).toarray();g[:p]+=D.T@s
            C=np.eye(p)-self.B@np.linalg.solve(M,J)
            P=np.zeros((len(g),len(x)))
            P[:p,:n]=np.hstack([r*C for r in b])
            P[:p,n:]=self.B@np.linalg.solve(M,dt)
            P[p:,n:]=np.eye(len(z))
            gradient+=P.T@g;H+=P.T@Z@P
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


def initialize(cfg,h,T,old):
    o=Fit(dict(cfg,refine=2),7,32)
    o.harmonic(0.,h)
    z=np.zeros(T.k+1);z[-1]=old[1]
    want=-.5*np.log(o.jac)
    for j in range(7):
        a,b,S=T.fields(z,o.q)
        d=np.linalg.lstsq(S,want-a,rcond=1.e-9)[0]
        z[:-1]+=d
    before=T.all(z)[0]
    for j in range(18):
        t,H=T.all(z)
        if abs(t-old).max()<1.e-12:break
        G=H[[0,2],:-1]
        z[:-1]+=np.linalg.lstsq(G,(old-t)[[0,2]],rcond=1.e-9)[0]
    diff=float(np.max(abs(T.all(z)[0]-old)))
    log("INITIAL_DENSITY",before=before.tolist(),target=old.tolist(),error=diff,controls=z.tolist())
    if diff>1.e-9:raise ValueError("initial targets")
    return z

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    inp=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(inp.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(inp,allow_pickle=False);B=data["B4"];p=B.shape[0]
    knots=data["physical_times"];N=len(knots)*p
    fine=axes.Four(cfg,28,104);T=Targets(cfg,30)
    free.PhysicalGeometry=shape.joint.InwardGeometry
    u=fine.target.k+1;raw=data["X"][u:u+N].copy();start=data["target"]
    h=fine.correct(raw[:p],0.,start,B)[0]
    z=initialize(cfg,h,T,start);x=np.r_[raw,z]
    def save(file,z,**kw):
        temp=out/"harmonic.tmp"
        with temp.open("wb") as h:
            np.savez_compressed(h,actual=z[:N],density=z[N:],B4=B,
                target=T.all(z[N:])[0],physical_times=knots,**kw)
        temp.replace(file);return hashlib.sha256(file.read_bytes()).hexdigest()
    def evaluate(x,tag,times,ref):
        order,n,split=cfg["fine"] if ref else cfg["coarse"]
        o=Fit(dict(cfg,refine=split),order,n)
        target=T.all(x[N:])[0]
        controls=CubicSpline(knots,x[:N].reshape(len(knots),p),axis=0)(times)
        rows=[]
        for t,y in zip(times,controls):
            h=fine.correct(y,t,target,B)[0]
            rows.append(o.compare(t,h,T,x[N:],check=True))
        log("HARMONIC_REGISTERED",sample=tag,refine=split,order=order,panels=n,target=target.tolist(),rows=rows)
        return rows
    evaluate(x,"input",np.arange(5)/4,False)
    evaluate(x,"input-refined",np.array([0.,.5,1.]),True)
    reports=[]
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        o=DensitySystem(cfg,cfg["times"],knots,B,raw,T,axes.Four(cfg,16,72))
        if j==0:
            a,peak,g,H=o.evaluate(x,True)
            rng=np.random.default_rng(207)
            for ii in range(2):
                v=rng.normal(size=len(x))
                if ii==0:v[N:]=0.
                else:v[:N]=0.
                v/=np.linalg.norm(v)
                predicted=float(2*g@v);tests=[]
                for step in ([1.e-7,1.e-8,1.e-9] if ii==0 else [1.e-5,1.e-6,1.e-7]):
                    fd=(o.evaluate(x+step*v)[0]-o.evaluate(x-step*v)[0])/(2*step)
                    tests.append([step,float(fd),float(abs(fd-predicted)/max(1,abs(predicted)))])
                log("DENSITY_IMPLICIT_FD",density=bool(ii),predicted=predicted,rows=tests)
                if min(q[2] for q in tests)>.0003:raise ValueError("implicit harmonic derivative")
        def checkpoint(u,iteration,cost,mu):
            sha=save(out/"registered-live.npz",u,stage=j,iteration=iteration,cost=cost,mu=mu)
            log("PHYSICAL_CHECKPOINT",stage=j,iteration=iteration,cost=cost,mu=mu,sha=sha)
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=driver.clock.solve(o,x)
        o.evaluate(x)
        gamma=np.linalg.lstsq(o.P,np.stack(o.warm),rcond=None)[0]
        x[:N]=(x[:N].reshape(len(knots),p)+gamma@B.T).ravel()
        del o
        target=T.all(x[N:])[0]
        clocks=np.arange(cfg["slabs"]+1)/cfg["slabs"]
        checks,values,roots=independent(cfg,x[:N],knots,fine,B,target,clocks)
        sha=save(out/f"harmonic-registered-{j}.npz",x,restored=values,times=clocks,lambdas=roots)
        peak=max(checks,key=lambda q:q["focal"][0]);tmax=max(checks,key=lambda q:q["nest"][0])
        row=dict(stage=j,sha=sha,initial=checks[0],last=checks[-1],worst=peak,worst_nest=tmax,
            target=target.tolist(),min_root=min(q["root_singular"] for q in checks),
            root_error=max(max(map(abs,q["root_residual"])) for q in checks))
        log("FOUR_PHYSICAL_GUARDS",**row)
        u=evaluate(x,f"stage-{j}",np.arange(9)/8,False)
        v=evaluate(x,f"stage-{j}-refined",np.array([0.,.5,1.]),True)
        reports.append(dict(checks=checks,geometry=row,metrics=u,repeated=v))
        (out/"harmonic-registered.json").write_text(json.dumps(reports))
        for rows in checks:
            for _,s,y in [rows["focal"],rows["nest"]]:
                if not np.any(np.isclose(cfg["ys"],s,atol=.0003)):cfg["ys"].append(s)
                if not np.any(np.isclose(cfg["xs"],y,atol=.001)):cfg["xs"].append(y)

if __name__=="__main__":main()
