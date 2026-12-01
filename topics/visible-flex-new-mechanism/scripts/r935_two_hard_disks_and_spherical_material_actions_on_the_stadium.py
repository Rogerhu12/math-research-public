"""A projective spherical registration with both true moving disks and a common Cartesian correction field."""
import numpy as np
from r935_material_stadium_between_two_displaced_parallel_planar_ports import (
    HEIGHT, Jet, jet, length, inverse, sn, cs, sext, rotation)
from r935_physical_coordinate_shears_and_parallel_bodies_on_the_marked_stadium import (
    PhysicalBasis, vec_jets, fixed_lower_relief)
from r935_differentiate_the_stadium_radial_graph_on_both_faces_and_the_full_rim import intersect


def square(x):return x*x


def trajectory(a,u,beta,terrain,mode):
    hard=(u<=1.)|(u>=4.);Y=a.copy()
    ids=np.flatnonzero(~hard);root_error=0.
    if len(ids):
        x,y,z=vec_jets(a[ids]);v=x-z*(1/HEIGHT)
        ri=inverse(length(square(v)+square(y)))
        c,s=v*ri,y*ri
        h=z*ri*(1/HEIGHT)
        if np.max(np.abs(h.v))>1.+3e-9:
            raise ValueError('a free label entered the complementary hard ray cap')
        gate=(1.-h*h)*(1.-h*h)*(1.-h*h)
        # Each individual triangular clock fixes both hard caps through its full two-jet.
        theta=jet(np.full(len(ids),beta))
        if mode:
            az,mer,harmonic,parity=mode
            time=(1-np.cos(beta))*.5
            wave=s if harmonic==1 else 2*c*s
            theta=theta+az*time*gate*wave*(h if parity else 1.)
        c2=c*cs(theta)-s*sn(theta);s2=s*cs(theta)+c*sn(theta)
        if mode:
            wave2=c2 if harmonic==1 else c2*c2-s2*s2
            h=h+mer*time*gate*wave2
        d=sext((c2+h,s2,HEIGHT*h))
        Y[ids],root_error=intersect(d,terrain)
    Y[:,0,0]+=1.;Y=rotation(Y,-beta);Y[:,0,0]-=1.
    Y[hard]=a[hard];top=u<=1.
    Y[top,0,0]+=2*(np.cos(beta)-1.);Y[top,0,1]-=2*np.sin(beta)
    return fixed_lower_relief(Y,u,terrain),root_error


class RaySpace(PhysicalBasis):
    def __init__(self,cfg):
        super().__init__(cfg)
        self.modes=cfg['ray_clocks']
        self.leading=1+len(self.modes);self.dim=self.leading+len(self.temporal)*3*self.rank
        self.scales=np.r_[np.full(self.leading,cfg['seed_trust']),np.full(self.dim-self.leading,cfg['physical_trust'])]
        self.max_root_error=0.
        self.core_cache={};self.jet_cache={}

    def bank(self,u,p,beta):
        key=(u.tobytes(),p.tobytes(),float(beta))
        cache=self.core_cache if len(u)>100 else self.jet_cache
        if key in cache:return cache[key]
        X,a,s,bank=self.fields(u,p)
        Y,err=trajectory(a,u,beta,self.terrain,None)
        tr=np.array([2*(np.cos(beta)-1),-2*np.sin(beta),0.])
        vals=[X+np.stack(s.six(),axis=1)[:,:,None]*tr-Y]
        for mode in self.modes:
            z,e=trajectory(a,u,beta,self.terrain,mode);err=max(err,e);vals.append(z-Y)
        self.max_root_error=max(self.max_root_error,err)
        cols=np.stack(vals,axis=-1)
        cols[(u<=1.)|(u>=4.)]=0.
        if len(cache)>=150:cache.clear()
        cache[key]=(Y,cols)
        return Y,cols

    def six(self,u,p,beta,q,der=False):
        u,p=np.broadcast_arrays(u,p);u=u.ravel();p=p.ravel()
        X,a,s,bank=self.fields(u,p)
        if beta==0.:return (X.copy(),np.zeros((*X.shape,self.dim))) if der else X.copy()
        Y,columns=self.bank(u,p,beta);L=self.leading
        sig=np.array([np.sin(k*beta) if k>0 else 1-np.cos(k*beta) for k in self.temporal])
        v=Y+columns@q[:L]+bank@np.tensordot(sig,q[L:].reshape(len(sig),self.rank,3),axes=1)
        if not der:return v
        J=np.zeros((*v.shape,self.dim));J[:,:,:,:L]=columns
        for j,t in enumerate(sig):
            for k in range(3):J[:,:,k,L+j*3*self.rank+k:L+(j+1)*3*self.rank:3]=t*bank
        return v,J
