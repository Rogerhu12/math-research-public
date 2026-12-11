"""An analytic determinant-preserving polar Hessian throughout the entire physical time interval."""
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
    def waist_data(self,cfg,time,indices):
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

class Polar:
    def __init__(self,*args,**kw):self.inner=ContinuousWhole(*args,**kw)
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

def reference_curvature(cfg,x):
    from fractions import Fraction as F
    from math import comb
    from r940_enclose_the_fixed_polar_metric_curvature_and_compare_it_with_the_required_reach import spline_last
    B=spline_last(cfg["knots"])
    q=sum(F(float(x[3+i]))*b[3] for i,b in enumerate(B))
    p=cfg["power"];d=F(1)
    for i in range(1,p+1):d*=F(2*i,2*i+1)
    m=F(str(cfg["gap"]))/(d-F(1,2*p+1))
    C=F(str(cfg["base"]))+m*F(comb(2*p,p),4**p)
    L=F(str(cfg["scale"]));kk=F(str(cfg["start_K"]))
    v=float(-6*(10*C-C*kk*L*L/2-6*L)/L**3)-float(24*q/L**3)/np.pi
    log("RELEASED_POLAR_PROFILE",old_curvature=v,new_curvature=float(K),cutoff=cfg["polar_fade"])
    return v

def offset(cfg,y,idx):
    r=1-y
    a=-(K-KBASE)*cfg["scale"]**2/3*r*r*y**3*np.exp(-cfg["polar_fade"]*r)
    a=np.repeat(a,len(idx));z=0*a
    return np.r_[a,z,z]

def lift_polar_fields(cfg,X,M):
    from scipy.interpolate import BSpline
    old=np.array(cfg["source_radial"]);new=np.array(cfg["radial"])
    q=len(old)-2;Q=len(new)-2
    B=BSpline(np.r_[[0.]*5,old,[1.]*5],np.eye(q+6)[:,3:-3],5)
    B0=B
    for s in new:
        if s not in old:B=B.insert_knot(s)
    T=B.c[3:-3]
    assert T.shape==(Q,q)
    D=BSpline(np.r_[[0.]*5,new,[1.]*5],np.eye(Q+6)[:,3:-3],5)
    v=np.unique(np.r_[np.arange(1001)/1000,new,np.geomspace(.0001,.035,89)])
    err=[float(np.max(np.abs(B0(v,j)-D(v,j)@T))/(1+np.max(abs(B0(v,j))))) for j in (0,1,2)]
    assert max(err)<1.e-12
    P=X[:,3:-1].reshape(len(X),3,q,cfg["full"])
    Z=np.einsum("jq,tcqn->tcjn",T,P).reshape(len(X),-1)
    C=T@M.reshape(3,q,2*cfg["source_modes"]+1)
    log("PHYSICAL_KNOT_LIFT",old=q,new=Q,errors=err)
    return np.column_stack([X[:,:3],Z,X[:,-1]]),C.ravel()

def expand_tensor(M,cfg):
    old=cfg.get("source_modes",cfg["modes"])
    m=cfg["modes"];assert m>=old
    if m==old:return M
    tensor=M.reshape(3,len(cfg["radial"])-2,2*old+1)
    expanded=np.zeros((3,tensor.shape[1],2*m+1))
    expanded[:,:,:old+1]=tensor[:,:,:old+1]
    expanded[:,:,m+1:m+1+old]=tensor[:,:,old+1:]
    ys=np.linspace(.001,.999,153)
    idx=np.unique(np.r_[0,cfg["nodes"]//4,5:cfg["nodes"]//2:43]).astype(int)
    T0=cap.target(dict(cfg,modes=old),ys,idx)
    T1=cap.target(cfg,ys,idx)
    diff=T1@expanded.reshape(3,-1).T-T0@tensor.reshape(3,-1).T
    error=float(np.max(abs(diff)))
    log("COMMON_TENSOR_PROLONGATION",before=old,after=m,error=error)
    if error>1.e-13:raise ValueError("common tensor prolongation")
    return expanded.ravel()

def spectral_gate(self,C,q,b,d,jac):
    # Two exact generalized eigenvalues of (G-H,H) and their spectral gradients.
    cfg=self.cfg;n=self.n;k=self.k
    r,s,t=b.reshape(3,n)
    a=1+r;h=s/np.sqrt(2);c=1+t
    root=np.sqrt(a);ell=h/root;other=np.sqrt(c-ell*ell)
    p,v,z=q.reshape(3,n);v=v/np.sqrt(2)
    d11=p/a;d12=(v-ell*p/root)/(root*other)
    d22=(z-2*ell*v/root+ell*ell*d11)/(other*other)
    angle=.5*np.arctan2(2*d12,d11-d22)
    vals=[cfg['price']*q]
    if jac:rows=[cfg['price']*C]
    peak=0.
    for sign in [1,-1]:
        u,w=np.cos(angle),np.sin(angle)
        if sign<0:u,w=-w,u
        y=w/other;x=(u-ell*y)/root
        D=[x*x,np.sqrt(2)*x*y,y*y]
        eigen=sum(r*s for r,s in zip(q.reshape(3,n),D))
        e=sign*eigen
        peak=max(peak,float(np.max(e)))
        excess=np.maximum(e-cfg['goal'],0.)
        sharp=cfg['sharp']
        vals.append(cfg['high']*np.where(excess<sharp,excess*excess/(2*sharp),excess-sharp/2))
        if jac:
            weight=sign*cfg['high']*np.minimum(excess/sharp,1.)
            row=sum(cap.weighted(C[i*n:(i+1)*n],weight*v) for i,v in enumerate(D))
            target=sum(cap.weighted(self.T[i*n:(i+1)*n],-eigen*weight*v) for i,v in enumerate(D))
            rows.append(row+sp.hstack([target,sp.csr_matrix((n,d))],format="csr"))
    return vals,rows if jac else None,peak

def install_target():
    old=cap.Block
    s=textwrap.dedent(inspect.getsource(old.evaluate))
    assert "b=self.T@x[:k];" in s
    s=s.replace("X=x[k:].reshape(4,d)","X=x[k:].reshape(len(self.times),d)")
    s=s.replace("b=self.T@x[:k];","b=self.T@x[:k]+self.offset;")
    s=s[:s.index("    def gate(C,q,b):")]+s[s.index("    for p,o in zip(self.P,self.U):"):]
    s=s.replace("vals,rows=gate(C,q,b)","vals,rows,gpeak=spectral_gate(self,C,q,b,d,jac)\n        worst=max(worst,gpeak)")
    g=cap.__dict__.copy();g["spectral_gate"]=spectral_gate
    exec(s,g);old.evaluate=g["evaluate"]
    class Lifted(old):
        def __init__(self,cfg,y,idx):
            super().__init__(cfg,y,idx)
            self.times=np.array(cfg['time_controls'])
            self.P=CubicSpline(self.times,np.eye(len(self.times)),axis=0)(cfg['clocks'])
            # offset is linear in K-KBASE, including at K=0
            r=1-y
            aa=-cfg["scale"]**2/3*r*r*y**3*np.exp(-cfg["polar_fade"]*r)
            aa=np.repeat(aa,len(idx));col=np.r_[aa,0*aa,0*aa]
            self.T=sp.hstack([sp.csr_matrix(col[:,None]),self.T],format="csr")
            self.k+=1
            self.offset=-KBASE*col
            self.indices=np.r_[0,self.k+np.arange(1,len(self.times)+1)*self.d-1]
        def evaluate(self,x,jac=False):
            v=x.copy();ind=self.indices
            v[ind]=x[0]
            if not jac:return super().evaluate(v,False)
            c,w,g,H=super().evaluate(v,True)
            # The interior time-control block is stored only in the lower triangle.
            H=np.tril(H)+np.tril(H,-1).T
            cross=H[ind].sum(axis=0)
            diagonal=cross[ind].sum()
            H[ind]=0.;H[:,ind]=0.;cross[ind]=0.
            H[0,:]=cross;H[:,0]=cross;H[0,0]=diagonal
            g0=g[ind].sum();g[ind]=0.;g[0]=g0
            return c,w,g,H
    cap.Block=Lifted
    s=inspect.getsource(cap.inspect)
    old='H=(target(cfg,ys,idx)@coeff.reshape(3,-1).T)*np.array([1.,1/np.sqrt(2.),1.])+np.array([1.,0.,1.])'
    assert old in s
    s=s.replace(old,old+'\n        H+=offset(cfg,ys,idx).reshape(3,-1).T*np.array([1.,1/np.sqrt(2.),1.])')
    s=s.replace("signed_height=1.","signed_height=1.,weighted=1.e6,lower_beta=0.,upper_beta=1.e10,star=1.e6")
    s=s.replace("            r['area']=min", """            P=(X-cfg["R"]*N)*N
            A=P[:,0]+P[:,1];B=P[:,2]
            r["weighted"]=min(r["weighted"],float(np.min(A+cfg["vertical_weight"]*B)))
            r["star"]=min(r["star"],float(np.min(A+B)))
            if np.any(B>0):r["lower_beta"]=max(r["lower_beta"],float(np.max(-A[B>0]/B[B>0])))
            if np.any(B<0):r["upper_beta"]=min(r["upper_beta"],float(np.min(-A[B<0]/B[B<0])))
            if np.any((B==0)&(A<=0)):r["upper_beta"]=-1.
            r['area']=min""")
    g=cap.__dict__.copy();g["offset"]=offset
    exec(s,g);cap.inspect=g["inspect"]

def polar_audit(cfg,X,times):
    clocks=np.unique(np.r_[np.arange(23)/22,np.array([np.sqrt(.2),np.sqrt(.5)])])
    U=CubicSpline(times,X,axis=0)(clocks)
    err=0.;det=0.
    for t,u in zip(clocks,U):
        n=cfg["nodes"]
        ix=(np.array([0,n//8,n//4])-t*n/4)%n
        g=cap.Whole(cfg,float(t),np.array([1.]),ix,False)
        z=-g.jets(u)[0][5,:,2]/cfg["scale"]**2
        aa,bb,cc=z[0],z[1]-.5*(z[0]+z[2]),z[2]
        v=transform(u)
        err=max(err,float(max(abs(np.array([aa,cc,bb])-np.array([v[1],v[2],v[-1]/2])))))
        det=max(det,float(abs(aa*cc-bb*bb-K)))
    log("CARTESIAN_POLAR_JET",error=err,determinant_error=det,mixed_basis_factor=2,clocks=len(clocks))
    assert err<1.e-10 and det<1.e-10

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
    v=np.load(p,allow_pickle=False);cap.sh.seeds=v["seed"];K=float(cfg["pole_curvature"]);KBASE=reference_curvature(cfg,cap.sh.seeds[0]);install_target()
    Z=v["X"].copy();before=[]
    assert "K" in v and int(v["mixed_factor"])==2
    K=float(v["K"])
    if "free_pole" not in v:
        assert K<0 and float(v["orientation"])==1.
        Z[:,1]+=.5*np.log(-K)
    Z,coeff=lift_polar_fields(cfg,Z,v["M"])
    Z[:,-1]=K
    Z,ts=time_lift(cfg,v["times"],Z)
    polar_audit(cfg,Z,ts)
    offgrid_derivatives(cfg,np.sqrt(.2),CubicSpline(ts,Z,axis=0)(np.sqrt(.2)))
    x=np.r_[K,expand_tensor(coeff,cfg),Z.ravel()];rows=[]
    log("FREE_GAUSS_START",K=float(K),controls=Z[:,:3].tolist())
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        y=hits(np.array(cfg["knots"]),cfg["off"]);y=np.unique(np.r_[y,cfg["ys"]])
        n=cfg["nodes"];s=n/2*cfg["offset"]/cfg["angles"]
        idx=np.unique(np.r_[0,n//4,np.rint((n//2*np.arange(cfg["angles"])/cfg["angles"]+s)%(n//2)),
                      np.rint(np.array(cfg["xs"])*n/8)]).astype(int)
        if j==0:
            V,det=cap.inspect(cfg,ts,Z,18,expand_tensor(coeff,cfg))
            log("TRUE_TIME_INPUT",det=det,checks=V)
        o=cap.Block(cfg,y,idx)
        def checkpoint(z,iteration,cost,mu):
            path=out/"compatible-pole-live.npz";temp=out/"compatible-pole-live.tmp"
            with temp.open("wb") as handle:
                np.savez_compressed(handle,X=np.column_stack([z[o.k:].reshape(len(ts),-1)[:,:-1],np.full(len(ts),z[0])]),M=z[1:o.k],seed=cap.sh.seeds,
                    times=o.times,K=z[0],free_pole=True,KBASE=KBASE,mixed_factor=2,orientation=ORIENT,
                    stage=j,iteration=iteration,cost=cost,mu=mu,modes=cfg["modes"])
            temp.replace(path)
            log("PHYSICAL_CHECKPOINT",stage=j,iteration=iteration,cost=cost,mu=mu,
                sha=hashlib.sha256(path.read_bytes()).hexdigest())
        if j==0:
            c0,_,g,H=o.evaluate(x,True)
            tests=[]
            for eps in [1.e-5,1.e-6,1.e-7]:
                z=x.copy();z[0]+=eps
                f=o.evaluate(z)[0];z[0]-=2*eps
                fd=(f-o.evaluate(z)[0])/(2*eps)
                tests.append([eps,float(fd),float(abs(fd-2*g[0])/max(abs(2*g[0]),1.))])
            log("DETERMINANT_COLUMN",derivative=float(2*g[0]),tests=tests)
            assert min(r[2] for r in tests)<.0002
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=cap.solve(o,x)
        K=float(x[0]);X=x[o.k:].reshape(len(ts),-1).copy();X[:,-1]=K;M=x[1:o.k];times=o.times
        del o
        polar_audit(cfg,X,times)
        p=out/f"compatible-pole-{j}.npz"
        np.savez_compressed(p,X=X,M=M,seed=cap.sh.seeds,times=times,K=K,free_pole=True,KBASE=KBASE,mixed_factor=2,orientation=ORIENT,modes=cfg["modes"])
        V,det=cap.inspect(cfg,times,X,cfg['verify_slabs'],M)
        for r,a in zip(V,CubicSpline(times,X,axis=0)(np.array([w['time'] for w in V]))):
            u=transform(a)
            r["pole"]=u[:3].tolist();r["mixed"]=float(u[-1]/2);r["mixed_coefficient"]=float(u[-1])
        row=dict(stage=j,sha=hashlib.sha256(p.read_bytes()).hexdigest(),checks=V,det=det,K=float(K))
        rows.append(row);log("COMPATIBLE_POLE",**row)
        (out/"compatible.json").write_text(json.dumps(rows))
        for key in ["spec","focus"]:
            for _,y,p in sorted([q[key] for q in V],reverse=True)[:4]:
                cfg["ys"].append(y);cfg["xs"].append(p)
if __name__=="__main__":main()
