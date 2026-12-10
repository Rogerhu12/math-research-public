"""True mixed-mode Darboux polar disks on the fixed R1594 metric.

Boundary values are finite Cartesian height data, including a genuine
third angular harmonic. The elliptic disk and its two-dimensional flat
horizontal coframe are solved before passing all six actual rim fields to
the nonlinear annulus Cauchy equations. The reference metric never varies.
"""
import json
from pathlib import Path
from contextlib import contextmanager
import numpy as np
from numpy.polynomial import Polynomial,Legendre
from scipy.special import roots_legendre
from finite_polar_cauchy import develop
import finite_polar_cauchy as flow

OUT=Path("mixed_caps_native");OUT.mkdir(exist_ok=True)
R=.75;G=.6


def basis(x,y,m,w):
    z=(x+1j*y)/R;t=(x*x+y*y)/R**2
    f=z**m
    fx=m*z**(m-1)/R if m else 0*x
    fxx=m*(m-1)*z**(m-2)/R**2 if m>=2 else 0*x
    fy=1j*fx;fxy=1j*fxx;fyy=-fxx
    h=w(t);hp=w.deriv()(t);hpp=w.deriv(2)(t)
    tx=2*x/R**2;ty=2*y/R**2
    v=np.stack([f*h,fx*h+f*hp*tx,fy*h+f*hp*ty,
        fxx*h+2*fx*hp*tx+f*(hpp*tx**2+hp*2/R**2),
        fxy*h+fx*hp*ty+fy*hp*tx+f*hpp*tx*ty,
        fyy*h+2*fy*hp*ty+f*(hpp*ty**2+hp*2/R**2)],axis=0)
    return np.real(v)


def grid(rho,q):
    r=R*rho[:,None];angles=2*np.pi*np.arange(q)[None,:]/q
    return (r*np.cos(angles)).ravel(),(r*np.sin(angles)).ravel()


class Cap:
    def __init__(self,s2,s3,s4,deg,modes):
        self.values=np.array([s2,s3,s4])*G*R*R/2
        self.labels=[(m,k) for m in range(modes+1) for k in range(deg)]
        self.rad=[Polynomial([1,-1])*Legendre.basis(k).convert(kind=Polynomial)(Polynomial([-1,2])) for k in range(deg)]
        self.co=np.zeros(len(self.labels));self.history=[]

    def data(self,x,y):
        x=np.asarray(x);y=np.asarray(y);zero=np.zeros_like(x)
        base=np.array([G*(x*x+y*y)/2,G*x,G*y,G+zero,zero,G+zero])
        for m,w in zip((2,3,4),self.values):
            base+=w*basis(x,y,m,Polynomial([1.]))
        A=np.stack([basis(x,y,m,self.rad[k]) for m,k in self.labels],axis=-1)
        return base,A

    def eval(self,x,y):
        shape=x.shape;a,b=self.data(x.ravel(),y.ravel())
        return (a+np.einsum("ipc,c->ip",b,self.co)).reshape((6,)+shape)

    @staticmethod
    def defect(x,y,v):
        _,fx,fy,xx,xy,yy=v;d=x*fx+y*fy;c=G*G
        return (1+c*(x*x+y*y))*(xx*yy-xy*xy)-c*d*(xx+yy)-c+c*(fx*fx+fy*fy)

    def fit(self,steps):
        nrad=len(self.rad)+6;mmax=self.labels[-1][0];quad=4*(mmax+4)
        rho,w=roots_legendre(nrad);x,y=grid(np.sqrt((rho+1)/2),quad)
        weight=np.repeat(np.sqrt(w/2),quad)
        a,B=self.data(x,y);D=1+G**2*(x*x+y*y);c=G**2
        for i in range(steps):
            v=a+np.einsum("ipc,c->ip",B,self.co);z=self.defect(x,y,v)
            self.history.append(float(np.max(abs(z))))
            fx,fy,xx,xy,yy=[u[:,None] for u in v[1:]]
            J=D[:,None]*(yy*B[3]+xx*B[5]-2*xy*B[4])-c*((x[:,None]*fx+y[:,None]*fy)*(B[3]+B[5])+
                       (xx+yy)*(x[:,None]*B[1]+y[:,None]*B[2]))+2*c*(fx*B[1]+fy*B[2])
            S=np.linalg.norm(J*weight[:,None],axis=0);S=np.maximum(S,1e-10)
            step=np.linalg.lstsq(J*weight[:,None]/S,-z*weight,rcond=1e-13)[0]/S
            err=np.linalg.norm(z*weight)
            for frac in (1.,.5,.25,.1,.025):
                w=self.co+frac*step
                zz=self.defect(x,y,a+np.einsum("ipc,c->ip",B,w))
                if np.linalg.norm(zz*weight)<=err:self.co=w;break
        xo,yo=grid(np.linspace(0,1,2*nrad+3),quad*2)
        vo=self.eval(xo,yo)
        return float(np.max(abs(self.defect(xo,yo,vo))))

    def coframe(self,x,y):
        h,hx,hy,xx,xy,yy=self.eval(x,y)
        a=1+(G*x)**2-hx*hx;b=G*G*x*y-hx*hy;c=1+(G*y)**2-hy*hy
        A=np.sqrt(a);B=b/A;D=np.sqrt(c-B*B)
        ax=2*(G*G*x-hx*xx);ay=-2*hx*xy
        Ax=ax/(2*A);Ay=ay/(2*A)
        Bx=(G*G*y-xx*hy-hx*xy-B*Ax)/A
        Dx=(-2*hy*xy-2*B*Bx)/(2*D)
        psix=(Bx-Ay)/D;psiy=(Dx+B*psix)/A
        return A,B,D,psix,psiy,(h,hx,hy,xx,xy,yy)

    def horizontal(self,x,y,N):
        u,w=roots_legendre(N);u=(1+u)/2;w=w/2
        xx=u[:,None]*x;yy=u[:,None]*y
        a,b,d,_,_,_=self.coframe(xx,yy)
        psi=[]
        for t in u:
            _,_,_,px,py,_=self.coframe(t*xx,t*yy)
            psi.append(t*(w@(px*x+py*y)))
        psi=np.array(psi);co=np.cos(psi);sn=np.sin(psi)
        return np.stack([w@(co*(a*x+b*y)-sn*d*y),w@(sn*(a*x+b*y)+co*d*y)],axis=1)

    def rim(self,Q,lam,phase):
        q=np.arange(Q)*2*np.pi/Q;co=np.cos(q);si=np.sin(q);x=R*co;y=R*si
        A,B,D,_,_,v=self.coframe(x,y);h,hx,hy,xx,xy,yy=v
        u,w=roots_legendre(12);u=(1+u)/2;w/=2
        _,_,_,px,py,_=self.coframe(u[:,None]*x,u[:,None]*y)
        ps=w@(px*x+py*y);cs=np.cos(ps);ss=np.sin(ps)
        fx=np.stack([A*cs,A*ss,hx],axis=1)
        fy=np.stack([B*cs-D*ss,B*ss+D*cs,hy],axis=1)
        p=1/np.sqrt(1+(G*R)**2)
        U=p*(co[:,None]*fx+si[:,None]*fy);T=-si[:,None]*fx+co[:,None]*fy
        N=np.cross(U,T);Z=G*G*(x*hx+y*hy)/(1+(G*R)**2)
        l=p*p*((xx-Z)*co**2+2*xy*si*co+(yy-Z)*si**2)/N[:,2]
        n=((xx-Z)*si**2-2*xy*si*co+(yy-Z)*co**2)/N[:,2]
        m=p*((yy-xx)*si*co+xy*(co**2-si**2))/N[:,2]
        xypos=self.horizontal(x,y,12)
        z0=self.eval(np.array([0.]),np.array([0.]))[0,0]
        X=np.c_[xypos,h-z0]
        Qd=1j*np.fft.fftfreq(Q)*Q
        Xq=np.fft.ifft(np.fft.fft(X,axis=0)*Qd[:,None],axis=0).real
        self.rim_gap=float(np.max(np.linalg.norm(Xq/R-T,axis=1)))
        self.capC=float(np.max(.5*(abs(l+n)+np.hypot(l-n,2*m))))
        self.capS=float(np.min(n));self.zAxis=N[:,2].min()
        return (X,U,T,N,n,m),float(np.max(abs(l*n-m*m-G**2/(1+(G*R)**2)**2)))


@contextmanager
def physical_initial_disk(cap):
    original=flow.rim
    flow.rim=cap.rim
    try:yield
    finally:flow.rim=original


if __name__=="__main__":
    configs=[(.035,.025,0.),(.060,.020,0.),(.040,.045,0.),(.09,.03,.006),
             (.075,-.045,-.007),(.02,.075,.010),(.15,0.,0.),(0.,.08,0.)]
    results=[]
    for deg,modes,j,Q in ((3,8,12,60),(5,12,20,100)):
        for i,(s2,s3,s4) in enumerate(configs):
            cap=Cap(s2,s3,s4,deg,modes);caperr=cap.fit(7)
            with physical_initial_disk(cap):z=develop(1.,0.,j,Q,5e-11,save=False)
            data=dict(trial=i,s=[s2,s3,s4],degree=deg,modes=modes,variables=len(cap.co),
                    defect=caperr,initialRimGap=cap.rim_gap,rimC=cap.capC,minN=cap.capS,
                    development=z)
            np.save(OUT/f"cap_{deg}_{i}.npy",cap.co)
            results.append(data);print("MIXED-FINITE-CAP",json.dumps(data),flush=True)
            (OUT/"result.json").write_text(json.dumps(results,indent=2))
