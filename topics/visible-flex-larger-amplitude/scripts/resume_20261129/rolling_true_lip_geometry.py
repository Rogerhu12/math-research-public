"""Actual Levi-Civita connection, oriented frame and physical metric variation from one Cartesian two-jet."""
import numpy as np

def perp(v):
    return np.stack((-v[...,1],v[...,0]),axis=-1)

def wedge(a,b):
    return a[...,0]*b[...,1]-a[...,1]*b[...,0]

def rotate(a,theta):
    c=np.cos(theta);s=np.sin(theta)
    return c[...,None]*a+s[...,None]*perp(a)

def inner(a,b):
    return np.sum(a*b,axis=-1)

class Geometry:
    def __init__(self,j):
        self.U=j[:,1:3,:]
        self.H=np.stack((np.stack((j[:,3],j[:,4]),axis=1),np.stack((j[:,4],j[:,5]),axis=1)),axis=1)
        u,v=self.U[:,0],self.U[:,1]
        normal=np.cross(u,v);self.D=np.linalg.norm(normal,axis=-1)
        self.lt=np.linalg.norm(u,axis=-1);self.lv=np.linalg.norm(v,axis=-1)
        if np.any(self.D<=0) or not np.all(np.isfinite(j)):raise ArithmeticError("rolling received an irregular true Cartesian two-jet")
        n=normal/self.D[:,None];self.g=self.U@self.U.swapaxes(-1,-2)
        self.inv=np.linalg.inv(self.g)
        # L takes actual material coordinate vectors to components in the
        # positively oriented orthonormal frame whose first unit vector is F_x/|F_x|.
        self.L=np.zeros_like(self.g)
        self.L[:,0,0]=self.lt;self.L[:,0,1]=inner(u,v)/self.lt
        self.L[:,1,1]=self.D/self.lt
        self.E=np.linalg.inv(self.L)
        self.gamma=np.einsum("nai,nid,njkd->najk",self.inv,self.U,self.H,optimize=True)
        II=np.einsum("nd,nijd->nij",n,self.H)
        self.K=(II[:,0,0]*II[:,1,1]-II[:,0,1]**2)/self.D**2
        self.omega=self.L[:,1,1,None]*self.gamma[:,1,:,0]/self.lt[:,None]
        self.rim_connection=-self.D*self.gamma[:,0,1,1]/self.lv**2
        self.rim_unit=self.L[:,:,1]/self.lv[:,None]
        self.rim_angle=np.arctan2(self.rim_unit[:,1],self.rim_unit[:,0])
    def variation(self,d):
        # d[n,k,jet,ambient] are simultaneous physical columns, which may
        # include nonzero true changes of the shared phase-zero shape.
        w=d[:,:,1:3,:];hh=np.stack((np.stack((d[:,:,3],d[:,:,4]),axis=2),
                                    np.stack((d[:,:,4],d[:,:,5]),axis=2)),axis=2)
        cross=np.einsum("nid,nkjd->nkij",self.U,w)
        dg=cross+cross.swapaxes(-1,-2)
        C=.5*np.einsum("nia,nkab->nkib",self.inv,dg)
        gpu=self.H-np.einsum("ncij,ncd->nijd",self.gamma,self.U)
        gpw=hh-np.einsum("ncij,nkcd->nkijd",self.gamma,w)
        v=np.einsum("nlid,nkjd->nklij",gpu,w)+np.einsum("nid,nkljd->nklij",self.U,gpw)
        nab=v+v.swapaxes(-1,-2)
        # In two dimensions contraction of the alternating orthonormal
        # frame components produces exactly the inverse coordinate area.
        m=(nab[:,:,0,:,1]-nab[:,:,1,:,0])/(2*self.D[:,None,None])
        CF=np.einsum("nab,nkbc,ncd->nkad",self.L,C,self.E,optimize=True)
        rim=inner(perp(self.rim_unit)[:,None,:],np.einsum("nkij,nj->nki",CF,self.rim_unit))
        return CF,m,rim
