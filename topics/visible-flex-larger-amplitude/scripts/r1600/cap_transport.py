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



def geometry_at(f,x,q):
    y=f.profile.fields(np.array([x]),f.L)
    r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp=[float(t[0]) for t in y]
    e=f.e;S=np.sin(2*q);C=np.cos(2*q);h=C-.5j*S
    def v(x,z):
        return np.stack(np.broadcast_arrays(np.real(x),np.imag(x),z),axis=-1)
    U=v(rp+e*ap*h,zp+e*bp*C);V=v(1j*r-1.5*e*a*S,-2*e*b*S)
    A=v(rpp+e*app*h,zpp+e*bpp*C);D=v(1j*rp-1.5*e*ap*S,-2*e*bp*S)
    E=v(-r-3*e*a*C-1.5j*e*a*S,-4*e*b*C)
    dot=lambda a,b:np.sum(a*b,axis=-1)
    aa,ab,bb=dot(U,U),dot(U,V),dot(V,V)
    N=np.cross(V,U);area=np.linalg.norm(N,axis=-1);N=N/area[:,None]
    det=area**2
    def christ(H):
        a,b=dot(H,U),dot(H,V)
        return (bb*a-ab*b)/det,(aa*b-ab*a)/det
    ax,aq=christ(A);dx,dq=christ(D);ex,eq=christ(E)
    l,m,n=[dot(N,H)/r**2 for H in (A,D,E)]
    return np.array((l,m,n,aa/r**2,ab/r**2,bb/r**2,dx-eq,dq-2*rp/r,-ex,-dx,ax-dq-2*rp/r,aq))


def initial_data(f,alpha,q):
    v=f.grid
    speed=np.sqrt(1+2.25*alpha**2*np.sin(2*v)**2)
    tt=np.r_[v,2*np.pi];spe=np.r_[speed,speed[0]]
    ar=cumulative_trapezoid(spe,tt,initial=0.)
    mean=ar[-1]/(2*np.pi);ar/=mean
    inv=CubicSpline(ar,tt-ar,bc_type="periodic")
    fixed=q+f.arcl(q%(2*np.pi))
    Q=fixed+inv(fixed%(2*np.pi))
    U=1+2.25*alpha**2*np.sin(2*Q)**2
    return -(U+3*alpha*np.cos(2*Q))/U**1.5*f.speed(q)**2*mean/f.mean


def run(f,order,amp,grid,field):
    nq=4*order;q=2*np.pi*np.arange(nq)/nq
    k=np.fft.fftfreq(nq)*nq;mask=(abs(k)<=order)
    def project(y):return np.fft.ifft(np.fft.fft(y,axis=-1)*mask,axis=-1).real
    def deriv(y):return np.fft.ifft(1j*k*np.fft.fft(y,axis=-1),axis=-1).real
    n0=initial_data(f,amp,q)-field(0)[2];seed=np.vstack((n0,0*n0))
    class Stop(Exception):pass
    def rhs(x,Y,return_info=False):
        l,m,n,a,b,c,A,B,C,D,E,G=field(x)
        dn,dm=Y;N=n+dn;M=m+dm
        if N.max()>-.00025:raise Stop("parallel component near zero")
        dl=(2*m*dm+dm**2-l*dn)/N
        S=l+dl;det=a*c-b*b
        H=(c*S-2*b*M+a*N)/(2*det);K=(l*n-m*m)/det
        radius=abs(H)+np.sqrt(np.maximum(0,H**2-K))
        if np.max(radius)>4.2:raise Stop("physical curvature over 4.2")
        if np.max(abs(Y))>70:raise Stop("field box")
        raw=np.vstack((deriv(dm)+A*dm+B*dn+C*dl,
                       deriv(dl)+D*dl+E*dm+G*dn))
        if return_info:
            loss=np.max(abs(raw-project(raw)))
            speed=np.max((abs(M)+np.sqrt(abs(l*n-m*m)))/abs(N))
            return dict(C=float(radius.max()),loss=float(loss),speed=float(speed),
                  nmax=float(N.max()),delta=float(abs(Y).max()),Kmin=float(K.min()),Kmax=float(K.max()))
        return project(raw)
    x=0.;Y=seed.copy();last=0.;reason="polar audit x=16"
    rows=[];steps=0;worst=0
    while x<16-1e-11:
        info=rhs(x,Y,True)
        worst=max(worst,info["loss"])
        if x>=last-1e-9:
            rows.append(dict(x=x,**info));last+=.25
        step=min(1/48,.27/(order*max(1,info["speed"])),16-x)
        accepted=False
        for retry in range(8):
            try:
                k1=rhs(x,Y);k2=rhs(x+step/2,Y+k1*step/2)
                k3=rhs(x+step/2,Y+k2*step/2);k4=rhs(x+step,Y+k3*step)
                trial=Y+step/6*(k1+2*k2+2*k3+k4)
                rhs(x+step,trial,True);accepted=True;break
            except Stop as err:
                reason=str(err);step/=2
        if not accepted or step<1.e-8:break
        x+=step;Y=trial;steps+=1
        if steps>=200000:reason="fixed integration-step budget";break
    if x>=16-1.e-10:reason="polar audit x=16"
    lastinfo=rhs(x,Y,True)
    row=dict(order=order,alpha=amp,last_x=x,steps=steps,reason=reason,last=lastinfo,
             max_unprojected_rhs=worst,trajectory=rows,delta=Y.tolist())
    return row


def main():
    order=int(os.environ["SCIENCE_INPUT"]);f=Frozen()
    q=2*np.pi*np.arange(4*order)/(4*order)
    x=np.linspace(0,16,4097)
    vals=np.array([geometry_at(f,float(xx),q) for xx in x])
    field=CubicSpline(x,vals,axis=0)
    sub=x[1::367]-.00071
    interp=max(float(np.max(abs(field(xx)-geometry_at(f,float(xx),q)))) for xx in sub)
    if interp>2.e-6:raise RuntimeError(("controlled metric coefficient interpolation",interp))
    rows=[]
    for amp in (.33199,.331,.32,.29,.24,.16,.08,0.):
        row=run(f,order,amp,x,field);rows.append(row)
        print("DIRECT_D4_SIGNED_CAP",order,amp,row["last_x"],row["reason"],
              row["last"]["C"],row["max_unprojected_rhs"],flush=True)
        Path("cap_transport.json").write_text(json.dumps(dict(interp=interp,rows=rows),allow_nan=False)+"\n")
if __name__=="__main__":main()
