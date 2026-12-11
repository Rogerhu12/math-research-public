"""Whole-segment tensor residuals for an actual pair of physical
disks with rotational comparison. The mixed Gram coefficient controls
the whole time interval in the common rotating chart."""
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
    q,w=np.polynomial.legendre.leggauss(66)
    def primitive(p):
        x=p[:,None]*(1+q)/2
        a=waist(cfg,t,x.ravel())[0].reshape(x.shape)
        return (C0(cfg)*p/2)[:,None]*np.column_stack([-np.sin(a)@w,np.cos(a)@w])
    anchor=-primitive(np.array([np.pi/2]))[0,0]
    phase=np.asarray(p)%(2*np.pi)
    m=phase%np.pi
    z=primitive(np.minimum(m,np.pi-m))+np.array([anchor,0])
    z[m>np.pi/2,0]*=-1
    z[phase>=np.pi]*=-1
    return np.column_stack([z,np.zeros(len(p))])


def waist_angles(cfg,t,p,w):
    c=dict(cfg,arclength_modes=drift(cfg,t,w))
    C=C0(cfg)
    a,rho,rp,rpp=waist(c,t,p)
    if not np.iscomplexobj(w) and np.min(C/rho)<.04:raise ValueError("waist turn")
    N=np.array([np.cos(a),np.sin(a)]);T=np.array([-np.sin(a),np.cos(a)])
    O=[oval_points(c,t,p)[:,:2].T,C*T,-C*C*N/rho]
    jet=[rho*N,rp*N+C*T,(rpp-C*C/rho)*N+C*rp/rho*T]
    return np.stack([O,jet])

def drift(cfg,t,w):
    n=len(cfg["arclength_modes"])
    base=np.array(cfg["arclength_modes"])+w[:n]
    if len(w)==n:return base
    if len(w)==2*n-1:
        base[1:]+=t*w[n:]
        return base
    assert len(w)==3*n-2
    # Leave the first arclength harmonic affine with fixed positive
    # slope. Release the other harmonics independently at 1/2 and 1.
    base[1:]+=t*w[n:2*n-1]+(4*t*(1-t))*w[2*n-1:]
    return base

def measured(cfg,w,info=False):
    phi=np.linspace(0,np.pi/2,201)
    def c(t):return dict(cfg,arclength_modes=drift(cfg,t,w))
    clocks=np.linspace(0,1,17)
    turns=np.concatenate([C0(cfg)/waist(c(t),t,phi)[1] for t in clocks])
    P=oval_points(c(0.),0.,np.array([0.]))[0,0]
    Q=oval_points(c(1.),1.,np.array([np.pi/2]))[0,1]
    high=turns*cfg["R"]/C0(cfg)
    if info:
        return dict(p=float(P),q=float(Q),gap=float(P-Q),min_turn=float(turns.min()),
            max_focus=float(high.max()),maxima=high.reshape(len(clocks),-1).max(axis=1).tolist(),
            amplitudes=[drift(cfg,t,w).tolist() for t in (0.,.5,1.)])
    def hinge(z,h):return .5*(z+np.sqrt(z*z+(.006*h)**2))
    return np.r_[cfg["gap_weight"]*hinge(cfg["gap"]-P+Q,.0002),
        cfg["turn_weight"]*hinge(.128-turns,.003),
        cfg["turn_weight"]*hinge(high-.978,.0018)]

def jacobian(fun,w):
    return np.stack([fun(w+1.e-22j*z).imag*1.e22 for z in np.eye(len(w))],axis=-1)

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
        self.k0=self.D.shape[-1]
        self.speeds=spline(cfg,"speed_knots",3,3)(v)
        self.k1=self.k0+self.speeds.shape[1]
        self.k=self.k1+3*len(cfg["arclength_modes"])-2
        self.metric_cols=2*cfg["tensor_terms"]*(len(cfg["tensor_knots"])-2)
    def fields(self,x):
        J,Jp,Jpp=self.B+self.D@x[:self.k0]
        if np.min(J)<=0:raise ValueError("radial collapse")
        K=-Jpp/J
        DK=-(self.D[2]+K[:,None]*self.D[0])/J[:,None]
        return J,Jp,K,DK

def weight(A,w):return A.multiply(w[:,None]).tocsr()
def embed(O,n,right):
    Z=sp.csr_matrix((O.shape[0],n))
    return sp.hstack([O,Z] if right else [Z,O],format="csr")

class Surface:
    def __init__(self,cfg,v,phi,t):
        self.cfg=cfg;self.v=v;self.phi=phi;self.t=t
        C=C0(cfg);L=cfg["length"];K=cfg["start_K"]
        self.V=np.repeat(v,len(phi));self.nodes=len(self.V)
        self.q=Profile(cfg,v)
        P=np.polynomial.Polynomial
        e=P([1,0,0,-10,15,-6]);f=P([0,1,0,-6,8,-3]);g=P([0,0,.5,-1.5,1.5,-.5])
        spl_t=np.r_[[0.]*5,cfg["knots"],[1.]*5]
        bs=BSpline(spl_t,np.eye(len(spl_t)-6)[:,[2,-3]],5)
        def short_left(i):return (bs(v,i)[:,0]/L**i)*(cfg["knots"][1]*cfg["knots"][2]/20)
        def short_right(i):return (bs(v,i)[:,1]/L**i)*((1.-cfg["knots"][-2])*(1.-cfg["knots"][-3])/20)
        self.sigma=np.sqrt(cfg["pole_curvature"])
        spl=spline(cfg,"knots",3,3)
        n=cfg["modes"];self.d=spl.c.shape[1]*(n+1)
        self.p=3*self.d+2
        self.bases=[];self.operators=[];self.pole=[]
        # Exact angular derivatives of the prescribed waist, the moving normal
        # acceleration and the smooth tangent plane with a free polar Hessian.
        a,rho,rp,rpp=waist(cfg,t,phi)
        N=np.array([np.cos(a),np.sin(a)]);T=np.array([-np.sin(a),np.cos(a)])
        circle=np.array([np.cos(phi),np.sin(phi)])
        point=oval_points(cfg,t,phi)[:,:2].T
        O=[point,C*T,-C*C*N/rho]
        jet=[rho*N,rp*N+C*T,(rpp-C*C/rho)*N+C*rp/rho*T]
        self.inputs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        freq=2*np.arange(n+1)
        for i,j in self.inputs:
            ops=[];base=[]
            # V and W use a fixed auxiliary angular scale C(1-v).
            def tensor(b,A):return np.outer(b,A).ravel()
            def left(p):return p.deriv(i)(v)/L**i
            def right(p):return (-1)**i*p.deriv(i)(1-v)/L**i
            scale=(C*(1-self.V))**(-j)
            for axis in range(3):
                odd=int(axis<2)
                w=freq+odd
                M=np.cos(np.outer(phi,w)+(j-int(axis==1))*np.pi/2)*w**j
                op=sp.kron(sp.csr_matrix(spl(v,i)/L**i),sp.csr_matrix(M),format="csr")
                if axis<2:
                    E=tensor(left(e),O[j][axis])-K*L*L*tensor(short_left(i),jet[j][axis])
                    E+=L*tensor(right(f),np.cos(phi+(j-axis)*np.pi/2))
                else:
                    E=L*tensor(left(f),np.full(len(phi),float(j==0)))
                base.append(E*scale);ops.append(weight(op,scale))
            self.bases.append(np.stack(base))
            self.operators.append(ops)
            C2=2**j*np.cos(2*phi+j*np.pi/2)
            unit=np.full(len(phi),float(j==0))
            self.pole.append(np.stack([scale*tensor(right(e),unit),
                -scale*L**2*tensor(short_right(i),unit),-scale*L**2*tensor(short_right(i),C2)]))
        self.pole=np.stack(self.pole)
        self.bases=np.stack(self.bases)
        self.orig=waist_angles(cfg,t,phi,np.zeros(len(cfg["arclength_modes"])))
        self.active=[]
        r=P([0.,0.,0.,10.,-15.,6.])
        for i,j in self.inputs:
            # Quintic Hermite data at the waist. Use powers of the distance
            # to the pole and scale angular derivatives before contraction.
            d=(C*(1-v))**(-j)*(-1.)**i/L**i
            self.active.append(np.stack([r.deriv(i)(1-v)*d,-K*L*L*short_left(i)*(C*(1-v))**(-j)]))
        # Add the missing parity of the three Cartesian coordinates.
        # These are physical fields in the moving longitude. The comparison
        # tensor, in contrast, is stationary in material longitude.
        self.npre=self.d
        rr=cfg["odd_terms"]
        self.d+=spl.c.shape[1]*rr
        self.p=3*self.d+3
        self.phase=phi
        self.k=self.q.k+3*self.q.metric_cols
        G=spline(cfg,"tensor_knots",3,3)(v)
        A0=np.outer(self.phase,2*np.arange(1,cfg["tensor_terms"]+1))
        self.target=sp.kron(sp.csr_matrix(G),sp.csr_matrix(np.column_stack([np.cos(A0),np.sin(A0)])),format="csr")
        self.mixed=[]
        for r,(i,j) in enumerate(self.inputs):
            scale=(C*(1-self.V))**(-j)
            for col in range(3):
                shift=1 if col<2 else 2
                freq=2*np.arange(rr)+shift
                b=np.cos(np.outer(phi,freq)+(j-int(col!=1))*np.pi/2)*freq**j
                extra=sp.kron(sp.csr_matrix(spl(v,i)/L**i),sp.csr_matrix(b),format="csr")
                self.operators[r][col]=sp.hstack([self.operators[r][col],weight(extra,scale)],format="csr")
            h=short_right(i)
            self.mixed.append(-scale*L**2*np.outer(h,2**j*np.sin(2*phi+j*np.pi/2)).ravel())
        self.mixed=np.stack(self.mixed)
    def correction(self,w,jac):
        def angles(z):return waist_angles(self.cfg,self.t,self.phi,z)
        b=angles(w)-self.orig
        a=np.stack([np.einsum("iv,ica->cva",l,b[:,j]).reshape(2,-1) for l,(_,j) in zip(self.active,self.inputs)])
        if jac:
            u=jacobian(angles,w)
            self.angle_der=np.stack([np.einsum("iv,icad->cvad",l,u[:,j]).reshape(2,-1,len(w)) for l,(_,j) in zip(self.active,self.inputs)])
        return a
    def direct(self,x,w,jac):
        # x=(K,height,log principal value, angle, Cartesian fields).
        eta=x[2];K=x[0]
        if abs(eta)>4 or abs(K)>18:raise ValueError("polar range")
        l=np.exp(eta);r=K/l
        h=.5*(l+r);d=.5*(l-r)
        angle=0.;p=np.cos(angle);q=np.sin(angle)
        z=self.bases+np.stack([np.stack([a@b for a,b in zip(row,x[4:].reshape(3,-1))]) for row in self.operators])
        z[:,:2]+=self.correction(w,jac)
        rotated=self.pole[:,2]*p+self.mixed*q
        z[:,2]+=self.pole[:,0]*x[1]+self.pole[:,1]*h+rotated*d
        if jac:self.tail=np.stack([.5*(self.pole[:,1]-rotated)/l,self.pole[:,0],d*self.pole[:,1]+h*rotated,
            np.zeros_like(rotated)],axis=-1)
        return z
    def columns(self,D):
        w=np.einsum('icn,icnk->nk',D[:,:2],self.angle_der)
        tail=np.einsum("ij,ijk->jk",D[:,2],self.tail)
        O=[sp.csr_matrix(w),sp.csr_matrix(tail)]
        for col in range(3):
            Q=sum(weight(self.operators[i][col],D[i,col]) for i in range(6) if np.any(D[i,col]))
            if not sp.issparse(Q):Q=sp.csr_matrix((self.nodes,self.d))
            O.append(Q)
        return sp.hstack(O,format="csr")

    def local(self,X,r,speed,target,info=False):
        cfg=self.cfg
        dot=lambda a,b:(a*b).sum(axis=0)
        F,V,W,A,B,D=X
        q=1.-self.V
        a=dot(V,V);b=dot(V,W);c=dot(W,W)
        det=a*c-b*b
        area=np.sqrt(det)
        N=np.cross(W.T,V.T).T/area
        l=-dot(N,A);m=-dot(N,B);n=-dot(N,D)
        mean=(c*l+a*n-2*b*m)/(2*det)
        k=(l*n-m*m)/det
        # Use a nonnegative sum of squares for the principal half-gap.
        e=l/a
        f=(m-b*e)/area
        split=np.sqrt((mean-e)**2+f*f+1.e-24)
        z=V[2];u=W[2]
        hor=(l*u*u-2*m*u*z+n*z*z)/(a*u*u-2*b*u*z+c*z*z+1.e-30)
        p=dot(F[:2],N[:2])/q**2
        R=cfg["R"];hi=R*(mean+split);lo=R*(split-mean)
        cylinder=p-R*dot(N[:2],N[:2])/q**2
        radius=np.sqrt(dot(F,F))
        if not np.iscomplexobj(X) and (np.min(det)<.005 or not np.all(np.isfinite(hor))):raise ValueError("immersion range")
        u,v,w=target
        E=a/speed**2-1.-u;G=c/r**2-1.-w;B=b/(r*speed)-v
        x=1+u;y=1+w
        det0=x*y-v*v
        if not np.iscomplexobj(target) and (min(x)<.5 or min(det0)<.48):raise ValueError("tensor cone")
        d11=E/x;d12=(B-v*d11)/np.sqrt(det0)
        d22=(G*x-2*v*B+v*v*d11)/det0
        half=.5*(d11+d22)
        gap=np.sqrt((.5*(d11-d22))**2+d12*d12+1.e-24)
        if info:
            def peak(w):
                h=int(np.argmax(w));i,j=divmod(h,len(self.phi))
                return [float(w[h]),float(self.v[i]),float(self.phi[j])]
            return dict(time=float(self.t),relative=peak(abs(half)+gap),radius=peak(radius),
                focus=peak(np.maximum(hi,lo)),nest=peak(abs(R*k)/np.maximum(abs(hor),1.e-16)),
                cylindrical=peak(-cylinder),min_z=float(np.min(z/q)),min_p=float(np.min(p)),min_h=float(np.min(hor)),area=float(np.min(area)),
                metric_determinant=float(det0.min()),rms=float(np.sqrt(np.mean(d11*d11+2*d12*d12+d22*d22))))
        def plus(w,s,f):return .5*s*(w+np.sqrt(w*w+(.084*f)**2))
        rows=[d11,np.sqrt(2)*d12,d22]
        if cfg["spec"]>0:
            for w in [half+gap,gap-half]:rows.append(plus(w-cfg["threshold"],cfg["spec"],.08*cfg["threshold"]))
        for w in [hi,lo]:rows.append(plus(w-cfg["focus"],cfg["bend"],cfg["hinge"]))
        # Every offset is a radial graph in the cylindrical chart. No K/c price.
        for w in [.123-z/q,.041-cylinder]:rows.append(plus(w,cfg["orient"],.006))
        if self.t==0.:rows.append(plus(radius-cfg["outer"],cfg["price"],.00017))
        return np.stack(rows)

def gram(X):
    _,V,W=X[:3]
    dot=lambda a,b:(a*b).sum(axis=0)
    return np.stack([dot(V,V),dot(V,W),dot(W,W)])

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
            v=np.random.default_rng(8).normal(size=len(x));v/=np.linalg.norm(v);h=1.e-8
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
                    linear=-g@d
                    predicted=step*(2*linear+step*(pred-2*linear))
                    rel=(c-cost)/max(predicted,1.e-20)
                    mu=np.clip(mu*(.43 if step==1. and rel>.77 else .7 if step>=.5 and rel>.46 else 1.42 if step>=.25 else 2.7),1.e-14,1.e8)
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


def localized(cfg,rows,K):
    # Move all interior control coefficients of the nonlinear
    # boundary accelerations into the existing free radial fields.
    # The waist's omitted Fourier tail is measured separately.
    from itertools import combinations
    t=np.r_[[0.]*5,cfg["knots"],[1.]*5]
    m=len(cfg["knots"])-2
    def blossom(v):
        return sum(np.prod(np.where(np.isin(np.arange(5),a),v,1.-v))
            for a in combinations(range(5),2))/20
    u=np.array([blossom(t[j+1:j+6]) for j in range(m+6)])
    d=np.array([blossom(1.-t[j+1:j+6]) for j in range(m+6)])
    assert abs(u[2]-t[6]*t[7]/20)<1.e-14
    assert abs(d[-3]-(1.-t[-7])*(1.-t[-8])/20)<1.e-14
    x=np.linspace(0,1,1001)
    B=BSpline(t,np.eye(m+6),5)(x)
    assert max(abs(B@u-x*x*(1-x)**3/2))<5.e-16
    assert max(abs(B@d-(1-x)**2*x**3/2))<5.e-16
    phi=np.pi*np.arange(1024)/1024
    nf=cfg["modes"]+1
    P=np.outer(phi,2*np.arange(nf)+1)
    h=len(cfg["arclength_modes"])
    L=cfg["length"];k0=cfg["start_K"]
    output=rows.copy()
    for j,line in enumerate(output):
        c=dict(cfg,arclength_modes=line[:h])
        a,rho,_,_=waist(c,0.,phi)
        O=np.stack([np.cos(a),np.sin(a)])*rho
        coeff=np.stack([np.cos(P).T@O[0],np.sin(P).T@O[1]])*(2./len(phi))
        tail=max(abs(np.cos(P)@coeff[0]-O[0]).max(),abs(np.sin(P)@coeff[1]-O[1]).max())
        if j<=len(rows)//2:
            log("PHYSICAL_TAIL",node=j,angular=float(tail),position=float(tail*abs(k0)*L**2*.01728))
        z=line[h+3:].reshape(3,-1)[:,:m*nf].reshape(3,m,nf)
        z[:2]-=k0*L**2*u[None,3:-3,None]*coeff[:,None,:]
        l=np.exp(line[h+1])
        assert line[h+2]==0.
        z[2,:,:2]-=L**2*d[3:-3,None]*np.r_[(l+K/l)/2,(l-K/l)/2][None,:]
    return output


def paired(X,Y):
    a,b=X[1:3];c,d=Y[1:3]
    dot=lambda u,v:(u*v).sum(axis=0)
    return np.stack([dot(a,c),.5*(dot(a,d)+dot(b,c)),dot(b,d)])

def relative(G,T):
    x,y,z=G
    a,c=T
    return np.stack([x*np.exp(-a)-1,y*np.exp(-.5*(a+c)),z*np.exp(-c)-1])

def residual(cfg,t):
    x,y,z=relative(t[:3],t[3:])
    m=.5*(x+z);d=np.sqrt(.25*(x-z)**2+y*y+1.e-24)
    def hinge(v):return .5*cfg["spec"]*(v+np.sqrt(v*v+(.07*cfg["threshold"])**2))
    return np.stack([x,np.sqrt(2)*y,z,hinge(m+d-cfg["threshold"]),hinge(d-m-cfg["threshold"])])

def sizes(cfg):
    k=2*len(cfg["arclength_modes"])
    p=3+3*(len(cfg["knots"])-2)*(1+cfg["modes"])
    return k,p

class Actual:
    def __init__(self,cfg,v,phi):
        self.cfg=cfg;self.v=v;self.phi=phi
        self.k,self.p=sizes(cfg)
        self.fields=[Surface(cfg,v,phi,float(i)) for i in range(2)]
        self.N=self.fields[0].nodes
        self.q=self.k+2*self.p
        self.size=self.q+2*len(v)
        T=sp.eye(self.size,format="csr")
        self.maps=[T[np.r_[0:self.k,self.k+j*self.p:self.k+(j+1)*self.p]] for j in (0,1)]
        self.profiles=[T[self.q+i*len(v)+np.repeat(np.arange(len(v)),len(phi))] for i in range(2)]
    def geometry(self,x,jac=False):
        return [o.direct((T@x)[self.k-1:],x[:self.k-1],jac) for T,o in zip(self.maps,self.fields)]
    def fresh(self,u):
        x=np.r_[u,np.zeros(self.size-self.q)]
        X,Y=self.geometry(x)
        H=.5*(gram(X)+gram(Y))
        x[self.q:]=np.log(H[[0,2]].reshape(2,len(self.v),-1).mean(axis=2)).ravel()
        return x
    def evaluate(self,x,jac=False,info=False):
        cfg=self.cfg
        X=self.geometry(x,jac)
        target=np.stack([A@x for A in self.profiles])
        pairs=[(0,0),(1,1),(0,1)]
        H=[paired(X[i],X[j]) for i,j in pairs]
        spectra=[]
        for F in H:
            a,b,c=relative(F,target)
            spectra.append(np.abs(.5*(a+c))+np.hypot(.5*(a-c),b))
        peak=float(np.max(spectra))
        w=x[:self.k-1]
        val=measured(cfg,w)
        ones=np.ones(self.N);zeros=np.zeros((3,self.N))
        if info:
            def loc(v):
                h=v.argmax();i,j=divmod(h,len(self.phi))
                return [float(v[h]),float(self.v[i]),float(self.phi[j])]
            G=[]
            for t in np.linspace(0.,1.,17):
                Y=(1.-t)*X[0]+t*X[1]
                a,b,c=relative(gram(Y),target)
                g=self.fields[0].local(Y,ones,ones,zeros,True)
                g["time"]=float(t)
                g["error"]=loc(abs(.5*(a+c))+np.hypot(.5*(a-c),b))
                G.append(g)
            def worst(k):return max((g[k]+[g["time"]] for g in G),key=lambda a:a[0])
            D=gram(X[1]-X[0])
            a,b,c=relative(D,target)
            return dict(envelope=peak,parts=[loc(v) for v in spectra],actual=worst("error"),
                bend_loss=loc((1+.5*(a+c)+np.hypot(.5*(a-c),b))/4),focus=worst("focus"),
                radius=G[0]["radius"],cylinder=worst("cylindrical"),min_z=min(g["min_z"] for g in G))
        if jac:
            gradient=np.zeros_like(x);Hess=np.zeros((len(x),len(x)))
            B=jacobian(lambda v:measured(cfg,v),w)
            r=len(w)
            gradient[:r]=B.T@val;Hess[:r,:r]=B.T@B
        def contract(T,f):
            live=np.flatnonzero(abs(f)>1.e-11)
            if not len(live):return
            U=T[live];U.eliminate_zeros()
            gradient[:]+=U.T@f[live]
            for k in range(0,len(live),cfg["chunk"]):
                L=U[k:k+cfg["chunk"]];ids=np.unique(L.indices)
                if len(ids)==0:continue
                B=L[:,ids].toarray()
                Hess[np.ix_(ids,ids)]+=B.T@B
        cost=val@val
        eps=1.e-22
        for (i,j),D in zip(pairs,H):
            A=np.vstack([D,target])
            R=residual(cfg,A);cost+=np.sum(R*R)
            if jac:
                B=A.astype(complex);M=[]
                for u in range(5):
                    B[u]+=1j*eps
                    M.append(residual(cfg,B).imag/eps)
                    B[u]=A[u]
                for z,f in enumerate(R):
                    a,b,c,d,e=[r[z] for r in M]
                    U=weight(self.profiles[0],d)+weight(self.profiles[1],e)
                    for s,t in ([(i,j)] if i==j else [(i,j),(j,i)]):
                        _,V,W=X[t][:3]
                        G=np.zeros_like(X[t])
                        G[1]=a*V+.5*b*W
                        G[2]=.5*b*V+c*W
                        if i==j:G*=2
                        U+=self.fields[s].columns(G)@self.maps[s]
                    contract(U,f)
        for i,o in enumerate(self.fields):
            L=o.local(X[i],ones,ones,zeros)[5:]
            cost+=np.sum(L*L)
            if jac:
                T=X[i].astype(complex);Q=np.empty((len(L),*X[i].shape))
                for z in range(6):
                    for a in range(3):
                        T[z,a]+=1j*eps
                        Q[:,z,a]=o.local(T,ones,ones,zeros)[5:].imag/eps
                        T[z,a]=X[i][z,a]
                for G,f in zip(Q,L):contract(o.columns(G)@self.maps[i],f)
        if jac:return float(cost),peak,gradient,Hess
        return float(cost),peak

def project(cfg,data):
    k,p=sizes(cfg)
    x=data["X"]
    if "rotor" in data:return x.copy()
    old=x[k:].reshape(2,-1)
    U=np.column_stack([old[:,:2],np.zeros(2),
        old[:,3:].reshape(2,3,-1)[:,:,:((p-3)//3)].reshape(2,-1)])
    h=k//2
    W=np.array([drift(cfg,t,x[:k-1])+np.r_[t*cfg["first_motion"],np.zeros(h-1)] for t in [0.,1.]])
    U=localized(cfg,np.column_stack([W,U]),x[k-1])[:,h:]
    return np.r_[x[:k],U.ravel()]

def check(cfg,u,r):
    v=np.unique(np.r_[marks(cfg,(np.arange(r)+.374)/r),.00011,.99991,cfg["ys"]])
    a=12*r+21
    phi=(np.arange(a)+.5)*np.pi/(2*a)
    rows=[]
    for y in np.array_split(v,7):
        o=Actual(cfg,y,phi)
        rows.append(o.evaluate(o.fresh(u),info=True))
        del o
    def worst(k):return max((v[k] for v in rows),key=lambda b:b[0])
    return dict(envelope=max(t["envelope"] for t in rows),
        parts=[max((v["parts"][i] for v in rows),key=lambda b:b[0]) for i in range(3)],
        min_z=min(v["min_z"] for v in rows),
        **{k:worst(k) for k in ("actual","focus","radius","cylinder","bend_loss")})

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    src=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(src.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(src,allow_pickle=False)
    u=project(cfg,data)
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        phi=np.unique(np.r_[0.,np.pi/2,(np.arange(cfg["angles"])+cfg["shift"])*np.pi/2/cfg["angles"],cfg["xs"]])
        y=np.unique(np.r_[marks(cfg,cfg["off"]),cfg["ys"]])
        o=Actual(cfg,y,phi)
        x=o.fresh(u)
        if j==0:log("ROTATING_INPUT",**check(cfg,u,6))
        def save(z,v):
            path=out/v;tmp=out/"tmp"
            with tmp.open("wb") as h:np.savez_compressed(h,X=z[:o.q],target=z[o.q:],r=y,rotor=True)
            tmp.replace(path);return hashlib.sha256(path.read_bytes()).hexdigest()
        def checkpoint(z,it,c,mu):
            log("BODY_STEP",it=it,stage=j,sha=save(z,"disk-live.npz"))
        o.checkpoint=checkpoint
        x=solve(o,x)
        u=x[:o.q]
        log("ROTATING_ACTUAL",stage=j,K=float(x[o.k-1]),waist=measured(cfg,x[:o.k-1],True),
            sha=save(x,f"disk-{j}.npz"),coarse=check(cfg,u,7),fine=check(cfg,u,12))
if __name__=="__main__":main()
