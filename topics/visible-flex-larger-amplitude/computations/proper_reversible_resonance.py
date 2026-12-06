"""Replay the proper-reversible nonplanar cap continuation on an R1365 input.

Run with the published R1365 degree-14 NPZ and radius NPZ. The original
199e704e_normal_closed_gc, 199e704e_spherical_dirichlet, and
199e704e_normal_closed_world modules must be importable from the computations
directory. Each JSON line reports a finite Fourier or Cartesian sample.
The diameter is sampled and the raw weld residual measures uncorrected
closure. No line certifies a reach bound or a complete closed flex.
"""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from numpy.polynomial import Polynomial, Legendre
from scipy.integrate import solve_bvp
from scipy.interpolate import CubicHermiteSpline
from scipy.linalg import qr, solve, svd
from scipy.optimize import brentq
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist

gc=importlib.import_module("199e704e_normal_closed_gc")
original_world=importlib.import_module("199e704e_normal_closed_world")





class Design(gc.Whole):
    def __init__(self,a,src,control):
        super().__init__(a,src)
        self.control=np.array(control)
        t=Polynomial([0.,1.]); h=64*t**3*(1-t)**3
        self.bumps=[h*Legendre.basis(k,domain=[0,1]).convert(kind=Polynomial) for k in range(len(control))]
    def radial(self,x,W):
        if W<=.03: raise ValueError('nonpositive collar length')
        r,p,K,L=super().radial(x,W); acc=-r*K
        for v,f in zip(self.control,self.bumps):
            r+=v*f(x);p-=v*f.deriv()(x)/L;acc+=v*f.deriv(2)(x)/L**2
        if np.min(r)<=.2:raise ValueError('radius below design range')
        return r,p,-acc/r,L


def quick_geometry(s,z,steps=240):
    """Independent low-order Cartesian reconstruction for search, not a bound."""
    B=s.B;j=s.j;co,rho,W=s.basis(z.p);q=B.phi
    ff=np.fft.rfft(-rho[:,None]*np.stack((np.cos(q),np.sin(q)),axis=1),axis=0)/len(q)
    cf=np.zeros_like(ff);cf[1:]=ff[1:]/(1j*np.arange(1,len(ff))[:,None])
    e=np.exp(1j*q[:,None]*np.arange(len(ff)));e[:,1:-1]*=2
    gamma=(e@cf).real;X=np.c_[0*q,gamma];b=np.tile([-1.,0.,0.],(len(q),1));T=np.c_[0*q,-np.cos(q),-np.sin(q)];N=np.cross(b,T)
    frame=np.stack((X,b,T,N));grid=np.linspace(0,1,2*steps+1);Y=z.sol(grid)
    r,p,K,L=s.radial(grid,W);n=B.Z@Y[:j+1];m=B.S@Y[j+1:];l=(K+m*m)/n
    cv=abs((l+n)/2)+np.hypot((l-n)/2,m)
    radmax=float(np.linalg.norm(X,axis=-1).max())
    def rhs(f,i):
        X,b,T,N=f;ll=l[:,i,None];mm=m[:,i,None]
        return L*np.stack((-b,-ll*N,-mm*N,ll*b+mm*T))
    h=1/steps
    for k in range(steps):
        i=2*k;a=rhs(frame,i);b=rhs(frame+h*a/2,i+1);c=rhs(frame+h*b/2,i+1);d=rhs(frame+h*c,i+2)
        frame+=h*(a+2*b+2*c+d)/6
        radmax=max(radmax,float(np.linalg.norm(frame[0],axis=-1).max()))
    Q=q+B.S@(co/(B.k*B.r));B.disc=s.cap
    v,C,ell,ell1,res=original_world.cap_record(B,z.p,q,96)
    xcap=original_world.transform(C[:,0],q)
    endcap=original_world.transform(C[-1,0],Q)
    # Polar disk samples are material angles Q, so their mean axial seam shift
    # is evaluated on the same labels as the integrated shoulder.
    shift=float(np.mean(frame[0,:,0]-endcap[:,0]));xcap[:,:,0]+=shift;endcap[:,0]+=shift
    radmax=max(radmax,float(np.linalg.norm(xcap,axis=-1).max()))
    seam=float(np.linalg.norm(frame[0]-endcap,axis=-1).max())
    return dict(curvature=float(cv.max()),diameter=2*radmax,CD=float(2*radmax*cv.max()),seam=seam,
                rmin=float(r.min()),rmax=float(r.max()),width=float(W),rho_min=float(rho.min()),rho_max=float(rho.max()),
                co=co.tolist(),cap_mean=float(z.y[0,-1]-s.ends(z.p)[2]),pole_shift=shift,
                smooth_curvature=float(cv.max()+np.log(np.exp((cv-cv.max())*30).sum())/30))


def odd_cap_port(cap, height, modes, target_angles):
    """Differentiate the spherical Darboux disk in the sine Dirichlet sector."""
    solution = cap.solve(height)
    if not np.isfinite(solution["residual"]) or solution["residual"] > 1e-8:
        raise ValueError("base spherical disk failed")
    base, interior, edge, scale = cap.low
    value = base + interior @ solution["u"] + edge @ height
    K, nr = cap.K, cap.nr
    # Coefficients for sin(2i theta) cos(2j theta), also accounting for
    # negative difference frequencies with their correct sign.
    product = np.zeros((modes, K+1, K+1))
    for i in range(K+1):
        for j in range(K+1):
            if 1 <= i+j <= modes:
                product[i+j-1,i,j] += .5
            if 1 <= abs(i-j) <= modes:
                product[abs(i-j)-1,i,j] += .5*np.sign(i-j)

    def jacobian(V):
        aa, bb, cc, gg, hh = value
        def odd_even(odd, even):
            return np.einsum("kij,tim,tj->tkm",product,odd,even,optimize=True)
        def even_odd(odd, even):
            return np.einsum("kij,ti,tjm->tkm",product,odd,even,optimize=True)
        # In a sine-height variation, the rr, qq and radial derivative packets
        # change cosine to sine. The mixed/azimuth packets change sine to
        # minus cosine because they contain one angular derivative.
        out = odd_even(V[0],cc) + odd_even(V[2],aa) + 2*even_odd(bb,V[1])
        out += 2*(cap.d*scale[:,None,None])**2 * (
            odd_even(V[3],gg)-even_odd(hh,V[4])
        )
        weights = cap.t[:,None] ** np.maximum(0,np.arange(1,modes+1)-1)[None,:]
        return (out/weights[:,:,None]).reshape(nr*modes,-1)

    selector = slice(nr,(modes+1)*nr)
    Ju = jacobian(interior[...,selector])
    Je = jacobian(edge[...,:modes])
    correction = solve(Ju,-Je)

    base, interior, edge, lam = cap.end
    end = (base + interior @ solution["u"] + edge @ height)[:,0]
    d = (edge[...,:modes] + interior[...,selector] @ correction)[:,0]
    freq = 2*np.arange(K+1)
    co = np.cos(target_angles[:,None]*freq)
    si = np.sin(target_angles[:,None]*freq)
    c = co@end[2]
    b = si@end[1]
    g = co@end[3]
    h = si@end[4]
    dc = si@d[2]
    db = -(co@d[1])
    dg = si@d[3]
    dh = -(co@d[4])
    nz = np.sqrt(1-(g*g+h*h)/lam[0]**2)
    den = lam[0]**2*nz
    dden=-(g[:,None]*dg+h[:,None]*dh)/nz[:,None]
    dn = (dc-(c/den)[:,None]*dden)/den[:,None]
    dm = (db-(b/den)[:,None]*dden)/den[:,None]
    return dn,dm,float(np.max(np.abs(Ju@correction+Je)))


class OddResponse:
    def __init__(self,state,radius,modes,need_port=True):
        data=state if isinstance(state,dict) else np.load(state)
        self.j=modes
        self.base_j=int(data["modes"])
        args=SimpleNamespace(modes=self.base_j,R=float(data["R"]),p=float(data["p"]),
            hold="width",gap=float(data["gap"]),cap_order=int(data["cap_order"]),waist=Path(radius))
        if "radial_design" in data:
            self.whole=Design(args,data,data["radial_design"])
        else:
            self.whole=gc.Whole(args,data)
        self.B=B=self.whole.B
        co,rho,width=self.whole.basis(self.whole.par)
        self.width=width
        self.clock=B.phi+B.S@(co/(B.k*B.r))
        self.waist_factor=B.r/rho
        self.base=CubicHermiteSpline(data["bvp_nodes"],data["bvp_fields"].T,data["bvp_rate"].T)
        k=2*np.arange(1,modes+1)
        self.sine=np.sin(B.phi[:,None]*k)
        self.cosine=np.column_stack((np.ones(B.ng),np.cos(B.phi[:,None]*k)))
        self.sinproj=2*self.sine.T/B.ng
        self.cosproj=2*self.cosine.T/B.ng
        self.cosproj[0]*=.5
        angle_fft=np.fft.irfft(1j*np.arange(B.ng//2+1)[:,None]*
                    np.fft.rfft(np.eye(B.ng),axis=0),n=B.ng,axis=0)
        self.dcos=np.column_stack((np.zeros(B.ng),-self.sine*k))
        self.dproject=self.cosproj@(self.waist_factor[:,None]*angle_fft)
        H=self.whole.par[self.base_j-1:2*self.base_j-1]
        if need_port:
            dn,dm,self.polar_residual=odd_cap_port(self.whole.cap,H,modes,self.clock)
            self.cap=np.vstack((self.sinproj@dn,self.cosproj@dm))
        self.grid=data["bvp_nodes"]

    def matrices(self,x):
        B=self.B
        x=np.atleast_1d(x)
        y=self.base(x).T
        n=B.Z@y[:self.base_j+1]
        m=B.S@y[self.base_j+1:]
        r,p,K,L=self.whole.radial(x,self.width)
        ell=(K+m*m)/n
        count=len(x)
        A=np.empty((count,2*self.j+1,2*self.j+1))
        left=np.column_stack((self.sine,np.zeros_like(self.cosine)))
        right=np.column_stack((np.zeros_like(self.sine),self.cosine))
        d_right=np.column_stack((np.zeros_like(self.sine),self.dcos))
        for i in range(count):
            dl=-(ell[:,i]/n[:,i])[:,None]*left+(2*m[:,i]/n[:,i])[:,None]*right
            J1=self.sinproj@(self.waist_factor[:,None]*d_right+p[i]*(dl-left))
            J2=self.dproject@dl-2*p[i]*self.cosproj@right
            A[i]=(-L/r[i])*np.vstack((J1,J2))
        return A

    def principal(self,steps):
        # QR keeps the whole regular cap subspace, including the exponentially
        # growing angular modes. It avoids a cancellation-prone single shot.
        x=np.linspace(1.,0.,2*steps+1)
        A=self.matrices(x)
        Q,R=qr(self.cap,mode="economic")
        Q*=np.where(np.diag(R)<0,-1.,1.)
        step=-1./steps
        for j in range(steps):
            u=A[2*j]@Q
            v=A[2*j+1]@(Q+step*u/2)
            w=A[2*j+1]@(Q+step*v/2)
            f=A[2*j+2]@(Q+step*w)
            Q+=step*(u+2*v+2*w+f)/6
            if j%4==3 or j+1==steps:
                Q,R=qr(Q,mode="economic")
                Q*=np.where(np.diag(R)<0,-1.,1.)
        U,S,Vh=svd(Q[:self.j],full_matrices=False)
        modes=(Q@Vh.T).T
        mode=modes[-1]
        angle=self.B.phi
        rho=self.B.r/self.waist_factor
        delta_x=[]
        closure=[]
        for vector in modes:
            torsion=self.cosine@vector[self.j:]
            forcing=np.fft.rfft(rho*torsion)
            freq=np.arange(len(forcing))
            forcing[1]=0
            denominator=1.-freq.astype(float)**2
            denominator[1]=1.
            axial_slope=np.fft.irfft(forcing/denominator,n=len(angle))
            v=np.fft.rfft(rho*axial_slope)
            closure.append(float(v[0].real/len(angle)))
            v[0]=0.
            v[1:]/=1j*freq[1:]
            delta_x.append(float(np.ptp(np.fft.irfft(v,n=len(angle)))/2))
        sign,log=np.linalg.slogdet(Q[:self.j])
        return dict(minimum=float(S[-1]),spectrum=S.tolist(),sign=float(sign),logabs=float(log),
                    axial_half_spans=delta_x,axial_closure=closure,
                    waist_n=mode[:self.j].tolist(),waist_m=mode[self.j:].tolist(),
                    polar_residual=self.polar_residual)


class MixedPolarDisk:
    def __init__(self, even):
        self.even=even
        self.j=j=even.K
        self.nr=even.nr
        self.dim=2*j+1
        q=2*np.pi*np.arange(8*j+9)/(8*j+9)
        angular=self.basis(q)
        proj=angular.T*2/len(q)
        proj[0]/=2
        product=np.einsum("kq,qi,qj->kij",proj,angular,angular,optimize=True)
        self.product=np.rint(2*product)/2
        self.weights=even.t[:,None]**np.maximum(0,np.r_[np.arange(j+1),np.arange(1,j+1)]-1)
        self.low=self.pack(even.low)
        self.end=self.pack(even.end)
        self.last=None

    def basis(self,q):
        k=2*np.arange(1,self.j+1)
        return np.column_stack((np.ones(len(q)),np.cos(q[:,None]*k),np.sin(q[:,None]*k)))

    def pack(self,pieces):
        base,interior,edge,lam=pieces
        j=self.j
        def expand(V,skip):
            n=V.shape[-1]
            count=n+(n-skip)
            out=np.zeros((5,V.shape[1],2*j+1,count))
            for z in range(5):
                odd=z in (1,4)
                for k in range(j+1):
                    if k==0:
                        if not odd:
                            out[z,:,0,:n]=V[z,:,0,:]
                        continue
                    cosine=k if not odd else j+k
                    sine=j+k if not odd else k
                    out[z,:,cosine,:n]=V[z,:,k,:]
                    out[z,:,sine,n:]=(-1 if odd else 1)*V[z,:,k,skip:]
            return out
        b=np.zeros((5,base.shape[1],2*j+1))
        b[:,:,0]=base[:,:,0]
        return b,expand(interior,self.nr),expand(edge,0),lam

    def solve(self,height,jacobian=False):
        j=self.j
        b,V,E,lam=self.low
        fixed=b+E@height
        K=self.even.d**2
        def product(a,v):
            if v.ndim==2:
                return np.einsum("kij,ni,nj->nk",self.product,a,v,optimize=True)
            return np.einsum("kij,ni,njm->nkm",self.product,a,v,optimize=True)
        def residual(u,der=None):
            A,B,C,G,H=fixed+V@u
            la=K*lam[:,None]**2
            if der is None:
                f=product(A,C)-product(B,B)+la*(product(G,G)+product(H,H))
                f[:,0]-=K*lam**4
                return (f/self.weights).ravel()
            f=product(C,der[0])+product(A,der[2])-2*product(B,der[1])
            f+=2*la[:,:,None]*(product(G,der[3])+product(H,der[4]))
            return (f/self.weights[:,:,None]).reshape(self.nr*self.dim,-1)
        u=np.zeros(V.shape[-1]) if self.last is None else self.last.copy()
        for _ in range(20):
            f=residual(u)
            if np.max(np.abs(f))<1e-13:break
            step=solve(residual(u,V),-f,assume_a="gen")
            norm=np.linalg.norm(f)
            damping=1.
            while damping>=1/4096 and np.linalg.norm(residual(u+damping*step))>=norm:
                damping/=2
            if damping<1/4096:break
            u+=damping*step
        err=np.max(np.abs(residual(u)))
        if not np.isfinite(err) or err>1e-8:
            raise ArithmeticError(f"mixed spherical polar Darboux residual {err}")
        self.last=u.copy()
        derivative=solve(residual(u,V),-residual(u,E)) if jacobian else None
        return u,derivative,float(err)

    def port(self,height,Q,jacobian=False):
        u,du,err=self.solve(height,jacobian)
        b,V,E,lam=self.end
        A=self.basis(Q)
        value=(b+V@u+E@height)[:,0]
        B,C,G,H=A@value[1],A@value[2],A@value[3],A@value[4]
        nz=np.sqrt(1-(G*G+H*H)/lam[0]**2)
        den=lam[0]**2*nz
        n=C/den
        m=B/den
        if not jacobian:return n,m,err
        variation=(E+V@du)[:,0]
        db,dc,dg,dh=[A@variation[z] for z in (1,2,3,4)]
        dden=-(G[:,None]*dg+H[:,None]*dh)/nz[:,None]
        return n,m,err,(dc-n[:,None]*dden)/den[:,None],(db-m[:,None]*dden)/den[:,None]


def tangent(model,x):
    j=model.j
    rec=model.principal(620)
    u=np.array(rec["waist_n"]);u/=np.linalg.norm(u)
    w=np.array(rec["waist_m"]);w/=np.linalg.norm(w)
    def fun(x,y,p):
        return np.einsum("xij,jx->ix",model.matrices(x),y)
    def bc(a,b,p):
        return np.r_[a[:j]-p[-1]*u,b-model.cap@p[:j],w@a[j:]-1]
    y=np.zeros((2*j+1,len(x)))
    z=solve_bvp(fun,bc,x,y,p=np.zeros(j+1),tol=8e-6,bc_tol=1e-9,max_nodes=1400)
    if not z.success:raise ArithmeticError(z.message)
    return z,w


class FullClosed:
    def __init__(self,path,radius,index,do_tangent=True):
        self.seed=s=dict(np.load(path))
        self.j=j=int(s["modes"]);self.size=n=2*j+1
        self.ref=b=OddResponse(s,radius,j,need_port=do_tangent)
        self.cap=MixedPolarDisk(b.whole.cap)
        self.angular=self.cap.basis(b.B.phi)
        self.proj=2*self.angular.T/b.B.ng;self.proj[0]/=2
        phi_der=np.fft.irfft(1j*np.arange(b.B.ng//2+1)[:,None]*np.fft.rfft(np.eye(b.B.ng),axis=0),n=b.B.ng,axis=0)
        self.diff=self.proj@(b.waist_factor[:,None]*phi_der)
        self.dm=self.diff@self.angular
        self.width=float(s["x"][-1]);self.control=np.array(s.get("radial_design",np.zeros(6)))
        self.index=index;t=Polynomial([0.,1.])
        self.bump=64*t**3*(1-t)**3*Legendre.basis(index,domain=[0,1]).convert(kind=Polynomial)
        self.H0=b.whole.par[j-1:2*j-1]
        self.cache={}
        self.x=np.unique(np.r_[np.linspace(0,1,130),s["bvp_nodes"]])
        if do_tangent:self.mode,self.norm=tangent(b,self.x)
        self.even_corrected=None

    def correct_even(self,tol=2e-6):
        j=self.j;n=self.size
        rows=np.r_[np.arange(j+1),n+j+1+np.arange(j)]
        def lift(y,p):
            Y=np.zeros((2*n,y.shape[1]));Y[rows]=y
            return Y,np.r_[p,np.zeros(j+1)]
        def fun(x,y,p):
            Y,P=lift(y,p);return self.field(x,Y,P)[rows]
        def jac(x,y,p):
            Y,P=lift(y,p);A=self.field(x,Y,P,True)
            return A[rows][:,rows],np.zeros((n,j,len(x)))
        def bc(a,b,p):
            P=np.r_[p,np.zeros(j+1)]
            return np.r_[a[j+1:],b-self.end(P)[0][rows]]
        def bj(a,b,p):
            P=np.r_[p,np.zeros(j+1)];A=np.zeros((n+j,n));B=np.zeros_like(A);D=np.zeros((n+j,j))
            A[:j,j+1:]=np.eye(j);B[j:]=np.eye(n);D[j:]=-self.end(P)[1][rows,:j]
            return A,B,D
        z=solve_bvp(fun,bc,self.x,self.ref.base(self.x).T,p=self.H0,
                    fun_jac=jac,bc_jac=bj,tol=tol,bc_tol=1e-10,max_nodes=1500)
        if not z.success:raise ArithmeticError("full mean even BVP: "+z.message)
        self.even_corrected=z
        self.H0=z.p
        return float(np.max(abs(z.sol(self.x)-self.ref.base(self.x).T)))

    def radial(self,x,delta):
        r,p,K,L=self.ref.whole.radial(x,self.width)
        acc=-r*K+delta*self.bump.deriv(2)(x)/L**2
        r=r+delta*self.bump(x)
        p=p-delta*self.bump.deriv()(x)/L
        return r,p,-acc/r,L

    def field(self,x,y,p,linear=False):
        n=self.size;A=self.angular
        r,v,K,L=self.radial(x,p[-1])
        N=A@y[:n];M=A@y[n:];ell=(K+M*M)/N
        factor=-L/r
        if not linear:
            return factor*np.vstack((self.dm@y[n:]+v*(self.proj@ell-y[:n]),self.diff@ell-2*v*y[n:]))
        def mult(P,a):
            return np.einsum("ia,ax,aj->ijx",P,a,A,optimize=True)
        a=-ell/N;b=2*M/N;I=np.eye(n)[:,:,None]
        J=np.empty((2*n,2*n,len(x)))
        J[:n,:n]=v*(mult(self.proj,a)-I)
        J[:n,n:]=self.dm[:,:,None]+v*mult(self.proj,b)
        J[n:,:n]=mult(self.diff,a)
        J[n:,n:]=mult(self.diff,b)-2*v*I
        return factor*J

    def jac(self,x,y,p):
        J=self.field(x,y,p,True);G=np.zeros((J.shape[0],len(p),len(x)))
        h=np.zeros_like(p);h[-1]=1e-7
        G[:,-1]=(self.field(x,y,p+h)-self.field(x,y,p-h))/(2e-7)
        return J,G

    def end(self,p):
        key=p[:-1].tobytes()
        if key not in self.cache:
            n,m,err,dn,dm=self.cap.port(p[:-1],self.ref.clock,True)
            value=np.r_[self.proj@n,self.proj@m]
            jac=np.vstack((self.proj@dn,self.proj@dm))
            if len(self.cache)>20:self.cache.clear()
            self.cache[key]=value,jac,err
        return self.cache[key]

    def bc(self,a,b,p):
        j=self.j;n=self.size
        return np.r_[a[j+1:n],a[n+j+1:],b-self.end(p)[0],self.norm@a[n:n+j+1]-self.amp]

    def bcjac(self,a,b,p):
        j=self.j;n=self.size;d=2*n;k=len(p);rows=d+k
        A=np.zeros((rows,d));B=np.zeros_like(A);D=np.zeros((rows,k))
        A[:j,j+1:n]=np.eye(j);A[j:2*j,n+j+1:]=np.eye(j)
        B[2*j:2*j+d]=np.eye(d)
        D[2*j:2*j+d,:-1]=-self.end(p)[1]
        A[-1,n:n+j+1]=self.norm
        return A,B,D

    def run(self,amplitude,previous=None,tol=1.4e-5):
        self.amp=amplitude;j=self.j;n=self.size
        if previous is None:
            x=self.x;even=self.even_corrected.sol(x) if self.even_corrected is not None else self.ref.base(x).T
            odd=self.mode.sol(x)*amplitude
            y=np.zeros((2*n,len(x)));y[:j+1]=even[:j+1];y[j+1:n]=odd[:j]
            y[n:n+j+1]=odd[j:];y[n+j+1:]=even[j+1:]
            p=np.r_[self.H0,amplitude*self.mode.p[:-1],0.]
        else:
            ratio=amplitude/float(previous["amplitude"])
            x=previous["nodes"];y=previous["values"].copy();p=previous["parameters"].copy()
            y[j+1:n]*=ratio;y[n:n+j+1]*=ratio;p[j:2*j]*=ratio
        self.cache={}
        z=solve_bvp(self.field,self.bc,x,y,p=p,fun_jac=self.jac,bc_jac=self.bcjac,
            tol=tol,bc_tol=2e-9,max_nodes=1400)
        if not z.success:raise ArithmeticError(z.message)
        xx=np.linspace(0,1,330);v=z.sol(xx);r,rs,K,L=self.radial(xx,z.p[-1])
        N=self.angular@v[:n];M=self.angular@v[n:];ell=(K+M*M)/N
        C=np.max(abs((N+ell)/2)+np.hypot((N-ell)/2,M))
        return dict(amplitude=amplitude,parameters=z.p,nodes=z.x,values=z.y,rates=z.sol(z.x,1),
            max_residual=np.max(z.rms_residuals),max_bc=np.max(abs(self.bc(z.y[:,0],z.y[:,-1],z.p))),
            model_curvature=C,cap_residual=self.end(z.p)[2],width=self.width,base_control=self.control,
            index=self.index,phi=self.ref.B.phi,Q=self.ref.clock)


def fit(prior, radius, controls, modes, fixed_gap, tol=1.0e-5):
    args=SimpleNamespace(modes=modes,R=float(prior["R"]),p=float(prior["p"]),
        hold="gap",gap=fixed_gap,cap_order=max(6,min(9,modes+1)),waist=Path(radius))
    model=Design(args,prior,controls)
    inner=np.load(radius)
    L=model.B.ref.L
    W=float(prior["x"][-1])
    start=float(inner["arc_start"])
    stops=np.r_[0.,start+(L-start)*inner["radius_knots"],L]/(L+W)
    x=np.unique(np.r_[stops,np.linspace(0,1,123)])
    x=x[(x>=0)&(x<=1)]
    x=x[np.r_[True,np.diff(x)>1e-10]]
    sol=solve_bvp(model.field,model.bc,x,model.initial(x),p=model.par,
        fun_jac=model.fun_jac,bc_jac=model.bc_jac,tol=tol,bc_tol=2e-9,max_nodes=1800)
    if not sol.success:
        raise RuntimeError(sol.message)
    data=dict(x=sol.p,gap=float(fixed_gap),modes=modes,R=model.B.radius,p=model.B.p,
        radial=105,cap_order=args.cap_order,bvp_nodes=sol.x,bvp_fields=sol.y,
        bvp_rate=sol.sol(sol.x,1),radial_design=np.array(controls))
    obs=quick_geometry(model,sol,96)
    return data,{k:obs[k] for k in ("width","cap_mean","curvature","CD","diameter","rho_min","seam")}


def resized_base(base,new_order):
    d=dict(np.load(base));j=int(d["modes"]);k=new_order
    p=np.zeros(2*k);p[:j-1]=d["x"][:j-1];p[k-1:k-1+j]=d["x"][j-1:2*j-1];p[-1]=d["x"][-1]
    d["x"]=p
    for key in ("bvp_fields","bvp_rate"):
        y=d[key];Y=np.zeros((2*k+1,y.shape[1]));Y[:j+1]=y[:j+1];Y[k+1:k+j+1]=y[j+1:];d[key]=Y
    d["modes"]=k;d["cap_order"]=max(int(d["cap_order"]),9 if k<=12 else 10)
    return d


def refine(model,old,order,capnorm_tol):
    j=(len(old["parameters"])-1)//2;n=2*j+1;k=order;nn=2*k+1
    D=2*nn;delta=old["parameters"][-1]
    h=np.zeros(2*k);h[:j]=old["parameters"][:j];h[k:k+j]=old["parameters"][j:2*j]
    x=old["nodes"];s=old["values"];y=np.zeros((2*nn,len(x)))
    for b in (0,1):
        y[b*nn:b*nn+j+1]=s[b*n:b*n+j+1]
        y[b*nn+k+1:b*nn+k+1+j]=s[b*n+j+1:(b+1)*n]
    def fun(x,y,p):return model.field(x,y,np.r_[p,delta])
    def fj(x,y,p):return model.field(x,y,np.r_[p,delta],True),np.zeros((D,len(p),len(x)))
    def bc(a,b,p):return np.r_[a[k+1:nn],a[nn+k+1:],b-model.end(np.r_[p,delta])[0]]
    def bj(a,b,p):
        rows=D+2*k;A=np.zeros((rows,D));B=np.zeros_like(A);G=np.zeros((rows,2*k))
        A[:k,k+1:nn]=np.eye(k);A[k:2*k,nn+k+1:]=np.eye(k)
        B[2*k:]=np.eye(D);G[2*k:]=-model.end(np.r_[p,delta])[1];return A,B,G
    z=solve_bvp(fun,bc,x,y,p=h,fun_jac=fj,bc_jac=bj,tol=capnorm_tol,bc_tol=2e-10,max_nodes=1400)
    if not z.success:raise ArithmeticError(z.message)
    return dict(parameters=np.r_[z.p,delta],values=z.y,rates=z.sol(z.x,1),nodes=z.x,index=model.index,
        amplitude=np.linalg.norm(z.y[nn:nn+k+1,0]),width=model.width,base_control=model.control,
        max_residual=np.max(z.rms_residuals),max_bc=np.max(abs(bc(z.y[:,0],z.y[:,-1],z.p))))


def world(b,data,nq=96,nr=96,ns=520,save=None):
    n=b.size;j=b.j;par=data['parameters'];q=2*np.pi*np.arange(nq)/nq
    U,unused,res=b.cap.solve(par[:-1])
    rad=np.linspace(0,1,2*nr+1);t=np.maximum(rad,1e-8)**2
    vs=[];scales=[]
    for block in np.array_split(t,max(1,int(np.ceil(len(t)/40)))):
        base,V,E,sc=b.cap.pack(b.cap.even.packets(block))
        vs.append(base+V@U+E@par[:-1]);scales.append(sc)
        del V,E,base
    values=np.concatenate(vs,axis=1);lam=np.concatenate(scales)
    angular=b.cap.basis(q)
    a,m,c,g,h=values@angular.T
    nz=np.sqrt(1-(g*g+h*h)/lam[:,None]**2)
    aa,bb,cc=[v/(lam[:,None]**2*nz) for v in (a,m,c)]
    F=np.zeros((4,nq,3));F[1,:,1]=np.cos(q);F[1,:,2]=np.sin(q)
    F[2,:,1]=-np.sin(q);F[2,:,2]=np.cos(q);F[3,:,0]=1.
    rings=[F[0].copy()]
    pole_frames=F.copy()
    freq=np.fft.rfftfreq(nq)*nq
    def diff(v,degree=1):
        return np.fft.irfft(np.fft.rfft(v,axis=0)*(1j*freq[:,None])**degree,n=nq,axis=0)
    worst=[0.,0.];kappa=0.;radial_normal=np.inf
    def record(r,L,side):
        nonlocal kappa,radial_normal
        X,S,T,Nu=F
        rings.append(X.copy())
        Xq=diff(X);Sq=diff(S);Xqq=diff(X,2)
        dot=lambda a,b:np.sum(a*b,axis=-1)
        e=dot(S,S);f=dot(S,Xq);G=dot(Xq,Xq)
        scale=G/(r*r)
        worst[side]=max(worst[side],np.max(abs((e+scale-2)/2)+np.hypot((e-scale)/2,f/r)))
        normal=np.cross(S,Xq);normal/=np.linalg.norm(normal,axis=1)[:,None]
        ll=dot(Nu,normal)*L;mm=dot(Sq,normal);nn=dot(Xqq,normal)
        det=e*G-f*f;tr=(G*ll-2*f*mm+e*nn)/det
        kappa=max(kappa,np.max((abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(ll*nn-mm*mm)/det)))/2))
        den=dot(normal[:,1:],normal[:,1:]);keep=den>1e-12
        radial_normal=min(radial_normal,np.min(dot(X[:,1:],normal[:,1:])[keep]/den[keep]))
    def step(F,h,i,L,M,sc):
        def rate(F,i):
            X,S,T,N=F;l=L[i,:,None];m=M[i,:,None]
            return sc[i]*np.stack((S,l*N,m*N,-l*S-m*T))
        A=rate(F,i);B=rate(F+h*A/2,i+1);C=rate(F+h*B/2,i+1);D=rate(F+h*C,i+2)
        return F+h*(A+2*B+2*C+D)/6
    for i in range(nr):
        F=step(F,1/nr,2*i,aa,bb,lam)
        if i%max(1,nr//20)==0 or i+1==nr:record(lam[2*i+2]*rad[2*i+2],aa[2*i+2],0)
    cap_frame=F.copy();cap_ports=np.stack((aa[-1],bb[-1],cc[-1]))
    phi=q.copy();co,_,_=b.ref.whole.basis(b.ref.whole.par);B=b.ref.B
    for _ in range(12):
        der=1+np.cos(phi[:,None]*B.k)@co/B.r
        phi-=(phi+np.sin(phi[:,None]*B.k)@(co/(B.k*B.r))-q)/der
    A=b.cap.basis(phi)
    radius_source=np.load(b.ref.B.a.waist)
    end=b.ref.B.ref.L;start=float(radius_source["arc_start"])
    breaks=np.unique(np.r_[0.,start+(end-start)*radius_source["radius_knots"],end,end+b.width])/(end+b.width)
    breaks=breaks[np.r_[True,np.diff(breaks)>1e-12]]
    cells=np.r_[np.concatenate([np.linspace(a,d,max(1,int(np.ceil(ns*(d-a))))+1)[:-1]
            for a,d in zip(breaks[:-1],breaks[1:])]),1.][::-1]
    x=np.empty(2*len(cells)-1);x[::2]=cells;x[1::2]=(cells[1:]+cells[:-1])/2
    Y=CubicHermiteSpline(data['nodes'],data['values'].T,data['rates'].T)(x)
    nn=Y[:,:n]@A.T;m=Y[:,n:]@A.T
    radius,p,K,L=b.radial(x,par[-1]);l=(K[:,None]+m*m)/nn
    cap_fit=np.max(abs(cap_ports-np.stack((l[0],m[0],nn[0]))),axis=1)
    sc=np.zeros(len(x))+L
    for i,hx in enumerate(-np.diff(cells)):
        F=step(F,hx,2*i,l,m,sc)
        if i%max(1,(len(cells)-1)//55)==0 or i+2==len(cells):record(radius[2*i+2],l[2*i+2],1)
    pos,sdir,tan,normal=F
    axis=pos[0]-pos[nq//2];axis[0]=0;axis/=np.linalg.norm(axis)
    orient=np.array([[1.,0.,0.],axis,np.cross([1.,0,0],axis)])
    F=F@orient.T
    R=np.array(rings)@orient.T
    xc=(F[0,0,0]+F[0,nq//2,0])/2
    R[:,:,0]-=xc;F[0,:,0]-=xc
    A=np.array([-1.,1.,-1.]);opp=(-np.arange(nq))%nq
    weld=[]
    for k,sign in enumerate([1,-1,-1,1]):
        weld.append(np.linalg.norm(F[k]-sign*F[k,opp]*A,axis=1).max())
    rA=R*np.array(A);marks=0.;six=0;markloc=None
    for i,P in enumerate(R):
        Q=np.roll(P,-nq//4,axis=0)
        horizontal=(abs(P[:,1])-abs(Q[:,2]))**2+(abs(P[:,2])-abs(Q[:,1]))**2
        d4=horizontal+(abs(P[:,0])-abs(Q[:,0]))**2
        d6=horizontal+(P[:,0]-Q[:,0])**2
        lk=np.minimum(abs(Q[:,1]*P[:,2]),abs(Q[:,2]*P[:,1]))
        valid=(lk>=-P[:,0]*Q[:,0])&(2*xc*xc>=d6)
        if np.any(valid):six=max(six,np.sqrt(d6[valid].max()))
        v4=np.sqrt(d4.max())
        if v4>marks: marks=v4;markloc=(i,int(np.argmax(d4)))
    pts=np.r_[R.reshape(-1,3),rA.reshape(-1,3)]
    hull=ConvexHull(pts);D=pdist(pts[hull.vertices]).max()
    if save:np.savez_compressed(save,full_north=R,north_at_exit=F,q=q)
    return dict(gram_disk=worst[0],gram_shoulder=worst[1],actual_C=kappa,diam_sample=D,
                sampled_CD=kappa*D,polar_axis=xc,normal_radial=radial_normal,
                raw_proper_weld=weld,raw_cap_ii=cap_fit.tolist(),four_mark=marks,six_mark=six,
                marked_ratio_sample=max(marks,six)/D,mark_location=markloc,
                waist_x_span=np.ptp(F[0,:,0])/2,waist_qdiag=F[0,nq//8].tolist(),
                waist_radii=[np.hypot(*F[0,u,1:]) for u in [0,nq//4]])


def main(args):
    expected_seed="6db4614204db812a22bcd2659e288e80eae007a2fb014cf99c05dc97eba288ee"
    expected_radius="b711b6486b1dbbf50035d1b25d2dac725722f334e611cc14f926b407ea67ef2e"
    for path,digest in ((args.seed,expected_seed),(args.radius,expected_radius)):
        if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
            raise ValueError("R1365 input digest mismatch for "+str(path))
    folder=args.out
    folder.mkdir(parents=True,exist_ok=True)
    target=float(np.load(args.seed)["gap"])
    baseline=dict(np.load(args.seed))
    def control(b):
        return np.array([-.016,b,0.,.008,.01,0.])
    for b in (.008,.016,.023):
        baseline,_=fit(baseline,args.radius,control(b),6,target,1.3e-5)
    baseline,_=fit(baseline,args.radius,control(.023),8,target,1.3e-5)
    results={}
    def evans(b):
        nonlocal baseline
        baseline,geom=fit(baseline,args.radius,control(b),8,target,2.e-6)
        jacobi=OddResponse(baseline,args.radius,8).principal(950)
        results[b]=(baseline.copy(),geom,jacobi)
        return jacobi["sign"]*jacobi["minimum"]
    b=brentq(evans,.023,.025,xtol=1.e-11)
    base,geom,jacobi=results[b]
    initial=folder/"base-8.npz"
    np.savez_compressed(initial,**base)
    print(json.dumps(dict(stage="odd-root",beta=b,geometry=geom,odd=jacobi)),flush=True)
    m=FullClosed(initial,args.radius,1)
    even_correction=m.correct_even()
    sol=None
    for t in (.005,.02,.05,.1,.18):
        sol=m.run(t,sol,1.4e-5)
    np.savez_compressed(folder/"field-8.npz",**sol)
    print(json.dumps(dict(stage="design",even_correction=even_correction,
        radial_control=(m.control+np.eye(6)[1]*sol["parameters"][-1]).tolist(),
        width=m.width,waist_eta=sol["amplitude"])),flush=True)
    for k in [8,*args.orders]:
        if k!=8:
            higher=resized_base(initial,k)
            filename=folder/f"base-{k}.npz"
            np.savez_compressed(filename,**higher)
            m=FullClosed(filename,args.radius,1,do_tangent=False)
            sol=refine(m,sol,k,2e-6 if k<=14 else 8e-7)
            np.savez_compressed(folder/f"field-{k}.npz",**sol)
        metric=world(m,sol,args.nq,args.nr,args.ns)
        print(json.dumps(dict(stage="fixed-metric",modes=k,waist_eta=sol["amplitude"],
            gc_residual=sol["max_residual"],boundary_rows=sol["max_bc"],cartesian=metric)),flush=True)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seed",type=Path)
    parser.add_argument("radius",type=Path)
    parser.add_argument("out",type=Path)
    parser.add_argument("--orders",nargs="*",type=int,default=[10,12,14,16,18,20,22,24,26])
    parser.add_argument("--nq",type=int,default=160)
    parser.add_argument("--nr",type=int,default=100)
    parser.add_argument("--ns",type=int,default=900)
    main(parser.parse_args())

