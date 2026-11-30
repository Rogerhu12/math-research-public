"""A flattened turning band carrying two exactly fixed open material patches."""
import argparse
import json
from math import pi
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.spatial import cKDTree
from scipy.interpolate import BPoly

N=3;K=8;A=.75;C=1.25

def F(v,delta):
    x=np.array(v)/delta
    t=np.clip(x,0,1)
    f0=2*delta**2*(.5*t**5-.5*t**6+t**7/7)
    f1=2*delta*(2.5*t**4-3*t**5+t**6)
    f2=2*t**3*(10-15*t+6*t*t)
    return (np.where(x<1,f0,v*v-delta*v+2*delta**2/7),
            np.where(x<1,f1,2*v-delta),np.where(x<1,f2,2))

def terms(v,b,side,R,width):
    w=np.sqrt(2-v*v);y=side*v*w
    y1=side*2*(1-v*v)/w;y2=side*(-4*v/w+2*v*(1-v*v)/w**3)
    r=R+A*y+b*y**6;ry=A+6*b*y**5
    r1=ry*y1;r2=ry*y2+30*b*y**4*y1**2
    f,fp,fpp=F(v,width)
    return r,r1,r2,f,fp,fpp

def interval(b,side,R,width,dense=False):
    def ode(v,s):
        r,r1,r2,f,fp,fpp=terms(v,b,side,R,width)
        if v==0:
            a=K*.8*r1/r; return [a,5*a/6]
        a=K*((f*fpp/fp**2)*r1-f/fp*r2)/r
        return [a*s[1],fp/f*(s[0]-s[1])]
    sol=solve_ivp(ode,(0,1),[1,1],method='DOP853',max_step=.03,rtol=1e-11,atol=1e-13,dense_output=dense)
    if not sol.success:raise ArithmeticError(sol.message)
    return sol if dense else sol.y[0,-1]

def roots(width,flat):
    bs=[]
    for side,R,guess in [(1,1+flat,-.375),(-1,1,.22)]:
        sample=np.linspace(guess-.18,guess+.18,15)
        values=[interval(q,side,R,width) for q in sample]
        intervals=[(l,r) for l,r,a,b in zip(sample,sample[1:],values,values[1:]) if a*b<0]
        if not intervals:raise ValueError(('No genuine mode sign change',side,sample,values))
        l,r=min(intervals,key=lambda lr:abs(sum(lr)/2-guess))
        bs.append(brentq(lambda b:interval(b,side,R,width),l,r,xtol=1e-12))
    return bs

class Model:
    def __init__(self,width,flat,power):
        self.width=width;self.flat=flat;self.pow=power
        self.bs=roots(width,flat)
        self.rf=1+flat
        self.pout=self.rf**power
        self.sol=[interval(b,side,R,width,True) for b,side,R in zip(self.bs,[1,-1],[self.rf,1])]
        def cj(R,p):
            return [p*R/N,N*p,N*K*.8*p/R]
        self.sheet=BPoly.from_derivatives([1,self.rf],[cj(1,1),cj(self.rf,self.pout)])
        self.h=C*F(1.,width)[0];self.rm=1+flat/2
        self.slope=N*float(self.sheet(self.rm))/self.rm
    def chart(self,chart,t,u,eps,angle=0.):
        v=np.atleast_1d(t);u=np.atleast_1d(u);theta=u[None,:]
        polar=np.stack([np.cos(u),np.sin(u),u*0],axis=-1)
        tangent=np.stack([-np.sin(u),np.cos(u),u*0],axis=-1);ez=np.array([0.,0.,1.])
        cu=np.cos(N*theta-angle);su=np.sin(N*theta-angle)
        def vec(x,v):return x[...,None]*v
        if chart in (0,2,3,5):
            outer=chart in (0,5);upper=chart in (0,2)
            side=1 if outer else -1;index=0 if outer else 1;R=self.rf if outer else 1
            xx=v if chart in (2,5) else 1-v
            p,av=self.sol[index].sol(xx)
            r,r1,r2,f,fp,fpp=terms(xx,self.bs[index],side,R,self.width)
            B=-C*f*av
            # The quotient vanishes at v=0; all other points are regular.
            frac=np.divide(f,fp,out=np.zeros_like(f),where=fp>0)
            cz=(r*p+K*r1*frac*av)/N
            if outer:B*=self.pout;cz*=self.pout
            z=self.h-C*f
            if not upper:z=-z;cz=-cz
            Y=vec((-N*B[:,None])*cu,polar)+vec(B[:,None]*su,tangent)+vec(cz[:,None]*cu,ez)
        else:
            upper=chart==1
            r=(self.rf-self.flat*v) if upper else (1+self.flat*v)
            z=np.full_like(r,self.h if upper else -self.h)
            cz=self.sheet(r)[:,None]*cu
            if not upper:cz=-cz
            if upper:
                # Antipodal nodes of an odd harmonic have the same Cartesian gradient.
                # On these two upper flat discs the vertical field is replaced by precisely its common affine tangent.
                ang=np.pi/(2*N);T=np.array([-np.sin(ang),np.cos(ang)])
                xy=r[:,None,None]*polar[None,:,:2];ctr=self.rm*np.array([np.cos(ang),np.sin(ang)])
                d2=np.minimum(np.sum((xy-ctr)**2,axis=-1),np.sum((xy+ctr)**2,axis=-1))
                x=np.clip((np.sqrt(d2)/self.flat-.13)/.32,0,1)
                h=x**3*(10-15*x+6*x*x)
                grad=self.slope*(-np.cos(angle)*T+np.sin(angle)*ctr/(N*self.rm))
                linear=np.sum(xy*grad,axis=-1)
                cz=linear+h*(cz-linear)
                # The added top graph gives a nonzero volume difference for the two opposite exact-metric endpoints.
                marker=np.array([self.rm,0.]);rad=self.flat/4
                bump=np.maximum(1-np.sum((xy-marker)**2,axis=-1)/rad**2,0)**4/40
                cz+=np.cos(angle)*bump
            Y=vec(cz,ez)
        P=vec(r[:,None],polar)+vec(z[:,None],ez)
        # A single ambient infinitesimal rigid map equals the full physical velocity on both exact held discs.
        ang=np.pi/(2*N);T=np.array([-np.sin(ang),np.cos(ang)])
        radial=np.array([np.cos(ang),np.sin(ang)])
        grad=self.slope*(-np.cos(angle)*T+np.sin(angle)*radial/N)
        omega=np.array([grad[1],-grad[0],0.])
        rigid=np.cross(omega,P-np.array([0.,0.,self.h]))
        return P+eps*(Y-rigid),Y-rigid
    def mesh(self,n,m,eps):
        u=2*pi*np.arange(m)/m;xs=[];ys=[]
        for i in range(6):
            p,v=self.chart(i,np.arange(n)/n,u,eps);xs.append(p);ys.append(v)
        return np.concatenate(xs),np.concatenate(ys)

def diagnostics(model,n,m,trial):
    u=2*pi*(np.arange(m)+.261)/m;qs=(np.arange(n)+.371)/n;h=1.5e-5
    def mat(X,Y):return np.stack([X,Y],axis=-1)
    rows=[]
    for eps in trial:
        strain=0.;Kmax=0.;linear=0.
        for chart in range(6):
            x,y=model.chart(chart,qs,u,0.);xp,yp=model.chart(chart,qs+h,u,0.);xm,ym=model.chart(chart,qs-h,u,0.)
            ap,bp=model.chart(chart,qs,u+h,0.);am,bm=model.chart(chart,qs,u-h,0.)
            M=mat((xp-xm)/(2*h),(ap-am)/(2*h));dM=mat((yp-ym)/(2*h),(bp-bm)/(2*h))
            g=M.swapaxes(-1,-2)@M;inv=np.linalg.inv(np.linalg.cholesky(g))
            Lin=M.swapaxes(-1,-2)@dM+dM.swapaxes(-1,-2)@M
            linear=max(linear,np.abs(np.linalg.eigvalsh(inv@Lin@inv.swapaxes(-1,-2))).max())
            base=M+eps*dM;change=base.swapaxes(-1,-2)@base-g
            strain=max(strain,float(abs(np.linalg.eigvalsh(inv@change@inv.swapaxes(-1,-2))).max()))
            def D(y,v):return model.chart(chart,y,v,eps)[0]
            cen=x+eps*y;a2=(xp+eps*yp-2*cen+xm+eps*ym)/h**2;d2=(ap+eps*bp-2*cen+am+eps*bm)/h**2
            b2=(D(qs+h,u+h)-D(qs+h,u-h)-D(qs-h,u+h)+D(qs-h,u-h))/(4*h*h)
            nor=np.cross(base[...,0],base[...,1]);nor/=np.linalg.norm(nor,axis=-1)[...,None]
            hh=lambda a:np.sum(a*nor,axis=-1)
            H=np.stack([np.stack([hh(a2),hh(b2)],axis=-1),np.stack([hh(b2),hh(d2)],axis=-1)],axis=-2)
            iv=np.linalg.inv(np.linalg.cholesky(base.swapaxes(-1,-2)@base))
            Kmax=max(Kmax,np.abs(np.linalg.eigvalsh(iv@H@iv.swapaxes(-1,-2))).max())
        p,_=model.mesh(n,m,eps);p0,_=model.mesh(n,m,0)
        x=p.reshape(-1,3);z=p0.reshape(-1,3);dist=max(cKDTree(x).query(z)[0].max(),cKDTree(z).query(x)[0].max())
        rows.append(dict(eps=eps,linearFD=linear,Gram=strain,K=Kmax,sampled_Hausdorff=dist))
    return rows

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--taper',type=float,default=.045);ap.add_argument('--flat',type=float,default=.12)
    ap.add_argument('--power',type=float,default=4);ap.add_argument('--radial',type=int,default=40);ap.add_argument('--angles',type=int,default=144)
    ap.add_argument('--eps',type=float,nargs='+',default=[.0,.02,.05,.08]);args=ap.parse_args()
    model=Model(args.taper,args.flat,args.power)
    tab=diagnostics(model,args.radial,args.angles,args.eps)
    print(json.dumps(dict(roots=model.bs,span=model.flat,height=model.h,pout=model.pout,rigid_slope=model.slope,rows=tab)))
