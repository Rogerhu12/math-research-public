"""Two-jet-compatible Green registration and one fixed scalar metric measured on the actual complete physical sphere."""
import numpy as np
from scipy import sparse as sp
from pathlib import Path
import sys,json,hashlib,inspect,textwrap
import r940_couple_the_true_material_fourier_tensor_to_a_global_cubic_family_of_physical_caps as cap
import r940_impose_the_same_actual_polar_gaussian_jet_on_the_cubic_material_tensor_family as seed
from r940_couple_the_true_material_fourier_tensor_to_a_global_cubic_family_of_physical_caps import hits,log,CubicSpline
Base=cap.Whole
K=None
KBASE=None
ORIENT=1.
def transform(x,jac=False):
    # Coordinates log(lambda_1), theta and the shared free determinant K.
    # At negative input K this is a constant shift of the old cubic coordinate.
    u=x.copy();eta,b=x[1:3]
    if abs(eta)>7 or abs(x[-1])>14:raise ValueError("polar chart")
    l=np.exp(eta);r=x[-1]/l
    if max(l,abs(r))>14:raise ValueError("polar spectrum")
    c=np.cos(b);s=np.sin(b)
    u[1]=l*c*c+r*s*s;u[2]=l*s*s+r*c*c;u[-1]=2*(l-r)*s*c
    if not jac:return u
    T=sp.eye(len(x),format="lil")
    for i in [1,2,len(x)-1]:T[i,:]=0.
    T[1,1]=l*c*c-r*s*s;T[2,1]=l*s*s-r*c*c;T[-1,1]=2*(l+r)*s*c
    T[1,2]=-2*(l-r)*s*c;T[2,2]=2*(l-r)*s*c;T[-1,2]=2*(l-r)*(c*c-s*s)
    T[1,-1]=s*s/l;T[2,-1]=c*c/l;T[-1,-1]=-2*c*s/l
    return u,T.tocsr()
from math import comb
W=np.pi/4
mul=cap.sh.mul
piece=cap.sh.cap.parent.piece
from scipy.interpolate import BSpline
sp=cap.sh.sp
class ContinuousRim(cap.sh.cap.parent.Rim):
    def waist_data(self,cfg,time,indices,angle_data=False):
        n=self.n=cfg['nodes'];self.cfg=cfg;self.q=0.
        r=cfg["base"];b=cfg["gap"];p=cfg["power"]
        I=np.prod([2*i/(2*i+1) for i in range(1,p+1)])
        M=b/(I-1/(2*p+1))
        coeff={2*i:M*(-1.)**i*comb(2*p,p+i)/4**p for i in range(-p,p+1)}
        coeff[0]+=r
        for j,y in zip([4,8,12],[25,-168,143]):
            for g in [-j,j]:coeff[g]+=cfg["motion"]*time*y/672
        C=self.C=coeff[0];J=W*C
        u=indices*(2*np.pi/n)
        a=u.copy()
        def at(a):
            rho=r+M*np.sin(a)**(2*p)
            for j,y in zip([4,8,12],[25,-168,143]):
                rho+=cfg["motion"]*time*y*np.cos(j*a)/336
            S=C*a
            for j,v in coeff.items():
                if j>0:S+=2*v*np.sin(j*a)/j
            return rho,S
        lo=np.zeros_like(a);hi=np.full_like(a,2*np.pi)
        for _ in range(56):
            a=.5*(lo+hi);rho,S=at(a)
            lo=np.where(S<C*u,a,lo);hi=np.where(S<C*u,hi,a)
        rho,S=at(a)
        assert np.max(abs(S-C*u))<2.e-13
        z=sum(v*np.exp(1j*(j+1)*a)/(j+1) for j,v in coeff.items())
        z1=sum(v*j*1j*np.exp(1j*j*a) for j,v in coeff.items()).real
        z2=sum(-v*j*j*np.exp(1j*j*a) for j,v in coeff.items()).real
        X=np.c_[z.real,z.imag,0*a]
        T=np.c_[-np.sin(a),np.cos(a),0*a]
        N=np.c_[np.cos(a),np.sin(a),0*a]
        V=np.cross(N,T)
        K=cfg["start_K"];l=K*rho
        ap=J/rho;app=-ap**2*z1/rho
        if angle_data:return a,rho,ap,app
        lx=K*z1*ap;lxx=K*(z2*ap**2+z1*app)
        Nx=mul(ap,T);Nxx=mul(app,T)-mul(ap**2,N)
        return np.stack([[X,V,-mul(l,N)],
                 [J*T,0*N,-mul(lx,N)-mul(l,Nx)],
                 [-mul(J*ap,N),0*N,-mul(lxx,N)-2*mul(lx,Nx)-mul(l,Nxx)]])
    def __init__(self,cfg,time):
        self.time=time;n=cfg["nodes"];b=cfg["gap"]
        self.Z=self.waist_data(cfg,time,np.arange(n))
        X=self.Z[0,0]
        self.X=X[:n//4+1]
        self.k=(np.fft.rfftfreq(n)*n*W)[:,None]
        self.f=f=np.fft.rfft(self.Z[0],axis=1)
        # Enforce the exact two axial reflections for the waist series.
        f[:,::2,:2]=0.
        f[:,:,0]=f[:,:,0].real;f[:,:,1]=1j*f[:,:,1].imag
        f[:,:,2]=0.;f[1,0,2]=n
        self.s=(cfg['filter']*self.k)**2
        self.f[2]+=self.s*f[0]

    def physical(self,ix):
        return self.waist_data(self.cfg,self.time,ix)
    def sample(self,f,ix):
        # ix can include both signs of a fractional lattice shift. Axial
        # projection removes the Nyquist coefficient before differentiation.
        n=self.n;idx=np.rint(ix).astype(int);delta=ix-idx
        if np.max(abs(delta))<1.e-14:
            return np.fft.irfft(f,n,axis=1)[:,idx%n,:]
        out=np.empty((len(f),len(ix),f.shape[2]))
        left=np.ones(len(ix),bool)
        while np.any(left):
            anchor=delta[np.flatnonzero(left)[0]]
            q=left&(abs(delta-anchor)<2.e-12)
            weight=np.exp((2j*np.pi/n)*anchor*np.arange(n//2+1))[:,None]
            out[:,q,:]=np.fft.irfft(f*weight,n,axis=1)[:,idx[q]%n,:]
            left[q]=False
        return out
    def tail(self,ix):
        f=self.f.copy();f[2]-=self.s*f[0]
        k=self.k
        z=self.physical(ix)
        for i in range(3):
            z[i]-=self.sample(f*(1j*k)**i,ix)
        return z
    def basis(self,y,ix):
        res=self.tail(ix)
        cutoff=self.cfg["literal"]
        L=self.cfg["scale"]
        k=self.k
        d=y[:,None,None]
        Z=(L**2*self.s)[None,:,:]
        pos=np.exp(-.5*Z*d*d)
        ein=[pos,-Z*d*pos,Z*(Z*d*d-1)*pos]
        n=len(y)*len(ix)
        Q=np.zeros((6,n,3));P=np.zeros((6,n,3,3))
        x=ix*8./self.n
        theta=x*np.pi/4
        for j in range(3):
            L0=piece(y,0,j)
            L1=piece(y,1,j)*L
            L2=piece(y,2,j)*L**2
            vals=L0[:,None,None]*self.f[0]+L1[:,None,None]*self.f[1]+L2[:,None,None]*self.f[2]
            if j==0:buf=vals;fft=vals*ein[0]
            elif j==1:buf1=vals;fft=vals*ein[0]+buf*ein[1]
            else:fft=vals*ein[0]+2*buf1*ein[1]+buf*ein[2]
            r0=(-1)**j*piece(1-y,0,j)
            r1=(-1)**j*piece(1-y,1,j)*L
            r2=-(-1)**j*piece(1-y,2,j)*L*L
            for i in range(3-j):
                z={(0,0):0,(1,0):1,(0,1):2,(2,0):3,(1,1):4,(0,2):5}[i,j]
                Q[z]=self.sample(fft*(1j*k)**i,ix).reshape(n,3)
                chi=piece(np.minimum(y/cutoff,1.),0,j)/cutoff**j
                correction=chi[:,None,None]*res[i,0]+(chi*L*y)[:,None,None]*res[i,1]+(.5*chi*(L*y)**2)[:,None,None]*res[i,2]
                if j>0:
                    f0=piece(np.minimum(y/cutoff,1.),0,j-1)/cutoff**(j-1)
                    correction+=(j*L*f0)[:,None,None]*res[i,1]+(j*L*L*y*f0)[:,None,None]*res[i,2]
                    if j==2:
                        correction+=(L*L*piece(np.minimum(y/cutoff,1.),0))[:,None,None]*res[i,2]
                Q[z]+=correction.reshape(n,3)
                W=np.pi/4
                Q[z,:,0]+=np.outer(r1,W**i*np.cos(theta+i*np.pi/2)).ravel()
                Q[z,:,1]+=np.outer(r1,W**i*np.sin(theta+i*np.pi/2)).ravel()
                if i==0:P[z,:,2,0]=r0.repeat(len(ix))
                cs=(2*W)**i*np.cos(2*theta+i*np.pi/2)
                P[z,:,2,1]=.5*np.outer(r2,(i==0)+cs).ravel()
                P[z,:,2,2]=.5*np.outer(r2,(i==0)-cs).ravel()
        return Q,P

class ContinuousWhole(Base):
    def __init__(self,cfg,t,y,idx,jac):
        n=cfg["nodes"];L=cfg["scale"]
        cache=cap.sh.cache;seeds=cap.sh.seeds
        if t not in cache:cache[t]=ContinuousRim(cfg,t)
        r=self.rim=cache[t]
        self.n=len(y)*len(idx);self.jac=jac;self.t=t;self.y=y;self.ix=idx
        self.cfg=dict(cfg,metric=1.,excess=0.,initial=t==0.)
        # idx marks the *same* material longitude in each placement.
        shifted=(idx+t*n/4)%n
        loc=shifted%(n//2)
        folded=np.minimum(loc,n//2-loc)
        base=cap.sh.Grid(r,cfg,y,folded,False)
        q=(1-t)*seeds[0]+t*seeds[-1]
        q[3:base.nu]=seeds[0,3:base.nu]
        Y,J,D=base.jets(q)
        f=np.where(shifted>=n//2,-1.,1.)
        g=np.where(loc>n//4,-1.,1.)
        flips=np.tile(np.c_[f*g,f,np.ones(len(f))],(len(y),1))
        rev=np.tile(g,len(y))[:,None]
        self.P=base.P.copy()
        for i,order in enumerate([0,1,0,2,1,0]):
            sign=flips*(rev if order==1 else 1.)
            Y[i]*=sign
            self.P[i]*=sign[:,:,None]
        self.pole=q[:3]
        self.Q=Y-self.P@self.pole
        self.nu=3;self.k=0
        self.B=np.zeros((len(y),0))
        self.BB=sp.csr_matrix((self.n,0))
        self.J0=J[::len(idx)];self.D0=D[::len(idx)]
        R=np.array(cfg["radial"])
        basis=BSpline(np.r_[[0.]*5,R,[1.]*5],np.eye(len(R)+4)[:,3:-3],5)
        B=[sp.csr_matrix(basis(y,j)) for j in range(3)]
        self.ops=[];self.sizes=[]
        angles=idx*(8./n)+2*t
        for ell in range(3):
            A=cap.sh.basis_at(angles,cfg["full"],-1. if ell<2 else 1.)
            ops=[]
            for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
                H=sp.kron(B[j],A[i],format="csr")
                if ell==2:
                    # Release mixed quadratic data at the pole as well.
                    p=-.5*L**2*(-1)**j*piece(1-y,2,j)
                    h=(2*W)**i*np.sin(2*W*angles+i*np.pi/2)
                    H=sp.hstack([H,sp.csr_matrix(np.outer(p,h).reshape(-1,1))],format="csr")
                ops.append(H)
            self.ops.append(ops);self.sizes.append(ops[0].shape[1])
        self.total=3+sum(self.sizes)


def offgrid_derivatives(cfg,t,values):
    n=cfg["nodes"]
    phi=np.array([.063,.312,.658,.957,1.28,2.31,3.456])
    y=np.array([.000691,.00236,.01671,.214,.584,.773,.956])
    def val(a,v):
        g=cap.Whole(cfg,t,v,a*n/8,False)
        return g.jets(values)[0]
    Y=val(phi,y)
    tests=[]
    for eps in [3.e-6,1.e-6,3.e-7]:
        Dx=(val(phi+eps,y)-val(phi-eps,y))/(2*eps)
        Dy=(val(phi,y+eps)-val(phi,y-eps))/(2*eps)
        tests.append([float(np.max(abs(Dx[:3]-Y[[1,3,4]]))),
            float(np.max(abs(Dy[:3]-Y[[2,4,5]])))])
    # The formulas retain the actual analytic waist, second jet and common
    # winding at the *unrounded* material phase.
    D=val(phi,np.array([0.]))
    rim=cap.sh.cache[t]
    wanted=rim.physical((phi*n/8+t*n/4)%n)
    expected=np.stack([wanted[0,0],wanted[1,0],wanted[0,1]*cfg["scale"],wanted[2,0],
        wanted[1,1]*cfg["scale"],wanted[0,2]*cfg["scale"]**2])
    err=float(np.max(abs(D-expected)))
    log("FRACTIONAL_TENSOR_SITE",tests=tests,waist=err,time=float(t))
    if min(max(q) for q in tests)>5.e-5 or err>2.e-8:raise ValueError("physical off-lattice jets")

def time_lift(cfg,old,X):
    ts=np.array(cfg["time_controls"])
    before=CubicSpline(old,X,axis=0)
    Z=before(ts);after=CubicSpline(ts,Z,axis=0)
    v=np.linspace(0.,1.,271)
    q=[float(np.max(abs(before(v,j)-after(v,j)))) for j in [0,1,2]]
    log("TEMPORAL_LIFT",sites=ts.tolist(),maximum=q)
    if max(q)>1.e-7:raise ValueError("time inclusion")
    return Z,ts

class ShapeWaist(ContinuousWhole):
    def __init__(self,cfg,t,y,idx,jac):
        super().__init__(cfg,t,y,idx,jac)
        n=cfg["nodes"];L=cfg["scale"]
        a,rho,ap,app=self.rim.waist_data(cfg,t,(idx+t*n/4)%n,True)
        self.rho=rho
        self.delta=self.contributions(cfg,t,y,a,rho,ap,app)
        self.nw=self.delta.shape[-1];self.total+=self.nw

    def contributions(self,cfg,t,y,a,rho,ap,app):
        # A zero-mean support variation with double zeros at all four
        # axis normals, parametrized by the old Gauss angle.
        h=[]
        for j,b in cfg["waist_terms"]:
            def d(k):
                def c(r):
                    return r**k*np.cos(r*a+(k-b)*np.pi/2)
                return (c(j)-.5*c(j+4)-.5*c(j-4))/(1+(j+4)**2)
            h.append(np.stack([d(k) for k in range(5)]))
        p,p1,p2,p3,p4=np.stack(h,axis=-1)
        v=p+p2;u=p1+p3;w=p2+p4
        self.turn=v
        A=ap[:,None];B=app[:,None]
        e=np.exp(1j*a)[:,None]
        f0=e*(p+1j*p1)
        f1=1j*e*v*A
        f2=e*((1j*u-v)*A**2+1j*v*B)
        K=cfg["start_K"]
        g0=-K*e*v
        g1=-K*e*(u+1j*v)*A
        g2=-K*e*((w+2j*u-v)*A**2+(u+1j*v)*B)
        cutoff=cfg["collar"]
        out=[]
        for i,d in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
            a0=piece(np.minimum(y/cutoff,1.),0,d)/cutoff**d
            a2=piece(np.minimum(y/cutoff,1.),2,d)*cutoff**(2-d)*cfg["scale"]**2
            b0=(f0,f1,f2)[i];b2=(g0,g1,g2)[i]
            Z=a0[:,None,None]*b0[None,:,:]+a2[:,None,None]*b2[None,:,:]
            out.append(Z.reshape(-1,len(cfg["waist_terms"])))
        return np.stack(out)

    def split(self,x):
        k=self.nw
        return np.r_[x[:-k-1],x[-1]],x[-k-1:-1]

    def jets(self,x):
        z,q=self.split(x)
        v=self.turn@q+self.rho
        if np.min(v)<.205 or np.max(v)>10:raise ValueError("waist curve")
        Y,J,D=super().jets(z)
        delta=np.einsum("ijk,k->ij",self.delta,q)
        Y[:,:,0]+=delta.real;Y[:,:,1]+=delta.imag
        return Y,J,D

    def assemble(self,coeff,dJ,dD):
        A=super().assemble(coeff,dJ,dD)
        extra=np.zeros((self.n,self.nw))
        for i,T in coeff.items():
            u=self.delta[i]
            extra+=T[:,0,None]*u.real+T[:,1,None]*u.imag
        return sp.hstack([A[:,:-1],sp.csr_matrix(extra),A[:,[-1]]],format="csr")

    def speed(self,x):
        _,q=self.split(x)
        return W*self.rim.C*(1+(self.turn@q)/self.rho)

class Polar:
    def __init__(self,*args,**kw):self.inner=ShapeWaist(*args,**kw)
    def __getattr__(self,k):return getattr(self.inner,k)
    def jets(self,x):return self.inner.jets(transform(x))
    def evaluate(self,x,jac=False,info=False,points=False):
        if jac:
            u,D=transform(x,True)
            f,A=self.inner.evaluate(u,True,info,points)
            return f,A@D
        return self.inner.evaluate(transform(x),False,info,points)
    def physical(self,x,jac):
        if jac:
            u,D=transform(x,True)
            f,A=self.inner.physical(u,True)
            return f,A@D
        return self.inner.physical(transform(x),False)
cap.Whole=Polar

def polynomials(X,Y,degree):
    # Real and imaginary Zernike tests on the disk. Include the constant.
    from scipy.special import eval_jacobi
    r=X**2+Y**2;z=X+1j*Y
    V=[];Dx=[];Dy=[];keys=[]
    for m in range(0,degree+1,2):
        for j in range((degree-m)//2+1):
            n=m+2*j
            scale=np.sqrt((1+(m>0))*(1+n))
            p=scale*eval_jacobi(j,0,m,2*r-1)
            dp=scale*(j+m+1)*eval_jacobi(j-1,1,m+1,2*r-1) if j else 0*r
            mon=z**m;der=m*z**(m-1) if m else 0*z
            for part,f in enumerate([np.real,np.imag] if m else [np.real]):
                V.append(p*f(mon))
                Dx.append(p*f(der)+2*X*dp*f(mon))
                Dy.append(p*f(1j*der)+2*Y*dp*f(mon))
                keys.append((m,n,part))
    return np.array(V).T,np.array(Dx).T,np.array(Dy).T,keys

def tensor(A,B):
    return sp.kron(A,B,format="csr")
def mult(A,x):
    return A.multiply(x[:,None]).tocsr()

def pulled_connection(Y,s,sx,sy,px,py,sxx,sxy,syy,pxx,pxy,pyy):
    # The input first derivatives here are in the raw parameter plane.
    # Write D=[H,T;0,B] for the physical coframe from the first tangent.
    # The polar factor of D times inv(d(s,theta)) has angle arg Z.
    U,V=Y[1],Y[2]
    dot=lambda a,b:np.sum(a*b,axis=1)
    H=np.sqrt(dot(U,U))
    e=U/H[:,None]
    T=dot(e,V)
    f=V-T[:,None]*e
    B=np.sqrt(dot(f,f));f/=B[:,None]
    j=sx*py-sy*px
    Z=(H*py-T*px+B*sx)+1j*(-B*px+H*sy-T*sx)
    def at(dx,dy,a,b,c,d,ds,dt):
        rot=dot(dx,f)/H
        h=dot(dx,e)
        t=dot(dy,e)+B*rot
        k=dot(dy,f)-T*rot
        Dj=a*py+sx*d-b*px-sy*c
        real=h*py+H*d-t*px-T*c+k*sx+B*a
        imag=-k*px-B*c+h*sy+H*b-t*sx-T*a
        spin=rot+np.imag((real+1j*imag)/Z)-dt
        dscale=.5*(h/H+k/B-Dj/j)-ds
        return dscale,spin
    ux,wx=at(Y[3],Y[4],sxx,sxy,pxx,pxy,sx,px)
    uy,wy=at(Y[4],Y[5],sxy,syy,pxy,pyy,sy,py)
    def dual(x,y):return (py*x-px*y)/j,(sx*y-sy*x)/j
    us,ut=dual(ux,uy)
    Ex=wx+ut*sx-us*px
    Ey=wy+ut*sy-us*py
    Es,Et=dual(Ex,Ey)
    return Ex,Ey,np.hypot(Es,Et)*np.exp(-s),np.hypot(us,ut)*np.exp(-s)

class Canonical:
    def __init__(self,cfg,angular,panels,order,degree,phase,split=1):
        self.cfg=cfg;self.degree=degree
        kn=np.union1d(cfg["knots"],cfg["radial"])
        kn=np.r_[np.ravel(kn[:-1,None]+np.outer(np.diff(kn),np.arange(split)/split)),1.]
        q,w=np.polynomial.legendre.leggauss(order)
        y=self.y=np.ravel(kn[:-1,None]+np.outer(np.diff(kn),.5*(1+q)))
        self.w=np.repeat(np.outer(np.diff(kn),.5*w).ravel(),panels)*8/panels
        nodes=cfg["nodes"]
        assert nodes%(2*panels)==0
        ix=self.idx=np.arange(panels)*(nodes//(2*panels))+phase
        assert ix.max()<nodes//2 and ix.min()>=0
        xx=ix*8./nodes
        self.rad=np.repeat(1-y,panels)
        self.phase=np.tile(W*xx,len(y))
        all_r=BSpline(np.r_[[0.]*5,kn,[1.]*5],np.eye(len(kn)+4),5)
        A,D,D2=cap.sh.basis_at(xx,angular,1.)
        R=sp.csr_matrix(all_r(y))
        Ry=sp.csr_matrix(all_r(y,1))
        # Logarithm correction with zero trace and a single free pole value.
        # Periodic real angle correction modulo a constant, removed at the pole.
        # Homogeneous log corrections vanish with their second derivative
        # at y=0. Add a scalar function with second derivative one to
        # cancel the -1 from log(1-y). Both angular corrections vanish
        # with their first derivatives at the pole (modulo a constant).
        d2=all_r(0.,2)
        def blocks(C,Q):
            free=sp.hstack([C[:,[1]]-(d2[1]/d2[2])*C[:,[2]],C[:,3:-2]],format="csr")
            left=tensor(free,Q)
            const=sp.csr_matrix(np.ones((panels,1)) if Q is A else np.zeros((panels,1)))
            S=sp.hstack([left,tensor(C[:,[-2]]+C[:,[-1]],const)],format="csr")
            regular=sp.hstack([C[:,[0]]+C[:,[1]],C[:,2:-2]],format="csr")
            T=tensor(regular,Q)
            S.eliminate_zeros();T.eliminate_zeros()
            return S,T
        self.s0=np.repeat(.5*y**2*(1-y)**3,panels)
        self.ds0=np.repeat(y*(1-y)**3-1.5*y**2*(1-y)**2,panels)
        self.B,self.H=blocks(R,A)
        self.Bx,self.Hx=blocks(R,D)
        self.By,self.Hy=blocks(Ry,A)
        self.Bxx,self.Hxx=blocks(R,D2)
        self.Bxy,self.Hxy=blocks(Ry,D)
        self.Byy,self.Hyy=blocks(sp.csr_matrix(all_r(y,2)),A)
        self.dds0=np.repeat((1-y)**3-6*y*(1-y)**2+3*y*y*(1-y),panels)
        self.anchor=np.zeros(self.H.shape[1])
        self.anchor[:angular]=cap.sh.basis_at(np.array([0.]),angular,1.)[0].toarray()[0]
        self.bd=D;self.width=angular
    def observe(self,t,x,jac=False,info=False):
        G=cap.Whole(self.cfg,t,self.y,self.idx,jac)
        if jac:
            G.inner.cfg["probe"]=True
            _,B=G.evaluate(x,True)
            GP=B[:3*G.n]
        Y,J,D=G.jets(x);waist_speed=G.inner.speed(x)
        del G
        E=Y[1]/J[:,None];F=Y[2]/D[:,None]
        a=np.sum(E*E,axis=1);b=np.sum(E*F,axis=1);c=np.sum(F*F,axis=1)
        det=a*c-b*b
        if det.min()<.2:raise ValueError("chart immersion")
        A=np.sqrt(det);area=self.w*J*D*A
        W0=self.w*J*D;M=W0/A
        zero=np.zeros(len(J))
        def solve(L,R,g,h):
            L=mult(L,1/J);R=mult(R,1/D)
            T=mult(L,c*M)-mult(R,b*M)
            V=mult(R,a*M)-mult(L,b*M)
            K=(L.T@T+R.T@V).tocsc()
            lu=sp.linalg.splu(((K+K.T)*.5).tocsc(),permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0.)
            # Subtract the flat-pole singular fluxes analytically. They
            # vanish under the respective test constraints, modulo the
            # prescribed logarithmic source at the pole.
            f=M*(c*g-b*h)
            p=M*(a*h-b*g)
            if g is zero:p=p+W0*W/J
            else:f=f-W0/(self.rad*D)
            z=lu.solve(-(L.T@f+R.T@p))
            return z,L@z+g,R@z+h,L,R,lu
        V,sx,sy,L1,R1,A1=solve(self.Bx,self.By,zero,(-1/self.rad+self.ds0)/D)
        P,tx,ty,L2,R2,A2=solve(self.Hx,self.Hy,W/J,zero)
        s=np.log(self.rad)+self.s0+self.B@V
        theta=self.phase+self.H@P-self.anchor@P
        jac0=sx*ty-sy*tx
        if np.min(jac0)<=0:raise ValueError("conformal orientation")
        disk=np.exp(2*s)*jac0
        logu=.5*np.log(A/disk)
        z=np.exp(s+1j*theta)
        values,dx,dy,keys=polynomials(z.real,z.imag,self.degree)
        w=W0*disk/np.pi
        v=(w*logu)@values
        if info:
            N=np.cross(E,F)/A[:,None]
            by=lambda a:np.sum(N*a,axis=1)
            p,q,r=by(Y[3])/J**2,by(Y[4])/(J*D),by(Y[5])/D**2
            curvature=(p*r-q*q)/det
            mean=(p*c-2*q*b+r*a)/(2*det)
            foc=self.cfg["R"]*(np.abs(mean)+np.sqrt(np.maximum(0.,mean**2-curvature)))
            mK=area*curvature
            bd=W+self.bd@P[:self.width]
            if np.min(bd)<=0:raise ValueError("clock on waist")
            base=np.mean(bd*np.log(waist_speed/bd))/W
            rawx=sx*J;rawy=sy*D;px=tx*J;py=ty*D
            sxx,pxx=self.Bxx@V,self.Hxx@P
            sxy,pxy=self.Bxy@V,self.Hxy@P
            syy=self.Byy@V+self.dds0-1/(self.rad*self.rad)
            pyy=self.Hyy@P
            Ex,Ey,size,scalegrad=pulled_connection(Y,s,rawx,rawy,px,py,sxx,sxy,syy,pxx,pxy,pyy)
            wdx=self.w*(rawx*Ey-rawy*Ex)
            wdt=self.w*(px*Ey-py*Ex)
            def moment(m,k,corrected):
                factor=z**m*np.exp(2*k*s)
                f=mK@factor
                if corrected:
                    f-=(m+2*k)*(wdx@factor)+1j*m*(wdt@factor)
                return f
            def harmonic(m,k,corrected):
                C=moment(m,k+1,corrected)
                num=((1+2*(k+1)/m)*moment(m,0,corrected) if m>0 else 2*np.pi)-C
                return num/(4*(k+1)*(k+1+m)*np.pi)
            def interpret(corrected):
                predicted=[]
                for m,n,part in keys:
                    h=(n-m)//2
                    f=sum((-1)**i*comb(n-i,i)*comb(n-2*i,h-i)*harmonic(m,h-i,corrected) for i in range(h+1))
                    val=np.sqrt((1+(m>0))*(1+n))*(f.imag if part else f.real)
                    predicted.append(val+(base if n==0 else 0.))
                return predicted
            predicted=interpret(False)
            corrected=interpret(True)
            # Residual and singular-value ratio in the full physical frame.
            u=tx+(a*sy-b*sx)/A
            v0=ty-(c*sx-b*sy)/A
            error=(c*u*u-2*b*u*v0+a*v0*v0)/A
            delta=2*np.arcsinh(.5*np.sqrt(np.maximum(0.,error/jac0)))
            zeta=np.unravel_index(np.argmax(delta),(len(self.y),len(self.idx)))
            ii,jj=divmod(int(np.argmax(foc)),len(self.idx))
            X=Y[0];inner=X-self.cfg["R"]*N
            score=np.sum(inner*N*[1.,1.,self.cfg["vertical_weight"]],axis=1)
            self.last=(s,theta,logu,delta,w)
            return dict(clock=float(t),density_bound=float(np.max(abs(curvature)*np.exp(2*logu))),direct=v.tolist(),from_K=predicted,keys=keys,
                spin=float(size.max()),spin_rms=float(np.sqrt(w@(size**2))),scalegrad=float(scalegrad.max()),
                corrected=corrected,corrected_error=float(np.max(abs(v-corrected))),change=float(np.max(np.abs(np.array(predicted)-corrected))),
                check=float(np.max(np.abs(v-predicted))),total_K=float(np.sum(mK)),
                mass=float(np.sum(np.abs(mK))),outer_mean=float(base),
                jac=float(jac0.min()),flat=float(w.sum()),scale=[float(np.min(logu)),float(np.max(logu))],
                residual=np.sqrt(np.sum(W0*error)),conformal=float(np.max(delta)),
                point=[float(self.y[zeta[0]]),float(self.idx[zeta[1]]*8/self.cfg["nodes"])],
                focal_xy=[float(self.y[ii]),float(self.idx[jj]*8/self.cfg['nodes'])],
                focal=float(foc.max()),radius=float(np.max(np.linalg.norm(X,axis=1))),support=float(score.min()),
                time_angular=float(np.min(bd)),area=float(area.sum()))
        if not jac:return v
        # Implicit Green and conjugate responses. The two singular flux
        # subtractions only involve the fixed diagonal scaling J,D.
        h=np.stack([c,-np.sqrt(2)*b,a])/(2*det)
        grad=h[:,:,None]*(.5*w[:,None]*values)[None,:,:]
        us=z.real[:,None]*dx+z.imag[:,None]*dy
        ut=z.real[:,None]*dy-z.imag[:,None]*dx
        n0=(w*logu)[:,None]
        l0=(w*(logu-.5))[:,None]*values
        h0=l0/jac0[:,None]
        load_s=(self.B.T@(n0*us+2*l0)+L1.T@(h0*ty[:,None])-R1.T@(h0*tx[:,None]))
        load_t=(self.H.T@(n0*ut)-self.anchor[:,None]*np.sum(n0*ut,axis=0)
                +R2.T@(h0*sx[:,None])-L2.T@(h0*sy[:,None]))
        def adjoint(K,L,R,g,p,load):
            q=K.solve(np.asarray(load))
            e=(L@q);f=(R@q)
            H=M[:,None]*(e*(c*g-b*p)[:,None]+f*(a*p-b*g)[:,None])
            return h[:,:,None]*H[None,:,:]-M[None,:,None]*np.stack(
                [f*p[:,None],-(e*p[:,None]+f*g[:,None])/np.sqrt(2),e*g[:,None]])
        grad+=adjoint(A1,L1,R1,sx,sy,load_s)
        grad+=adjoint(A2,L2,R2,tx,ty,load_t)
        return v,(GP.T@grad.reshape(3*len(J),-1)).T


class Frozen:
    def __init__(self,cfg):
        self.m=cfg["number"]
        t=np.r_[[0.]*5,cfg["radii"],[1.]*5]
        self.B=BSpline(t,np.eye(len(t)-6),5)
        self.n=len(t)-6
        self.count=self.n-2+2*(self.n-3)+2*(self.m-1)*(self.n-4)

    def basis(self,s,theta,derivative=False):
        r=np.exp(s)
        F=2*np.arange(1,self.m+1)
        A=theta[:,None]*F[None,:]
        trig=np.stack([np.cos(A),np.sin(A)],axis=2)
        turn=np.stack([-np.sin(A),np.cos(A)],axis=2)*F[None,:,None]
        def form(C,T,scalar):
            Q=np.column_stack([C[:,3:-2],C[:,-2]+C[:,-1]])
            mat=Q[:,:,None]*T[:,None,1:].reshape(len(r),1,-1)
            c0=C[:,0]+C[:,1]
            c2=C[:,2]
            n0=(np.column_stack([c0,c2,Q]) if scalar else np.zeros((len(r),self.n-2)))
            m2=np.column_stack([c2,Q])[:,:,None]*T[:,None,0]
            return np.hstack([n0,m2.reshape(len(r),-1),mat.reshape(len(r),-1)])
        B=self.B(r)
        X=form(B,trig,True)
        if derivative:
            return X,form(self.B(r,1)*r[:,None],trig,True),form(B,turn,False)
        return X

    def join(self,charts,cfg):
        H=np.zeros((self.count,self.count));g=np.zeros(self.count)
        for row in charts:
            s,theta,logu,delta,weights=row
            y=logu-.5*(1-np.exp(2*s))
            for k in range(0,len(s),4096):
                j=slice(k,k+4096)
                X=self.basis(s[j],theta[j])
                H+=X.T@(X*weights[j,None])
                g+=X.T@(y[j]*weights[j])
        ridge=float(np.max(np.diag(H)))*cfg["ridge"]
        b=np.linalg.solve(H+np.eye(len(H))*ridge,g)
        log("FROZEN_SOLVE",dim=len(b),regularizer=ridge,
            range=np.linalg.eigvalsh(H)[[0,-1]].tolist())
        return b

    def inspect(self,row,b):
        s,theta,u,delta,weights=row
        predicted=.5*(1-np.exp(2*s))
        for k in range(0,len(s),4096):
            j=slice(k,k+4096)
            predicted[j]+=self.basis(s[j],theta[j])@b
        ell=2*(u-predicted)
        upper=np.expm1(ell+delta);lower=-np.expm1(ell-delta)
        error=np.maximum(upper,lower)
        i=error.argmax()
        return dict(peak=float(error[i]),maximum=float(upper.max()),minimum=float(lower.max()),
            pos=[float(np.exp(s[i])),float(theta[i]),float(ell[i]),float(delta[i])],
            scalar=float(np.max(abs(ell))),distort=float(np.max(delta)),
            norm=float(np.sqrt(weights@(error**2))))

def relative_gate(table):
    first=table[0]
    def price(eps,a,b,identity=False):
        lam=(1+eps)/(1-eps)
        d=eps**2/(1-eps**2)
        eta=2*d/(1+np.sqrt(1-2*d))
        B=max(1.,np.sqrt(lam)*np.exp(b["scale"][1]-a["scale"][0]))
        factor=np.log(B)/(1.-1./B) if B>1. else 1.
        L=4*b["density_bound"]
        if identity:return .5*np.log(lam)+(factor+L)*np.sqrt(d)
        return .5*np.log(lam)+factor*np.sqrt(3*d+eta**2)+L*(np.sqrt(d+.5*eta**2)+np.sqrt(d))

    keys=first["keys"]
    freqs=np.array([j[0] for j in keys if j[-1]==0])
    M=32768
    def vector(obs):
        d={tuple(k):v for k,v in zip(keys,obs)}
        return np.array([v+1j*d.get((m,n,1),0.) for (m,n,l),v in d.items() if not l])
    def minimum(a,b):
        p=vector(a);q=vector(b)
        d0=np.linalg.norm(p-q)
        power=np.linalg.norm(abs(p)-abs(q))
        c=np.bincount(freqs,weights=(p*q.conj()).real,minlength=M)
        w=np.bincount(freqs,weights=(p*q.conj()).imag,minlength=M)
        cost=np.sum(abs(p)**2+abs(q)**2)-2*np.fft.fft(c+1j*w).real
        v=np.sqrt(max(0.,cost.min()))-np.pi/M*min(np.linalg.norm(freqs*q),np.linalg.norm(freqs*p))
        return float(d0),float(max(v,power))
    rows=[]
    for b in table[1:]:
        a=first
        same,any_angle=minimum(a["direct"],b["direct"])
        sK,aK=minimum(a["from_K"],b["from_K"])
        def bound(y,fixed):
            lo=0.;hi=.5
            for _ in range(57):
                t=.5*(lo+hi)
                if y>min(price(t,a,b,fixed),price(t,b,a,fixed)):lo=t
                else:hi=t
            return lo
        rows.append(dict(time=b["clock"],full=same,rotated=any_angle,K_full=sK,K_rotated=aK,
            identity=bound(same,True),necessary=bound(any_angle,False),
            forecast=min(price(1.e-6,a,b),price(1.e-6,b,a))))
    return rows

def calibrate(cfg,times,X,profile,grid,label,out,beta=None):
    chart=Canonical(cfg,**profile)
    form=Frozen(cfg["target"])
    rows=[];data=[];res=[]
    for t,u in zip(grid,CubicSpline(times,X,axis=0)(grid)):
        row=chart.observe(float(t),u,info=True)
        rows.append(row);data.append(chart.last)
    if beta is None:beta=form.join(data,cfg)
    for row,fields in zip(rows,data):
        res.append(dict(t=row["clock"],**form.inspect(fields,beta)))
    low=relative_gate(rows)
    all_path=out/(label+".json")
    all_path.write_text(json.dumps(dict(physical=rows,static=res,necessary=low)))
    log("CANONICAL_COMMON",grid=label,clocks=len(grid),maxima=max(res,key=lambda r:r["peak"]),
        last=res[-1],scalar=max(v["scalar"] for v in res),angle=max(v["distort"] for v in res),
        physical=max(r["focal"] for r in rows),margin=min(r["support"] for r in rows),radius=rows[0]["radius"],
        required=max(low,key=lambda r:r["necessary"]),pointwise=max(low,key=lambda r:r["identity"]),
        mass=max(r["density_bound"] for r in rows),
        methods=max(r["check"] for r in rows),spin=max(r["spin"] for r in rows),velocity=max(r["scalegrad"] for r in rows),
        corrected=max(r["corrected_error"] for r in rows),change=max(r["change"] for r in rows),sha=hashlib.sha256(all_path.read_bytes()).hexdigest())
    return beta

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    cfg.update(cfg["schedule"][-1])
    p=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(p,allow_pickle=False)
    cap.sh.seeds=data["seed"]
    X=data["X"];times=data["times"]
    assert data["free_pole"] and int(data["mixed_factor"])==2
    if "shape_waist" not in data:
        X=np.column_stack([X[:,:-1],np.zeros((len(X),len(cfg["waist_terms"]))),X[:,-1]])
    beta=calibrate(cfg,times,X,cfg["defining"],np.arange(9)/8,"fitted",out)
    path=out/"frozen-log-metric.npz"
    np.savez_compressed(path,field=beta,X=X,seed=cap.sh.seeds,times=times,
        K=X[0,-1],free_pole=True,mixed_factor=2,shape_waist=True)
    log("FROZEN_FILE",sha=hashlib.sha256(path.read_bytes()).hexdigest())
    for label,p,grid in [("new",cfg["second_chart"],np.arange(17)/16),
                         ("tight",cfg["third_chart"],np.array(cfg["tight_times"]))]:
        calibrate(cfg,times,X,p,grid,label,out,beta)
if __name__=="__main__":main()
