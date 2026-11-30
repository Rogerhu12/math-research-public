"""A positive finite angular primitive and the physical height root on the whole first bridge."""
from functools import lru_cache
from fractions import Fraction
import numpy as np
from r859_material_two_jets_with_variations import Jet,variable
from r910_complete_short_cone_and_two_spatial_shoulders import radius_at
from r920_true_polar_first_shoulder_and_all_material_jets import angular,lookup,right_radius,profile,clamp_unit
from r917_tilted_annulus_and_exact_three_connector_material import HEIGHT,EXTENSION,L1
from r938_two_curvature_buffers_and_the_fixed_three_shoulder_metric import Bridge,DEN,E

SIX=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
LAW=Bridge(1)
L=float(L1)
EDGE=float(E)
H=float(HEIGHT)
TAU=2*np.pi
NODES=192
KERNEL=46
FREQ=np.arange(1,2*KERNEL-1)
counts=KERNEL-np.abs(np.arange(1-KERNEL,KERNEL))
weights=np.convolve(counts,counts)
JACKSON=weights[2*KERNEL-2+FREQ]/float(weights[2*KERNEL-2])


def continuation(x,width):
    u=clamp_unit((x-EDGE)/width)
    middle=EDGE+width*(u-u**4*(2.5+u*(-3+u)))
    return x.where(x.value<=EDGE,middle.where(x.value<EDGE+width,EDGE+width/2))


def radii(x,width):
    al=continuation(x,width);ar=continuation(L-x,width)
    return radius_at(float(EXTENSION)+al),right_radius(-ar),al,ar


def raw(x0,angles,spec):
    """Derivatives in true physical radial arclength x and the unregistered material angle."""
    width,power,eps=spec
    x=variable(np.array(float(x0)),(1,0,0))
    a=variable(np.asarray(angles,float),(0,1,0))
    rl,rr,al,ar=radii(x,width)
    left=profile(rl,a,False);right=profile(rr,a,True)
    delta=EDGE+width/2
    t=(x-al+ar-delta)/(L-2*delta)
    t=t.where(x.value>EDGE,0.).where(x.value<L-EDGE,1.)
    w=eps*t+(1-eps)*t**power
    if x0<=EDGE:
        return left[0],left[1],left[2],Jet(0.)
    if x0>=L-EDGE:
        return right[0],right[1],right[2]-H,Jet(1.)
    theta=(1-w)*angular(rl,a,False)[0]+w*angular(rr,a,True)[0]
    pl=lookup(rl,theta,False)[0];pr=lookup(rr,theta,True)[0]
    rad=(1-w)*pl+w*pr;sn,cs=theta.sincos()
    return rad*cs,rad*sn,(1-w)*left[2]+w*(right[2]-H),w


def value(y,i,j,shape):
    return np.asarray(np.broadcast_to(y.at(i,j),shape),float)


@lru_cache(maxsize=1024)
def angular_clock(x,spec):
    a=TAU*np.arange(NODES)/NODES
    px,py,w,_=raw(x,a,spec)
    p=[np.column_stack([value(y,k,1,a.shape) for y in (px,py)]) for k in range(3)]
    z=[value(w,k,1,a.shape) for k in range(3)]
    dot=lambda v,t:np.einsum('ij,ij->i',v,t)
    pp=dot(p[0],p[0]);ww=z[0]**2
    target=np.array([(r.lo+r.hi)/(2*DEN) for r in LAW.jet(Fraction.from_float(float(x)))],float)
    def speed(b):return np.sqrt(pp+b*b*ww)
    capacity=target[0]-speed(0.).mean()
    if not capacity>0:raise ArithmeticError('finite positive-height root lacks capacity at '+str((x,capacity)))
    lo=0.;hi=1.
    while speed(hi).mean()<target[0]:
        hi*=2
        if hi>128:raise ArithmeticError('height bracket escaped its finite amplitude domain')
    for _ in range(55):
        mid=(hi+lo)/2
        if speed(mid).mean()<target[0]:lo=mid
        else:hi=mid
    b=(lo+hi)/2;v=speed(b);vb=b*ww/v
    den=vb.mean()
    if not (min(v)>0 and den>0):raise ArithmeticError('nonregular length derivative')
    vx=(dot(p[0],p[1])+b*b*z[0]*z[1])/v
    vxx=(dot(p[1],p[1])+dot(p[0],p[2])+b*b*(z[1]**2+z[0]*z[2])-vx**2)/v
    vxb=(2*b*z[0]*z[1]-vx*vb)/v
    vbb=(ww-vb**2)/v
    db=(target[1]-vx.mean())/den
    ddb=(target[2]-(vxx+2*vxb*db+vbb*db**2).mean())/den
    vv=np.array([v,vx+vb*db,vxx+2*vxb*db+vbb*db**2+vb*ddb])
    # Convolution by the normalized square of a Fejer kernel. Its degree
    # is below NODES/2. Positive samples and the periodic partition of unity
    # give a pointwise positive density even between sampled angles.
    four=np.fft.rfft(vv,axis=1)/NODES
    m=vv.mean(axis=1)
    c=four[:,FREQ]*JACKSON
    u=c[0]/m[0];ux=(c[1]-u*m[1])/m[0]
    uxx=(c[2]-u*m[2]-2*ux*m[1])/m[0]
    return (b,db,ddb),np.array([u,ux,uxx]),dict(capacity=float(capacity),
        height=float(b),height_s=float(db),height_ss=float(ddb),root_debit=float(m[0]-target[0]),
        positive_clock_lower=float(v.min()/m[0]),D=float(target[0]),implicit_slope=float(den))


def invert(phi,c):
    p=np.asarray(phi,float);turn=np.floor(p/TAU);y=p-turn*TAU
    def exp(a):return np.exp(1j*a[:,None]*FREQ)
    def primitive(a,e):return a+2*np.real(((e-1)/(1j*FREQ))@c[0])
    if not np.isfinite(y).all():raise ValueError('nonfinite angle in physical registration')
    lo=np.zeros_like(y);hi=np.full_like(y,TAU)
    for _ in range(52):
        a=(lo+hi)/2;below=primitive(a,exp(a))<y
        lo=np.where(below,a,lo);hi=np.where(below,hi,a)
    a=np.where(y==0.,0.,(lo+hi)/2)
    e=exp(a);integ=(e-1)/(1j*FREQ)
    p0=primitive(a,e);pa=1+2*np.real(e@c[0]);paa=2*np.real((e*(1j*FREQ))@c[0])
    px=2*np.real(integ@c[1]);pxx=2*np.real(integ@c[2]);pxa=2*np.real(e@c[1])
    if not np.all(pa>0) or not np.all(np.abs(p0-y)<2.e-13):raise ArithmeticError('positive circle registration inverse failed')
    ax=-px/pa;ap=1/pa;axx=-(pxx+2*pxa*ax+paa*ax**2)/pa
    axp=-(pxa+paa*ax)*ap/pa;app=-paa*ap**2/pa
    return a+TAU*turn,ax,ap,axx,axp,app


@lru_cache(maxsize=1024)
def registered_row(x,angle_bytes,spec):
    p=np.frombuffer(angle_bytes,'<f8')
    if x<=EDGE or x>=L-EDGE:
        # Exact hard position and both radial/azimuthal derivatives on the
        # entire open collar; no numerical inverse is applied there.
        X,Y,W,w=raw(x,p,spec)
        g=[X,Y,W+H*w]
        return np.array([[value(z,i,j,p.shape) for z in g] for i,j in SIX]).transpose(0,2,1)
    b,c,_=angular_clock(x,spec)
    a,ax,ap,axx,axp,app=invert(p,c)
    X,Y,W,w=raw(x,a,spec)
    height=Jet(coefficients={(0,0,0):b[0],(1,0,0):b[1],(2,0,0):b[2]/2})
    g=[X,Y,H*w+height*W]
    h=np.array([[value(z,i,j,p.shape) for z in g] for i,j in SIX]).transpose(0,2,1)
    y,ys,ya,yss,ysa,yaa=h
    ax,ap,axx,axp,app=[v[:,None] for v in (ax,ap,axx,axp,app)]
    out=np.stack([y,ys+ya*ax,ya*ap,yss+2*ysa*ax+yaa*ax**2+ya*axx,
                  ysa*ap+yaa*ax*ap+ya*axp,yaa*ap**2+ya*app])
    if not np.isfinite(out).all():raise ArithmeticError('nonfinite registered angular bridge jets')
    return out
