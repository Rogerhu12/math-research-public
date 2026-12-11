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


def audit(cfg,A,test):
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
    def inverse_rays(qb,E,Gb):
        D,Z,f=row_integrals(qb)
        Q,ZZ,_=row_integrals(E)
        H=np.einsum("jk,kim->ijm",VV,Q).reshape(-1,N)
        # Choose a separate radial span on every ray. For Newton keep
        # both bounds so even exceptionally flat polar bins are bracketed.
        I=np.array([np.searchsorted(z,h)-1 for z,h in zip(Z.T,H.T)]).T.clip(0,panels-1)
        def pull(A):return A[:,I,cols]
        a=Z[I,cols];b=Z[I+1,cols]
        length=edge[I+1]-edge[I]
        w=(H-a)*2/(b-a)-1
        lower=-np.ones_like(w);upper=-lower
        P=pull(D);W=pull(f)
        def ev(u):return legval(w,u,tensor=False)
        for h in range(14):
            diff=ev(P)-H
            lower=np.where(diff<0,w,lower);upper=np.where(diff>0,w,upper)
            d=diff*2/(length*ev(W))
            proposal=w-d
            w=np.where((proposal>=lower)&(proposal<=upper),proposal,(upper+lower)*.5)
            if abs(d).max()<1.e-10:break
        r=edge[I]+.5*(w+1)*length
        der=ev(W)
        rv=(1.-y[:,None])*E/der
        rp=(tangent(H)-ev(pull(tangent(D))))/der
        g=[ev(pull(coeff(F))) for F in Gb]
        return np.stack([r,rv,rp,*g]),float(abs(ev(P)-H).max()),float(abs(Z[-1]-ZZ[-1]).max())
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
    J=grid_at(clock(b0,d0),x)
    peak=[-1.];end=0.;info=[];check=[]
    for t in times:
        _,W=A.raw(np.array([0.]),t)[0]
        k=1./np.linalg.norm(W,axis=0).mean()
        U,V=A.raw(y,t)[0]
        T=np.cross(V,U,axis=0)
        horizontal=(T[:2]**2).sum(axis=0);zz=T[2]**2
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
        if E.min()<=0:
            log("NEGATIVE",t=float(t),E=float(E.min()),transfer=float(abs(diff).max()))
            raise ValueError("negative carried area")
        A0=clock(E,dE)
        offset=grid_at(A0,np.full((len(y),1),g))
        z,H=inverse(A0,x+J[0]+g+offset[0])
        dtheta=J[1]/H[1]
        dv=(J[2]+offset[2]-H[2])/H[1]
        Y,res,marg=inverse_rays(qr,E,Gb)
        r,rv,rp,a,b,c=grid_at(Y,z)
        d=rv+rp*dv
        B=C/L*(1.-r)*dv
        S=(L/C)*rp*dtheta/u
        R=(1.-r)*dtheta/u
        P=np.stack([a*d*d+2*b*B*d+c*B*B,a*d*S+b*(d*R+B*S)+c*B*R,a*S*S+2*b*S*R+c*R*R])
        lo,hi=price_field(np.moveaxis(G,0,-1),np.moveaxis(P,0,-1))
        e=np.maximum(1.-lo,hi-1.)
        ratio=P[2]/G[2]
        off=(P[1]-ratio*G[1])/np.sqrt(G[0]*G[2]-G[1]**2)
        det=float(abs(np.sqrt(lo*hi)-1.).max())
        j,h=np.unravel_index(e.argmax(),e.shape)
        if e[j,h]>peak[0]:peak=[float(e[j,h]),float(t),float(y[j]),float(phi[h]),float(lo[j,h]),float(hi[j,h])]
        if t==0. or t==1.:end=max(end,float(e.max()))
        cut=y<.025
        info.append([float(t),float(k),float(lam),float(E.min()),float(abs(diff).max()),float(e.max())])
        check.append([res,marg,det,float(abs(off).max()),float(np.maximum(ratio,1./ratio).max()-1),
            float(abs(B).max()),float(abs(S).max()),float(e[cut].max()),float(e[~cut].max())])
    return dict(grid=test,peak=peak,endpoint=end,min_density=float(np.array(info)[:,3].min()),
        max_check=np.amax(check,axis=0).tolist(),values=[info,check])

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    src=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(src.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    raw=np.load(src,allow_pickle=False)
    for j,test in enumerate(cfg["checks"]):
        body=Body(cfg,raw,test["body"])
        r=audit(cfg,body,test)
        p=out/f"equal-{j}.json";p.write_text(json.dumps(r))
        del r["values"]
        log("RAY_FILTER",**r,sha=hashlib.sha256(p.read_bytes()).hexdigest())
if __name__=="__main__":main()
