"""Two open hard collars in one R937 world. Coordinates t and angle are physical R932 labels."""
import numpy as np
from r859_material_two_jets_with_variations import lift,variable
from r912_displaced_circular_meridian_and_folded_sheet import A,C,R,T,TRIM,TOP,END,smooth,fparts
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import mixed_support,basis,DELAY
from r932_released_two_hard_ports_and_whole_geometry import PORTS,parameters,waist,bend,six_arrays

WIDTH=1/1024
START=.04
SPAN=.78
IDENT='R937-extended-straight-elliptic-oval-and-folded-planar-return-v1'


def cutoff(x):
    # Clipped septic, C3 including its two true breakpoint jets.
    z=x.where(x.value>=0.,0.).where(x.value<=1.,1.)
    return z**4*(35.+z*(-84.+z*(70.-20.*z)))


def meridian(t):
    v=(t-T)/TRIM
    w=1.-v
    c=((1.+v).log()/3.).exp()
    f=1.-w**3*(1.+v)
    fp=3.*w**2*(1.+v)-w**3
    z=1.-w*c
    zp=c-w/(3.*c**2)
    radius=.82-.02*f**3*z
    rp=-.02*(3.*f**2*fp*z+f**3*zp)
    dz=.01*fp
    length=(rp**2+dz**2).sqrt()
    rho=radius+R*dz/length
    height=1.06+.01*f-R*rp/length
    return rho, height, w


def transition(patch,t):
    if patch=='bridge':
        x=(t-START)/SPAN
        return cutoff((x-WIDTH)/WIDTH)
    if patch=='return':
        w=1.-(t-T)/TRIM
        return cutoff((w-WIDTH)/WIDTH)
    if patch=='plate':return lift(0.)
    raise ValueError('unknown R937 patch')


def seed(patch,t,phi,ports):
    eta,bp,bm=ports
    u=variable(t,(1,0,0));a=variable(phi,(0,1,0))
    sn,cs=a.sincos()
    if patch=='plate':
        return bend((.8-u)*cs,(.8-u)*sn,lift(TOP),bp,bm)
    if patch=='return':
        rho,height,_=meridian(u)
        z=TOP+transition(patch,u)*(height-TOP)
        return bend(rho*cs,rho*sn,z,bp,bm)
    if patch!='bridge':raise ValueError('unknown physical patch')
    v=u/T;arg=(v-DELAY)/(1.-DELAY)
    f,fp=fparts(arg.where(arg.value>0.,0.))
    speed=fp/(T*(1.-DELAY))
    intro=waist(phi,eta);mix=smooth((v-.15)/.65)
    theta=intro+mix*(a-intro);sn,cs=theta.sincos();h,ht=mixed_support(theta)
    support=A+.10*f+(1.-f)*(C*cs+eta*h)
    da=(1.-f)*(-C*sn+eta*ht)
    dz=speed*(.10-C*cs-eta*h)
    n=(1.+dz**2).sqrt()
    old=[(support+R/n)*cs-da*sn,(support+R/n)*sn+da*cs,.26+u-R*dz/n]
    sin0,cos0=intro.sincos();hh,dh=mixed_support(intro)
    s=A+R+C*cos0+eta*hh;ds=-C*sin0+eta*dh
    cyl=[s*cos0-ds*sin0,s*sin0+ds*cos0,.26+u]
    chi=transition(patch,u)
    return bend(*[left+chi*(right-left) for left,right in zip(cyl,old,strict=True)],bp,bm)


def gate_six(patch,t,p):
    t,p=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float))
    v=transition(patch,variable(t,(1,0,0)))
    return np.stack([np.broadcast_to(v.at(i,0,0),t.shape) for i in (0,1,2)],axis=-1)


def product_six(z,w):
    k,kt,ktt=[w[...,j,None] for j in range(3)]
    a,b,c,d,e,f=np.moveaxis(z,-2,0)
    return np.stack((k*a,k*b+kt*a,k*c,k*d+2*kt*b+ktt*a,k*e+kt*c,k*f),axis=-2)


def local_column(label,t,p,patch):
    _,region,scale,index,mode,axis=label
    if patch!=region:return np.zeros(t.shape+(6,3))
    if region not in ('return','bridge') or scale<1 or not 0<=index<=scale or axis not in (0,1,2):
        raise ValueError('unexpected local Cartesian component')
    u=variable(t,(1,0,0));angle=variable(p,(0,1,0))
    start,end=(START,T) if region=='bridge' else (T,END)
    z=scale*(u-start)/(end-start)-index
    inner=z.where(np.abs(z.value)<1.,0.)
    envelope=((1.-inner**2)**3).where(np.abs(z.value)<1.,0.)
    # Zero two-jet at the bridge/return join, including end-centered bubbles.
    v=(u-start)/(end-start)
    value=(.07*64.)*(v*(1.-v))**3*envelope
    sine,cosine=(abs(mode)*angle).sincos()
    value=value*(sine if mode<0 else cosine)
    coords=[lift(0.),lift(0.),lift(0.)];coords[axis]=value
    return six_arrays(coords,t.shape)


def column(label,t,p,patch):
    return local_column(label,t,p,patch) if label[0]=='local' else basis(label,t,p,patch)


def registered_fields(patch,t,p,labs,q,d,*,prescribed_ports=None):
    labs=tuple(map(tuple,labs));q=np.asarray(q,float);d=np.asarray(d,float)
    if labs[:3]!=PORTS or q.shape!=(len(labs),) or d.shape!=q.shape:
        raise ValueError('missing complete controlled world')
    if not np.isfinite(np.r_[q,d]).all():raise ValueError('nonfinite R937 state')
    if prescribed_ports is None:
        ports=parameters(q[:3],d[:3])
    else:
        if np.any(d[:3]) or len(prescribed_ports)!=3:raise ValueError('prescribed geometric port variations require their own controls')
        ports=tuple(lift(float(a)) for a in prescribed_ports)
    t,p=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float))
    physical=seed(patch,t,p,ports)
    y=six_arrays(physical,t.shape);z=six_arrays(physical,t.shape,True)
    if patch!='plate':
        gate=gate_six(patch,t,p)
        for i in np.flatnonzero((q[3:]!=0.)|(d[3:]!=0.))+3:
            b=product_six(column(labs[i],t,p,patch),gate)
            if q[i]:y+=q[i]*b
            if d[i]:z+=d[i]*b
    if not np.isfinite(y).all() or not np.isfinite(z).all():raise ArithmeticError('nonfinite registered world')
    return y,z


def hard_coordinates(x):
    """Return literal full-circle area densities and primitives for the two known open sets in x."""
    x=np.asarray(x,float);t=START+SPAN*x
    if np.all(x<=WIDTH):
        speed=SPAN*(A+R)
        return dict(density=np.full_like(x,speed),primitive=speed*x,orientation=1)
    w=39.*(1.-x)
    if np.all(w<=WIDTH):
        r,_,_=meridian(variable(t,(1,0,0)))
        return dict(density=-SPAN*r.value*r.at(1,0,0),
                    primitive=(.8**2-r.value**2)/2.,orientation=1)
    raise ValueError('hard coordinates require a single actual open collar')


def cuts():
    return (START,START+SPAN*WIDTH,START+2.*SPAN*WIDTH,T,
            END-3.*TRIM*WIDTH,END-2.*TRIM*WIDTH,END-TRIM*WIDTH,END)
