"""Jointly bend an entire marked disk family using linked metric differences, actual physical curvature and independent four-contact tests."""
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


def fixed_angles(cfg,t,p,w):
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

def extended_turn(cfg,t,phi,w):
    n=len(cfg["arclength_modes"]);base=3*n-2
    active=w[:base]
    b=drift(cfg,t,active)
    b[0]+=t*cfg["first_motion"]
    a=w[base:base+n+1]*(4*t*(1-t))
    b[0]+=a[0];d=a[1:]
    f=2*np.arange(1,n+1)
    U=phi[:,None]*f
    S=np.sin(U);B=np.cos(U)
    g=1+B@b+S@d
    alpha=phi+S@(b/f)-B@(d/f)
    gp=-S@(f*b)+B@(f*d)
    gpp=-B@(f*f*b)-S@(f*f*d)
    rho=C0(cfg)/g
    return alpha,rho,-rho*gp/g,rho*(2*(gp/g)**2-gpp/g)

def primitive(cfg,t,phi,w):
    # Recover the center-corrected point exactly by half-turn
    # antisymmetry even after both physical mirrors disappear.
    if t==0 or t==1:
        b=drift(cfg,t,w[:3*len(cfg["arclength_modes"])-2])
        return oval_points(dict(cfg,arclength_modes=b),t,phi)[:,:2].T
    C=C0(cfg)
    q,z=np.polynomial.legendre.leggauss(78)
    # Two panels of equal length.
    arg=phi[:,None]+np.pi/4*np.r_[q+1,q+3]
    f=extended_turn(cfg,t,arg.ravel(),w)[0].reshape(arg.shape)
    return (C*np.pi/8)*np.stack([np.sin(f)@np.r_[z,z],-np.cos(f)@np.r_[z,z]])

def waist_angles(cfg,t,p,w):
    n=len(cfg["arclength_modes"])
    if len(w)==n:return fixed_angles(cfg,t,p,w)
    C=C0(cfg)
    a,rho,rp,rpp=extended_turn(cfg,t,p,w)
    if not np.iscomplexobj(w) and np.min(C/rho)<.032:raise ValueError("turn")
    N=np.array([np.cos(a),np.sin(a)]);T=np.array([-np.sin(a),np.cos(a)])
    O=[primitive(cfg,t,p,w),C*T,-C*C*N/rho]
    jet=[rho*N,rp*N+C*T,(rpp-C*C/rho)*N+C*rp/rho*T]
    # The negative waist Gaussian curvature is an arbitrary
    # negative trigonometric exponential in MATERIAL longitude.
    c=w[4*n-1:]
    m=cfg["waist_degree"]
    f=2*np.arange(1,m+1)
    U=np.outer(p-t*np.pi/2,f)
    def B(j):
        return c[0]*(j==0)+np.cos(U+j*np.pi/2)@(f**j*c[1:m+1])+np.sin(U+j*np.pi/2)@(f**j*c[m+1:])
    b=B(0);s=B(1);q=B(2)
    if not np.iscomplexobj(w) and np.max(abs(b))>6.:raise ValueError("curvature range")
    fields=np.exp(b)*np.stack([jet[0],jet[1]+s*jet[0],jet[2]+2*s*jet[1]+(q+s*s)*jet[0]])
    return np.stack([O,fields])

def measured(cfg,w,info=False):
    phi=np.linspace(0,np.pi,389)
    def c(t):return dict(cfg,arclength_modes=drift(cfg,t,w[:3*len(cfg["arclength_modes"])-2]))
    clocks=np.linspace(0,1,17)
    turns=np.concatenate([C0(cfg)/extended_turn(cfg,t,phi,w)[1] for t in clocks])
    P=oval_points(c(0.),0.,np.array([0.]))[0,0]
    Q=oval_points(c(1.),1.,np.array([np.pi/2]))[0,1]
    high=turns*cfg["R"]/C0(cfg)
    if info:
        return dict(p=float(P),q=float(Q),gap=float(P-Q),min_turn=float(turns.min()),
            max_focus=float(high.max()),maxima=high.reshape(len(clocks),-1).max(axis=1).tolist(),
            middle=w[3*len(cfg["arclength_modes"])-2:4*len(cfg["arclength_modes"])-1].tolist(),curvature=w[4*len(cfg["arclength_modes"])-1:].tolist())
    def hinge(z,h):return .5*(z+np.sqrt(z*z+(.13*h)**2))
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
        def plus(w,s,f):return .5*s*(w+np.sqrt(w*w+(.19*f)**2))
        rows=[d11,np.sqrt(2)*d12,d22]
        if cfg["spec"]>0:
            for w in [half+gap,gap-half]:rows.append(plus(w-cfg["threshold"],cfg["spec"],.08*cfg["threshold"]))
        for w in [hi,lo]:rows.append(plus(w-cfg["focus"],cfg["bend"],cfg["hinge"]))
        # Every offset is a radial graph in the cylindrical chart. No K/c price.
        for w in [.123-z/q,.041-cylinder]:rows.append(plus(w,cfg["orient"],.006))
        if self.t==0.:rows.append(plus(radius-cfg["outer"],cfg["price"],.00017))
        return np.stack(rows)

def mean_eigenvalues(H0,H1):
    u,v,w=.5*(H0+H1)
    l,m,n=.5*(H0-H1)
    det=u*w-v*v
    x=l/u
    y=(m-v*x)/np.sqrt(det)
    z=(n*u-2*m*v+v*v*x)/det
    h=.5*(x+z);q=np.sqrt((.5*(x-z))**2+y*y+1.e-28)
    return x,y,z,h,q

def metric_rows(H0,H1,cfg):
    x,y,z,h,q=mean_eigenvalues(H0,H1)
    def pos(w):return .5*cfg["spec"]*(w+np.sqrt(w*w+(.075*cfg["threshold"])**2))
    return np.stack([x,np.sqrt(2.)*y,z,pos(h+q-cfg["threshold"]),pos(q-h-cfg["threshold"])])

def gram(X):
    _,V,W=X[:3]
    dot=lambda a,b:(a*b).sum(axis=0)
    return np.stack([dot(V,V),dot(V,W),dot(W,W)])

class EndShapes:
    def __init__(self,cfg,y,phi,terms):
        self.cfg=cfg
        self.terms=terms
        self.k=4*len(cfg["arclength_modes"])+1+2*cfg["waist_degree"]
        self.p=self.terms[0].p
        self.size=self.k+2*self.p
        self.N=self.terms[0].nodes
        I=sp.eye(self.size,format="csr")
        self.map=[I[np.r_[0:self.k,self.k+i*self.p:self.k+(i+1)*self.p]] for i in range(2)]
    def evaluate(self,x,jac=False,info=False):
        cfg=self.cfg;cut=self.k-1
        w=x[:cut]
        X=[o.direct((T@x)[cut:],w,jac) for T,o in zip(self.map,self.terms)]
        H=[gram(z) for z in X]
        M=metric_rows(*H,cfg)
        v0,v1,v2,h,q=mean_eigenvalues(*H)
        vals=np.abs(h)+q;peak=float(np.max(vals))
        unit=np.ones(self.N);zero=np.zeros((3,self.N))
        if info:
            loc=int(np.argmax(vals));o=self.terms[0];i,j=divmod(loc,len(o.phi))
            rows=[g.local(z,unit,unit,zero,True) for g,z in zip(self.terms,X)]
            prop=lambda k:max((r[k]+[r["time"]] for r in rows),key=lambda a:a[0])
            # Keep only true physical checks. The auxiliary unit Gram
            # in local has no effect on these tests.
            return dict(peak=peak,site=[float(o.v[i]),float(o.phi[j]),float(h[loc]),float(q[loc])],
                rms=float(np.sqrt(np.mean(vals**2))),positive=float(np.max(h+q)),negative=float(np.max(q-h)),
                focal=prop("focus"),cylinder=prop("cylindrical"),radius=rows[0]["radius"],
                minimum_z=min(r["min_z"] for r in rows),area=min(r["area"] for r in rows))
        extra=[g.local(z,unit,unit,zero)[5:] for g,z in zip(self.terms,X)]
        val=measured(cfg,w)
        cost=float(np.sum(M**2)+sum(np.sum(e**2) for e in extra)+val@val)
        if not jac:return cost,peak
        gradient=np.zeros_like(x);Hess=np.zeros((len(x),len(x)))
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
        damp=1.e-22
        grads=[]
        for i in range(2):
            C=[v.astype(complex) for v in H]
            deriv=[]
            for j in range(3):
                C[i][j]+=1j*damp
                deriv.append(metric_rows(*C,cfg).imag/damp)
                C[i][j]=H[i][j]
            grads.append(np.stack(deriv))
        for row,f in enumerate(M):
            cols=[]
            for i in range(2):
                z=X[i]
                a,b,c=grads[i][:,row]
                D=np.zeros_like(z)
                D[1]=2*a*z[1]+b*z[2]
                D[2]=b*z[1]+2*c*z[2]
                cols.append(self.terms[i].columns(D)@self.map[i])
            contract(cols[0]+cols[1],f)
        for i,o in enumerate(self.terms):
            trial=X[i].astype(complex)
            ds=np.empty((len(extra[i]),*trial.shape))
            for j in range(6):
                for col in range(3):
                    trial[j,col]+=1j*damp
                    ds[:,j,col]=o.local(trial,unit,unit,zero)[5:].imag/damp
                    trial[j,col]=X[i][j,col]
            for D,f in zip(ds,extra[i]):contract(o.columns(D)@self.map[i],f)
        B=jacobian(lambda v:measured(cfg,v),w)
        gradient[:cut]+=B.T@val
        Hess[:cut,:cut]+=B.T@B
        return cost,peak,gradient,Hess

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
                    linear=-g@d
                    predicted=step*(2*linear+step*(pred-2*linear))
                    rel=(c-cost)/max(predicted,1.e-20)
                    mu=np.clip(mu*(.54 if step==1. and rel>.7 else .88 if step>=.5 and rel>.46 else 1.54 if step>=.25 else 2.7),1.e-9,1.e8)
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

def pairbound(A,B):
    u,v,w=np.moveaxis(A+B,-1,0)
    l,m,n=np.moveaxis(A-B,-1,0)
    det=u*w-v*v
    x=l/u
    y=(m-v*x)/np.sqrt(det)
    z=(n*u-2*m*v+v*v*x)/det
    return np.abs(.5*(x+z))+np.hypot(.5*(x-z),y)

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

def cuts(H,times,tol):
    from scipy.optimize import linprog
    from scipy.linalg import eigh
    # Dimension three. At each new active direction impose its
    # exact interval over all clocks, including the two extremizers.
    rows=[];side=[];tags=[]
    def add(u):
        v=np.array([u[0]**2,2*u[0]*u[1],u[1]**2])
        h=H@v;lo=int(h.argmin());hi=int(h.argmax())
        rows.extend([np.r_[-v/h[hi],-1.],np.r_[v/h[lo],-1.]])
        side.extend([-1.,1.])
        tags.extend([[float(times[hi]),1,*u.tolist()],[float(times[lo]),-1,*u.tolist()]])
    for a in np.arange(8)*np.pi/8:add(np.array([np.cos(a),np.sin(a)]))
    for j in range(48):
        opt=linprog([0.,0.,0.,1.],A_ub=rows,b_ub=side,bounds=[(None,None)]*4,method="highs-ds",
            options=dict(primal_feasibility_tolerance=1.e-10,dual_feasibility_tolerance=1.e-10))
        if not opt.success:raise ValueError(opt.message)
        v=opt.x[:3];e=opt.x[3]
        small,large=price_field(H,v)
        hi=large.max()-1;lo=1-small.min()
        upper=max(hi,lo)
        if upper<e+tol:
            active=[]
            for q,r in zip(tags,-opt.ineqlin.marginals):
                if r>1.e-7:active.append(q+[float(r)])
            return dict(lower=float(e),upper=float(upper),Z=v.tolist(),active=active,
                rounds=j+1)
        for i,z in [(int(np.argmin(small)),0),(int(np.argmax(large)),1)]:
            def matrix(a):return np.array([[a[0],a[1]],[a[1],a[2]]])
            f=eigh(matrix(v),matrix(H[i]))[1][:,z]
            add(f/np.linalg.norm(f))
    raise ValueError("unfinished directional price")

def time_price(H,times,y,phi,cfg):
    n=len(times)
    pair=np.zeros(H.shape[1])
    clocks=np.zeros((H.shape[1],2),int)
    for i in range(1,n):
        for j in range(i):
            z=pairbound(H[i],H[j])
            high=z>pair
            pair[high]=z[high];clocks[high]=[j,i]
    def addr(i):return [float(y[i//len(phi)]),float(phi[i%len(phi)])]
    def spread(V):
        a,b=price_field(H,V)
        p=a.min(axis=0);q=b.max(axis=0)
        return (q-p)/(p+q)
    # A valid pointwise upper using the optimal scale on each of
    # several positive definite candidate rays. The arithmetic mean
    # of the worst pair is especially effective.
    envelope=spread(H.mean(axis=0))
    ix=np.arange(len(pair))
    envelope=np.minimum(envelope,spread(H[clocks[:,0],ix]+H[clocks[:,1],ix]))
    if np.any(pair>envelope+1.e-10):raise ValueError("window")
    sort=np.argsort(-envelope)
    worst=int(pair.argmax())
    def solve(i):
        return dict(site=addr(i),pair=float(pair[i]),pair_clocks=times[clocks[i]].tolist(),
            **cuts(H[:,i],times,cfg["tolerance"]))
    maximum=solve(worst);sup=maximum["upper"];count=1
    for i in sort:
        if envelope[i]<maximum["lower"]+cfg["tolerance"]:break
        if i==worst:continue
        r=solve(i);count+=1
        if r["lower"]>maximum["lower"]:maximum=r
        sup=max(sup,r["upper"])
    return dict(pair=float(pair.max()),pair_site=addr(worst),
        pair_time=times[clocks[worst]].tolist(),arithmetic=float(envelope.max()),
        full=maximum,upper=float(max(sup,maximum["lower"]+cfg["tolerance"])),priced=count,
        size=int(len(pair)),end=float(pairbound(H[0],H[-1]).max()))

def prepare(cfg,o,data):
    if "end_pair" in data:
        x=data["X"];n=len(cfg["arclength_modes"])
        # Keep both physical end maps exactly. Use the mean of their
        # Eulerian coefficients solely for the initial interior shape.
        old=2*n
        coeff=x[old:].reshape(2,o.p)
        B=np.asarray(cfg["time_controls"])[:,None]
        U=coeff[0]*(1-B)+coeff[1]*B
        return np.r_[x[:old-1],np.zeros(n-1),x[old-1],U.ravel()]

    # Reuse the actual motion, without any of the old static coefficients.
    x=data["X"];q=o.links[0].terms[0].q
    offset=q.k+3*q.metric_cols
    w=x[q.k1:q.k]
    old=data["time_controls"]
    T=x[offset:].reshape(len(old),o.p).copy()
    T[:,1]+=.5*np.log(cfg["pole_curvature"])
    S=CubicSpline(old,T,axis=0)
    B=S(cfg["time_controls"])
    test=np.arange(61)/60
    if np.max(abs(CubicSpline(cfg["time_controls"],B,axis=0)(test)-S(test)))>1.e-9:
        raise ValueError("time inclusion")
    return np.r_[w,cfg["pole_curvature"],B.ravel()]

class Star:
    def __init__(self,cfg,y,phi):
        self.cfg=cfg
        self.links=[];self.maps=[]
        base=cfg["center"]
        cache={}
        tc=cfg["time_controls"]
        P=CubicSpline(tc,np.eye(len(tc)),axis=0)
        self.N=0
        for a,b in [[base,t] for t in cfg["times"] if t!=base]+cfg["links"]:
            for t in [a,b]:
                if t not in cache:cache[t]=Surface(cfg,y,phi+t*np.pi/2,t)
            obj=EndShapes(cfg,y,phi,[cache[a],cache[b]])
            self.links.append(obj)
            self.p=obj.p;self.k=obj.k
            self.N+=obj.N
            R=sp.kron(sp.csr_matrix(P([a,b])),sp.eye(self.p),format="csr")
            self.maps.append(sp.block_diag([sp.eye(self.k),R],format="csr"))
        self.size=self.k+len(tc)*self.p
    def evaluate(self,x,jac=False):
        cost=0.;peak=0.
        if jac:g=np.zeros_like(x);H=np.zeros((len(x),len(x)))
        for link,T in zip(self.links,self.maps):
            z=link.evaluate(T@x,jac)
            cost+=z[0];peak=max(peak,z[1])
            if jac:
                g+=T.T@z[2]
                H+=T.T@(T.T@z[3]).T
                del z
        if jac:return cost,peak,g,H
        return cost,peak

def audit_star(cfg,x,grid):
    y=np.unique(np.r_[marks(cfg,grid["off"]),.000031,.99995])
    phi=np.unique(np.r_[0.,np.pi/2,(np.arange(grid["angles"])+grid["shift"])*np.pi/grid["angles"]])
    times=np.linspace(0.,1.,grid["clocks"])
    k=4*len(cfg["arclength_modes"])+1+2*cfg["waist_degree"]
    w=x[:k-1];K=x[k-1]
    U=CubicSpline(cfg["time_controls"],x[k:].reshape(len(cfg["time_controls"]),-1),axis=0)
    H=[];geo=[]
    for t in times:
        blocks=[]
        for v in np.array_split(y,4):
            o=Surface(cfg,v,phi+t*np.pi/2,t)
            X=o.direct(np.r_[K,U(t)],w,False)
            blocks.append(gram(X).T)
            unit=np.ones(o.nodes)
            g=o.local(X,unit,unit,np.zeros((3,o.nodes)),True)
            geo.append(g)
            del X,o
        H.append(np.vstack(blocks))
    H=np.stack(H)
    reference=np.mean(H,axis=0)
    log("LINK_ERRORS",clocks=len(times),left=float(np.max(pairbound(H[0],H[len(H)//2]))),right=float(np.max(pairbound(H[len(H)//2],H[-1]))),ends=float(np.max(pairbound(H[0],H[-1]))))
    lo,hi=price_field(reference,H)
    # Both errors for the direct arithmetic mean, without pointwise
    # rescaling. All fields, not just their spreads, enter this test.
    errors=np.maximum(hi-1,1-lo)
    ti,jj=np.unravel_index(errors.argmax(),errors.shape)
    current=dict(peak=float(errors[ti,jj]),t=float(times[ti]),y=float(y[jj//len(phi)]),x=float(phi[jj%len(phi)]))
    def worst(k):
        return max((z[k]+[z["time"]] for z in geo if k!="radius" or z["time"]==0.),key=lambda row:row[0])
    log("DIRECT_CLOCKS",comparison=current,focal=worst("focus"),cylinder=worst("cylindrical"),
        radius=worst("radius"),min_z=min(z["min_z"] for z in geo),min_area=min(z["area"] for z in geo))
    log("CLOCK_PRICE",**time_price(H,times,y,phi,cfg))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    x=None
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        phi=np.unique(np.r_[0.,np.pi/2,(np.arange(cfg["angles"])+cfg["shift"])*np.pi/cfg["angles"],cfg["xs"]])
        y=np.unique(np.r_[marks(cfg,cfg["off"]),cfg["ys"]])
        o=Star(cfg,y,phi)
        nw=o.k-1
        if x is None:
            p=Path(cfg["sources"][0]["input"])
            assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
            with np.load(p,allow_pickle=False) as data:
                if "extra_turn" in data:x=data["X"]
                elif "star" in data:
                    saved=data["X"];k0=3*len(cfg["arclength_modes"])-2
                    x=np.r_[saved[:k0],np.zeros(nw-k0),saved[k0:]]
                else:x=prepare(cfg,o,data)
            assert len(x)==o.size
            audit_star(cfg,x,cfg["checks"][0])
        def save(z,name):
            temp=out/"saving.tmp"
            with temp.open("wb") as h:np.savez_compressed(h,X=z,extra_turn=True,star=True,stage=j,time_controls=cfg["time_controls"])
            dest=out/(name+".npz");temp.replace(dest)
            return hashlib.sha256(dest.read_bytes()).hexdigest()
        def checkpoint(z,iteration,cost,mu):
            log("STAR_STEP",stage=j,iteration=iteration,cost=cost,mu=mu,sha=save(z,"star-live"))
        o.checkpoint=checkpoint
        cost,peak,gradient,B=o.evaluate(x,True)
        del B
        v=np.random.default_rng(52).normal(size=len(x));v/=np.linalg.norm(v)
        s=2*v@gradient
        diffs=[]
        for h in [3.e-7,3.e-8,3.e-9]:
            approx=(o.evaluate(x+h*v)[0]-o.evaluate(x-h*v)[0])/(2*h)
            diffs.append(float(abs(approx-s)/max(abs(s),1.)))
        log("STAR_SLOPE",errors=diffs,variables=len(x),sites=o.N,cost=cost,peak=peak)
        if min(diffs)>5.e-5:raise ValueError("joint physical response")
        x=solve(o,x)
        del o
        log("STAR_ACTUAL",stage=j,K=float(x[nw]),waist=measured(cfg,x[:nw],True),sha=save(x,f"star-{j}"))
        for v in cfg["checks"][:j+1]:audit_star(cfg,x,v)
if __name__=="__main__":main()
