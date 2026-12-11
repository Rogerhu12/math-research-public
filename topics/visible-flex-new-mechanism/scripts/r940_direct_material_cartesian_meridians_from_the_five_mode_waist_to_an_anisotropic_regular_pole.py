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
    start=np.array(cfg["arclength_modes"])+w[:n]
    if len(w)==n:return start
    # Physical and material longitudes now agree. The opposite
    # endpoint has been rotated back in space. Its signed body
    # coefficients carry the exact quarter-period Fourier factors.
    end=(start+np.r_[cfg["first_motion"],w[n:2*n-1]])*((-1.)**np.arange(1,n+1))
    mid=w[2*n-1:]
    out=(1-t)*start+t*end+(4*t*(1-t))*mid
    out[0]-=t*cfg["first_motion"]
    return out

def measured(cfg,w,info=False):
    phi=np.linspace(0,np.pi/2,201)
    def c(t):return dict(cfg,arclength_modes=drift(cfg,t,w))
    clocks=np.linspace(0,1,17)
    turns=np.concatenate([C0(cfg)/waist(c(t),t,phi)[1] for t in clocks])
    P=oval_points(c(0.),0.,np.array([0.]))[0,0]
    Q=oval_points(c(1.),1.,np.array([0.]))[0,0]
    high=turns*cfg["R"]/C0(cfg)
    if info:
        return dict(p=float(P),q=float(Q),gap=float(P-Q),min_turn=float(turns.min()),
            max_focus=float(high.max()),maxima=high.reshape(len(clocks),-1).max(axis=1).tolist(),
            amplitudes=[drift(cfg,t,w).tolist() for t in (0.,.5,1.)])
    def hinge(z,h):return .5*(z+np.sqrt(z*z+(.05*h)**2))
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
        self.k=3*len(cfg["arclength_modes"])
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

def symmetry(cfg):
    # Keep the two vertical reflections in a fixed material frame.
    # Return is minus one spatial quarter-turn after a positive
    # material quarter-turn. On the mirror-adapted modes it is an
    # involution: exchange horizontal blocks and multiply by (-1)^j.
    m=len(cfg["knots"])-2;nf=cfg["modes"]+1;ng=cfg["odd_terms"]
    r=m*(nf+ng);p=3+3*r
    active=(np.arange(m)[:,None]*nf+np.arange(nf)[None,:]).ravel()
    sign=np.tile((-1.)**np.arange(nf),m)
    one=np.r_[0,1,*[3+i*r+active for i in range(3)]]
    r0=sp.eye(p,format="csr")[:,one]
    # At the center equality of the two pole curvatures forces
    # log lambda=log K / 2. Those entries are handled separately.
    H=np.flatnonzero(sign>0)
    size=1+len(active)+len(H)
    center=sp.lil_matrix((p,size));center[0,0]=1.
    for i,a in enumerate(active):
        center[3+a,i+1]=1.
        center[3+r+a,i+1]=sign[i]
    for j,i in enumerate(H):
        center[3+2*r+active[i],1+len(active)+j]=1.
    return p,r0.tocsr(),center.tocsr()

class Quarter:
    def __init__(self,cfg,y,phi):
        self.cfg=cfg
        self.mu=cfg["mu"]
        self.p,E,C=symmetry(cfg)
        self.k=3*len(cfg["arclength_modes"])
        self.Q=EndShapes(cfg,y,phi,[Surface(cfg,y,phi,t) for t in [0.,.5]])
        self.N=self.Q.N
        self.n=len(cfg["arclength_modes"])
        idx=np.r_[0:self.n,2*self.n:3*self.n-1:2]
        P=sp.eye(self.k,format="csr")[:,idx]
        self.map=sp.block_diag([P,E,C],format="csr")
        self.size=self.map.shape[1]+1
        self.ids=idx
        self.E=E;self.C=C
        # All geometry variables except the common determinant enter
        # via a sparse linear lift. Parameter zero is log K.
        self.der=np.zeros(self.k+2*self.p)
        self.der[self.k+self.p+1]=.5
    def initial(self,raw):
        N=self.n;K=raw[self.k-1]
        assert K>0
        # The endpoint axis reflections need not be exact on input.
        # Least squares orthogonal projection initializes the new space.
        z=np.r_[raw[:self.k],raw[self.k:self.k+self.p],raw[self.k+self.p:self.k+2*self.p]]
        c=np.asarray(self.map.power(2).sum(axis=0)).ravel()
        return np.r_[np.log(K),self.map.T@z/c]
    def physical(self,x):
        if abs(x[0])>6:raise ValueError("determinant")
        z=self.map@x[1:]
        z[self.k-1]=np.exp(x[0]);z[self.k+self.p+1]=.5*x[0]
        return z
    def movie(self,x):
        z=self.physical(x)
        w=z[self.k:self.k+self.p]
        m=len(self.cfg["knots"])-2;nf=self.cfg["modes"]+1
        J=w[3:].reshape(3,-1)[[1,0,2]].copy()
        J[:,:m*nf].reshape(3,m,nf)[:]*=(-1.)**np.arange(nf)
        return np.r_[z,w[0],x[0]-w[1],0.,J.ravel()]
    def evaluate(self,x,jac=False):
        z=self.physical(x)
        if not jac:return self.Q.evaluate(z,False)
        b=self.der.copy();b[self.k-1]=z[self.k-1]
        self.Q.project=sp.hstack([sp.csr_matrix(b[:,None]),self.map],format="csr")
        return self.Q.evaluate(z,True)

def cosine_nodes(M):
    return np.linspace(1.,-1.,2*M+1)

def material_series(rows):
    M=len(rows)//2
    def f(r):
        v=float(np.clip((1.-r)*M,0.,2*M))
        j=min(int(v),2*M-1)
        return rows[j]+(v-j)*(rows[j+1]-rows[j])
    return f

def refine(cfg,prev,K):
    # Subdivide the largest true midpoint defect with equal sublengths.
    # At entry the old nine actual disks are retained. Reparameterize
    # the intervals only after all insertions for this stage.
    n=len(cfg["arclength_modes"]);m=len(prev)//2
    phi=np.arange(32)*np.pi/64
    v=marks(cfg,[.14,.52,.91])
    o=Surface(cfg,v,phi,0.)
    ref=prev[m]
    def induced(row):
        w=row[:n]-np.array(cfg["arclength_modes"])
        return gram(o.direct(np.r_[K,row[n:]],w,False)).T
    G=induced(ref)
    def price(row):
        a,b=price_field(G,induced(row))
        return float(max((1-a).max(),(b-1).max()))
    rows=list(prev)
    while m<cfg["half"]:
        mid=[.5*(u+v) for u,v in zip(rows,rows[1:])]
        scores=[price(y) for y in mid[:m]]
        j=int(np.argmax(scores))
        log("MIDDLE_SELECT",M=m,scores=scores,chosen=j)
        rows.insert(2*m-j,mid[-j-1]);rows.insert(j+1,mid[j]);m+=1
    assert m==cfg["half"]
    log("ACTUAL_ANGLES",M=m,first=[float(v[0]) for v in rows[:m+1]])
    return np.stack(rows)

class Ladder:
    def __init__(self,cfg,y,phi):
        self.cfg=cfg
        self.M=cfg["half"]
        self.clocks=cosine_nodes(self.M)[:self.M]
        self.head=Quarter(cfg,y,phi)
        self.inner=Quarter(dict(cfg,price=0.,gap_weight=0.),y,phi)
        self.N=self.head.N*self.M
        self.shared=1+self.head.n//2+self.head.C.shape[1]
        self.n=self.head.n+self.head.E.shape[1]
        self.size=self.shared+self.n*self.M
        self.maps=[]
        for j in range(self.M):
            a=self.shared+j*self.n
            self.maps.append(np.r_[0:self.shared,a:a+self.n])
        h=self.head.n
        c=h//2
        T=sp.eye(self.shared+self.n,format="csr")
        self.collect=sp.vstack([T[[0]],T[self.shared:self.shared+h],
            T[1:1+c]-T[self.shared+1:self.shared+h:2],
            T[self.shared+h:],T[1+c:self.shared]],format="csr")
        assert self.collect.shape==(self.head.size,)*2
        # The last local disk is the shared central field. Lift it
        # into the endpoint convention, including the log eigenvalue.
        A=sp.lil_matrix((self.n,self.shared))
        for j in range(c):A[2*j+1,1+j]=1.
        A[h:,1+c:]=self.head.E.T@self.head.C
        A[h+1,0]=.5
        base=np.array(cfg["arclength_modes"])
        self.offset=np.zeros(self.n)
        self.offset[:h:2]=-base[::2]
        self.center=A.tocsr()
        self.N*=len(cfg["samples"])

    def initial(self,data):
        q=self.head;h=q.n
        if "ladder" in data:
            K=float(data["K"])
            self.inserted=refine(self.cfg,data["rows"],K)
            f=material_series(self.inserted)
        else:
            x=data["X"]
            K=x[q.k-1]
            Y=x[q.k:].reshape(3,q.p)
            w=np.array(self.cfg["arclength_modes"])+x[:h]
            W=np.stack([w,w.copy(),w*(-1.)**np.arange(1,h+1)])
            W[1,::2]=0.
            W[1,1::2]+=x[2*h:3*h-1:2]
            f=material_series(localized(self.cfg,np.column_stack([W,Y]),K))
        ctr=f(0.)
        base=np.array(self.cfg["arclength_modes"])
        norm=np.asarray(q.C.power(2).sum(axis=0)).ravel()
        prefix=np.r_[np.log(K),(ctr[:h]-base)[1::2],(q.C.T@ctr[h:])/norm]
        local=[]
        for r in self.clocks:
            row=f(r)
            local.append(np.r_[row[:h]-base,q.E.T@row[h:]])
        self.slices=[]
        for j in range(self.M):
            # An arclength-angle hyperplane at each internal node.
            u=(self.inserted[j+1,:h]-self.inserted[j-1,:h])/np.arange(1,h+1)**2
            u/=max(np.linalg.norm(u),1.e-8)
            self.slices.append((u,float(u@local[j][:h])))
        return np.r_[prefix,np.concatenate(local)]

    def fields(self,x):
        q=self.head;h=q.n
        F=[];back=[]
        for j,ind in enumerate(self.maps):
            p=self.collect@x[ind]
            z=q.movie(p);U=z[q.k:].reshape(3,q.p)
            w=np.array(self.cfg["arclength_modes"])+z[:h]
            F.append(np.r_[w,U[0]])
            back.append(np.r_[w*(-1.)**np.arange(1,h+1),U[2]])
            if not j:
                w[::2]=0.
                w[1::2]+=z[2*h:3*h-1:2]
                center=np.r_[w,U[1]]
        return np.stack(F+[center]+back[::-1])

    def evaluate(self,x,jac=False):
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
            nu,anchor=self.slices[j]
            weight=self.cfg["slice_weight"] if j else 0.
            coh=weight*(nu@coords[j,:self.head.n]-anchor)
            cost+=coh*coh
            if jac:
                indx=u[:self.head.n]
                g[indx]+=coh*weight*nu
                H[np.ix_(indx,indx)]+=weight**2*np.outer(nu,nu)
            for t in self.cfg["samples"]:
                alpha=1.-t
                w=np.r_[x[:a],alpha*coords[j]+t*last]
                o=self.head if not j and t==0. else self.inner
                s=o.evaluate(self.collect@w,jac)
                cost+=s[0];peak=max(peak,s[1])
                if not jac:continue
                z=self.collect.T@s[2]
                T=self.collect.T@(self.collect.T@s[3]).T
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


def audit_ladder(cfg,K,rows,test,collocation):
    y=np.unique(np.r_[marks(cfg,test["off"]),.000031,.99995])
    phi=np.unique(np.r_[0.,np.pi/2,(np.arange(test["angles"])+test["shift"])*np.pi/2/test["angles"]])
    if collocation:times=np.linspace(0.,1.,len(rows))
    else:times=np.linspace(0.,1.,test["clocks"])
    h=len(cfg["arclength_modes"])
    f=material_series(rows)
    H=[];geo=[];marks_x=[];turns=[]
    for t in times:
        a=t*(len(rows)-1)
        j=min(int(a),len(rows)-2);s=a-j
        v0,v1=rows[j:j+2]
        blocks=[]
        v=f(1-2*t)
        w=v[:h]-np.array(cfg["arclength_modes"])
        c=dict(cfg,arclength_modes=v[:h])
        marks_x.append((1.-s)*oval_points(dict(cfg,arclength_modes=v0[:h]),0.,np.array([0.]))[0,0]+s*oval_points(dict(cfg,arclength_modes=v1[:h]),0.,np.array([0.]))[0,0])
        turns.append(np.min(C0(c)/waist(c,0.,np.arange(321)*np.pi/640)[1]))
        for radial in np.array_split(y,3):
            o=Surface(cfg,radial,phi,0.)
            def pose(q):return o.direct(np.r_[K,q[h:]],q[:h]-np.array(cfg["arclength_modes"]),False)
            X=(1-s)*pose(v0)+s*pose(v1)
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
        first=float(rows[0,0]),near_first=float(f(1-2*times[-2])[0]),turn=float(min(turns)),
        focal=worst("focus"),cylinder=worst("cylindrical"),radius=worst("radius"),
        min_z=min(z["min_z"] for z in geo),min_area=min(z["area"] for z in geo))
    log("HALF_PRICE",**time_price(H,times,y,phi,cfg))
def dot(u,v):
    return np.sum(u*v,axis=0)
def outer(u,v):
    return np.cross(u,v,axis=0)

def pencil(Y,Z):
    # Eigenvalues of Z relative to Y and their differential with
    # respect to Z. Return gradients with the cross term doubled.
    a,b,c=Y;l,m,n=Z
    D=a*c-b*b
    u=1./np.sqrt(a);v=-b/np.sqrt(a*D);w=np.sqrt(a/D)
    x=l*u*u;y=u*(l*v+m*w);z=l*v*v+2*m*v*w+n*w*w
    h=.5*(x+z);p=.5*(x-z)
    r=np.sqrt(p*p+y*y+1.e-28)
    def pull(f,g):
        i=.5*(f+g);j=.5*(f-g)/r
        d=i+j*p;e=j*y;k=i-j*p
        return d*u*u+2*e*u*v+k*v*v,2*(e*u*w+k*v*w),k*w*w
    return h+r,h-r,pull

class LiveJets:
    # The endpoint tangent angle and its first two derivatives are affine
    # in the unknowns. Differentiate the arclength primitive as well.
    def __init__(self,cfg,phi):
        self.phi=phi
        self.C=C=C0(cfg)
        h=len(cfg["arclength_modes"])
        f=2*np.arange(1,h+1)
        m=np.outer(phi,f)
        self.modes=(np.sin(m)/f,np.cos(m),-np.sin(m)*f,-np.cos(m)*f**2)
        q,w=np.polynomial.legendre.leggauss(66)
        self.weights=C*np.outer(phi,w)/2
        self.nodes=np.outer(phi,1.+q)/2
        self.table=np.sin(self.nodes[:,:,None]*f)/f
        self.turn=np.cos(np.outer(np.arange(273)*np.pi/544,f))
    def __call__(self,x):
        c=self.C
        a,g,b,d=[x@r.T for r in self.modes]
        a=a+self.phi;g=1+g
        rho=c/g;u=-b/g;v=2*u**2-d/g
        r=rho*u;s=rho*v
        h=self.modes[0]
        rho1=-(rho/g)[:,:,None]*self.modes[1]
        u1=-(self.modes[2]+u[:,:,None]*self.modes[1])/g[:,:,None]
        v1=4*u[:,:,None]*u1-(self.modes[3]-(d/g)[:,:,None]*self.modes[1])/g[:,:,None]
        r1=rho1*u[:,:,None]+rho[:,:,None]*u1
        s1=rho1*v[:,:,None]+rho[:,:,None]*v1
        N=np.stack([np.cos(a),np.sin(a)],axis=1)
        T=np.stack([-np.sin(a),np.cos(a)],axis=1)
        N1=T[:,:,:,None]*h;T1=-N[:,:,:,None]*h
        def times(q,A):return q[:,None]*A
        def jet(q,q1,A,A1):return q1[:,None]*A[:,:,:,None]+q[:,None,:,None]*A1
        ang=self.nodes+(x@self.table.reshape(-1,x.shape[1]).T).reshape(len(x),*self.nodes.shape)
        primitive=np.stack([-np.sin(ang),np.cos(ang)],axis=1)*self.weights
        P=np.sum(primitive,axis=-1)
        dP=np.einsum("mapj,pjk->mapk",np.stack([-primitive[:,1],primitive[:,0]],axis=1),self.table)
        P[:,0]-=P[:,0,-1,None].copy()
        dP[:,0]-=dP[:,0,-1,None].copy()
        O=[P,c*T,-c*times(g,N)]
        L=[times(rho,N),times(r,N)+c*T,times(s-c*g,N)+c*times(u,T)]
        G=np.broadcast_to(self.modes[1],g.shape+(x.shape[1],))
        G1=jet(g,G,N,N1)
        U=[dP,c*T1,-c*G1]
        V=[jet(rho,rho1,N,N1),jet(r,r1,N,N1)+c*T1,jet(s,s1,N,N1)-c*G1+c*jet(u,u1,T,T1)]
        return np.array([O,L]),np.array([U,V])

class CenterStudy:
    # Derivatives in the two eigenspaces of the exact material quarter shift
    # combined with the inverse spatial quarter turn.  Work in the signed
    # arclength coefficients, height, log polar eigenvalue, and true XYZ fields.
    def __init__(self,cfg,raw,stage):
        self.cfg=cfg
        rows=raw["rows"]
        self.K=K=float(raw["K"])
        self.poses=m=len(rows)//2
        h=self.h=len(cfg["arclength_modes"])
        self.p=p=len(cfg["knots"])-2
        self.q=q=cfg["modes"]+1
        self.u=u=p*q
        self.H=H=h+2
        self.size=N=3*u+H
        def pack(z):
            T=z[h+3:].reshape(3,-1)
            assert z[h+2]==0 and np.max(abs(T[:,u:]))==0
            return np.r_[z[:H],T[:,:u].ravel()]
        self.center=c=pack(rows[m])
        c[h+1]=.5*np.log(K)
        def parity(sign):
            E=[]
            def unit(i,j=None,a=0.):
                z=np.zeros(N);z[i]=1.
                if j is not None:z[j]=a
                E.append(z)
            for i in range(h):
                if (-1)**(i+1)==sign:unit(i)
            unit(h+int(sign<0))
            for i in range(u):
                t=(-1)**(i%q)
                unit(H+i,H+u+i,sign*t)
                if t==sign:unit(H+2*u+i)
            return sp.csc_matrix(np.stack(E,axis=1))
        self.even=parity(1);self.odd=parity(-1)
        def component(x,E):
            return (E.T@x)/np.asarray(E.power(2).sum(axis=0)).ravel()
        assert np.max(abs(component(c-np.eye(1,N,h+1)[0]*c[h+1],self.odd)))<2.e-14
        self.amp=pack(rows[0])[0]
        assert self.amp>0
        self.near=m*component((pack(rows[m-1])-pack(rows[m+1]))/2,self.odd)
        self.near2=m*m*component((pack(rows[m-1])+pack(rows[m+1]))/2-c,self.even)
        self.end=component(pack(rows[0]),self.odd)
        self.v=v=np.unique(np.r_[marks(cfg,stage["off"]),stage["extra"]])
        self.phi=phi=np.unique(np.r_[0.,np.pi/2,(np.arange(stage["angles"])+stage["shift"])*np.pi/(2*stage["angles"]),stage["angles0"]])
        self.live=LiveJets(cfg,phi)
        self.o=o=Surface(cfg,v,phi,0.)
        V=self.geom(c,True)[1:3]
        self.X=V
        n=o.nodes
        J=[];D=[]
        for t in range(1,3):
            row=[]
            for i in range(3):
                Z=np.zeros((n,H))
                if i<2:Z[:,:h]=o.angle_der[t,i]
                else:Z[:,h:]=o.tail[t,:,1:3]
                fields=[sp.csr_matrix((n,j*u)) for j in (i,2-i)]
                row.append(sp.hstack([sp.csr_matrix(Z),fields[0],o.operators[t][i][:,:u],fields[1]],format='csr'))
            D.append(row)
        self.D=D
        def contract(z,row):return sum(Q.multiply(b[:,None]) for b,Q in zip(z,row))
        U,W=V
        J=sp.vstack([contract(U,D[0]),contract(W,D[1]),
                    (contract(W,D[0])+contract(U,D[1]))*np.sqrt(.5)],format='csr')
        self.minus=(J@self.odd).toarray()
        self.plus=(J@self.even).toarray()
        B0=sp.vstack(D[0]+D[1],format='csr')
        self.norm=[]
        for E in [self.odd,self.even]:
            T=B0@E
            self.norm.append((T.T@T).toarray()+stage['eye']*n*np.eye(E.shape[1]))
        log("CENTER_RANK",raw=N,odd=self.odd.shape[1],even=self.even.shape[1],nodes=n,amp=self.amp,near=self.near[0])
    def unpack(self,x):
        t=x[self.H:].reshape(3,-1)
        X=np.pad(t,[(0,0),(0,self.p*self.cfg["odd_terms"])])
        return np.r_[x[:self.H],0.,X.ravel()]
    def geom(self,r,jac=False):
        y=self.unpack(r)
        return self.o.direct(np.r_[self.K,y[self.h:]],y[:self.h]-np.array(self.cfg["arclength_modes"]),jac)
    def first(self,x):
        return np.stack([[D@x for D in row] for row in self.D])
    def contract(self,d):
        U,W=self.X
        A,B=d
        return np.r_[dot(U,A),dot(W,B),(dot(U,B)+dot(W,A))*np.sqrt(.5)]
    def self_quadratic(self,T):
        A,B=T
        return np.r_[.5*dot(A,A),.5*dot(B,B),dot(A,B)*np.sqrt(.5)]
    def second(self,x):
        # Coefficient of s^2 of the physical frame in the path c+s*x.
        # The unknown y in c+s*x+s^2*y is handled separately.
        z=self.center[:self.h].astype(complex)+1.e-18j*x[:self.h]
        D=self.live(z[None])[1].imag*1.e18
        d2=np.einsum("ijmack,k->ijmac",D,x[:self.h])[:,:,0]
        out=np.zeros_like(self.X)
        for i,t in enumerate([1,2]):
            j=self.o.inputs[t][1]
            out[i,:2]=np.einsum("ir,icp->crp",self.o.active[t],d2[:,j]).reshape(2,-1)*.5
            out[i,2]=self.o.pole[t,1]*(.5*np.sqrt(self.K)*x[self.h+1]**2)
        return out
    def rhs(self,x):
        f=self.odd@x
        return self.self_quadratic(self.first(f))+self.contract(self.second(f))
    def prices(self,x,y):
        U,W=self.X
        a,b,c=dot(U,U),dot(U,W),dot(W,W)
        parity1=self.minus@x
        parity2=self.rhs(x)+self.plus@y
        def test(p):
            d,e,f=p.reshape(3,-1)
            hi,lo,_=pencil((a,b,c),(2*d,np.sqrt(2.)*f,2*e))
            u=np.maximum(abs(hi),abs(lo))
            j=u.argmax()
            return [float(u[j]),float(np.sqrt(np.mean(u**2))),float(self.o.V[j]),float(self.phi[j%len(self.phi)])]
        z=self.odd@x
        dp=self.first(z)
        M=np.sqrt(dot(dp[0],dp[0])+dot(dp[1],dp[1]))
        return dict(first=test(parity1),second=test(parity2),yaw=float(x[0]),rate=float(M.max()),accel=float(np.max(abs(y))))
class Spokes(CenterStudy):
    def prepare(self,raw):
        h=self.h;N=self.size
        self.north=sp.hstack([self.even,sp.eye(N,format="csc")[:,h+1]],format='csc')
        self.nc=self.north.shape[1]
        self.cols=np.r_[0:h,h+1,h+2,np.concatenate([h+4+k*self.o.d+np.arange(self.u) for k in range(3)])]
        self.home=self.K
        def pack(z):
            b=z[h+3:].reshape(3,-1)
            return np.r_[z[:h+2],b[:,:self.u].ravel()]
        self.outer=np.stack([pack(raw['rows'][j]) for j in self.cfg["picks"]])
        self.center0=self.center.copy()
        self.n=len(self.outer)
        self.total=self.nc+N*self.n
        self.angles=np.outer(np.arange(341)*np.pi/680,2*np.arange(1,h+1))
        self.turn=np.cos(self.angles)
        # A fixed positive-definite damping with the scale of the
        # first derivatives, plus a mild bending control.
        p=sp.vstack(self.D[0]+self.D[1],format="csr")
        T=(p.T@p).toarray()
        T+=self.o.nodes*1.e-6*np.eye(self.size)
        for axis in range(3):
            sl=self.H+axis*self.u
            for j,d in [(3,1.),(4,2.),(5,1.)]:
                a=self.o.operators[j][axis][:,:self.u]
                T[sl:sl+self.u,sl:sl+self.u]+=self.cfg["smooth"]*d*(a.T@a).toarray()
        self.Tr=T
        self.Tc=self.north.T@T@self.north
        self.start=time.monotonic()
    def maps(self,z):
        c=self.center0+self.north@z[:self.nc]
        self.K=self.home*np.exp(2.*z[self.nc-1])
        r=self.outer+z[self.nc:].reshape(self.n,-1)
        return c,r
    def draw(self,z):
        c,r=self.maps(z)
        Q=np.stack([self.unpack(v) for v in list(r)+[c]])
        S=Q[:-1][::-1].copy();h=self.h
        S[:,:h]*=(-1.)**np.arange(1,h+1)
        S[:,h+1]=np.log(self.K)-S[:,h+1]
        A=S[:,h+3:].reshape(self.n,3,-1)
        A[:]=A[:,[1,0,2]]
        A[:,:,:self.u].reshape(self.n,3,self.p,self.q)[:]*=(-1.)**np.arange(self.q)
        return np.vstack([Q,S])
    def grad(self,D):
        C=self.o.columns(D)
        return C[:,self.cols],C[:,self.h].multiply(2*self.K).tocsr()
    def bars(self,x,k):
        h=self.h
        w=x[:h]
        cfg=self.cfg
        val=self.live(w[None])[0]
        diff=val[0,0,0,0,0]-val[0,0,0,1,-1]
        turn=1.+self.turn@w
        f=np.maximum(.113-turn,0.)
        rows=[];y=[]
        ids=np.flatnonzero(f)
        if len(ids):
            rows.extend(-.7*self.turn[ids]);y.extend(.7*f[ids])
        if k==0 and diff<cfg["gap"]:
            D=self.live(w[None])[1]
            rows.append(-cfg["gap_weight"]*(D[0,0,0,0,0]-D[0,0,0,1,-1]))
            y.append(cfg["gap_weight"]*(cfg["gap"]-diff))
        if k>0:
            keep=cfg["anchor_price"]
            rows.append(np.eye(1,h)[0]*keep)
            y.append(keep*(w[0]-self.outer[k,0]))
        return np.asarray(y),np.asarray(rows).reshape(-1,h)
    def evaluate(self,z,want=False,damp=0.):
        cfg=self.cfg
        o=self.o
        c,r=self.maps(z)
        cost=0.;peak=0.;n0=self.nc;n=self.size
        unit=np.ones(o.nodes);base=np.zeros((3,o.nodes))
        def accumulate(J,f,T,v):
            J=J.tocsr();J.eliminate_zeros()
            v[:]+=J.T@f
            for t in range(0,len(f),420):
                W=J[t:t+420]
                ids=np.unique(W.indices)
                if not len(ids):continue
                a=W[:,ids].toarray()
                T[np.ix_(ids,ids)]+=a.T@a
        def convert(D,center):
            a,b=self.grad(D)
            if center:
                q=a@self.north
                return sp.hstack([q[:,:-1],q[:,-1]+b],format='csr')
            return sp.hstack([sp.csr_matrix((o.nodes,n0-1)),b,a],format='csr')
        def guard(Y,i,T,g):
            nonlocal cost
            cov=o.local(Y,unit,unit,base)[5:]
            if i!=0:cov=cov[:-1]
            cost+=np.sum(cov**2)
            if not want:return
            trial=Y.astype(complex);d=1.e-22
            grad=np.zeros((len(cov),*trial.shape))
            for j in range(6):
                for b in range(3):
                    trial[j,b]+=1j*d
                    grad[:,j,b]=o.local(trial,unit,unit,base)[5:5+len(cov)].imag/d
                    trial[j,b]=Y[j,b]
            for D,f in zip(grad,cov):
                live=np.flatnonzero(abs(f)>1.e-10)
                if len(live):accumulate(convert(D,i<0)[live],f[live],T,g)
        def frames(Y,center):
            _,U,V=Y[:3]
            D=np.zeros_like(Y);D[1]=2*U
            P=convert(D,center)
            D[1]=V;D[2]=U
            Q=convert(D,center)
            D[1]=0;D[2]=2*V
            return [P,Q,convert(D,center)]
        if want:
            S=self.n*damp*self.Tc
            b0=np.zeros(n0)
            pre=[];gt=[];rhs=[];chain=[]
        else:S=b0=None
        Y=self.geom(c,want)
        G=gram(Y)
        guard(Y,-1,S,b0)
        if want:reference=frames(Y,True)
        for i,x in enumerate(r):
            Z=self.geom(x,want)
            F=gram(Z)
            hi,lo,_=pencil(tuple(G),tuple(F))
            peak=max(peak,float(np.maximum(hi-1.,1.-lo).max()))
            A=metric_rows(G,F,cfg)
            f,B=self.bars(x,i)
            cost+=np.sum(A**2)+f@f
            T=g=None
            if want:
                T=np.zeros((n0+n,n0+n));g=np.zeros(n0+n)
                live=slice(n0,n0+self.h)
                T[live,live]+=B.T@B;g[live]+=B.T@f
            guard(Z,i,T,g)
            if not want:continue
            Q=frames(Z,False)
            R=[]
            for choice in range(2):
                C=[G.astype(complex),F.astype(complex)]
                for j in range(3):
                    C[choice][j]+=1.e-22j
                    R.append(metric_rows(*C,cfg).imag*1.e22)
                    C[choice][j]=[G,F][choice][j]
            W=np.stack(R)
            for j,row in enumerate(A):
                H=sum(weight(a,u) for a,u in zip(reference,W[:3,j]))
                H=sp.hstack([H,sp.csr_matrix((o.nodes,n))],format='csr')+sum(weight(a,u) for a,u in zip(Q,W[3:,j]))
                accumulate(H,row,T,g)
            factor=cho_factor(T[n0:,n0:]+damp*self.Tr,check_finite=False)
            R=cho_solve(factor,T[n0:,:n0],check_finite=False)
            u=cho_solve(factor,g[n0:],check_finite=False)
            S+=T[:n0,:n0]-T[:n0,n0:]@R
            b0+=g[:n0]-T[:n0,n0:]@u
            pre.append(R);rhs.append(u)
            gt.append(g[n0:]);chain.append(g[:n0])
        if not want:return cost,peak
        dc=-cho_solve(cho_factor(S,check_finite=False),b0,check_finite=False)
        dx=np.stack([-u-H@dc for u,H in zip(rhs,pre)])
        dz=np.r_[dc,dx.ravel()]
        # grad_center must include the unevaluated standalone central guard.
        gmir=b0+sum(H.T@g for H,g in zip(pre,gt))
        gradient=np.r_[gmir,np.concatenate(gt)]
        dp=dc@self.Tc@dc*self.n+sum(v@self.Tr@v for v in dx)
        return cost,peak,dz,gradient,float(dp)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    p=Path(cfg["sources"][0]["input"]);assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    raw=np.load(p,allow_pickle=False)
    cfg.update(cfg["schedule"][-1]);cfg.update(cfg["spoke"])
    begin=time.monotonic();z=None
    for j,stage in enumerate(cfg["branch"]):
        cfg.update(stage["pricing"])
        obj=Spokes(cfg,raw,stage);obj.prepare(raw)
        if z is None:z=np.zeros(obj.total)
        mu=stage["mu"]
        for it in range(stage["steps"]):
            f,peak,d,g,q=obj.evaluate(z,True,mu)
            if it==0:
                vec=g/np.linalg.norm(g)
                errors=[]
                for a in [1.e-6,1.e-7,1.e-8]:
                    diff=(obj.evaluate(z+a*vec)[0]-obj.evaluate(z-a*vec)[0])/(4*a)
                    errors.append(abs(diff-g@vec)/max(1.e-12,abs(g@vec)))
                log("SPOKES_DER",errors=errors)
                if min(errors)>.002:raise ValueError("spoke gradient")
            alpha=1.
            for step in range(13):
                try:
                    val,peak1=obj.evaluate(z+alpha*d)
                    if val<f:break
                except ValueError:pass
                alpha*=.5
            else:
                mu*=10.
                if mu>.3:break
                continue
            pred=-2.*alpha*(g@d)-alpha**2*(-g@d-mu*q)
            ratio=(f-val)/pred
            z=z+alpha*d
            if it%3==0 or it==stage["steps"]-1:
                log("SPOKES_STEP",stage=j,step=it,peak=peak,peak1=peak1,alpha=alpha,cost=val,mu=mu,K=obj.K,seconds=time.monotonic()-begin)
            if alpha<1:mu*=3.
            elif ratio>.8:mu=max(1.e-10,mu*.46)
            elif ratio<.28:mu*=2.
        y=obj.draw(z)
        path=out/f"half-{j}.npz"
        np.savez_compressed(path,rows=y,K=obj.K,variables=z,chain=True,spokes=True)
        log("HALF_PHYSICAL",M=obj.n,K=obj.K,sha=hashlib.sha256(path.read_bytes()).hexdigest())
        for k in range(2):audit_ladder(cfg,obj.K,y,cfg["checks"][k],not k)
        del obj
if __name__=="__main__":main()
