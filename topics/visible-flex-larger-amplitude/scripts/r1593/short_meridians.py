"""Choose a short pole-to-waist meridian by the actual mode-two transfer.
Then test the original finite curve clock on the selected fixed physical metric.
A round patch terminates the transfer exactly at finite positive radius.
"""
import json, os, math
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp,trapezoid
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq,least_squares
import mirror


def smooth(x):
    x=np.clip(x,0,1)
    return x**3*(10+x*(-15+6*x))


class Shape:
    def __init__(self,lam,gam,d,alpha0,width,store=False,mode=2):
        rr,zz,phi,M,N,arc,tx=0,1,2,3,4,5,6
        y=np.array([1.,0.,0.,1.,0.,0.,0.])
        pieces=[]
        def speed(v,ell):
            r,z,ang,R,m,s,x=v
            cp=math.cos(ang);p=math.sin(ang)
            n=cp/r
            return np.array([p,cp,-ell,(mode*m+p*(1-ell/n)*R)/r,
                             mode*ell*R/cp,1.,1/r])
        def go(lo,hi,ray,kind,ellfun):
            nonlocal y
            if hi<=lo:return
            z=solve_ivp(ray,(lo,hi),y,method="DOP853",dense_output=store,
                        rtol=3e-10,atol=3e-12)
            if not z.success:raise ValueError(z.message)
            if store:
                tt=np.linspace(lo,hi,125)
                vv=z.sol(tt)
                ee=np.array([ellfun(x,vv[:,i]) for i,x in enumerate(tt)])
                pieces.append((vv,ee))
            y=z.y[:,-1]
        eps=.04
        stages=[(0,eps,lambda s,v:-lam*smooth(s/eps)),
                (eps,d,lambda s,v:-lam),
                (d,d+eps,lambda s,v:-lam+(gam+lam)*smooth((s-d)/eps))]
        for a,b,l in stages:
            go(a,b,lambda s,v:speed(v,l(s,v)),"s",l)
        first=-y[2]
        end=alpha0+width
        if not(first<alpha0<end<np.pi/2):raise ValueError("angle order")
        l=lambda a,v:gam
        go(first,alpha0,lambda a,v:speed(v,gam)/gam,"a",l)
        def blend(a,v):
            w=smooth((a-alpha0)/width)
            return (1-w)*gam+w*math.cos(v[2])/v[0]
        go(alpha0,end,lambda a,v:speed(v,blend(a,v))/blend(a,v),"a",blend)
        r,z,ang,R,m,s,tc=y
        sphere=r/math.cos(ang)
        h=z+sphere*(1-math.sin(-ang))
        self.root=(R+m)/math.hypot(R,m)
        self.L=s+sphere*(np.pi/2+ang)
        self.tc=tc;self.limit=math.tanh(tc)
        self.shift=tc+np.arctanh(np.sin(ang))
        self.sphere=sphere
        self.h=h
        if store:
            V=np.concatenate([aa[:,:-1] for aa,_ in pieces]+[pieces[-1][0][:,-1:]],axis=1)
            ell=np.r_[np.concatenate([ee[:-1] for _,ee in pieces]),pieces[-1][1][-1]]
            u=np.tanh(V[6]);p=np.sin(V[2]);n=np.cos(V[2])/V[0]
            d=np.log(V[0])+np.log(np.cosh(V[6]))
            self.P=CubicSpline(u,p);self.D=CubicSpline(u,d)
            self.K=CubicSpline(u,ell*n);self.N=CubicSpline(u,n)
            self.C=max(abs(ell).max(),abs(n).max(),1/sphere)
            self.D0=max(2*np.hypot(V[0],V[1]).max(),2*abs(h))
    def arrays(self,t):
        u=np.minimum(abs(t),self.limit)
        S=self.shift
        outer=abs(t)>self.limit
        d=np.where(outer,np.log(self.sphere/(np.cosh(S)-abs(t)*np.sinh(S))),self.D(u))
        p=np.where(outer,(np.tanh(S)-abs(t))/(1-abs(t)*np.tanh(S)),self.P(u))*np.sign(t)
        K=np.where(outer,1/self.sphere**2,self.K(u))
        n=np.where(outer,1/self.sphere,self.N(u))
        return d,p,K,n


class Fun:
    def __init__(self,shape,i):
        self.shape,self.i=shape,i
    def __call__(self,t):
        d,p,k,n=self.shape.arrays(t)
        return (d,p,(np.exp(d)*n)**2,-k*np.exp(2*d))[self.i]
    def derivative(self):
        if self.i!=1:raise ValueError("only p derivative needed")
        return Fun(self.shape,3)


def install(shape):
    mirror.design=lambda c:tuple(Fun(shape,i) for i in range(3))


def main():
    tag=os.environ["SCIENCE_INPUT"]
    gam=2.8 if tag=="soft" else 3.25
    grid=[]
    dq=np.pi/2/400;qa=(np.arange(400)+.5)*dq
    # Use the same finite terminal as the original whole-pole run.
    theta=qa+mirror.ampl*((1+1/8)*np.sin(2*qa)/2-np.sin(6*qa)/48)
    stroke=float(np.sum(np.sin(theta)-np.cos(theta))*dq)
    for lam in (.85,1.25,1.65,2.05,2.45):
        for alpha0 in (1.13,1.26,1.36):
            width=.105
            ds=np.linspace(.055,min(.91,1.21/lam),13)
            last=None
            for D in ds:
                val=Shape(lam,gam,D,alpha0,width).root
                if last is not None and val*last[1]<0:
                    f=lambda x:Shape(lam,gam,x,alpha0,width).root
                    d=brentq(f,last[0],D,xtol=4e-13)
                    sh=Shape(lam,gam,d,alpha0,width,True)
                    v=dict(lam=lam,gam=gam,d=d,alpha0=alpha0,width=width,
                       length=sh.L,D0=sh.D0,C=sh.C,root=sh.root,
                       axis_product=sh.C*sh.D0,intrinsic_mark=stroke/(2*sh.L))
                    grid.append(v)
                    break
                last=(D,val)
    if not grid:
        out=dict(tag=tag,roots=grid,guard="no regular root in original 15 width intervals")
        Path("matched.json").write_text(json.dumps(out)+"\n")
        print("MATCHED_NO_ROOT",tag,flush=True);return
    chosen=min(grid,key=lambda v:max(0,v["axis_product"]-9.55)+v["length"])
    sh=Shape(chosen["lam"],gam,chosen["d"],chosen["alpha0"],chosen["width"],True)
    install(sh)
    print("REAL_MATCHED_MERIDIAN",tag,chosen,len(grid),flush=True)
    stages=[];carry=None
    # One fixed positive-width sphere throughout, including between clock phases.
    for n,h,nt,nq,L in ((7,3,29,32,3),(9,5,37,48,3)):
        fit=mirror.Problem(n,h,nt,nq,np.linspace(.125,1,8),L,64)
        audit=mirror.Problem(n,h,2*nt+1,2*nq+1,np.linspace(0,1,19),L,100,True)
        ab=np.zeros(2);b=fit.model(ab)[0];init=np.zeros((L,fit.M))
        if carry:
            no,ho,old=carry
            bb=mirror.Basis(ab,no,ho,np.array([0.]),100)
            for k in range(ho+1):
                lo,nu=bb.transforms[k];ln,un=b.transforms[k]
                for j in range(L):
                    strength=(mirror.ampl if j==0 and k==1 else
                              mirror.ampl/8 if j==2 and k==1 else
                              -mirror.ampl/8 if j==2 and k==3 else 0)
                    v=nu@old[j,k*(no-2):(k+1)*(no-2)]+strength*lo
                    tmp=np.zeros(n);tmp[:no]=v
                    init[j,k*(n-2):(k+1)*(n-2)]=un.T@(tmp-strength*ln)
        def fun(v):return fit.calculate(v.reshape(L,-1),ab)
        def jac(v):return fit.calculate(v.reshape(L,-1),ab,True)
        sol=least_squares(fun,init.ravel(),jac=jac,max_nfev=75,x_scale="jac",
                          bounds=(-15,15),ftol=2e-11,xtol=2e-11,gtol=1e-12)
        C=sol.x.reshape(L,-1);carry=(n,h,C.copy())
        rows=audit.calculate(C,ab,detail=True)
        xyz=[mirror.actual_positions(ab,(n,h,L),C,a,nlat=640,nq=128) for a in (0,.5,1)]
        stages.append(dict(n=n,h=h,C=C.tolist(),rows=rows,xyz=xyz,status=sol.status,nfev=sol.nfev))
        out=dict(tag=tag,roots=grid,chosen=chosen,stages=stages)
        Path("matched.json").write_text(json.dumps(out,allow_nan=False)+"\n")
        print("MATCHED_WHOLE_CLOCK",tag,n,h,max(r["gauss"] for r in rows),
              max(r["C"] for r in rows),xyz,flush=True)


if __name__=="__main__":main()
