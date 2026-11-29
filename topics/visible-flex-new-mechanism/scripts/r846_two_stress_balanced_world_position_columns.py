"""Two independent complete-fillet world fields with the five literal material derivatives."""
import numpy as np

import r750_rigid_annulus as hard
import r811_literal_periodic_displacement as tensor
import r829_whole_ring_positions_and_all_shifted_controls as parent
import r846_exact_source_fillet_stress_and_material_waves as shape


def count(degree):
    if degree not in (3,5):raise ValueError('Unknown physical parent degree.')
    return 2


def extend(z,d):
    if np.shape(z)!=(count(d),):raise ValueError('Two distinct true wave amplitudes required.')
    return np.asarray(z).copy()


class Names(parent.Names):
    @staticmethod
    def named(k):return 'r846_'+k[5:] if k.startswith('r821_') else k


class Rings(parent.Rings):
    def __init__(self,material):
        super().__init__(material);self.mat=material;self.p=Names(material.p)

    def split(self,d,q):
        q=np.asarray(q,float);n=count(d)
        if q.ndim!=1 or len(q)<=n or not np.isfinite(q).all():raise ValueError('Invalid two-wave controls.')
        self.mat.rings.split(d,q[:-n])
        return q[:-n],q[-n:]

    def grid(self,ref):return self.mat.rings.grid(ref)

    def increment(self,ph,d,ref,q,e,s,cols=None,second=True):
        b,z=self.split(d,q);e=np.asarray(e,float);s=np.asarray(s,float)
        active=(e>shape.FOOT)&(e<shape.END);jmax=6 if second else 3
        extra=() if cols is None else (cols[1]-cols[0],)
        ans=np.zeros((jmax,len(e),len(s),3)+extra)
        if cols is not None and not 0<=cols[0]<cols[1]<=len(q):raise IndexError('Wrong complete column interval.')
        if not np.any(active) or ph==0. or (cols is None and not np.any(z)) or (cols is not None and cols[1]<=len(b)):
            return ans
        if ref not in (1,2):raise ValueError('Unknown physical quadrature representation.')
        R=shape.radial(e[active]);period=self.build.ring.length
        active_columns=np.flatnonzero(z) if cols is None else range(max(0,cols[0]-len(b)),cols[1]-len(b))
        for j in active_columns:
            if j==0:S=np.stack((np.ones_like(s),np.zeros_like(s),np.zeros_like(s)))
            else:S=shape.angular(s,period)*shape.both(self)['alpha'][ref-1]
            axis=hard.turn(ph)[:,0]
            new=np.stack([shape.SCALE*ph*R[a,:,None,None]*S[l,None,:,None]*axis
                          for a,l in tensor.DER[:jmax]])
            if cols is None:ans[:,active]+=z[j]*new
            else:ans[...,len(b)+j-cols[0]][:,active]=new
        return ans
