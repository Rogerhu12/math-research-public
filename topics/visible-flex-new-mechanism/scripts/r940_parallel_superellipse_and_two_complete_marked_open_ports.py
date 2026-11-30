"""R940 physical shell and independent frozen rotational target, in the same two marked coordinates."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from r859_material_two_jets_with_variations import lift,variable,positive_inverse
from r932_released_two_hard_ports_and_whole_geometry import six_arrays
from r935_shallow_stationary_relief_for_reach_one_tenth import cartesian,disk_mesh

R=.36
TOP=47/40
CUTOFF=-.32
T0=-.20/.615
T0=T0/(T0+(1-T0**6)**(1/6))
MATERIAL='R940-centered-superellipse-6-height-1.05-two-marked-open-ports-v1'
NODES,WGT=leggauss(16)


def smooth(a):
    a=a.where(a.value>=0,0.).where(a.value<=1,1.)
    return a**3*(10+a*(-15+6*a))


def root6(a):
    return (a.log()/6).exp()


def parameter(t):
    d=root6((1-t)**6+t**6)
    return (1-t)/d,t/d


def arc_angle(p):
    # The cos(theta) translation disappears from h+h''.
    def phase(q):
        s2,_=(2*q).sincos();s3,c3=(3*q).sincos()
        return q+(-.75*s2-2*(s3+1-c3)/3)/(80*1.35)
    def velocity(q):
        _,c2=(2*q).sincos();s3,c3=(3*q).sincos()
        return 1+(-1.5*c2-2*(s3+c3))/(80*1.35)
    def val(q):
        return q+(-.75*np.sin(2*q)-2*(np.sin(3*q)+1-np.cos(3*q))/3)/(80*1.35)
    return positive_inverse(p,p.value-.08,p.value+.08,phase,velocity,scalar_primitive=val)[0]


def qangular(p):
    s,c=p.sincos();s2,c2=(2*p).sincos();s3,c3=(3*p).sincos()
    return .55*c+(c2/2+(c3+s3)/4)/80,-.55*s+(-s2+3*(c3-s3)/4)/80


def patch(t,p,aux):
    P,u=parameter(t)
    if aux:
        k=.615/1.05
        v=u*(k+(1-k)*smooth(2*u-.5))
        # Evaluate in a regular chart close to the horizontal terminal tangent.
        use=u.value<.75
        P=root6((1-v**6).where(use,1.)).where(use,P)
        u=v
        h=.35+.64*P;hp=lift(0.);a=lift(.64);dz=1.05
        theta=p
    else:
        theta0=arc_angle(p);theta=theta0+smooth(2*u-.5)*(p-theta0)
        q,qp=qangular(theta)
        num=1-P
        A=(33*(P+num**32)-31*num**33-2)/31
        Ap=33*(1-num**32-32*P*num**31)/31
        h=.35+.64*P+q*A;hp=qp*A;a=.64+q*Ap;dz=.615
    s,c=theta.sincos()
    nx=dz*P**5;nz=a*u**5;length=(nx**2+nz**2).sqrt()
    return [(h+R*nx/length)*c-hp*s,(h+R*nx/length)*s+hp*c,.20+dz*u+R*nz/length]


def waist(t,p,aux):
    _,u=parameter(t);z=.20+.615*u
    v=(z-.12)/.05
    profile=(1-v*v).where(abs(v.value)<1.,0.)**4
    scale=1.-1.e-6*profile
    theta=p if aux else arc_angle(p);s,c=theta.sincos()
    if aux:return [1.35*scale*c,1.35*scale*s,z]
    q,qp=qangular(theta);x=(1.35+q)*c-qp*s;y=(1.35+q)*s+qp*c
    return [.55+scale*(x-.55),scale*y,z]


def fold_primitive(x):
    pos=x.value>=0
    a=x.where(pos,-x)
    length=(a-.31).where(a.value>.31,0.)
    tail=(length-.22).where(length.value>.22,0.)
    length=length.where(length.value<.22,.22)
    b=lift(.001).where(pos,-.00075)
    # Quadrature is applied to the primitive and differentiated on the same Jet.
    # The fixed 16-point rule is exact through polynomial degree 31.
    cx=lift(0.);gz=lift(0.)
    for v,w in zip(NODES,WGT,strict=True):
        part=(v+1)*length/(2*.22)
        alpha=-b*part**3*(10+part*(-15+6*part))
        sn,_=alpha.sincos();sh,_=(alpha/2).sincos()
        cx+=w*(-2*sh**2);gz+=w*sn
    st,_=(-b).sincos();ht,_=(-b/2).sincos()
    cx=length*cx/2-tail*2*ht**2;gz=length*gz/2+tail*st
    return cx.where(pos,-cx),gz.where(pos,-gz)


def highfold(X):
    x,y,z=X;cx,gz=fold_primitive(x)
    gate=smooth((z-.25)/.60)
    return [x+gate*cx,y,z+gate*gz]


def field(t,p,aux=False):
    t,p=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float));shape=t.shape
    tr=t.ravel();pr=p.ravel();out=np.empty((len(tr),6,3))
    for shoulder in (False,True):
        idx=np.flatnonzero((tr>=0)==shoulder)
        for start in range(0,len(idx),256):
            ix=idx[start:start+256]
            s=variable(tr[ix],(1,0,0));a=variable(pr[ix],(0,1,0))
            X=patch(s,a,aux) if shoulder else waist(s,a,aux)
            if shoulder and not aux:X=highfold(X)
            out[ix]=six_arrays(X,(len(ix),))
    return out.reshape(*shape,6,3)


def target(t):
    Y=field(t,np.zeros_like(t),True)
    V=Y[...,1:3,:]
    return V@np.swapaxes(V,-1,-2)


def plate(r,p):
    r,p=np.broadcast_arrays(r,p);s=variable(r,(1,0,0));a=variable(p,(0,1,0))
    sn,cs=a.sincos();return six_arrays(highfold([s*cs,s*sn,lift(TOP)]),r.shape)
