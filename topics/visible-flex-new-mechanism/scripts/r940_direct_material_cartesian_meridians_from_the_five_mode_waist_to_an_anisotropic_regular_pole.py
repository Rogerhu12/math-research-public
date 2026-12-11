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



_nodes,_weights=np.polynomial.legendre.leggauss(72)
def coeffs(cfg,t,w):
    n=len(cfg["arclength_modes"])
    if len(w)==n:return np.r_[np.array(cfg["arclength_modes"])+w,np.zeros(n)]
    return w if len(w)==2*n else w[2*n:] if t==.5 else w[:2*n]
def primitive(cfg,phi,u):
    # X(theta) = -1/2 integral from theta to theta+pi of X'.
    n=len(u)//2;f=2*np.arange(1,n+1)
    a=phi[:,None]+(np.pi/2)*(_nodes+1)
    r=a.ravel()
    A=r+np.sin(np.outer(r,f))@(u[:n]/f)-np.cos(np.outer(r,f))@(u[n:]/f)
    A=A.reshape(a.shape)
    return C0(cfg)*(np.pi/4)*np.stack([np.sin(A)@_weights,-np.cos(A)@_weights])

def waist_angles(cfg,t,p,w):
    u=coeffs(cfg,t,w);n=len(u)//2;f=2*np.arange(1,n+1)
    b,d=u[:n],u[n:]
    s=np.sin(np.outer(p,f));c=np.cos(np.outer(p,f))
    a=p+s@(b/f)-c@(d/f)
    g=1+c@b+s@d
    if not np.iscomplexobj(w) and np.min(g)<.035:raise ValueError("waist turn")
    gp=-s@(b*f)+c@(d*f);gpp=-c@(b*f*f)-s@(d*f*f)
    C=C0(cfg);rho=C/g;rp=-rho*gp/g;rpp=rho*(2*(gp/g)**2-gpp/g)
    N=np.array([np.cos(a),np.sin(a)]);T=np.array([-np.sin(a),np.cos(a)])
    O=[primitive(cfg,p,u),C*T,-C*C*N/rho]
    jet=[rho*N,rp*N+C*T,(rpp-C*C/rho)*N+C*rp/rho*T]
    return np.stack([O,jet])

def measured(cfg,w,info=False):
    n=len(cfg["arclength_modes"]);a=np.arange(263)*np.pi/263
    S=np.outer(a,2*np.arange(1,n+1))
    turns=1+np.column_stack([np.cos(S),np.sin(S)])@w.reshape(2,2*n).T
    X=primitive(cfg,np.array([0.,np.pi/2]),w[:2*n])
    P,Q=np.sqrt((X*X).sum(axis=0))
    high=turns*cfg["R"]/C0(cfg)
    if info:return dict(gap=float(P-Q),min_turn=float(turns.min()),turn_focus=float(high.max()),first=w[[0,n,2*n,3*n]].tolist())
    def hinge(z,h):return .5*(z+np.sqrt(z*z+(.05*h)**2))
    return np.r_[cfg["gap_weight"]*hinge(cfg["gap"]-P+Q,.0002),
        cfg["turn_weight"]*hinge(.117-turns.ravel(),.003),
        cfg["turn_weight"]*hinge(high.ravel()-.976,.0018),
        cfg["lean_weight"]*hinge(cfg["lean"]-w[3*n],.003)]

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
        # x=(K,height,Hxy,(Hxx-Hyy)/2,Cartesian fields)
        K=x[0];y=x[2];u=x[3]
        if K<=0. or K>18:raise ValueError("polar range")
        h=np.sqrt(K+y*y+u*u)
        z=self.bases+np.stack([np.stack([a@b for a,b in zip(row,x[4:].reshape(3,-1))]) for row in self.operators])
        z[:,:2]+=self.correction(w,jac)
        z[:,2]+=self.pole[:,0]*x[1]+self.pole[:,1]*h+self.pole[:,2]*u+self.mixed*y
        if jac:self.tail=np.stack([.5*self.pole[:,1]/h,self.pole[:,0],
            self.mixed+(y/h)*self.pole[:,1],self.pole[:,2]+(u/h)*self.pole[:,1]],axis=-1)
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
        self.k=4*len(cfg["arclength_modes"])+1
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
        size=self.project.shape[1]
        gradient=np.zeros(size);Hess=np.zeros((size,size))
        def contract(T,f):
            live=np.flatnonzero(abs(f)>1.e-11)
            if not len(live):return
            U=T[live]@self.project;U.eliminate_zeros()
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
        B=(self.project[:cut].T@B.T).T
        gradient+=B.T@val
        Hess+=B.T@B
        return cost,peak,gradient,Hess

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


def exchange(cfg,z):
    m=len(cfg["knots"])-2;r=cfg["modes"]+1;s=cfg["odd_terms"]
    n=len(cfg["arclength_modes"])
    out=z.copy()
    out[:n]*=(-1.)**np.arange(1,n+1)
    out[n:2*n]*=(-1.)**np.arange(n)
    out[2*n+2]=-z[2*n+2]
    a=out[2*n+3:].reshape(3,-1)
    a[:]=a[[1,0,2]]
    a[:,:m*r].reshape(3,m,r)[:]*=(-1.)**np.arange(r)
    a[:,m*r:].reshape(3,m,s)[:]*=(-1.)**np.arange(s)
    return out

def center_basis(cfg,p):
    h=len(cfg["arclength_modes"])
    m=len(cfg["knots"])-2;r=cfg["modes"]+1;s=cfg["odd_terms"]
    q=m*(r+s)
    # Waist cos coefficients with even index, sin with odd index.
    # Pole principal direction is pi/4. Its eigenvalues are free.
    cols=[[(i,1.)] for i in [*range(1,h,2),*range(h,2*h,2),2*h,2*h+1]]
    for off,count in [(0,r),(m*r,s)]:
        for j in range(m*count):
            a=2*h+3+off+j
            sign=(-1.)**(j%count)
            cols.append([(a,1.),(a+q,sign)])
            if sign>0:cols.append([(a+2*q,1.)])
    C=sp.lil_matrix((2*h+p,len(cols)))
    for i,c in enumerate(cols):
        for row,v in c:C[row,i]=v
    base=np.zeros(C.shape[0]);base[2*h+2]=0.
    return C.tocsr(),base

class Diagonal:
    def __init__(self,cfg,y,phi):
        self.cfg=cfg
        self.M=cfg["half"]
        self.head=EndShapes(cfg,y,phi,[Surface(cfg,y,phi,t) for t in (0.,.5)])
        self.inner=EndShapes(dict(cfg,gap_weight=0.,price=0.),y,phi,
            [Surface(dict(cfg,price=0.),y,phi,t) for t in (0.,.5)])
        self.p=self.head.p
        self.N=self.head.N*self.M
        self.h=2*len(cfg["arclength_modes"])
        self.n=self.h+self.p
        self.C,self.offset=center_basis(cfg,self.p)
        self.shared=1+self.C.shape[1];self.size=self.shared+self.n*self.M
        self.maps=[]
        for j in range(self.M):
            a=self.shared+j*self.n
            self.maps.append(np.r_[0:self.shared,a:a+self.n])
        T=sp.eye(self.shared+self.n,format="csr")
        center=self.C@T[1:self.shared]
        disk=T[self.shared:]
        self.mat=sp.vstack([disk[:self.h],center[:self.h],T[[0]],disk[self.h:],center[self.h:]],format="csr")
        self.center=sp.hstack([sp.csr_matrix((self.n,1)),self.C],format="csr")
        self.N*=len(cfg["samples"])
        self.b=np.r_[np.zeros(self.h),self.offset[:self.h],0.,np.zeros(self.p),self.offset[self.h:]]
    def fields(self,x):
        ctr=self.offset+self.C@x[1:self.shared]
        assert np.max(abs(exchange(self.cfg,ctr)-ctr))<1.e-12
        z=x[self.shared:].reshape(self.M,self.n)
        return np.vstack([z,ctr,np.stack([exchange(self.cfg,q) for q in z[::-1]])])
    def initial(self,data):
        K=float(data["K"])
        rows=data["rows"]
        assert "diagonal" in data
        if "hessian" not in data:
            sig=np.exp(rows[:,self.h+1])
            d=.5*(sig-K/sig)
            beta=rows[:,self.h+2].copy()
            rows[:,self.h+1]=d*np.sin(2*beta)
            rows[:,self.h+2]=d*np.cos(2*beta)
        s=len(rows)//2
        A=rows[s]-self.offset
        norm=np.asarray(self.C.power(2).sum(axis=0)).ravel()
        center=self.C.T@A/norm
        local=[]
        for j in range(self.M):
            i=s*j/self.M;k=int(i)
            local.append(rows[k]+(i-k)*(rows[k+1]-rows[k]))
        return np.r_[K,center,np.concatenate(local)]
    def evaluate(self,x,jac=False):
        if x[0]<.005:raise ValueError('pole')
        cost=0.;peak=0.;a=self.shared;n=self.n
        if jac:
            g=np.zeros_like(x);H=np.zeros((len(x),len(x)))
        coords=x[a:].reshape(self.M,n)
        center=self.center@x[:a]+self.offset
        for j,ind in enumerate(self.maps):
            u=ind[a:]
            following=j+1<self.M
            v=self.maps[j+1][a:] if following else None
            last=coords[j+1] if following else center
            for t in self.cfg["samples"]:
                alpha=1.-t
                w=np.r_[x[:a],alpha*coords[j]+t*last]
                o=self.head if not j and t==0. else self.inner
                o.project=self.mat
                s=o.evaluate(self.mat@w+self.b,jac)
                cost+=s[0];peak=max(peak,s[1])
                if not jac:continue
                z=s[2]
                T=s[3]
                B=T[:a,a:];C=T[a:,a:]
                g[:a]+=z[:a];g[u]+=alpha*z[a:]
                H[:a,:a]+=T[:a,:a]
                H[:a,u]+=alpha*B
                H[np.ix_(u,u)]+=alpha*alpha*C
                if t:
                    if following:
                        g[v]+=t*z[a:]
                        H[:a,v]+=t*B
                        H[np.ix_(u,v)]+=alpha*t*C
                        H[np.ix_(v,v)]+=t*t*C
                    else:
                        L=self.center
                        g[:a]+=t*(L.T@z[a:])
                        M=L.T@B.T;P=L.T@C
                        H[:a,:a]+=t*(M+M.T)+t*t*(L.T@P.T)
                        H[:a,u]+=alpha*t*P
        if not jac:return cost,peak
        H=np.triu(H)+np.triu(H,1).T
        return cost,peak,g,(H,None,np.maximum(np.diag(H),self.N*1.e-11))
    def step(self,state,g,mu):
        H,_,diag=state
        a=self.shared
        S=H.copy();S[np.diag_indices_from(S)]+=mu*diag
        b=g.copy()
        solves=[]
        for j,ind in enumerate(self.maps):
            # With the central field kept until the end, the only
            # remaining neighbors are this center and the next time.
            u=ind[a:]
            v=self.maps[j+1] if j+1<self.M else np.arange(a)
            L=cho_factor(S[np.ix_(u,u)],lower=True,check_finite=False)
            R=S[np.ix_(u,v)]
            mat=cho_solve(L,np.column_stack([R,b[u]]),check_finite=False)
            P=mat[:,:-1];d=mat[:,-1]
            S[np.ix_(v,v)]-=R.T@P;b[v]-=R.T@d
            solves.append((u,v,P,d))
        z=np.zeros_like(b)
        z[:a]=cho_solve(cho_factor(S[:a,:a],lower=True,check_finite=False),-b[:a],check_finite=False)
        for u,v,P,d in solves[::-1]:z[u]=-d-P@z[v]
        eq=np.max(abs(H@z+mu*diag*z+g))/max(1.,np.max(abs(g)))
        if eq>1.e-5:raise np.linalg.LinAlgError("chain residual")
        return z,float(eq)

def arrow_run(o,x,checkpoint):
    cfg=o.cfg;mu=cfg["mu"];start=time.monotonic()
    for j in range(cfg["steps"]):
        c,w,g,state=o.evaluate(x,True)
        if j==0:
            v=np.random.default_rng(84).normal(size=len(x));v/=np.linalg.norm(v)
            test=[]
            for h in [2.e-7,2.e-8,2.e-9]:
                d=(o.evaluate(x+h*v)[0]-o.evaluate(x-h*v)[0])/(2*h)
                test.append(float(abs(d-2*g@v)/max(1.,abs(2*g@v))))
            log("ARROW_START",price=c,peak=w,dimension=len(x),sites=o.N,errors=test)
            if min(test)>5.e-5:raise ValueError("arrow differential")
        ok=False
        for trial in range(10):
            try:d,eq=o.step(state,g,mu)
            except np.linalg.LinAlgError:
                mu*=8.
                continue
            first=-g@d
            quad=first-mu*(state[2]@(d*d))
            for i in range(10):
                step=.5**i
                try:val,peak=o.evaluate(x+step*d)
                except (ValueError,FloatingPointError,np.linalg.LinAlgError):continue
                gain=(c-val)/max(2*first*step-quad*step**2,1.e-30)
                if np.isfinite(gain) and gain>.04:
                    x=x+step*d
                    mu=np.clip(mu*(.38 if step==1 and gain>.72 else .69 if step>=.5 and gain>.39 else 1.32 if step>=.25 else 2.7),1.e-11,1.)
                    checkpoint(x,j+1)
                    log("ARROW_STEP",iteration=j,cost=val,peak=peak,eq=eq,mu=float(mu),gain=float(gain),
                        step=step,seconds=time.monotonic()-start)
                    ok=True
                    break
            if ok:break
            mu*=8
        del state
        if not ok:break
    return x


def cosine_nodes(M):
    return np.linspace(1.,-1.,2*M+1)

def material_series(rows):
    M=len(rows)//2
    def f(r):
        v=float(np.clip((1.-r)*M,0.,2*M))
        j=min(int(v),2*M-1)
        return rows[j]+(v-j)*(rows[j+1]-rows[j])
    return f

def audit_ladder(cfg,K,rows,test,collocation):
    y=np.unique(np.r_[marks(cfg,test["off"]),.000031,.99995])
    phi=np.unique(np.r_[0.,np.pi/2,(np.arange(test["angles"])+test["shift"])*np.pi/test["angles"]])
    if collocation:times=(1-cosine_nodes(len(rows)//2))/2
    else:times=np.linspace(0.,1.,test["clocks"])
    h=2*len(cfg["arclength_modes"])
    f=material_series(rows)
    H=[];geo=[];marks_x=[];turns=[]
    for t in times:
        blocks=[]
        v=f(1-2*t)
        w=v[:h]
        marks_x.append(float(np.linalg.norm(primitive(cfg,np.array([0.]),w))))
        u=np.arange(641)*np.pi/641
        R=np.outer(u,2*np.arange(1,h//2+1))
        turns.append(np.min(1.+np.column_stack([np.cos(R),np.sin(R)])@w))
        for radial in np.array_split(y,3):
            o=Surface(cfg,radial,phi,0.)
            X=o.direct(np.r_[K,v[h:]],w,False)
            blocks.append(gram(X).T)
            unit=np.ones(o.nodes)
            z=o.local(X,unit,unit,np.zeros((3,o.nodes)),True)
            z["time"]=float(t);geo.append(z)
            del X,o
        H.append(np.vstack(blocks))
    H=np.stack(H)
    lo,hi=price_field(H[len(times)//2],H)
    err=np.maximum(hi-1,1-lo)
    ti,jj=np.unravel_index(err.argmax(),err.shape)
    def worst(k):
        return max((z[k]+[z["time"]] for z in geo if k!="radius" or z["time"]==0.),key=lambda row:row[0])
    log("HALF_TEST",collocation=collocation,times=len(times),peak=float(err[ti,jj]),
        pos=[float(times[ti]),float(y[jj//len(phi)]),float(phi[jj%len(phi)])],
        gap=float(marks_x[0]-marks_x[-1]),near_gap=float(marks_x[0]-marks_x[-2]),
        first=float(np.linalg.norm(rows[0,[0,h//2]])),near_first=float(np.linalg.norm(f(1-2*times[-2])[[0,h//2]])),turn=float(min(turns)),
        focal=worst("focus"),cylinder=worst("cylindrical"),radius=worst("radius"),
        min_z=min(z["min_z"] for z in geo),min_area=min(z["area"] for z in geo))
    log("HALF_PRICE",**time_price(H,times,y,phi,cfg))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    assert cfg["first_motion"]==0
    src=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(src.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(src,allow_pickle=False)
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        phi=np.unique(np.r_[0.,np.pi/2,np.pi/4,(np.arange(cfg["angles"])+cfg["shift"])*np.pi/cfg["angles"],cfg["xs"]])
        y=np.unique(np.r_[marks(cfg,cfg["off"]),cfg["ys"]])
        o=Diagonal(cfg,y,phi)
        x=o.initial(data)
        assert len(x)==o.size
        if j==0:audit_ladder(cfg,x[0],o.fields(x),cfg["checks"][0],True)
        def save(z,path):
            tmp=out/"temp"
            with tmp.open("wb") as h:np.savez_compressed(h,K=z[0],diagonal=True,hessian=True,rows=o.fields(z),stage=j)
            tmp.replace(out/path)
            return hashlib.sha256((out/path).read_bytes()).hexdigest()
        def checkpoint(z,it):
            log("DIAGONAL_STEP",iteration=it,stage=j,sha=save(z,"half-live.npz"))
        x=arrow_run(o,x,checkpoint)
        path=f"half-{j}.npz"
        rows=o.fields(x)
        z=o.mat@x[o.maps[0]]+o.b
        w=z[:2*o.h]
        log("HALF_PHYSICAL",K=float(x[0]),M=o.M,waist=measured(cfg,w,True),sha=save(x,path))
        data=np.load(out/path,allow_pickle=False)
        for k in (0,1):
            audit_ladder(cfg,float(data["K"]),data["rows"],cfg["checks"][k],not k)
        del o
if __name__=="__main__":main()
