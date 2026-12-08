"""Real quaternion Fourier--Galerkin spin transformations on a registered torus.

Coordinates have period one. The mass is the actual reference area density.
The four-dimensional right-quaternion gauge is kept in every spectral solve.
"""
import numpy as np
from scipy.linalg import eigh
from scipy.spatial.transform import Rotation


def conj(x):
    out=x.copy()
    out[...,1:]*=-1
    return out


def mul(a,b):
    a,b=np.broadcast_arrays(a,b)
    scalar=a[...,0]*b[...,0]-np.sum(a[...,1:]*b[...,1:],axis=-1)
    vector=a[...,:1]*b[...,1:]+b[...,:1]*a[...,1:]+np.cross(a[...,1:],b[...,1:])
    return np.concatenate((scalar[...,None],vector),axis=-1)


def imag(v):
    return np.concatenate((np.zeros_like(v[...,:1]),v),axis=-1)


def coframe(tangent,q):
    return mul(mul(conj(q)[:,None],imag(tangent)),q[:,None])[...,1:]


def coframe_delta(tangent,q,dq):
    h=dq.shape[1]
    r=mul(conj(q)[:,None],imag(tangent))
    return 2*mul(r[:,:,None],dq[:,None])[...,1:] if h else np.empty((len(q),2,0,3))


def frame(tangent):
    u=tangent[:,0];v=tangent[:,1]
    a=u/np.linalg.norm(u,axis=1)[:,None]
    n=np.cross(u,v);n/=np.linalg.norm(n,axis=1)[:,None]
    return np.stack((a,np.cross(n,a),n),axis=2)


def align_to_frame(t0,t1,previous):
    world=frame(t1)@frame(t0).swapaxes(1,2)
    vr=Rotation.from_matrix(world).as_quat()
    q=conj(vr[:,[3,0,1,2]])
    q*=np.where(np.sum(q*previous,axis=1)<0,-1.,1.)[:,None]
    return q


class Waves:
    def __init__(self,k,m):
        freq=[(i,j) for i in range(k+1) for j in range(-m,m+1)
              if i or j>0]
        self.freq=np.array(freq,dtype=float)*2*np.pi
        self.size=1+2*len(freq)
    def evaluate(self,x):
        phase=x@self.freq.T
        c=np.cos(phase)*np.sqrt(2);s=np.sin(phase)*np.sqrt(2)
        B=np.column_stack((np.ones(len(x)),c,s))
        deriv=[np.column_stack((np.zeros(len(x)),-s*f,c*f)) for f in self.freq.T]
        return B,*deriv


class Dirac:
    def __init__(self,x,W,k,m):
        self.waves=Waves(k,m);B,Bx,By=self.waves.evaluate(x)
        self.B=B;self.Bx=Bx;self.By=By
        self.T=W[:,1:3];u,v=self.T[:,0],self.T[:,1]
        rho=np.linalg.norm(np.cross(u,v),axis=1)
        self.area=rho.mean();self.weight=rho/rho.sum();self.rho=rho
        self.mass=np.kron(B.T@(self.weight[:,None]*B),np.eye(4))
        qx=mul(imag(v)[:,None],np.eye(4)[None])
        qy=mul(imag(u)[:,None],np.eye(4)[None])
        Z=np.zeros((B.shape[1],4,B.shape[1],4))
        for a in range(4):
            for b in range(4):
                Z[:,a,:,b]=B.T@(qx[:,b,a,None]*Bx-qy[:,b,a,None]*By)/(len(x)*self.area)
        Z=Z.reshape(self.mass.shape)
        self.skew=float(np.max(np.abs(Z-Z.T)))
        self.K=(Z+Z.T)/2
    def force(self,c):
        q=self.B@c;dq=self.differential(c)
        return np.sum(q*dq,axis=1)/np.maximum(np.sum(q*q,axis=1),1e-24)
    def differential(self,c):
        a=mul(imag(self.T[:,1]),self.Bx@c)
        b=mul(imag(self.T[:,0]),self.By@c)
        return (a-b)/self.rho[:,None]
    def fit(self,target):
        return np.linalg.solve(self.mass,(self.B.T@(self.weight[:,None]*target)).ravel()).reshape(-1,4)
    def spectrum(self,V,guide,near=None):
        B=self.B
        weighted=B.T@((V*self.weight)[:,None]*B)
        K=self.K-np.kron(weighted,np.eye(4))
        val,vec=eigh(K,self.mass,driver='gvd')
        ref=self.fit(guide).ravel()
        dot=vec.T@(self.mass@ref)
        if len(dot)%4:raise ArithmeticError('quaternionic multiplicities')
        if near is not None:
            old,center=near
            dot=vec.T@(self.mass@old.ravel())
        # At a true crossing use the entire isolated quaternionic cluster.
        # Its spectral projector has a parallel derivative without dividing
        # by any internal multiplicity or arbitrarily selecting four columns.
        centers=np.mean(val.reshape(-1,4),axis=1)
        groups=np.split(np.arange(len(centers)),np.flatnonzero(np.diff(centers)>2e-8)+1)
        weights=[float(np.sum(dot.reshape(-1,4)[g]**2)) for g in groups]
        group=groups[int(np.argmax(weights))]
        use=np.arange(4*group[0],4*(group[-1]+1));hold=np.setdiff1d(np.arange(len(val)),use)
        c=vec[:,use]@dot[use]
        c/=np.sqrt(c@self.mass@c)
        center=float(np.mean(val[use]))
        gap=float(np.min(np.abs(val[hold]-center)))
        if gap<1e-9 or np.ptp(val[use])>5e-8:raise ArithmeticError(('unresolved quaternionic eigenspace',gap,val[use]))
        return c.reshape(-1,4),dict(center=center,gap=gap,split=float(np.ptp(val[use])),
            residual=float(np.max(abs(K@c-center*self.mass@c))),other=vec[:,hold],den=val[hold]-center,
            projection=float(np.max(weights)))
    def response(self,c,info,functions):
        q=self.B@c
        rhs=np.einsum('pn,pb,pk,p->nbk',self.B,q,functions,self.weight,optimize=True)
        E=info['other']
        dc=E@((E.T@rhs.reshape(E.shape[0],-1))/info['den'][:,None])
        return dc.reshape(self.B.shape[1],4,-1)
    def local_audit(self,c,V,info):
        q=self.B@c;dq=self.differential(c)
        g=mul(conj(q),dq)
        weight=np.abs(np.sum(q*q,axis=1)-1.)
        return dict(min_spin_norm=float(np.min(np.linalg.norm(q,axis=1))),
            max_squared_norm_defect=float(weight.max()),imaginary_dirac_rms=float(np.sqrt(np.mean(g[:,1:]**2))),
            independent_strong_residual=float(np.sqrt(np.mean((dq-(V+info['center'])[:,None]*q)**2))),
            eigenvalue=info['center'],multiplicity_split=info['split'],cluster_gap=info['gap'],
            weak_eigen_residual=info['residual'])


def physical_rows(orb,Tgoal,contact,q,dc=None):
    A=coframe(orb.T,q);q2=np.sum(q*q,axis=1)
    # Pointwise shared physical scale is fixed to the true initial immersion.
    # Quaternionic right multiplication rotates the entire world target.
    # The 6 actual period components and 3 integrated mark components are separate rows.
    N=len(q)
    r=np.r_[((orb.Z@(A-Tgoal))/np.sqrt(N)).ravel(),
            (3.*(q2*q2-1.)/np.sqrt(N)),1.5*A.mean(0).ravel(),
            1.3*(orb.mark(A-orb.T)-contact)]
    if dc is None:return r
    dA=coframe_delta(orb.T,q,dc)
    k=dA.shape[2]
    jt=np.einsum('pij,pjkd->pidk',orb.Z,dA,optimize=True)/np.sqrt(N)
    jq=12.*q2[:,None]*np.einsum('pd,pkd->pk',q,dc)/np.sqrt(N)
    jp=1.5*dA.mean(0).transpose(0,2,1).reshape(6,k)
    jm=1.3*np.einsum('pi,pikd->dk',orb.weights,dA,optimize=True)
    return r,np.concatenate((jt.reshape(-1,k),jq,jp,jm),axis=0)
