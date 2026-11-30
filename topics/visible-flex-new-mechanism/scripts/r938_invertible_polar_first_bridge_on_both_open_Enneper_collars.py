"""Registered polar first bridge, with positive radial density and a monotone lifted angle."""
from functools import lru_cache

import numpy as np

from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import Jet,variable
from r910_complete_short_cone_and_two_spatial_shoulders import radius_at
from r920_true_polar_first_shoulder_and_all_material_jets import angular,lookup,right_radius,profile,clamp_unit
from r938_compact_registered_tangent_and_normal_two_jet_repairs import Candidate as Parent
from r938_postregistered_cartesian_fields_on_both_complete_bridges import SIX
from r938_two_buffered_spaces_without_the_retired_R924_reference import EXTENSION,L1,E

VERSION='R938-global-polar-first-bridge-on-both-true-hard-collars-v1'
WIDTH=1/8
EPS=float(E)
LENGTH=float(L1)
DELTA=EPS+WIDTH/2
NCTRL=31


def continuation(x):
    y=clamp_unit((x-EPS)/WIDTH)
    mid=EPS+WIDTH*(y-y**4*(2.5+y*(-3+y)))
    return x.where(x.value<=EPS,mid.where(x.value<EPS+WIDTH,DELTA))


def waves(phi):
    s,c=phi.sincos();ss,cc=(2*phi).sincos()
    return (1.,c,s,cc,ss)


def combination(coeff,values):
    return sum((a*b for a,b in zip(coeff,values,strict=True)),Jet(0.))


def integral(v,a,b,c):
    return v*(.25+a*a+v*(a*b+v*((b*b+2*a*c)/3+v*(b*c/2+v*c*c/5))))


def field(ss,phi,q,jacobian):
    z0=(0,0,0);dz=(0,0,1)
    I=np.eye(NCTRL) if jacobian else None
    coef=[Jet(coefficients={z0:a,dz:I[i]}) if jacobian else Jet(a) for i,a in enumerate(q)]
    x=ss-float(EXTENSION)
    left=continuation(x);right=continuation(LENGTH-x)
    v=(x-left+right-DELTA)/(LENGTH-2*DELTA)
    v=v.where(x.value>EPS,0.).where(x.value<LENGTH-EPS,1.)
    T=64*v**3*(1-v)**3
    r0=radius_at(float(EXTENSION)+left);r1=right_radius(-right)
    blend=[coef[10+k]+(2*v-1)*coef[15+k] for k in range(5)]
    norm=1+sum(j*(b*b+1.e-12).sqrt() for j,b in zip((1,1,2,2),blend[1:],strict=True))
    phi1=phi+T*(blend[0]+combination(blend[1:],waves(phi)[1:])/norm)
    al,_=angular(r0,phi1,False);ar,_=angular(r1,phi1,True)
    theta=(1-v)*al+v*ar
    p0,h0,err0=lookup(r0,theta,False);p1,h1,err1=lookup(r1,theta,True)
    base=waves(theta);c0=combination(coef[:5],base);c1=combination(coef[5:10],base)
    a,b,c=1-c0+c1,2*c0-6*c1,6*c1
    sigma=integral(v,a,b,c)/integral(1.,a,b,c)
    p=(1-sigma)*p0+sigma*p1;sin,cos=theta.sincos()
    zloft=(1-v)*h0+v*h1
    modes=waves(phi1)
    height=coef[30]*zloft+T*(combination(coef[20:25],modes)+(2*v-1)*combination(coef[25:30],modes))
    vxyz=(p*cos,p*sin,height)
    for mask,r,tilt in ((x.value<=EPS,r0,False),(x.value>=LENGTH-EPS,r1,True)):
        if np.any(mask):
            h=profile(r,phi,tilt)
            vxyz=tuple(a.where(mask,b) for a,b in zip((h[0],h[1],coef[30]*h[2]),vxyz,strict=True))
    dims=np.broadcast_shapes(ss.value.shape,phi.value.shape)
    def pack(qindex):
        shape=dims[:-1]+((NCTRL if qindex else 1),)
        return np.stack([np.stack([np.broadcast_to(j.at(i,k,qindex),shape) for j in vxyz],axis=-2)
                         for i,k in SIX],axis=0)
    return pack(0)[...,0],pack(1) if jacobian else None,[err0,err1]


def key(x):
    return np.ascontiguousarray(x,dtype='<f8').tobytes()


class Candidate(Parent):
    def set_polar(self,q):
        self.polar=np.asarray(q,dtype=float).reshape(NCTRL).copy()
        if not np.isfinite(self.polar).all():raise ValueError('nonfinite polar control')
        self.port_id=[VERSION,self.historical_id,aid(self.polar)]

    def set_shape(self,c,patches,q):
        super().set_correction(c)
        super().set_patches(patches)
        self.historical_id=self.port_id
        self.set_polar(q)

    @lru_cache(maxsize=96)
    def polar_rows(self,tb,pb,qb,columns):
        t=np.frombuffer(tb,'<f8');p=np.frombuffer(pb,'<f8');q=np.frombuffer(qb,'<f8')
        s=self.clock.at(variable(t[:,None],(1,0,0)))
        sel=np.flatnonzero((s.value[:,0]>=float(EXTENSION))&(s.value[:,0]<=float(EXTENSION+L1)))
        if not len(sel):return sel,None,None,None
        # Preserve the same material clock coefficients and append only a parameter axis.
        ss=Jet(coefficients={k:np.broadcast_to(v,s.value.shape)[sel,:,None] for k,v in s.c.items()})
        return (sel,*field(ss,variable(p[None,:,None],(0,1,0)),q,columns))

    def meridians(self,t,p,a,values,parameter=None,certification=None):
        old=super().meridians(t,p,a,values,parameter,certification)
        ix,source,_,err=self.polar_rows(key(t),key(p),key(self.polar),False)
        if not len(ix):return old
        Y=old['six'].copy();part=source.copy()
        part[...,2]+=(1-self.polar[30])*Y[:,ix][...,2];Y[:,ix]=part
        J=old['column'].copy() if 'column' in old else None
        if J is not None:
            J[:,ix,:,:2]=0.;J[:,ix,:,2]*=(1-self.polar[30])
        if not np.isfinite(Y).all():raise ArithmeticError('nonfinite polar world')
        return dict(old,**({'column':J} if J is not None else {}),six=Y,polar_inverses=err)

    def polar_jac(self,t,p,a,values):
        ix,source,J,_=self.polar_rows(key(t),key(p),key(self.polar),True)
        out=np.zeros((6,len(t),len(p),3,NCTRL))
        if len(ix):
            old=super().meridians(np.asarray(t)[ix],p,a,values)['six']
            J=J.copy();J[...,2,30]-=old[...,2];out[:,ix]=J
        return out

    def exact_known_pairs(self,q,insertion):
        return dict(family=VERSION,full_insertion=float(insertion)==1.,
                    first_horizontal_graph=True,continuous_qualification=False)
