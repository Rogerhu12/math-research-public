"""Four marked harmonic measures of a physical family with a free shared signed Gaussian jet."""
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
class Polar:
    def __init__(self,*args,**kw):self.inner=Base(*args,**kw)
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
    cfg=self.cfg;n=self.n;k=self.k
    r,s,t=b.reshape(3,n)
    a=1+r;h=s/np.sqrt(2);c=1+t
    root=np.sqrt(a);ell=h/root;other=np.sqrt(c-ell*ell)
    p,v,z=q.reshape(3,n);v=v/np.sqrt(2)
    d11=p/a;d12=(v-ell*p/root)/(root*other)
    d22=(z-2*ell*v/root+ell*ell*d11)/(other*other)
    angle=.5*np.arctan2(2*d12,d11-d22)
    A=np.cos(angle);B=np.sin(angle)
    y=B/other;x=(A-ell*y)/root
    w=A/other;u=(-B-ell*w)/root
    e1=p*x*x+2*v*x*y+z*y*y
    e2=p*u*u+2*v*u*w+z*w*w
    vals=[cfg['price']*q]
    rows=[cfg['price']*C] if jac else []
    def penalty(e):
        v=np.abs(e)-cfg['goal']
        sharp=cfg['sharp']
        h=np.maximum(v,0.)
        scale=cfg["high"]
        value=scale*np.where(h<sharp,h*h/(2*sharp),h-sharp/2)
        J=scale*np.sign(e)*np.minimum(h/sharp,1.)
        force=value*J
        half=J**2+value*scale/sharp*(h<sharp)
        move=cfg["metric_move"]/np.maximum(.006,-v)
        return value**2,force,half,move**2
    p1,g1,h1,m1=penalty(e1)
    p2,g2,h2,m2=penalty(e2)
    if jac:
        def row(a,b,c,d0,e,weight):
            D=[weight*a*c,weight*(a*d0+b*c)/np.sqrt(2.),weight*b*d0]
            raw=sum(cap.weighted(C[i*n:(i+1)*n],v) for i,v in enumerate(D))
            term=sum(cap.weighted(self.T[i*n:(i+1)*n],-e*v) for i,v in enumerate(D))
            return raw+sp.hstack([term,sp.csr_matrix((n,d))],format="csr")
        s1=np.sqrt(h1+m1);s2=np.sqrt(h2+m2)
        vals.extend([g1/s1,g2/s2])
        rows.extend([row(x,y,x,y,e1,s1),row(u,w,u,w,e2,s2)])
        gap=e1-e2
        turn=np.where(gap>1.e-10,(g1-g2)/np.maximum(gap,1.e-10),.5*(h1+h2))
        s3=np.sqrt(np.maximum(0.,2*turn)+m1+m2)
        vals.append(np.zeros(n))
        rows.append(row(x,y,u,w,.5*(e1+e2),s3))
        vals.append(np.sqrt(np.maximum(p1+p2-(g1/s1)**2-(g2/s2)**2,0.)))
        rows.append(sp.csr_matrix((n,k+d)))
    else:
        vals.append(np.sqrt(p1+p2))
    peak=max(np.max(abs(e1)),np.max(abs(e2)))
    return vals,rows,float(peak)

def install_target():
    old=cap.Block
    s=textwrap.dedent(inspect.getsource(old.evaluate))
    assert "b=self.T@x[:k];" in s
    s=s.replace("b=self.T@x[:k];","b=self.T@x[:k]+self.offset;")
    s=s[:s.index("    def gate(C,q,b):")]+s[s.index("    for p,o in zip(self.P,self.U):"):]
    s=s.replace("vals,rows=gate(C,q,b)","vals,rows,gpeak=spectral_gate(self,C,q,b,d,jac)\n        worst=max(worst,gpeak)")
    g=cap.__dict__.copy();g["spectral_gate"]=spectral_gate
    exec(s,g);old.evaluate=g["evaluate"]
    class Lifted(old):
        def __init__(self,cfg,y,idx):
            super().__init__(cfg,y,idx)
            # offset is linear in K-KBASE, including at K=0
            r=1-y
            aa=-cfg["scale"]**2/3*r*r*y**3*np.exp(-cfg["polar_fade"]*r)
            aa=np.repeat(aa,len(idx));col=np.r_[aa,0*aa,0*aa]
            self.T=sp.hstack([sp.csr_matrix(col[:,None]),self.T],format="csr")
            self.k+=1
            self.offset=-KBASE*col
            self.indices=np.r_[0,self.k+np.arange(1,5)*self.d-1]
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
    clocks=np.arange(17)/16
    U=CubicSpline(times,X,axis=0)(clocks)
    err=0.;det=0.
    for t,u in zip(clocks,U):
        n=cfg["nodes"]
        ix=(np.array([0,n//8,n//4])-round(t*n/4))%n
        g=cap.Whole(cfg,float(t),np.array([1.]),ix.astype(int),False)
        z=-g.jets(u)[0][5,:,2]/cfg["scale"]**2
        aa,bb,cc=z[0],z[1]-.5*(z[0]+z[2]),z[2]
        v=transform(u)
        err=max(err,float(max(abs(np.array([aa,cc,bb])-np.array([v[1],v[2],v[-1]/2])))))
        det=max(det,float(abs(aa*cc-bb*bb-K)))
    log("CARTESIAN_POLAR_JET",error=err,determinant_error=det,mixed_basis_factor=2,clocks=len(clocks))
    assert err<1.e-10 and det<1.e-10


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

class FourMeasures:
    def __init__(self,cfg,order,panels,angular,degree,phase,split=1):
        from scipy.interpolate import BSpline
        self.cfg=cfg;self.degree=degree
        kn=np.union1d(cfg["knots"],cfg["radial"])
        kn=np.r_[(kn[:-1,None]+np.outer(np.diff(kn),np.arange(split)/split)).ravel(),1.]
        nodes=cfg["nodes"];assert nodes%(2*panels)==0
        self.idx=np.arange(panels)*(nodes//(2*panels))+phase
        assert self.idx[-1]<nodes//2
        arg=self.idx*(8./nodes)
        q,w=np.polynomial.legendre.leggauss(order)
        y=self.y=(kn[:-1,None]+np.outer(np.diff(kn),.5*(1+q))).ravel()
        self.W=np.repeat(np.outer(np.diff(kn),.5*w).ravel(),panels)*8/panels
        B=BSpline(np.r_[[0.]*5,kn,[1.]*5],np.eye(len(kn)+4)[:,1:-1],5)
        A,Ax,_=cap.sh.basis_at(arg,angular,-1.)
        R=sp.csr_matrix(B(y))
        self.H=tensor(R,A);self.Hx=tensor(R,Ax);self.Hy=tensor(sp.csr_matrix(B(y,1)),A)
        self.H.eliminate_zeros();self.Hx.eliminate_zeros();self.Hy.eliminate_zeros()
        theta=np.pi/4*arg
        u=np.stack([np.cos(theta),np.sin(theta)],axis=1)
        ux=np.pi/4*np.stack([-u[:,1],u[:,0]],axis=1)
        self.g=np.kron((1-y)[:,None],u)
        self.gx=np.kron((1-y)[:,None],ux)
        self.gy=-np.tile(u,(len(y),1))
        # Free trace on the outer rim for the two conjugate potentials.
        C=BSpline(np.r_[[0.]*5,kn,[1.]*5],np.eye(len(kn)+4)[:,:-1],5)
        self.Px=tensor(sp.csr_matrix(C(y)),Ax)
        self.Py=tensor(sp.csr_matrix(C(y,1)),A)
        self.size=angular
        q,w=np.polynomial.legendre.leggauss(12)
        phi=((np.arange(angular)[:,None]+(1+q)*.5)*4/angular).ravel()
        self.bdweights=np.tile(w,angular)*4/angular
        self.bd,self.bdx,_=cap.sh.basis_at(phi,angular,-1.)
        self.trace=np.stack([np.cos(phi*np.pi/4),np.sin(phi*np.pi/4)],axis=1)
        self.tdot=np.column_stack([-self.trace[:,1],self.trace[:,0]])*np.pi/4
        self.brhs=-(self.bd.T@(self.bdweights[:,None]*self.tdot))
        self.rot=(self.bd.T@mult(self.bdx,self.bdweights)).toarray()
        self.rot=(self.rot-self.rot.T)*.5
        # H^(1/2) seminorm of the trace, restricted to the tested modes.
        f=np.arange(1,angular+1,2)
        ang=np.outer(f,phi*np.pi/4)
        trig=np.vstack([np.cos(ang),np.sin(ang)])
        self.trace_op=np.sqrt(np.tile(f,2))[:,None]*np.asarray((self.bd.T@(trig*self.bdweights).T).T)/4

    def observe(self,t,x,jac=False,info=False):
        G=cap.Whole(self.cfg,t,self.y,self.idx,jac)
        if jac:
            G.inner.cfg["probe"]=True
            residual,B=G.evaluate(x,True)
            GP=B[:3*G.n]
        Y,J,D=G.jets(x)
        R=Y[1]/J[:,None];S=Y[2]/D[:,None]
        a=(R*R).sum(axis=1);b=(R*S).sum(axis=1);c=(S*S).sum(axis=1)
        det=a*c-b*b
        if det.min()<.2:raise ValueError("four-measure immersion")
        W=self.W*J*D;M=W/np.sqrt(det);area=W*np.sqrt(det)
        A=mult(self.Hx,1/J);L=mult(self.Hy,1/D)
        ux=self.gx/J[:,None];uy=self.gy/D[:,None]
        T=mult(A,c*M)-mult(L,b*M)
        V=mult(L,a*M)-mult(A,b*M)
        K=(A.T@T+L.T@V).tocsc()
        K=(K+K.T).tocsc()*.5
        chol=sp.linalg.splu(K,permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0.)
        rhs=T.T@ux+V.T@uy
        Z=chol.solve(-rhs)
        U=self.g+self.H@Z;E=ux+A@Z;F=uy+L@Z
        values,dx,dy,keys=polynomials(U[:,0],U[:,1],self.degree)
        H=self.H;outputs=[];gradients=[]
        null=np.zeros(len(U))
        fx=M[:,None]*(c[:,None]*E-b[:,None]*F)
        fy=M[:,None]*(a[:,None]*F-b[:,None]*E)
        output_density=np.column_stack([area/12.,
            (fx[:,0]*E[:,0]+fy[:,0]*F[:,0])/np.pi,
            (fx[:,0]*E[:,1]+fy[:,0]*F[:,1])/np.pi,
            (fx[:,1]*E[:,1]+fy[:,1]*F[:,1])/np.pi])
        PA=mult(self.Px,1/J);PL=mult(self.Py,1/D)
        TK=mult(PA,c*M)-mult(PL,b*M)
        VK=mult(PL,a*M)-mult(PA,b*M)
        KK=(PA.T@TK+PL.T@VK).tocsc()
        Qchol=sp.linalg.splu(((KK+KK.T)*.5).tocsc(),permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0.)
        qr=np.zeros((KK.shape[0],2))
        qr[:self.size]=self.brhs
        Q=Qchol.solve(qr)
        bd=Q[:self.size]
        W1=PA@Q;W2=PL@Q
        boundary=self.trace_op@bd
        if info:
            # J * sigma times the gradient, in the fixed scaled frame.
            R1=W1+fy/W[:,None];R2=W2-fx/W[:,None]
            residual=np.sum(M[:,None]*(c[:,None]*R1**2-2*b[:,None]*R1*R2+a[:,None]*R2**2))
            energies=float(np.sum(E*fx+F*fy))
            self.last_trace=dict(C=bd,err=float(np.sqrt(max(residual,0.))),
                energy=energies,dual=float(np.sum(Q*qr)))
        obs=output_density.T@values
        if info:
            ja=(E[:,0]*F[:,1]-E[:,1]*F[:,0])/np.sqrt(det)
            return dict(time=float(t),values=obs,keys=keys,
                area=float(area.sum()),min_jac=float(ja.min()),max_r=float(np.linalg.norm(U,axis=1).max()),
                weak=float(np.max(abs(A.T@fx+L.T@fy))))
        if not jac:return np.r_[obs.ravel(),boundary.T.ravel()]
        h=np.stack([c,-np.sqrt(2)*b,a])/(2*det)
        def bilinear(i,P,Q):
            e=E[:,i,None];f=F[:,i,None]
            cost=fx[:,i,None]*P+fy[:,i,None]*Q
            v=np.stack([f*Q,-(e*Q+f*P)/np.sqrt(2),e*P])*M[None,:,None]
            return v-h[:,:,None]*cost[None,:,:]
        # Direct area and conductivity derivatives. Then solve two adjoints
        # per observable, including all derivative terms of the energy tests.
        for l,pair in enumerate([None,(0,0),(0,1),(1,1)]):
            if not self.cfg["measure_price"][l]:
                gradients.append(np.zeros((len(keys),GP.shape[1])))
                continue
            w=output_density[:,l,None]
            if pair is None:
                grad=h[:,:,None]*(w*values)[None,:,:]
            else:
                i,j=pair
                grad=bilinear(i,E[:,j,None],F[:,j,None])*values[None,:,:]/np.pi
            for index,dq in enumerate([dx,dy]):
                load=H.T@(w*dq)
                if pair is not None:
                    for k,z in [pair,pair[::-1]]:
                        if index==k:
                            load+=(A.T@(fx[:,z,None]*values)+L.T@(fy[:,z,None]*values))/np.pi
                lam=chol.solve(load)
                grad-=bilinear(index,A@lam,L@lam)
            gradients.append((GP.T@grad.reshape((3*len(U),-1))).T)
        entry=np.zeros((len(Q),self.trace_op.shape[0]))
        entry[:self.size]=self.trace_op.T
        eta=Qchol.solve(entry)
        ga=PA@eta;gb=PL@eta
        ex=TK@Q;ey=VK@Q
        for i in range(2):
            e=W1[:,i,None];f=W2[:,i,None]
            cost=ex[:,i,None]*ga+ey[:,i,None]*gb
            grad=h[:,:,None]*cost[None,:,:]-M[None,:,None]*np.stack([f*gb,-(e*gb+f*ga)/np.sqrt(2),e*ga])
            gradients.append((GP.T@grad.reshape((3*len(U),-1))).T)
        return np.r_[obs.ravel(),boundary.T.ravel()],np.vstack(gradients)

def clock_measures(x,k,t):
    X=x[k:].reshape(4,-1)
    U=CubicSpline(np.linspace(0,1,4),X,axis=0)(t)
    U[...,-1]=x[0]
    return U

def compare_measures(cfg,x,k,tag,clocks,refine=False):
    method=cfg["repeat_measure"] if refine else cfg["first_measure"]
    form=FourMeasures(cfg,**method)
    table=[];traces=[];work=[]
    for t,u in zip(clocks,clock_measures(x,k,clocks)):
        table.append(form.observe(t,u,info=True))
        traces.append(form.last_trace)
    def bound(s,t,eps):
        lam=(1+eps)/(1-eps)
        return 2*eps*np.sqrt(s["energy"]/(1-eps**2))+np.sqrt(lam)*s["err"]+t["err"]
    for j,s in enumerate(traces):
        for i,t in enumerate(traces):
            if i<=j:continue
            diff=s["C"]-t["C"]
            I=-(diff[:,0]@form.rot@diff[:,1])
            y=np.sqrt(2*abs(I));lo=0.;hi=.999
            for _ in range(55):
                mid=(lo+hi)/2
                if y>min(bound(s,t,mid),bound(t,s,mid)):lo=mid
                else:hi=mid
            work.append(dict(times=[float(clocks[j]),float(clocks[i])],I=float(I),observed=float(y),
                predicted=float(min(bound(s,t,1.e-6),bound(t,s,1.e-6))),tolerance=float(lo)))
    log("BOUNDARY_WORK",sample=tag,fields=[dict(energy=q["energy"],dual=q["dual"],err=q["err"]) for q in traces],
        worst=max(work,key=lambda q:q["tolerance"]),ends=work[len(clocks)-2])

    keys=table[0]["keys"]
    obs=np.stack([r["values"] for r in table])
    h=abs(obs-obs[0:1])
    wh=[np.unravel_index(np.argmax(z),z.shape) for z in h.transpose(1,0,2)]
    log("MEASURE_CHECK",sample=tag,method=method,times=list(map(float,clocks)),
        peak=[float(np.max(z)) for z in h.transpose(1,0,2)],
        at=[[float(clocks[i]),keys[j]] for i,j in wh],
        min_jac=min(r["min_jac"] for r in table),max_r=max(r["max_r"] for r in table),
        area=[r["area"] for r in table],weak=max(r["weak"] for r in table),
        constant=obs[:,1:,0].tolist())
    return obs

def attach_measures(o,cfg,start):
    form=FourMeasures(cfg,**cfg["measure"])
    original=o.evaluate
    t=np.array(cfg["measure_clocks"])
    R=CubicSpline(np.linspace(0,1,4),np.eye(4),axis=0)(t)
    def evaluate(x,jac=False):
        out=original(x,jac)
        cost,worst=out[:2]
        rows=[];pull=[]
        for v,b,u in zip(t,R,clock_measures(x,o.k,t)):
            val=form.observe(v,u,jac)
            if jac:
                val,m=val
                full=np.zeros((len(val),len(x)))
                full[:,0]=m[:,-1]
                for i,r in enumerate(b):
                    l=o.k+i*o.d
                    full[:,l:l+o.d-1]=r*m[:,:-1]
                pull.append(full)
            rows.append(val)
        scale=np.r_[np.repeat(cfg["measure_price"],(len(val)-2*form.size)//4),np.full(2*form.size,cfg["boundary_price"])]
        if cfg["move_first"]:
            residual=(np.stack(rows)-np.mean(rows,axis=0))*scale
        else:
            residual=(np.stack(rows)-rows[0])*scale
        cost+=float(np.sum(residual**2))
        if not jac:return cost,worst
        G,H=out[2:]
        arr=np.stack(pull)
        J=(arr-(np.mean(arr,axis=0) if cfg["move_first"] else arr[0]))*scale[None,:,None]
        J=J.reshape(-1,len(x))
        # Avoid dense normal products on the common tensor columns, which
        # the physical-disk observables do not use.
        active=np.r_[0,np.arange(o.k,len(x))]
        J=J[:,active]
        G[active]+=J.T@residual.ravel()
        H[np.ix_(active,active)]+=J.T@J
        return cost,worst,G,H
    if start is not None:
        z=clock_measures(start,o.k,.5)
        d=np.random.default_rng(197).normal(size=len(z))
        d/=np.linalg.norm(d)
        q,m=form.observe(.5,z,True)
        pred=m@d
        errors=[]
        for eps in [1.e-5,1.e-6,1.e-7]:
            fd=(form.observe(.5,z+eps*d)-form.observe(.5,z-eps*d))/(2*eps)
            a0=len(pred)-2*form.size

            errors.append([float(np.linalg.norm(fd[q]-pred[q])/max(np.linalg.norm(pred[q]),1.e-8)) for q in [
                slice(0,a0//4),slice(a0,None)]])
        log("ACTIVE_PULLBACK",error_columns=["area","boundary"],errors=errors,blocks=cfg["measure_price"],boundary=cfg["boundary_price"])
        if np.min(np.max(errors,axis=1))>.0001:raise ValueError("physical four-measure adjoint")
    o.evaluate=evaluate

def controlled(o,x):
    import time
    from scipy.linalg import cho_factor,cho_solve
    cfg=o.cfg;mu=cfg["mu"]
    start=time.monotonic()
    for j in range(cfg["steps"]):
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
    v=np.load(p,allow_pickle=False);cap.sh.seeds=v["seed"];K=float(cfg["pole_curvature"]);KBASE=reference_curvature(cfg,cap.sh.seeds[0]);install_target()
    Z=v["X"].copy();before=[]
    assert "K" in v and int(v["mixed_factor"])==2
    K=float(v["K"])
    if "free_pole" not in v:
        assert K<0 and float(v["orientation"])==1.
        Z[:,1]+=.5*np.log(-K)
    Z,coeff=lift_polar_fields(cfg,Z,v["M"])
    Z[:,-1]=K
    polar_audit(cfg,Z,np.linspace(0,1,4))
    x=np.r_[K,expand_tensor(coeff,cfg),Z.ravel()];rows=[]
    log("FREE_GAUSS_START",K=float(K),controls=Z[:,:3].tolist())
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        y=hits(np.array(cfg["knots"]),cfg["off"]);y=np.unique(np.r_[y,cfg["ys"]])
        n=cfg["nodes"];s=n/2*cfg["offset"]/cfg["angles"]
        idx=np.unique(np.r_[0,n//4,np.rint((n//2*np.arange(cfg["angles"])/cfg["angles"]+s)%(n//2)),
                      np.rint(np.array(cfg["xs"])*n/8)]).astype(int)
        if j==0:
            t0=np.arange(9)/8
            V,det=cap.inspect(cfg,t0,CubicSpline(np.linspace(0,1,4),Z,axis=0)(t0),16,expand_tensor(coeff,cfg))
            log("TRUE_TIME_INPUT",det=det,checks=V)
        o=cap.Block(cfg,y,idx)
        def checkpoint(z,iteration,cost,mu):
            path=out/"compatible-pole-live.npz";temp=out/"compatible-pole-live.tmp"
            with temp.open("wb") as handle:
                np.savez_compressed(handle,X=np.column_stack([z[o.k:].reshape(4,-1)[:,:-1],np.full(4,z[0])]),M=z[1:o.k],seed=cap.sh.seeds,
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
        if j==0:
            v=compare_measures(cfg,x,o.k,"input",np.arange(5)/4)
            w=compare_measures(cfg,x,o.k,"input-refined",np.array([0.,.5,1.]),True)
            log("MEASURE_REFINEMENT",group="input",error=np.max(abs(v[::2]-w),axis=(0,2)).tolist())
        attach_measures(o,cfg,x if j==0 else None)
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=controlled(o,x)
        K=float(x[0]);X=x[o.k:].reshape(4,-1).copy();X[:,-1]=K;M=x[1:o.k];times=o.times
        size=o.k
        del o
        polar_audit(cfg,X,times)
        p=out/f"compatible-pole-{j}.npz"
        np.savez_compressed(p,X=X,M=M,seed=cap.sh.seeds,times=times,K=K,free_pole=True,KBASE=KBASE,mixed_factor=2,orientation=ORIENT,modes=cfg["modes"])
        clocks=np.arange(9)/8;F=CubicSpline(times,X,axis=0)(clocks)
        V,det=cap.inspect(cfg,clocks,F,16,M)
        for r,a in zip(V,CubicSpline(times,X,axis=0)(np.arange(17)/16)):
            u=transform(a)
            r["pole"]=u[:3].tolist();r["mixed"]=float(u[-1]/2);r["mixed_coefficient"]=float(u[-1])
        row=dict(stage=j,sha=hashlib.sha256(p.read_bytes()).hexdigest(),checks=V,det=det,K=float(K))
        rows.append(row);log("COMPATIBLE_POLE",**row)
        (out/"compatible.json").write_text(json.dumps(rows))
        v=compare_measures(cfg,x,size,f"output-{j}",np.arange(9)/8)
        w=compare_measures(cfg,x,size,f"output-{j}-refined",np.arange(9)/8,True)
        log("MEASURE_REFINEMENT",group=f"output-{j}",error=np.max(abs(v-w),axis=(0,2)).tolist())
        for key in ["spec","focus"]:
            for _,y,p in sorted([q[key] for q in V],reverse=True)[:4]:
                cfg["ys"].append(y);cfg["xs"].append(p)
if __name__=="__main__":main()
