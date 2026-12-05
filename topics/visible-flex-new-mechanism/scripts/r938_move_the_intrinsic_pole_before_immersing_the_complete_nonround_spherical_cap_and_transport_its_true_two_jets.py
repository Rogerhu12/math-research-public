"""An intrinsic change of spherical pole precedes the nonround immersion and its ambient pose."""
from fractions import Fraction as Q
import numpy as np
from flint import arb
from scipy.special import ellipeinc

import r938_test_both_true_conormals_at_every_registered_early_wide_rim_mark_with_a_penalized_annular_distance as ends
import r938_keep_both_hard_donors_inside_a_global_diameter_bound_and_correct_the_true_curvature_on_local_material_patches as sphere
import r938_transport_only_the_true_marked_polar_donor_difference_and_fit_the_radial_conformal_factor_of_the_resulting_annulus as patch

a = ends.a


def scalar(v, f, fp, fpp):
    return np.stack((f,fp*v[1],fp*v[2],fp*v[3]+fpp*v[1]**2,
                     fp*v[4]+fpp*v[1]*v[2],fp*v[5]+fpp*v[2]**2))


def product(v,w):
    return np.stack((v[0]*w[0],v[1]*w[0]+v[0]*w[1],v[2]*w[0]+v[0]*w[2],
            v[3]*w[0]+2*v[1]*w[1]+v[0]*w[3],
            v[4]*w[0]+v[1]*w[2]+v[2]*w[1]+v[0]*w[4],
            v[5]*w[0]+2*v[2]*w[2]+v[0]*w[5]))


def sin(v):
    return scalar(v,np.sin(v[0]),np.cos(v[0]),-np.sin(v[0]))


def cos(v):
    return scalar(v,np.cos(v[0]),-np.sin(v[0]),-np.cos(v[0]))


def inverse(v):
    return scalar(v,1/v[0],-1/v[0]**2,2/v[0]**3)


def multiply(v,V):
    return np.stack([product(v,K) for K in np.moveaxis(V,-1,0)],axis=-1)


def rotation(c,s,axis):
    if axis==0:return np.array([[1.,0.,0.],[0.,c,-s],[0.,s,c]])
    return np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])


class Cap:
    def __init__(self,cap,shift,pose,section,eta,yaw,dz):
        self.S,self.H,self.cut,self.h,axis,_=cap
        self.axis=int(axis);self.shift=np.asarray(shift);self.pose=np.asarray(pose)
        self.eta,self.yaw,self.dz=map(float,(eta,yaw,dz));self.section=section
        se,ce=np.sin(self.eta),np.cos(self.eta);S,h=self.S,self.h
        self.polar=np.array([0.,S*ellipeinc(self.eta,h*h),S*h*ce])
        self.local=rotation(np.sqrt(1-(h*se)**2),h*se,0)
        theta=self.axis*np.pi/2+self.yaw
        self.local=rotation(np.cos(theta),np.sin(theta),2)@self.local
        self.original=rotation(np.cos(pose[0]),np.sin(pose[0]),2)
        self.world=section.rotation@self.original@self.local
        pole=self.original@(np.array([0.,0.,self.H])+self.shift)+self.pose[1:4]
        self.final=section.rotation@pole+section.translation+np.array([0.,0.,self.dz])

    def evaluate(self,theta,u):
        S,h=self.S,self.h
        v=u.copy();v[0]-=self.axis*np.pi/2+self.yaw
        st,ct=sin(theta),cos(theta)
        X=product(st,cos(v));y0=product(st,sin(v))
        ce,se=np.cos(self.eta),np.sin(self.eta)
        Y=ce*y0+se*ct;Z=ce*ct-se*y0;y=Y[0]
        if np.min(Z[0])<=0:raise ValueError('The cap leaves the positive longitude chart')
        b=np.sqrt(1-y*y);d=np.sqrt(1-h*h*y*y)
        B=scalar(Y,b,-y/b,-1/b**3)
        w=product(X,inverse(Z));k=w[0]
        w=scalar(w,np.arctan(k),1/(1+k*k),-2*k/(1+k*k)**2)/h
        A=scalar(Y,ellipeinc(np.arcsin(y),h*h),d/b,(1-h*h)*y/(d*b**3))
        V=S*np.stack((h*product(B,sin(w)),A,h*product(B,cos(w))),axis=-1)
        V[0]-=self.polar;V=V@self.world.T;V[0]+=self.final
        N=np.stack((d*np.sin(w[0]),h*y,d*np.cos(w[0])),axis=-1)@self.world.T
        return V,N

    def collar(self,s,u,L,beta,sample):
        tau,d,dd=patch.cap_sample(s,L,*sample)
        theta=np.zeros((6,)+s.shape);theta[0]=self.cut+(1-tau)/self.S
        theta[1]=-d/self.S;theta[3]=-dd/self.S
        v=np.zeros_like(theta);v[0]=u+beta;v[2]=1
        return self.evaluate(theta,v)[0]

    def samples(self,t,u):
        th=np.zeros((6,)+t.shape);v=np.zeros_like(th)
        th[0]=t;th[1]=1;v[0]=u;v[2]=1
        V,N=self.evaluate(th,v)
        return V,N


class Exact:
    def __init__(self,port):
        self.port=port
        self.S,self.h=map(lambda z:a(float(z)),(port.S,port.h))
        self.s,self.c=a(port.eta).sin(),a(port.eta).cos()
        self.sn,self.cn=self.h*self.s,(1-(self.h*self.s)**2).sqrt()
        self.beta=a(port.yaw)+port.axis*arb.pi()/2
        self.sy,self.cy=self.beta.sin(),self.beta.cos()
        self.polar=[arb(0),self.S*ends.gate.ell_integral(self.s,self.h),self.S*self.h*self.c]
        self.pc,self.ps=a(float(port.pose[0])).cos(),a(float(port.pose[0])).sin()
        rr,tt=port.section.strict_rigid()
        self.R=[[a(v) for v in row] for row in rr];self.tr=[a(v) for v in tt]
        hx,hy,hz=map(lambda z:a(float(z)),port.shift)
        p=[self.pc*hx-self.ps*hy,self.ps*hx+self.pc*hy,a(float(port.H))+hz]
        p=[v+a(float(w)) for v,w in zip(p,port.pose[1:4])]
        self.final=[ends.dot(row,p)+dd for row,dd in zip(self.R,self.tr)];self.final[2]+=a(port.dz)

    def point(self,t,u):
        u=u-self.beta;st,ct=t.sin(),t.cos()
        x=st*u.cos();v=st*u.sin()
        y=self.c*v+self.s*ct;z=self.c*ct-self.s*v
        if not z>0:raise ValueError('Bad cap longitude in directed section')
        b=(1-y*y).sqrt();w=(x/z).atan()/self.h
        raw=[self.S*self.h*b*w.sin(),self.S*ends.gate.ell_integral(y,self.h),self.S*self.h*b*w.cos()]
        x,y,z=[v-p for v,p in zip(raw,self.polar)]
        y,z=self.cn*y-self.sn*z,self.sn*y+self.cn*z
        x,y=self.cy*x-self.sy*y,self.sy*x+self.cy*y
        vec=[self.pc*x-self.ps*y,self.ps*x+self.pc*y,z]
        return [ends.dot(row,vec)+p for row,p in zip(self.R,self.final)]

    def mean(self,limit,count=256):
        h,S=self.h,self.S;th=a(float(self.port.cut))
        st,ct=th.sin(),th.cos()
        q=arb(0);half=arb.pi()/count
        for j in range(count):
            u=2*j*arb.pi()/count-self.beta+(-half).union(half)
            su,cu=u.sin(),u.cos();xx=st*cu
            y=self.c*st*su+self.s*ct;z=self.c*ct-self.s*st*su
            b=(1-y*y).sqrt();d=(1-h*h*y*y).sqrt()
            # Divide the material angular velocity by sin(t) on the source sphere.
            east=(-su*z+self.s*cu*xx)/b;north=self.c*cu/b
            q+=d/(S*h*b)*east**2+h*b/(S*d)*north**2
        t=a(limit)+abs(a(self.port.eta))
        capr=S*h*t.cos()/(1-h*h*t.sin()**2).sqrt()
        return -S*st*q/count,capr

    def bound(self,cut,center,limit,depth):
        S=self.S;cut=a(cut);C=[a(float(v)) for v in center];limit=a(float(limit))
        angle=abs(a(self.port.eta))+cut
        if not (angle<arb.pi()/2 and angle<arb.pi()*self.h):
            return dict(strict=False,reason='longitude domain')
        stack=[(i,j,0) for i in range(4) for j in range(12)]
        peak=arb(0);leaves=0
        while stack:
            i,j,k=stack.pop();m=4*2**k;n=12*2**k
            q=self.point(cut*a(Q(2*i+1,2*m)),(2*j+1)*arb.pi()/n)
            d=ends.norm([v-c for v,c in zip(q,C)])
            if d.lower()>limit:return dict(strict=False,reason='point outside identity ball',lower=str(d.lower()))
            side=S*cut/(2*m)+S*(cut*a(Q(i+1,m))).sin()*arb.pi()/n
            up=(d+side).upper()
            if up<limit:
                peak=max(peak,up);leaves+=1
            elif k<depth:
                stack.extend((2*i+r,2*j+s,k+1) for r in (0,1) for s in (0,1))
            else:return dict(strict=False,reason='unresolved boundary cell',upper=str(up))
        return dict(strict=True,radius_upper=str(peak),leaves=leaves)


def narrow_gate(s,L,edges):
    v,v1,v2=patch.transition(s,edges[0]*L,edges[1]*L)
    V=np.zeros((6,)+s.shape);V[0]=v;V[1]=v1;V[3]=v2
    return V


def guide(W,s,u,L,marks,amount):
    if amount==0:return W
    # Both directions use the already sampled supporting ball. The two smooth
    # nonnegative angular weights sum to at most 0.95 at their maximum strength.
    t=np.clip((s/L-.075)/.84,0.,1.);f=t*(1-t)
    tau=np.zeros((6,)+s.shape);tau[0]=64*f**3
    tau[1]=192*f**2*(1-2*t)/(.84*L)
    tau[3]=384*f*((1-2*t)**2-f)/(.84*L)**2
    out=W.copy()
    for angle,point,share in marks:
        z=np.cos(u-angle);v=np.zeros_like(tau)
        v[0]=(1+z)**2/4;v[2]=-(1+z)*np.sin(u-angle)/2
        v[5]=(np.sin(u-angle)**2-(1+z)*z)/2
        w=product(tau,v)*(amount*share)
        D=-W.copy();D[0]+=point
        out+=multiply(w,D)
    return out


def field(W,s,u,L,beta,old,new,scope,shell,marks,amount):
    X0=old.collar(s,u,L,beta,scope['sample'])
    X1=new.collar(s,u,L,beta,scope['sample'])
    move=narrow_gate(s,L,scope['span'])
    moved=shell.field(W+multiply(move,X1-X0))
    moved=guide(moved,s,u,L,marks,amount)
    collar=narrow_gate(s,L,scope['end_jet'])
    # The analytic donor is inside the identity ball throughout this short
    # open collar, which is verified before admitting the physical candidate.
    return moved+multiply(collar,X1-moved)
