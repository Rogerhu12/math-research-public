"""Construct a common full-sphere dual-quaternion deformation from actual endpoint positions, with native spatial two-jets."""
import numpy as np
from scipy.spatial.transform import Rotation
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import weights,prod,chain,clock


def crossjet(a,b):
    return np.stack([prod(a[:,:,1],b[:,:,2])-prod(a[:,:,2],b[:,:,1]),
                     prod(a[:,:,2],b[:,:,0])-prod(a[:,:,0],b[:,:,2]),
                     prod(a[:,:,0],b[:,:,1])-prod(a[:,:,1],b[:,:,0])],axis=2)


def hamilton(a,b):
    x,X=a[:,:,:1],a[:,:,1:];y,Y=b[:,:,:1],b[:,:,1:]
    v=prod(x,Y)+prod(y,X)+crossjet(X,Y)
    return np.concatenate((prod(x,y)-np.sum(prod(X,Y),axis=2,keepdims=True),v),axis=2)


def pure(v):return np.concatenate((np.zeros(v.shape[:2]+(1,)),v),axis=2)


def directions(count):
    if count==6:return np.vstack((np.eye(3),-np.eye(3)))
    if count==8:
        return np.array([[i,j,k] for i in (-1.,1.) for j in (-1.,1.) for k in (-1.,1.)])/np.sqrt(3.)
    if count==14:return np.vstack((directions(6),directions(8)))
    raise ValueError('unsupported material pose bank')


def local_poses(X,Y,W,area):
    """Only position rows of the wide endpoint enter."""
    p=[];q=[];omega=[];radius=[];fit=[]
    for j in range(W.shape[1]):
        w=area*W[:,j];w=w/w.sum()
        x=w@X;y=w@Y
        dx=X-x;dy=Y-y
        cov=(w[:,None]*dy).T@dx
        a,s,b=np.linalg.svd(cov)
        orient=np.ones(3);orient[-1]=np.sign(np.linalg.det(a@b))
        rot=(a*orient)@b
        v=Rotation.from_matrix(rot).as_rotvec()
        p.append(x);q.append(y);omega.append(v);radius.append(np.sqrt(w@np.sum(dx*dx,axis=1)))
        fit.append(dict(position_rms=float(np.sqrt(w@np.sum((dx@rot.T-dy)**2,axis=1))),singular_values=s))
    return np.array(p),np.array(q),np.array(omega),np.array(radius),fit


class Bank:
    def __init__(self,axes,sharp,pivots,targets,omega,max_angle,translation_gain,rotation_gain):
        self.axes=np.array(axes);self.sharp=float(sharp);self.x=np.asarray(pivots,float);self.y=np.asarray(targets,float)
        self.omega=np.asarray(omega,float);self.max_angle=float(max_angle)
        self.translation_gain=float(translation_gain);self.rotation_gain=float(rotation_gain)
        if (self.x.shape!=self.y.shape or self.x.shape!=self.omega.shape or self.x.shape!=self.axes.shape or
              not 0<max_angle<np.pi or min(translation_gain,rotation_gain)<0.):
            raise ValueError('the pose bank requires congruent control arrays and a common open quaternion hemisphere')
        angles=np.linalg.norm(self.omega,axis=1)
        self.angle=np.minimum(self.rotation_gain*angles,self.max_angle)
        self.direction=np.divide(self.omega,angles[:,None],out=np.zeros_like(self.omega),where=angles[:,None]>0.)
        self.den_lower=float(np.cos(.5*max(self.angle))**2)

    def spec(self):
        return dict(axes=self.axes,sharp=self.sharp,pivots=self.x,targets=self.y,omega=self.omega,
            max_angle=self.max_angle,translation_gain=self.translation_gain,rotation_gain=self.rotation_gain)

    def field(self,S):return weights(S,self.axes,self.sharp)

    def apply(self,Y,W,t,translations=None,with_columns=False):
        """Return the same position and native two-jet. Translation columns are exact at any finite coefficient."""
        z=clock(float(t));n=len(Y);count=len(self.angle)
        if z==0.:
            return (Y.copy(),np.zeros((n,6,3,3*count))) if with_columns else Y.copy()
        theta=z*self.angle
        s=np.sin(.5*theta);c=np.cos(.5*theta)
        a=np.column_stack((c,self.direction*s[:,None]));vec=a[:,1:]
        directed=np.cross(vec,self.x)
        rx=self.x+2*(c[:,None]*directed+np.cross(vec,directed))
        trans=self.x-rx+z*self.translation_gain*(self.y-self.x)
        if translations is not None:trans+=z*np.asarray(translations).reshape(count,3)
        dual=.5*np.column_stack((-np.sum(trans*vec,axis=1),c[:,None]*trans+np.cross(trans,vec)))
        Q=W@a;D=W@dual
        qc=Q.copy();qc[:,:,1:]*=-1.
        den=prod(Q,Q).sum(axis=2)
        if np.any(den[:,0]<=0.):raise ArithmeticError('invalid real physical quaternion blend')
        inv=chain(den,lambda t:1./t,lambda t:-1./t**2,lambda t:2./t**3)
        result=prod((hamilton(hamilton(Q,pure(Y)),qc)+2.*hamilton(D,qc))[:,:,1:],inv[:,:,None])
        if not with_columns:return result
        # delta translation in bone j maps through Im[(0,delta) r_j conjugate(Q)].
        # For every direction this is affine in the complete physical position, including all five derivatives.
        jac=np.empty((n,6,3,3*count))
        for j in range(count):
            bone=np.zeros_like(Q);bone[:,0]=a[j]
            coeff=hamilton(bone,qc)
            norm=prod(z*W[:,:,j],inv)
            for k,e in enumerate(np.eye(3)):
                v=coeff[:,:,:1]*e+np.cross(e,coeff[:,:,1:])
                jac[:,:,:,3*j+k]=prod(norm[:,:,None],v)
        return result,jac


def prepare(sphere,X,Y,area):
    models=[];rows=[]
    for count,sharp in ((6,2.),(8,4.5),(14,7.)):
        axes=directions(count);Wt=weights(sphere,axes,sharp)
        x,y,v,r,doc=local_poses(X,Y,Wt[:,0],area)
        rows.append(dict(count=count,sharp=sharp,pivots=x,targets=y,angles=np.linalg.norm(v,axis=1),radii=r,fit=doc))
        for translation,rotation in ((.40,.55),(.76,.90),(1.,1.)):
            models.append(Bank(axes,sharp,x,y,v,2.62,translation,rotation))
    return models,rows
