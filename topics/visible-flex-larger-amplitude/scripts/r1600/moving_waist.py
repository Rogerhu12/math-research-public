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


def triple(h,z):
    return np.stack(np.broadcast_arrays(h.real,h.imag,z),axis=-1)


class TimeSlice:
    def __init__(self,f,th,q,time,n,m):
        data,xp=f.data(th)
        r,rp,_,a,ap,_,b,bp,_,z,zp,_=data
        r0=r[:,None]
        ds=(xp*np.hypot(rp,zp))[:,None]
        e=f.e
        C,S=np.cos(2*q),np.sin(2*q)
        Q=q[None,:]+np.zeros((len(th),1))+time*np.pi/4
        Qt=np.zeros_like(Q);Qq=np.ones_like(Q)
        def first(angle,k):
            co,si=np.cos(2*angle),np.sin(2*angle)
            h=co-.5j*si
            Fth=triple(xp[:,None]*(rp[:,None]+k*ap[:,None]*h),
                       xp[:,None]*(zp[:,None]+k*bp[:,None]*co))
            Fq=triple(1j*r[:,None]-1.5*k*a[:,None]*si,-2*k*b[:,None]*si)
            return Fth,Fq
        S0,T0=first(q[None,:],e)
        self.target=self.gram(S0/ds[...,None],T0/r0[...,None])
        k=(1-time)*e;P,J=first(q[None,:],k)
        gc,gcq=f.curve(q,time)
        rot=np.exp(-1j*q)
        offset=gc*rot-(1+k*(np.cos(2*q)-.5j*np.sin(2*q)))
        offset_q=gcq*rot-(1j-1.5*k*np.sin(2*q))
        s=np.sin(th);c=np.cos(th)
        chi=(1-s**4)**3;cp=-12*s**3*c*(1-s**4)**2
        self.U=(P+triple(cp[:,None]*offset[None,:],0))/ds[...,None]
        self.V=(J+triple(chi[:,None]*offset_q[None,:],0))/r0[...,None]
        self.weights=[];u=[];v=[]
        s,c=np.sin(th),np.cos(th);var=2*s*s-1
        pol=chebvander(var,n-1)
        dpol=np.column_stack([chebval(var,chebder(w)) for w in np.eye(n)])*(4*s*c)[:,None]
        for parity in (0,1):
            for k in range(0,2*m+1,2):
                terms=[("h",1+k)]+([("h",1-k)] if k else [])+([("z",k)] if (k or parity==0) else [])
                for tag,j in terms:
                    order=4 if tag=="h" else 3
                    p=abs(j)
                    wt=s**order*c**p
                    dwt=order*s**(order-1)*c**(p+1)
                    if p:dwt-=p*s**(order+1)*c**(p-1)
                    if tag=="h":
                        Y=np.exp(1j*(j-1)*Q)*(1j if parity else 1.)
                        phi=triple(Y,0);phiq=triple(1j*j*Y,0)
                    else:
                        Y=np.sin(j*Q) if parity else np.cos(j*Q)
                        Yq=j*np.cos(j*Q) if parity else -j*np.sin(j*Q)
                        phi=triple(0j*Y,Y);phiq=triple(0j*Y,Yq)
                    for i in range(n):
                        F=(wt*pol[:,i])[:,None,None]
                        Fp=(dwt*pol[:,i]+wt*dpol[:,i])[:,None,None]
                        u.append((Fp*phi+F*phiq*Qt[...,None])/ds[...,None])
                        v.append(F*phiq*Qq[...,None]/r0[...,None])
                        self.weights.append((parity,tag,j,i))
        self.BU=np.moveaxis(np.array(u),0,-1)
        self.BV=np.moveaxis(np.array(v),0,-1)
        self.even=np.array([i for i,l in enumerate(self.weights) if l[0]==0])
        self.odd=np.array([i for i,l in enumerate(self.weights) if l[0]==1])
    @staticmethod
    def gram(S,T):
        return np.stack((np.sum(S*S,axis=-1),np.sum(S*T,axis=-1),np.sum(T*T,axis=-1)))
    def whiten(self,delta):
        a,b,c=self.target
        if delta.ndim==4:a,b,c=a[...,None],b[...,None],c[...,None]
        D=a*c-b*b
        U,V,W=delta
        p=U/a
        return np.stack((p,(V-b*p)/np.sqrt(D),(a*W-2*b*V+b*b*p)/D))
    def eval(self,coef,jac=False):
        S=self.U+self.BU@coef;T=self.V+self.BV@coef
        if not jac:return self.whiten(self.gram(S,T)-self.target)
        prod=lambda X,Y:np.einsum("abc,abck->abk",X,Y)
        return self.whiten(np.stack((2*prod(S,self.BU),prod(S,self.BV)+prod(T,self.BU),2*prod(T,self.BV))))


def weights(t):
    return t,4*t*(1-t),4*t*(1-t)


def unpack(sl,vec,t):
    u,v,w=weights(t);ev,od=sl.even,sl.odd;m=len(ev)
    out=np.zeros(len(sl.weights));out[ev]=u*vec[:m]+v*vec[m:2*m];out[od]=w*vec[2*m:]
    return out


def full(sl,vec,t,jac=False):
    coef=unpack(sl,vec,t)
    x=sl.eval(coef,jac)
    if not jac:return x.ravel()
    u,v,w=weights(t)
    return np.concatenate((u*x[...,sl.even],v*x[...,sl.even],w*x[...,sl.odd]),axis=-1).reshape(-1,len(vec))


def grid(nt,nq,offset=0):
    th=np.r_[0,(np.arange(nt)+(.389 if offset else .5))*np.pi/(2*nt)]
    q=(np.arange(nq)+(.231 if offset else 0))*np.pi/nq
    return th,q


def main():
    f=Frozen();out=dict(frozen=[*f.bern,f.B,f.L,f.e],stages=[])
    x=np.unique(np.r_[np.linspace(0,5,321),np.linspace(5,16/f.B,181)])
    D,p,C,M,beta,wrong=geometry(f.profile.fields(x,f.L),np.linspace(0,np.pi/2,121),f.e)
    out["initial_sample"]=[D,p,C,M,beta,wrong]
    old={}
    for n,m,nt,nq,ns,budget in ((3,3,14,22,4,48),(4,4,19,30,5,50),(5,5,23,42,6,50)):
        th,q=grid(nt,nq);times=np.linspace(0,1,ns+1)[1:]
        slices=[TimeSlice(f,th,q,t,n,m) for t in times]
        sl=slices[-1];ev,od=sl.even,sl.odd
        labels=[("even",*sl.weights[i]) for i in ev]+[("middle",*sl.weights[i]) for i in ev]+[("odd",*sl.weights[i]) for i in od]
        v=np.array([old.get(l,0.) for l in labels])
        fun=lambda v:np.concatenate([full(s,v,t) for s,t in zip(slices,times)])
        jac=lambda v:np.vstack([full(s,v,t,True) for s,t in zip(slices,times)])
        if not old:
            w=np.random.default_rng(41123).normal(size=len(v));w/=np.linalg.norm(w)
            h=1e-6
            test=np.max(abs((fun(v+h*w)-fun(v-h*w))/(2*h)-jac(v)@w))
            if test>1e-6:raise RuntimeError(("analytic derivative",test))
            zero=TimeSlice(f,th,q,0,n,m)
            if np.max(abs(zero.eval(np.zeros(len(zero.weights)))))>1.e-11:raise RuntimeError("initial isometry")
        sol=least_squares(fun,v,jac=jac,x_scale="jac",max_nfev=budget,
                          ftol=2e-10,xtol=2e-10,gtol=1e-10,bounds=(-3.,3.))
        old=dict(zip(labels,sol.x));del slices
        th,q=grid(2*nt+1,2*nq,1);rows=[]
        for t in np.linspace(0,1,17):
            sl=TimeSlice(f,th,q,t,n,m)
            res=sl.eval(unpack(sl,sol.x,t))
            rows.append([float(t),*np.max(abs(res),axis=(1,2)).tolist()])
        out["stages"].append(dict(n=n,m=m,nfev=sol.nfev,coeff=sol.x.tolist(),labels=labels,rows=rows))
        print("COMPATIBLE_MOVING_WAIST",n,m,sol.nfev,np.max(rows,axis=0)[1:].tolist(),out["initial_sample"],flush=True)
        Path("moving_cell.json").write_text(json.dumps(out,allow_nan=False)+"\n")


if __name__=="__main__":main()
