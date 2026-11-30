"""Two spatially free terminal screw coordinates with the original complete stationary cap shapes at every time."""
import numpy as np
from scipy.spatial import cKDTree

from r885_complete_named_scientific_operands import aid
from r935_complete_sphere_geometry_with_the_released_isometric_cylinder import Mesh as OldMesh
from r935_closed_r937_core_and_two_true_wings import rim_jets
from r935_shallow_stationary_relief_for_reach_one_tenth import cartesian


def cross_axis(v):
    return np.stack((-v[...,1],v[...,0],np.zeros_like(v[...,0])),axis=-1)


def rotate(v,angle):
    c=np.cos(angle);s=np.sin(angle)
    return np.stack((c*v[...,0]-s*v[...,1],s*v[...,0]+c*v[...,1],v[...,2]),axis=-1)


def apply(X,g,a,side):
    ang,dy,dyy=np.moveaxis(g,-1,0);z,zy,zyy=np.moveaxis(a,-1,0)
    Y=rotate(X,ang[...,None]);W=cross_axis(Y)
    old_y=Y[...,1,:].copy()
    Y[...,1,:]+=dy[...,None]*W[...,0,:]
    Y[...,3,:]+=2*dy[...,None]*cross_axis(old_y)+dyy[...,None]*W[...,0,:]+(dy*dy)[...,None]*cross_axis(W[...,0,:])
    Y[...,4,:]+=dy[...,None]*W[...,2,:]
    for j,f in ((0,z),(1,zy),(3,zyy)):Y[...,j,2]+=side*f
    return Y


class Profiles:
    def __init__(self,pairs):
        self.pairs=np.asarray(pairs,float)
        if self.pairs.ndim!=2 or self.pairs.shape[1]!=2 or not np.all((self.pairs[:,0]>0)&(self.pairs[:,1]<1)&(self.pairs[:,0]<self.pairs[:,1])):
            raise ValueError('every stationary end needs a nonempty open collar')
        self.n=len(self.pairs);self.count=2*self.n;self.description=['two finite end poses and open-interval speed ramps',self.pairs.tolist()]
    def values(self,y):
        w=self.pairs[:,1]-self.pairs[:,0];x=np.clip((np.asarray(y)[...,None]-self.pairs[:,0])/w,0.,1.)
        h=x*(1-x);return np.stack((x**3*(10+x*(-15+6*x)),30*h*h/w,60*h*(1-2*x)/w**2),axis=-1)
    def motions(self,y,q):
        h=self.values(y);return np.einsum('...ji,j->...i',h,q[:self.n]),np.einsum('...ji,j->...i',h,q[self.n:])
    def columns(self,Y,y,side):
        h=self.values(y);w,wy,wyy=np.moveaxis(h,-1,0);A=cross_axis(Y)
        n=len(Y);ang=w[:,:,None,None]*A[:,None]
        ang[:,:,1]+=wy[:,:,None]*A[:,None,0];ang[:,:,3]+=2*wy[:,:,None]*A[:,None,1]+wyy[:,:,None]*A[:,None,0]
        ang[:,:,4]+=wy[:,:,None]*A[:,None,2]
        z=np.zeros((n,self.n,6,3));z[:,:,0,2]=w*side[:,None];z[:,:,1,2]=wy*side[:,None];z[:,:,3,2]=wyy*side[:,None]
        return np.concatenate((ang,z),axis=1)


class Pose:
    def __init__(self,parent,basis,q,limits):
        self.parent=parent;self.basis=basis;self.q=np.asarray(q,float).copy();self.base=parent.base;self.book=parent.book
        if self.q.shape!=(basis.count,) or not np.isfinite(self.q).all():raise ValueError('invalid fixed cap pose controls')
        self.modes=parent.modes;self.port=parent.port;self.own_waist_translation=np.zeros(2);self.waist_coefficient_offset=None
        self.angle_end=float(self.q[:basis.n].sum());self.lift_end=float(self.q[basis.n:].sum());self.limits=limits
        if not limits[0]<=self.lift_end<=limits[1]:raise ValueError('cap lift is outside the common physical family')
    def tag(self):return ['actual fixed cap positions at the two original material rims',self.parent.tag(),self.basis.description,self.q.tolist(),self.limits]
    def original(self,*a):return self.parent.original(*a)
    def circle(self,*a):return self.parent.circle(*a)
    def port_summary(self):return self.parent.port_summary()
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            Z=self.parent.orbit(y,p,beta)['six'];g,a=self.basis.motions(y,self.q);return dict(six=apply(Z,g,a,1))
        return self.book.unit('same marked cylindrical orbit with finite terminal axial translations and rotations',
                              [self.tag(),aid(y),aid(p),float(beta)],read)


class Mesh(OldMesh):
    def __init__(self,S,g,beta):
        P=OldMesh(S.parent,g,beta);self.__dict__.update(P.__dict__)
        self.surface=S;self.basis=S.basis
        self.field_y=np.ones(len(P.Y));self.field_y[P.waist]=0.;self.field_y[P.core]=g.y[P.iy[P.core]]
        self.motion_side=P.reflect.copy();n=(2*P.nr-1)*P.np
        top_count=len(P.full['caps'][0]['six']);self.motion_side[n+top_count:]=-1.
        ang,z=S.basis.motions(self.field_y,S.q);self.Y=apply(P.Y,ang,z,self.motion_side)
        upper=self.Y[:P.nr*P.np].reshape(P.nr,P.np,6,3)
        self.full=dict(P.full,V=self.Y,core=dict(P.full['core'],six=upper[P.nlow:P.nlow+P.ncore]),
            known=dict(P.full['known'],low=upper[:P.nlow],high=upper[P.nlow+P.ncore:]),
            caps=[dict(P.full['caps'][0],six=self.Y[n:n+top_count]),dict(P.full['caps'][1],six=self.Y[n+top_count:])])
        old=P.full['core']['six'];new=self.full['core']['six'];seams=rim_jets(S.parent,g.p,beta,old)
        seams[0]-=S.parent.circle(g.p,beta,False)
        seams[0]=new[0]-(old[0]-seams[0])
        end_ang=np.array([S.angle_end,0.,0.]);end_z=np.array([S.lift_end,0.,0.])
        seams[1]=new[-1]-apply(old[-1]-seams[1],end_ang,end_z,1.)
        seams[2:]=rotate(seams[2:],S.angle_end)
        self.seam=float(np.max(abs(seams)));self.duplicates=len(self.Y)-len(np.unique(self.Y[:,0],axis=0))
        T=self.Y[:,1:3];W=np.cross(T[:,0],T[:,1]);self.area=np.linalg.norm(W,axis=1)
        if not np.isfinite(self.Y).all() or np.any(self.area<=0):raise ArithmeticError('nonregular complete transformed mesh')
        self.normal=W/self.area[:,None];self.g=T@T.swapaxes(1,2);self.tree=cKDTree(self.Y[:,0])
        self.angular_gram_debit=float(np.max(abs(self.g[:,1,1]-P.g[:,1,1])))
        points=[apply(cartesian(np.asarray(0.),np.asarray(-.1),sign)['six'],end_ang,end_z,sign)[0] for sign in (1,-1)]
        self.grip_span=float(np.linalg.norm(points[0]-points[1]))
        if abs(self.grip_span-2*abs(47/40+S.lift_end))>1e-12:raise ValueError('unrecognized pair of stationary grip points')
    def columns(self,ids):
        ids=np.asarray(ids,dtype=int)
        return self.basis.columns(self.Y[ids],self.field_y[ids],self.motion_side[ids])
