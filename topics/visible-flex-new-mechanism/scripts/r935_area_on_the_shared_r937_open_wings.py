"""R937 fixed hard wings and the R935 physical-area projection in the one remaining core."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from r859_material_two_jets_with_variations import Jet
from r885_complete_named_scientific_operands import aid
from r930_registered_cartesian_surface_and_full_orbit import grids
from r932_released_two_hard_ports_and_whole_geometry import PORTS
from r937_two_open_hard_collars_and_exact_material_coordinates import (
    WIDTH,START,SPAN,IDENT as SHAPE,registered_fields,meridian,cuts as physical_cuts)
from r935_signed_physical_area_and_complete_closed_spatial_six import Area as ParentArea,bump as original_bump

LEFT=WIDTH
RIGHT=1.-WIDTH/39.
LENGTH=RIGHT-LEFT
PORT_PARAMETERS=(1/80,1/400,1/640)
ID='R935-area-on-the-common-R937-two-open-wing-shell-v1'
CORE_SCALE=np.array([1.,LENGTH,1.,LENGTH**2,LENGTH,1.])[:,None]
FULL_SCALE=np.array([1.,SPAN,1.,SPAN**2,SPAN,1.])[:,None]


def full_x(u):
    a=np.asarray(u,float)
    if not np.isfinite(a).all() or np.any((a<0)|(a>1)):raise ValueError('outside R937 core')
    return np.where(a==0.,LEFT,np.where(a==1.,RIGHT,LEFT+LENGTH*a))


def core_u(x):
    a=np.asarray(x,float)
    return np.where(a==LEFT,0.,np.where(a==RIGHT,1.,(a-LEFT)/LENGTH))


def core_nodes(order,independent=False,extra=()):
    x=grids(order,5,independent)[0]
    cuts=np.unique(np.r_[x,(np.asarray(physical_cuts())-START)/SPAN,np.asarray(extra),LEFT,RIGHT])
    cuts=cuts[(cuts>=LEFT)&(cuts<=RIGHT)]
    k=core_u(cuts)
    # The named physical endpoints and a numerically reconstructed breakpoint
    # can differ by one ulp. Keep exact hard labels and one interior copy.
    k=k[(k==0.)|(k==1.)|((k>4e-15)&(k<1.-4e-15))]
    k=np.sort(k);keep=np.r_[True,np.diff(k)>4.e-15];result=k[keep]
    if result[0]!=0. or result[-1]!=1.:raise ValueError('core endpoints lost')
    return result


def hard_jets(delta):
    # Supply two independent copies of the same radial increment; the mixed
    # derivative d²/dx² times d/dq is the ordinary third meridian derivative.
    t=Jet(coefficients={(0,0,0):START+SPAN*RIGHT,(1,0,0):SPAN*LENGTH,(0,0,1):SPAN*LENGTH})
    r=meridian(t)[0]
    R,Ru,Ruu,Ruuu=r.value,r.at(1,0),r.at(2,0),r.at(2,0,1)
    ans=[]
    for mu,mu1,mu2 in [(LENGTH*SPAN*.825,0.,0.),(-R*Ru,-Ru**2-R*Ruu,-3*Ru*Ruu-R*Ruuu)]:
        if mu<=delta:raise ArithmeticError('invalid true port density floor')
        h=np.sqrt(mu-delta);hx=mu1/(2*h)
        ans.append([h,hx,(mu2-2*hx**2)/(2*h)])
    return ans


class Input:
    def __init__(self,book,labels,q):
        self.book=book;self.labels=tuple(map(tuple,labels));self.q=np.asarray(q,float)
        if len(self.labels)!=len(q) or len(set(self.labels))!=len(q):raise ValueError('unmatched shape')
        self.spatial=self
    def tag(self):return [ID,list(map(list,self.labels)),aid(self.q)]
    def original(self,patch,t,p):
        t,p=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float));labels=PORTS
        return self.book.unit('R937_prescribed_ports_original_six_on_actual_spatial_labels',
            [list(PORT_PARAMETERS),patch,aid(t),aid(p)],lambda:registered_fields(patch,t,p,labels,
                np.zeros(3),np.zeros(3),prescribed_ports=PORT_PARAMETERS)[0])
    def mode(self,d,u,p):
        u,p=np.broadcast_arrays(np.asarray(u,float),np.asarray(p,float));x=full_x(u)
        from r930_registered_cartesian_surface_and_full_orbit import correction
        from r937_two_open_hard_collars_and_exact_material_coordinates import gate_six,product_six,local_column
        t=START+SPAN*x
        def read():
            ordinary=[i for i,v in enumerate(self.labels) if v[0]=='world']
            local=[i for i,v in enumerate(self.labels) if v[0]=='local' and d[i]]
            if any(z[0] not in ('world','local') for z in self.labels):raise ValueError('unknown R937 spatial mode')
            val=correction([self.labels[i] for i in ordinary],np.asarray(d,float)[ordinary],x,p)
            w=np.empty((*t.shape,3))
            for patch,mask in [('bridge',t<.80),('return',t>=.80)]:
                if np.any(mask):
                    tt,pp=t[mask],p[mask]
                    w[mask]=gate_six(patch,tt,pp)*np.array([1.,SPAN,SPAN**2])
                    for i in local:val[mask]+=d[i]*local_column(self.labels[i],tt,pp,patch)*FULL_SCALE
            return product_six(val,w)*CORE_SCALE
        return self.book.unit('R937_gated_original_Cartesian_core_direction',
            [ID,list(map(list,self.labels)),aid(np.asarray(d,float)),aid(u),aid(p)],read)
    def raw(self,u,p):
        u,p=np.broadcast_arrays(np.asarray(u,float),np.asarray(p,float));x=full_x(u)
        def read():
            t=START+SPAN*x;out=np.empty((*u.shape,6,3))
            for patch,mask in [('bridge',t<.80),('return',t>=.80)]:
                if np.any(mask):out[mask]=self.original(patch,t[mask],p[mask])
            out*=FULL_SCALE*CORE_SCALE
            if np.any(self.q):out+=self.mode(self.q,u,p)
            return out
        return self.book.unit('R937_true_positive_core_spatial_six_before_area_projection',
                              [self.tag(),aid(u),aid(p)],read)


def bump(book,u,p):
    u,p=np.broadcast_arrays(np.asarray(u,float),np.asarray(p,float))
    return book.unit('R937_disjoint_two_sector_core_area_column',[ID,aid(u),aid(p)],
                     lambda:original_bump(full_x(u),p)*CORE_SCALE)


def projected(world,u,p,amp):
    return world.raw(u,p)+amp*bump(world.book,u,p)


class Area(ParentArea):
    def __init__(self,world,zero,order,angles,offset):
        self.world=world;self.zero=zero;self.book=world.book
        def quad():
            a=core_nodes(order);z,w=leggauss(order+2)
            nodes=np.concatenate([(lo+hi)/2+(hi-lo)*z/2 for lo,hi in zip(a[:-1],a[1:],strict=True)])
            weights=np.concatenate([(hi-lo)*w/2 for lo,hi in zip(a[:-1],a[1:],strict=True)])
            return nodes,2*np.pi*(np.arange(angles)+offset)/angles,weights[:,None]/angles
        self.u,self.p,self.weight=self.book.unit('R937_true_core_positive_area_quadrature',
            [ID,int(order),int(angles),float(offset)],quad)
        self.key=[world.tag(),zero.tag(),int(order),int(angles),float(offset),aid(self.u),aid(self.p)]
        if np.any(zero.q):raise ValueError('changed zero world')
    def data(self):
        def read():
            x=self.u[:,None];p=self.p[None,:]
            Y0=self.zero.raw(x,p);dY=self.world.mode(self.world.q,x,p);Y=Y0+dY
            Z=bump(self.book,x,p)
            a,b=Y0[...,1,:],Y0[...,2,:];da,db=dY[...,1,:],dY[...,2,:]
            first=np.cross(da,b)+np.cross(a,db)+np.cross(da,db)
            dy=np.cross(Z[...,1,:],Y[...,2,:])+np.cross(Y[...,1,:],Z[...,2,:])
            return dict(c0=np.cross(a,b),dq=first,dlambda=dy)
        return self.book.unit('R937_actual_area_variation_and_both_physical_crosses',self.key,read)
