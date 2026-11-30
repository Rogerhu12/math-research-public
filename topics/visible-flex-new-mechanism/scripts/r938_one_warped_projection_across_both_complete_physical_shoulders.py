"""All marked positions and derivatives on two bridges in one height-dependent polar projection."""
from functools import lru_cache
from math import factorial
import numpy as np
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import Jet,lift,variable,positive_inverse,dot
from r895_registered_shoulder_and_right_cone_world import bridge,SIX
from r910_complete_short_cone_and_two_spatial_shoulders import radius_at
from r917_tilted_annulus_and_exact_three_connector_material import RM,RP,SCALE
from r920_true_polar_first_shoulder_and_all_material_jets import angular,lookup,clamp_unit,profile,atan
from r938_two_buffered_spaces_without_the_retired_R924_reference import EXTENSION,RING_END,L1,L2,E
from r938_invertible_polar_first_bridge_on_both_open_Enneper_collars import (
    NCTRL,waves,combination,integral,key)
from r938_compact_registered_tangent_and_normal_two_jet_repairs import Candidate as Registered

VERSION='R938-one-height-dependent-projector-on-both-complete-buffered-shoulders-v1'
WIDTH=.02
EPS=float(E)
DELTA=EPS+WIDTH/2


def clipped_integral(t):
    y=clamp_unit(t)
    mid=y**4*(2.5+y*(-3+y))
    return mid.where(t.value>0,0.).where(t.value<1,t-.5)


def dilation(z):
    t=-z
    return (1.6*(.02*clipped_integral((t-.13)/.02)-.01*clipped_integral((t-.345)/.01))).exp()


def continuation(x):
    t=(x-EPS)/WIDTH
    return (x-WIDTH*clipped_integral(t)).where(t.value<1,DELTA)


def tilted_radius(u,origin):
    start=float(origin);g=np.asarray(u.value)/float(SCALE)
    r=start+g/(1+start**2)
    for _ in range(6):r-=(r+r**3/3-(start+start**3/3+g))/(1+r*r)
    if np.max(abs(r+r**3/3-start-start**3/3-g))>1.e-15:raise ArithmeticError('tilted polar continuation radius')
    h=(u-u.value)/float(SCALE);v=1/(1+r*r)
    return lift(r)+v*h-r*v**3*h*h


def normalize_derivative(U,B,Up,Bp):
    n=dot(U,U).sqrt();V=tuple(u/n for u in U);projection=dot(V,Up)
    Vp=tuple((p-h*projection)/n for p,h in zip(Up,V));t=dot(V,B)
    A=tuple(b-v*t for b,v in zip(B,V))
    tp=dot(Vp,B)+dot(V,Bp)
    Ap=tuple(b-w*t-v*tp for b,w,v in zip(Bp,Vp,V))
    return V,A,Vp,Ap


class FiniteCone:
    def __init__(self,rec):
        re=np.asarray(rec['real'])[0,:,:2]
        im=np.asarray(rec['imag'])[0,:,:2]
        self.co=re+1j*im;self.n=np.arange(re.shape[-2]);self.phase=(1j*self.n)
        self.h=float(rec['radial'][1]-rec['radial'][0])

    def harmonics(self,theta,last):
        scalar=theta.value if isinstance(theta,Jet) else theta
        e=np.exp(1j*np.asarray(scalar)[...,None]*self.n)
        table=[]
        for k in range(last+1):
            q=self.co*self.phase[None,None,:,None]**k
            q=q.copy();q[:,:,1:]*=2
            table.append(np.einsum('...n,abnc->abc...',e,q).real)
        return table

    def scalar(self,u,theta,derivative=False):
        table=self.harmonics(theta,int(derivative))
        P,U,B=table[0];speed=np.linalg.norm(U,axis=1,keepdims=True)
        V=U/speed;t=(V*B).sum(axis=1,keepdims=True);A=B-t*V
        x=u/self.h;y=1.-x
        weights=(y**3*(1+3*x+6*x*x),x**3*(1+3*y+6*y*y),self.h*x*y**3*(1+3*x),
                 -self.h*y*x**3*(1+3*y),.5*self.h**2*x*x*y**3,.5*self.h**2*y*y*x**3)
        def pos(Q,F,H):
            cols=(Q[0],Q[1],F[0],F[1],H[0],H[1])
            return sum(w*c for w,c in zip(weights,cols,strict=True))
        X=pos(P,V,A)
        if not derivative:return X
        Pp,Up,Bp=table[1]
        Vp=(Up-V*(V*Up).sum(axis=1,keepdims=True))/speed
        Ap=Bp-t*Vp-V*((Vp*B+V*Bp).sum(axis=1,keepdims=True))
        return X,pos(Pp,Vp,Ap)

    def trace(self,u,theta,both=False):
        table=self.harmonics(theta,6 if both else 5)
        def channel(i,j,offset):
            return tuple(theta.series(*(table[k+offset][i,j,h]/factorial(k) for k in range(6))) for h in range(3))
        knots=[];dknots=[]
        for j in (0,1):
            P,U,B=[channel(i,j,0) for i in range(3)]
            if both:
                Pp,Up,Bp=[channel(i,j,1) for i in range(3)]
                V,A,Vp,Ap=normalize_derivative(U,B,Up,Bp)
                dknots.append((Pp,Vp,Ap))
            else:
                speed=dot(U,U).sqrt();V=tuple(u/speed for u in U)
                op=dot(V,B);A=tuple(b-op*v for b,v in zip(B,V))
            knots.append((P,V,A))
        X=bridge(*knots,self.h,u/self.h)
        if not both:return X
        return X,bridge(*dknots,self.h,u/self.h)

    def angle(self,u,theta):
        X,dX=self.trace(u,theta,True);x,y,z=X;s,c=theta.sincos()
        d=x*c+y*s
        if np.any(d.value<=0):raise ArithmeticError('conic lift leaves its recorded half plane')
        return theta+atan((y*c-x*s)/d),(x*dX[1]-y*dX[0])/(x*x+y*y)

    def scalar_angle(self,u,th):
        x,y,_=self.scalar(u,th);s,c=np.sin(th),np.cos(th);d=x*c+y*s
        if np.any(d<=0):raise ArithmeticError('invalid marked conic azimuth')
        return th+np.arctan((y*c-x*s)/d)

    def at_azimuth(self,u,theta):
        lo=theta.value-np.pi/2;hi=theta.value+np.pi/2;a=np.array(theta.value,copy=True)
        tol=128*np.finfo(float).eps*np.maximum(1.,abs(theta.value))
        for _ in range(12):
            X,C=self.scalar(u.value,a,True);x,y=X[:2];s,c=np.sin(a),np.cos(a);den=x*c+y*s
            if np.any(den<=0):raise ArithmeticError('nonpositive radial component in the conic angular inverse')
            err=a+np.arctan((y*c-x*s)/den)-theta.value
            if np.all(abs(err)<tol):break
            slope=(x*C[1]-y*C[0])/(x*x+y*y)
            if np.any(slope<=0):raise ArithmeticError('nonpositive scalar angular speed')
            lo=np.where(err<0,a,lo);hi=np.where(err>0,a,hi)
            trial=a-err/slope
            a=np.where(abs(err)<tol,a,np.where((trial>lo)&(trial<hi),trial,(lo+hi)/2))
        if np.any(abs(self.scalar_angle(u.value,a)-theta.value)>tol):
            label,error=positive_inverse(theta,lo,hi,lambda h:self.angle(u,h)[0],lambda h:self.angle(u,h)[1],
                                         scalar_primitive=lambda h:self.scalar_angle(u.value,h))
        else:
            label=Jet(a)
            for _ in range(3):
                ang,slope=self.angle(u,label)
                if np.any(slope.value<=0):raise ArithmeticError('nonpositive formal angular speed')
                defect=ang-theta
                label-=Jet(coefficients={k:v for k,v in defect.c.items() if k!=(0,0,0)})/slope
            error=dict(residual=float(np.max(abs(self.scalar_angle(u.value,a)-theta.value))),
                       bracket=float(np.max(hi-lo)))
        x,y,z=self.trace(u,label)
        return (x*x+y*y).sqrt(),z,error


def as_jet(Y,dY=None):
    c={(i,j,0):Y[k,...,None]/(factorial(i)*factorial(j)) for k,(i,j) in enumerate(SIX)}
    if dY is not None:
        c.update({(i,j,1):dY[k,...,None]/(factorial(i)*factorial(j)) for k,(i,j) in enumerate(SIX)})
    return Jet(coefficients=c)


def evaluate(arm,s,phi,q,Xold,dXold,cone,jac):
    n=NCTRL;I=np.eye(n) if jac else None
    cs=[Jet(coefficients={(0,0,0):a,(0,0,1):I[i]}) if jac else Jet(a) for i,a in enumerate(q)]
    L=float((L1,L2)[arm]);x=s-float((EXTENSION,RING_END)[arm])
    u=continuation(x);b=-continuation(L-x)
    v=(x-u-b-DELTA)/(L-2*DELTA)
    v=v.where(x.value>EPS,0.).where(x.value<L-EPS,1.)
    T=64*v**3*(1-v)**3
    a=[cs[10+i]+(2*v-1)*cs[15+i] for i in range(5)]
    norm=1+sum(j*(c*c+1.e-12).sqrt() for j,c in zip((1,1,2,2),a[1:]))
    alpha=phi+T*(a[0]+combination(a[1:],waves(phi)[1:])/norm)
    if arm==0:
        rl=radius_at(float(EXTENSION)+u);rr=tilted_radius(b,RM)
        le,ri=angular(rl,alpha,False)[0],angular(rr,alpha,True)[0]
    else:
        rl=tilted_radius(u,RP);le=angular(rl,alpha,True)[0];ri=cone.angle(b,alpha)[0]
    psi=(1-v)*le+v*ri
    pl,zl,errl=lookup(rl,psi,bool(arm))
    if not arm:pr,zr,errr=lookup(rr,psi,True)
    else:pr,zr,errr=cone.at_azimuth(b,psi)
    h=waves(psi);a0=combination(cs[:5],h);a1=combination(cs[5:10],h)
    i,j,k=1-a0+a1,2*a0-6*a1,6*a1;sigma=integral(v,i,j,k)/integral(1.,i,j,k)
    foot=(1-sigma)*dilation(zl)*pl+sigma*dilation(zr)*pr
    zbase=(1-v)*zl+v*zr
    # A separate real height may approach the preceding spatial solution inside.
    # Fading it by the full endpoint-flat T protects both actual continued germs.
    old=as_jet(Xold,None if jac else dXold)
    z=zbase+T*((1-cs[30])*(old-zbase)+combination(cs[20:25],waves(alpha))
                     +(2*v-1)*combination(cs[25:30],waves(alpha)))
    p=foot/dilation(z);sn,co=psi.sincos();xyz=(p*co,p*sn,z)
    for right,mask in ((False,x.value<=EPS),(True,x.value>=L-EPS)):
        if np.any(mask):
            if not right:hard=profile(rl,phi,bool(arm))[:3]
            elif not arm:hard=profile(rr,phi,True)[:3]
            else:hard=cone.trace(b,phi)
            xyz=tuple(z.where(mask,a) for z,a in zip(hard,xyz))
    shape=np.broadcast_shapes(s.value.shape,phi.value.shape)
    def pack(d):
        sh=shape[:-1]+((NCTRL if d and jac else 1),)
        return np.stack([np.stack([np.broadcast_to(z.at(i,j,d),sh) for z in xyz],axis=-2) for i,j in SIX])
    return pack(0)[...,0],pack(1) if jac else pack(1)[...,0],dict(left=errl,right=errr)


class Candidate(Registered):
    def set_shape(self,c,patches,q):
        super().set_correction(c);super().set_patches(patches);self.polar=np.asarray(q,float).reshape(2,NCTRL)
        if not np.isfinite(self.polar).all():raise ValueError('nonfinite warped polar coordinates')
        self.port_id=[VERSION,self.port_id,aid(self.polar)]

    @lru_cache(maxsize=4)
    def conic(self,a):return FiniteCone(self.world.physical_cone(a))

    def compute(self,t,p,a,values,old,dold=None,jac=False):
        t=np.asarray(t);p=np.asarray(p);s=self.clock.at(variable(t[:,None],(1,0,0)));z=s.value[:,0]
        out=old.copy();der=np.zeros((*old.shape,2*NCTRL)) if jac else (None if dold is None else dold.copy())
        cone=self.conic(float(a))
        for arm,origin,L in ((0,float(EXTENSION),float(L1)),(1,float(RING_END),float(L2))):
            ix=np.flatnonzero((z>=origin)&(z<=origin+L))
            if not len(ix):continue
            ss=Jet(coefficients={k:np.broadcast_to(v,s.value.shape)[ix,:,None] for k,v in s.c.items()})
            pp=variable(p[None,:,None],(0,1,0))
            out[:,ix],J,_=evaluate(arm,ss,pp,self.polar[arm],old[:,ix,:,2],
                             None if dold is None else dold[:,ix,:,2],cone,jac)
            if der is not None:
                if jac:der[:,ix,:,:,arm*NCTRL:(arm+1)*NCTRL]=J
                else:der[:,ix]=J
        return out,der

    @lru_cache(maxsize=128)
    def frozen(self,tb,pb,a,vb,cb,pb0,qb,jac):
        t=np.frombuffer(tb,'<f8');p=np.frombuffer(pb,'<f8');v=np.frombuffer(vb,'<f8')
        old=super().meridians(t,p,a,v)['six']
        return self.compute(t,p,a,v,old,jac=jac)

    def meridians(self,t,p,a,values,parameter=None,certification=None):
        if float(a)!=.08:raise ValueError('this explicit conic field is prescribed at constant gamma=.08')
        old=super().meridians(t,p,a,values,parameter,certification)
        # The inherited amplitude derivatives alter the hard cone and are not among
        # the 62 fixed-amplitude spatial directions of this distinct experiment.
        if parameter is not None:raise ValueError('use the fixed-amplitude two-bridge spatial columns on this world')
        if certification is None:
            y,_=self.frozen(key(t),key(p),float(a),key(values),aid(self.c),str(self.port_id),key(self.polar),False)
        else:y,_=self.compute(t,p,a,values,old['six'])
        return dict(old,six=y,**({'column':np.zeros_like(old['column'])} if 'column' in old else {}))

    def shape_jac(self,t,p,a,values):
        return self.frozen(key(t),key(p),float(a),key(values),aid(self.c),str(self.port_id),key(self.polar),True)[1]

    def exact_known_pairs(self,q,insertion):
        return dict(family=VERSION,full_insertion=float(insertion)==1.,whole_continuous_qualification=False)
