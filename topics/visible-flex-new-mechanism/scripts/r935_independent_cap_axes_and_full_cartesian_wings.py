"""Two independent real cap axes, a shared cylindrical waist and C2 Cartesian fields on the whole moving annulus."""
from types import SimpleNamespace
from copy import copy
import numpy as np
from scipy.spatial import cKDTree
from r885_complete_named_scientific_operands import aid
from r935_independent_spatial_wings_and_complete_ordered_contacts import Cloud as Coaxial
from r935_actual_long_shoulder_cartesian_curvature_contacts_and_image import Mesh as Geometry


def ramp(y,a,b):
    x=np.clip((y-a)/(b-a),0.,1.);h=x*(1.-x)
    return np.stack((x**3*(10+x*(-15+6*x)),30*h*h/(b-a),60*h*(1-2*x)/(b-a)**2),axis=-1)


def rotation(X,axis,angle):
    co=np.cos(angle)[...,None];si=np.sin(angle)[...,None]
    return co*X+si*np.cross(axis,X)+(1.-co)*np.sum(X*axis,axis=-1)[...,None]*axis


def turn(Y,axis,angles):
    a,b,c=angles.T;R=rotation(Y,axis,a[:,None]);W=np.cross(axis,R)
    R[:,3]+=2*b[:,None]*W[:,1]+c[:,None]*W[:,0]+b[:,None]**2*np.cross(axis,W[:,0])
    R[:,4]+=b[:,None]*W[:,2]
    R[:,1]+=b[:,None]*W[:,0]
    return R


def angular_mode(p,j):
    if j==0:return np.ones_like(p),np.zeros_like(p),np.zeros_like(p)
    k=abs(j);v=np.cos(k*p) if j>0 else np.sin(k*p)
    vp=-k*np.sin(k*p) if j>0 else k*np.cos(k*p)
    return v,vp,-k*k*v


class Design:
    def __init__(self,c):
        self.ramps=c['ramps'];self.cells=c['cells'];self.modes=c['modes']
        self.npose=5*len(self.ramps);self.side_count=self.npose+3*len(self.cells)*len(self.modes)
        self.count=2*self.side_count
    def shapes(self,y,p):
        pose=np.stack([ramp(y,a,b) for a,b in self.ramps],axis=1)
        xyz=[]
        for a,b in self.cells:
            u=np.clip((y-a)/(b-a),0.,1.);h=u*(1.-u);d=1.-2*u
            w=64*h**3;w1=192*h*h*d/(b-a);w2=384*(h*d*d-h*h)/(b-a)**2
            for j in self.modes:
                z,z1,z2=angular_mode(p,j)
                xyz.append(np.stack((w*z,w1*z,w*z1,w2*z,w1*z1,w*z2),axis=-1))
        return pose,np.stack(xyz,axis=1)
    def transform(self,X,y,p,q):
        a,b=self.shapes(y,p);par=q[:self.npose].reshape(len(self.ramps),5)
        pose=np.einsum('nrd,rj->njd',a,par)
        Y=X+np.einsum('nkd,kz->ndz',b,q[self.npose:].reshape(-1,3))
        Y=turn(Y,np.array([1.,0.,0.]),pose[:,0])
        Y=turn(Y,np.array([0.,1.,0.]),pose[:,1])
        Y[:,[0,1,3]]+=pose[:,2:].transpose(0,2,1)
        return Y
    def end(self,q):
        p=q[:self.npose].reshape(-1,5).sum(axis=0)
        ex=np.array([1.,0.,0.]);ey=np.array([0.,1.,0.]);I=np.eye(3)
        return rotation(rotation(I,ex,p[0]),ey,p[1]).T,p[2:]


class Body:
    def __init__(self,parent,design,q):
        self.parent=parent;self.base=parent.base;self.book=parent.book;self.basis=design;self.q=np.asarray(q,float)
        if self.q.shape!=(2,design.side_count) or not np.isfinite(self.q).all():raise ValueError('wrong two-wing parameters')
    def tag(self):
        d=self.basis
        return ['independent physical cap axes and periodic Cartesian transverse corrections',self.parent.tag(),d.ramps,d.cells,d.modes,aid(self.q)]
    def trial(self,dx):return Body(self.parent,self.basis,self.q+np.asarray(dx).reshape(self.q.shape))


class Mesh(Geometry):
    def __init__(self,S,g,beta):
        self.surface=S;self.basis=S.basis;self.grid=g;self.beta=float(beta)
        P=S.book.unit('inherited whole shell in the original actual phase before independent cap poses',
                      [S.parent.tag(),g.id,float(beta)],lambda:Coaxial(S.parent,g,beta))
        self.parent_mesh=P
        for key in ('bottom','core','waist','reflect','iy','ip','upper','lower','np','nr','ncore','nlow','faces'):
            setattr(self,key,getattr(P,key))
        self.field_y=np.ones(len(P.Y));self.field_y[P.waist]=0;self.field_y[P.core]=g.y[P.iy[P.core]]
        self.angle=g.p[P.ip]+beta
        self.original=rotation(P.Y,np.array([0.,0.,1.]),np.asarray(beta))
        self.Y=self.original.copy()
        for i in range(2):
            ids=np.flatnonzero(self.bottom==bool(i))
            self.Y[ids]=S.basis.transform(self.original[ids],self.field_y[ids],self.angle[ids],S.q[i])
        self.full=dict(P.full,V=self.Y)
        self.seam=P.seam*np.sqrt(3.)
        self.duplicates=len(self.Y)-len(np.unique(self.Y[:,0],axis=0))
        T=self.Y[:,1:3];W=np.cross(T[:,0],T[:,1]);self.area=np.linalg.norm(W,axis=-1)
        if not np.isfinite(self.Y).all() or min(self.area)<=0:raise ValueError('singular independently posed complete shell')
        self.g=T@T.swapaxes(1,2);self.normal=W/self.area[:,None];self.tree=cKDTree(self.Y[:,0])
    def labels(self,i):return dict(super().labels(i),physical_hemisphere=(-1 if self.bottom[i] else 1))
    def columns(self,ids):
        ids=np.asarray(ids,int);S=self.surface;n=S.basis.side_count;ans=np.zeros((len(ids),2*n,6,3))
        for i in range(2):
            take=np.flatnonzero(self.bottom[ids]==bool(i));j=ids[take]
            if len(j)==0:continue
            X=self.original[j];y=self.field_y[j];p=self.angle[j]
            shape,xyz=S.basis.shapes(y,p);nm=S.basis.npose
            # Only the smooth physical pose fields are extended holomorphically.
            for k in range(nm):
                q=S.q[i].astype(complex);q[k]+=1e-25j
                ans[take,i*n+k]=S.basis.transform(X,y,p,q).imag*1e25
            # At fixed rotations all Cartesian columns are exactly affine.
            values=xyz[:,:,None,:,None]*np.eye(3)[None,None,:,None,:]
            nxyz=n-nm
            mats=values.reshape(-1,6,3)
            pose=np.einsum('nrd,rj->njd',shape,S.q[i,:nm].reshape(-1,5))
            for axis,angles in ((np.array([1.,0.,0.]),pose[:,0]),(np.array([0.,1.,0.]),pose[:,1])):
                mats=turn(mats,axis,np.repeat(angles,nxyz,axis=0))
            ans[take,i*n+nm:(i+1)*n]=mats.reshape(len(j),nxyz,6,3)
        return ans
