"""Physical Newton steps with the true relative log eigenvalues including both moving chart solves and a nonradial comparison metric."""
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

def extra_modes(j,b,k,beta,t):
    # For b=2,3 use profiles which need to preserve just one
    # pair of material marks at t=0 and t=1. For j=4 the
    # profile vanishes identically at both ends of the path.
    def tr(m):return m**k*np.cos(m*beta+(k-(b-2))*np.pi/2)
    if j==2:return (tr(2)-np.cos(np.pi*t)*(1. if b==2 else .5)*tr(4))/17
    return np.sin(np.pi*t)*tr(4)/17

class ShapeWaist(ContinuousWhole):
    def __init__(self,cfg,t,y,idx,jac):
        super().__init__(cfg,t,y,idx,jac)
        n=cfg["nodes"];L=cfg["scale"]
        a,rho,ap,app=self.rim.waist_data(cfg,t,(idx+t*n/4)%n,True)
        self.rho=rho
        self.delta=self.contributions(cfg,t,y,a,rho,ap,app)
        self.nw=self.delta.shape[-1];self.total+=self.nw

    def contributions(self,cfg,t,y,a,rho,ap,app):
        # A zero-mean support variation with protected end marks, parametrized by the old Gauss angle.
        h=[]
        for j,b in cfg["waist_terms"]:
            def d(k):
                if b>=2:return extra_modes(j,b,k,a,t)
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
        A,D,_=cap.sh.basis_at(xx,angular,1.)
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
        self.outer_green=all_r(0.,1)[1]*A
        self.anchor=np.zeros(self.H.shape[1])
        self.anchor[:angular]=cap.sh.basis_at(np.array([0.]),angular,1.)[0].toarray()[0]
        self.bd=D;self.width=angular;self.edge=A;self.bdangle=W*xx
    def edge_stats(self,V,P,waist_speed,field,coeff):
        L=self.cfg["scale"]
        rate=W+self.bd@P[:self.width]
        flux=1.-self.outer_green@V[:self.width]
        if min(rate.min(),flux.min())<=0:raise ValueError("seam orientation")
        theta0=self.bdangle+self.edge@P[:self.width]-self.anchor@P
        edgeB,_,edgeT=field.basis(np.zeros_like(rate),theta0,True)
        e1=2*(np.log(waist_speed/rate)-edgeB@coeff)
        e2=2*(np.log(L/flux)-edgeB@coeff)
        ep=2*(np.log(L)-V[-1]-.5-coeff[0])
        e=np.r_[e1,e2,ep]
        return (e,e1,e2,ep,waist_speed,theta0,flux,rate,edgeB,edgeT)

    def observe(self,t,x,jac=False,info=False,fit=None):
        G=cap.Whole(self.cfg,t,self.y,self.idx,jac)
        if jac:
            G.inner.cfg["probe"]=True
            _,B=G.evaluate(x,True)
            GP=B[:3*G.n]
        Y,J,D=G.jets(x);waist_speed=G.inner.speed(x)
        turn=G.inner.turn;nw=G.inner.nw;radius=G.inner.rho+turn@x[-1-nw:-1]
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
        if fit is not None:
            field,coeff=fit;cfg=self.cfg
            # Compute signed logarithms from the two singular values
            # of the map to the actual canonical disk.
            gs=c*sx-b*sy;ps=a*sy-b*sx;gt=c*tx-b*ty;pt=a*ty-b*tx
            h11=gs*sx+ps*sy
            h12=gs*tx+ps*ty
            h22=gt*tx+pt*ty
            ang=.5*np.arctan2(2*h12,h11-h22)
            top=.5*(h11+h22+np.hypot(h11-h22,2*h12))
            d=np.log(top/(A*jac0))
            if jac:
                h=np.stack([c,-np.sqrt(2)*b,a])/(2*det)
                n=len(a)
                D1=GP[:n];D2=GP[n:2*n];D3=GP[2*n:]
                HA=mult(D1,h[0])+mult(D2,h[1])+mult(D3,h[2])
                def response(L,R,lu,e,f):
                    col1=mult(D3,e)-mult(D2,f/np.sqrt(2.))-mult(HA,c*e-b*f)
                    col2=mult(D1,f)-mult(D2,e/np.sqrt(2.))-mult(HA,a*f-b*e)
                    rhs=L.T@mult(col1,M)+R.T@mult(col2,M)
                    return lu.solve(-rhs.toarray(order="F"))
                dr=response(L1,R1,A1,sx,sy)
                dc=response(L2,R2,A2,tx,ty)
                da=self.anchor@dc
            cost=0.;peak=0.
            if jac:
                nvar=GP.shape[1]+len(coeff)
                H0=np.zeros((nvar,nvar));G0=np.zeros(nvar)
            for start in range(0,len(s),1536):
                ix=slice(start,start+1536)
                r2=np.exp(2*s[ix])
                if jac:
                    B,BS,BT=field.basis(s[ix],theta[ix],True)
                else:
                    B=field.basis(s[ix],theta[ix])
                shift=2*logu[ix]-(1-r2)-2*(B@coeff)
                if jac:
                    vr=self.B[ix]@dr
                    vc=self.H[ix]@dc-da[None,:]
                    vsx=L1[ix]@dr;vsy=R1[ix]@dr
                    vtx=L2[ix]@dc;vty=R2[ix]@dc
                    col=lambda q:q[ix,None]
                    dj=(col(ty)*vsx-col(tx)*vsy+col(sx)*vty-col(sy)*vtx)/col(jac0)
                    dscale=HA[ix].toarray()-dj-2*((1-r2+BS@coeff)[:,None]*vr+(BT@coeff)[:,None]*vc)
                    u1=np.cos(ang[ix]);u2=np.sin(ang[ix])
                    g=sx[ix]*u1+tx[ix]*u2;p=sy[ix]*u1+ty[ix]*u2
                    beta=c[ix]*g-b[ix]*p;gamma=a[ix]*p-b[ix]*g
                    term=mult(D1[ix],p*p)-mult(D2[ix],np.sqrt(2)*g*p)+mult(D3[ix],g*g)
                    v1=u1[:,None]*vsx+u2[:,None]*vtx
                    v2=u1[:,None]*vsy+u2[:,None]*vty
                    spec=(term.toarray()+2*beta[:,None]*v1+2*gamma[:,None]*v2)/col(top)-HA[ix].toarray()-dj
                for sign in [1,-1]:
                    e=shift+sign*d[ix]
                    peak=max(peak,float(np.max(abs(np.expm1(e)))))
                    z=np.abs(e)-cfg["limit_log"]
                    w1=cfg["base_log"]**2
                    w2=cfg["above_log"]**2
                    cost+=w1*(e@e)+w2*np.sum(np.maximum(0.,z)**2)
                    if jac:
                        force=w1*e+w2*np.sign(e)*np.maximum(0.,z)
                        half=w1+w2*(z>0)+cfg["move_log"]**2
                        S=np.hstack([dscale+sign*spec,-2*B])
                        G0+=S.T@force
                        Q=S*np.sqrt(half[:,None])
                        H0+=Q.T@Q
            # At the mirror the chart and the immersion are orthogonal
            # in x,y. At the pole both leading differentials are similarities.
            limit=self.edge_stats(V,P,waist_speed,field,coeff)
            e,e1,e2,ep,rho,theta0,flux,rate,edgeB,edgeT=limit
            peak=max(peak,float(np.max(abs(np.expm1(e)))))
            above=np.maximum(abs(e)-cfg["limit_log"],0.)
            weight=np.r_[np.full(2*len(rate),cfg["edge_mass"]),len(rate)*cfg["pole_mass"]]
            cost+=weight@(w1*e**2+w2*above**2)
            if jac:
                count=len(waist_speed)
                dl=np.zeros((count,dr.shape[1]))
                dl[:,-1-nw:-1]=turn/radius[:,None]
                dflux=-self.outer_green@dr[:self.width]
                dp=self.bd@dc[:self.width]
                dphi=self.edge@dc[:self.width]-da
                dm=(edgeT@coeff)[:,None]*dphi
                u=dl-dp/rate[:,None]-dm
                v=-dflux/flux[:,None]-dm
                pol=np.zeros(len(coeff));pol[0]=1.
                tangent=np.vstack([u,v,-dr[-1]])
                static=np.vstack([edgeB,edgeB,pol])
                S=2*np.hstack([tangent,-static])
                G0+=S.T@(weight*(w1*e+w2*np.sign(e)*above))
                Q=S*np.sqrt(weight*(w1+w2*(above>0)+cfg["move_log"]**2))[:,None]
                H0+=Q.T@Q
            if jac:return float(cost),peak,G0,H0
            return float(cost),peak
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
            flux=1.-self.outer_green@V[:self.width]
            if np.min(flux)<=0:raise ValueError("radial seam orientation")
            old_base=np.mean(bd*np.log(waist_speed/bd))/W
            base=.5*np.mean(bd*np.log(waist_speed*self.cfg["scale"]/(bd*flux)))/W
            def moment(m,k):return mK@(z**m*np.exp(2*k*s))
            def harmonic(m,k):
                C=moment(m,k+1)
                num=((1+2*(k+1)/m)*moment(m,0) if m>0 else 2*np.pi)-C
                return num/(4*(k+1)*(k+1+m)*np.pi)
            predicted=[]
            for m,n,part in keys:
                h=(n-m)//2
                f=sum((-1)**i*comb(n-i,i)*comb(n-2*i,h-i)*harmonic(m,h-i) for i in range(h+1))
                val=np.sqrt((1+(m>0))*(1+n))*(f.imag if part else f.real)
                predicted.append(val+(base if n==0 else 0.))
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
            self.edges=(V,P,waist_speed)
            return dict(clock=float(t),density_bound=float(np.max(abs(curvature)*np.exp(2*logu))),direct=v.tolist(),from_K=predicted,keys=keys,
                check=float(np.max(np.abs(v-predicted))),total_K=float(np.sum(mK)),
                mass=float(np.sum(np.abs(mK))),boundary_shift=float(base-old_base),seam_distortion=float(np.max(abs(np.log(waist_speed*flux/(bd*self.cfg["scale"]))))),outer_mean=float(base),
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
        if beta is not None:
            e,e1,e2,ep=chart.edge_stats(*chart.edges,form,beta)[:4]
            row["limits"]=[float(np.max(abs(np.expm1(z)))) for z in (e1,e2,ep)]
        rows.append(row);data.append(chart.last)
    if beta is None:beta=form.join(data,cfg)
    for row,fields in zip(rows,data):
        res.append(dict(t=row["clock"],**form.inspect(fields,beta)))
    low=relative_gate(rows)
    all_path=out/(label+".json")
    all_path.write_text(json.dumps(dict(physical=rows,static=res,necessary=low)))
    log("CANONICAL_COMMON",grid=label,clocks=len(grid),maxima=max(res,key=lambda r:r["peak"]),
        last=res[-1],scalar=max(v["scalar"] for v in res),angle=max(v["distort"] for v in res),
        worst_focal=max(([r["focal"],r["clock"]]+r["focal_xy"] for r in rows)),
        edge_peaks=np.max(np.array([r["limits"] for r in rows]),axis=0).tolist(),
        physical=max(r["focal"] for r in rows),margin=min(r["support"] for r in rows),radius=rows[0]["radius"],
        required=max(low,key=lambda r:r["necessary"]),pointwise=max(low,key=lambda r:r["identity"]),
        mass=max(r["density_bound"] for r in rows),
        methods=max(r["check"] for r in rows),sha=hashlib.sha256(all_path.read_bytes()).hexdigest())
    return beta

def waist_audit(cfg,X,times):
    probe=np.unique(np.r_[times,np.linspace(0,1,65)])
    profiles=CubicSpline(times,X,axis=0)(probe)
    n=cfg["nodes"]
    phi=np.arange(0,n//2,3)*8./n
    rows=[]
    for t,v in zip(probe,profiles):
        rim=ContinuousRim(cfg,t)
        # Audit in the old arclength variable, evaluating the angular
        # profile, normal and tangential derivatives at the same Gauss angle.
        arg=(phi+2*t)*n/8
        beta,rho,ap,app=rim.waist_data(cfg,t,arg,True)
        q=len(cfg["waist_terms"]);w=v[-1-q:-1]
        h=np.zeros(len(phi));f=h.copy();turn=h.copy()
        for weight,(j,b) in zip(w,cfg["waist_terms"]):
            def r(k):
                if b>=2:return extra_modes(j,b,k,beta,t)
                def tr(m):
                    return m**k*np.cos(m*beta+(k-b)*np.pi/2)
                return (tr(j)-.5*tr(j+4)-.5*tr(j-4))/(1+(j+4)**2)
            h+=weight*r(0);f+=weight*r(1);turn+=weight*(r(0)+r(2))
        rows.append([float((rho+turn).min()),float((rho+turn).max()),
                  float(np.max(np.hypot(h,f))),float(np.max(abs(turn)))])
    A=np.array(rows)
    # Actual field and jets at the two diameter witnesses and an
    # asymmetric clock, with derivatives of the support included.
    clock=[0.,np.sqrt(.2),1.]
    axes=[];gerr=[]
    for t,x in zip(clock,CubicSpline(times,X,axis=0)(clock)):
        idx=np.array([0,n//2,427.,1157.,2175.,3726.])
        g=cap.Whole(cfg,t,np.array([0.]),idx,False)
        Y=g.jets(x)[0]
        p=np.cross(Y[1],Y[2]);det=(p*p).sum(axis=1)
        a,b,c=[np.sum(p*Y[i],axis=1) for i in [3,4,5]]
        gerr.append(float(np.max(abs((a*c-b*b)/(det**2)-cfg["start_K"]))))
        axes.append(float(np.linalg.norm(Y[0,0]-Y[0,1])/2))
    log("WAIST_PHYSICAL",max_move=float(np.max(A[:,2])),max_turn=float(np.max(A[:,3])),
        min_radius=float(np.min(A[:,0])),max_radius=float(np.max(A[:,1])),
        witness=axes,delta=axes[0]-axes[-1],error=max(gerr))
    if abs(axes[0]-axes[-1]-.895)>1.e-10 or max(gerr)>2.e-9:
        raise ValueError("waist two-jet and witnesses")

def normal_basis(cfg,X,times):
    # Each free spline coefficient moves along the true normal at its
    # own Greville point on the continuous input. Transport its sign
    # through the half-turn of the horizontal coefficient pair.
    kn=cfg["radial"];m=cfg["full"]
    t=np.r_[[0.]*5,kn,[1.]*5]
    rho=np.array([t[j+1:j+6].mean() for j in range(3,len(t)-9)])
    assert len(rho)==len(kn)-2
    angle=4*np.arange(m)/m
    shifts=[]
    for time,x in zip(times,X):
        k=angle-2*time
        idx=(k%4)*cfg["nodes"]/8
        body=cap.Whole(cfg,float(time),rho,idx,False)
        Y=body.jets(x)[0]
        normal=np.cross(Y[1],Y[2])
        normal/=np.linalg.norm(normal,axis=1)[:,None]
        normal[:,:2]*=np.tile(np.where(k<0.,-1.,1.),len(rho))[:,None]
        Z=sp.vstack([sp.diags(v) for v in normal.T],format="csr")
        Q=sp.block_diag([sp.eye(3),Z,sp.eye(len(cfg["waist_terms"]))],format="csr")
        assert Q.shape[0]==len(x)-1
        shifts.append(Q)
    return shifts

class Support:
    def __init__(self,cfg,base,times):
        self.metric=Frozen(cfg['target'])
        self.cfg=cfg;self.X=base;self.times=times;self.D=normal_basis(cfg,base,times)
        self.nvar=1+len(times)*self.D[0].shape[1]
        self.forms={}
        self.grids={}
        self.chart=Canonical(cfg,**cfg["active_chart"])
        self.n=len(times)
        def direction(t):
            b=CubicSpline(times,np.eye(len(times)),axis=0)(t)
            q=sp.hstack([v*M for v,M in zip(b,self.D)],format="csr")
            self.forms[t]=sp.bmat([[sp.csr_matrix((q.shape[0],1)),q],
                [sp.csr_matrix([[1.]]),sp.csr_matrix((1,q.shape[1]))]],format="csr")
            self.forms[t].eliminate_zeros()
        knots=np.array(cfg["knots"])
        y=np.unique(np.r_[hits(knots,cfg["off"]),cfg["ys"]])
        n=cfg["nodes"]
        z=n/(2*cfg["angles"])
        idx=np.unique(np.r_[z*(np.arange(cfg["angles"])+cfg["offset"]),np.array(cfg["xs"])*n/8,0.,n/4])
        # One common fractional shift is applied by the physical Fourier
        # extension. Keep the uniform part on an integer lattice as well.
        idx=np.unique(np.rint(idx).astype(int))%(n//2)
        idx=np.unique(idx)
        self.N=len(cfg["clocks"])*len(idx)*len(y)
        for t in sorted(set(cfg["clocks"]+cfg["chart_clocks"])):
            direction(t)
            if t in cfg["clocks"]:
                self.grids[t]=cap.Whole(cfg,t,y,idx,True)
        self.base=CubicSpline(times,base,axis=0)
        self.active={};self.hot={t:([],np.empty(0,int)) for t in self.grids}
    def refresh(self,p,index):
        cfg=self.cfg;n=cfg["nodes"];cnt=cfg["focal_search"]
        raw=np.unique(np.r_[cfg["radial"],cfg["knots"]])
        y=hits(raw,[.023,.169,.351,.503,.672,.826,.982])
        ix=(np.arange(cnt)*(n//(2*cnt))+((index+1)*3)%(n//(2*cnt))).astype(int)
        high=[]
        for t in sorted(self.grids):
            x=self.base(t)+self.forms[t]@p[:self.nvar]-np.r_[np.zeros(self.X.shape[1]-1),self.X[0,-1]]
            g=cap.Whole(cfg,t,y,ix,False)
            Y,J,D=g.jets(x)
            U,V=Y[1],Y[2]
            dot=lambda a,b:np.sum(a*b,axis=1)
            a=dot(U,U);b=dot(U,V);c=dot(V,V)
            det=a*c-b*b;N=np.cross(U,V)/np.sqrt(det[:,None])
            h,k,l=[dot(N,Y[i]) for i in [3,4,5]]
            mean=(h*c-2*k*b+l*a)/(2*det)
            f=cfg["R"]*(np.abs(mean)+np.sqrt(np.maximum(0.,mean**2-(h*l-k*k)/det)))
            i,j=divmod(int(np.argmax(f)),cnt)
            high.append([float(f.max()),float(t),float(y[i]),float(8*ix[j]/n)])
            del g
            # Keep independent actual radial and angular maximizers to
            # attack between-grid focal peaks without an averaged penalty.
            FF=f.reshape(len(y),cnt)
            sy=y[np.argsort(FF.max(axis=1))[-cfg["hot_y"]:]]
            sx=ix[np.argsort(FF.max(axis=0))[-cfg["hot_x"]:]]
            old=self.hot[t]
            sy=np.unique(np.r_[sy,old[0]]);sx=np.unique(np.r_[sx,old[1]])
            self.hot[t]=(y[np.argsort(FF.max(axis=1))[-cfg["hot_y"]:]],ix[np.argsort(FF.max(axis=0))[-cfg["hot_x"]:]])
            self.active[t]=cap.Whole(cfg,t,sy,sx,True)
        log("FOCAL_EXCHANGE",iteration=index,worst=max(high),count=len(high),
            secondary=sorted(high,reverse=True)[1:4])

    def recover(self,p):
        X=self.X.copy()
        for i,(q,v) in enumerate(zip(self.D,p[1:self.nvar].reshape(len(X),-1))):
            X[i,:-1]+=q@v;X[i,-1]=p[0]
        return X
    def evaluate(self,p,jac=False):
        cfg=self.cfg;n=self.nvar+self.metric.count
        if jac:
            grad=np.zeros(n);H=np.zeros((n,n))
        cost=0.;peak=0.
        def vector(t):
            return self.base(t)+self.forms[t]@p[:self.nvar]-np.r_[np.zeros(self.X.shape[1]-1),self.X[0,-1]]
        for t,G in [*self.grids.items(),*self.active.items()]:
            r=G.physical(vector(t),jac)
            if jac:v,A=r
            else:v=r
            i=G.n*3
            # The diagonal material reference is only used for a trust
            # metric. No discrepancy against the old tensor is priced.
            f=v[i:]
            cost+=f@f
            if jac:
                T=self.forms[t]
                B=A[i:]
                grad[:self.nvar]+=T.T@(B.T@f)
                A0=A[:i]
                C=B.T@B+cfg["gauge"]**2*(A0.T@A0)
                H[:self.nvar,:self.nvar]+=(T.T@(C@T)).toarray()
        for t in cfg["chart_clocks"]:
            full=self.chart.observe(t,vector(t),jac,fit=(self.metric,p[self.nvar:]))
            val,test=full[:2]
            cost+=val;peak=max(peak,test)
            if not jac:continue
            gg,mm=full[2:]
            D=sp.block_diag([self.forms[t],sp.eye(self.metric.count)],format="csr")
            grad+=D.T@gg
            H+=D.T@(D.T@mm).T
        if not jac:return float(cost),peak
        return float(cost),peak,grad,H

def controlled(o,x):
    import time
    from scipy.linalg import cho_factor,cho_solve
    cfg=o.cfg;mu=cfg["mu"]
    start=time.monotonic()
    for j in range(cfg["steps"]):
        if j%cfg["exchange"]==0:o.refresh(x,j)
        c,w,g,H=o.evaluate(x,True)
        diag=np.maximum(np.diag(H),o.N*1.e-6)
        scale=np.sqrt(diag);ii=np.diag_indices(len(x))
        if j==0:
            v=np.random.default_rng(1625).normal(size=len(x))
            v/=np.linalg.norm(v)
            f=o.evaluate(x)[0]
            slopes=[]
            for h in [5.e-7,1.e-7]:
                slopes.append((o.evaluate(x+h*v)[0]-o.evaluate(x-h*v)[0])/(2*h))
            slope=2*g@v
            ob=min(abs(z-slope) for z in slopes)/max(abs(slope),1.)
            log("DIRECTIONAL_TEST",cost=c,plain=f,computed=float(slope),steps=slopes,error=ob,
                symmetry=float(np.max(abs(H-H.T))/np.max(abs(H))),maximum=w)
            if ob>.0002 or abs(f-c)>1.e-9*max(f,1.):raise ValueError("directional test failed")
        A=(H/scale[:,None])/scale[None,:];del H
        A=(A+A.T)*.5
        ok=False
        for trial in range(8):
            D=A.copy(order="F")
            D[ii]+=mu
            try:
                z=cho_solve(cho_factor(D,lower=True,check_finite=False,overwrite_a=True),
                    -g/scale,check_finite=False)
            except np.linalg.LinAlgError:
                mu=max(6*mu,1.e-6)
                continue
            d=z/scale
            linear=-g@d
            quadratic=linear-mu*(z@z)
            assert linear>0 and quadratic>-.000001*linear
            for i in range(10):
                step=.5**i
                try:v,peak=o.evaluate(x+step*d)
                except (ValueError,FloatingPointError,np.linalg.LinAlgError):continue
                pred=2*step*linear-step**2*quadratic
                rel=(c-v)/max(pred,1.e-20)
                if np.isfinite(v) and rel>.035:
                    factor=.45 if step==1 and rel>.63 else .75 if step>=.5 and rel>.45 else 1.4 if step>=.25 else 3.
                    # Keep spatial damping in the differential metrics. Use
                    # diagonal regularization only as a secondary safeguard.
                    mu=np.clip(mu*factor,1.e-8,max(.0015,mu))
                    x=x+step*d;ok=True
                    o.checkpoint(x,j+1,float(v),float(mu))
                    log("ACCEPT",iteration=j,peak=peak,cost=v,relative=float(rel),
                        step=step,attempt=trial,mu=float(mu),seconds=time.monotonic()-start)
                    break
            if ok:break
            mu*=9.
        if not ok:
            log("STOP_DIRECTION",cost=c,iteration=j)
            break
    return x

def main():
    global K,KBASE,ORIENT
    source=textwrap.dedent(inspect.getsource(cap.sh.cap.Grid.evaluate))
    source=source.replace("return weight*s*np.logaddexp(t/s,0.),weight*np.exp(-np.logaddexp(-t/s,0.))",
        "r=np.hypot(t,s)\n        f=np.where(t>=0,.5*(t+r),.5*s*s/np.maximum(r-t,1.e-36))\n        return weight*f,weight*f/r")
    first=source.index("    val,fac=soft(cfg['flow']-flow")
    last=source.index("    val,fac=soft(cfg['min_area']",first)
    source=source[:first]+"""    weight=np.array([1.,1.,cfg['vertical_weight']])
    score=proj((X-R*N)*weight,N)
    test=(X-2*R*N)*weight
    val,fac=soft(cfg['margin']-score,cfg['star'],.004)
    push(val,{0:N*weight,1:-proj(test,dx)[:,None]*N,2:-proj(test,dy)[:,None]*N},fac=-fac)
""" + source[last:]
    wall0=source.index("    # Curvature differential")
    wall1=source.index("    val,fac=soft(rad-",wall0)
    source=source[:wall0] + '''    def wall(z):
        # Both signed distances of one focal eigenvalue, with a C1
        # linear continuation of each reciprocal through the last gap.
        a=cfg["wall"]
        r=cfg["wall_start"]
        b=cfg["wall_gap"]
        def one(d):
            h=np.maximum(d,b)
            p=a/h
            dx=p/h
            v=p+dx*(h-d)
            return v,dx
        h,A=one(r-z);k,B=one(r+z)
        value2=h*h+k*k
        force=h*A-k*B
        # A factor-three majorant for the half Hessian of v^2 in this
        # eigenvalue, used in the local model only.
        metric=3*(A*A+B*B)+cfg["focal_move"]**2
        return value2,force,metric
    dx=(lx*lx+mx*mx)[:,None]*Xx+(mx*my)[:,None]*Xy
    dy=(mx*my)[:,None]*Xx+(my*my)[:,None]*Xy
    if jac:
        q=.5*np.arctan2(2*v,u-w)
        p,r=np.cos(q),np.sin(q)
        a=lx*p+mx*r
        b=my*r
        c=-lx*r+mx*p
        d=my*p
        def variation(a,b,c,d,ell):
            U=Xx*a[:,None]+Xy*b[:,None]
            V=Xx*c[:,None]+Xy*d[:,None]
            H=H11*(a*c)[:,None]+H12*(a*d+b*c)[:,None]+H22*(b*d)[:,None]
            return {1:mul(R*proj(H,dx),N)-mul(ell*a,V)-mul(ell*c,U),
                    2:mul(R*proj(H,dy),N)-mul(ell*b,V)-mul(ell*d,U),
                    3:-mul(R*a*c,N),4:-mul(R*(a*d+b*c),N),5:-mul(R*b*d,N)}
    h,p1,m1=wall(lmax);k,p2,m2=wall(lmin)
    if jac:
        # Padding rows carry the objective offset only. This preserves
        # the true value and gradient, not just an active-set model.
        f1=np.sqrt(m1);f2=np.sqrt(m2)
        push(p1/f1,variation(a,b,a,b,lmax),fac=f1)
        push(p2/f2,variation(c,d,c,d,lmin),fac=f2)
        delta=lmax-lmin
        dd=(p1-p2)/np.maximum(delta,1.e-10)
        dd=np.where(delta<1.e-10,.5*(m1+m2),dd+cfg["focal_move"]**2)
        f3=np.sqrt(2*np.maximum(dd,0.))
        push(np.zeros(n),variation(a,b,c,d,.5*(lmax+lmin)),fac=f3)
        f.append(np.sqrt(np.maximum(h+k-p1**2/m1-p2**2/m2,0.)))
        M.append(sp.csr_matrix((n,self.total)))
    else:
        f.append(np.sqrt(h+k))
''' + source[wall1:]
    source=source.replace("    if cfg['excess']>0:","    if cfg.get('probe',False) and jac:return np.concatenate(f),sp.vstack(M,format='csr')\n    if cfg['excess']>0:")
    namespace=cap.sh.cap.__dict__.copy();exec(source,namespace);cap.sh.cap.Grid.evaluate=namespace["evaluate"]
    raw=textwrap.dedent(inspect.getsource(Base.physical))
    assert "m=norm(X)-self.cfg['cap_diam']/2" in raw
    raw=raw.replace("u=super().evaluate(x,jac)","u=Grid.evaluate(self,x,jac)")
    raw=raw.replace("np.maximum(0.,m)",".5*(m+np.hypot(m,.0012))")
    raw=raw.replace("(m>0)","(.5+.5*m/np.hypot(m,.0012))")
    scope=cap.sh.__dict__.copy();exec(raw,scope);Base.physical=scope["physical"]
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    p=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(p,allow_pickle=False)
    cap.sh.seeds=data["seed"]
    X=data["X"];times=data["times"]
    if "shape_waist" in data and "extra_modes" not in data:
        X=np.column_stack([X[:,:-1],np.zeros((len(X),4)),X[:,-1]])
    if "shape_waist" not in data:
        X=np.column_stack([X[:,:-1],np.zeros((len(X),len(cfg["waist_terms"]))),X[:,-1]])
    assert data["free_pole"] and int(data["mixed_factor"])==2
    beta=data["field"]
    last=None
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        next_times=np.asarray(cfg["time_controls"])
        F0=CubicSpline(times,X,axis=0);G0=CubicSpline(next_times,F0(next_times),axis=0)
        probe=np.arange(151)/150
        if np.max(abs(F0(probe)-G0(probe)))>1.e-10:raise ValueError("time inclusion")
        X=F0(next_times);times=next_times
        o=Support(cfg,X,times)
        x=np.r_[np.zeros(o.nvar),beta];x[0]=X[0,-1]
        if j==0:
            waist_audit(cfg,X,times)
        log("SHAPE_START",stage=j,controls=len(times),parameters=o.nvar,
            sites=o.N,cost=o.evaluate(x)[0],K=float(x[0]))
        def save(z,path,iteration):
            temp=out/"writing.tmp"
            with temp.open("wb") as handle:
                np.savez_compressed(handle,X=o.recover(z),field=z[o.nvar:],seed=cap.sh.seeds,
                    times=times,K=z[0],extra_modes=True,shape_waist=True,free_pole=True,mixed_factor=2,stage=j,iteration=iteration)
            temp.replace(path)
            return hashlib.sha256(path.read_bytes()).hexdigest()
        def checkpoint(z,iteration,cost,mu):
            sha=save(z,out/"normal-live.npz",iteration)
            log("NORMAL_CHECKPOINT",iteration=iteration,stage=j,cost=cost,mu=mu,sha=sha)
        o.checkpoint=checkpoint
        z=controlled(o,x)
        sha=save(z,out/f"normal-{j}.npz",-1)
        X=o.recover(z);beta=z[o.nvar:];del o
        log("PHYSICAL_NORMAL",stage=j,sha=sha,curvature=float(z[0]),move=float(np.linalg.norm(z-x)),
             height=X[:,0].tolist(),target_change=float(np.linalg.norm(beta-x[-len(beta):])))
        waist_audit(cfg,X,times)
        calibrate(cfg,times,X,cfg["second_chart"],np.array(cfg["chart_times"]),f"normal-{j}-ref",out,beta)
        calibrate(cfg,times,X,cfg["third_chart"],np.array(cfg["tight_times"]),f"normal-{j}-tight",out,beta)
if __name__=="__main__":main()
