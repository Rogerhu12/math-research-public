"""Physical graph frames chosen from the true metric rays and the active surface normal."""
import numpy as np
from r940_apply_a_true_two_dimensional_spindle_graph_with_a_fixed_horizontal_normal_and_a_flat_normal_depth_window import Graph, curvature_rows, ray_rows


class TiltedGraph:
    """The coordinates (e, lateral, slope) are an actual orthonormal world frame."""
    def __init__(self,center,axis,slope,width,height,depth,n_z=12,n_v=13):
        self.center=np.array(center,dtype=float)
        self.e=np.asarray(axis,dtype=float)
        self.e=self.e/np.linalg.norm(self.e)
        slope=np.asarray(slope,dtype=float)
        slope=slope-(slope@self.e)*self.e
        slope=slope/np.linalg.norm(slope)
        self.lateral=np.cross(slope,self.e)
        self.rotation=np.array([self.e,self.lateral,slope])
        self.g=Graph(np.zeros(3),np.array([1.,0.,0.]),(-height,height),(-width,width),depth,n_z,n_v)
        self.depth=depth
        self.width=width
        self.height=height
        self.size=self.g.size
        self.shape=self.g.shape

    def active(self,X):
        v=(X-self.center)@self.rotation.T
        return (abs(v[:,0])<self.depth)&(abs(v[:,1])<self.width)&(abs(v[:,2])<self.height)

    def read_basis(self,X):
        local=(X-self.center)@self.rotation.T
        v,g,h=self.g.read_basis(local)
        h=np.einsum('ai,nmab,bj->nmij',self.rotation,h,self.rotation,optimize=True)
        return v,g@self.rotation,h

    def apply(self,W,c):
        result=W.copy()
        ids=np.flatnonzero(self.active(W[0]))
        if not len(ids):return result
        local=W[:,ids]@self.rotation.T
        local[0]-=self.center@self.rotation.T
        # Transform the displacements only, preserving untouched inputs exactly.
        result[:,ids]+=(self.g.apply(local,c)-local)@self.rotation
        return result

    def lipschitz_along_outward(self,co):
        return self.g.lipschitz_along_outward(co)


def both_reflected_ends(field,X,Y,N,flip_x,flip_y,sign,radius):
    d=Y*flip_y-X*flip_x
    f0,grad,_=field.read_basis(X)
    f1,_,_=field.read_basis(Y)
    ex,ey=field.e*flip_x,field.e*flip_y
    nu=N@field.e
    newN=N*flip_x
    dt=d*flip_x-np.sum(d*newN,axis=1)[:,None]*N
    dn=-nu[:,None]*np.einsum('nmi,ni->nm',grad,dt)
    nd=f1*np.sum(newN*ey,axis=1)[:,None]-f0*nu[:,None]
    dd=f1*np.sum(d*ey,axis=1)[:,None]-f0*np.sum(d*ex,axis=1)[:,None]
    return 2*sign[:,None]*radius*(dn+nd)-2*dd
