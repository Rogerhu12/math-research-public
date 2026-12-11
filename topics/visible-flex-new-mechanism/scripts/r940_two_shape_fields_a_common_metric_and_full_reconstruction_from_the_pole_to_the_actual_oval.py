"""Fit a common arclength metric and the two free fields left after eliminating Gauss."""
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy import sparse as sp
from scipy.linalg import cho_factor,cho_solve
from math import comb
from pathlib import Path
import hashlib,sys,json,time

def log(tag,**kw):print(tag,json.dumps(kw),flush=True)
def spline(cfg,name,left,right):
    x=cfg[name]
    return BSpline(np.r_[[0.]*5,x,[1.]*5],np.eye(len(x)+4)[:,left:-right],5)
def C0(cfg):return cfg["perimeter_scale"]

def waist(cfg,t,p):
    coeff=np.array(cfg["arclength_modes"])
    coeff[0]+=t*cfg["first_motion"]
    f=2*np.arange(1,len(coeff)+1)
    U=np.outer(p,f)
    g=1+np.cos(U)@coeff
    a=p+np.sin(U)@(coeff/f)
    gp=-np.sin(U)@(coeff*f)
    gpp=-np.cos(U)@(coeff*f*f)
    rho=C0(cfg)/g
    return a,rho,-rho*gp/g,rho*(2*(gp/g)**2-gpp/g)

def oval_points(cfg,t,p):
    q,w=np.polynomial.legendre.leggauss(58)
    def primitive(p):
        x=p[:,None]*(1+q)/2
        a=waist(cfg,t,x.ravel())[0].reshape(x.shape)
        return (C0(cfg)*p/2)[:,None]*np.column_stack([-np.sin(a)@w,np.cos(a)@w])
    anchor=-primitive(np.array([np.pi/2]))[0,0]
    z=primitive(np.asarray(p))+np.array([anchor,0])
    return np.column_stack([z,np.zeros(len(p))])

class Profile:
    def __init__(self,cfg,v):
        L=self.L=cfg["length"];C=C0(cfg)
        K0=cfg["start_K"];kp=cfg["pole_curvature"];q=np.pi/(2*L)
        a=1/(q*C)-1
        b=.5*(1-K0/q**2)-a
        d=a-b+(1+a)*(1-kp/q**2)/6
        Z=np.polynomial.Polynomial([0,1])
        F=C*Z*(1+a*(1-Z*Z)+b*(1-Z*Z)*Z**2+d*(1-Z*Z)**2*Z**2)
        c=np.sin(np.pi/2*(1-v));u=-q*np.sin(np.pi*v/2)
        self.B=np.stack([F(c),F.deriv()(c)*u,F.deriv(2)(c)*u*u-F.deriv()(c)*q*q*c])
        P=spline(cfg,"profile_knots",4,5)
        self.D=np.stack([P(v,i)/L**i for i in range(3)])
        self.k=self.D.shape[-1]
    def fields(self,x):
        J,Jp,Jpp=self.B+self.D@x[:self.k]
        if np.min(J)<=0:raise ValueError("radial collapse")
        K=-Jpp/J
        DK=-(self.D[2]+K[:,None]*self.D[0])/J[:,None]
        return J,Jp,K,DK

def weight(A,w):return A.multiply(w[:,None]).tocsr()
def embed(O,n,right):
    Z=sp.csr_matrix((O.shape[0],n))
    return sp.hstack([O,Z] if right else [Z,O],format="csr")

class Fields:
    def __init__(self,cfg,v,phi,t):
        a,rho,rp,rpp=waist(cfg,t,phi)
        n=cfg["shape_modes"];L=cfg["length"]
        P=np.polynomial.Polynomial
        e=P([1,0,0,-10,15,-6]);f=P([0,1,0,-6,8,-3])
        self.nodes=len(v)*len(phi)
        self.cfg=cfg;self.v=v;self.phi=phi;self.t=t
        p0=.5*np.log(cfg["pole_curvature"]);k=cfg["start_K"]
        c0=-np.log(rho)-p0;c1=-rp/rho
        b0=k*L/C0(cfg)*rp;b1=k*L/C0(cfg)*rpp
        spline0=spline(cfg,"knots",2,2)
        A=[];B=[];cols=spline0.c.shape[1];self.p=cols*(2*n+1)
        for i,j in [(0,0),(1,0),(0,1)]:
            u=np.outer(e.deriv(i)(v),c1 if j else c0)/L**i
            if not i+j:u+=p0
            b=np.outer(f.deriv(i)(v),b1 if j else b0)/L**i
            R=sp.csr_matrix(spline0(v,i)/L**i)
            m=2*np.arange(n+1)
            cos=m**j*np.cos(np.outer(phi,m)+j*np.pi/2)
            sin=m[1:]**j*np.sin(np.outer(phi,m[1:])+j*np.pi/2)
            A.extend([embed(sp.kron(R,sp.csr_matrix(cos),format="csr"),cols*n,True),
                embed(sp.kron(R,sp.csr_matrix(sin),format="csr"),cols*(n+1),False)])
            B.extend([u.ravel(),b.ravel()])
        self.proto=A;self.base=np.stack(B)
        self.p+=1
        self.E=np.column_stack((1.-e(v),-e.deriv(1)(v)/L))
        self.cp=np.cos(2*phi)
        self.sp=np.sin(2*phi)
        self.sigma=np.sqrt(cfg["pole_curvature"])
    def raw(self,x,jac=False):
        eta=x[-1]
        if abs(eta)>4:raise ValueError("pole shear range")
        d=np.sinh(eta);h=np.cosh(eta)
        z=h-d*self.cp;zp=d-h*self.cp
        p=self.sigma
        W=np.stack([np.log(z),p*d*self.sp,2*d*self.sp/z,2*p*d*self.cp])
        Wp=np.stack([zp/z,p*h*self.sp,2*self.sp/z**2,2*p*h*self.cp])
        rows=[(0,0),(1,0),(0,1),(1,1),(2,0),(3,0)]
        val=self.base+np.stack([Q@x[:-1] for Q in self.proto])
        val+=np.stack([np.outer(self.E[:,j],W[i]).ravel() for i,j in rows])
        if jac:
            self.ops=[sp.hstack([Q,sp.csr_matrix(np.outer(self.E[:,j],Wp[i]).reshape(-1,1))],format="csr")
                      for Q,(i,j) in zip(self.proto,rows)]
        return val

    def rows(self,x,profile,common,jac=False,info=False):
        u,b,us,bs,up,bp=self.raw(x,jac)
        cfg=self.cfg;m=len(self.phi);k=profile.k
        J,Jp,K,DK=profile.fields(common)
        J,Jp,K=[np.repeat(z,m) for z in (J,Jp,K)]
        if np.max(abs(u))>20:raise ValueError("normal curvature range")
        c=np.exp(u);a=(K+b*b)/c
        ap=2*b*bp/c-a*up
        e=ap-2*Jp*b-J*bs
        f=bp+Jp*(a-c)-J*c*us
        mean=.5*(a+c);gap=np.hypot(.5*(a-c),b)
        if info:
            z=(np.hypot(e,f)).reshape(len(self.v),m)
            loc=np.unravel_index(int(np.argmax(z)),z.shape)
            return dict(defect=float(np.max(z)),at=[float(self.v[loc[0]]),float(self.phi[loc[1]])],
                focus=float(np.max(cfg["R"]*(abs(mean)+gap))),minimum_c=float(np.min(c)),
                radial=float(np.min(J)),K_range=[float(np.min(K)),float(np.max(K))])
        if jac:
            O,Q,Os,Qs,Op,Qp=self.ops
            def front(z):return sp.csr_matrix(np.repeat(z,m,axis=0))
            Ja=front(profile.D[0]);Jb=front(profile.D[1]);Ka=front(DK)
            A=weight(O,-a)+weight(Q,2*b/c)
            G=weight(Ka,1/c)
            E=weight(Q,2*bp/c-2*Jp)+weight(Qp,2*b/c)-weight(O,2*b*bp/c)
            E-=weight(A,up)+weight(Op,a)+weight(Qs,J)
            F=Qp+weight(A,Jp)-weight(O,c*(Jp+J*us))-weight(Os,J*c)
            X=-weight(G,up)-weight(Jb,2*b)-weight(Ja,bs)
            Y=weight(Jb,a-c)+weight(G,Jp)-weight(Ja,c*us)
            mats=[sp.hstack([X,E]),sp.hstack([Y,F])]
        vals=[e,f]
        for sign in [1,-1]:
            R=cfg["R"]
            d=R*(sign*mean+gap)-cfg["focus"]
            width=cfg["hinge"];w=np.hypot(d,width)
            value=.5*cfg["bend"]*(d+w)
            vals.append(value)
            if jac:
                theta=.5*np.arctan2(2*b,a-c)
                s,t=np.cos(theta),np.sin(theta)
                if sign<0:s,t=-t,s
                z=R*sign*value/w
                M=weight(A,z*s*s)+weight(Q,2*z*s*t)+weight(O,z*t*t*c)
                mats.append(sp.hstack([weight(G,z*s*s),M]))
        if jac:return np.concatenate(vals),sp.vstack(mats,format="csr")
        return np.concatenate(vals)


class Meridian:
    def __init__(self,cfg,t):
        # Midpoint rule with the integrated curvature at each panel center.
        n=cfg["meridian_panels"];self.step=cfg["length"]/n
        self.cfg=cfg
        y=(np.arange(n)+.5)/n
        self.profile=Profile(cfg,y)
        self.q=Fields(cfg,y,np.array([0.,np.pi/2]),t)
        V=oval_points(cfg,t,np.array([0.,np.pi/2]))
        self.radii=np.array([V[0,0],V[1,1]])
    def evaluate(self,z,jac=False):
        P=self.profile;k=P.k;w=self.step
        J,Jp,K,DK=P.fields(z[:k])
        u=self.q.raw(z[k:],jac)[0]
        c=np.exp(u.reshape(-1,2));a=K[:,None]/c
        theta=w*(np.cumsum(a,axis=0)-.5*a)
        turn=w*a.sum(axis=0)
        x=w*np.sin(theta).sum(axis=0);H=w*np.cos(theta).sum(axis=0)
        p=self.cfg["axial_price"]
        f=p*np.r_[turn-np.pi/2,x-self.radii,H[0]-H[1]]
        if not jac:return f
        D=np.hstack([np.repeat(DK,2,axis=0)/c.ravel()[:,None],
            -self.q.ops[0].toarray()*a.ravel()[:,None]]).reshape(len(a),2,-1)
        def adjoint(y):
            Q=w*w*(np.cumsum(y[::-1],axis=0)[::-1]-.5*y)
            return np.einsum("ij,ijk->jk",Q,D)
        h=adjoint(-np.sin(theta))
        return f,p*np.vstack([w*D.sum(axis=0),adjoint(np.cos(theta)),h[0]-h[1]])

class Batch:
    def __init__(self,cfg,v,phi):
        self.cfg=cfg;self.profile=Profile(cfg,v)
        self.terms=[Fields(cfg,v,phi,t) for t in cfg["times"]]
        self.axial=[Meridian(cfg,t) for t in cfg["times"]]
        self.k=self.profile.k;self.p=self.terms[0].p
        self.P=CubicSpline(cfg["time_controls"],np.eye(len(cfg["time_controls"])),axis=0)(cfg["times"])
        self.N=len(self.P)*self.terms[0].nodes
        self.maps=[sp.block_diag([sp.eye(self.k),sp.kron(sp.csr_matrix(row[None,:]),
            sp.eye(self.p))],format="csr") for row in self.P]
    def evaluate(self,x,jac=False):
        k=self.k;cost=0.;peak=0.
        if jac:H=np.zeros((len(x),len(x)));g=np.zeros_like(x)
        for T,q,axial in zip(self.maps,self.terms,self.axial):
            z=T@x
            r=q.rows(z[k:],self.profile,z[:k],jac)
            extra=axial.evaluate(z,jac)
            if jac:
                f,A=r
                f=np.r_[f,extra[0]];A=sp.vstack([A,sp.csr_matrix(extra[1])],format="csr")
                M=(A.T@A).toarray()
                H+=np.asarray(T.T@np.asarray(T.T@M).T)
                g+=T.T@(A.T@f)
            else:f=np.r_[r,extra]
            cost+=float(f@f);peak=max(peak,float(np.max(abs(f))))
        if jac:return cost,peak,g,H
        return cost,peak


def physical(cfg,vect,t,n,m):
    # Material angle before this computation has been advanced by pi*t/2.
    # Integrate on a quadrant by the actual meridian shape entries.
    phi=np.linspace(0.,np.pi/2,m+1)
    L=cfg["length"]
    v=np.linspace(1.,0.,2*n+1)
    P=Profile(cfg,v)
    o=Fields(cfg,v,phi,t)
    k=P.k;common=vect[:k]
    x=CubicSpline(cfg["time_controls"],vect[k:].reshape(-1,o.p),axis=0)(t)
    u,b,*_=o.raw(x)
    c=np.exp(u.reshape(len(v),-1));b=b.reshape(c.shape)
    J,Jp,Jpp=P.B+P.D@common
    K=np.r_[cfg["pole_curvature"],-Jpp[1:]/J[1:]]
    a=(K[:,None]+b*b)/c
    # Extend the proposed coefficients, never the fitted positions.
    # An inexact frame need not have both physical mirror planes.
    def extend(w,sign):
        h=np.hstack([w,sign*w[:,-2:0:-1]])
        return np.hstack([h,h])
    theta0,rho0,_,_=waist(cfg,t,phi)
    theta0[[0,-1]]=[0.,np.pi/2]
    half=np.r_[theta0,np.pi-theta0[-2:0:-1]]
    theta=np.r_[half,np.pi+half]
    b[:,[0,-1]]=0.
    a=extend(a,1);b=extend(b,-1)
    phi=np.arange(4*m)*np.pi/(2*m)
    def component(x,y,z):return np.stack([x,y,z],axis=-1)
    zero=0*phi
    V=component(-np.cos(phi),-np.sin(phi),zero)
    T=component(-np.sin(phi),np.cos(phi),zero)
    N=component(zero,zero,1+zero)
    z=np.stack([V,T,N,np.zeros_like(V)])
    step=-L/n
    def rate(i,z):
        V,T,N,F=z
        return np.stack([-a[i,:,None]*N,-b[i,:,None]*N,a[i,:,None]*V+b[i,:,None]*T,V])
    point=[z.copy()];velocity=[z[0].copy()]
    for i in range(0,2*n,2):
        h=rate(i,z)
        j=rate(i+1,z+step*.5*h)
        l=rate(i+1,z+step*.5*j)
        r=rate(i+2,z+step*l)
        z=z+step*(h+2*j+2*l+r)/6.
        point.append(z.copy());velocity.append(z[0].copy())
    # Actual rigid alignment from the reference at angular zero.
    W=z[:3,0];U,_,Vh=np.linalg.svd(W)
    R=(U@Vh).T@np.array([[0.,0.,1.],[0.,1.,0.],[1.,0.,0.]])
    assert np.linalg.det(R)>.99999
    frames=np.array(point)@R
    V,T,N,F=np.moveaxis(frames,1,0)
    target=oval_points(cfg,t,phi)
    Z=component(zero,zero,1+zero);N0=component(np.cos(theta),np.sin(theta),zero)
    F+=target[0]-F[-1,0]
    fix=np.stack([target-F[-1],Z-V[-1],a[-1,:,None]*(N[-1]-N0)])
    s=L*v[::2]
    p=cfg["seam_width"];x=np.minimum(s/p,1.)
    for i,row in enumerate([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1,.5]]):
        B=np.polynomial.Polynomial(row)
        F+=p**i*B(x)[:,None,None]*fix[i]
        V+=p**(i-1)*B.deriv()(x)[:,None,None]*fix[i]
    symmetry=max(np.max(abs(F[:,0,1])),np.max(abs(F[:,m,0])))
    full=F
    freq=np.fft.fftfreq(4*m,1/(4*m));freq[2*m]=0.
    derivative=np.fft.ifft(1j*freq[None,:,None]*np.fft.fft(full,axis=1),axis=1).real
    speed=derivative[1:]/J[2::2,None,None]
    A=(V[1:]**2).sum(axis=2);B=(speed*V[1:]).sum(axis=2);G=(speed**2).sum(axis=2)
    spec=abs(.5*(A+G)-1)+np.hypot(.5*(A-G),B)
    i,j=np.unravel_index(int(np.argmax(spec)),spec.shape)
    return dict(time=float(t),relative=float(spec[i,j]),at=[float(s[i+1]),float(phi[j])],
        symmetry=float(symmetry),repair=np.linalg.norm(fix,axis=2).max(axis=1).tolist(),
        pole=F[0,0].tolist(),max_radius=float(np.linalg.norm(F,axis=2).max()),
        min_area=float(np.sqrt(np.maximum(A*G-B*B,0.)).min()),min_vz=float(np.min(V[1:,:,2])))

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


def marks(cfg,off):
    v=np.array(cfg["knots"])
    return (v[:-1,None]+np.outer(np.diff(v),off)).ravel()

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    x=None;reports=[]
    def save(file,x,**kw):
        temp=out/"frame.tmp"
        with temp.open("wb") as h:
            np.savez_compressed(h,X=x,time_controls=cfg["time_controls"],shape_modes=cfg["shape_modes"],**kw)
        temp.replace(file);return hashlib.sha256(file.read_bytes()).hexdigest()
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        phi=np.linspace(0,np.pi/2,cfg["angles"]+1)
        o=Batch(cfg,marks(cfg,cfg["off"]),phi)
        if x is None:
            x=np.zeros(o.k+len(cfg["time_controls"])*o.p)
            x[o.k+o.p-1::o.p]=cfg["start_eta"]
            log("FRAME_START",sha=save(out/"frame-input.npz",x),sites=o.N,variables=len(x))
            v=np.random.default_rng(501).normal(size=len(x));v/=np.linalg.norm(v)
            errors=[];cost,_,g,H=o.evaluate(x,True)
            for step in [1.e-5,1.e-6,1.e-7]:
                fd=(o.evaluate(x+step*v)[0]-o.evaluate(x-step*v)[0])/(2*step)
                errors.append(float(abs(fd-2*g@v)/max(1,abs(2*g@v))))
            log("FRAME_DERIVATIVE",errors=errors,cost=cost)
            if min(errors)>1.e-4:raise ValueError("shape derivative check")
        def checkpoint(z,iteration,cost,mu):
            sha=save(out/"frame-live.npz",z,stage=j,iteration=iteration,cost=cost,mu=mu)
            log("PHYSICAL_CHECKPOINT",stage=j,iteration=iteration,cost=cost,mu=mu,sha=sha)
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=solve(o,x)
        sha=save(out/f"frame-{j}.npz",x)
        del o
        ts=np.arange(9)/8
        Y=marks(cfg,[.011,.117,.257,.453,.684,.837,.986])
        Q=Profile(cfg,Y)
        U=CubicSpline(cfg["time_controls"],x[Q.k:].reshape(len(cfg["time_controls"]),-1),axis=0)
        checks=[]
        for t in ts:
            o=Fields(cfg,Y,np.linspace(0.,np.pi/2,168),t)
            checks.append(dict(o.rows(U(t),Q,x[:Q.k],info=True),eta=float(U(t)[-1])))
        residual=[Meridian(cfg,t).evaluate(np.r_[x[:Q.k],U(t)])/cfg["axial_price"] for t in ts]
        log("FRAME_COLUMN_CHECK",sha=sha,checks=checks,actual_mirrors=np.stack(residual).tolist())
        measured=[physical(cfg,x,t,240,84) for t in ts]
        fine=[physical(cfg,x,t,480,168) for t in [0.,.5,1.]]
        row=dict(stage=j,sha=sha,physical=measured,refined=fine)
        log("FRAME_SEAM_RECONSTRUCTION",**row);row["checks"]=checks;reports.append(row)
        (out/"frame.json").write_text(json.dumps(reports))
if __name__=="__main__":main()
