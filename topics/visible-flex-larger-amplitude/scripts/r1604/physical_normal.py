"""Exact finite e initial worlds with D4 material metric on a zero-K waist.
All numbers printed for diameter, support, curvature or degree here are
sampled diagnostics. The finite identity of first forms follows algebraically.
"""
from pathlib import Path
import os,json
import numpy as np
from scipy.integrate import solve_ivp


def scalar(x,k,B):
    t=np.tanh(x);u=1-t*t
    logcosh=np.logaddexp(x,-x)-np.log(2.)
    f=logcosh.copy() if np.ndim(logcosh) else logcosh
    # A separate physical mother has f' a convex combination of odd
    # powers; coefficients may have either sign when strict monotonicity holds.
    coeff=k
    powers=(3,5,7,9,11)
    f1=0*t;f2=0*t;f3=0*t
    f=0*t
    for coeff_i,a in zip(coeff,powers):
        base=logcosh
        for j in range(1,(a+1)//2):base=base-t**(2*j)/(2*j)
        f+=coeff_i*base
        f1+=coeff_i*t**a
        f2+=coeff_i*a*t**(a-1)*u
        f3+=coeff_i*a*((a-1)*t**(a-2)*u*u-2*t**a*u)
    v=-2*B*f1;vp=-2*B*f2;vpp=-2*B*f3
    Q=B*f2/2-B*B*f1*f1
    Qp=B*f3/2-2*B*B*f1*f2
    return np.exp(-2*B*f),v,vp,vpp,Q,Qp


class Profile:
    def __init__(self,k,B):
        self.k,self.B=k,B
        def rhs(x,y):
            a=scalar(x,k,B)[4]
            return y[1],-a*y[0],1/y[0]**2
        self.end=24/B
        self.ode=solve_ivp(rhs,(0,self.end),[1,0,0],dense_output=True,method="DOP853",
                           atol=1.2e-13,rtol=2e-12)
        if not self.ode.success:raise ValueError(self.ode.message)
    def fields(self,x,L):
        k,B=self.k,self.B
        g,gp,I=self.ode.sol(x);r=1/g;u=gp/g
        h,v,vp,vpp,Q,Qp=scalar(x,k,B)
        up=-Q-u*u;upp=-Qp-2*u*up
        rp=-u*r;rpp=r*(u*u-up)
        a=r*h;ap=a*(v-u);app=a*((v-u)**2+vp-up)
        s=u-v/4;sp=up-vp/4;spp=upp-vpp/4
        b=h*s/L;bp=h*(v*s+sp)/L;bpp=h*((v*v+vp)*s+2*v*sp+spp)/L
        z=L*I;zp=L*r*r;zpp=-2*u*zp
        return r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp


def geometry(y,q,e):
    r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp=[v[:,None] for v in y]
    C=np.cos(2*q);S=np.sin(2*q)
    w=C-.5j*S
    H=r+e*a*w;H1=rp+e*ap*w;H11=rpp+e*app*w
    H2=1j*r-1.5*e*a*S;H22=-r-3*e*a*C-1.5j*e*a*S
    H12=1j*rp-1.5*e*ap*S
    Z=z+e*b*C;Z1=zp+e*bp*C;Z11=zpp+e*bpp*C
    Z2=-2*e*b*S;Z22=-4*e*b*C;Z12=-2*e*bp*S
    # Predicted outward normal is X_q cross X_x in this orientation.
    Nh=1j*(Z2*H1-Z1*H2)
    Nz=np.imag(np.conj(H2)*H1)
    area=np.sqrt(abs(Nh)**2+Nz*Nz)
    Nh=Nh/area;Nz=Nz/area
    dot=lambda h,z:np.real(np.conj(Nh)*h)+Nz*z
    support=dot(H,Z);D=2*np.max(np.hypot(abs(H),Z))
    E=abs(H1)**2+Z1*Z1;F=np.real(np.conj(H1)*H2)+Z1*Z2;G=abs(H2)**2+Z2*Z2
    l,m,n=dot(H11,Z11),dot(H12,Z12),dot(H22,Z22)
    half=(G*l-2*F*m+E*n)/(2*area**2);gauss=(l*n-m*m)/area**2
    curv=abs(half)+np.sqrt(np.maximum(0,half**2-gauss))
    # A weighted dilation gives a sufficient normal-offset support test on
    # the same world and is evaluated separately from principal curvature.
    xx=np.real(np.conj(Nh)*H);zz=Nz*Z;aa=abs(Nh)**2;bb=Nz*Nz
    betas=np.array([.12,.18,.25,.35,.5,.68,.84,1.,1.25,1.6,2.2,3.2,5.,8.])
    weighted=np.array([np.min((xx+t*zz)/(aa+t*bb)) for t in betas])
    ib=np.argmax(weighted)
    actual=2*e*np.max(np.sqrt(a[:,0]**2+b[:,0]**2))
    axis_K=(rp*zpp-zp*rpp)*zp/(r*(rp**2+zp**2)**2)
    wrong=float(np.max(np.where(axis_K<0,gauss,-np.inf)))
    return D,float(weighted[ib]),float(np.max(curv)),float(actual),float(betas[ib]),max(0.,wrong)



from scipy.special import comb
from numpy.polynomial import Polynomial
from functools import lru_cache
from scipy.stats import qmc


@lru_cache(2500)
def coeff(par):
    p=Polynomial([0.])
    t=Polynomial([0.,1.]);u=1-t
    for i,h in enumerate((*par,1.)):p+=h*comb(4,i)*t**i*u**(4-i)
    return tuple(p.coef)




from scipy.optimize import least_squares
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
from numpy.polynomial.chebyshev import chebvander,chebval,chebder


class Frozen:
    def __init__(self):
        self.bern=(1.4375,.546,.502,.565)
        self.B,self.L,self.e=.5704,.2415,.332
        self.profile=Profile(coeff(self.bern),self.B)
        self.period=2*np.pi
        q=np.linspace(0,2*np.pi,16385)
        a=cumulative_trapezoid(self.speed(q),q,initial=0)
        self.mean=a[-1]/(2*np.pi)
        a/=self.mean
        self.grid=q[:-1];self.arcmat=a[:-1];self.cache={}
        self.arcl=CubicSpline(q,a-q,bc_type="periodic")
        self.inv=CubicSpline(a,q-a,bc_type="periodic")
    def curve(self,q,t):
        if t not in self.cache:
            v=self.grid
            turning=(1-t)*(v+np.arctan(1.5*self.e*np.sin(2*v)))+t*self.arcmat
            tangent=1j*self.speed(v)*np.exp(1j*turning)
            freqs=np.fft.fftfreq(len(v))*len(v)
            inv=np.zeros(len(v),dtype=complex);inv[1:]=1/(1j*freqs[1:])
            pos=np.fft.ifft(np.fft.fft(tangent)*inv)
            self.cache[t]=CubicSpline(np.r_[v,2*np.pi],np.r_[pos,pos[0]],bc_type="periodic")
        ar=q+self.arcl(q%(2*np.pi))
        turn=(1-t)*(q+np.arctan(1.5*self.e*np.sin(2*q)))+t*ar
        return self.cache[t](q%(2*np.pi)),1j*self.speed(q)*np.exp(1j*turn)
    def speed(self,q):
        return np.sqrt(1+2.25*self.e**2*np.sin(2*q)**2)
    def sector(self,th,q,t):
        w=t*np.pi/4
        u=q+self.arcl(q%(2*np.pi))+w
        v=u+self.inv(u%(2*np.pi))
        vu=self.speed(q)/self.speed(v)
        s,c=np.sin(th)[:,None],np.cos(th)[:,None]
        chi=(1-s**4)**3
        cp=-12*s**3*c*(1-s**4)**2
        off=v-q-w
        return q+w+chi*off,cp*off,1+chi*(vu-1)
    def data(self,th):
        x=np.arcsinh(np.tan(th))/self.B
        xp=1/(self.B*np.cos(th))
        return self.profile.fields(x,self.L),xp



from scipy.optimize import brentq
from numpy.polynomial.chebyshev import Chebyshev


def polar(f,r):
    g0=f.profile.ode
    x=np.array([brentq(lambda x:1/g0.sol(x)[0]-a,2.5,f.profile.end) for a in r])
    g,d,I=g0.sol(x);u=d/g;h,hh,hp,hpp,Q,Qp=scalar(x,coeff(f.bern),f.B)
    p=-hh/2;pp=-hp/2;ppp=-hpp/2
    up=-Q-u*u;w=u+p/2;wp=up+pp/2;wpp=-Qp-2*u*up+ppp/2
    A=1+2*p/u;A2=2*p*A/u-2*(pp*u-p*up)/u**3
    J=(2*p*w-wp)/(f.L*u);Jp=(2*pp*w+2*p*wp-wpp)/(f.L*u)-J*up/u
    J2=(2*p/u-1)*J-Jp/u;k=h*g*g
    return [v[:,None] for v in (r,k,u,w,A,A2,J,J2,up,f.L*I)]


def triple(h,z):
    return np.stack(np.broadcast_arrays(np.real(h),np.imag(h),z),-1)


class Disk:
    def __init__(self,f,X,n,m,nr,nq,hold=False):
        self.R=1/f.profile.ode.sol(X)[0];self.f=f
        # Physical pole handled by disk-polynomial regularity; no polar division there.
        y=np.r_[(np.arange(nr)+(.283 if hold else .5))/nr,1.]
        r,k,u,w,A,A2,J,J2,up,z=polar(f,self.R*y)
        q=(np.arange(nq)+(.187 if hold else 0))*2*np.pi/nq
        self.q=q
        s,c=np.sin(2*q),np.cos(2*q);e=f.e;L=f.L;h=r*r*k;ev=e*r*k
        U=triple(1+e*h*A*(c-.5j*s),r*(-L/u+e*k*J*c))
        V=triple(1j-1.5*e*h*s,-2*ev*w*s/L)
        UU=triple(ev*A2*(c-.5j*s),-L/u-L*up/u**3+e*k*J2*c)
        UV=triple(-1.5*ev*(A-1)*s,-2*e*k*(J-w/L)*s)
        VV=triple(ev*((A-3)*c-.5j*(A+3)*s),-L/u+e*k*(J-4*w/L)*c)
        dot=lambda a,b:np.sum(a*b,axis=-1)
        aa,ab,bb=dot(U,U),dot(U,V),dot(V,V);N=np.cross(U,V);det=dot(N,N)
        N=N/np.sqrt(det)[...,None];l,mm,nn=[dot(N,v) for v in (UU,UV,VV)]
        self.K=(l*nn-mm*mm)/det;self.det=det;self.aa=aa;self.ab=ab;self.bb=bb
        if self.K.min()<=0:raise ValueError("positive metric disk")
        def christ(T):
            a,b=dot(T,U),dot(T,V)
            return (bb*a-ab*b)/det,(aa*b-ab*a)/det
        self.conn=[christ(M) for M in (UU,UV,VV)]
        def record(dr,dq,h0,h1,h2):
            dr,dq=np.broadcast_arrays(dr,dq,aa)[0:2]
            H=[t-g0*dr-g1*dq for t,(g0,g1) in zip((h0,h1,h2),self.conn)]
            return np.array([dr,dq,*H])
        self.z=record(L*r/u,0,L/u+L*up/u**3,0,L/u)
        self.b=record(-r*k*J*c,2*r*k*w*s/L,-k*J2*c,2*k*(J-w/L)*s,-k*(J-4*w/L)*c)
        self.iz=z;self.ib=r*r*k*w/L*c
        self.B=[];self.W=[];self.labs=[]
        Y=np.polynomial.Polynomial([0.,1.])
        for j in range(0,2*m+1,2):
            for i in range(n):
                T=Chebyshev.basis(i).convert(kind=np.polynomial.Polynomial)
                F=(1-Y**2)*Y**j*T(2*Y**2-1)
                b0=F(y)[:,None];b1=F.deriv(1)(y)[:,None];b2=F.deriv(2)(y)[:,None]
                yy=y[:,None];cs=np.cos(j*q);sn=np.sin(j*q)
                self.B.append(record(self.R*b1*cs,-self.R*j*b0/yy*sn,b2*cs,
                     -j*(b1/yy-b0/yy**2)*sn,(b1/yy-j*j*b0/yy**2)*cs))
                self.W.append(self.R**2*b0*cs)
                self.labs.append((j,i))
        self.B=np.moveaxis(np.array(self.B),0,-1);self.W=np.moveaxis(np.array(self.W),0,-1)
    def deriv(self,a,b):return (self.bb*a*a-2*self.ab*a*b+self.aa*b*b)/self.det
    def state(self,v,amp):
        G=self.z+amp*self.b+self.B@v
        a,b,l,m,n=G
        norm=self.deriv(a,b);J=l*n-m*m
        H=(self.bb*l-2*self.ab*m+self.aa*n)/(2*self.det)
        return G,norm,J,H
    def calc(self,v,amp,jac=False):
        G,norm,J,H=self.state(v,amp);a,b,l,m,n=G
        if not jac:return ((J/(self.det*self.K) + norm-1.)).ravel()
        A,B,L,M,N=self.B
        Z=lambda z:z[...,None]
        D=(Z(n)*L+Z(l)*N-2*Z(m)*M)/Z(self.det*self.K)
        P=2*(Z(self.bb*a-self.ab*b)*A+Z(self.aa*b-self.ab*a)*B)/Z(self.det)
        return (D+P).reshape(-1,len(v))
    def audit(self,v,amp):
        G,norm,J,H=self.state(v,amp);a,b,l,m,n=G
        grad=np.sqrt(np.maximum(norm,0))
        disc=np.maximum(0,H*H-J/self.det)
        C=np.max((abs(H)+np.sqrt(disc))/np.sqrt(np.maximum(1e-12,1-norm)))
        dn=-(self.bb*a-self.ab*b)/np.sqrt(self.bb*self.det)
        # Use full complex Fourier coefficients; q starts at an explicit offset.
        hat=np.fft.rfft(dn[-1])/len(self.q)*np.exp(-1j*np.arange(len(self.q)//2+1)*self.q[0])
        return dict(res=float(np.max(abs(self.calc(v,amp)))),capC=float(C),maxgrad=float(grad.max()),
                    min_hessian=float(np.min(H-np.sqrt(disc))),dn_lo=float(dn[-1].min()),dn_hi=float(dn[-1].max()),
                    Neumann=[[float(x.real),float(x.imag)] for x in hat],
                    omitted_DN=float(np.sum(abs(hat[17:]))*2))


def main():
    X=float(os.environ["SCIENCE_INPUT"]);f=Frozen();out=dict(X=X,stages=[])
    amps=(.332,.331,.32,.28,.24,.16,.08,0.)
    past={}
    for n,m,nr,nq in ((3,3,17,48),(5,5,24,64),(7,7,32,96),(9,9,38,112)):
        disk=Disk(f,X,n,m,nr,nq);hold=Disk(f,X,n,m,2*nr+1,2*nq,True)
        old=np.zeros(len(disk.labs));stage=[]
        for i,amp in enumerate(amps):
            start=np.array([past.get(amp,{}).get(l,0) for l in disk.labs]) if past else old
            if not stage and not past:
                delta=np.random.default_rng(68401).normal(size=len(start));delta/=np.linalg.norm(delta);h=2e-7
                err=np.max(abs((disk.calc(start+h*delta,amp)-disk.calc(start-h*delta,amp))/(2*h)-disk.calc(start,amp,True)@delta))
                if err>4e-6:raise ValueError(("derivative check",err))
            v=least_squares(lambda z:disk.calc(z,amp),start,jac=lambda z:disk.calc(z,amp,True),
                    xtol=2e-13,ftol=2e-13,gtol=1e-12,x_scale="jac",max_nfev=60)
            old=v.x
            audit=hold.audit(v.x,amp)
            stage.append(dict(alpha=amp,co=v.x.tolist(),nfev=v.nfev,**audit))
            if amp==0 or i==0:print("D4_DISK_DN",X,n,m,amp,audit["res"],audit["capC"],
                        audit["maxgrad"],audit["dn_lo"],audit["dn_hi"],audit["omitted_DN"],flush=True)
        past={s["alpha"]:dict(zip(disk.labs,s["co"])) for s in stage}
        out["stages"].append(dict(n=n,m=m,labels=disk.labs,rows=stage))
        Path("disk_to_normal.json").write_text(json.dumps(out,allow_nan=False)+"\n")
if __name__=="__main__":main()
