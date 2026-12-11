"""Half-turn Cartesian disks with a common material tensor, free interior reflection parity and turning pole eigendirections."""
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
    def hinge(z,h):return .5*(z+np.sqrt(z*z+h*h))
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
    def jets(self,x,jac,w):
        eta=x[1]
        if abs(eta)>3:raise ValueError("pole ratio")
        h=self.sigma*np.cosh(eta);d=self.sigma*np.sinh(eta)
        angle=2*x[2];p=np.cos(angle);q=np.sin(angle)
        z=self.bases+np.stack([np.stack([a@b for a,b in zip(row,x[3:].reshape(3,-1))]) for row in self.operators])
        z[:,:2]+=self.correction(w,jac)
        rotated=self.pole[:,2]*p+self.mixed*q
        z[:,2]+=self.pole[:,0]*x[0]+self.pole[:,1]*h+rotated*d
        if jac:self.tail=np.stack([self.pole[:,0],d*self.pole[:,1]+h*rotated,
            2*d*(self.mixed*p-self.pole[:,2]*q)],axis=-1)
        return z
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
        def plus(w,s,f):return .5*s*(w+np.sqrt(w*w+f*f))
        rows=[d11,np.sqrt(2)*d12,d22]
        if cfg["spec"]>0:
            for w in [half+gap,gap-half]:rows.append(plus(w-cfg["threshold"],cfg["spec"],.08*cfg["threshold"]))
        for w in [hi,lo]:rows.append(plus(w-cfg["focus"],cfg["bend"],cfg["hinge"]))
        # Every offset is a radial graph in the cylindrical chart. No K/c price.
        for w in [.123-z/q,.041-cylinder]:rows.append(plus(w,cfg["orient"],.006))
        if self.t==0.:rows.append(plus(radius-cfg["outer"],cfg["price"],.00017))
        return np.stack(rows)
    def evaluate(self,z,jac=False,info=False):
        k=self.k
        J=self.q.fields(z[:k])[0]
        scale=C0(self.cfg)*(1-self.v)
        r=np.repeat(J/scale,len(self.phi))
        X=self.jets(z[k:],jac,z[self.q.k1:self.q.k])
        target=(self.target@z[self.q.k:k].reshape(3,-1).T).T
        speed=np.repeat(1.+self.q.speeds@z[self.q.k0:self.q.k1],len(self.phi))
        if min(speed)<=.25:raise ValueError("speed profile")
        val=self.local(X,r,speed,target,info)
        if info:
            val.update(height=float(z[k]),eta=float(z[k+1]),tilt=float(z[k+2]),minimum_J_ratio=float(np.min(r)))
            return val
        v=val.ravel()
        if not jac:return float(v@v),float(np.max(abs(v)))
        delta=1.e-22
        d=np.empty((len(val),6,3,self.nodes))
        trial=X.astype(complex)
        for i in range(6):
            for j in range(3):
                trial[i,j]+=1j*delta
                d[:,i,j]=self.local(trial,r,speed,target).imag/delta
                trial[i,j]=X[i,j]
        dr=self.local(X,r+1j*delta,speed,target).imag/delta
        ds=self.local(X,r,speed+1j*delta,target).imag/delta
        dt=[]
        for j0 in range(3):
            m=target.astype(complex);m[j0]+=1j*delta
            dt.append(self.local(X,r,speed,m).imag/delta)
        S=sp.csr_matrix(np.repeat(self.q.speeds,len(self.phi),axis=0))
        P=sp.csr_matrix(np.repeat(self.q.D[0]/scale[:,None],len(self.phi),axis=0))
        b=self.d
        H=np.zeros((len(z),len(z)));gradient=np.zeros(len(z))
        for j,f in enumerate(val):
            keep=np.flatnonzero(np.abs(f)>1.e-9)
            if not len(keep):continue
            O=[weight(P,dr[j]),weight(S,ds[j]),sp.csr_matrix(np.einsum('icn,icnk->nk',d[j,:,:2],self.angle_der)),*[weight(self.target,m[j]) for m in dt],sp.csr_matrix(np.einsum("ij,ijk->jk",d[j,:,2],self.tail))]
            for col in range(3):
                Q=sum(weight(self.operators[i][col],d[j,i,col]) for i in range(6) if np.any(d[j,i,col]))
                if not sp.issparse(Q):Q=sp.csr_matrix((self.nodes,b))
                O.append(Q)
            T=sp.hstack(O,format="csr")[keep]
            T.eliminate_zeros()
            # The radial functions of one spline element couple to
            # only six blocks. Contract those active columns locally.
            gradient+=T.T@f[keep]
            for lo0 in range(0,len(keep),self.cfg["chunk"]):
                local=T[lo0:lo0+self.cfg["chunk"]]
                ids=np.unique(local.indices)
                if len(ids)==0:continue
                B0=local[:,ids].toarray()
                H[np.ix_(ids,ids)]+=B0.T@B0
        return float(v@v),float(np.max(abs(v))),gradient,H

class Family:
    def __init__(self,cfg,u,p):
        self.cfg=cfg
        self.P=CubicSpline(cfg["time_controls"],np.eye(len(cfg["time_controls"])),axis=0)(cfg["times"])
        self.terms=[Surface(cfg,u,p+t*np.pi/2,t) for t in cfg["times"]]
        self.k=self.terms[0].k
        self.p=self.terms[0].p;self.N=self.terms[0].nodes*len(self.terms)
        self.maps=[sp.block_diag([sp.eye(self.k),sp.kron(sp.csr_matrix(row[None,:]),
            sp.eye(self.p))],format="csr") for row in self.P]
    def evaluate(self,x,jac=False):
        cost=0.;peak=0.
        if jac:grad=np.zeros_like(x);H=np.zeros((len(x),len(x)))
        for T,o in zip(self.maps,self.terms):
            y=o.evaluate(T@x,jac)
            cost+=y[0];peak=max(peak,y[1])
            if jac:
                grad+=T.T@y[2]
                H+=np.asarray(T.T@np.asarray(T.T@y[3]).T)
        span=slice(self.terms[0].q.k1,self.terms[0].q.k)
        w=x[span]
        def obs(z):return measured(self.cfg,z)
        d=obs(w);cost+=d@d;peak=max(peak,np.max(abs(d)))
        if jac:
            T=jacobian(obs,w);grad[span]+=T.T@d;H[span,span]+=T.T@T
            return cost,peak,grad,H
        return cost,peak

def verify(cfg,x,times):
    phi=np.unique(np.r_[0.,np.pi/2,(np.arange(139)+.219)*np.pi/139])
    Y=marks(cfg,[.017,.158,.371,.563,.777,.912,.994])
    y=np.unique(np.r_[Y,.000031,.99995])
    q=Profile(cfg,y);k=q.k+3*q.metric_cols
    U=CubicSpline(cfg["time_controls"],x[k:].reshape(len(cfg["time_controls"]),-1),axis=0)
    rows=[]
    for t in times:
        g=Surface(cfg,y,phi+t*np.pi/2,t)
        rows.append(g.evaluate(np.r_[x[:k],U(t)],info=True))
        del g
    return rows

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

def expand_direct(cfg,P,p,data):
    x=data["X"]
    old=data["time_controls"]
    assert int(data["modes"])==cfg["modes"]
    size=2*len(cfg["arclength_modes"])-2
    k=P.k-size+3*P.metric_cols
    z=x[k:].reshape(len(old),p)
    y=CubicSpline(old,z,axis=0)(np.asarray(cfg["time_controls"]))
    return np.r_[x[:P.k-size],np.zeros(size),x[P.k-size:k],y.ravel()]

def selected_jet_check(cfg,x):
    rng=np.random.default_rng(27)
    phi=np.array([.031,.312,.992,1.424])
    y=np.array([.023,.092,.148,.372,.55,.83,.95])
    q=Profile(cfg,y);k=q.k+3*q.metric_cols
    w=x[q.k1:q.k]+rng.normal(size=q.k-q.k1)*.0017
    h=x[k:].reshape(len(cfg["time_controls"]),-1)[0]
    h=h.copy();h[2]=.173;h[3:]+=rng.normal(size=len(h)-3)*.00013
    phi=np.r_[phi,1.91,2.73,3.57,4.42]
    def jets(v,a):
        j=Surface(cfg,v,a,0.).jets(h,False,w)
        scale=np.repeat(C0(cfg)*(1-v),len(a))
        j[2]*=scale;j[4]*=scale;j[5]*=scale**2
        return j
    b=jets(y,phi);errs=[]
    for eps in [1.e-5,2.e-6,4.e-7]:
        r=(jets(y+eps,phi)-jets(y-eps,phi))/(2*eps*cfg["length"])
        s=(jets(y,phi+eps)-jets(y,phi-eps))/(2*eps)
        errs.append([float(np.max(abs(r[:3]-b[[1,3,4]]))),
                     float(np.max(abs(s[:3]-b[[2,4,5]])))])
    log("PHYSICAL_JET_DIFFERENCES",errors=errs)
    if min(map(max,errs))>1.e-5:raise ValueError("physical derivatives")

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    x=None;reports=[]
    def save(file,x,**kw):
        temp=out/"direct.tmp"
        with temp.open("wb") as h:
            np.savez_compressed(h,X=x,time_controls=cfg["time_controls"],modes=cfg["modes"],**kw)
        temp.replace(file);return hashlib.sha256(file.read_bytes()).hexdigest()
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        phi=np.unique(np.r_[0.,np.pi/2,(np.arange(cfg["angles"])+cfg["shift"])*np.pi/cfg["angles"],cfg["xs"]])
        u=np.unique(np.r_[marks(cfg,cfg["off"]),cfg["ys"]])
        o=Family(cfg,u,phi)
        if x is None:
            file=Path(cfg["sources"][0]["input"])
            assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
            with np.load(file,allow_pickle=False) as data:x=expand_direct(cfg,o.terms[0].q,o.p,data)
            selected_jet_check(cfg,x)

            log("DIRECT_START",sha=save(out/"direct-input.npz",x),sites=o.N,variables=len(x),rows=verify(cfg,x,np.arange(17)/16))
            v=np.random.default_rng(501).normal(size=len(x));v/=np.linalg.norm(v)
            errors=[];cost,_,g,H=o.evaluate(x,True)
            for step in [1.e-7,1.e-8,1.e-9,3.e-10]:
                fd=(o.evaluate(x+step*v)[0]-o.evaluate(x-step*v)[0])/(2*step)
                errors.append(float(abs(fd-2*g@v)/max(1,abs(2*g@v))))
            log("DIRECT_DERIVATIVE",errors=errors,cost=cost)
            if min(errors)>1.e-4:raise ValueError("shape derivative check")
        def checkpoint(z,iteration,cost,mu):
            sha=save(out/"direct-live.npz",z,stage=j,iteration=iteration,cost=cost,mu=mu)
            log("PHYSICAL_CHECKPOINT",stage=j,iteration=iteration,cost=cost,mu=mu,sha=sha)
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=solve(o,x)
        sha=save(out/f"direct-{j}.npz",x)
        del o
        rows=verify(cfg,x,np.arange(cfg["slabs"]+1)/cfg["slabs"])
        window=None
        desc=measured(cfg,x[Profile(cfg,u).k1:Profile(cfg,u).k],True)
        row=dict(stage=j,sha=sha,checks=rows,window=window,waist=desc)
        log("DIRECT_ACTUAL",**row);reports.append(row)
        (out/"direct.json").write_text(json.dumps(reports))
        log("DIGEST_DIRECT",stage=j,sha=hashlib.sha256((out/"direct.json").read_bytes()).hexdigest())
        for r in rows:
            for key in ["relative","focus","cylindrical","radius"]:
                if key=="radius" and r["time"]>0.:continue
                w,y,a=r[key]
                if not any(abs(y-old)<.003 for old in cfg["ys"]):cfg["ys"].append(y)
                a=(a-r["time"]*np.pi/2)%np.pi
                if not any(abs(a-old)<.005 for old in cfg["xs"]):cfg["xs"].append(a)
if __name__=="__main__":main()
