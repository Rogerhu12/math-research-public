#!/usr/bin/env python3
"""Actual 13-chart family with fixed periodic middle, independently bending cap disks, and C2 roll sewing."""
import numpy as np
import r899_fixed_initial_geometry_and_cartesian_profiles as ref
from r899_free_disk_frames_and_real_cap_words import Disk
from r899_actual_periodic_rectifying_middle import center


def mul(a,v):
    return np.asarray(a)[...,None]*v


def J(*rows):
    return np.stack(rows,axis=-2)


def jac(cap,v):
    return mul(v[...,0],cap[...,1,:])+mul(v[...,1],cap[...,2,:])


def hess(cap,v,w):
    return (mul(v[...,0]*w[...,0],cap[...,3,:])+
            mul(v[...,0]*w[...,1]+v[...,1]*w[...,0],cap[...,4,:])+
            mul(v[...,1]*w[...,1],cap[...,5,:]))


def periodic_basis(s,f,P):
    a=2*np.pi*np.arange(1,f+1)/P
    ang=s[:,None]*a
    S=np.sin(ang);C=np.cos(ang);one=np.ones((len(s),1));zero=0.*one
    return (np.c_[one,S,C],np.c_[zero,a*C,-a*S],np.c_[zero,-a*a*S,-a*a*C])


def radial_basis(u,r):
    l=ref.ROLL
    z=u/l
    p=z*(1-z)
    box=64*p**3
    d=192*p*p*(1-2*z)/l
    dd=384*(p*(1-2*z)**2-p*p)/l**2
    freq=np.arange(r)*np.pi/l
    a=u[:,None]*freq
    C=np.cos(a);S=np.sin(a)
    return (box[:,None]*C,d[:,None]*C-box[:,None]*S*freq,
            dd[:,None]*C-2*d[:,None]*S*freq-box[:,None]*C*freq**2)


def planar_center(s,y,t,n):
    q,qs,qss,j,js,jss,k,dk=ref.section_jet(s,t,n)
    b=np.broadcast_to(ref.EY,q.shape[:-1]+(3,))
    zero=0.*b
    return J(ref.xyz(q,y),ref.xyz(qs,0.),b,ref.xyz(qss,0.),zero,zero)


def section_roll(sec,d,p,du,pu,duu,puu,sign):
    q,qs,qss,j,js,jss,k,kp=sec
    return J(ref.xyz(q+mul(d,j),sign*(ref.B+p)),ref.xyz(qs+mul(d,js),0.),
             ref.xyz(mul(du,j),sign*pu),ref.xyz(qss+mul(d,jss),0.),
             ref.xyz(mul(du,js),0.),ref.xyz(mul(duu,j),sign*puu))


class RollGrid:
    def __init__(self,s,u,sign,t,n,sp):
        s,u=np.broadcast_arrays(np.asarray(s,dtype=float),np.asarray(u,dtype=float))
        self.shape=s.shape
        s=s.ravel();u=u.ravel()
        self.s=s;self.u=u;self.sign=sign
        dp,dp1,dp2=ref.profile_jet(u)
        d,p=dp.T;du,pu=dp1.T;duu,puu=dp2.T
        sec=ref.section_jet(s,t,n)
        zero=ref.section_jet(s,0.,n)
        self.base=section_roll(sec,d,p,du,pu,duu,puu,sign)
        self.true_ref=section_roll(zero,d,p,du,pu,duu,puu,sign)
        q0,q0s,q0ss,j0,j0s,j0ss,k0,dk0=zero
        dL,pL=ref.profile(ref.ROLL,n)
        tail=np.tanh((u-ref.ROLL)/.8)
        w=dL+.8*tail
        w1=1.-tail**2;w2=-2.*tail*w1/.8
        self.args=q0+mul(w,j0)
        self.Ps=q0s+mul(w,j0s)
        self.Pu=mul(w1,j0)
        self.Puu=mul(w2,j0)
        self.Pss=q0ss+mul(w,j0ss)
        self.Psu=mul(w1,j0s)
        self.extension=section_roll(sec,w,pL,w1,0.*w,w2,0.*w,sign)
        z=np.clip(u/ref.ROLL,0.,1.)
        self.blend=(ref.step(z),ref.step1(z)/ref.ROLL,
                    60*z*(1-z)*(1-2*z)/ref.ROLL**2)
        if t!=0.:
            # A bounded true continuation of the central chart, with the same
            # complete mouth two-jet and invertible material coordinates across the whole roll.
            inc=np.tanh(u)
            zz=sign*(ref.B+inc);z1=sign*(1-inc**2);z2=-2*inc*z1
            H=center(s,zz,t,n)-planar_center(s,zz,t,n)
            G=J(H[:,0],H[:,1],mul(z1,H[:,2]),H[:,3],mul(z1,H[:,4]),
                mul(z1*z1,H[:,5])+mul(z2,H[:,2]))
            gate,g1,g2=self.blend
            self.base+=(1-gate)[:,None,None]*G
            self.base[:,2]-=mul(g1,G[:,0])
            self.base[:,4]-=mul(g1,G[:,1])
            self.base[:,5]-=mul(g2,G[:,0])+2*mul(g1,G[:,2])
        self.Y=periodic_basis(s,sp.f,ref.dimensions(n)[3])
        self.Z=radial_basis(u,sp.r)
    def field(self,disk,ctrl):
        C=disk.jet(self.args[:,0],self.args[:,1])
        E=J(C[:,0],jac(C,self.Ps),jac(C,self.Pu),
            jac(C,self.Pss)+hess(C,self.Ps,self.Ps),
            jac(C,self.Psu)+hess(C,self.Ps,self.Pu),jac(C,self.Puu)+hess(C,self.Pu,self.Pu))-self.extension
        w,d,dd=self.blend
        result=self.base+E*w[:,None,None]
        result[:,2]+=mul(d,E[:,0])
        result[:,4]+=mul(d,E[:,1])
        result[:,5]+=mul(dd,E[:,0])+2*mul(d,E[:,2])
        mixed=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        if np.any(ctrl):
            for i,(dy,dz) in enumerate(mixed):
                projected=(self.Y[dy]@ctrl.reshape(ctrl.shape[0],-1)).reshape(len(w),ctrl.shape[1],3)
                result[:,i]+=np.einsum('nrc,nr->nc',projected,self.Z[dz])
        return result.reshape(self.shape+(6,3))


def cap_polar(s,radius,n):
    s,radius=np.broadcast_arrays(s,radius)
    d=ref.profile(ref.T,n)[0]
    c=ref.source_core_center(n)
    return c+mul(radius,ref.rim(s,d,0.,n)-c)


class Surface:
    def __init__(self,phase,n,sp,x):
        self.phase=phase;self.n=n;self.sp=sp
        c,self.r=sp.parts(x)
        self.disks={g:Disk(g,c[i],sp.k,sp.rectifying,n) for i,g in enumerate((1,-1))}
        self.Y=ref.B+ref.profile(ref.ROLL,n)[1]

    def field(self,s,u,sign,cache=None):
        s,u=np.broadcast_arrays(s,u)
        g=cache if cache is not None else RollGrid(s,u,sign,self.phase,self.n,self.sp)
        return g.field(self.disks[sign],self.r[int(sign<0)])

    def capjet(self,x,z,sign):
        return self.disks[sign].jet(x,z)

    def lip(self,s,u,sign):
        q,qs,qss,j,js,jss,k,kp=ref.section_jet(s,0.,self.n)
        d=ref.profile(u,self.n)[...,0]
        P=q+mul(d,j);Ps=qs+mul(d,js);Pss=qss+mul(d,jss)
        C=self.capjet(P[...,0],P[...,1],sign)
        return J(C[...,0,:],jac(C,Ps),jac(C,j),jac(C,Pss)+hess(C,Ps,Ps),
                 jac(C,js)+hess(C,Ps,j),hess(C,j,j))


def metrics(F,R):
    shape=F.shape[:-2]
    f=F.reshape(-1,6,3);r=R.reshape(-1,6,3)
    X=f[:,1:3];X0=r[:,1:3];g0=X0@X0.transpose(0,2,1)
    g=X@X.transpose(0,2,1)
    normal=np.cross(X[:,0],X[:,1])
    area=np.linalg.norm(normal,axis=1)
    normal=normal/np.maximum(area[:,None],1e-100)
    H=np.einsum('nic,nc->ni',f[:,3:],normal)
    II=H[:,[0,1,1,2]].reshape(-1,2,2)
    V=np.linalg.inv(np.linalg.cholesky(g0))
    relative=V@g@V.transpose(0,2,1)-np.eye(2)
    eig,w=np.linalg.eigh(g)
    floor=1e-15*np.maximum(1.,eig[:,-1])
    W=(w/np.sqrt(np.maximum(eig,floor[:,None]))[:,None,:])@w.transpose(0,2,1)
    k=np.linalg.eigvalsh(W@II@W)
    return dict(relative=relative.reshape(shape+(2,2)),gram=np.max(abs(np.linalg.eigvalsh(relative)),axis=1).reshape(shape),
                area=(area/np.sqrt(np.linalg.det(g0))).reshape(shape),curv=k.reshape(shape+(2,)),
                normal=normal.reshape(shape+(3,)),detII=np.linalg.det(II).reshape(shape),
                unresolved=(eig[:,0]<=floor).reshape(shape))


def flat_ref(x,z,sign,n):
    x,z=np.broadcast_arrays(x,z)
    p=ref.xyz(np.stack((x,z),axis=-1),sign*(ref.B+ref.profile(ref.ROLL,n)[1]))
    ex=np.zeros_like(p);ex[...,0]=1.;ez=np.zeros_like(p);ez[...,2]=1.
    return J(p,ex,ez,0.*p,0.*p,0.*p)
