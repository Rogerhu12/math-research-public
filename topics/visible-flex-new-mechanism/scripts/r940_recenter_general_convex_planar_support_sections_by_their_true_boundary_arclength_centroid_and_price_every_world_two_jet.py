"""Support functions with arbitrary adjacent harmonics and an exact arclength-centroid correction."""
import numpy as np
from scipy.optimize import brentq
import support as s
import scalar_graph as g
import balanced as bal
T=2*np.pi

class Asymmetric(s.Body):
    def __init__(self,axis_body,extra):
        self.__dict__.update(axis_body.__dict__)
        self.extra=np.asarray(extra)
    def boundary(self,u,z,sn,cs):
        base=s.basis(u,z,sn,cs);v=self.extra
        odd=[(v[0]+v[1]*cs(u),v[2]+v[3]*sn(u),-v[1]*sn(u),v[3]*cs(u),3),
             (v[4]+v[5]*sn(u),v[6]+v[7]*cs(u),v[5]*cs(u),-v[7]*sn(u),5)]
        modes=sorted(base+odd,key=lambda x:x[-1]);vr=vi=dr=di=0
        for row,col in zip(modes,modes[1:]):
            A,B,Au,Bu,m=row;C,D,Cu,Du,n=col
            if n!=m+1:continue
            w=.5*(1-.5*m*n)
            vr+=w*(A*C+B*D);vi+=w*(A*D-B*C)
            dr+=w*(Au*C+A*Cu+Bu*D+B*Du);di+=w*(Au*D+A*Du-Bu*C-B*Cu)
        return modes,(vr,vi,dr,di)
    def parts(self,z,u,th,sn,cs,a):
        co,ct=self.boundary(u,z,sn,cs);vr,vi,dr,di=ct
        return s.sums(co+[(-a*vr,-a*vi,-a*dr,-a*di,1)],th,sn,cs)
    def support(self,z,n=83,m=61):
        u,th,c=self.grid(n,m);L,k1,k2,om=np.moveaxis(c,-1,0)
        ct,st=np.cos(th),np.sin(th);k=k1*ct+k2*st;kp=-k1*st+k2*ct
        co,(xr,yr,xu,yu)=self.boundary(u,z,np.sin,np.cos);h,hp,H,_,_,hu=s.sums(co,th,np.sin,np.cos);R=self.R
        b=xr*ct+yr*st;bt=-xr*st+yr*ct;bu=xu*ct+yu*st
        def excess(a):
            Q=L-R*((1+a*h-a*a*b)*k+(a*hp-a*a*bt)*kp)
            d=R*(a*hu-a*a*bu-om*(a*hp-a*a*bt));ha=1+a*H
            if min(Q.min(),ha.min())<=0:raise ValueError('cross section or longitudinal projection loses regularity')
            return float(T*T*np.mean(R*ha*d*d/(np.hypot(Q,d)+Q)))
        return excess
    def solve(self,z,target):
        f=self.support(z)
        hi=.008
        for _ in range(8):
            if f(hi)>=target:return brentq(lambda a:f(a)-target,0,hi,xtol=1e-14)
            hi*=1.4
        raise ValueError('complete area root outside regular bracket')
    def angles(self,u,x,z,a,sn,cs):
        U,X=s.charts(u,x,z,sn,cs);co,ct=self.boundary(U,z,sn,cs);th=X
        for _ in range(5):
            _,_,H,shift,_,_=s.sums(co,th,sn,cs);th=th-(th+a*shift-X)/(1+a*H)
        r,i,du,dv=ct;co+= [(-a*r,-a*i,-a*du,-a*dv,1)]
        h,hp,H,_,wu,hu=s.sums(co,th,sn,cs)
        return U,th,self.R*(1+a*h),self.R*a*hp,self.R*a*wu,self.R*a*hu
    def metric(self,u,x,z,a):
        U,th,h,hp,wu,hu=self.angles(u,x,z,a,np.sin,np.cos);L,k1,k2,om=np.moveaxis(self.coeff(U%T),-1,0)
        ct,st=np.cos(th),np.sin(th);q=L-h*(k1*ct+k2*st)-hp*(k2*ct-k1*st);B=om*h-wu;d=hu-om*hp
        R=self.R;E=q*q+d*d+B*B;F=R*B;G=R*R
        Uu=1+z[9]*np.cos(u)-2*z[10]*np.sin(2*u);Ux=z[7]*np.cos(x)-z[8]*np.sin(x)
        b=z[12]*np.cos(U)-z[13]*np.sin(U)+2*z[14]*np.cos(2*U)-2*z[15]*np.sin(2*U)
        Xu=b*Uu;Xx=1+z[16]*np.cos(x)-z[17]*np.sin(x)+b*Ux
        return np.stack(np.broadcast_arrays(E*Uu**2+2*F*Uu*Xu+G*Xu**2,E*Uu*Ux+F*(Uu*Xx+Ux*Xu)+G*Xu*Xx,E*Ux**2+2*F*Ux*Xx+G*Xx**2),-1)
    def six(self,u,x,z,a):
        u,x=np.broadcast_arrays(u,x)
        U,th,h,hp,_,_=self.angles(g.J(u,1,0),g.J(x,0,1),z,a,g.W.sn,g.W.cs)
        C=g.get(self.raw.C,U);Cu=g.get(self.raw.Cu,U);D=bal.length(Cu);tt=[h0/D for h0 in Cu]
        N=bal.cross([-self.raw.omega*C[1],self.raw.omega*C[0],self.v+U*0],Cu);D=bal.length(N);N=[j/D for j in N];B=bal.cross(tt,N)
        ct,st=g.W.cs(th),g.W.sn(th)
        return g.asarray([c+(h*ct-hp*st)*n+(h*st+hp*ct)*b for c,n,b in zip(C,N,B)],u.shape)
