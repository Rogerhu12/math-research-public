"""Full three-dimensional material rotations, moment derivatives and periodic world fields."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import cho_factor,cho_solve
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
import r940_continue_quaternionic_dirac_eigenspaces_on_the_actual_periodic_torus_with_a_shared_density_and_six_world_periods as old

spin,lift,movie=old.spin,old.lift,old.movie
R=.9482


def gauss(n,degree):
    t,w=leggauss(degree)
    return ((np.arange(n)[:,None]+(t+1)/2)/n).ravel(),np.tile(w/(2*n),n)


def integration(degree):
    u,du=gauss(96,degree);v,dv=gauss(32,degree)
    q=np.stack(np.meshgrid(u,v,indexing='ij'),axis=-1).reshape(-1,2)
    n=len(q);f=np.vstack((q,np.column_stack((u,np.full(len(u),5/32))),
                            np.column_stack((np.full(len(v),17/96),v))))
    return f,[(slice(0,n),np.outer(du,dv).ravel(),0),(slice(0,n),np.outer(du,dv).ravel(),1),
        (slice(n,n+len(u)),du,0),(slice(n+len(u),None),dv,1)]


def left(w,a):
    t=np.linalg.norm(w,axis=1)
    A=np.full(len(w),.5);B=np.full(len(w),1/6)
    mask=t>1e-3
    A[mask]=2*(np.sin(t[mask]/2)/t[mask])**2
    B[mask]=(t[mask]-np.sin(t[mask]))/t[mask]**3
    A[~mask]-=t[~mask]**2/24;B[~mask]-=t[~mask]**2/120
    v=np.cross(w,a)
    return a+A[:,None]*v+B[:,None]*np.cross(w,v)


def tangent_axes(A):
    # derivative components are ordered Fourier coefficient then world axis
    return np.cross(np.eye(3)[:,None,:],A[None]).transpose(1,2,0)


class Data:
    def __init__(self,P,x,U,basis,extra,der=False):
        self.x=x;self.extra=extra;self.der=der
        self.W=np.concatenate([lift.rational_six(P,x[j:j+1000]) for j in range(0,len(x),1000)])
        self.T=self.W[:,1:3];self.area=np.linalg.norm(np.cross(self.T[:,0],self.T[:,1]),axis=1)
        us=U.reshape(basis.size,4,-1);rows=[];b=[]
        for j in range(0,len(x),500):
            tup=basis.evaluate(x[j:j+500]);tup=tup if der else tup[:1]
            rows.append(np.stack([np.einsum('pb,bvk->pkv',z,us,optimize=True) for z in tup],axis=1))
            w=extra.evaluate(x[j:j+500]);b.append(np.stack(w if der else w[:1],axis=1))
        self.U=np.concatenate(rows);self.B=np.concatenate(b)
    def initial(self,a):
        v=np.einsum('pjkd,k->pjd',self.U,a,optimize=True)
        q=v[:,0];l=np.linalg.norm(q,axis=1)
        if np.min(l)<.5:raise ArithmeticError('invalid nonzero spin input')
        q=q/l[:,None];T=spin.coframe(self.T,q)
        if not self.der:return T,None
        dq=v[:,1:]/l[:,None,None]
        dq-=q[:,None]*np.einsum('pd,pjd->pj',q,dq)[:,:,None]
        d=spin.mul(spin.imag(self.T[:,1]),dq[:,0])-spin.mul(spin.imag(self.T[:,0]),dq[:,1])
        return T,2*spin.mul(spin.conj(q),d)[:,1:]
    def rotate(self,S,c):
        A,C=S;w=self.B[:,0]@c;rot=Rotation.from_rotvec(w).as_matrix()
        T=A@rot.swapaxes(1,2)
        if C is None:return T,None
        u=left(w,self.B[:,1]@c);v=left(w,self.B[:,2]@c)
        curl=np.einsum('pij,pj->pi',rot,C)+np.cross(u,T[:,1])-np.cross(v,T[:,0])
        return T,curl
    def period(self,S,z,jacobian=True):
        A,C=S;out=[];J=[]
        for rng,weights,index in z:
            T=A[rng,index];out.extend(weights@T)
            if jacobian:
                bar=self.B[rng,0].T@(weights[:,None]*T)
                J.append(np.cross(np.eye(3)[None,:,:],bar[:,None,:]).transpose(2,0,1).reshape(3,-1))
        return np.asarray(out),np.vstack(J) if jacobian else None
    def linear(self,S):
        A,C=S;N=len(A);k=self.B.shape[-1]
        deriv=np.empty((N,2,3,k*3))
        for i in range(2):
            b=tangent_axes(A[:,i])
            deriv[:,i]=(self.B[:,0,None,:,None]*b[:,:,None,:]).reshape(N,3,k*3)
        c=(self.B[:,0,None,:,None]*tangent_axes(C)[:,:,None,:]+self.B[:,1,None,:,None]*tangent_axes(A[:,1])[:,:,None,:]
            -self.B[:,2,None,:,None]*tangent_axes(A[:,0])[:,:,None,:])
        return deriv,c.reshape(N,3,k*3)


def position_coeff(A,shape):
    # Handles one coframe or any number of tangent columns as trailing axes.
    n,m=shape;H=np.fft.fftn(A.reshape(n,m,*A.shape[1:]),axes=(0,1),norm='forward')
    u,v=np.meshgrid(2*np.pi*np.fft.fftfreq(n)*n,2*np.pi*np.fft.fftfreq(m)*m,indexing='ij')
    den=u*u+v*v;den[0,0]=1
    sh=(n,m)+(1,)*(H.ndim-3)
    return (-1j/den).reshape(sh)*(u.reshape(sh)*H[:,:,0]+v.reshape(sh)*H[:,:,1])


def jet_coeff(C,shape):
    n,m=shape;u,v=np.meshgrid(2j*np.pi*np.fft.fftfreq(n)*n,2j*np.pi*np.fft.fftfreq(m)*m,indexing='ij')
    sh=(n,m)+(1,)*(C.ndim-2)
    w=[np.fft.ifftn(z.reshape(sh)*C,axes=(0,1),norm='forward').real.reshape(n*m,*C.shape[2:])
       for z in (np.ones_like(u),u,v,u*u,u*v,v*v)]
    return np.stack(w,axis=1)


def active_rows(data,orb,state,goal,mark,shape,geometry_weight=15.,der=True):
    A,C=state;N=len(A);sqrt=np.sqrt(N);Z=orb.Z
    coef=position_coeff(A-orb.T,shape);W=data.W+jet_coeff(coef,shape)
    # All rows concern actual integrated world geometry except explicitly named coframe/curl rows.
    target=Z@(A-goal);r=[(.30*target/sqrt).ravel(),(1.1*C/data.area[:,None]/sqrt).ravel()]
    chord=orb.mark(A-orb.T)-mark;r.append(1.05*chord)
    if der:
        dA,dc=data.linear(state)
        f=position_coeff(dA,shape);dW=jet_coeff(f,shape)
        J=[(.30*np.einsum('pij,pjdk->pidk',Z,dA,optimize=True)/sqrt).reshape(-1,dA.shape[-1]),
            (1.1*dc/data.area[:,None,None]/sqrt).reshape(-1,dA.shape[-1]),
            1.05*np.einsum('pi,pidk->dk',orb.weights,dA,optimize=True)]
    T=W[:,1:3];z=Z@T;G=z@z.swapaxes(1,2);a,b=[0,0,1],[0,1,1];w=np.array([1.,np.sqrt(2),1.])
    r.append(((G-np.eye(2))[:,a,b]*w/sqrt).ravel())
    n=np.cross(T[:,0],T[:,1]);rho=np.linalg.norm(n,axis=1);n/=rho[:,None]
    h=np.einsum('pjd,pd->pj',W[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2);h=Z@h@Z.swapaxes(1,2)
    if der:
        DT=dW[:,1:3];zt=np.einsum('pij,pjdk->pidk',Z,DT,optimize=True)
        dg=np.einsum('pidk,pjd->pijk',zt,z,optimize=True);dg+=dg.swapaxes(1,2).copy()
        J.append((dg[:,a,b]*w[None,:,None]/sqrt).reshape(-1,dA.shape[-1]))
        dn=(np.cross(DT[:,0].swapaxes(1,2),T[:,1,None])+np.cross(T[:,0,None],DT[:,1].swapaxes(1,2)))
        dn=(dn-n[:,None]*np.einsum('pkd,pd->pk',dn,n)[:,:,None])/rho[:,None,None]
        dh=(np.einsum('pjdk,pd->pjk',dW[:,3:],n)+np.einsum('pjd,pkd->pjk',W[:,3:],dn))
        dh=np.einsum('pia,pabk,pjb->pijk',Z,dh[:,[0,1,1,2]].reshape(N,2,2,-1),Z,optimize=True)
    for sg in (-1.,1.):
        val,V=np.linalg.eigh(G+sg*R*h);g=val[:,0]-.00035
        r.append(geometry_weight*np.minimum(g,0)/sqrt)
        if der:
            t=V[:,:,0];d=np.einsum('pi,pijk,pj->pk',t,dg+sg*R*dh,t,optimize=True)
            J.append(geometry_weight*d*(g<0)[:,None]/sqrt)
    pos=W[:,0];cen=[pos+R*n,pos-R*n]
    for j,other,radius in [(0,-1,R),(1,-1,R),(0,1,2*R)]:
        Q=pos if other==-1 else cen[other];P=cen[j]
        ds,ii=cKDTree(Q).query(P,k=2);ind=np.where(ii[:,0]!=np.arange(N),ii[:,0],ii[:,1])
        diff=P-Q[ind];dist=np.linalg.norm(diff,axis=1);gap=dist-radius
        r.append(geometry_weight*np.minimum(gap,0)/sqrt)
        if der:
            dp=dW[:,0].swapaxes(1,2);dC=dp+(1-2*j)*R*dn
            dQ=dp if other==-1 else dp+(1-2*other)*R*dn
            d=np.einsum('pd,pkd->pk',diff/np.maximum(dist[:,None],1e-16),dC-dQ[ind])
            J.append(geometry_weight*d*(gap<0)[:,None]/sqrt)
    return np.concatenate(r),np.vstack(J) if der else None


def solve_direction(r,J,p,P,regular):
    h=cho_factor(J.T@J+np.diag(regular),check_finite=False)
    move=cho_solve(h,-J.T@r,check_finite=False);L=cho_solve(h,P.T,check_finite=False)
    S=P@L
    correct=np.linalg.solve(S+1e-11*np.eye(len(p)),-p-P@move)
    return move+L@correct


def close_periods(data,z,state,regular,iterations=7):
    S=state;history=[];co=[]
    for i in range(iterations):
        p,J=data.period(S,z);L=J.T/regular[:,None]
        P=J@L
        move=-L@np.linalg.solve(P+np.eye(len(p))*1e-11,p)
        c=move.reshape(-1,3)
        # Smooth, branch-free damping and a strictly invertible regularized solve.
        nu=np.sum(np.sqrt(np.sum(c*c,axis=1)+1e-28))
        c=c/np.sqrt(1+(nu/.55)**2)
        co.append(c);history.append([float(np.max(abs(p))),float(np.linalg.eigvalsh(P)[0]),float(nu)])
        S=data.rotate(S,c)
    residual=data.period(S,z,False)[0]
    return co,S,history,float(np.max(abs(residual)))
