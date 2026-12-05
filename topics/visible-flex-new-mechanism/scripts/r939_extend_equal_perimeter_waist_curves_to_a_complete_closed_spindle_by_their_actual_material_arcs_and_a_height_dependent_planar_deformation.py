"""Two spatial derivatives of a complete ambient waist deformation, with a material arclength common to every central cylinder."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BPoly

import r939_change_the_actual_terminal_waist_by_positive_curvature_radius_fields_of_equal_perimeter_and_price_its_registered_positions_on_the_contracted_spindles as curve

TAU=2*np.pi
def cross(a,b):return a[...,0]*b[...,1]-a[...,1]*b[...,0]
def dot(a,b):return np.einsum('...i,...i->...',a,b)
def rotate(a):return np.stack((-a[...,1],a[...,0]),axis=-1)
def product(x,y):
    return (x[0]*y[0],x[1]*y[0]+x[0]*y[1],x[2]*y[0]+x[0]*y[2],
            x[3]*y[0]+2*x[1]*y[1]+x[0]*y[3],x[4]*y[0]+x[1]*y[2]+x[2]*y[1]+x[0]*y[4],
            x[5]*y[0]+2*x[2]*y[2]+x[0]*y[5])
def first(v,j):
    f,d,e=j
    return (f,d*v[1],d*v[2],e*v[1]**2+d*v[3],e*v[1]*v[2]+d*v[4],e*v[2]**2+d*v[5])
def two(s,t,b):
    y,ys,yt,yss,yst,ytt=b
    def mul(k,x):return k[...,None]*x
    def grad(i):return mul(s[i],ys)+mul(t[i],yt)
    def hess(i,j,h):
        return grad(h)+mul(s[i]*s[j],yss)+mul(s[i]*t[j]+s[j]*t[i],yst)+mul(t[i]*t[j],ytt)
    return y,grad(1),grad(2),hess(1,1,3),hess(1,2,4),hess(2,2,5)
def cut(z,lo,hi):
    t=np.clip((z-lo)/(hi-lo),0.,1.);k=1/(hi-lo)
    return 1-t**3*(10+t*(-15+6*t)),-30*t*t*(1-t)**2*k,-60*t*(1-t)*(1-2*t)*k*k


class Curve:
    def __init__(self,wide,weights,phase,order=12):
        self.n=wide.count
        # The original native knot and Hermite jets enter in their own material parameter.
        a,b,c=[wide.table[0,:,0,j,:2] for j in (0,1,2)]
        self.sign=float(np.sign(cross(a[0],b[0])));orientation=np.array([1.,self.sign])
        a=a*orientation;b=b*wide.du*orientation;c=c*wide.du**2*orientation
        q=np.stack((a,a+b/5,a+2*b/5+c/20,np.roll(a-2*b/5+c/20,-1,axis=0),
                    np.roll(a-b/5,-1,axis=0),np.roll(a,-1,axis=0)))
        self.fun=BPoly(q,np.arange(self.n+1),extrapolate='periodic');self.d1=self.fun.derivative(1);self.d2=self.fun.derivative(2)
        x,w=leggauss(order);self.x=(x+1)/2;self.w=w/2
        self.arc=np.r_[0.,np.cumsum(self.advance(np.arange(self.n),np.ones(self.n)))]
        self.P=self.arc[-1]/TAU;self.phase=float(phase)*self.arc[-1]
        self.c,self.s=curve.coefficients(weights,self.P)
        u=np.arange(self.n+1.)
        a=self.fun(u);e=self.d1(u);e/=np.linalg.norm(e,axis=-1)[:,None];n=-rotate(e)
        self.bear=np.unwrap(np.arctan2(a[:,1],a[:,0]))
        self.gauss=np.unwrap(np.arctan2(n[:,1],n[:,0]))
        if min(np.diff(self.bear))<=0 or min(np.diff(self.gauss))<=0 or abs(self.bear[-1]-self.bear[0]-TAU)>1e-10:
            raise ArithmeticError('The native waist fails the required positive angular degree')

    def advance(self,base,h):
        # Integrate only within the current material quintic.
        nodes=base[:,None]+h[:,None]*self.x
        return h*(np.linalg.norm(self.d1(nodes),axis=-1)@self.w)

    def old(self,u):
        X=self.fun(u);V=self.d1(u);speed=np.linalg.norm(V,axis=-1);e=V/speed[:,None];n=-rotate(e)
        rho=speed**3/cross(V,self.d2(u))
        if np.any(rho<=0):raise ArithmeticError('Native radius of curvature changes sign')
        il=np.floor(u).astype(np.int64);i=il%self.n;j=il//self.n
        arc=j*self.arc[-1]+self.arc[i]+self.advance(i.astype(float),u-il)
        ph=np.arctan2(n[:,1],n[:,0]);hint=self.gauss[i]+j*TAU
        ph+=TAU*np.rint((hint-ph)/TAU)
        return X,speed,e,n,rho,arc,ph

    def origin(self,angle):
        lo=self.bear[0];v=lo+np.mod(angle-lo,TAU)
        i=np.clip(np.searchsorted(self.bear,v,side='right')-1,0,self.n-1)
        l=i.astype(float);h=l+1.;u=np.interp(v,self.bear,np.arange(self.n+1))
        for _ in range(30):
            X=self.fun(u);V=self.d1(u);a=self.bear[i]+np.mod(np.arctan2(X[:,1],X[:,0])-self.bear[i]+np.pi,TAU)-np.pi
            d=a-v
            if np.max(np.abs(d))<4e-13:break
            l=np.where(d<0,u,l);h=np.where(d>0,u,h)
            nr=u-d*dot(X,X)/cross(X,V)
            u=np.where(abs(d)<4e-13,u,np.where((nr>=l)&(nr<=h),nr,(l+h)/2))
        else:raise ArithmeticError('Initial physical bearing inversion failed')
        X,sp,e,n,rho,arc,_=self.old(u)
        r=np.linalg.norm(X,axis=1);unit=X/r[:,None];rs=dot(unit,e)
        rss=(1-rs**2)/r-dot(unit,n)/rho
        bs=cross(X,e)/r**2;bss=-cross(X,n)/(rho*r**2)-2*bs*rs/r
        return arc,1/bs,-bss/bs**3,r,rs,rss

    def field(self,s,t):
        f0=self.old(np.zeros(1))[-1][0];start=t*curve.polar(np.array([f0]),self.P,self.c,self.s)[0][0]
        target=s+t*self.phase
        j=np.floor((target-start)/self.arc[-1])
        beg=np.zeros(len(t),dtype=int);end=np.full(len(t),self.n,dtype=int)
        at=curve.polar(self.gauss,self.P,self.c,self.s)[0]
        local=target-j*self.arc[-1]
        for _ in range(int(np.ceil(np.log2(self.n)))):
            mid=(beg+end)//2;v=(1-t)*self.arc[mid]+t*at[mid]
            beg=np.where(v<=local,mid,beg);end=np.where(v>local,mid,end)
        l=beg.astype(float)+j*self.n;h=end.astype(float)+j*self.n;u=(l+h)/2
        for _ in range(50):
            X,sp,e,n,rho,A,phi=self.old(u)
            A1,r1,Y=curve.polar(phi,self.P,self.c,self.s);rad=(1-t)*rho+t*r1
            d=(1-t)*A+t*A1-target
            done=abs(d)<3.e-12
            if np.all(done):break
            l=np.where((d<0)&~done,u,l);h=np.where((d>0)&~done,u,h)
            nr=u-d*rho/(sp*rad)
            u=np.where(done,u,np.where((nr>=l)&(nr<=h),nr,(l+h)/2))
        else:raise ArithmeticError('Interpolated arc inversion failed: max residual '+str(np.max(abs(d)))+' at '+str(int(np.argmax(abs(d)))))
        gain=self.phase+A-A1;k=gain/rad
        Ft=Y-X+gain[:,None]*e
        return ((1-t)[:,None]*X+t[:,None]*Y,e,Ft,-n/rad[:,None],-k[:,None]*n,-(rad*k*k)[:,None]*n)

    def apply(self,W,tau,bottom,top):
        original=W.shape;P=W.reshape(6,-1,3);Y=P.copy()
        z=P[0,:,2];ids=(abs(z)<top)&(np.linalg.norm(P[0,:,:2],axis=1)>1.e-10)
        if tau==0 or not np.any(ids):return W.copy()
        p=P[:,ids];orientation=np.array([1.,self.sign]);xy=p[:,:,:2]*orientation;r=np.linalg.norm(xy[0],axis=1);unit=xy[0]/r[:,None]
        r1=[dot(unit,q) for q in xy[1:3]]
        rad=(r,*r1,*[dot(unit,xy[j])+(dot(xy[i],xy[k])-r1[i-1]*r1[k-1])/r for i,k,j in ((1,1,3),(1,2,4),(2,2,5))])
        b1=[cross(unit,q)/r for q in xy[1:3]]
        angle=(np.arctan2(unit[:,1],unit[:,0]),*b1,*[
            cross(unit,xy[j])/r-(rad[i]*b1[k-1]+rad[k]*b1[i-1])/r for i,k,j in ((1,1,3),(1,2,4),(2,2,5))])
        arc,ds,dss,r0,rs,rss=self.origin(angle[0]);s=first(angle,(arc,ds,dss))
        inv=first(s,(1/r0,-rs/r0**2,2*rs**2/r0**3-rss/r0**2))
        cc=list(cut(abs(p[0,:,2]),bottom,top));cc[1]*=np.sign(p[0,:,2])
        t=first(p[:,:,2],tuple(tau*q for q in cc))
        curve2=two(s,t,self.field(s[0],t[0]))
        ratio=product(rad,inv)
        Y[:,ids,:2]=np.stack(product(tuple(v[:,None] for v in ratio),curve2))*orientation
        return Y.reshape(original)
