"""R451 nondevelopable moving shoulder and complete six-chart fixed-b11c physical family."""
import argparse
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


W=load('3f95_strong_waist_gentle_cauchy_through_equator')
E,P,C=W.E,W.P,W.C
S=C.H.S
times=P.times
R0=P.R0
rb=1.053
flat=.12
L=.1
rf=1.12
hpoly=Polynomial([0.,0.,0.,.13*L**3])
p=rf**4
v,d,dd=p*rf/3,3*p*L,19.2*p/rf*L**2
c=Polynomial([0.,0.,0.,10*v-4*d+dd/2,-15*v+7*d-dd,6*v-3*d+dd/2])
rho=Polynomial([R0,L])+.5*L*((c.deriv()/L)**2/320000-(hpoly.deriv()/L)**2).integ()
directed=Path(__file__).with_name('3f95_strong_waist_positive_normal_extension.cjs')


class Extended(P.Collar):
    def bare(self,r,u):
        rr,angle=np.meshgrid(np.asarray(r),np.asarray(u),indexing='ij')
        if np.min(rr)<.99999999999998 or np.max(rr)>1.054:
            raise ValueError('R451 planar ruling radius outside [1,1.054]')
        a=angle.copy()
        for _ in range(30):
            beta,bp=self.frame(a,False)
            delta=(rr-R0)*(rr+R0)
            v=delta/(R0+np.sqrt(R0**2+(1+beta**2)*delta))
            den=R0+v*(1-bp+beta**2)
            residual=a+np.arctan2(-beta*v,R0+v)-angle
            if np.max(abs(residual))<9e-15:break
            a-=np.clip(residual*(R0+v*(1+beta**2))/den,-.05,.05)
        else:
            raise ArithmeticError('material inverse failed')
        p,t,tu,e,n,b,la,eu,nu,euu,nuu=self.all_data(a)
        st,ct=np.sin(angle-a),np.cos(angle-a)
        er,et=times(ct,e)+times(st,t),-times(st,e)+times(ct,t)
        gr,gu=b.x*ct+st,rr*(ct-b.x*st)
        cur=la.x/den
        bare=[p+times(v,e-times(b.x,t)),er,times(rr,et),times(cur*gr**2,n),
              et+times(cur*gr*gu,n),-times(rr,er)+times(cur*gu**2,n)]
        def inverse(dx,dy):
            d=(b.x*dx+dy)/den
            return d,dx-v*b.x*d
        ar,vr=inverse(ct,st)
        au,vu=inverse(-rr*st,rr*ct)
        qxx=-R0+v*(2*b.d-1);qxy=v*(b.x-b.dd)
        def second(dx,dy,ai,vi,aj,vj):
            h=ai*aj
            cross=ai*vj+vi*aj
            return inverse(dx-qxx*h-b.x*cross,dy-qxy*h-(1-b.d)*cross)[0]
        arr=second(0.,0.,ar,vr,ar,vr)
        aru=second(-st,ct,ar,vr,au,vu)
        auu=second(-rr*ct,-rr*st,au,vu,au,vu)
        norm=[n,times(ar,nu),times(au,nu),times(ar*ar,nuu)+times(arr,nu),
              times(ar*au,nuu)+times(aru,nu),times(au*au,nuu)+times(auu,nu)]
        return bare,norm

    def shoulder(self,r,u,upper):
        t=(r-R0)/L
        rmap,r1,r2=[rho.deriv(i)(t)/L**i for i in range(3)]
        height=np.stack([hpoly.deriv(i)(t)/L**i for i in range(3)])
        y,n=self.bare(rmap,u)
        position=S.apply_radial(y,r1,r2)+S.multiply(S.apply_radial(n,r1,r2),height)
        position[...,2]*=-1 if upper else 1
        position[0,...,2]+=self.height if upper else -self.height
        return position


@lru_cache(maxsize=96)
def state(h):
    return Extended(float(np.clip(h/(np.pi/3),0,1)))


class Parent:
    def __init__(self,exterior):
        self.e=E.load_family(exterior);self.original=self.e.original;self.m=self.e.m
        self.rf,self.width,self.flat,self.bs=self.e.rf,self.e.width,self.e.flat,self.e.bs
        self.rb=rb
        self.identity=dict(exterior=self.e.identity,radial_root='1053/1000',height='13(r-51/50)^3/100',
                           collar=P.digest(P.__file__),directed=P.digest(directed),source=P.digest(__file__),
                           native_geometry=P.digest(S.__file__),through=P.digest(W.__file__),metric=self.original.metric_id,
                           limits={'outer':[.009,.105,.042,.035,.30],'inner':[.007,.075,.028,.024,.155]})
        self.physical=S.identity(self.identity)

    def correction(self,rr,u,h,upper,outer):
        edge=self.rb if outer else 1.
        direction=1. if outer else -1.
        delta=direction*(rr-edge)
        aa,lin,quad,hold,width=self.identity['limits']['outer' if outer else 'inner']
        a=S.capped(delta,aa)
        ell=S.ratio(S.capped(delta,lin),a,delta<=aa/2)
        q=S.ratio(S.capped(delta,quad),a,delta<=aa/2);q=S.times(q,q)
        one=np.zeros_like(q);one[0]=1
        weights=(one+1.5*ell+.5*q,-2*ell-q,.5*(ell+q))
        z=np.clip((delta-hold)/width,0,1)
        gate=np.stack([1-z**3*(10-15*z+6*z*z),-30*z*z*(1-z)**2/width,-60*z*(1-z)*(1-2*z)/width**2])
        result=0.
        for i,weight in enumerate(weights):
            ar=edge-direction*i*a[0]
            if outer:
                actual=state(h).shoulder(ar,u,upper)
            else:
                actual=np.stack(state(h).six(ar,u,0.,upper,False))
            j=1 if upper else 4
            step=-flat if upper else flat
            xx=(ar-(rf if upper else 1))/step
            if np.any((xx < -2e-14)|(xx > 1+2e-14)):raise ArithmeticError(('R451 extrapolation anchor',ar,xx))
            xx=np.clip(xx,0.,1.)
            parent=S.apply_radial(self.e.exterior(j,xx,u,h),np.full(len(ar),1/step),np.zeros(len(ar)))
            d=actual-parent
            d=S.apply_radial(d,-direction*i*a[1],-direction*i*a[2])
            result+=S.multiply(d,S.times(gate,weight))
        return S.apply_radial(result,np.full(len(rr),direction),np.zeros(len(rr)))

    def six(self,j,x,u,h=0.):
        x=np.asarray(x);u=np.asarray(u);out=self.e.exterior(j,x,u,h).copy()
        r,_,_,_,rx,_,_,_,rxx,*_=self.original.old._data(j,x)
        upper=j<3
        if j in (1,4):
            for shoulder in (False,True):
                ix=(r<=R0+3e-15) if not shoulder else ((r>R0+3e-15)&(r<=self.rb+3e-15))
                if not np.any(ix):continue
                vals=(state(h).shoulder(r[ix],u,upper) if shoulder else
                      np.stack(state(h).six(np.clip(r[ix],1,R0),u,0.,upper,True)))
                out[:,ix]=S.apply_radial(vals,rx[ix],rxx[ix])
        outer=j in (0,1,4,5)
        rr=r-self.rb if outer else 1.-r
        take=(rr>=0)&(rr<(.335 if outer else .179))
        if j in (1,4):take&=r>self.rb+3e-15
        if np.any(take):
            d=self.correction(r[take],u,h,upper,outer)
            out[:,take]+=S.apply_radial(d,rx[take],rxx[take])
        return out


class Family(W.Family):
    def __init__(self,exterior,archive):
        self.base=Parent(exterior)
        with np.load(archive,allow_pickle=False) as z:
            if (str(z['parent'])!=self.base.physical or str(z['g'])!=self.base.original.metric_id or
                    str(z['source'])!=C.sha(W.__file__)):raise ValueError('different actual R451 full parent, target or coefficient producer')
            self.co=z['c'];self.ns=int(z['spans']);self.modes=int(z['modes'])
        self.arc=W.Through(self.base,0.);self.spl=W.bspline(self.arc.length,self.ns)
        self.original=self.base.original;self.m=self.base.m;self.rb=self.base.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        self.identity=dict(parent=self.base.identity,archive=C.sha(archive),source=C.sha(__file__),g=self.original.metric_id,
                           joins='single full outer arclength and reflected world across equator')
        self.physical=S.identity(self.identity)


def load_family(exterior=None,archive=None):
    return Parent(exterior) if archive is None else Family(exterior,archive)


def fixture():
    upper=True;u=np.array([.015,.070,.21,.483,.972,2.34,3.65,4.07])
    rr=np.array([1.02075,1.024,1.036,1.046,1.0527])
    results=[]
    for h in np.linspace(0,np.pi/3,3):
        model=state(h);z=model.shoulder(rr,u,upper);eps=4e-7
        xp=model.shoulder(rr+eps,u,upper);xm=model.shoulder(rr-eps,u,upper)
        yp=model.shoulder(rr,u+eps,upper);ym=model.shoulder(rr,u-eps,upper)
        fd=max(np.max(abs((a[k]-b[k])/(2*eps)-z[i])) for a,b,k,i in
               ((xp,xm,0,1),(xp,xm,1,3),(xp,xm,2,4),(yp,ym,0,2),(yp,ym,1,4),(yp,ym,2,5)))
        raw=model.six([R0],u,0.,True,False);start=model.shoulder(np.array([R0]),u,upper)
        gap=float(np.max(abs(start-np.stack(raw))))
        a,b,C2=z[1],z[2],z[3:];J=np.stack((a,b),axis=-2);I=J@J.swapaxes(-1,-2)
        t=(rr-R0)/L
        g=np.stack((1+(c.deriv()(t)/L)**2/320000,rr**2+9*c(t)**2/320000),axis=-1)
        iv=1/np.sqrt(g[:,None,:]);gram=np.max(abs(np.linalg.eigvalsh(I*iv[...,None]*iv[...,None,:]-np.eye(2))))
        n=np.cross(a,b);n/=np.linalg.norm(n,axis=-1)[...,None];ii=-np.einsum('vijc,ijc->ijv',C2,n)
        ii=ii[...,np.array([[0,1],[1,2]])];chol=np.linalg.inv(np.linalg.cholesky(I))
        k=np.linalg.eigvalsh(chol@ii@chol.swapaxes(-1,-2))
        if fd>2e-5 or gap>5e-12 or gram>9.08e-7 or k.min()<=0:raise ArithmeticError((fd,gap,gram,k.min()))
        results.append(dict(h=float(h),fd=float(fd),seam=gap,gram=float(gram),Kmin=float(k.min()),Kmax=float(k.max())))
    native=Parent(None)
    native_six=[native.six(j,np.array([0.,.019,.33,.8,.957,1.]),u,.27) for j in range(6)]
    if not all(np.all(np.isfinite(v)) for v in native_six):raise ArithmeticError('complete interpolation anchor')
    print(json.dumps(dict(stage='R451-actual-positive-new-surface',values=results)),flush=True)


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--fixture',action='store_true')
    a.add_argument('--exterior',type=Path);a.add_argument('--out',type=Path);a.add_argument('--steps',type=int,default=9)
    v=a.parse_args()
    if v.fixture:fixture()
    else:
        parent=Parent(v.exterior)
        C.complete(parent,43,103,7)
        print(json.dumps(dict(stage='R451-initial-material',material=W.material(*W.witnesses(parent)),physical=parent.physical)),flush=True)
        W.fit(parent,v.out,30,12,5,v.steps)
        final=Family(v.exterior,v.out)
        C.complete(final,75,155,15)
        print(json.dumps(dict(stage='R451-final-complete-walls',physical=final.physical,identity=final.identity,
                              material=W.material(*W.witnesses(final)))),flush=True)
