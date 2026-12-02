"""A coercive common-metric recovery for one frozen torsion-free connection.

The sole unknown is a smooth contravariant symmetric field G, represented
in the actual material orthonormal frame. D_Gamma G and hG-P use physical
g0-area weights. A finite least-squares residual is a sampled upper reading.
The rank-selected Gamma is held fixed throughout each solve.
"""
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr

from r935_global_rational_Gauss_chart_and_full_time_Codazzi_operator import (
    adj,det2,normalized_to_frame,times,
)
from r935_optimize_the_archived_full_connection_on_one_common_affine_material import AMB
from r935_the_full_fixed_metric_cayley_equation_on_a_reflected_thick_sphere import radial


class Scalars:
    def __init__(self,x,p,J):
        self.x,self.p,self.J=x,p,J
        self.u=1./np.cosh(x)
        prof=radial(np.tanh(x),J)
        self.parts=[]
        start=0
        for m in range(J+1):
            v,d=prof[m]
            for ph in range(1 if m==0 else 2):
                sc=np.sqrt(2.) if m else 1.
                a=sc*(np.cos(m*p) if ph==0 else np.sin(m*p))
                b=m*sc*(-np.sin(m*p) if ph==0 else np.cos(m*p))
                k=v.shape[1]
                self.parts.append((slice(start,start+k*6),v,-d,a,b))
                start+=k*6
        self.size=start

    def apply(self,c):
        f,du,dp=(np.zeros((len(self.x),len(self.p),6)) for _ in range(3))
        for sl,v,d,a,b in self.parts:
            cs=c[sl].reshape(-1,6)
            v0=v@cs
            f+=v0[:,None,:]*a[None,:,None]
            du+=(d@cs)[:,None,:]*a[None,:,None]
            dp+=(v0/self.u[:,None])[:,None,:]*b[None,:,None]
        return f,du,dp

    def trans(self,f,du,dp):
        c=np.empty(self.size)
        for sl,v,d,a,b in self.parts:
            avg=lambda q,y:np.einsum("zpc,p->zc",q,y,optimize=False)
            cs=v.T@(avg(f,a)+avg(dp,b)/self.u[:,None])+d.T@avg(du,a)
            c[sl]=cs.ravel()
        return c


class Galerkin:
    def __init__(self,ref,Gamma,P,idx,J):
        # Compute geometric derivatives of the six smooth matrix fields
        # before sampling. B and all angular-frame columns are actual.
        self.idx=idx
        self.basis=Scalars(ref.x[idx],2*np.pi*np.arange(P.shape[1])/P.shape[1],J)
        self.h=det2(ref.B[idx])
        self.P=P[idx]
        cols=ref.frames[:,idx]
        self.a,self.b,self.c=cols[0,...,0],cols[1,...,0],cols[1,...,1]
        g=Gamma[idx]
        self.G=g
        mats=[]
        first=[]
        second=[]
        for C in AMB:
            H,raw=ref.ambient_generator(C)
            h=H[idx]
            d1,d2=normalized_to_frame(raw[:,idx],cols)
            mats.append(h)
            one=g[..., :,0,:]@h
            two=g[..., :,1,:]@h
            first.append(d1+one+adj(one))
            second.append(d2+two+adj(two))
        self.H,self.U,self.V=(np.stack(v,axis=-3) for v in (mats,first,second))
        x=ref.x[idx]
        dx=np.empty(len(x))
        dx[1:-1]=(x[2:]-x[:-2])/2
        dx[0]=(x[1]-x[0])/2
        dx[-1]=(x[-1]-x[-2])/2
        w=dx[:,None]*self.a*self.c/(np.cosh(x)[:,None]**2)
        self.w=np.sqrt(w/np.sum(w))[:, :,None,None]
        self.g0=np.stack((g[..., :,0,:]+adj(g[..., :,0,:]),g[..., :,1,:]+adj(g[..., :,1,:]),
                          times(self.h,np.eye(2))-self.P))
        self.r0=(self.g0*self.w).ravel()

    def combine(self,f,H):
        return np.einsum("xpc,xpcij->xpij",f,H,optimize=False)

    def back(self,f,H):
        return np.einsum("xpij,xpcij->xpc",f,H,optimize=False)

    def field(self,c):
        f,ds,dp=self.basis.apply(c)
        d1=ds/self.a[...,None]
        d2=(dp-self.b[...,None]*d1)/self.c[...,None]
        t=self.combine(f,self.H)
        u=self.combine(f,self.U)+self.combine(d1,self.H)
        v=self.combine(f,self.V)+self.combine(d2,self.H)
        return t,np.stack((u,v,times(self.h,t)))

    def matvec(self,c):
        return (self.field(c)[1]*self.w).ravel()

    def reverse(self,vec):
        u,v,h=vec.reshape(self.g0.shape)*self.w
        f=self.back(u,self.U)+self.back(v,self.V)+self.back(times(self.h,h),self.H)
        a=self.back(u,self.H)
        b=self.back(v,self.H)/self.c[...,None]
        return self.basis.trans(f,(a-self.b[...,None]*b)/self.a[...,None],b)

    def read(self,c,state_out=None):
        d,parts=self.field(c)
        solution=np.eye(2)+d
        lam=np.linalg.eigvalsh(solution)
        er=parts+self.g0
        if state_out is not None:
            state_out.update(inverse_metric=solution,metricity_derivative=er[:2],algebraic_metric_residual=er[2])
        energy=np.sum((er*self.w)**2,axis=(1,2,3,4))
        anti=(self.P-adj(self.P))/2
        l=np.linalg.eigvalsh((self.P+adj(self.P))/2)
        signed=l*np.sign(self.h)[...,None]
        psd=np.sum(np.minimum(signed,0.)**2,axis=-1)
        psd=np.where(self.h==0.,np.sum(l**2,axis=-1),psd)
        psd+=np.sum(anti**2,axis=(-2,-1))
        lower=float(np.sqrt(np.sum(psd*self.w[...,0,0]**2)))
        return dict(energy_norm=float(np.sqrt(np.sum(energy))),component_L2=np.sqrt(energy).tolist(),
                    initial_inverse_identity_energy=float(np.linalg.norm(self.r0)),
                    candidate_symmetric_G_eigenvalue_range=[float(np.min(lam)),float(np.max(lam))],
                    fraction_nodal_positive=float(np.mean(lam[...,0]>0.)),
                    algebraic_lower_for_positive_metric_L2=lower,
                    infinitesimal_metric_G_has_no_time_parameter=True)


def solve_common_elliptic(ref,Gamma,P,opt,on_level=None):
    levels=[]
    coefficients=[]
    n=len(ref.x)
    Js=opt.get("elliptic_degrees",[4,8])
    steps=opt.get("elliptic_latitude_stride",3)
    for i,J in enumerate(Js):
        idx=np.unique(np.r_[np.arange(i%steps,n,steps),0,n-1,n//2])
        sys=Galerkin(ref,Gamma,P,idx,int(J))
        L=LinearOperator((len(sys.r0),sys.basis.size),matvec=sys.matvec,rmatvec=sys.reverse,dtype=float)
        rng=np.random.default_rng(931840+i)
        u=rng.normal(size=sys.basis.size)
        v=rng.normal(size=len(sys.r0))
        f1=float(v@sys.matvec(u))
        f2=float(u@sys.reverse(v))
        test=abs(f1-f2)/max(1.,abs(f1),abs(f2))
        if test>5.e-10:
            raise ArithmeticError("elliptic common-metric Galerkin adjoint disagreed")
        sol=lsmr(L,-sys.r0,atol=1.e-8,btol=1.e-8,maxiter=int(opt.get("elliptic_lsmr",100)))
        partial=sys.read(sol[0])
        full=Galerkin(ref,Gamma,P,np.arange(n),int(J))
        state={} if on_level is not None else None
        levels.append(dict(degree=int(J),unknowns=sys.basis.size,training_latitudes=len(idx),adjoint_pair=[f1,f2],
                           adjoint_relative=test,lsmr_stop=int(sol[1]),iterations=int(sol[2]),condition_estimate=float(sol[6]),
                           training=partial,all_archived_material_nodes=full.read(sol[0],state)))
        coefficients.append(sol[0])
        if on_level is not None:
            on_level(levels[-1],sol[0],state)
    return levels,coefficients
