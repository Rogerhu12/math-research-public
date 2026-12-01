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
outer=.0099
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
    rad=np.sqrt(q);safe=np.maximum(rad,inner);span=1/inner-1/outer
    z=np.clip((1/inner-1/safe)/span,0,1)
    w=1-z**3*(10-15*z+6*z*z)
    zd=1/(span*safe**2);zdd=-2*zd/safe
    wz=-30*z**2*(1-z)**2
    wd=wz*zd
    wdd=-60*z*(1-z)*(1-2*z)*zd**2+wz*zdd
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
            jj=np.flatnonzero(abs(np.angle(np.exp(1j*(u-angle))))<.0101)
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
                             registration_radii=['31/10000','99/10000'],registration_source=C.sha(__file__))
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


def opening(t,L):
    t=np.clip(np.asarray(t),0,1)
    return np.stack((1-2*t**3*(10-15*t+6*t*t),-60*t*t*(1-t)**2/L,-120*t*(1-t)*(1-2*t)/L**2))


def opening_jet(parent,arc,j,x):
    x=np.asarray(x);z=np.zeros((3,len(x)))
    if j in (2,3):
        # The two original inner charts have opposite speed derivatives at their
        # equator.  Use the original C² world axial height, not a piecewise affine chart speed.
        _,z0,_,_,_,zp,_,_,_,zpp,*_=parent.original.old._data(j,x)
        height=parent.e.collar.height
        t=(1-z0/height)/2
        B=opening(t,1.);tp=-zp/(2*height);tpp=-zpp/(2*height)
        return np.stack((B[0],B[1]*tp,B[2]*tp**2+B[1]*tpp))
    q,mask=arc.half.scalar(j,x)
    z[0]=1 if j<3 else -1
    if np.any(mask):
        q=q[mask] if j<3 else arc.length-q[mask]
        g,G,_=parent.original.geometry(j,x[mask],np.array([.117]))
        ds=-np.sqrt(g[:,0,0,0]);dss=ds*G[:,0,0,0]
        A=opening(q/arc.length,arc.length)
        z[:,mask]=np.stack((A[0],A[1]*ds,A[2]*ds**2+A[1]*dss))
    return z


class ReleasedFamily(Family):
    def __init__(self,exterior,archive):
        self.base=Parent(exterior)
        with np.load(archive,allow_pickle=False) as z:
            if (str(z['parent'])!=self.base.physical or str(z['g'])!=self.base.original.metric_id or
                str(z['source'])!=C.sha(__file__)):raise ValueError('released opening parent or metric')
            arr=z['c'];self.co=arr[:,:-1];self.pose=arr[:,-1];self.ns=int(z['spans']);self.modes=int(z['modes'])
        self.arc=W.Through(self.base,0.);self.spl=W.bspline(self.arc.length,self.ns)
        self.original=self.base.original;self.m=self.base.m;self.rb=self.base.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        self.identity=dict(parent=self.base.identity,archive=C.sha(archive),source=C.sha(__file__),g=self.original.metric_id,
                           pose='opposite entire rim XYZ translations with a single smooth scalar on each returning wall')
        self.physical=S.identity(self.identity)
        self.body=np.stack([self.change(c,h) for c,h in zip(self.co,np.linspace(0,np.pi/3,len(arr)))])
        self.localpose=np.stack([p@rotation(h) for p,h in zip(self.pose,np.linspace(0,np.pi/3,len(arr)))])
    def six(self,j,x,u,h=0.):
        z=super().six(j,x,u,h)
        t=np.clip(h/(np.pi/3),0,1)*(len(self.co)-1);i=min(int(t),len(self.co)-2);v=t-i
        v=v**3*(10-15*v+6*v*v)
        pose=((1-v)*self.localpose[i]+v*self.localpose[i+1])@rotation(h).T
        f=opening_jet(self.base,self.arc,j,x)
        for ix,k in ((0,0),(1,1),(3,2)):z[ix]+=f[k,:,None,None]*pose[None,None,:]
        return z


def load_family(exterior=None,archive=None):
    return Parent(exterior) if archive is None else ReleasedFamily(exterior,archive)


def solve(parent,out,ns,mode,nphase,steps):
    from scipy.linalg import cho_factor,cho_solve
    from scipy.optimize import linprog
    anchors=W.witnesses(parent);initial_mat=W.material(*anchors)
    coeffs=[]
    for itime,t in enumerate(np.linspace(0,1,nphase)):
        arc=W.Through(parent,t);L=arc.length
        def build(n,k,dr,du):
            s=np.unique(np.r_[0.,L/2,L,arc.half.mid,L-arc.half.mid,L*(np.arange(n)+dr)/n])
            u=2*np.pi*(np.arange(k)+du)/k;g=W.O.B.Grid(arc,s,u,ns,mode)
            B=opening(s/L,L)
            for i,(q,a) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                g.A[i]=np.column_stack((g.A[i],np.repeat(B[q] if a==0 else np.zeros_like(s),len(u))))
            return g
        grids=[build(n,k,dr,du) for n,k,dr,du in ((64,85,.19,.43),(70,94,.66,.23),(79,103,.41,.77))]
        test=build(91,137,.736,.891)
        def score(z,gs):
            a=[g.values(z) for g in gs]
            return np.max([[x['gram'],x['curvature'],x['positive_K_cone_debt']] for x in a],axis=0)
        g=grids[0];c=np.zeros((len(g.A[0].T),3));i0=score(c,grids);current=i0.copy()
        Kcap=max(i0[1]+.0001,2.703);cone=i0[2]+.0001
        _,ds,du,dss,dsu,duu=g.A;f=g.f[:,None]
        h=(ds.T@ds+(du/f).T@(du/f)+dss.T@dss+2*(dsu/f).T@(dsu/f)+(duu/f**2).T@(duu/f**2))/len(f)
        h.flat[::len(h)+1]+=1e-7
        chol=cho_factor(h);fvec=W.fvectors(2*np.pi*np.arange(6)/6,mode)[0]
        eq=np.einsum('i,uj->uij',W.bspline(L,ns)(L/2),fvec).reshape(6,-1);eq=np.column_stack((eq,np.zeros(6)))
        # Eight extra material marks move with the two opposite rim translations.
        cap=max(.00005,(initial_mat-.1853)/2)
        print(json.dumps(dict(stage='released-opening-start',t=t,physical=parent.physical,fit=current.tolist(),independent=score(c,[test]).tolist(),Kcap=Kcap,cone=cone)),flush=True)
        for it in range(steps):
            contacts=[W.O.N.contacts(g,c,15+2*(it%3)) for g in grids];rows=[];vals=[];coef=[]
            for q in contacts:
                for k,(jac,val) in enumerate(q):
                    scale=(current[0],.06,.075)[k]
                    intercept=(val if k==0 else val+2.59-Kcap if k==1 else val-cone)/scale
                    rows.extend(jac/scale);vals.extend(intercept);coef.extend([float(k==0)]*len(val))
            if itime in (0,nphase-1):
                pr=np.vstack((eq,np.eye(1,len(c),len(c)-1)))
                for v0 in pr:
                    for d in np.eye(3):
                        for sign in (-1.,1.):
                            jac=sign*v0[:,None]*d
                            rows.append(jac/cap);vals.append(np.sum(jac*c)/cap-1/np.sqrt(3));coef.append(0.)
            rows=np.array(rows);vals=np.array(vals);coef=np.array(coef)
            rays=cho_solve(chol,rows.transpose(1,0,2).reshape(len(h),-1)).reshape(len(h),len(rows),3).transpose(1,0,2)
            rn=np.maximum(1e-15,np.sqrt(np.maximum(0,np.einsum('ijk,ijk->i',rays,rows))));rays/=rn[:,None,None]
            basis=rays.reshape(len(rows),-1);dual=rows.reshape(len(rows),-1)@basis.T
            scales=np.maximum(1e-9,np.max(abs(dual),axis=0));basis/=scales[:,None];dual/=scales
            n=len(rows);selected=[]
            for trust in (2.,8.):
                A=np.vstack((np.c_[dual,-dual,-coef],np.r_[np.ones(2*n),0.]));bb=np.r_[-vals,trust]
                result=linprog(np.r_[np.zeros(2*n),1.],A_ub=A,b_ub=bb,bounds=[(0,None)]*(2*n)+[(0,None)],method='highs')
                if not result.success:continue
                d=((result.x[:n]-result.x[n:2*n])@basis).reshape(c.shape)
                for a in (1.,.55,.24,.09,.035,.012):
                    q=c+a*d;s=score(q,grids)
                    if s[0]>=current[0]*(1-2e-7) or s[1]>Kcap or s[2]>cone:continue
                    if itime in (0,nphase-1) and max(np.max(np.linalg.norm(eq@q,axis=1)),np.linalg.norm(q[-1]))>cap:continue
                    selected.append((s[0],s[2],q,s,a,trust))
            if not selected:break
            _,_,c,current,a,trust=min(selected,key=lambda x:x[:2])
            print(json.dumps(dict(stage='released-opening-accepted',t=t,step=it+1,alpha=a,trust=trust,pose=c[-1].tolist(),fit=current.tolist())),flush=True)
        coeffs.append(c)
        print(json.dumps(dict(stage='released-opening-observer',t=t,score=score(c,[test]).tolist(),pose=c[-1].tolist())),flush=True)
    np.savez_compressed(out,c=np.stack(coeffs),parent=parent.physical,g=parent.original.metric_id,
                        source=C.sha(__file__),spans=ns,modes=mode)


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--exterior',type=Path);a.add_argument('--out',type=Path)
    a.add_argument('--fixture',action='store_true');a.add_argument('--steps',type=int,default=9)
    v=a.parse_args();parent=Parent(v.exterior)
    if v.fixture:
        print(json.dumps(dict(stage='reciprocal-four-registration-fixture',marks=marks(parent),joins=C.H.H.checks(parent))),flush=True)
    else:
        solve(parent,v.out,26,10,5,v.steps)
        final=load_family(v.exterior,v.out)
        C.complete(final,85,185,17)
        print(json.dumps(dict(stage='released-opening-terminal',identity=final.identity,physical=final.physical,
                              material=W.material(*W.witnesses(final)),marks=marks(final))),flush=True)
