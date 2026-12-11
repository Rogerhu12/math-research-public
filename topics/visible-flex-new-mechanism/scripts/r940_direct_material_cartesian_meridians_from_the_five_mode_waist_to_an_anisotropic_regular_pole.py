"""Transport exact initial area by two successive triangular maps, first
changing latitude angles at fixed radius, then radii along physical rays.
Both the physical positions and the two independent Gram eigenvalues are evaluated."""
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
    def hinge(z,h):return .5*(z+np.sqrt(z*z+(.037*h)**2))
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
                    E=tensor(left(e),O[j][axis])-K*L*L*tensor(left(g),jet[j][axis])
                    E+=L*tensor(right(f),np.cos(phi+(j-axis)*np.pi/2))
                else:
                    E=L*tensor(left(f),np.full(len(phi),float(j==0)))
                base.append(E*scale);ops.append(weight(op,scale))
            self.bases.append(np.stack(base))
            self.operators.append(ops)
            C2=2**j*np.cos(2*phi+j*np.pi/2)
            unit=np.full(len(phi),float(j==0))
            self.pole.append(np.stack([scale*tensor(right(e),unit),
                -scale*L**2*tensor(right(g),unit),-scale*L**2*tensor(right(g),C2)]))
        self.pole=np.stack(self.pole)
        self.bases=np.stack(self.bases)
        self.orig=waist_angles(cfg,t,phi,np.zeros(len(cfg["arclength_modes"])))
        self.active=[]
        r=P([0.,0.,0.,10.,-15.,6.])
        for i,j in self.inputs:
            # Quintic Hermite data at the waist. Use powers of the distance
            # to the pole and scale angular derivatives before contraction.
            d=(C*(1-v))**(-j)*(-1.)**i/L**i
            self.active.append(np.stack([r.deriv(i)(1-v)*d,-K*L*L*g.deriv(i)(v)*d*(-1.)**i]))
        # Add the missing parity of the three Cartesian coordinates.
        # These are physical fields in the moving longitude. The comparison
        # tensor, in contrast, is stationary in material longitude.
        self.npre=self.d
        rr=cfg["odd_terms"]
        self.d+=spl.c.shape[1]*rr
        self.p=3*self.d+3
        self.phase=phi-t*np.pi/2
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
            h=(-1)**i*g.deriv(i)(1-v)/L**i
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
        angle=2*x[3];p=np.cos(angle);q=np.sin(angle)
        z=self.bases+np.stack([np.stack([a@b for a,b in zip(row,x[4:].reshape(3,-1))]) for row in self.operators])
        z[:,:2]+=self.correction(w,jac)
        rotated=self.pole[:,2]*p+self.mixed*q
        z[:,2]+=self.pole[:,0]*x[1]+self.pole[:,1]*h+rotated*d
        if jac:self.tail=np.stack([.5*(self.pole[:,1]-rotated)/l,self.pole[:,0],d*self.pole[:,1]+h*rotated,
            2*d*(self.mixed*p-self.pole[:,2]*q)],axis=-1)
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
        def plus(w,s,f):return .5*s*(w+np.sqrt(w*w+(.047*f)**2))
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

def marks(cfg,off):
    v=np.array(cfg["knots"])
    return (v[:-1,None]+np.outer(np.diff(v),off)).ravel()

def price_field(H,V):
    # Eigenvalue interval of V relative to H.
    u,v,w=np.moveaxis(H,-1,0)
    l,m,n=np.moveaxis(V,-1,0)
    det=u*w-v*v
    x=l/u
    y=(m-v*x)/np.sqrt(det)
    z=(n*u-2*m*v+v*v*x)/det
    half=.5*(x+z);gap=np.hypot(.5*(x-z),y)
    return half-gap,half+gap



def antiderivative(x):
    # H(theta)=theta+J(theta), H(0)=0, half-turn periodic J
    n=x.shape[-1]
    f=2*np.fft.rfftfreq(n,1./n);f[0]=1
    a=np.fft.rfft(x,axis=-1)/(1j*f)
    a[...,0]=0.;a[...,-1]=0.
    b=np.fft.irfft(a,n,axis=-1)
    return b-b[...,:1]

def grid_at(a,x):
    # Periodic local interpolation through ten consecutive samples
    n=a.shape[-1];y=x*(n/np.pi)
    i=np.floor(y).astype(int)
    q=y-i
    j=np.arange(len(x))[:,None]
    vals=0.
    for k in range(-4,6):
        z=1.
        for r in range(-4,6):
            if k!=r:z=z*(q-r)/(k-r)
        vals=vals+z*a[...,j,(i+k)%n]
    return vals

class Body:
    def __init__(self,cfg,raw,n):
        x=raw['X'];k=2*len(cfg['arclength_modes'])
        w=x[:k-1];K=x[k-1]
        states=x[k:].reshape(2,-1)
        self.cfg=cfg
        self.phi=np.pi*np.arange(n)/n
        self.edge=np.array(cfg["knots"])
        from numpy.polynomial.legendre import leggauss
        s,g=leggauss(6);s=(s+1)/2
        y=marks(cfg,s);M=np.vander(s,6,increasing=True)
        self.P=[]
        for i in range(2):
            a=[]
            for v in np.array_split(y,16):
                o=Surface(cfg,v,self.phi,float(i))
                X=o.direct(np.r_[K,states[i]],w,False)
                # Use X_v and X_theta separately to avoid cancellation
                # in the radial derivative at a pole.
                X=X[1:3].reshape(2,3,len(v),n)
                X[1]*=(1-v)[:,None]
                a.append(X)
                del o
            A=np.concatenate(a,axis=2).reshape(2,3,-1,6,n)
            self.P.append(np.einsum('ij,acvjn->acivn',np.linalg.inv(M),A,optimize=True))
    def raw(self,r,t):
        ix=np.searchsorted(self.edge,r,side="right")-1
        u=self.edge[ix];d=self.edge[ix+1]-u;z=(r-u)/d
        V=(1-t)*self.P[0]+t*self.P[1]
        a=np.zeros((2,3,len(r),len(self.phi)))
        b=np.zeros_like(a)
        for k in range(5,-1,-1):
            b=b*z[:,None]+a
            a=a*z[:,None]+V[:,:,k][:,:,ix,:]
        a[1]/=(1.-r)[:,None]
        b/=d[:,None]
        b[1]=(b[1]+a[1])/(1.-r)[:,None]
        return a,b
    def forms(self,r,t,k,l):
        a,b=self.raw(r,t)
        factor=np.array([k,k,l])[:,None,None]
        U,W=a*factor;P,Q=b*factor
        dot=lambda a,b:(a*b).sum(axis=0)
        G=np.stack([dot(U,U),dot(U,W),dot(W,W)])
        Z=np.cross(W,U,axis=0)
        dZ=np.cross(Q,U,axis=0)+np.cross(W,P,axis=0)
        q=np.sqrt(dot(Z,Z))
        return G,q,dot(Z,dZ)/q

def clock(q,dq):
    v=q.mean(axis=-1,keepdims=True)
    H=q/v
    Hp=(dq-dq.mean(axis=-1,keepdims=True)*H)/v
    return np.stack([antiderivative(H-1.),H,antiderivative(Hp)])

def inverse(data,x):
    z=x.copy()
    for i in range(9):
        f=grid_at(data[:2],z)
        h=(z-x+f[0])/f[1]
        z-=np.clip(h,-.51,.51)
        if np.max(abs(h))<4.e-13:break
    if np.max(abs(z-x+grid_at(data[0],z)))>1.e-8:
        # The monotone inverse has a unique lift, independent of Newton.
        a=x-np.pi;b=x+np.pi
        for i in range(49):
            c=(a+b)/2
            j=c+grid_at(data[0],c)<x
            a=np.where(j,c,a);b=np.where(j,b,c)
        z=(a+b)/2
    J=grid_at(data,z)
    assert np.max(abs(z-x+J[0]))<1.e-8 and J[1].min()>0
    return z,J


def audit(cfg,A,test,zpath):
    from scipy.optimize import brentq
    from numpy.polynomial.legendre import leggauss,legvander,legint,legval
    n=test["gauss"]
    s,q=leggauss(n);edge=A.edge
    y=marks(cfg,(1+s)/2)
    weights=np.outer(np.diff(edge),q/2).ravel()
    phi=(np.arange(test["angles"])+test["shift"])*np.pi/test["angles"]
    x=np.broadcast_to(phi,(len(y),len(phi)))
    times=np.linspace(0.,1.,test["clocks"])
    C=C0(cfg);L=cfg["length"]
    area=lambda q:float(4*np.pi*C*L*(weights@((1.-y)*q.mean(axis=1))))
    def flipped(a):return np.roll(a,-len(A.phi)//2,axis=-1)
    G0,b0,d0=A.forms(y,0.,1.,1.)
    G1,b1,d1=A.forms(y,1.,1.,1.)
    G=grid_at(G0,x)
    N=len(A.phi);panels=len(edge)-1
    cols=np.arange(N)[None,:]
    freq=2*np.arange(N//2+1)
    M=np.linalg.inv(legvander(s,n-1))
    VV=legvander(s,n)
    def rotate(q,g):
        return np.fft.irfft(np.fft.rfft(q,axis=-1)*np.exp(-1j*freq*g),N,axis=-1)
    def tangent(q):
        return np.fft.irfft(np.fft.rfft(q,axis=-1)*(1j*freq),N,axis=-1)
    def coeff(q):
        return np.einsum("ij,kjl->ikl",M,q.reshape(-1,n,N))
    def row_integrals(q):
        # q is normalized by L*C*(1-v). Accumulate separately on every ray.
        f=coeff((1.-y[:,None])*q)
        B=legint(f*np.diff(edge)[None,:,None]/2,lbnd=-1,axis=0)
        Z=np.vstack([np.zeros((1,N)),B.sum(axis=0).cumsum(axis=0)])
        B[0]+=Z[:-1]
        return B,Z,f
    # Optimal small-displacement transfer under a flat auxiliary
    # angular/radial shear norm. A stream F has zero mean on every row
    # and vanishes with its first two jets on both boundary circles.
    P=spline(cfg,"knots",3,4)
    T=P(y);Tp=P(y,1);Tpp=P(y,2)
    xx=1-y
    T1=Tp/xx[:,None]
    T2=(Tpp+T1)/xx[:,None]
    spectral=[]
    for j in range(1,test["modes"]+1):
        m=2*j;dr=m*L/(C*xx**2);dw=C*xx/(m*L)
        # Penalize radial-angle and angle-radial derivatives and the
        # two diagonal strains of a first order area displacement.
        B=np.vstack([dr[:,None]*T,dw[:,None]*T2,test['diag']*T1])
        w=np.sqrt(weights*xx)
        Ls=np.linalg.pinv(B*np.tile(w,3)[:,None])*np.tile(w,3)[None,:]
        spectral.append((dr,dw,Ls))
    def smooth(E,dE,qr,g):
        Q,_,_=row_integrals(E-qr)
        I=np.einsum("jk,kim->ijm",VV,Q).reshape(-1,N)
        fft=lambda x:np.fft.rfft(x,axis=-1)
        inv=lambda x:np.fft.irfft(x,N,axis=-1)
        U=fft(I);V=fft(dE-rotate(d0,g));W=fft(E-qr)
        a=np.zeros_like(U);b=np.zeros_like(U)
        for j,(dr,dw,A) in enumerate(spectral,1):
            h=-A@np.r_[dr*U[:,j],dw*V[:,j],test['diag']*W[:,j]]
            a[:,j]=T1@h;b[:,j]=T2@h
        return E+inv(a),dE+inv(b)
    # Stream coordinates: in order use chi_v, chi_vv, chi_theta,
    # chi_thetatheta, chi_vtheta. Include the constant angular mode.
    freq0=2*np.arange(1,test["active"]+1)
    modes=np.r_[0.,freq0,freq0]
    phase=np.r_[np.zeros(len(freq0)+1),np.full(len(freq0),-np.pi/2)]
    basis=[np.cos(np.outer(A.phi,modes)+phase+i*np.pi/2)*(modes**i) for i in range(3)]
    rows=[T,Tp,Tpp]
    groups=[(1,0),(2,0),(0,1),(0,2),(1,1)]
    nfree=T.shape[1]*len(modes)
    def stream(z):
        mat=z.reshape(T.shape[1],len(modes))
        return [(rows[i]@mat)@basis[j].T for i,j in groups]
    C0data=clock(b0,d0)
    init_grid=np.concatenate([G0,tangent(G0),b0[None],d0[None],tangent(b0)[None]])
    def metric(v,r,rv,rp,phiv,phit,Z,Q,E):
        # In the mixed frame L dv, C(1-v) dtheta.
        x=1.-v
        a,b,c=Z
        u0,b_,c_=Q
        A=rp*(L/C)/x
        B=(1.-r)/x
        D=phiv*(C/L)*x
        g0=c_*phit**2
        f0=phit*(b_+c_*D)
        g=a*A**2+2*b*A*B+c*B**2
        f=rv*(a*A+b*B)
        H=g/g0;st=np.sqrt(H)
        return np.stack([(H-1.)/st,(f-H*f0)/(E*st)])
    def setup(g,E,dE,qr,Gb):
        u=1-y[:,None]
        # The reference density already includes a mean-free transfer.
        J=clock(E,dE)
        aa=grid_at(J,np.full((len(y),1),g))
        center=A.phi[None,:]+J[0]-g-aa[0]
        slope=J[2]-aa[2]
        m=b0.mean(axis=-1,keepdims=True);dm=d0.mean(axis=-1,keepdims=True)
        x=u*m;dx=u*dm-m
        D,Z,f0=row_integrals(qr)
        Q,ZZ,_=row_integrals(E)
        H0=np.einsum("jk,kim->ijm",VV,Q).reshape(-1,N)
        dH=tangent(H0)
        Btheta=tangent(D)
        ftheta=tangent(f0)
        # Integrate the angular derivative from the nearest boundary
        # before division by the vanishing polar area. The zero-order
        # radial inverse can still use monotone forward masses.
        def dtail(f):
            c0=legint(f*np.diff(edge)[None,:,None]/2,lbnd=1.,axis=0)
            total=legval(-1.,c0)
            c0[0]+=np.vstack([np.cumsum(total[:0:-1],axis=0)[::-1],np.zeros((1,N))])
            return tangent(c0)
        Bt_top=dtail(f0)
        Et_top=dtail(coeff((1.-y[:,None])*E))
        top_theta=np.einsum("jk,kim->ijm",VV,Et_top).reshape(-1,N)
        div=2/np.diff(edge)[None,:,None]
        from numpy.polynomial.legendre import legder
        zcoeff=[coeff(F) for F in Gb]
        zder=[legder(F,axis=0)*div for F in zcoeff]
        fr=legder(f0,axis=0)*div
        def inverse_r(H):
            I=np.array([np.searchsorted(z,h)-1 for z,h in zip(Z.T,H.T)]).T.clip(0,panels-1)
            def pull(A):return A[:,I,cols]
            a=Z[I,cols];b=Z[I+1,cols]
            length=edge[I+1]-edge[I]
            w=(H-a)*2/(b-a)-1
            lower=-np.ones_like(w);upper=-lower
            P=pull(D);W=pull(f0)
            def ev(q):return legval(w,q,tensor=False)
            for h in range(15):
                diff=ev(P)-H
                lower=np.where(diff<0,w,lower);upper=np.where(diff>0,w,upper)
                d=diff*2/(length*ev(W))
                proposal=w-d
                w=np.where((proposal>=lower)&(proposal<=upper),proposal,(upper+lower)*.5)
                if abs(d).max()<1.e-10:break
            if abs(ev(P)-H).max()>1.e-10:raise ValueError("radial inverse")
            r=edge[I]+.5*(w+1)*length
            return r,ev(W),lambda A:ev(pull(A))
        def eval_at(z,jac=False):
            h,k,l,m0,n0=stream(z)
            U=E+n0/u
            if U.min()<.10:raise ValueError("density cone")
            phi,R=inverse(C0data,center+h/x)
            phiv=(slope+(k-h*dx/x)/x-R[2])/R[1]
            phit=U/(b0.mean(axis=-1,keepdims=True)*R[1])
            Q=grid_at(init_grid,phi)
            r,B,ev=inverse_r(H0+l)
            rv=u*U/B
            rp=(np.where(y[:,None]<.63,dH-ev(Btheta),top_theta-ev(Bt_top))+m0)/B
            G=np.stack([ev(F) for F in zcoeff])
            p=metric(y[:,None],r,rv,rp,phiv,phit,G,Q[:3],U)
            if not jac:return p,float(U.min()),[phi,r,rv,rp,phiv,phit,G,Q[:3],U]
            Dr=np.stack([ev(F) for F in zder])
            Bt=ev(ftheta);Br=ev(fr)
            a,av,ap=Q[6:]
            grad=[]
            for i,j,k,l,m0 in np.eye(5):
                du=m0/u
                dp=i/(u*a)
                dv=(j/u+i/u**2-(av+ap*phiv)*dp)/a
                dt=(du-ap*phit*dp)/a
                dr=k/B
                dvv=(m0-Br*rv*dr)/B
                dpp=(l-(Bt+Br*rp)*dr)/B
                eps=1.e-21j
                q=metric(y[:,None],r+eps*dr,rv+eps*dvv,rp+eps*dpp,phiv+eps*dv,phit+eps*dt,G+eps*Dr*dr,Q[:3]+eps*Q[3:6]*dp,U+eps*du)
                grad.append(q.imag*1.e21)
            return p,np.stack(grad)
        return eval_at
    def optimize(eval_at,start,t):
        sel=np.arange(N)[::test["stride"]]
        J0=[b[sel] for b in basis]
        def large(p):
            d=np.linalg.norm(p,axis=0)
            return d*(np.hypot(2.,d)+d)*.5
        z=zpath(t);mu=.0001;initial=-1.
        tracks=[]
        for it in range(test["steps"]):
            p,G=eval_at(z,True)
            prices=large(p);peak=prices.max()
            if it==0:
                initial=peak
                direction=np.random.default_rng(35).normal(size=len(z))
                direction/=max(abs(v).max() for v in stream(direction))
                est=sum(a*b for a,b in zip(G,stream(direction)))
                h=2.e-6
                exact=(eval_at(z+h*direction)[0]-eval_at(z-h*direction)[0])/(2*h)
                err=float(abs(exact-est).max()/abs(est).max())
                log("CHECK_PHASE",t=float(t),initial=float(peak),error=err)
                if err>.003:raise ValueError("stream derivative")
            power=test["powers"][min(it,len(test["powers"])-1)]
            G=G[:,:,:,sel]
            W=weights[:,None]**.3*(1.-y[:,None])**.2
            W=W*(.05+(prices[:,sel]/peak)**2)**(.25*(power-2))
            cost=np.sum((W*p[:,:,sel])**2)
            H=np.zeros((nfree,nfree));b=np.zeros(nfree)
            for i in range(panels):
                I=slice(i*n,i*n+n)
                selected=np.flatnonzero(np.any(T[I],axis=0))
                ix=(selected[:,None]*len(modes)+np.arange(len(modes))).ravel()
                J=sum(np.einsum("ijk,jl,km->ijklm",G[op,:,I],rows[a][I][:,selected],J0[c]) for op,(a,c) in enumerate(groups))
                J=(J*W[I][None,:,:,None,None]).reshape(-1,len(ix))
                target=(p[:,I][:,:,sel]*W[I]).ravel()
                H[np.ix_(ix,ix)]+=J.T@J
                b[ix]+=J.T@target
            d0=np.diag(H)
            best=cost;step=0.
            for trial in range(4):
                D=cho_factor(H+np.diag(mu*np.maximum(d0,1.e-6)),lower=True)
                dz=cho_solve(D,-b)
                for k in range(7):
                    a=.5**k
                    try:Q=eval_at(z+a*dz)[0]
                    except (ValueError,AssertionError):continue
                    val=np.sum((W*Q[:,:,sel])**2)
                    testpeak=large(Q).max()
                    if val<best and testpeak<peak*(1.25 if power==2 else 1.022):
                        best=val;step=a;nextz=z+a*dz
                        break
                if step:break
                mu*=8.
            if not step:break
            mu=max(1.e-10,mu*(.35 if step==1 else 1.12))
            z=nextz
            tracks.append([it,step,float(testpeak),float(mu),float(best/cost)])
            if it%4==0:log("TRANSFER_STEP",t=float(t),it=it,value=tracks[-1])
        p,m,fields=eval_at(z)
        phi,r,rv,rp,phiv,phit,g,Q,U=fields
        x=1.-y[:,None]
        a,b,c=g
        Y=rp*(L/C)/x;Z=(1-r)/x
        F=np.stack([rv**2*a,rv*(a*Y+b*Z),a*Y*Y+2*b*Y*Z+c*Z**2])
        a,b,c=Q
        B=phiv*(C/L)*x
        K=np.stack([a+2*b*B+c*B**2,phit*(b+c*B),phit**2*c])
        lo,hi=price_field(np.moveaxis(K,0,-1),np.moveaxis(F,0,-1))
        e=np.maximum(hi-1,1-lo)
        idx=np.unravel_index(e.argmax(),e.shape)
        return z,dict(t=float(t),initial=float(initial),density=m,peak=float(e.max()),identity=float(abs(e-large(p)).max()),
            max_area=float(abs(np.sqrt(lo*hi)-1.).max()),site=[float(y[idx[0]]),float(phi[idx]),float(A.phi[idx[1]])],
            collar=float(e[y<.025].max()),steps=len(tracks),history=tracks)
    info=[];sol=[]
    for t in test['times']:
        _,W=A.raw(np.array([0.]),t)[0]
        k=1./np.linalg.norm(W,axis=0).mean()
        U,V=A.raw(y,t)[0]
        unitnormal=np.cross(V,U,axis=0)
        horizontal=(unitnormal[:2]**2).sum(axis=0);zz=unitnormal[2]**2
        need=area(b0)
        def total(l):return area(k*np.sqrt(horizontal*l*l+k*k*zz))
        lam=brentq(lambda l:total(l)-need,.95,1.05,xtol=1.e-14)
        Gb,qr,_=A.forms(y,t,k,lam)
        g=t*np.pi/2
        # Transfer the difference of column masses on interior circles.
        # The seam term corrects the original longitude speed at v=0.
        v=y[:,None];u=1.-v
        seam=k*np.linalg.norm(W,axis=0)-1.
        core=rotate(b0,g)+u**3*(1+4*v)*seam
        dcore=rotate(d0,g)+u**2*(1-16*v)*seam
        diff=weights@(u*(qr-core))
        f=140*v**3*u**2
        df=140*v**2*u*(3-5*v)
        E=core+f*diff;dE=dcore+df*diff
        E,dE=smooth(E,dE,qr,g)
        z,d=optimize(setup(g,E,dE,qr,Gb),np.zeros(nfree),t)
        sol.append(z)
        np.savez_compressed(Path(sys.argv[2])/"mass-live.npz",coeff=np.stack(sol),times=test["times"][:len(sol)])
        info.append(d)
        result=d.copy();del result["history"]
        log("STEADY",**result)
    return dict(test=test,values=info,coeff=np.stack(sol),peak=max(q["peak"] for q in info),dimension=nfree)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    src=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(src.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    raw=np.load(src,allow_pickle=False)
    for j,test in enumerate(cfg["checks"]):
        body=Body(cfg,raw,test["body"])
        archive=Path(cfg["other"]["input"])
        assert hashlib.sha256(archive.read_bytes()).hexdigest()==cfg["other"]["sha"]
        w=np.load(archive,allow_pickle=False)["coeff"]
        t=np.array(cfg["sample_times"])
        a=np.argsort(t)
        p=np.vstack([np.zeros_like(w[0]),w[a],np.zeros_like(w[0])])
        tt=np.r_[0.,t[a],1.]
        act=test['active']
        wp=p.reshape(len(p),-1,1+2*act)
        cc=wp[:,:,1:1+act]-1j*wp[:,:,1+act:]
        phase=np.pi*np.arange(1,act+1)
        # Decompose the stream into stationary and material-rotating
        # pieces with the least integrated squared second time derivative.
        P=CubicSpline(tt,np.eye(len(tt)),bc_type="natural")
        ends=P(tt,2)
        h=np.diff(tt)
        E=ends[:-1];F=ends[1:]
        Q=(E.T@(h[:,None]*(2*E+F))+F.T@(h[:,None]*(2*F+E)))/6
        Q+=test["ridge"]*np.eye(len(tt))
        split=np.zeros_like(cc)
        for j,m in enumerate(phase):
            d=np.exp(-1j*m*tt)
            # station(t_i) + d_i*rotating(t_i) == coeff(t_i)
            split[:,:,j]=np.linalg.solve(Q+d.conj()[:,None]*Q*d[None,:],d.conj()[:,None]*(Q@cc[:,:,j]))
        stat=CubicSpline(tt,cc-np.exp(-1j*tt[:,None]*phase)[:,None,:]*split,bc_type="natural")
        move=CubicSpline(tt,split,bc_type="natural")
        mean=CubicSpline(tt,wp[:,:,:1],bc_type="natural")
        def interp(r):
            z=stat(r)+np.exp(-1j*phase*r)*move(r)
            return np.concatenate([mean(r),z.real,-z.imag],axis=1).ravel()
        r=audit(cfg,body,test,interp)
        a=out/f"mass-{j}.npz"
        np.savez_compressed(a,coeff=r.pop("coeff"))
        r["solution_hash"]=hashlib.sha256(a.read_bytes()).hexdigest()
        p=out/f"equal-{j}.json";p.write_text(json.dumps(r))
        del r["values"]
        log("SPLIT_TIME",**r,sha=hashlib.sha256(p.read_bytes()).hexdigest())
if __name__=="__main__":main()
