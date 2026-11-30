"""Twelve independent rigid upper-cap time coefficients, fixed lower disk, and the true mixed shoulder six-jet."""
import numpy as np
from scipy.spatial.transform import Rotation
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import Mesh as Base
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import EXT,layout

def time_basis(t):
    x=np.clip((t-.68)/.32,0.,1.);v=t*(1-t)
    return np.array([t,4*v,16*v*(t-.5),x**3*(10+x*(-15+6*x))])

def cutoff(s):
    width=layout()[3]-EXT;a=np.clip((s-EXT)/width,0.,1.)
    val=1-a**4*(35+a*(-84+a*(70-20*a)))
    first=-140*a**3*(1-a)**3/width;second=-420*a*a*(1-a)**2*(1-2*a)/width**2
    return (val,first,second)

def product(w,v):
    u,up,upp=w
    view=lambda y:y.reshape((len(y),)+(1,)*(v[:,0].ndim-1))
    z,zs,zp,zss,zsp,zpp=np.moveaxis(v,1,0);u,up,upp=map(view,(u,up,upp))
    return np.stack((u*z,up*z+u*zs,u*zp,upp*z+2*up*zs+u*zss,
                     up*zp+u*zsp,u*zpp),axis=1)

def rotation_differential(w):
    a=np.linalg.norm(w);x,y,z=w
    skew=np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])
    # Left-trivialized derivative of exp for additive Euclidean rotation-vector coefficients.
    if a<1.e-4:
        u=.5-a*a/24+a**4/720;v=1./6-a*a/120+a**4/5040
    else:u=2*(np.sin(a/2)/a)**2;v=(a-np.sin(a))/a**3
    return Rotation.from_rotvec(w).as_matrix(),np.eye(3)+u*skew+v*(skew@skew)

class PoseMesh(Base):
    def __init__(self,nr,na):
        super().__init__(nr,na)
        self.weights=tuple(np.repeat(v,self.na) for v in cutoff(self.s))
        self.pose_signatures={};self.pose_columns={};self.pole_differentials={}
    def sample(self,q,t,tau=.28):
        weights=time_basis(t);xyz=q[:2,:-2].copy()
        if t:xyz[0]+=np.tensordot(weights[2:]/t,q[2:,:-2],axes=1)
        v=np.tensordot(weights,q[:,-2:],axes=1)
        sig=v.tobytes()
        source=self.reference(t);old_poles=self.poles[t]
        Q,J=rotation_differential(v[0]);b=v[1]
        X=source@Q.T;off=X-source;off[:,0]+=b
        terminal_poles=np.array(old_poles[0],copy=True)
        terminal_poles[0]=Q@terminal_poles[0]+b
        normals=np.array(old_poles[1],copy=True);normals[0]=Q@normals[0]
        if self.pose_signatures.get(t)!=sig:
            self.cached.pop(t,None);self.pose_signatures[t]=sig
            d=np.cross(J.T[None,None,:,:],X[:,:,None,:])
            d=product(self.weights,d)
            trans=np.zeros(source.shape[:2]);trans[:,0]=1.
            trans=product(self.weights,trans)
            self.pose_columns[t]=(d,trans)
            self.pole_differentials[t]=np.cross(J.T,normals[0])
        self.raw[t]=source+product(self.weights,off);self.poles[t]=(terminal_poles,normals)
        try:return super().sample(xyz,t,tau)
        finally:self.raw[t]=source;self.poles[t]=old_poles
    def covector(self,t,i,jet,vec):
        D=np.zeros((self.nvar+2,3))
        if i>=len(self.b):
            if i==len(self.b) and jet==0:D[-1]=vec
            return D
        rr,tr=self.pose_columns[t]
        D[:-2]=self.b[i,jet,:,None]*vec;D[-2]=rr[i,jet]@vec;D[-1]=tr[i,jet]*vec
        return D
