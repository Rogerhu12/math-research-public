"""Compute full material disks on the actual two-body rolling receiver, including its three-dimensional fillet."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.special import ellipeinc
from scipy.interpolate import CubicSpline,PchipInterpolator
from scipy.spatial import cKDTree
from contourpy import contour_generator

R=.202
R2=.225
T=1.70
VC=1.03

def unit(v):
    return v/np.maximum(1.e-14,np.linalg.norm(v,axis=-1,keepdims=True))

def norm(v):return np.linalg.norm(v,axis=-1)

def dot(x,y):return np.sum(x*y,axis=-1)

def smooth(t):
    q=np.clip(t,0,1)
    return q**3*(10-15*q+6*q*q)

def smooth_d(t):
    q=np.clip(t,0,1)
    return 30*q*q*(1-q)**2

class Receiver:
    def __init__(self,a,bulge):
        self.a=a;self.bulge=bulge
        self.cx=bulge*(a*np.cos(T/a))
        self.h=bulge*(np.sqrt(1.12**2-(a*np.sin(T/a))**2)-R2)
        self.G0=a*np.sin(VC);self.d=a*np.cos(VC)/np.sqrt(1-self.G0**2)
        self.ztip=ellipeinc(VC,a*a)-self.d*self.G0
        self.spline={}
        for dist in [0.,R]:
            ab=np.r_[np.linspace(0,np.arcsin(self.G0),1801),np.linspace(np.arcsin(self.G0),np.pi/2,901)[1:]]
            b,z=self.profile(ab,dist)
            self.spline[dist]=PchipInterpolator(np.arctan2(z,b),ab)
        self.make_fillet()

    def profile(self,beta,dist):
        b0=np.abs(beta);G=np.sin(b0);H=np.cos(b0)
        v=np.arcsin(np.clip(G/self.a,-1,1))
        b=np.where(G<=self.G0,self.a*np.cos(v),self.d*H)
        z=np.where(G<=self.G0,ellipeinc(v,self.a**2),self.ztip+self.d*G)
        return b+dist*H,np.copysign(z+dist*G,beta)

    def side(self,beta,az,dist):
        b,z=self.profile(beta,dist)
        H=np.cos(beta);G=np.sin(beta);c=np.cos(az);ss=np.sin(az)
        return np.stack([b*c,b*ss,z],axis=-1),np.stack([H*c,H*ss,G],axis=-1)

    def outer(self,u,dist):
        ab=self.spline[dist](np.arctan2(np.abs(u[:,2]),np.hypot(u[:,0],u[:,1])))
        return self.side(np.copysign(ab,u[:,2]),np.arctan2(u[:,1],u[:,0]),dist)

    def dplate(self,x):
        dx=x[:,0]-self.cx;z=x[:,2];dd=np.hypot(dx,z)
        g=np.maximum(0.,1-self.h/np.maximum(dd,1e-20))
        return np.stack([g*dx,x[:,1],g*z],axis=-1)

    def make_fillet(self):
        beta=np.linspace(-np.pi/2,np.pi/2,301);az=np.linspace(-np.pi,np.pi,901)
        b,t=np.meshgrid(beta,az,indexing='ij')
        X,_=self.side(b,t,R)
        d=norm(self.dplate(X.reshape(-1,3))).reshape(b.shape)-(R+R2)
        lines=contour_generator(x=az,y=beta,z=d).lines(0)
        self.nn=None;self.screen=0
        if not lines:return
        curves=[]
        for ln in lines:
            if len(ln)<2:continue
            curves.extend([ln[:-1]+factor*(ln[1:]-ln[:-1]) for factor in [0.,.2,.4,.6,.8]])
        raw=np.concatenate(curves)
        az,beta=raw.T.copy()
        for _ in range(5):
            Y,N1=self.side(beta,az,R)
            delta=self.dplate(Y);g=norm(delta)-(R+R2);N2=unit(delta)
            B=np.hypot(Y[:,0],Y[:,1])
            rate=np.where(np.abs(np.sin(beta))<self.G0,np.cos(beta)/np.maximum(1e-14,self.a*np.sqrt(np.clip(1-(np.sin(beta)/self.a)**2,0,1))),self.d)
            V=(rate+R)[:,None]*np.stack([-np.sin(beta)*np.cos(az),-np.sin(beta)*np.sin(az),np.cos(beta)],axis=-1)
            W=np.stack([-B*np.sin(az),B*np.cos(az),0*B],axis=-1)
            vb=dot(V,N2);wa=dot(W,N2);step=g/(vb*vb+wa*wa+1.e-18)
            beta-=step*vb;az-=step*wa
        Y,N1=self.side(beta,az,R);N2=unit(self.dplate(Y));self.screen=float(np.max(np.abs(norm(self.dplate(Y))-(R+R2))))
        frac=np.linspace(0,1,101)[None,:,None]
        nn=unit((1-frac)*N1[:,None,:]+frac*N2[:,None,:]);xx=Y[:,None,:]-R*nn
        self.x=xx.reshape(-1,3);self.n=nn.reshape(-1,3);self.nn=cKDTree(unit(self.x))
    
    def surface(self,u):
        base,n=self.outer(u,0.)
        center=base+R*n
        keep=norm(self.dplate(center))>=R+R2-1e-12
        if keep.all():return base,n,0
        sub=u[~keep];L=np.zeros(len(sub));U=np.full(len(sub),4.)
        for _ in range(35):
            m=(L+U)/2;yes=norm(self.dplate(m[:,None]*sub))<R2
            L=np.where(yes,m,L);U=np.where(yes,U,m)
        x=(L+U)[:,None]*sub/2;nn=unit(self.dplate(x))
        y=x+R*nn;ref,_=self.outer(unit(y),R)
        cap=norm(y)>=norm(ref)-1e-12
        if (~cap).any():
            if self.nn is None: raise RuntimeError('missing active fillet')
            uf=sub[~cap];ds,k=self.nn.query(uf,k=10)
            weight=1/(ds**4+1.e-24);weight/=weight.sum(1)[:,None]
            ns=self.n[k]
            den=(uf[:,None,:]*ns).sum(-1)
            rad=((dot(ns,self.x[k])/den)*weight).sum(1)
            x[~cap]=rad[:,None]*uf
            nn[~cap]=unit((ns*weight[:,:,None]).sum(1))
        base[~keep]=x;n[~keep]=nn
        return base,n,int((~cap).sum())

class Disk:
    def __init__(self,source,j,receiver):
        self.obj=receiver
        self.data={}
        self.n=len(source[str(j)+'_X'])
        th=np.linspace(0,2*np.pi,self.n+1)
        for key in ('X','Xu','Xuu'):
            v=source[str(j)+'_'+key]
            self.data[key]=CubicSpline(th,np.r_[v,v[:1]],axis=0,bc_type='periodic')
        original=source['0_X']
        l=np.arccos(np.clip(-original[:,0]/norm(original),-1,1))
        self.l=CubicSpline(th,np.r_[l,l[:1]],bc_type='periodic')
        v=source[str(j)+'_X']
        ang=np.unwrap(np.arctan2(v[:,2],v[:,1]))
        ang-=2*np.pi*round(ang[0]/(2*np.pi))
        self.angle_min=float(np.min(np.diff(np.r_[ang,ang[0]+2*np.pi]))*self.n/(2*np.pi))
        if self.angle_min<=0:raise ValueError('nonmonotone spherical angle '+str(self.angle_min))
        alpha=np.r_[ang,ang[0]+2*np.pi]
        shift=alpha-th;shift[-1]=shift[0]
        self.shift=CubicSpline(th,shift,bc_type='periodic')
        bv=np.arccos(np.clip(-v[:,0]/norm(v),-1,1))
        self.beta=CubicSpline(alpha,np.r_[bv,bv[:1]],bc_type='periodic')
        self.b0=.9*float(np.min(bv))

    def coords(self,r,t,w):
        k=smooth((r-.13)/.64)
        aa=t+k*self.shift(t)
        bb=r*((1-k)*self.b0+k*self.beta(aa))
        ray=np.stack([-np.cos(bb),np.sin(bb)*np.cos(aa),np.sin(bb)*np.sin(aa)],axis=-1)
        X=self.data['X'](t);U=self.data['Xu'](t);UU=self.data['Xuu'](t);L=self.l(t)
        d=(1-r)*L
        Taylor=X+d[:,None]*U+(d*d/2)[:,None]*UU
        edge=smooth((r-1+w)/w)
        return unit((1-edge[:,None])*ray+edge[:,None]*unit(Taylor)),Taylor,edge

    def evaluate(self,r,t,w):
        u,T,e=self.coords(r,t,w)
        Y,n,fil=self.obj.surface(u)
        X=(1-e[:,None])*Y+e[:,None]*T
        du=2e-6
        tangents=[]
        for i in range(2):
            r0=r-du if i==0 else r;r1=r+du if i==0 else r
            t0=t-du if i==1 else t;t1=t+du if i==1 else t
            up,Tp,_=self.coords(r1,t1,w);um,Tm,_=self.coords(r0,t0,w)
            da=(up-um)/(2*du);dt=(Tp-Tm)/(2*du)
            yr=norm(Y)[:,None]*(da-(dot(n,da)/dot(n,u))[:,None]*u)
            de=smooth_d((r-1+w)/w)/w if i==0 else 0*r
            tangents.append(((1-e)[:,None]*yr+e[:,None]*dt+de[:,None]*(T-Y))/(r[:,None] if i else 1))
        area=np.cross(*tangents);N=-unit(area)
        return X,N,tangents,norm(area),fil

def main():
    source=np.load(next(Path('inputs').rglob('spindle-cauchy.npz')))
    na=int(os.environ.get('ANGLES','192'));nr=int(os.environ.get('RADII','44'))
    rr,tt=np.meshgrid(np.unique(np.r_[.002,(np.arange(nr)+.5)/nr,np.linspace(.98,1,12)]),
                      2*np.pi*(np.arange(na)+.37)/na,indexing='ij')
    r,t=rr.ravel(),tt.ravel()
    out={};track={}
    for j in (0,2,4):
        a=float(np.linspace(1,.66,5)[j])
        receiver=Receiver(a,1.)
        disk=Disk(source,j,receiver);track[j]={}
        for w in [.004,.012,.036]:
            X,N,der,area,fil=disk.evaluate(r,t,w)
            E=dot(der[0],der[0]);F=dot(*der);G=dot(der[1],der[1])
            key=str(w)
            if j==0:
                out[key]=(E.copy(),F.copy(),G.copy(),area.copy())
            E0,F0,G0,A0=out[key]
            d0=E/E0-1;d1=(F-E*F0/E0)/A0;d2=(G-2*F*F0/E0+E*(F0/E0)**2)*E0/(A0*A0)-1
            eig=((d0+d2).__abs__()+np.hypot(d0-d2,2*d1))/2
            sign=dot(N,X)
            arg=int(np.argmin(sign))
            track[j][key]=dict(relative=float(eig.max()),rms=float(np.sqrt(np.mean(d0*d0+2*d1*d1+d2*d2))),
                    min_area=float(area.min()),min_outward=float(sign.min()),worst_sign_at=[float(r[arg]),float(t[arg])],
                    max_raw_center_error=receiver.screen,fillet_points=fil,angle_min=disk.angle_min)
            print('ACTUAL_SPINDLE_CAP_GRID',j,w,json.dumps(track[j][key]),flush=True)
    Path('actual-spindle-cap-grid.json').write_text(json.dumps(track,indent=2))

if __name__=='__main__':main()
