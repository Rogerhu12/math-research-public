"""Working chart interpolation and direct physical evaluation of the same saved two-cap movie."""
import numpy as np
from scipy.interpolate import CubicSpline,RectBivariateSpline

import r939_recover_the_registered_sphere_world_tangents_and_common_scale_for_the_full_tensor_shape_adjoint as restore
import r939_read_the_two_physical_polar_jets_and_all_cartesian_material_derivatives_in_the_same_global_sphere_chart as raw

TAU=2*np.pi
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def polar_taylor(j,T,A,side):
    radius=np.exp(-side*T);q=radius[:,None]*np.stack([np.cos(A),np.sin(A)],axis=-1)
    jq=np.stack([-q[:,1],q[:,0]],axis=-1)
    qv=np.stack([-side*q,jq],axis=-1)
    qvv=np.stack([np.stack([q,-side*jq],axis=-1),np.stack([-side*jq,-q],axis=-1)],axis=-1)
    H=np.stack([np.stack([j[3],j[4]],axis=-1),np.stack([j[4],j[5]],axis=-1)],axis=-1)
    L=np.stack([j[1],j[2]],axis=-1);D=L+np.einsum('dab,nb->nda',H,q)
    y=j[0]+q@L.T+.5*np.einsum('ni,dij,nj->nd',q,H,q)
    v=D@qv
    vv=np.einsum('dij,nia,njb->ndab',H,qv,qv)+np.einsum('ndi,niab->ndab',D,qvv)
    return np.stack([y,v[...,0],v[...,1],vv[...,0,0],vv[...,0,1],vv[...,1,1]])


class SplinePose:
    def __init__(self,T,A,Y,poles):
        self.left=T[0];self.right=T[-1];aa=np.r_[A-TAU,A,A+TAU]
        self.xyz=[RectBivariateSpline(T,aa,np.tile(Y[:,:,i],(1,3)),kx=3,ky=3,s=0) for i in range(3)]
        self.poles=poles

    def jets(self,T,A):
        T,A=np.broadcast_arrays(T,A);shape=T.shape;T=T.ravel();A=A.ravel()%TAU
        tt=np.clip(T,self.left,self.right)
        J=np.stack([np.stack([p.ev(tt,A,dx=i,dy=j) for p in self.xyz],axis=-1) for i,j in ORDERS])
        for idx,side in enumerate((-1,1)):
            end=-self.left if side<0 else self.right
            sel=side*T>end-.41
            if not np.any(sel):continue
            distance=side*T[sel]-(end-.41)
            v=np.clip(distance/.40,0.,1.)
            chi=v**3*(10+v*(-15+6*v))
            d1=side*30*v**2*(1-v)**2/.40;d2=60*v*(1-v)*(1-2*v)/.40**2
            orig=J[:,sel].copy();P=polar_taylor(self.poles[:,idx],T[sel],A[sel],side)-orig
            J[:,sel]=orig+chi[None,:,None]*P
            J[1,sel]+=d1[:,None]*P[0]
            J[3,sel]+=2*d1[:,None]*P[1]+d2[:,None]*P[0]
            J[4,sel]+=d1[:,None]*P[2]
        return J.reshape((6,)+shape+(3,))


class Movie:
    def __init__(self,directory,shape_cfg,angular_nodes=67,dh=.019):
        from pathlib import Path
        self.files=restore.Recovery(directory,shape_cfg)
        z=np.load(Path(directory)/'complete_worlds_and_jets.npz')
        self.times=z['times'];self.node=z['T'];self.angle=z['angle'];self.data=z['worlds'][:,0]
        self.pole=z['poles'];self.na=angular_nodes;self.dh=dh
        self.curve=CubicSpline(self.times,self.data,axis=0);self.pcurve=CubicSpline(self.times,self.pole,axis=0)
        C=self.files.data
        self.cchart=CubicSpline(self.times,C['chart'],axis=0)
        self.cshift=CubicSpline(self.times,C['shift'],axis=0)
        self.work_poses={}

    def chart(self,t):
        c=restore.green.Chart(self.files.reg,self.cchart(t));c.constant=self.cshift(t);return c

    def working(self,t):
        if t not in self.work_poses:self.work_poses[t]=SplinePose(self.node,self.angle,self.curve(t),self.pcurve(t))
        return self.work_poses[t]

    def jets(self,t,T,A,actual):
        if not actual:return self.working(t).jets(T,A)
        f=self.files;c=self.chart(t)
        return raw.regular_jets(f.z,t,f.p,f.h,c,f.cylinder,T,A,self.na,self.dh)[0]

    def pole_jets(self,t,actual):
        if not actual:return self.pcurve(t)
        f=self.files
        return raw.pole_jets(f.z,t,f.p,f.h,self.chart(t),f.cylinder,self.dh)
