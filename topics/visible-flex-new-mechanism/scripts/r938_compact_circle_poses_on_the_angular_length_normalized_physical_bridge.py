"""Move each complete normalized latitude by a compact physical rotation and translation."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BSpline
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import variable
from r938_independent_spatial_fields_at_the_attained_two_bridge_curvature_supports import Candidate as Cartesian,key,NC
from r938_positive_height_root_and_outward_angular_registration_on_each_physical_latitude import registered_row,angular_clock,L,EDGE,EXTENSION,NODES,KERNEL

VERSION='R938-outer-retained-Cartesian-and-inner-length-normalized-physical-circle-poses-v1'
COUNT=15
BASIS=BSpline.basis_element(np.arange(5,dtype=float),extrapolate=False)
CROSS=np.array([[[0,0,0],[0,0,-1],[0,1,0]],[[0,0,1],[0,0,0],[-1,0,0]],[[0,-1,0],[1,0,0],[0,0,0]]],float)
EYE=np.eye(3)


def product(a,b):
    return (a[0]@b[0],a[1]@b[0]+a[0]@b[1],
        a[2]@b[0]+2*a[1]@b[1]+a[0]@b[2])


def act(M,Y):
    def mul(m,v):return np.einsum('tij,tpj->tpi',m,v)
    v,vt,vp,vtt,vtp,vpp=Y;q,qt,qtt=M
    return np.array([mul(q,v),mul(q,vt)+mul(qt,v),mul(q,vp),
        mul(q,vtt)+2*mul(qt,vt)+mul(qtt,v),mul(q,vtp)+mul(qt,vp),mul(q,vpp)])


def matrix_jet(axis,components):
    a,at,att=[v[:,None,None] for v in components]
    v=CROSS[axis];v2=v@v
    A=EYE+np.sin(a)*v+(1-np.cos(a))*v2
    B=np.cos(a)*v+np.sin(a)*v2
    C=-np.sin(a)*v+np.cos(a)*v2
    return (A,B*at,C*at**2+B*att),(B,C*at,-B*at**2+C*att)


class Candidate(Cartesian):
    def configure(self,spec):
        self.capacity_spec=tuple(spec)

    def set_cart(self,controls):
        super().set_cart(controls)
        self.port_id=[VERSION,self.port_id,list(self.capacity_spec),NODES,KERNEL]

    @lru_cache(maxsize=1536)
    def geometry(self,tkey,pkey):
        t=np.frombuffer(tkey,'<f8');p=np.frombuffer(pkey,'<f8')
        r=self.clock.at(variable(t[:,None],(1,0,0)))
        s,m,mt=[np.array(np.broadcast_to(r.at(j,0),(len(t),1)),float).ravel() for j in range(3)]
        x=s-float(EXTENSION);ix=np.flatnonzero((x>=0)&(x<=L))
        if not len(ix):return ix,None,None
        x=x[ix];m=m[ix];mt=mt[ix]
        a=np.stack([registered_row(float(v),pkey,self.capacity_spec) for v in x],axis=1)
        radial=a[1].copy()
        a[1]*=m[:,None,None];a[3]=a[3]*m[:,None,None]**2+radial*mt[:,None,None]
        a[4]*=m[:,None,None]
        step=(L-2*EDGE)/(COUNT+3)
        y=(x[:,None]-EDGE)/step-np.arange(COUNT)
        mask=(y>0)&(y<4)
        R=[]
        for k in range(3):
            h=np.zeros_like(y);h[mask]=BASIS(y[mask],nu=k)/step**k;R.append(h)
        B=(R[0],R[1]*m[:,None],R[2]*m[:,None]**2+R[1]*mt[:,None])
        return ix,a,B

    def posed(self,t,p,columns):
        ix,Y,B=self.geometry(key(t),key(p))
        if not len(ix):return ix,None,None
        trans,rot=self.cart[0,:COUNT],self.cart[0,COUNT:]
        delta=[h@trans for h in B]
        a=[h@rot for h in B]
        mats=[];ders=[]
        for axis in range(3):
            M,D=matrix_jet(axis,[v[:,axis] for v in a]);mats.append(M);ders.append(D)
        compose=lambda M:product(M[2],product(M[1],M[0]))
        out=act(compose(mats),Y)
        for j,k in ((0,0),(1,1),(3,2)):out[j]+=delta[k][:,None,:]
        if not columns:return ix,out,None
        J=np.zeros((*out.shape,2*COUNT,3))
        for j,k in ((0,0),(1,1),(3,2)):
            J[j,:,:,:,:COUNT,:]=B[k][:,None,None,:,None]*EYE[None,None,:,None,:]
        for axis in range(3):
            factors=list(mats);factors[axis]=ders[axis]
            # The first three derivatives of R with respect to alpha enter
            # the t,t' derivatives of each independent rotation-generator column.
            grad=compose(factors);V=act(grad,Y)
            v=B[0][:,None,None,:];d=B[1][:,None,None,:];dd=B[2][:,None,None,:]
            g=V[...,None]*v[None]
            g[1]+=V[0,...,None]*d
            g[3]+=2*V[1,...,None]*d+V[0,...,None]*dd
            g[4]+=V[2,...,None]*d
            J[:,:,:,:,COUNT:,axis]=g
        return ix,out,J.reshape(*out.shape,3*2*COUNT)

    def meridians(self,t,p,a,values,parameter=None,certification=None):
        old=super().meridians(t,p,a,values,parameter,certification)
        ix,Y,_=self.posed(t,p,False)
        if not len(ix):return old
        six=old['six'].copy();six[:,ix]=Y
        if 'column' in old:
            j=old['column'].copy();j[:,ix]=0.
            old=dict(old,column=j)
        return dict(old,six=six,angular_length_spec=self.capacity_spec)

    def shape_jac(self,t,p,a,values):
        if self.active_space!='Cartesian':raise ValueError('this successor varies physical circle poses and Cartesian outer fields')
        J=super().shape_jac(t,p,a,values)
        ix,_,local=self.posed(t,p,True)
        if len(ix):
            J[:,ix]=0.;J[:,ix,:,:,:COUNT*6]=local
        return J

    def position_columns(self,t,p):
        J=super().position_columns(t,p)
        ix,_,local=self.posed(t,p,True)
        if len(ix):
            J[ix]=0.;J[ix,:,:,:COUNT*6]=local[0]
        return J

    def exact_known_pairs(self,q,insertion):
        return dict(family=VERSION,full_insertion=float(insertion)==1.,
            angular_metric='sampled physical speed versus finite positive Jackson density',
            first_horizontal_graph_at_zero_pose=not bool(np.any(self.cart[0])),continuous_qualification=False)
