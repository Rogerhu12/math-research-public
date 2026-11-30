"""A returned-vertical spine in the existing R940B material, with an equal-length clock and two free shoulders."""
from functools import lru_cache
import numpy as np
from r859_material_two_jets_with_variations import Jet,lift,variable
from r932_released_two_hard_ports_and_whole_geometry import six_arrays
import r940b_tilted_blind_cap_and_curved_tube_physical_two_jets as old

L,A,B,R,CAP=old.L,old.A,old.B,old.R,old.CAP
DELTA=old.DELTA
K=.195
START=old.COUNT
FOLD=START+30
COUNT=FOLD+4
TARGET_CUTS=(0.,.1,.1+4.65*DELTA,.1+4.65*(1-DELTA),4.75,L)
_ZERO=np.zeros(old.COUNT)
_ZERO_VERTICAL=_ZERO.copy()
_ZERO_VERTICAL[0]=-old.THETA


def integrate_piecewise(stops,cuts,fn):
    stops=np.asarray(stops,dtype=float)
    value=np.zeros_like(stops)
    for left,right in zip(cuts[:-1],cuts[1:],strict=True):
        half=np.clip(stops-left,0.,right-left)/2
        if np.any(half):
            value+=half*(fn(left+half[...,None]*(old.NODES+1))@old.WEIGHTS)
    return value


def density(s):
    s=np.asarray(s)
    return np.sqrt(old.target(s.reshape(-1))[:,0]).reshape(s.shape)


def density_prime(s):
    x=(s-.1)/4.65;inside=np.clip(np.minimum(x,1-x)/DELTA,0.,1.)
    kp=old.THETA*np.where(x<.5,1.,-1.)*30*inside**2*(1-inside)**2/((1-DELTA)*DELTA*4.65**2)
    _,kap=old.rates(s,_ZERO)
    w=np.pi/L;sn=np.sin(w*s);cs=np.cos(w*s)
    Dp=-4*w*sn**3*cs/512
    Dpp=-4*w*w*(3*sn**2*cs**2-sn**4)/512
    return (A*A*kap*kp+Dp*Dpp)/density(s)


@lru_cache(maxsize=100)
def material_integral(data):
    v=np.frombuffer(data,dtype=np.float64)
    return integrate_piecewise(v,TARGET_CUTS,density)


@lru_cache(maxsize=1)
def total_length():
    return float(material_integral(np.array([L],dtype=np.float64).tobytes())[0])


def angle_data(s,q0,q1):
    W=total_length();split=W*(.5+.08*np.tanh(q1))
    first=s<=split
    span=np.where(first,split,W-split)
    z=np.where(first,s,W-s)/span
    F,Fp=old.rising(z)
    amp=.5*K*W*(1-DELTA)*np.exp(q0)
    h=np.clip(np.minimum(z,1-z)/DELTA,0.,1.)
    Fpp=np.where(z<.5,1.,-1.)*30*h*h*(1-h)**2/((1-DELTA)*DELTA)
    return amp*F,amp*np.where(first,1.,-1.)*Fp/span,amp*Fpp/span**2


@lru_cache(maxsize=64)
def centers(data,q0,q1):
    s=np.frombuffer(data,dtype=np.float64)
    W=total_length();split=W*(.5+.08*np.tanh(q1));tail=W-split
    cuts=(0.,DELTA*split,(1-DELTA)*split,split,split+DELTA*tail,W-DELTA*tail,W)
    def trig(x,fn):return fn(angle_data(x,q0,q1)[0])
    return np.stack((integrate_piecewise(s,cuts,lambda x:trig(x,np.sin)),
                    -integrate_piecewise(s,cuts,lambda x:trig(x,np.cos))),axis=1)


def number(x):return np.ascontiguousarray(x,dtype=np.float64).tobytes()


@lru_cache(maxsize=64)
def seed_clock(tbytes,pbytes,q0,q1):
    t=np.frombuffer(tbytes,dtype=np.float64);p=np.frombuffer(pbytes,dtype=np.float64)
    U=material_integral(tbytes);W=total_length();co=np.cos(p);si=np.sin(p)
    lo=np.zeros_like(t);hi=np.full_like(t,W)
    for _ in range(52):
        mid=(lo+hi)/2
        left=mid-A*angle_data(mid,q0,q1)[0]*co<U
        lo=np.where(left,mid,lo);hi=np.where(left,hi,mid)
    sig=np.where(t==0,0.,np.where(t==L,W,(lo+hi)/2))
    theta,k,kp=angle_data(sig,q0,q1)
    h=1-A*k*co
    if np.min(h)<=0:raise ArithmeticError('singular meridian registration')
    st=density(t)/h;sp=-A*theta*si/h
    bss=-A*kp*co;bsp=A*k*si;bpp=A*theta*co
    stt=(density_prime(t)-bss*st*st)/h
    stp=-(bss*st*sp+bsp*st)/h
    spp=-(bss*sp*sp+2*bsp*sp+bpp)/h
    return sig,st,sp,stt,stp,spp


def onevar(value,first,second):
    return Jet(coefficients={(0,0,0):value,(1,0,0):first,(2,0,0):second/2})


def rows(a):
    return Jet(coefficients={(0,0,0):a[:,0],(1,0,0):a[:,1],(0,1,0):a[:,2],
        (2,0,0):a[:,3]/2,(1,1,0):a[:,4],(0,2,0):a[:,5]/2})


def fold_plane(x,z,threshold,right,left):
    # Normal-coordinate extension of the exact unit-speed developable bend of the terminal face.
    # On each saturated branch this is an ambient rigid motion before the lower axial cutoff.
    if right==0 and left==0:return x,z
    pos=x.value>=0
    absolute=x.where(pos,-x)
    theta_max=lift(right).where(pos,left)
    length=(absolute-threshold).where(absolute.value>threshold,0.)
    span=length.where(length.value<.1,.1)
    tail=(length-.1).where(length.value>.1,0.)
    cx=lift(0.);dz=lift(0.)
    for u,w in zip(old.NODES,old.WEIGHTS,strict=True):
        y=(u+1)*span/.2
        angle=theta_max*y**3*(10+y*(-15+6*y))
        sa,_=angle.sincos();sh,_=(angle/2).sincos()
        cx-=2*w*sh**2;dz+=w*sa
    s0,c0=(theta_max*old.smooth(length/.1)).sincos();sh,_=(theta_max/2).sincos()
    far,_=theta_max.sincos()
    cx=cx*span/2-2*tail*sh**2;dz=dz*span/2+tail*far
    cx=cx.where(pos,-cx);dz=dz.where(pos,-dz)
    gate=old.smooth(z/.4);height=z-(R+CAP)
    return x+gate*(cx-height*s0),z+gate*(dz+height*(c0-1))


def shell_raw(v,p,q,kind):
    W=total_length();t=variable(v,(1,0,0));pp=variable(p,(0,1,0));sn,cs=pp.sincos()
    end=centers(number([W]),float(q[0]),float(q[1]))[0]
    if kind=='tube':
        ang,k,kp=angle_data(v,q[0],q[1]);theta=onevar(ang,k,kp)
        st,ct=theta.sincos();er=(ct*cs,sn,st*cs);ep=(-ct*sn,cs,-st*sn);axis=(st,lift(0.),-ct)
        cv=centers(number(v),float(q[0]),float(q[1]))
        bx=onevar(cv[:,0],np.sin(ang),np.cos(ang)*k)
        bz=onevar(cv[:,1],-np.cos(ang),np.sin(ang)*k)
        rate=L/W;tab=old.dictionary(rate*v,p)*np.array([1,rate,1,rate*rate,rate,1])[None,:,None]
        u=rows(tab@q[old.SLICES[0]]);shift=rows(tab@q[old.SLICES[1]])
        Y=[a+(A+u)*b+shift*c for a,b,c in zip((bx,lift(0.),bz),er,axis,strict=True)]
        s=t
    else:
        low=kind.startswith('lower');flat=kind.endswith('flat')
        # Vertical reference cap computed at the origin upper cap or at (0,0,-L) below.
        raw=old.cap(v,p,low,_ZERO_VERTICAL,flat=flat,folded=False)
        xyz=[rows(c) for c in raw.transpose(2,0,1)]
        if low:
            x,y,z=xyz[0],xyz[1],-xyz[2]-L
            s=W+z
        else:
            x,y,z=xyz;s=-z
        er=(cs,sn,lift(0.));ep=(-sn,cs,lift(0.));axis=(lift(0.),lift(0.),lift(-1.))
        xf,zf=fold_plane(x,z,.25 if low else 1.132,*q[FOLD+2*int(low):FOLD+2*(int(low)+1)])
        Y=[xf+end[0],y,end[1]-zf] if low else [xf,y,zf]
        # These Cartesian polynomials are regular at the lower pole. The cubic axial factor
        # has zero value and two derivatives at each cylinder seam. On the upper disk the
        # radial cutoff is identically zero in an open neighborhood of every held point.
        cutoff=lift(1.) if low else old.smooth((x*x+y*y-1.131**2)/(.045))
        height=z/(R+CAP)
        amp=(4*height*(1-height))**3*cutoff
        bank=q[START+15*int(low):START+15*(int(low)+1)].reshape(5,3)
        for basis,coeff in zip((lift(1.),x/A,y/A,(x*x-y*y)/(A*A),2*x*y/(A*A)),bank,strict=True):
            if np.any(coeff):
                for j in range(3):Y[j]+=amp*basis*coeff[j]
    edge=q[old.EDGE:START].reshape(2,len(old.HARMONICS),3)
    for side,org in enumerate((0.,W)):
        u=(s-org+.8)/1.6;u=u.where(u.value>0,0.).where(u.value<1,1.)
        bump=(4*u*(1-u))**3
        for (k,f),coeff in zip(old.HARMONICS,edge[side],strict=True):
            if np.any(coeff):
                snk,csk=(k*pp).sincos();amp=bump*(csk if f=='cos' else snk)
                for j in range(3):Y[j]+=amp*(coeff[0]*er[j]+coeff[1]*ep[j]+coeff[2]*axis[j])
    if np.any(q[old.POSE:old.EDGE]):
        w=old.smooth(s/W);origin=(end[0],0.,end[1])
        Y=[a-b for a,b in zip(Y,origin,strict=True)]
        for j,(i,k) in enumerate(((1,2),(2,0),(0,1))):
            sr,cr=(q[old.POSE+3+j]*w).sincos();Y[i],Y[k]=cr*Y[i]-sr*Y[k],sr*Y[i]+cr*Y[k]
        Y=[a+b+w*d for a,b,d in zip(Y,origin,q[old.POSE:old.POSE+3],strict=True)]
    return six_arrays(Y,v.shape)


def spatial_jets(v,p,q,kind):
    if kind!='tube':return shell_raw(v,p,q,kind)
    sig,st,sp,stt,stp,spp=seed_clock(number(v),number(p),float(q[0]),float(q[1]))
    raw=shell_raw(sig,p,q,kind);X,T,P,TT,TP,PP=np.moveaxis(raw,1,0)
    st,sp,stt,stp,spp=(a[:,None] for a in (st,sp,stt,stp,spp))
    return np.stack((X,T*st,T*sp+P,TT*st**2+T*stt,
        TT*st*sp+TP*st+T*stp,TT*sp**2+2*TP*sp+PP+T*spp),axis=1)
