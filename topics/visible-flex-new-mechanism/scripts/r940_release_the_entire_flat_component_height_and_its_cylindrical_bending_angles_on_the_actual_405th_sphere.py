"""Finite changes of the height and exact unit-speed bend of an entire Euclidean component."""
import numpy as np
from r940_sew_a_complete_developable_polar_disk_to_the_actual_185_step_sphere_using_only_jets_from_one_side import J, step, pack
from r940_complete_the_larger_flat_polar_component_of_the_fixed_long_meridian_with_four_disjoint_cylindrical_ears import registered

XI, WGT = np.polynomial.legendre.leggauss(20)
XI, WGT = (XI+1)/2, WGT/2

def take(x, indices):
    return J.raw(tuple(q[indices] for q in x.q))

def ear_increment(q, cut, base, coefficients, derivative=None):
    # The two scalar coefficients add linear combinations of s^2 and s^3 to the turning angle.
    s = np.maximum(np.abs(q.v) - cut, 0.)
    t = s[:, None] * XI
    sign = np.sign(q.v)
    def angle(t, coeff):
        return t*t*(coeff[0]+coeff[1]*t/.16)
    def rate(t, coeff):
        return t*(2*coeff[0]+3*coeff[1]*t/.16)
    old, current = base, base+coefficients
    phase = angle(t, current)
    end = angle(s, current)
    end_rate = rate(s, current)
    if derivative is None:
        old_phase = angle(t, old)
        old_end = angle(s, old)
        old_rate = rate(s, old)
        dx0 = (np.cos(phase)-np.cos(old_phase))@WGT
        dh0 = (np.sin(phase)-np.sin(old_phase))@WGT
        dx1 = np.cos(end)-np.cos(old_end)
        dh1 = np.sin(end)-np.sin(old_end)
        dx2 = -end_rate*np.sin(end)+old_rate*np.sin(old_end)
        dh2 = end_rate*np.cos(end)-old_rate*np.cos(old_end)
    else:
        basis = t*t if derivative == 0 else t**3/.16
        end_basis = s*s if derivative == 0 else s**3/.16
        rate_basis = 2*s if derivative == 0 else 3*s*s/.16
        dx0 = (-np.sin(phase)*basis)@WGT
        dh0 = (np.cos(phase)*basis)@WGT
        dx1 = -np.sin(end)*end_basis
        dh1 = np.cos(end)*end_basis
        dx2 = -rate_basis*np.sin(end)-end_rate*np.cos(end)*end_basis
        dh2 = rate_basis*np.cos(end)-end_rate*np.sin(end)*end_basis
    return q.lift(sign*s*dx0,dx1,sign*dx2), q.lift(s*dh0,sign*dh1,dh2)

class PolarMotion:
    def __init__(self,s,u,k,p,old,length,cfg):
        construction, angle=registered(s,u,k,p,float(old['L0']),length)
        self.active=np.flatnonzero(construction.v>.18*length)
        y=take(construction,self.active)
        theta=take(angle,self.active)
        edge=.95*length
        depth=cfg['exterior_extension_depth']
        h=y-edge
        virtual=h/(1+(h/depth)**2)**.5
        h=J.raw(tuple(np.where(y.v<edge,v,o) for v,o in zip(virtual.q,h.q)))
        radius=.30+.05*length-h
        self.x=radius*theta.cos()
        self.z=radius*theta.sin()
        self.mask=step(y,.18*length,.93*length)
        self.cut=(.30+.05*length)/np.sqrt(2.)
        self.base=np.asarray(old['shape'])*float(old['scale'])
        self.size=len(s)

    def eval(self,coeff,indices=None,derivative=None):
        requested=np.arange(self.size) if indices is None else indices
        result=np.zeros((len(requested),6,3))
        _,dest,src=np.intersect1d(requested,self.active,assume_unique=True,return_indices=True)
        for start in range(0,len(src),4096):
            use=src[start:start+4096]
            where=dest[start:start+4096]
            mask=take(self.mask,use)
            zero=J(np.zeros(len(use)))
            dx,dy,dz=zero,zero,zero
            if derivative is None or derivative==0:
                dy=J(np.full(len(use),coeff[0] if derivative is None else 1.))
            if derivative is None or derivative in (1,2):
                dx,dhy=ear_increment(take(self.x,use),self.cut,self.base[:2],coeff[1:3],
                                     None if derivative is None else derivative-1)
                dy=dy+dhy
            if derivative is None or derivative in (3,4):
                dz,dhy=ear_increment(take(self.z,use),self.cut,self.base[2:],coeff[3:5],
                                     None if derivative is None else derivative-3)
                dy=dy+dhy
            result[where]=pack([mask*dx,mask*dy,mask*dz])
        return result
