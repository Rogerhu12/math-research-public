"""A fixed physical post-pose Cartesian field and the true columns of the joint candidate including both stationary caps."""
import numpy as np

from r885_complete_named_scientific_operands import aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_fit_all_gauss_frame_jets_and_read_the_complete_retimed_shell import Shape
from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import Pose,Mesh,apply


class Preimage(Shape):
    def __init__(self,parent,basis,q,profiles,original_pose):
        super().__init__(parent,basis,q)
        self.profiles=profiles;self.previous_pose=np.asarray(original_pose,float).copy()
        self._tag=['Cartesian field before the inverse of a fixed current cap rotation',self._tag,
                   profiles.description,aid(self.previous_pose)]
    def orbit(self,y,p,beta):
        if not np.any(self.q):return self.parent.orbit(y,p,beta)
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            Z=rotate(self.basis.jet(y,p+beta,self.q),beta)
            a,_=self.profiles.motions(y,self.previous_pose)
            return dict(six=self.parent.orbit(y,p,beta)['six']+apply(Z,-a,np.zeros_like(a),1.))
        return self.book.unit('spatial correction conjugated by the actual starting cap pose',
                              [self.tag(),aid(y),aid(p),float(beta)],read)


class Directions(Pose):
    def __init__(self,center,basis,fields):
        super().__init__(center.parent,center.basis,center.q,center.limits)
        self.xyz=basis;self.fields=np.asarray(fields,float)
        self.design=['two distinct joint Cartesian fit directions',basis.name,aid(self.fields)]
    def tag(self):return [super().tag(),self.design]
    def trial(self,dx):
        k=len(self.fields);q=np.einsum('k,kij->ij',dx[:k],self.fields)
        inner=self.parent
        if np.any(q):inner=Preimage(inner,self.xyz,q,self.basis,self.q)
        return Pose(inner,self.basis,self.q+dx[k:],self.limits)


class JointMesh(Mesh):
    def columns(self,ids):
        ids=np.asarray(ids,dtype=int);S=self.surface;pose=super().columns(ids)
        if not isinstance(S,Directions):return pose
        k=len(S.fields);out=np.zeros((len(ids),k,6,3));active=self.core[ids];idx=ids[active]
        if len(idx):
            y=self.grid.y[self.iy[idx]];p=self.grid.p[self.ip[idx]]+self.beta
            J=np.stack([rotate(S.xyz.jet(y,p,v),self.beta) for v in S.fields],axis=1)
            J[...,2]*=self.reflect[idx,None,None];out[active]=J
        return np.concatenate((out,pose),axis=1)


def confirm(D,g,step):
    z=np.arange(len(D.fields)+len(D.q),dtype=float)
    d=np.cos(z*np.sqrt(7)+.23)+np.sin(z*np.sqrt(3));d/=np.linalg.norm(d)
    n=len(D.fields)+D.basis.n
    total=d[n:].sum()
    if min(D.lift_end-D.limits[0],D.limits[1]-D.lift_end)<2*step*abs(total):
        d[n:]-=total/D.basis.n;d[-1]-=d[n:].sum()
    out=[]
    for beta in (0.,.81,np.pi):
        ref=JointMesh(D,g,beta)
        ids=np.unique(np.r_[np.linspace(0,len(ref.Y)-1,93,dtype=int),ref.upper[::max(1,len(ref.upper)//64)]])
        J=ref.columns(ids);a,b=(Mesh(D.trial(sign*step*d),g,beta) for sign in (1.,-1.))
        fd=(a.Y[ids]-b.Y[ids])/(2*step);v=np.einsum('nkij,k->nij',J,d)
        out.append((abs(fd-v)/np.maximum(1,np.maximum(abs(fd),abs(v)))).max(axis=(0,2)).tolist())
    return dict(real_six=out,peak=float(np.max(out)))
