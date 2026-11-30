"""A complete C2 D2 waist based on the actual mixed-harmonic shoulder and its developed inner collar.

The original R395 six-chart material metric and four material mark locations
are retained. Both meridian returns are built from D2 traces. The equatorial
curves may retain horizontal D2 distortion. All six spatial derivatives here
differentiate a single position function at every phase.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    z=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(z)
    return z


D=module('3f95_r262_waist_dual_harmonic_shoulder')
S=module('3f95_strong_waist_cooriented_full_seed')
J=module('3f95_short_waist_complete_metric_jets')
RATES=np.array([.2,.5,2.])
WEIGHTS=np.array([25/3,-8.,2/3])
assert np.allclose([WEIGHTS@(RATES**i) for i in (0,1,2)],[1,-1,1],atol=2e-15)
# These are quadratic extrapolation weights at -1.

def unit_xy(u):
    er=np.stack([np.cos(u),np.sin(u),np.zeros_like(u)],axis=-1)
    et=np.stack([-np.sin(u),np.cos(u),np.zeros_like(u)],axis=-1)
    return er,et


def plane(r,u):
    er,et=unit_xy(u)
    r=np.asarray(r)[:,None,None]
    e=np.broadcast_to(er,(len(r),len(u),3))
    t=np.broadcast_to(et,e.shape);z=np.zeros_like(e)
    return np.stack([r*e,e,r*t,z,t,-r*e])


def scale(jets,d,dd):
    d=np.atleast_1d(d)[:,None,None];dd=np.atleast_1d(dd)[:,None,None]
    p,v,w,a,b,c=jets
    return np.stack([p,d*v,w,d*d*a+dd*v,d*b,c])


def multiply(jets,w,d,dd):
    w=np.atleast_1d(w)[:,None,None];d=np.atleast_1d(d)[:,None,None];dd=np.atleast_1d(dd)[:,None,None]
    p,v,u,a,b,c=jets
    return np.stack([w*p,w*v+d*p,w*u,w*a+2*d*v+dd*p,w*b+d*u,w*c])


class Outer:
    def __init__(self,archive,inner_echo=.5,outer_echo=.5,flip=-1,spread=.42):
        if flip not in (-1,1):raise ValueError('vertical orientation')
        self.phys=D.Shoulder(archive)
        self.spread=float(spread)
        if not .08<=spread<=2:raise ValueError('invalid longitudinal moment spread')
        xi=self.phys.roll.xi
        self.phys.roll.xi=lambda x: -xi(-float(x)) if x%(2*np.pi)>2*np.pi-1e-12 else xi(x)
        self.original=J.Waist()
        self.m=self.original.m
        self.bs=self.m.bs
        self.rf,self.flat,self.h,self.width=self.m.rf,self.m.flat,self.m.h,self.m.width
        self.inner_echo,self.outer_echo,self.flip=inner_echo,outer_echo,flip
        self.shoulder_archive=hashlib.sha256(Path(archive).read_bytes()).hexdigest()
        self.descriptor=dict(target='R395-original-angular-mean',shoulder=self.shoulder_archive,
                             inner_echo=inner_echo,outer_echo=outer_echo,flip=flip,spread=spread,reflection_rates=['1/5','1/2','2'],
                             source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        self.physical_id=hashlib.sha256(json.dumps(self.descriptor,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        self.target=self.m.target

    def developed(self,r,u):
        # Invert the scalar material polar map directly in the spherical
        # parameter. Its exact Jacobian is positive on this entire collar.
        R=1.02
        rr,uu=np.broadcast_arrays(np.asarray(r)[:,None],np.asarray(u)[None,:])
        roll=self.phys.roll
        def data(x):
            xx=np.remainder(x,2*np.pi)
            y=roll.ode.sol(xx.ravel()).reshape(4,*x.shape)
            material=y[0]+2*np.pi*np.floor(x/(2*np.pi))
            ell,d,dd,ddd=D.angle(x,np.sin,np.cos)
            co,si=np.cos(ell),np.sin(ell);w=np.hypot(co,d)
            U=(co*co+2*d*d)*si+co*dd
            Up=co*d*(co*co-2*si*si+2*d*d)+3*si*d*dd+co*ddd
            b=-roll.k*U/(w**3*roll.lam)
            bp=-roll.k**2*(Up-3*U*d*(dd-co*si)/w**2)/(w**4*roll.lam)
            z=(rr-R)*(rr+R)
            v=z/(R+np.sqrt(R*R+(1+b*b)*z))
            jac=R+v*(1-bp+b*b)
            phi=material+np.arctan2(-v*b,R+v)
            speed=(w/roll.k)*jac/(R+v*(1+b*b))
            return y,ell,d,w,b,bp,v,jac,phi,speed
        x=uu.copy()
        for _ in range(9):
            *_,phi,speed=data(x)
            if np.any(speed<=0):raise ValueError('nonpositive ruling angle derivative')
            residual=phi-uu
            if np.max(abs(residual))<3e-13:break
            x-=residual/speed
        y,ell,d,w,b,bp,v,jac,phi,speed=data(x)
        if np.max(abs(phi-uu))>=3e-12:raise ArithmeticError('inverse material mapping')
        co,si=np.cos(ell),np.sin(ell);cx,sx=np.cos(x),np.sin(x)
        T=np.stack([-co*sx,co*cx,si],axis=-1)
        N=np.stack([-co*cx+d*si*sx,-co*sx-d*si*cx,d*co],axis=-1)/w[...,None]
        e=(-N+roll.lam*np.cross(T,N))/roll.k
        n=np.cross(e,T)
        material=y[0]+2*np.pi*np.floor(x/(2*np.pi))
        cd,sd=np.cos(uu-material),np.sin(uu-material)
        er=cd[...,None]*e+sd[...,None]*T
        et=-sd[...,None]*e+cd[...,None]*T
        gr=b*cd+sd;gu=rr*(-b*sd+cd);cur=roll.lam/jac
        P=np.moveaxis(y[1:],0,-1)-roll.center+v[...,None]*(e-b[...,None]*T)
        return np.stack([P,er,rr[...,None]*et,(cur*gr*gr)[...,None]*n,
                         et+(cur*gr*gu)[...,None]*n,-rr[...,None]*er+(cur*gu*gu)[...,None]*n])

    def flat_jets(self,r,u):
        r=np.atleast_1d(np.asarray(r,float));u=np.atleast_1d(np.asarray(u,float))
        if min(r)<1-2e-14 or max(r)>1.12+2e-14:raise ValueError('physical flat-band domain')
        r=np.clip(r,1.,1.12)
        out=np.empty((6,len(r),len(u),3))
        take=r<=1.02
        if np.any(take):out[:,take]=self.developed(r[take],u)
        if np.any(~take):
            angle=self.phys.angles(u)
            out[:,~take]=np.stack([self.phys.jets(z,angle) for z in r[~take]],axis=1)
        out[...,2]*=self.flip
        return out

    def half(self,outer,v,u):
        # v goes from a flat rim (0) to the corresponding equator (1).
        side=1 if outer else -1
        R=self.rf if outer else 1.
        r,rv,rvv,f,fp,fpp=S.H.terms(v,self.bs[int(not outer)],side,R,self.width)
        base=scale(plane(r,u),rv,rvv)
        base[0,...,2]+=self.h-S.H.C*f[:,None]
        base[1,...,2]+=-S.H.C*fp[:,None]
        base[3,...,2]+=-S.H.C*fpp[:,None]
        depth=.045 if outer else .009
        rim_speed=np.sqrt(2)*S.H.A
        y=np.tanh(v*rim_speed/depth)
        d=depth*y;dv=rim_speed*(1-y*y);dvv=-2*rim_speed**2*y*(1-y*y)/depth
        dif=np.zeros_like(base)
        for k,w in zip(RATES,WEIGHTS):
            rr=R-side*k*d
            correction=self.flat_jets(rr,u)-plane(rr,u)
            dif+=w*scale(correction,-side*k*dv,-side*k*dvv)
        # Interior position traces give actual angular functions through order
        # two. The wide continuation of their first two radial moments avoids
        # forcing a true rim slope back to zero within the .02-wide collar.
        h=depth/4
        anchors=R-side*h*np.arange(5)
        values=self.flat_jets(anchors,u)-plane(anchors,u)
        one=-np.array([-25,48,-36,16,-3])/(12*h)
        two=np.array([35,-104,114,-56,11])/(12*h*h)
        broad=np.tanh(v*rim_speed/self.spread)
        ell=self.spread*broad;ev=rim_speed*(1-broad*broad)
        evv=-2*rim_speed**2*broad*(1-broad*broad)/self.spread
        for weights,jet in ((one,(ell-d,ev-dv,evv-dvv)),
                            (two,(.5*(ell**2-d*d),ell*ev-d*dv,ev*ev+ell*evv-dv*dv-d*dvv))):
            fixed=np.zeros_like(base)
            for k in (0,2,5):fixed[k]=np.tensordot(weights,values[k],axes=1)
            dif+=multiply(fixed,*jet)
        sm=v**3*(10+v*(-15+6*v));sm1=30*v*v*(1-v)**2;sm2=60*v*(1-v)*(1-2*v)
        edge=self.flat_jets([R],u)-plane([R],u)
        eq=np.zeros_like(base)
        echo=self.outer_echo if outer else self.inner_echo
        for k in (0,2,5):eq[k,...,:2]=echo*edge[k,...,:2]
        return base+multiply(dif,1-sm,-sm1,-sm2)+multiply(eq,sm,sm1,sm2)

    def six(self,j,t,u,h=0.,mark=True):
        t=np.atleast_1d(np.asarray(t,float));u=np.atleast_1d(np.asarray(u,float))
        if j not in range(6) or min(t)<0 or max(t)>1:raise ValueError('R395 chart coordinates')
        if j in (1,4):
            rv=-self.flat if j==1 else self.flat
            r=self.rf+rv*t if j==1 else 1+rv*t
            out=scale(self.flat_jets(r,u-h),rv,0.)
            out[0,...,2]+=self.h
        else:
            sign=1 if j in (2,5) else -1
            v=t if sign==1 else 1-t
            out=scale(self.half(j in (0,5),v,u-h),sign,0.)
        if j>=3:out[...,2]*=-1
        cs,sn=np.cos(h),np.sin(h)
        out=out@np.array([[cs,sn,0],[-sn,cs,0],[0.,0.,1.]])
        if mark and j in (1,4):
            # The four C^{2,alpha} germs are functions of the original material
            # planar coordinates. Their world height is added after rotation.
            raw=scale(plane(r,u),rv,0.)
            S.mark_jets(j,u,raw)
            out[...,2]+=raw[...,2]
        return out


def grid(parent,j,t,u,h):
    jets=parent.six(j,t,u,h)
    P,V,U,A,B,C=jets
    n=-np.cross(V,U)
    den=np.linalg.norm(n,axis=-1);n/=den[...,None]
    dot=lambda p,q:np.sum(p*q,axis=-1)
    e,f,g=dot(V,V),dot(U,V),dot(U,U)
    l,m,k=dot(A,n),dot(B,n),dot(C,n)
    H=(g*l+e*k-2*f*m)/(2*(e*g-f*f))
    kap=abs(H)+np.sqrt(np.maximum(0,H*H-(l*k-m*m)/(e*g-f*f)))
    gg=parent.original.geometry(j,t,u)[0]
    T=np.linalg.cholesky(gg)
    a=V/T[...,0,0,None]
    b=(U-T[...,1,0,None]*a)/T[...,1,1,None]
    E,G,F=dot(a,a)-1,dot(b,b)-1,dot(a,b)
    eps=(abs(E+G)+np.hypot(E-G,2*F))/2
    rho=np.linalg.norm(P[...,:2],axis=-1)
    support=dot(P,n)-.8625*dot(P[...,:2],n[...,:2])/rho
    return eps,kap,np.linalg.norm(P,axis=-1),support,rho


def observe(p,n,nu,phases):
    peak=K=D=0.;W=rho=np.inf
    by_chart=[]
    for j in range(6):
        t=np.unique(np.r_[0.,1.,(np.arange(n)+.318)/n,np.linspace(0,.10,31),
                          np.linspace(.90,1,31)]);u=2*np.pi*(np.arange(nu)+.637)/nu
        rr=[]
        for h in np.linspace(0,np.pi/3,phases):
            ep,ka,norm,sp,r=grid(p,j,t,u,h)
            q=np.unravel_index(np.argmax(ep),ep.shape)
            rr.append([float(ep[q]),float(max(ka.ravel())),float(h),float(t[q[0]]),float(u[q[1]])])
            D=max(D,2*float(max(norm.ravel())))
            W=min(W,float(min(sp.ravel())));rho=min(rho,float(min(r.ravel())))
        by_chart.append(max(rr,key=lambda a:a[0]))
        peak=max(peak,max(x[0] for x in rr));K=max(K,max(x[1] for x in rr))
    return dict(physical=p.physical_id,descriptor=p.descriptor,gram_peak=peak,principal_peak=K,
                twice_max_norm=D,support_min=W,rho_min=rho,chart_spectral_peaks=by_chart)


if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('shoulder',type=Path);a.add_argument('--echo',type=float,nargs=2,default=(.5,.5))
    a.add_argument('--spread',type=float,default=.42)
    a.add_argument('--flip',type=int,default=-1);a.add_argument('--grid',type=int,nargs=3,default=(35,69,3))
    o=a.parse_args()
    p=Outer(o.shoulder,*o.echo,flip=o.flip,spread=o.spread)
    for r,u in [(1.,.3),(1.004,2.5),(1.019,5.1),(1.02,0.)]:
        actual=p.developed([r],[u])[:,0,0]
        if np.max(abs(actual-p.phys.roll.jets(r,u)))>3e-12:raise ValueError('independent developed six-jet check')
    print(json.dumps(observe(p,*o.grid)),flush=True)
