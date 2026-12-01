"""Full b11c physical family with a co-rotating R451 shoulder and four separately registered original marked disks."""
import argparse
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import numpy as np


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


B=load('3f95_strong_waist_positive_normal_closed_positions')
C,E,P,S,W=B.C,B.E,B.P,B.S,B.W
R0,rb,flat,rf=B.R0,B.rb,B.flat,B.rf
rc=1.01
inner=.0031
outer=.0063
original_mark=P.M.MarkedCollar()


def rotation(h):
    co,si=np.cos(h),np.sin(h)
    return np.array([[co,-si,0.],[si,co,0.],[0.,0.,1.]])


def frame(z):
    a,b=z[1,0,0],z[2,0,0]/rc
    A=np.column_stack((a,b,np.cross(a,b)))
    if np.max(abs(A.T@A-np.eye(3)))>4e-12:raise ArithmeticError('marked disk tangent frame')
    return A


def cutoff(r,u,angle):
    rr=r[:,None];du=u[None,:]-angle
    q=(rr-rc)**2+4*rr*rc*np.sin(du/2)**2
    rad=np.sqrt(q);z=np.clip((rad-inner)/(outer-inner),0,1)
    w=1-z**3*(10-15*z+6*z*z)
    wd=-30*z**2*(1-z)**2/(outer-inner)
    wdd=-60*z*(1-z)*(1-2*z)/(outer-inner)**2
    safe=np.maximum(rad,inner)
    vr=(rr-rc*np.cos(du))/safe
    vu=rr*rc*np.sin(du)/safe
    drr=(1-vr*vr)/safe;dru=(rc*np.sin(du)-vr*vu)/safe;duu=(rr*rc*np.cos(du)-vu*vu)/safe
    return np.stack((w,wd*vr,wd*vu,wdd*vr**2+wd*drr,wdd*vr*vu+wd*dru,wdd*vu**2+wd*duu))


class Motion:
    def __init__(self,h):
        self.h=h;self.base=B.state(h);self.Q=rotation(h)
    def shoulder(self,r,u,upper):
        return self.base.shoulder(r,u-self.h,upper)@self.Q.T
    def plain(self,r,u,upper):
        return np.stack(self.base.six(r,u-self.h,0.,upper,False))@self.Q.T
    @lru_cache(maxsize=8)
    def register(self,upper,i):
        angle=i*2*np.pi/3
        src=np.stack(original_mark.six([rc],[angle],0.,upper,False))
        tgt=self.plain(np.array([rc]),np.array([angle]),upper)
        mat=frame(tgt)@frame(src).T
        return mat,src[0,0,0],tgt[0,0,0]
    def six(self,r,u,unused,upper,mark):
        r=np.atleast_1d(r);u=np.atleast_1d(u);z=self.plain(r,u,upper)
        if not mark:return z
        ii=np.flatnonzero(abs(r-rc)<outer+2e-15)
        if not len(ii):return z
        for i in range(3 if upper else 1):
            angle=i*2*np.pi/3
            jj=np.flatnonzero(abs(np.angle(np.exp(1j*(u-angle))))<.0064)
            if not len(jj):continue
            mat,src,tgt=self.register(upper,i)
            ref=np.stack(original_mark.six(r[ii],u[jj],0.,upper,True))
            ref[0]-=src;ref=ref@mat.T;ref[0]+=tgt
            reg=(slice(None),ii[:,None],jj[None,:],slice(None))
            z[reg]+=E.scalar_times(ref-z[reg],cutoff(r[ii],u[jj],angle))
        return z


@lru_cache(maxsize=64)
def motion(h):return Motion(float(h))


class Parent(B.Parent):
    def __init__(self,exterior):
        super().__init__(exterior)
        self.identity.update(registration='R_h X_f(r,u-h); four actual planar-center tangent-frame matches',
                             registration_radii=['31/10000','63/10000'],registration_source=C.sha(__file__))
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
                actual=motion(h).shoulder(ar,u,upper)
            else:
                actual=np.stack(motion(h).six(ar,u,0.,upper,False))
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
                vals=(motion(h).shoulder(r[ix],u,upper) if shoulder else
                      np.stack(motion(h).six(np.clip(r[ix],1,R0),u,0.,upper,True)))
                out[:,ix]=S.apply_radial(vals,rx[ix],rxx[ix])
        outer=j in (0,1,4,5)
        rr=r-self.rb if outer else 1.-r
        take=(rr>=0)&(rr<(.335 if outer else .179))
        if j in (1,4):take&=r>self.rb+3e-15
        if np.any(take):
            d=self.correction(r[take],u,h,upper,outer)
            out[:,take]+=S.apply_radial(d,rx[take],rxx[take])
        return out


class Family(B.Family):
    def __init__(self,exterior,archive):
        self.base=Parent(exterior)
        with np.load(archive,allow_pickle=False) as z:
            if (str(z['parent'])!=self.base.physical or str(z['g'])!=self.base.original.metric_id or
                str(z['source'])!=C.sha(W.__file__)):raise ValueError('different actual co-rotating parent, target or producer')
            self.co=z['c'];self.ns=int(z['spans']);self.modes=int(z['modes'])
        self.arc=W.Through(self.base,0.);self.spl=W.bspline(self.arc.length,self.ns)
        self.original=self.base.original;self.m=self.base.m;self.rb=self.base.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        self.identity=dict(parent=self.base.identity,archive=C.sha(archive),source=C.sha(__file__),g=self.original.metric_id,
                           time_interpolation='co-rotating Cartesian-Fourier amplitudes joined by exact quintic smoothstep')
        self.physical=S.identity(self.identity)
        self.body=np.stack([self.change(row,h) for row,h in zip(self.co,np.linspace(0,np.pi/3,len(self.co)))])
    def change(self,row,h):
        k=np.arange(1,self.modes+1);a=row.reshape(self.ns-1,2*self.modes+1,3)@rotation(h)
        c,s=np.cos(k*h)[None,:,None],np.sin(k*h)[None,:,None]
        p=a[:,1:self.modes+1].copy();q=a[:,self.modes+1:].copy()
        a[:,1:self.modes+1]=p*c+q*s;a[:,self.modes+1:]=q*c-p*s
        return a.reshape(row.shape)
    @lru_cache(maxsize=64)
    def at(self,h):
        t=np.clip(h/(np.pi/3),0,1)*(len(self.co)-1);i=min(int(t),len(self.co)-2);v=t-i
        v=v**3*(10-15*v+6*v*v)
        return self.change((1-v)*self.body[i]+v*self.body[i+1],-h)


def load_family(exterior=None,archive=None):
    return Parent(exterior) if archive is None else Family(exterior,archive)


def marks(parent):
    rows=[]
    r=rc+np.array([-.0058,-.0045,-.0035,-.0025,0.,.0025,.0035,.0045,.0058])
    u=np.array([-.0057,-.0043,-.002,0.,.0017,.0039,.0057])
    for h in np.linspace(0,np.pi/3,7):
        best=0.;chord=[]
        for j in (1,4):
            upper=j==1;step=-flat if upper else flat
            x=(r-(rf if upper else 1))/step
            for i in range(3 if upper else 1):
                angle=2*np.pi*i/3;z=parent.six(j,x,u+angle,h)
                g=parent.original.geometry(j,x,u+angle)[0];jac=np.moveaxis(z[1:3],0,-2)
                inv=np.linalg.inv(np.linalg.cholesky(g))
                best=max(best,float(np.max(abs(np.linalg.eigvalsh(inv@(jac@jac.swapaxes(-1,-2))@inv.swapaxes(-1,-2)-np.eye(2))))))
                chord.append(z[0,4,3].tolist())
        rows.append(dict(h=float(h),mark_spectrum=best,centers=chord))
    return rows


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--exterior',type=Path);a.add_argument('--out',type=Path)
    a.add_argument('--fixture',action='store_true');a.add_argument('--steps',type=int,default=9)
    v=a.parse_args();parent=Parent(v.exterior)
    if v.fixture:
        print(json.dumps(dict(stage='spun-four-registration-fixture',marks=marks(parent),joins=C.H.H.checks(parent))),flush=True)
    else:
        C.complete(parent,53,127,11)
        W.fit(parent,v.out,32,13,5,v.steps)
        final=Family(v.exterior,v.out);C.complete(final,75,161,15)
        print(json.dumps(dict(stage='spun-four-registration-final',identity=final.identity,physical=final.physical,
                              material=W.material(*W.witnesses(final)),marks=marks(final))),flush=True)
