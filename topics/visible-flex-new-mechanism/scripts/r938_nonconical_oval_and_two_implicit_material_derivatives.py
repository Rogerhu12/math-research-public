"""A complete nonconical ruled field on the one-tenth-diameter material, with one physical angle on both wings."""
import numpy as np
from r859_material_two_jets_with_variations import Jet,variable
from r938_full_closed_spherical_directrix_and_two_actual_wings import SL,SR,RL,RR,U
from r938_half_radius_disk_and_the_translated_wider_parallel_wall import SIX


def sc(x):
    return x.sincos() if isinstance(x,Jet) else (np.sin(x),np.cos(x))

def root(x):
    return x.sqrt() if isinstance(x,Jet) else np.sqrt(x)

def radial(s):
    # Continue the actual band identity a short distance on both sides, then stop
    # the reference smoothly. The freely deformable physical wings use other fields too.
    side=np.where(s<SL,-1.,1.);edge=np.where(s<SL,SL,SR)
    dist=np.maximum(0.,side*(s-edge));W=.25
    x=np.clip(dist/W,0.,1.);v=W*(x-x**4*(2.5+x*(-3+x)))
    dv=1-x**3*(10+x*(-15+6*x));ddv=-30*x*x*(1-x)**2/W
    inside=(s>=SL)&(s<=SR)
    ext=np.where(inside,s,edge+side*v)
    ds=np.where(inside,1.,dv);ss=np.where(inside,0.,side*ddv)
    return RL-(ext-SL),-ds,-ss

def functions(theta,coef):
    co,si=np.asarray(coef).reshape(2,-1);S,C=sc(theta)
    X=C;Y=S;a=1.+0*theta;ap=0*theta;app=0*theta;lam=theta
    for k,(x,y) in enumerate(zip(co,si,strict=True),2):
        z,c=sc(k*theta);zl,cl=sc((k-1)*theta);zr,cr=sc((k+1)*theta)
        amp=x*c+y*z
        a=a+amp;ap=ap+k*(-x*z+y*c);app=app-k*k*amp
        lam=lam+(x*z+y*(1-c))/k
        X=X+(x*(cr/(k+1)-cl/(k-1))+y*(zr/(k+1)-zl/(k-1)))/2
        Y=Y+(x*(zr/(k+1)+zl/(k-1))-y*(cr/(k+1)+cl/(k-1)))/2
    w=-U;h=w*a;zs=1.-h*h;z=root(zs)
    k=w*ap/zs;dk=w*app/zs+2*w**3*a*ap**2/zs**2
    return lam,a,k,dk,h,z,X,Y,S,C

def safe(coef):
    pairs=np.asarray(coef).real.reshape(2,-1);k=np.arange(2,2+pairs.shape[1]);b=np.hypot(*pairs)
    e=float(b.sum());e1=float(b@k);e2=float(b@(k*k))
    r0=(RL+RR)/2;rlo=RR-.125;rhi=RL+.125;w=-U;z2=1.-(w*(1+e))**2
    if e>=1 or z2<=0:raise ValueError('oval lost positive tangent or transverse frame')
    K=w*e1/z2;Kt=w*e2/z2+2*w**3*(1+e)*e1**2/z2**2
    x=r0/rlo;y=r0/rhi;s2=K*K/(1+K*K);q=1-x*x*s2
    if q<=0:raise ValueError('a nonradial line misses the inner continuation circle')
    arg=max(abs(1-x*x),abs(1-y*y))/(np.sqrt(q)*(np.sqrt(q)+y/np.sqrt(1+K*K)))
    dp=1-e-Kt*arg/w
    if dp<=.025:raise ValueError('the angular inverse does not have a positive global lower bound')
    return dict(radial_discriminant_ratio=float(q),angular_derivative_lower=float(dp),
                absolute_ruling_turn=float(K),extended_radii=[float(rlo),float(rhi)])

def inverse_value(phi,r,coef):
    w=-U;r0=(RL+RR)/2
    def phase(t):
        lam,_,k,*_=functions(t,coef)
        ang=np.arctan(k)
        return lam+(ang-np.arcsin((r0/r)*np.sin(ang)))/w
    lo=phi-2*np.pi;hi=phi+2*np.pi
    if np.any(phase(lo)>phi) or np.any(phase(hi)<phi):raise ValueError('angular lift lost its real bracket')
    for _ in range(52):
        t=(lo+hi)/2;less=phase(t)<phi;lo=np.where(less,t,lo);hi=np.where(less,hi,t)
    return (lo+hi)/2

def native(s,p,coef):
    s,p=np.broadcast_arrays(s,p);rv,rs,rss=radial(s)
    r=Jet(coefficients={(0,0,0):rv,(1,0,0):rs,(2,0,0):rss/2})
    phi=variable(p,(0,1,0));w=-U;r0=(RL+RR)/2;d0=w*r0
    th0=inverse_value(p,rv,np.asarray(coef).real);th=Jet(th0)
    for _ in range(3):
        lam,a,k,dk,*_=functions(th,coef);sn,cs=sc(w*(phi-lam))
        F=r*(sn-k*cs)+r0*k
        ft=-w*r*a*(cs+k*sn)+dk*(r0-r*cs)
        th=th-F/ft
    lam,a,k,dk,h,z,X,Y,sn,cs=functions(th,coef)
    v=(r0*r0-r*r)/(r0+root(r*r+(r*r-r0*r0)*k*k))
    xyz=(d0*X+v*(-h*cs+k*sn),d0*Y+v*(-h*sn-k*cs),v*z)
    return np.stack([np.stack([np.broadcast_to(x.at(i,j),p.shape) for x in xyz],axis=-1)
                     for i,j in SIX],axis=-2)

def normalized(x):
    return x/np.sqrt(x@x)

def registered(s,p,coef,c):
    safe(coef);T=np.array(c['T']);n=np.array(c['source_normal']);W=np.array(c['source'])
    offset=c.get('oval_roll',0.);q0=c['p0']
    at=native(np.array(c['s0']),np.array(offset),coef)
    a=normalized(at[1]);b=normalized(at[2]-(at[2]@a)*a)
    raw=np.stack((a,b,np.cross(a,b)));desired=np.stack((T,np.cross(n,T),n))
    M=raw.T@desired
    if c.get('parity',1)==-1:M=M@(np.eye(3)-2*np.outer(n,n))
    actual=native(s,p-q0+offset,coef)@M
    actual[...,0,:]+=W-at[0]@M
    return actual
