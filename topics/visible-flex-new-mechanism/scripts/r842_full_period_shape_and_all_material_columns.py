"""World positions and exact first/second material derivatives of the new full-ring coordinates."""
import numpy as np
from numpy.polynomial import Polynomial,Legendre
import r750_rigid_annulus as hard
import r811_literal_periodic_displacement as tensor
import r829_whole_ring_positions_and_all_shifted_controls as parent
import r842_returned_physical_meridian_and_parallel_material as shape
import r842_whole_ring_phase_axial_and_spatial_speed as full


def count(degree):
    if degree not in (3,5):raise ValueError('Unknown true material degree.')
    return 8+3*degree*(2*degree+1)


def label(d,j):
    if not 0<=j<count(d):raise IndexError('No such physical shape column.')
    if j<8:return ('profile',1 if j<4 else -1,j%4)
    a,k=divmod(j-8,2*d+1)
    radial,axis=divmod(a,3)
    return ('shoulder',radial,axis,k)


def extend(z,d):
    old=next((v for v in (3,5) if len(z)==count(v)),None)
    if old is None or old>d:raise ValueError('Different angular material dimensions.')
    out=np.zeros(count(d))
    ids={label(d,i):i for i in range(len(out))}
    for j,v in enumerate(z):out[ids[label(old,j)]]=v
    return out


def shoulder(i,axis,j,e,s,period,phase,second):
    # This polynomial mask vanishes through second order at both true material cutoffs.
    v=(2*e-shape.FOOT-shape.END)/(shape.END-shape.FOOT)
    poly=Polynomial([1.,0.,-1.])**3*Legendre.basis(i).convert(kind=Polynomial)
    freq=(j+1)//2*2*np.pi/period
    arg=freq*s
    series=(np.ones_like(s),np.zeros_like(s),np.zeros_like(s)) if j==0 else (
            (np.cos(arg),-freq*np.sin(arg),-freq**2*np.cos(arg)) if j%2 else
            (np.sin(arg),freq*np.cos(arg),-freq**2*np.sin(arg)))
    axis_vector=hard.turn(phase)[:,axis]
    rd=[poly.deriv(k)(v)*(2/(shape.END-shape.FOOT))**k for k in range(3)]
    return np.stack([.015*phase*rd[a][:,None,None]*series[b][None,:,None]*axis_vector
                     for a,b in tensor.DER[:6 if second else 3]])


class Names(parent.Names):
    @staticmethod
    def named(k):return 'r842_'+k[5:] if k.startswith('r821_') else k


class Rings(parent.Rings):
    def __init__(self,material):
        super().__init__(material);self.mat=material;self.p=Names(material.p)

    def split(self,d,q):
        n=count(d);q=np.asarray(q,float)
        if q.ndim!=1 or len(q)<=n or not np.isfinite(q).all():raise ValueError('Invalid physical controls.')
        b=q[:-n];self.mat.rings.split(d,b)
        return b,q[-n:]

    def grid(self,ref):return self.mat.rings.grid(ref)

    def increment(self,ph,d,ref,q,e,s,cols=None,second=True):
        b,z=self.split(d,q);e=np.asarray(e,float);s=np.asarray(s,float)
        active=(e>shape.FOOT)&(e<shape.END)
        zeros=np.zeros((6 if second else 3,len(e),len(s),3)+(() if cols is None else (cols[1]-cols[0],)))
        if cols is not None and not 0<=cols[0]<cols[1]<=len(q):raise IndexError('Wrong complete shape-column interval.')
        if not np.any(active) or ph==0. or (cols is None and not np.any(z)) or (cols is not None and cols[1]<=len(b)):
            return zeros
        ids=np.flatnonzero(z) if cols is None else np.arange(max(0,cols[0]-len(b)),cols[1]-len(b))
        rr=e[active];P=self.build.ring.length;by_sign={}
        for j in ids:
            mode=label(d,j)
            if mode[0]=='profile':
                sign=mode[1]
                if sign not in by_sign:
                    k=[ph,self.level,ref,sign,self.parent.array_id(rr),self.parent.array_id(s),second]
                    name='r842_complete_physical_shape_jets_on_the_actual_world_material_points'
                    if self.p.filename(name,k).is_file():a=self.p.get(name,k,None)
                    else:
                        c=full.full_coefficients(self,ph,ref,sign);g=full.fixed_source_grid(self,ref)
                        a=self.p.get(name,k,lambda:tensor.read(g,c,rr,s,second))
                    by_sign[sign]=a
                new=by_sign[sign][...,mode[2]]
            else:
                k=[ph,self.level,*mode[1:],self.parent.array_id(rr),self.parent.array_id(s),second]
                new=self.p.get('r842_exact_cartesian_radial_and_periodic_window_column',k,
                          lambda:shoulder(*mode[1:],rr,s,P,ph,second))
            if cols is None:zeros[:,active]+=z[j]*new
            else:zeros[...,len(b)+j-cols[0]][:,active]=new
        return zeros
