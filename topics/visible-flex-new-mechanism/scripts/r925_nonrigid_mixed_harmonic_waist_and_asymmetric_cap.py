"""The full R925 mixed-harmonic waist, free spatial connector and asymmetric isometric cap."""
from fractions import Fraction as Q

import numpy as np
from r859_material_two_jets_with_variations import Jet,lift,variable
from r912_displaced_circular_meridian_and_folded_sheet import (
    A,C,DRIFT,END,FRONT,H,R,RIM,T,TOP,clamp,connector,fold,fparts,smooth)
from r912_two_whole_caps_and_one_free_connector_at_fixed_material import cheb,six

ETA=1.e-4
DELAY=.05
D0=A+R
BEND=2.**-23
IDENT='R925-irregular-oval-two-three-and-asymmetric-signed-disk-v1'


def phi_of_theta(x):
    # Integral from 0 of -1.5cos(2x)-2(cos(3x)+sin(3x)).
    return x+ETA/D0*(-.75*np.sin(2*x)-2./3*(np.sin(3*x)+1-np.cos(3*x)))


def waist_angle(phi):
    raw=np.asarray(phi,float)
    low=raw-.001;high=raw+.001
    if np.any(phi_of_theta(low)>raw) or np.any(phi_of_theta(high)<raw):
        raise ArithmeticError('true oval arclength inverse not bracketed')
    for _ in range(50):
        x=(low+high)*.5
        mask=phi_of_theta(x)<raw
        low=np.where(mask,x,low);high=np.where(mask,high,x)
    x=(low+high)*.5
    p=-1.5*np.cos(2*x)-2*(np.cos(3*x)+np.sin(3*x))
    dp=3*np.sin(2*x)+6*(np.sin(3*x)-np.cos(3*x))
    ratio=1+ETA/D0*p
    if np.any(ratio<=.999) or np.any(np.abs(phi_of_theta(x)-raw)>1.e-13):
        raise ArithmeticError('finite R925 arclength registration failed')
    return Jet(coefficients={(0,0,0):x,(0,1,0):1/ratio,
                             (0,2,0):-.5*(ETA/D0)*dp/ratio**3})


def mixed_support(th):
    s2,c2=(2*th).sincos();s3,c3=(3*th).sincos()
    return .5*c2+.25*(c3+s3),-s2+.75*(c3-s3)


def cap_bend(x,y,z):
    # The archived R912 integral uses one finite high-order polynomial for position
    # and its derivatives. On x<0 substitute the genuinely smaller amplitude.
    xp,hp=fold(x,BEND);xm,hm=fold(x,.75*BEND)
    dx=xp.where(x.value>=0,xm);dz=(-hp).where(x.value>=0,hm)
    w=smooth((z-.45)/.40)
    return [x+w*dx,y,z+w*dz]


def natural(name,t,p,patch):
    if name!=IDENT:raise ValueError('unknown whole R925 spatial identity')
    tt,pp=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float));shape=tt.shape
    s=variable(tt,(1,0,0));angle=variable(pp,(0,1,0))
    if patch=='plate':
        if np.any((tt<0)|(tt>.10000000000001)):raise ValueError('outside returning flat-metric wing')
        sn,cs=angle.sincos();rad=RIM-s
        return cap_bend(rad*cs,rad*sn,lift(TOP)),shape
    if patch=='return':
        if np.any((tt<T)|(tt>END)):raise ValueError('outside full returning turn')
        return cap_bend(*connector(s,angle,0.)),shape
    if patch!='bridge' or np.any((tt<0)|(tt>T)):raise ValueError('outside R925 free side')
    u=s/T;delayed=(u-DELAY)/(1-DELAY)
    f,fp=fparts(delayed.where(delayed.value>0,0.))
    speed=fp/(T*(1-DELAY))
    intro=waist_angle(pp)
    blend=smooth((u-.15)/.65);th=intro+blend*(angle-intro)
    sn,cs=th.sincos();profile,dprofile=mixed_support(th)
    support=A+.10*f+(1-f)*(C*cs+ETA*profile)
    support_theta=(1-f)*(-C*sn+ETA*dprofile)
    hz=speed*(.10-C*cs-ETA*profile)
    ll=(1+hz**2).sqrt()
    x=(support+R/ll)*cs-support_theta*sn
    y=(support+R/ll)*sn+support_theta*cs
    z=H+FRONT+s-R*hz/ll
    return cap_bend(x,y,z),shape


def labels(nr,na):
    return [('world',i,j,k) for i in range(nr+1) for j in range(-na,na+1) for k in range(3)]


def basis(label,t,phi,patch):
    tt,pp=np.broadcast_arrays(np.asarray(t,float),np.asarray(phi,float))
    kind,i,j,k=label
    if kind!='world' or k not in range(3) or i<0:raise ValueError('invalid physical shape direction')
    zero=np.zeros((*tt.shape,6,3))
    if patch=='plate':return zero
    if patch not in ('bridge','return'):raise ValueError('unrecognized actual chart')
    x=variable(tt,(1,0,0))
    v=clamp((x-T*DELAY)/(END-T*DELAY))
    sn,cs=(abs(j)*variable(pp,(0,1,0))).sincos()
    mode=.07*64*(v*(1-v))**3*cheb(i,2*v-1)*(sn if j<0 else cs)
    for row,(a,b) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
        zero[...,row,k]=mode.at(a,b)
    return zero


def radial_cells(name,order,independent):
    if name!=IDENT or order<1:raise ValueError('invalid R925 cell source')
    cuts={0.,DELAY,.15,.80,1.}
    cuts.update(DELAY+(1-DELAY)*r[1] for r in DRIFT)
    blocks=(('bridge',T*np.asarray(sorted(cuts))),('return',np.asarray([T,END])),
            ('plate',np.asarray([0.,.1])))
    f=.5*(1-np.cos(np.linspace(0.,np.pi,order+1)))
    if independent:f[1:-1]+=.13*np.sin(np.pi*f[1:-1])/order
    ans=[]
    for patch,r in blocks:
        for l,h in zip(r[:-1],r[1:],strict=True):
            nodes=np.r_[l,l+(h-l)*f[1:-1],h]
            ans.extend((patch,float(a),float(b)) for a,b in zip(nodes[:-1],nodes[1:],strict=True))
    return ans


def geometry_receipt():
    eta=Q(1,10000);d=Q(1,20);r=Q(105,1000);b=Q(1,2**23)
    kmax=Q(128,31)*(Q(65,100)+eta)/(Q(4,5)**2*(1-d)**2)
    diameter=2*(Q(139348,100000)+eta+r+Q(1,10**6))
    witness=Q(101,100)-r-Q(1,10**6)-eta/4
    if 1/kmax-r<r or diameter>=Q(2998,1000) or witness<=Q(904,1000):
        raise ArithmeticError('invalid complete canonical R925 base estimates')
    return dict(bend=str(b),negative_x_bend=str(3*b/4),full_base_curvature_upper=str(kmax),
                signed_original_parallel_radius=str(r),marked_original_reach_lower='.095',
                diameter_upper=str(diameter),waist_against_whole_antipode_lower=str(witness),
                nontrivial_ambient_waist_times=False,nontrivial_ambient_full_cap_times=False,
                continuous_full_metric_solved=False,
                exact_scope='canonical full undeformed unmarked zero-control R925 phase shape plus fixed marks',
                candidate_budget=dict(displacement='.0005',length_ratio='1.002',curvature='11.1',reach='.09005'))
