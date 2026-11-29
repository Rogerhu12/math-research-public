"""The actual upper and reflected lower vertical area correction on the unchanged hard R925 datum."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from r885_complete_named_scientific_operands import aid
from r930_registered_cartesian_surface_and_full_orbit import grids
from r859_material_two_jets_with_variations import variable,lift
from r912_two_whole_caps_and_one_free_connector_at_fixed_material import six

AMP=1/25000
ID='R935-actual-closed-shell-physical-area-and-stationary-grips-v1'


def cutoff(x):
    v=1.-x*x
    return (v*v*v).where(v.value>0,lift(0.))


def bump(x,p):
    x,p=np.broadcast_arrays(np.asarray(x,float),np.asarray(p,float))
    if not np.isfinite(x).all() or not np.isfinite(p).all() or np.any((x<0)|(x>1)):
        raise ValueError('invalid complete R925 coordinates')
    rows=np.zeros((*x.shape,6,3))
    on=x>=38/39
    if not np.any(on):return rows
    v=39*variable(x[on],(1,0,0))-38
    phi=variable(p[on],(0,1,0))
    w=1.-v;g=1.+v;r=(g.log()/3).exp()
    f=1.-w*w*w*g;fp=3*w*w*g-w*w*w
    z=1.-w*r;zp=r-w/(3*r*r)
    rr=.82-.02*f*f*f*z
    rp=-.02*(3*f*f*fp*z+f*f*f*zp);hp=fp/100
    length=(rp*rp+hp*hp).sqrt()
    rho=rr+.105*hp/length
    f0=cutoff((rho-.86)/.04)*cutoff(4*phi.sincos()[1])
    vec=six([lift(0.),lift(0.),f0],p[on].shape)
    rows[on]=vec
    return rows


def from_parent(world,x,p):
    x,p=np.broadcast_arrays(x,p)
    return world.book.unit('R935_true_vertical_cutoff_in_the_original_unbent_material_patch',
                            [ID,aid(x),aid(p)],lambda:bump(x,p))


def full_six(world,x,p,amplitude):
    x,p=np.broadcast_arrays(np.asarray(x,float),np.asarray(p,float))
    key=[world.spatial.tag()[:3],aid(x),aid(p),float(amplitude)]
    def read():
        Z=from_parent(world,x,p);Y=world.raw(x,p);Q=Y+amplitude*Z
        if not np.isfinite(Q).all():raise ValueError('nonfinite actual changed field')
        return dict(six=Q,true_direction=Z,raw_unlifted=Y)
    return world.book.unit('R935_spatial_six_before_and_after_the_same_signed_vertical_change',key,read)


def quadrature(order,angles,offset):
    x,_,_,_=grids(order,5,False)
    nodes,weights=leggauss(order+2);u=[];wu=[]
    for a,b in zip(x[:-1],x[1:],strict=True):
        u.extend((a+b)/2+(b-a)*nodes/2);wu.extend((b-a)*weights/2)
    p=2*np.pi*(np.arange(angles)+offset)/angles
    return np.asarray(u),p,np.asarray(wu)[:,None]/angles


class Area:
    def __init__(self,world,zero,order,angles,offset):
        self.world=world;self.zero=zero;self.book=world.book
        rule=[int(order),int(angles),float(offset)]
        self.u,self.p,self.weight=self.book.unit('R935_positive_physical_integral_nodes_and_weights',
                                                 rule,lambda:list(quadrature(*rule)))
        self.key=[world.spatial.tag()[:3],zero.spatial.tag()[:3],order,angles,float(offset),aid(self.u),aid(self.p)]
        if np.any(zero.q):raise ValueError('genuine zero original geometry required')
    def data(self):
        def read():
            x=self.u[:,None];p=self.p[None,:]
            Y=self.world.raw(x,p);Y0=self.zero.raw(x,p);Z=from_parent(self.world,x,p)
            U,V=Y[...,1,:],Y[...,2,:];A,B=Y0[...,1,:],Y0[...,2,:]
            # Use the original Cartesian basis for a changed q, preserving
            # coefficient identity and avoiding subtraction of nearly equal crosses.
            from r930_registered_cartesian_surface_and_full_orbit import correction
            xx,pp=np.broadcast_arrays(x,p);delta=correction(self.world.labels,self.world.q,xx,pp)
            da,db=delta[...,1,:],delta[...,2,:]
            c0=np.cross(A,B);dc=np.cross(da,B)+np.cross(A,db)+np.cross(da,db)
            cu=np.cross(Z[...,1,:],V)+np.cross(U,Z[...,2,:])
            return dict(c0=c0,dq=dc,dlambda=cu,sampled_cartesian_reconstruction=Y-Y0-delta)
        return self.book.unit('R935_true_cross_product_and_both_physical_variation_fields',self.key,read)
    def at(self,amplitude):
        def read():
            a=self.data();C0=a['c0'];D=a['dlambda'];E=a['dq']+amplitude*D;C=C0+E
            rho=np.linalg.norm(C,axis=-1);r0=np.linalg.norm(C0,axis=-1)
            if np.min(rho)<=0 or not np.isfinite(rho).all():raise ArithmeticError('singular spatial area')
            diff=np.sum((2*C0+E)*E,axis=-1)/(rho+r0)
            slope=np.sum(C*D,axis=-1)/rho
            second=np.sum(np.cross(C,D)**2,axis=-1)/rho**3
            integral=lambda z:float(np.sum(self.weight*z))
            return dict(area=integral(rho),reference=integral(r0),difference=integral(diff),
                        slope=integral(slope),second=integral(second),minimum_area=float(rho.min()))
        return self.book.unit('R935_actual_normalized_area_and_two_derivatives_against_the_original',
                              [self.key,float(amplitude)],read)
    def root(self,offset=0.,cap=AMP):
        def solve():
            lo=-cap;hi=cap;steps=[]
            left=self.at(lo);right=self.at(hi)
            if left['slope']<=0 or not left['difference']<=offset<=right['difference']:
                return dict(bracketed=False,left=left,right=right,offset=offset)
            amplitude=0.
            for _ in range(40):
                val=self.at(amplitude);f=val['difference']-offset
                steps.append([amplitude,f,val['slope']])
                if abs(f)<=2e-16:break
                if f>0:hi=amplitude
                else:lo=amplitude
                new=amplitude-f/val['slope'] if val['slope']>0 else (lo+hi)/2
                amplitude=new if lo<new<hi else (lo+hi)/2
            return dict(bracketed=True,amplitude=amplitude,quadrature_result=self.at(amplitude),
                        bracket=[lo,hi],steps=steps,left=left,right=right,offset=offset,
                        continuous_root_certified=False)
        return self.book.unit('R935_full_physical_area_shooting_on_this_signed_pair_of_actual_surfaces',
                              [self.key,float(offset),float(cap)],solve)
