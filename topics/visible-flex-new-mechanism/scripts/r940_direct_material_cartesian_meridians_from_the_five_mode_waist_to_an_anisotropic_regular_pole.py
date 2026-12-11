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


def interpolation(size,t):
    # Physical interpolation, with both reflected and unreflected disk
    # derivatives at all Chebyshev-Lobatto controls.
    x=1.-2.*np.atleast_1d(t)
    V=np.polynomial.chebyshev.chebvander(x,size-1)
    k=np.arange(size)
    A=np.cos(np.pi*np.outer(k,k)/(size-1))*2./(size-1)
    A[[0,-1]]*=.5;A[:,[0,-1]]*=.5
    return V@A


def audit_ladder(cfg,K,rows,test,collocation):
    y=np.unique(np.r_[marks(cfg,test["off"]),.000031,.99995])
    phi=np.unique(np.r_[0.,np.pi/2,(np.arange(test["angles"])+test["shift"])*np.pi/2/test["angles"]])
    if collocation:times=(1-cosine_nodes(len(rows)//2))/2
    else:times=np.linspace(0.,1.,test["clocks"])
    h=len(cfg["arclength_modes"])
    f=material_series(rows)
    tmap=interpolation(len(rows),times)
    H=[];geo=[];marks_x=[];turns=[]
    chord=np.array([oval_points(dict(cfg,arclength_modes=r[:h]),0.,np.array([0.]))[0,0] for r in rows])
    marks_x=tmap@chord
    for row in rows:
        c=dict(cfg,arclength_modes=row[:h])
        turns.append(np.min(C0(c)/waist(c,0.,np.arange(321)*np.pi/640)[1]))
    for radial in np.array_split(y,3):
        o=Surface(cfg,radial,phi,0.)
        def pose(q):return o.direct(np.r_[K,q[h:]],q[:h]-np.array(cfg["arclength_modes"]),False)
        all_poses=np.stack([pose(row) for row in rows])
        tables=[]
        for r,t in enumerate(times):
            X=np.einsum("i,iakn->akn",tmap[r],all_poses)
            tables.append(gram(X).T)
            unit=np.ones(o.nodes)
            z=o.local(X,unit,unit,np.zeros((3,o.nodes)),True)
            z["time"]=float(t);geo.append(z)
        H.append(np.stack(tables))
        del o,all_poses
    H=np.concatenate(H,axis=1)
    lo,hi=price_field(H[len(times)//2],H)
    err=np.maximum(hi-1,1-lo)
    ti,jj=np.unravel_index(err.argmax(),err.shape)
    def worst(k):
        return max((z[k]+[z["time"]] for z in geo if k!="radius" or z["time"]==0.),key=lambda row:row[0])
    log("HALF_TEST",collocation=collocation,times=len(times),peak=float(err[ti,jj]),
        pos=[float(times[ti]),float(y[jj//len(phi)]),float(phi[jj%len(phi)])],
        gap=float(marks_x[0]-marks_x[-1]),near_gap=float(marks_x[0]-marks_x[-2]),
        first=float(rows[0,0]),near_first=float(tmap[-2]@rows[:,0]),turn=float(min(turns)),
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

def disk_clocks(cfg,K,rows):
    # Continuous-time norm conversion at independent spatial sites in
    # floating point. This is a diagnostic; it is not an interval proof.
    d=len(rows)-1
    n=48*d
    clocks=(1-np.cos(np.arange(n+1)*np.pi/n))*.5
    weights=interpolation(d+1,clocks)
    h=len(cfg["arclength_modes"])
    v=np.unique(np.r_[marks(cfg,[.018,.142,.273,.454,.635,.711,.853,.978]),.00304,.03354,.98355])
    phi=np.unique(np.r_[0.,(np.arange(97)+.421)*np.pi/194,np.pi/2])
    low=np.full(4,np.inf);peak=0.;waist=0.
    def cost(k):return .5*(1./np.cos(k*np.pi/(2*n))-1.)
    for radial in np.array_split(v,5):
        o=Surface(cfg,radial,phi,0.)
        def pose(x):return o.direct(np.r_[K,x[h:]],x[:h]-np.array(cfg["arclength_modes"]),False)
        all_poses=np.stack([pose(x) for x in rows])
        _,p,r,*_=all_poses[d//2]
        G=(dot(p,p),dot(p,r),dot(r,r))
        bottom=np.full((4,o.nodes),np.inf)
        top=np.full_like(bottom,-np.inf)
        for w in weights:
            Y,U,V,A,B,D=np.einsum("i,iakn->akn",w,all_poses)
            a,b,c=dot(U,U),dot(U,V),dot(V,V)
            ha,la,_=pencil(G,(a,b,c))
            peak=max(peak,np.max(np.maximum(ha-1,1-la)))
            T=outer(V,U)
            q=a*c-b*b
            R=cfg["R"]
            x,y,z=[R*dot(T,J) for J in (A,B,D)]
            # q^2 G - R^2 B adj(G) B
            e=q*q*a-(x*x*c-2*x*y*b+y*y*a)
            f=q*q*b-(x*y*c-(x*z+y*y)*b+y*z*a)
            g=q*q*c-(y*y*c-2*y*z*b+z*z*a)
            hi,lo,_=pencil(G,(e,f,g))
            u0=U[2]/(1-o.V)
            m=T[:2]/(1-o.V);p0=Y[:2]/(1-o.V)
            s0=dot(m,p0);s1=q*s0*s0-(R*dot(m,m))**2
            bottom=np.minimum(bottom,np.stack([lo,u0,s0,s1]))
            top=np.maximum(top,np.stack([hi,u0,s0,s1]))
        low=np.minimum(low,np.min(bottom-np.array([cost(d*k) for k in (10,1,3,10)])[:,None]*(top-bottom),axis=1))
        del o,all_poses
    log("TIME_COST",degree=d,n=n,sites=len(v)*len(phi),peak=peak,
        full_price=peak*(1+2*cost(2*d)),focal=low[0],height=low[1],radial=low[2],cylinder=low[3])

class Frozen:
    def __init__(self,cfg,rows,K,stage):
        self.cfg=cfg;self.K=K
        self.balance=stage['balance']
        f=material_series(rows)
        self.M=stage["half"]
        m=self.M
        self.cosines=np.cos(np.arange(m+1)*np.pi/(2*m))
        self.cosines[-1]=0.
        if stage["resample"]:
            self.fields=np.stack([f(z) for z in self.cosines])
        else:
            assert len(rows)==2*m+1
            self.fields=rows[:m+1].copy()
        self.N=stage["multiple"]
        P=m*self.N
        t=np.arange(P+1)/self.N
        j=np.minimum(m-1,np.floor(t).astype(int));s=t-j
        J=np.eye(m+1)
        self.time=np.eye(m+1)
        self.amplitude=np.cos(np.arange(P+1)*np.pi/(2*P))
        self.amplitude[-1]=0.
        self.cardinal=interpolation(2*m+1,(1.-self.amplitude)*.5)
        self.cardinal[-1]=np.eye(1,2*m+1,m)[0]
        self.oddprice=stage["odd_price"];self.evenprice=stage["even_price"]
        h=self.head=len(cfg["arclength_modes"])
        phi=np.unique(np.r_[0.,np.pi/2,(np.arange(stage["angles"])+stage["shift"])*np.pi/2/stage["angles"],stage["angles0"]])
        one=np.unique(np.minimum(phi,np.pi/2-phi))
        one=one[one<np.pi/4-1.e-10]
        phi=np.r_[one,np.pi/4,np.pi/2-one[::-1]]
        v=marks(cfg,stage["off"])
        v=np.unique(np.r_[v,stage["extra"]])
        self.v=v;self.phi=phi;self.gap=(1.-v[None,:,None])
        o=Surface(cfg,v,phi,0.)
        def geometry(r):
            return o.direct(np.r_[K,r[h:]],r[:h]-np.array(cfg["arclength_modes"]),False).reshape(6,3,len(v),len(phi))
        Y=geometry(f(0.))
        self.G=tuple(v[None] for v in [dot(Y[1],Y[1]),dot(Y[1],Y[2]),dot(Y[2],Y[2])])
        controls=np.stack([geometry(u) for u in self.fields])
        positions=(self.time@controls.reshape(m+1,-1)).reshape(len(self.time),*controls.shape[1:])
        self.live=LiveJets(cfg,phi)
        self.active=np.stack(o.active)
        self.cap=o.pole.reshape(6,3,len(v),len(phi))
        self.start=self.live(self.fields[:,:h])[0]
        self.pole0=self.pole(self.fields[:,h:h+2])
        self.base=positions.transpose(1,2,0,3,4).copy()
        self.B=[];self.W=[];self.D=[]
        self.p=len(cfg["knots"])-2
        self.q=cfg["modes"]+1
        spl=spline(cfg,"knots",3,3)
        self.terms=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        for a in range(3):
            modes=2*np.arange(self.q)+int(a<2)
            Z=np.outer(phi,modes)-np.pi/2*int(a==1)
            if not a:self.B=[spl(v,i)/(cfg["length"]**i*(C0(cfg)*(1.-v[:,None]))**j) for i,j in self.terms]
            self.W.append([np.cos(Z+j*np.pi/2)*modes**j for i,j in self.terms])
            M=[B.T@B for B in self.B]
            def gram(freq):
                r=M[1]+freq**2*M[2]
                return r+stage["reg"]*(M[3]+2*freq**2*M[4]+freq**4*M[5])+1.e-5*np.eye(len(r))
            self.D.append(np.stack([np.linalg.inv(np.linalg.cholesky(gram(freq)).T) for freq in modes]))
        self.scale=.001
        self.shape=(3,m,self.p,self.q)
        self.size=int(np.prod(self.shape))+self.M*(h+2)
        # The common preconditioner is built once per block from the
        # differential at the actual spatial pose, without updating the
        # target. Variables are ordered by radial control, axis, frequency.
        from scipy.linalg import cholesky
        self.pre=[]
        basis=spline(cfg,"knots",3,3)
        nv=marks(cfg,[.044,.27,.57,.848])
        na=stage["metric_grid"]
        az=(np.arange(na)+.38)*np.pi/(2*na)
        o=Surface(cfg,nv,az,0.)
        def pose(r):return o.direct(np.r_[self.K,r[h:]],r[:h]-np.array(cfg["arclength_modes"]),True)[1:3].reshape(2,3,len(nv),na)
        G0=basis(nv,1)/cfg["length"]
        G1=basis(nv)/(C0(cfg)*(1.-nv[:,None]))
        U=[];V=[]
        for a in range(3):
            f=2*np.arange(self.q)+int(a<2)
            w=np.outer(az,f)-np.pi/2*int(a==1)
            U.append(np.cos(w));V.append(-np.sin(w)*f)
        H=h+2
        N=3*self.p*self.q+H
        R=np.zeros((N,N))
        for a,op in enumerate(self.D):
            for k,B in enumerate(op):
                ix=(3*np.arange(self.p)+a)*self.q+k+H
                scale=np.linalg.inv(B)
                R[np.ix_(ix,ix)]=scale.T@scale
        terms=[]
        for i in range(0,len(nv),4):
            sl=slice(i,i+4)
            active=np.where(np.any(G1[sl]!=0,axis=0))[0]
            ids=np.add.outer(active*3*self.q,np.arange(3*self.q)).ravel()
            DV=np.einsum('vi,ajk->vjiak',G0[sl][:,active],U).reshape(4*na,-1)
            DW=np.einsum('vi,ajk->vjiak',G1[sl][:,active],V).reshape(4*na,-1)
            terms.append((ids,DV,DW))
        from scipy.linalg import solve_triangular
        # The central pose may move in its quarter-turn fixed subspace.
        # h even signed Fourier coefficients, free height, fixed polar
        # eigenvalue, interlocked X/Y waves, and even Z mode indices.
        center=[]
        def col(k,other=None):
            r=np.zeros(N);r[k]=1.
            if other is not None:r[other[0]]=other[1]
            center.append(r)
        for i in range(1,h,2):col(i)
        col(h)
        for i in range(self.p):
            for k in range(self.q):
                pos=H+3*i*self.q+k
                col(pos,(pos+self.q,(-1.)**k))
                if k%2==0:col(pos+2*self.q)
        E=self.E=np.stack(center,axis=1)
        self.bsize=N
        self.size=self.M*N+E.shape[1]
        self.cross=[]
        def rows_at(r):
            Z=pose(r)
            A0=np.zeros((2,3,len(nv)*na,H))
            A0[:,:2,:,:h]=o.angle_der[1:3]
            A0[:,2,:,h:]=o.tail[1:3,:,1:3]
            Areg=np.einsum("icnv,icnw->vw",A0,A0)+10.*np.eye(H)
            blocks=[]
            for i,(ix,DV,DW) in enumerate(terms):
                u,w=Z[:,:,4*i:4*i+4].transpose(0,2,3,1).reshape(2,-1,3)
                def by_axis(d):return np.broadcast_to(d[:,None,:,None],(len(u),len(ix)//(3*self.q),3,self.q)).reshape(len(u),-1)
                A=by_axis(u);B=by_axis(w)
                J=np.vstack([A*DV,B*DW,(B*DV+A*DW)*np.sqrt(.5)])
                e,f=A0[:,:,4*i*na:4*(i+1)*na].transpose(0,2,1,3)
                mprod=lambda t,u:np.einsum("nc,nch->nh",t,u)
                Z0=np.vstack([mprod(u,e),mprod(w,f),(mprod(w,e)+mprod(u,f))*np.sqrt(.5)])
                blocks.append((np.r_[np.arange(H),ix+H],np.column_stack([Z0,J])))
            return Areg,blocks
        def curvature_weight(r,stage):
            # Rows of the linearized focal inequalities at the exact
            # pose. Keep those within a prescribed distance of contact.
            X=o.direct(np.r_[self.K,r[h:]],r[:h]-np.array(cfg["arclength_modes"]),True)
            F,V,W,A,B,D=X
            a,b,c=dot(V,V),dot(V,W),dot(W,W)
            ar=np.sqrt(a*c-b*b)
            normal=outer(W,V)/ar
            R=cfg["R"]
            kh,kl,proj=pencil((a,b,c),[-R*dot(normal,Q) for Q in (A,B,D)])
            rows=[]
            for sign in (1,-1):
                contact=(kh if sign>0 else -kl)
                ii=np.flatnonzero(contact>stage["start_focus"])
                if len(ii)==0:continue
                w=np.zeros_like(ar)
                w[ii]=stage["focus_scale"]*np.clip((contact[ii]-stage["start_focus"])/.025,.12,1.3)
                zero=np.zeros_like(w)
                u,v,t=proj(w,zero) if sign>0 else proj(zero,w)
                aa,ab,bb=proj(-kh*w,zero) if sign>0 else proj(zero,-kl*w)
                GN=-R*(u*A+v*B+t*D)
                GC=(GN-normal*dot(normal,GN))/ar
                GV=2.*aa*V+ab*W+outer(GC,W)
                GW=2.*bb*W+ab*V+outer(V,GC)
                G=np.stack([np.zeros_like(GV),GV,GW,-R*u*normal,-R*v*normal,-R*t*normal])
                rows.append((ii,G[:,:,ii]))
            if stage["height_scale"]>0:
                speed=V[2]/(1-o.V)
                ii=np.flatnonzero(speed<.21)
                if len(ii)>0:
                    G=np.zeros((6,3,len(ii)))
                    G[1,2]=stage["height_scale"]/(1-o.V[ii])
                    rows.append((ii,G))
            if not rows:return []
            ids=np.concatenate([v[0] for v in rows])
            G=np.concatenate([v[1] for v in rows],axis=-1)
            # First columns are the actual boundary degrees of freedom.
            t=np.einsum("icn,icnk->nk",G[:,:2],o.angle_der[:,:,ids,:])
            q=np.einsum("in,ink->nk",G[:,2],o.tail[:,ids,1:3])
            Y=np.column_stack([t,q])
            C=C0(cfg)
            slabs=[]
            for block in np.unique(ids//(4*na)):
                zz=np.flatnonzero(ids//(4*na)==block)
                rr=ids[zz]//na;cc=ids[zz]%na
                active=np.where(np.any(G1[rr]!=0,axis=0))[0]
                ix=np.add.outer(active*3*self.q,np.arange(3*self.q)).ravel()
                B=np.zeros((len(rr),len(active),3,self.q))
                for z,(p0,q0) in enumerate(self.terms):
                    U=focus_basis[z][rr][:,active]
                    for axis in range(3):
                        B[:,:,axis,:]+=(U*G[z,axis,zz,None])[:,:,None]*focus_angle[axis][z][cc,None,:]
                slabs.append((np.r_[np.arange(H),ix+H],np.column_stack([Y[zz],B.reshape(len(zz),-1)])))
            return slabs
        focus_basis=[basis(nv,i)/(cfg["length"]**i*(C0(cfg)*(1.-nv[:,None]))**j) for i,j in self.terms]
        focus_angle=[]
        for a in range(3):
            fr=2*np.arange(self.q)+int(a<2)
            Z=np.outer(az,fr)-np.pi/2*int(a==1)
            focus_angle.append([np.cos(Z+j*np.pi/2)*fr**j for i,j in self.terms])
        base,ctr=rows_at(self.fields[-1])
        S=stage['regularization']*stage['center_reg']*R
        S[:H,:H]+=stage['regularization']*stage['center_reg']*base
        for ix,A in ctr:
            S[np.ix_(ix,ix)]+=A.T@A
        for ix,P in curvature_weight(self.fields[-1],stage):
            S[np.ix_(ix,ix)]+=P.T@P/self.M
        Schur=(E.T@S@E)*self.M
        for j,r in enumerate(self.fields[:-1]):
            T=stage["regularization"]*R
            Areg,blocks=rows_at(r)
            T[:H,:H]+=stage["regularization"]*Areg
            B=np.zeros_like(T)
            for (ix,J),(_,A) in zip(blocks,ctr):
                T[np.ix_(ix,ix)]+=J.T@J
                B[np.ix_(ix,ix)]+=J.T@A
            for ix,P in curvature_weight(r,stage):
                T[np.ix_(ix,ix)]+=P.T@P
            if j==0:
                dv=self.live(self.fields[:1,:h])[1][0,0,0]
                gap=dv[0,0]-dv[1,-1]
                T[:h,:h]+=stage["gap_scale"]**2*np.outer(gap,gap)
            L0=cholesky(T,lower=True,check_finite=False,overwrite_a=True)
            self.pre.append(L0)
            pull=solve_triangular(L0,B@E,lower=True,check_finite=False)
            self.cross.append(pull)
            Schur-=pull.T@pull
        self.central=cholesky((Schur+Schur.T)*.5,lower=True,check_finite=False)
        log("JOINT_FACTOR",controls=self.M,block=N,center=E.shape[1],total=self.size,sites=len(nv)*na)
        # Restrict the elastic variables to the affine subspace producing
        # the prescribed common angle law. Orthogonal projection here uses
        # the factorized metric of the entire linked problem.
        weights=np.ones((self.M+1,h))
        weights[:,::2]=self.cosines[:,None]
        self.yawscale=weights
        free=self.M*self.bsize
        T=np.zeros((self.M+1,h,self.size))
        for i,(L,B) in enumerate(zip(self.pre,self.cross)):
            op=solve_triangular(L,np.eye(N,h),lower=True,check_finite=False).T
            T[i,:,i*N:(i+1)*N]=op
            T[i,:,free:]=solve_triangular(self.central,(op@B).T,lower=True,check_finite=False).T
        T[-1,:,free:]=solve_triangular(self.central,E[:h].T,lower=True,check_finite=False).T
        T*=self.scale
        keep=np.ones((self.M+1,h),bool);keep[0]=False;keep[-1,::2]=False
        op=(T-weights[:,:,None]*T[0])[keep]
        mismatch=(self.fields[:,:h]-weights*self.fields[0,:h])[keep]
        self.proj,Rq=np.linalg.qr(op.T,mode='reduced')
        self.offset=-self.proj@solve_triangular(Rq.T,mismatch,lower=True,check_finite=False)
        trial=self.fields[0,:h]+T[0]@self.offset
        if min(1.+self.live.turn@trial)<.11 or max(1.+self.live.turn@trial)>.976*C0(cfg)/cfg["R"]:
            # For the initial move only, prescribe the previously viable
            # incomplete waist as well. The tangent plane remains free.
            F=np.vstack([op,T[0]])
            Q,Rnew=np.linalg.qr(F.T,mode='reduced')
            self.offset=-Q@solve_triangular(Rnew.T,np.r_[mismatch,np.zeros(h)],lower=True,check_finite=False)
        log("ANGLE_FIT",before=float(np.max(abs(mismatch))),after=float(np.max(abs(mismatch+op@self.offset))),
            size=float(np.linalg.norm(self.offset)),constraints=len(op))
    def tangent(self,q):
        return q-self.proj@(self.proj.T@q)
    def field(self,z):
        z=self.offset+self.tangent(z)
        from scipy.linalg import solve_triangular
        off=self.M*self.bsize
        c=solve_triangular(self.central,z[off:],lower=True,trans="T",check_finite=False)
        local=z[:off].reshape(self.M,-1)
        out=[solve_triangular(B,x+P@c,lower=True,trans="T",check_finite=False) for x,B,P in zip(local,self.pre,self.cross)]
        out=self.scale*np.stack(out+[self.E@c])
        return out[:,:self.head+2],out[:,self.head+2:].reshape(self.M+1,self.p,3,self.q).transpose(2,0,1,3)
    def compose(self,z):
        y=self.fields.copy()
        w,tensor=self.field(z)
        y[:,:self.head+2]+=w
        t=y[:,self.head+3:].reshape(self.M+1,3,-1)
        t[:,:,:self.p*self.q]+=tensor.transpose(1,0,2,3).reshape(self.M+1,3,-1)
        discrepancy=np.max(abs(y[:,:self.head]-self.yawscale*y[0,:self.head]))
        if discrepancy>2.e-10:raise ValueError("angle projection")
        y[:,:self.head]=self.yawscale*y[0,:self.head]
        s=t.shape[2]
        mirror=y[:-1][::-1].copy()
        mirror[:,:self.head]*=(-1.)**np.arange(1,self.head+1)
        mirror[:,self.head+1]=np.log(self.K)-mirror[:,self.head+1]
        field=mirror[:,self.head+3:].reshape(self.M,3,s)
        field[:]=field[:,[1,0,2]]
        field[:,:,:self.p*self.q].reshape(self.M,3,self.p,self.q)[:]*=(-1.)**np.arange(self.q)
        return np.vstack([y,mirror])
    def pole(self,z):
        h=np.exp(z[:,1]);l=self.K/h
        return np.stack([z[:,0],.5*(h+l),.5*(h-l)],axis=1)
    def forward(self,z):
        X=self.base.copy()
        t,field=self.field(z)
        head=self.fields[:,:self.head+2]+t
        self.coeff=head[:,:self.head]
        data,self.der=self.live(self.coeff)
        self.dist=data[0,0,0,0,0]-data[0,0,0,1,-1]
        self.d_dist=self.der[0,0,0,0,0]-self.der[0,0,0,1,-1]
        self.new_pole=self.pole(head[:,self.head:])
        D=data-self.start
        for h,((i,j),Z) in enumerate(zip(self.terms,self.active)):
            # Contract the two quintic columns for every pose, then
            # interpolate the physical position on each time segment.
            A=np.einsum("tm,imcp->ictp",self.time,D[:,j])
            X[h,:2]+=np.einsum("ir,ictp->ctrp",Z,A)
            X[h,2]+=np.einsum("tj,jrp->trp",self.time@(self.new_pole-self.pole0),self.cap[h])
        for a,d in enumerate(field):
            T=(self.time@d.reshape(self.M+1,-1)).reshape(-1,self.p,self.q)
            for h,(R,W) in enumerate(zip(self.B,self.W[a])):
                X[h,a]+=(R@T)@W.T
        return X
    def backward(self,G,extra):
        from scipy.linalg import solve_triangular
        J=[]
        for a in range(3):
            T=sum(R.T@(g@W) for R,W,g in zip(self.B,self.W[a],G[:,a]))
            J.append((self.time.T@T.reshape(len(T),-1)).reshape(self.M+1,self.p,self.q))
        Y=np.stack(J,axis=2).reshape(self.M+1,-1)
        for h,((i,j),Z) in enumerate(zip(self.terms,self.active)):
            d=np.einsum("ir,ctrp->ictp",Z,G[h,:2])
            extra+=np.einsum("imcp,imcpk->mk",np.einsum("tm,ictp->imcp",self.time,d),self.der[:,j])
        v=self.time.T@np.einsum("hjrp,htrp->tj",self.cap,G[:,2])
        H=np.column_stack([extra,v[:,0],v[:,1]*self.new_pole[:,2]+v[:,2]*self.new_pole[:,1],Y])
        local=np.stack([solve_triangular(B,x,lower=True,check_finite=False) for x,B in zip(H[:-1],self.pre)])
        linked=self.E.T@H[-1]+sum(P.T@w for P,w in zip(self.cross,local))
        c=solve_triangular(self.central,linked,lower=True,check_finite=False)
        return self.tangent(self.scale*np.r_[local.ravel(),c])
    def flip(self,Y):
        Z=Y[:,[1,0,2],:,:,::-1].copy()
        Z[[2,4]]*=-1
        return Z
    def curve(self,Y):
        # Y is [jet, coordinate, time, radius, angle].
        Q=np.concatenate([Y,self.flip(Y[:,:,self.M-1::-1])],axis=2)
        n=len(self.cardinal)
        return (self.cardinal@Q.reshape(6,3,2*self.M+1,-1)).reshape(6,3,n,len(self.v),len(self.phi))
    def adjoint_curve(self,G):
        T=(self.cardinal.T@G.reshape(6,3,len(self.cardinal),-1)).reshape(6,3,2*self.M+1,len(self.v),len(self.phi))
        left=T[:,:,:self.M+1].copy()
        left[:,:,:self.M]+=self.flip(T[:,:,:self.M:-1])
        return left
    def price(self,z,power,threshold,bend,margin,info=False):
        cfg=self.cfg
        F,V,W,A,B,D=self.curve(self.forward(z))
        a,b,c=dot(V,V),dot(V,W),dot(W,W)
        gh,gl,proj=pencil((a[-1:],b[-1:],c[-1:]),(a,b,c))
        ar=np.sqrt(a*c-b*b);N=outer(W,V)/ar
        R=cfg["R"]
        II=[-R*dot(N,Q) for Q in (A,B,D)]
        kh,kl,bproj=pencil((a,b,c),II)
        L=(self.gap**2)
        cyl=(dot(N[:2],F[:2])-R*dot(N[:2],N[:2]))/L
        vert=V[2]/self.gap
        rad=np.sqrt(dot(F[:,0],F[:,0]))
        if info:
            E=np.maximum(gh-1.,1.-gl)
            i,j,k=np.unravel_index(E.argmax(),E.shape)
            return dict(peak=float(E.max()),site=[float((1-self.amplitude[i])/2),float(self.v[j]),float(self.phi[k])],
                gap=float(self.dist),turn=float(np.min(1+self.coeff@self.live.turn.T)),focus=float(np.maximum(kh,-kl).max()),cyl=float(cyl.min()),vert=float(vert.min()),rad=float(rad.max()))
        cost=0.
        unit=.004
        def term(v,w):
            nonlocal cost
            q=np.maximum(v*(w/unit),0.)
            p=q**(power-1)
            cost+=np.sum(q*p)/power
            return p*(w/unit)
        f=term(gh-1.-threshold,1.)
        g=-term(1.-gl-threshold,1.)
        p=term(kh-margin,bend);s=-term(-kl-margin,bend)
        aa,ab,bb=proj(f,g)
        # Pull the same pencil back through the updated central map.
        ia,ib,ic=proj(-f*gh,-g*gl)
        aa[-1]+=np.sum(ia,axis=0)
        ab[-1]+=np.sum(ib,axis=0)
        bb[-1]+=np.sum(ic,axis=0)
        # Remove the known zeros in the even and odd metric equations
        # before pricing the interior. The separated gaps are also
        # evaluated from the raw maps in the independent full-time audit.
        signs=[1.,-1.,1.]
        X=(a[:-1],b[:-1],c[:-1])
        Y=(a[-1:],b[-1:],c[-1:])
        for order,scale in [(1,self.oddprice),(2,self.evenprice)]:
            sign=(-1.)**order
            Z=self.amplitude[:-1,None,None]**order
            costmat=[((i+sign*z*i[:,:,::-1])*.5-(e if order==2 else 0.))/Z for i,z,e in zip(X,signs,Y)]
            dh,dl,dpr=pencil(Y,costmat)
            f0=term(dh-threshold,scale)
            f1=-term(-dl-threshold,scale)
            pos=dpr(f0,f1)
            neg=dpr(-f0*dh,-f1*dl)
            for q,r,t0,z in zip([aa,ab,bb],pos,neg,signs):
                q[:-1]+=(r+sign*z*r[:,:,::-1])*(.5/Z)
                q[-1]+=np.sum(t0-(r/Z if order==2 else 0.),axis=0)
        m,n,o=bproj(-p*kh,-s*kl)
        aa+=m;ab+=n;bb+=o
        GV=2.*aa*V+ab*W;GW=2.*bb*W+ab*V
        u,v,w=bproj(p,s)
        GN=-R*(u*A+v*B+w*D)
        GF=np.zeros_like(GV)
        h=-term(.085-vert,.8)
        GV[2]+=h/self.gap
        d=-term(.12-cyl,.45)/L
        GF[:2]+=d*N[:2]
        GN[:2]+=d*(F[:2]-2*R*N[:2])
        r=term(rad-cfg["radial_bound"],2.8)
        GF[:,0]+=F[:,0]*(r/rad)
        GC=(GN-N*dot(N,GN))/ar
        GV+=outer(GC,W);GW+=outer(V,GC)
        turn=1+self.coeff@self.live.turn.T
        extra=(term(turn-.971*C0(cfg)/R,.18)-term(.105-turn,.25))@self.live.turn
        # Encourage an affine normal-angle law at the clamped waist.
        # The actual full-field checks use every saved coefficient.
        decay=self.cosines
        H=np.ones_like(self.coeff)
        H[:,::2]=decay[:,None]
        Z=self.coeff-H*self.coeff[0]
        wscale=self.balance/(2*np.arange(1,self.head+1))
        ratio=np.sign(Z)*term(abs(Z),wscale)
        extra+=ratio
        extra[0]-=np.sum(ratio*H,axis=0)
        extra[0]-=term(cfg["gap"]-self.dist,8.)*self.d_dist
        J=self.backward(self.adjoint_curve(np.stack([GF,GV,GW,-R*u*N,-R*v*N,-R*w*N])),extra)
        value=(power*cost)**(1./power)
        return value,J*(value/(power*cost))
def elevate(cfg,y):
    old=cfg["source_space"]
    assert old["knots"][:4]==cfg["knots"][:4] and old["knots"][-4:]==cfg["knots"][-4:]
    head=len(cfg["arclength_modes"])+3
    count=len(old["knots"])-2
    fields=y[:,head:].reshape(len(y),3,-1)
    start=0;parts=[]
    for n,m in [(old["modes"]+1,cfg["modes"]+1),(old["odd_terms"],cfg["odd_terms"])]:
        a=fields[:,:,start:start+count*n].reshape(len(y),3,count,n).transpose(2,0,1,3)
        start+=count*n
        C=np.pad(a,[(3,3),(0,0),(0,0),(0,0)])
        S=BSpline(np.r_[[0.]*5,old["knots"],[1.]*5],C,5)
        for r in cfg["knots"]:
            if r not in old["knots"]:S=S.insert_knot(r)
        D=np.pad(S.c[3:-3],[(0,0),(0,0),(0,0),(0,m-n)])
        parts.append(D.transpose(1,2,0,3).reshape(len(y),3,-1))
    return np.column_stack([y[:,:head],np.concatenate(parts,axis=-1).reshape(len(y),-1)])

def main():
    from scipy.optimize import minimize
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    raw=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(raw.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(raw,allow_pickle=False)
    cfg.update(cfg["schedule"][-1])
    y=data["rows"];K=float(data["K"]);fixed=y[len(y)//2].copy()
    for j,stage in enumerate(cfg["frozen"]):
        obj=Frozen(cfg,y,K,stage)
        z=np.zeros(obj.size)
        assert np.all(np.isfinite(obj.compose(z)))
        start=time.monotonic()
        def save(z,name):
            path=out/(name+".npz")
            rows=obj.compose(z)
            assert np.all(rows[obj.M,:obj.head:2]==0.)
            np.savez_compressed(path,K=K,rows=rows,short=True,chain=True,ladder=True,frozen=False,linked=True,chebyshev_xyz=True,angle_constraint=True,stage=j)
            return hashlib.sha256(path.read_bytes()).hexdigest()
        for count,*args in stage["prices"]:
            def fun(u):return obj.price(u,*args)
            info=lambda z:obj.price(z,*args,info=True)
            c,g=fun(z)
            d=g/np.linalg.norm(g)
            err=[]
            for h in [.001,.0001,.00001]:
                s=(fun(z+h*d)[0]-fun(z-h*d)[0])/(2*h)
                err.append(float(abs(s-g@d)/max(.000001,abs(g@d))))
            log("FROZEN_FIRST",dim=len(z),initial=info(z),price=c,errors=err)
            if min(err)>.001:raise ValueError("derivative")
            it=[0]
            def checkpoint(x):
                it[0]+=1
                if it[0]%40==0:
                    log("FROZEN_STEP",iteration=it[0],actual=info(x),seconds=time.monotonic()-start,sha=save(x,"half-live"))
            res=minimize(fun,z,jac=True,method="L-BFGS-B",callback=checkpoint,
                options=dict(maxiter=count,maxcor=21,gtol=1.e-11,ftol=1.e-13,maxls=25))
            z=res.x
            log("FROZEN_END",actual=info(z),steps=res.nit,seconds=time.monotonic()-start)
        y=obj.compose(z)
        log("HALF_PHYSICAL",K=K,M=obj.M,drift=float(np.max(abs(y[obj.M]-fixed))),sha=save(z,f"half-{j}"))
        del obj
        for k in (0,1):
            audit_ladder(cfg,K,y,cfg["checks"][k],not k)
    disk_clocks(cfg,K,y)
if __name__=="__main__":main()
