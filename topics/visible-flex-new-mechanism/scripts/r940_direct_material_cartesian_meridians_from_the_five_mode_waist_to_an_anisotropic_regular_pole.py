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

def marks(cfg,off):
    v=np.array(cfg["knots"])
    return (v[:-1,None]+np.outer(np.diff(v),off)).ravel()

def interpolation(size,t):
    # Physical interpolation, with both reflected and unreflected disk
    # derivatives at all Chebyshev-Lobatto controls.
    x=1.-2.*np.atleast_1d(t)
    V=np.polynomial.chebyshev.chebvander(x,size-1)
    k=np.arange(size)
    A=np.cos(np.pi*np.outer(k,k)/(size-1))*2./(size-1)
    A[[0,-1]]*=.5;A[:,[0,-1]]*=.5
    return V@A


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


class Site:
    def __init__(self,cfg,K,rows):
        self.cfg=cfg;self.h=h=len(cfg['arclength_modes']);self.L=L=cfg['length'];self.C=C=C0(cfg)
        self.mid=len(rows)//2;self.m=m=cfg["modes"]+1;self.data=rows
        self.k=len(cfg['knots'])-2
        self.freq=np.array([2*np.arange(m)+int(i<2) for i in range(3)])
        self.phase=np.array([0,-np.pi/2,0.])[:,None]
        self.turn=np.arange(2,2*h+1,2)
        self.coef=rows[:,:h]
        self.bs=BSpline(np.r_[[0.]*5,cfg["knots"],[1.]*5],np.eye(self.k+6),5)
        self.q,self.w=np.polynomial.legendre.leggauss(68)
        self.q=(self.q+1)/2
        self.anchor=-self.primitive(np.pi/2)[:,0]
        self.left=-L*L*cfg["start_K"]*cfg["knots"][1]*cfg["knots"][2]/20.
        self.right=-L*L*(1.-cfg["knots"][-2])*(1.-cfg["knots"][-3])/20.
        eta=rows[:,h+1];a=np.exp(eta);b=K/a
        self.pole=np.stack([rows[:,h],.5*(a+b),.5*(a-b)],axis=1)
        assert np.all(rows[:,h+2]==0.)
        body=rows[:,h+3:].reshape(len(rows),3,-1)
        assert np.max(abs(body[:,:,self.k*m:]))==0.
        self.body=np.ascontiguousarray(body[:,:,:self.k*m].reshape(-1,3,self.k,m))
        q=np.polynomial.Polynomial
        e=q([1.,0.,0.,-10.,15.,-6.]);f=q([0.,1.,0.,-6.,8.,-3.])
        self.P=np.stack([np.stack([p.deriv(i)(q([0.,1.])).coef.tolist()+[0.]*i for i in range(3)]) for p in (e,f)])
        self.cn=np.arange(len(rows))
        g=np.cos(np.pi*np.outer(self.cn,self.cn)/(len(rows)-1))*2./(len(rows)-1)
        g[[0,-1]]*=.5;g[:,[0,-1]]*=.5;self.transform=g
        self.pairs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    def primitive(self,p):
        z=p*self.q
        a=z+self.coef@(np.sin(np.outer(self.turn,z))/self.turn[:,None])
        return self.C*p*.5*np.stack([-np.sin(a)@self.w,np.cos(a)@self.w],axis=1)
    def jets(self,v,p):
        L=self.L;C=self.C;g=self.turn;w=self.coef
        B=np.stack([self.bs(v,i) for i in range(3)])
        powers=np.arange(6)
        e,f=self.P@(v**powers);h,l=(self.P@((1.-v)**powers))*np.array([1.,-1.,1.])
        a=p+w@(np.sin(p*g)/g)
        A=1.+w@np.cos(p*g);D=w@(-g*np.sin(p*g));T=w@(-g*g*np.cos(p*g))
        N=np.column_stack([np.cos(a),np.sin(a)]);V=np.column_stack([-np.sin(a),np.cos(a)])
        O=self.primitive(p);O[:,0]+=self.anchor
        rho=C/A;r=-rho*D/A;rr=rho*(2*(D/A)**2-T/A)
        waist0=[O,C*V,-C*A[:,None]*N]
        waist2=[rho[:,None]*N,r[:,None]*N+C*V,(rr-C*A)[:,None]*N+(C*r/rho)[:,None]*V]
        W=[self.freq**j*np.cos(self.freq*p+self.phase+j*np.pi/2) for j in range(3)]
        Y=[]
        for i,j in self.pairs:
            body=np.einsum("iakm,k,am->ia",self.body,B[i,3:-3],W[j])
            body[:,:2]+=e[i]*waist0[j]+self.left*B[i,2]*waist2[j]+L*l[i]*np.array([np.cos(p+j*np.pi/2),np.sin(p+j*np.pi/2)])
            body[:,2]+=(L*f[i]+self.pole[:,0]*h[i]+self.right*B[i,-3]*self.pole[:,1])*int(j==0)
            body[:,2]+=self.right*B[i,-3]*self.pole[:,2]*2**j*np.cos(2*p+j*np.pi/2)
            Y.append(body/(L**i*(C*(1.-v))**j))
        return np.stack(Y,axis=1)
    def value(self,t,v,p):
        Y=self.jets(v,p)
        s=np.cos(np.arccos(1.-2.*t)*self.cn)@self.transform
        F,U,V,A,B,D=np.einsum("i,ija->ja",s,Y)
        z,X,Z=Y[self.mid,:3]
        g,h,j=X@X,X@Z,Z@Z
        a,b,c=U@U,U@V,V@V
        det=a*c-b*b
        N=np.cross(V,U)/np.sqrt(det)
        def eig(r,s,t,x,y,z):
            d=r*t-s*s
            m=(r*z-2*s*y+t*x)/(2*d)
            return m,np.hypot(m-x/r,(y-s*x/r)/np.sqrt(d))
        m,u=eig(g,h,j,a,b,c)
        i,r=eig(a,b,c,A@N,B@N,D@N)
        return (abs(m-1.)+u,self.cfg["R"]*(abs(i)+r),np.linalg.norm(F))
def main():
    from scipy.optimize import minimize
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    item=cfg["sources"][0];source=Path(item["input"])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==item["sha"]
    prev=np.load(source,allow_pickle=False);rows=prev["rows"];K=float(prev["K"])
    cfg.update(cfg["schedule"][-1])
    ob=Site(cfg,K,rows)
    v=np.linspace(.00026,.99946,9);phi=np.linspace(0.,np.pi/2,11)
    op=Surface(cfg,v,phi,0.)
    P=np.stack([op.direct(np.r_[K,r[ob.h:]],r[:ob.h]-np.array(cfg["arclength_modes"]),False) for r in rows])
    Z=np.stack([ob.jets(x,p) for x in v for p in phi],axis=-1)
    err=np.max(abs(Z-P),axis=(0,2,3))
    log("ROOT_CHECK",transfer=err.tolist())
    if np.max(err)>1.e-5:raise ValueError("field mismatch")
    t=(1.-np.cos(np.pi*np.arange(245)/488))/2.
    v=np.unique(np.r_[marks(cfg,(np.arange(13)+.369)/13),.000023,.99993,.2088645672727273,.005896,.1280728])
    phi=np.unique(np.r_[0.,np.pi/2,(np.arange(155)+.428)*np.pi/310,.9185197373186922,.12047691558800054])
    T=interpolation(len(rows),t)
    starts=[[],[],[]]
    for y in np.array_split(v,17):
        o=Surface(cfg,y,phi,0.)
        P=np.stack([o.direct(np.r_[K,r[ob.h:]],r[:ob.h]-np.array(cfg["arclength_modes"]),False) for r in rows])
        G=tuple(gram(P[ob.mid]))
        for ti,r in enumerate(T):
            F,U,V,A,B,D=np.einsum('i,iakn->akn',r,P)
            a,b,c=dot(U,U),dot(U,V),dot(V,V)
            N=outer(V,U)/np.sqrt(a*c-b*b)
            hi,lo,_=pencil((a,b,c),tuple(dot(N,Z) for Z in (A,B,D)))
            g,h,_=pencil(G,(a,b,c))
            terms=[np.maximum(g-1.,1.-h),cfg["R"]*np.maximum(hi,-lo)]
            if not ti:terms.append(np.sqrt(dot(F,F)))
            for k,d in enumerate(terms):
                for j in np.argpartition(d,-4)[-4:]:
                    starts[k].append([float(d[j]),float(t[ti]),float(o.V[j]),float(phi[j%len(phi)])])
    for k,seeds in enumerate(starts):
        best=[];selected=[]
        # Normalize the spatial search variables by a typical knot distance.
        zscale=np.array([.08,.019,.076])
        if k==2:zscale[0]=1.
        for seed in sorted(seeds,reverse=True):
            start=np.array(seed[1:])/zscale
            if selected and np.min(np.linalg.norm(np.array(selected)-start,axis=1))<.43:continue
            selected.append(start)
            def f(v):return -ob.value(*(v*zscale))[k]*(1000. if k==0 else 1.)
            bounds=[(0.,0. if k==2 else .5),(.000003,.99984),(0.,np.pi/2)]
            r=minimize(f,start,method="L-BFGS-B",bounds=np.array(bounds)/zscale[:,None],options=dict(maxiter=40,ftol=1.e-14,gtol=1.e-8))
            z=r.x*zscale
            best.append([ob.value(*z)[k],*z])
            if len(best)==[65,75,12][k]:break
        dest=out/f"contacts-{k}.json";dest.write_text(json.dumps(dict(raw=sorted(seeds,reverse=True)[:20],opt=sorted(best,reverse=True))))
        log("CONTACT_SET",axis=k,n=len(best),input=max(seeds),maxima=sorted(best,reverse=True)[:8],sha=hashlib.sha256(dest.read_bytes()).hexdigest())
if __name__=="__main__":main()
