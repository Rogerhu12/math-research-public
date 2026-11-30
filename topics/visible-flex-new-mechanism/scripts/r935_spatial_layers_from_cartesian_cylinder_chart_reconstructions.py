"""Shared two-jet Cartesian displacement tables for complete cylinder-chart routes."""
import numpy as np

from r885_complete_named_scientific_operands import aid,raw,sha
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_spatial_splines_across_the_long_shoulder_and_free_waist import WholeBasis,SpatialSurface
from r935_complete_sphere_geometry_with_the_released_isometric_cylinder import Mesh as WaistMesh


class Basis:
    def __init__(self,breaks,tables):
        self.bulk=WholeBasis(breaks);self.tables=list(tables);self.n=self.bulk.count-2
        self.count=self.n+len(self.tables)
        self.description=['fixed-axis coframe reconstructions, and Cartesian fields with both original ports held',
             self.bulk.breaks,[(aid(t.y),aid(t.c.real),aid(t.c.imag)) for t in self.tables]]
    def jets(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float));v=self.bulk.jets(y,p,beta)[...,2:,:,:]
        add=[];orders=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        for t in self.tables:
            active=(y>t.y[0])&(y<t.y[-1]);values=np.zeros(y.shape+(6,3))
            if np.any(active):
                z=y[active];a=p[active]+beta
                values[active]=np.stack([t.values(z,a,i,j) for i,j in orders],axis=-2)
            add.append(rotate(values,beta))
        return np.concatenate((v,np.stack(add,axis=-3)),axis=-3) if add else v


class Shape(SpatialSurface):
    def __init__(self,parent,basis,q):
        super().__init__(parent,basis,q)
        self.own_waist_translation=np.zeros(2);self.waist_coefficient_offset=None
        self.modes=parent.modes;self.port=parent.port
    def circle(self,*args):return self.parent.circle(*args)
    def port_summary(self):return self.parent.port_summary()
    def added_displacement(self):
        v=self.parent.added_displacement()+float(np.sum(abs(self.q[:self.basis.n])))
        for a,t in zip(self.q[self.basis.n:],self.basis.tables,strict=True):
            # Bernstein convexity and the Fourier triangle bound on the full positional displacement field.
            bounds=np.max(np.linalg.norm(t.poly.c,axis=-1),axis=(0,1))
            v+=abs(a)*float(bounds@t.mult)
        return v


class Mesh(WaistMesh):
    def columns(self,ids):
        ids=np.asarray(ids,dtype=int);out=np.zeros((len(ids),self.basis.count,6,3));use=self.core[ids];k=ids[use]
        if len(k):
            J=self.basis.jets(self.grid.y[self.iy[k]],self.grid.p[self.ip[k]],self.beta)
            J[...,2]*=self.reflect[k,None,None];out[use]=J
        return out


def checked_columns(S,g,dt):
    n=S.basis.count;result=[]
    for seed in (5.,11.):
        j=np.arange(1,n+1);d=np.cos(seed*j)+np.sin(j*np.sqrt(3)+seed);d/=np.linalg.norm(d)
        pair=[Shape(S.parent,S.basis,S.q+i*dt*d) for i in (1.,-1.)]
        for b in (0.,1.23):
            C=Mesh(S,g,b);hi,lo=[Mesh(v,g,b) for v in pair]
            ids=np.unique(np.r_[np.linspace(0,len(C.Y)-1,99,dtype=int),C.upper[::max(1,len(C.upper)//51)]])
            direct=np.einsum('nkij,k->nij',C.columns(ids),d);diff=(hi.Y[ids]-lo.Y[ids])/(2*dt)
            e=abs(diff-direct)/np.maximum(1.,np.maximum(abs(direct),abs(diff)))
            result.append(dict(seed=seed,phase=b,relative=e.max(axis=(0,2)).tolist(),absolute=abs(diff-direct).max(axis=(0,2)).tolist()))
    return result
