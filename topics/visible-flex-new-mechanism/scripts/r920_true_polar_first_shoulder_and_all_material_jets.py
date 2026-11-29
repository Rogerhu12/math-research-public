"""The R920 physical first shoulder, its polar inverses and all marked derivatives."""
import numpy as np
from r859_material_two_jets_with_variations import Jet, lift, positive_inverse, variable
from r910_complete_short_cone_and_two_spatial_shoulders import radius_at, SIX
from r917_tilted_annulus_and_exact_three_connector_material import COS, SIN, SCALE, HEIGHT, EXTENSION, L1, RM

EPS = 1.0 / 2048
DELTA = 1.5 * EPS
LENGTH = float(L1)
MODES = [(0, 0), (1, 0), (1, 1), (2, 0), (2, 1)]
CONTROLS = [('polar','radius',0,0,0,0), ('polar','height_mix',0,0,0,0)]
CONTROLS += [('polar','height',j,0,k,si) for j in (0,1) for k,si in MODES]
CONTROLS += [('polar',action,0,0,k,si) for action in ('radial_mark','angle_mark') for k,si in MODES]


def clamp_unit(x):
    x=lift(x)
    return x.where(x.value>0,0.).where(x.value<1,1.)


def smooth(x):
    z=clamp_unit(x)
    return z**3*(10+z*(-15+6*z))


def continuation(u):
    z=clamp_unit((u-EPS)/EPS)
    # Integrate the clamped quintic over its unique transition.
    middle=EPS*(1+z-z**4*(2.5+z*(-3+z)))
    return u.where(u.value<=EPS,middle.where(u.value<2*EPS,DELTA))


def right_radius(u):
    start=float(RM)
    x=np.asarray(u.value)/float(SCALE)
    r=start+x/(1+start*start)
    rhs=start+start**3/3+x
    for _ in range(4):r-=(r+r**3/3-rhs)/(1+r*r)
    if np.any(np.abs(r+r**3/3-rhs)>8.e-16):
        raise ArithmeticError('tilted continuation radius inverse residual')
    h=(u-u.value)/float(SCALE)
    k=1/(1+r*r)
    return lift(r)+k*h-r*k**3*h*h


def trig(x):
    if isinstance(x,Jet):return x.sincos()
    return np.sin(x),np.cos(x)


def profile(r,a,tilted):
    sa,ca=trig(a);s2,c2=trig(2*a);s3,c3=trig(3*a)
    cube=r**3
    x=r*ca-cube*c3/3
    y=r*sa+cube*s3/3
    z=r*r*c2
    dx=-r*sa+cube*s3
    dy=r*ca+cube*c3
    if tilted:
        c,d,h,lam=map(float,(COS,SIN,HEIGHT,SCALE))
        x,z,dx=lam*(c*x+d*z),h+lam*(-d*x+c*z),lam*(c*dx-2*d*r*r*s2)
        y,dy=lam*y,lam*dy
    return x,y,z,dx,dy


def atan(x):
    if not isinstance(x,Jet):return np.arctan(x)
    value=x.value
    c=1j/(1+1j*value)
    return x.series(np.arctan(value),*[((-1)**(n-1)/n)*np.imag(c**n) for n in range(1,6)])


def angular(r,a,tilted):
    x,y,_,dx,dy=profile(r,a,tilted)
    s,c=trig(a)
    radial=x*c+y*s
    if np.any(np.asarray(radial.value if isinstance(radial,Jet) else radial)<=0):
        raise ArithmeticError('polar lift left its common real branch')
    angle=a+atan((y*c-x*s)/radial)
    speed=(x*dy-y*dx)/(x*x+y*y)
    return angle,speed


def lookup(r,theta,tilted):
    # Throughout both analytic continuations |arg(P)-a|<pi/2.
    lower=theta.value-np.pi/2
    upper=theta.value+np.pi/2
    label,debit=positive_inverse(theta,lower,upper,lambda a:angular(r,a,tilted)[0],
                 lambda a:angular(r,a,tilted)[1],
                 scalar_primitive=lambda a:angular(r.value,a,tilted)[0])
    x,y,z,_,_=profile(r,label,tilted)
    return (x*x+y*y).sqrt(),z,debit


def mark_controls(phi,terms):
    total=Jet(0.)
    for (k,odd),term in zip(MODES,terms,strict=True):
        if k:
            sn,cs=trig(k*phi)
            term=term*(sn if odd else cs)
        total+=term
    return total


def first_shoulder(s,phi,values,direction):
    if len(values)!=len(CONTROLS) or len(direction)!=len(CONTROLS):
        raise ValueError('different first-shoulder spatial coordinates')
    if not 0.<=values[0]<=1. or not 0.<=values[1]<=1.:
        raise ValueError('polar map mixing range exceeded')
    if not np.isfinite(values).all() or not np.isfinite(direction).all():
        raise ValueError('nonfinite polar controls')
    controls=[Jet(coefficients={(0,0,0):a,(0,0,1):b}) for a,b in zip(values,direction,strict=True)]
    if np.any(abs(np.asarray(values[12:]))>.5):raise ValueError('material map controls outside the positive chart')
    x=s-float(EXTENSION)
    h=LENGTH-4*EPS
    u=clamp_unit((x-2*EPS)/h)
    x=x+h*u**3*(1-u)**3*mark_controls(phi,controls[12:17])
    w=clamp_unit((x-2*EPS)/h)
    phi=phi+w**3*(1-w)**3*mark_controls(phi,controls[17:22])
    al=continuation(x);ar=continuation(LENGTH-x)
    rleft=radius_at(float(EXTENSION)+al);rright=right_radius(-ar)
    v=(x-al+ar-DELTA)/(LENGTH-2*DELTA)
    raw=v.value
    if np.any((raw< -1e-13)|(raw>1+1e-13)):raise ValueError('outside first spatial annulus')
    # Algebraically v is identically 0 and 1 on the two open continuation collars.
    v=v.where(x.value>EPS,0.).where(x.value<LENGTH-EPS,1.)
    mu,nu=controls[:2]
    sigma0=v/200+(199./200)*smooth(2*v-1)
    sigma=(1-mu)*sigma0+mu*v
    eta=(1-nu)*smooth(2*v)+nu*v
    theta_l,_=angular(rleft,phi,False);theta_r,_=angular(rright,phi,True)
    theta=(1-sigma)*theta_l+sigma*theta_r
    pl,zl,dl=lookup(rleft,theta,False);pr,zr,dr=lookup(rright,theta,True)
    rho=(1-sigma)*pl+sigma*pr
    z=(1-eta)*zl+eta*zr
    taper=v**3*(1-v)**3
    height=Jet(0.)
    for tag,control in zip(CONTROLS[2:12],controls[2:12],strict=True):
        _,_,j,_,k,si=tag
        if k:
            sn,cs=trig(k*theta);mode=sn if si else cs
        else:mode=1.
        height+=control*mode*((2*v-1) if j else 1.)
    z+=taper*height
    sn,cs=trig(theta)
    fields=(rho*cs,rho*sn,z)
    # Use the genuine original Cartesian collars there. The polar inverse residual
    # remains separately measured above; hard jets agree independently of it.
    for keep,r,tilted in ((x.value<=EPS,rleft,False),(x.value>=LENGTH-EPS,rright,True)):
        if np.any(keep):
            true=profile(r,phi,tilted)[:3]
            fields=tuple(a.where(keep,b) for a,b in zip(true,fields,strict=True))
    def six(k):
        return np.stack([np.stack(np.broadcast_arrays(*[z.at(i,j,k)+np.zeros_like(theta.value) for z in fields]),axis=-1)
                         for i,j in SIX])
    return six(0),six(1),dict(left_inverse=dl,right_inverse=dr,angular_labels='fixed physical polar angle',
                  controls=list(map(float,values)),analytic_default=bool(np.all(np.asarray(values)==0)))


def radial_breaks():
    length=LENGTH-2*DELTA
    return sorted(set(float(EXTENSION)+z for z in
        (0,EPS,2*EPS,DELTA+length/4,DELTA+length/2,DELTA+3*length/4,LENGTH-2*EPS,LENGTH-EPS,LENGTH)))
