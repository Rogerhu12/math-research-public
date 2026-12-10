"""Cartesian boundary targets for the R1604 caps on the frozen R1600 metric.

RimTarget(4).evaluate(alpha, q) accepts 0 <= alpha <= .332 and arbitrary
material azimuths q in radians. It returns float arrays with original
material orientation. The midpoint uses R1604 barriers. The optional
disk_to_normal.json from R1604 gives the fitted normal at eight amplitudes.
These are numerical representatives of the proved cap data.
"""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline, PchipInterpolator

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "r1604"))
from physical_normal import Frozen, polar


class RimTarget:
    def __init__(self, X=4, count=2049, prior_file=None):
        cuts={3:(-.439,.542),3.25:(-.439,.341),3.5:(-.439,.201),4:(-.439,-.008)}
        if X not in cuts or count<257:
            raise ValueError("choose a proved cut and at least 257 quadrature nodes")
        self.c0,self.c1=cuts[X]
        f=Frozen()
        self.X=X
        self.e=f.e
        self.q=np.linspace(0.,np.pi/2,count)
        r=1/f.profile.ode.sol(X)[0]
        r,k,u,w,a,a2,j,j2,up,z=(float(x[0,0]) for x in polar(f,np.array([r])))
        self.r,self.z,self.b=r,z,r*r*k*w/f.L
        h=r*r*k
        C,S=np.cos(2*self.q),np.sin(2*self.q)
        def vec(x,y,z):
            return np.stack(np.broadcast_arrays(x,y,z),axis=-1)
        U=vec(1+f.e*h*a*C,-f.e*h*a*S/2,r*(-f.L/u+f.e*k*j*C))
        V=vec(-1.5*f.e*h*S,np.ones_like(C),-2*f.e*r*k*w*S/f.L)
        VV=vec(f.e*r*k*(a-3)*C,-f.e*r*k*(a+3)*S/2,-f.L/u+f.e*k*(j-4*w/f.L)*C)
        dot=lambda v,w:np.sum(v*w,axis=-1)
        aa,bb,cc=dot(U,U),dot(U,V),dot(V,V)
        det=dot(np.cross(U,V),np.cross(U,V))
        a2g=(cc*dot(VV,U)-bb*dot(VV,V))/det
        self.kg=(1/r-a2g)*np.sqrt(det)/(cc*np.sqrt(cc))
        self.speed=r*np.sqrt(cc)
        self.gxq=-u*r*r*bb
        self.gxx=(u*r)**2*aa
        self.gqq=r*r*cc
        self.AN=-cc*(f.L*r/u)/np.sqrt(cc*det)
        br=r*k*j*C
        bt=-2*r*k*w*S/f.L
        self.BN=(cc*br-bb*bt)/np.sqrt(cc*det)
        self.Ds=-bt/np.sqrt(cc)
        ccq=4*f.e**2*(2.25*h*h+4*(r*k*w/f.L)**2)*S*C
        self.Dss=4*k*w*C/(f.L*cc)+ccq*bt/(2*r*cc**2)
        self.coeff=None
        if prior_file is not None:
            with open(prior_file,encoding="utf-8") as stream:
                data=json.load(stream)
            if float(data["X"])!=X:
                raise ValueError("the fitted disk uses another material cut")
            rows=sorted(data["stages"][-1]["rows"],key=lambda d:d["alpha"])
            co=np.array([d["Neumann"] for d in rows])
            self.coeff=PchipInterpolator([d["alpha"] for d in rows],co[:,:,0],axis=0)
        self._alpha=None

    def prepare(self,alpha):
        if not 0<=alpha<=self.e:
            raise ValueError("cap amplitude outside proved range")
        if alpha==self._alpha:
            return
        q=self.q
        integ=lambda y:cumulative_trapezoid(y,q,initial=0.)
        s=(self.e-alpha)*(self.e+alpha)
        N0=np.sqrt(1+self.c1*s)*self.AN+alpha*self.BN
        N1=np.sqrt(1+self.c0*s)*self.AN+alpha*self.BN
        ds=alpha*self.Ds
        dss=alpha*self.Dss
        A=1-ds**2
        def rate(n):
            return self.speed*(self.kg-n*dss/A)/np.sqrt(A-n*n)
        critical=np.clip(dss/self.kg,N0,N1)
        low=np.minimum(np.minimum(rate(N0),rate(N1)),rate(critical))
        high=np.maximum(rate(N0),rate(N1))
        il,ih=integ(low),integ(high)
        thlo=np.maximum(np.pi/2+il,np.pi-(ih[-1]-ih))
        thhi=np.minimum(np.pi/2+ih,np.pi-(il[-1]-il))
        normal=(N0+N1)/2
        theta=(thlo+thhi)/2
        if self.coeff is not None:
            co=self.coeff(alpha)
            normal=np.clip(co[0]+2*np.cos(q[:,None]*np.arange(1,len(co)))@co[1:],N0,N1)
            it=integ(rate(normal))
            raw=np.pi/2+it+(np.pi/2-it[-1])*q/(np.pi/2)
            theta=np.minimum(np.maximum(raw,thlo),thhi)
        theta[0],theta[-1]=np.pi/2,np.pi
        hx=integ(self.speed*np.sqrt(A)*np.cos(theta))
        hy=integ(self.speed*np.sqrt(A)*np.sin(theta))
        self.spline=CubicSpline(q,np.stack((hx-hx[-1],hy,theta,normal,N0,N1,ds,
                                  self.speed,self.gxx,self.gxq),axis=-1),axis=0)
        self._alpha=alpha

    def evaluate(self,alpha,q):
        self.prepare(alpha)
        q=np.asarray(q,dtype=float)
        cx,cy=np.cos(q),np.sin(q)
        sx,sy=np.where(cx>=0,1.,-1.),np.where(cy>=0,1.,-1.)
        loc=np.arctan2(abs(cy),abs(cx))
        x,y,theta,n,n0,n1,ds,speed,gxx,gxq=self.spline(loc).T if q.ndim<=1 else np.moveaxis(self.spline(loc),-1,0)
        h=np.sqrt(1-ds*ds)
        nz=np.sqrt(1-ds*ds-n*n)
        ct,st=np.cos(theta),np.sin(theta)
        def mirror(ax,ay,az):
            return np.stack(np.broadcast_arrays(sx*ax,sy*ay,az),axis=-1)
        P=mirror(x,y,self.z+alpha*self.b*np.cos(2*loc))
        T=mirror(h*ct,h*st,-ds)*(sx*sy)[...,None]
        C=mirror((-ds*n*ct-nz*st)/h,(-ds*n*st+nz*ct)/h,-n)
        N=mirror((ds*nz*ct-n*st)/h,(ds*nz*st+n*ct)/h,nz)
        Fq=speed[...,None]*T
        gxq=gxq*sx*sy
        Fx=(gxq/speed)[...,None]*T+np.sqrt(gxx-(gxq/speed)**2)[...,None]*C
        return dict(F=P,Fx=Fx,Fq=Fq,T=T,inward=C,up=N,support=np.sum(P*N,axis=-1),
                    normal=n,normal_lower=n0,normal_upper=n1)


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--cut",type=float,default=4.)
    parser.add_argument("--alpha",type=float,default=0.)
    parser.add_argument("--q",type=float,nargs="+",default=[0.,np.pi/4,np.pi/2])
    parser.add_argument("--fit")
    p=parser.parse_args()
    out=RimTarget(p.cut,prior_file=p.fit).evaluate(p.alpha,p.q)
    print(json.dumps({k:np.asarray(v).tolist() for k,v in out.items()},allow_nan=False))
