"""A physical heat-support collar and a full-cap extension for the R891 closed shell."""
import numpy as np
from scipy.optimize import brentq
import r891_separator_support_and_whole_radial_target as original

from r891_separator_support_and_whole_radial_target import base_clock, SUPPORT, WINDOW, OFFSET, HALF

HEAT_NECK = ('heat_neck', 0, 0, 0)
HEAT_BODY = ('heat_body', 0, 0, 0)
EXTRA = (HEAT_NECK, HEAT_BODY)
SPATIAL = frozenset((*SUPPORT, HEAT_NECK[0], HEAT_BODY[0]))
derivative_family = original.derivative_family
WIDTH = 2.0**-19
RATE = .25
BODY_SCALE = .1
select, data, root, trig = original.select, original.data, original.root, original.trig


def label_set(radial, angular, design):
    return original.label_set(radial, angular, design) + list(EXTRA)


def raw_nodes(existing):
    """Mandatory integration cuts in the raw cap coordinate. Keep every earlier node."""
    levels = WIDTH * np.array([0., .125, .25, .5, .625, .75, .875, 1.])
    cuts = [brentq(lambda u: original.base_clock(u)[0] - height, 0, 1, xtol=5.e-16)
            for height in levels]
    return np.unique(np.r_[existing, cuts])


def growth(s):
    # Only used below WIDTH, wholly inside the original onset interval.
    x = s / original.ONSET
    den = original.G_END
    f = original.ONSET**2*x**5*(1-x+2*x*x/7)/den
    fp = original.ONSET*x**4*(5-6*x+2*x*x)/den
    fpp = 2*x**3*(10-15*x+6*x*x)/den
    return f, fp, fpp


def hard(theta):
    ss, cc = trig(theta)
    s3, c3 = trig(3*theta)
    a2, b2 = original.A**2, original.B**2
    e = original.ASYM
    h = root(a2*cc*cc+b2*ss*ss, .5)
    u = (b2-a2)*ss*cc
    v = (b2-a2)*(cc*cc-ss*ss)
    radius = a2*b2/h**3
    R = radius-8*e*c3+original.OFFSET
    R1 = -3*radius*u/h**2+24*e*s3
    R2 = radius*(15*u*u/h**4-3*v/h**2)+72*e*c3
    A = .65+.21*cc-(h+original.SHIFT*cc+e*(c3-cc))
    A1 = (-.21+original.SHIFT)*ss-u/h+e*(3*s3-ss)
    LA = .65-(radius-8*e*c3)
    return A, A1, LA, R, R1, R2


def physical_height(t, R):
    """Invert the true inward normal offset at fixed base height and normal angle."""
    r = original.OFFSET
    tt = np.asarray(data(t).real)
    rr = np.asarray(data(R).real)
    lo = np.zeros(np.broadcast_shapes(tt.shape, rr.shape))
    hi = np.broadcast_to(tt, lo.shape).copy()
    for _ in range(55):
        mid = (lo+hi)*.5
        vel = RATE*growth(mid)[1]*rr
        positive = mid+r*vel/np.hypot(1.,vel) >= tt
        hi = np.where(positive, mid, hi)
        lo = np.where(positive, lo, mid)
    s = (lo+hi)*.5
    # Reattach the complete derivative jets. At a true root Newton doubles
    # the correct Taylor order. Three updates cover the full R859 jet.
    for _ in range(3):
        _, p, pp = growth(s)
        vel = RATE*p*R
        L = root(1+vel*vel,.5)
        deriv = 1+r*RATE*pp*R/L**3
        s = s-(s+r*vel/L-t)/deriv
    vv = RATE*growth(s)[1]*R
    residual = s+r*vv/root(1+vv*vv,.5)-t
    if np.max(abs(data(residual))) > 5.e-20:
        raise ArithmeticError('physical heat-support normal offset inverse is unresolved')
    return s


def cut(t):
    a = WIDTH/2
    inside = (data(t).real>a) & (data(t).real<WIDTH)
    y = select(inside,(t-a)/a,0.)
    z = 1-y
    v = 1-y**4*(35+y*(-84+y*(70-20*y)))
    der = -140*y**3*z**3/a
    der2 = -420*y*y*z*z*(1-2*y)/a**2
    return select(data(t).real<=a,1.,select(inside,v,0.)),der,der2


def neck(t, angular):
    A, A1, LA, R, R1, R2 = angular
    inside = data(t).real < WIDTH
    if not np.any(inside):
        return (0.,)*6
    # Mask before inversion or powers, including mixed raw cells.
    h = select(inside,t,0.)
    s = physical_height(h,R)
    f,fp,fpp = growth(h)
    tau,v,acc = [RATE*x for x in growth(s)]
    vel, accel, vang = v*R,acc*R,v*R1
    l = root(1+vel*vel,.5)
    den = l**3+original.OFFSET*accel
    off = original.OFFSET*vel**2/(l*(l+1))
    P = tau*R+off-f*A
    Ptheta = tau*R1-f*A1
    Pradius = tau*(R+R2)+off-original.OFFSET*vang**2/den-f*LA
    Pt = vel-fp*A
    Ptth = vang*l**3/den-fp*A1
    Ptt = accel*l**3/den-fpp*A
    w,wt,wtt = cut(t)
    return w*P,w*Ptheta,w*Pradius,w*Pt+wt*P,w*Ptth+wt*Ptheta,w*Ptt+2*wt*Pt+wtt*P


def body(t,angular):
    A,A1,LA,R,R1,R2 = angular
    active = data(t).real>WIDTH
    length = original.RISE-WIDTH
    x = select(active,(t-WIDTH)/length,0.);z=1-x
    f = BODY_SCALE*x**6*z**4
    p = BODY_SCALE*(6*x**5*z**4-4*x**6*z**3)/length
    pp = BODY_SCALE*(30*x**4*z**4-48*x**5*z**3+12*x**6*z**2)/length**2
    g = RATE*R-A
    gt = RATE*R1-A1
    lg = RATE*(R+R2)-LA
    return f*g,f*gt,f*lg,p*g,p*gt,pp*g


def amended_seed(qn,qb,t,tu,tuu,y,yu,yuu,theta):
    output = original.seed(t,tu,tuu,y,yu,yuu,theta)
    if qn==0 and qb==0:
        return output
    angular = hard(theta)
    for amount,fn in ((qn,neck),(qb,body)):
        if amount==0:
            continue
        H,Hth,R,Ht,Htth,Htt = fn(t,angular)
        active=(H,Hth,R,Ht*tu,Htth*tu,Htt*tu**2+Ht*tuu)
        output=[old+amount*new for old,new in zip(output,active,strict=True)]
    return output


class Shape(original.Shape):
    def __init__(self,labs,q):
        super().__init__(labs,q)
        table={tuple(k): v for k,v in zip(labs,q,strict=True)}
        self.heat_neck=table.get(HEAT_NECK,0.)
        self.heat_body=table.get(HEAT_BODY,0.)

    def seed(self,*args):
        return amended_seed(self.heat_neck,self.heat_body,*args)

    def value(self,u,theta):
        t,a,ap,y,yp,ypp=base_clock(u)
        H,Hs,R,w,ws,wp=self.seed(t,a,ap,y,yp,ypp,theta)
        for fam,i,j,k,val in self.terms:
            start=SUPPORT[fam];width=1.-start
            active=data(u).real>start
            if not np.any(active):continue
            x=select(active,(u-start)/width,0.);y=1.-x
            base=WINDOW*x**4*y**8
            bp=WINDOW*(4*x**3*y**8-8*x**4*y**7)
            bpp=WINDOW*(12*x*x*y**8-64*x**3*y**7+56*x**4*y**6)
            z=2*x-1;v,vp,vpp=1.,0.,0.
            if i:
                old,op,opp=v,vp,vpp
                v,vp,vpp=z,2.,0.
                for step in range(2,i+1):
                    v,vp,vpp,old,op,opp=2*z*v-old,4*v+2*z*vp-op,8*vp+2*z*vpp-opp,v,vp,vpp
            f=base*v;fp=(bp*v+base*vp)/width;fpp=(bpp*v+2*bp*vp+base*vpp)/width**2
            sn,cs=trig(j*theta)
            c=sn if k else cs
            d=j*(cs if k else -sn)
            amp=.10*val
            H=H+amp*f*c;Hs=Hs+amp*f*d;R=R+amp*f*(1-j*j)*c
            w=w+amp*fp*c;ws=ws+amp*fp*d;wp=wp+amp*fpp*c
        l2=a*a+w*w
        if np.min(data(l2).real)<=0 or np.min(data(R).real)<=0:
            raise ValueError("lost support radius or regular cap")
        L=root(l2,.5);sin=w/L;cos=a/L
        bu=(a*wp-w*ap)/l2;bs=a*ws/l2
        b1=L-OFFSET*bu;b2=-OFFSET*bs
        c1=ws;c2=R+OFFSET*cos
        mu=b1*c2-b2*c1
        if np.min(data(mu).real)<=0:raise ValueError("folded physical parallel")
        v,n=trig(theta)
        support=H+OFFSET*cos
        Y=[support*n-Hs*v,support*v+Hs*n,HALF+t-OFFSET*sin]
        return dict(X=Y,p=sin,p_u=cos*bu,L=L,V=root(b1*b1+c1*c1,.5),
                    mu=mu,b1=b1,b2=b2,c1=c1,c2=c2,H=H,rho=R,Z=Y[2],support=support,
                    base_Htt_numerator=a*wp-w*ap,base_height_speed=a)

