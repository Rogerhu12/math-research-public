"""Two independently sliding Enneper caps with a real common axial center stroke.
The unknown is one full Cartesian connecting film including the initial bridge.
No waist cut and no reflection across the waist. Equal-time quadrature.
"""
import os,sys,time,json,hashlib
import numpy as np
from numpy import sin,cos,pi
from scipy.interpolate import BSpline
from scipy.optimize import minimize
from scipy.spatial.distance import cdist
from numpy.polynomial.chebyshev import chebvander
word=int(os.environ["HIGHER_POWER"])
K,a,Z,gap,gamma,N,J,T,penalty=[
 (3.25,.46,2.7,.86,.42,13,6,6,.03),
 (3.65,.39,2.57,1.10,.28,14,6,7,.07),
 (3.08,.48,2.73,.80,.56,16,8,7,.008),
 (3.42,.45,2.58,.85,.36,15,8,6,.15)][word]
L,R=11.,3.
degree=5
knots=np.r_[np.zeros(degree),np.linspace(0,1,N+1),np.ones(degree)]
M=len(knots)-degree-1
SB=BSpline(knots,np.eye(M),degree)
D=np.vstack([SB(x,k) for x in [0.,1.] for k in range(3)])
ix=np.r_[0:3,M-3:M]
dual=np.linalg.inv(D[:,ix])
assert np.max(abs(D[:,3:-3]))<1e-11
modes=np.r_[0,1:J+1,1:J+1]
H=len(modes)
valid=(modes[:,None]%2==np.array([1,1,0]))
scaling=valid/(1.+(modes[:,None]/2.8)**2)
sh=(T+1,M-6,H,3)
def ang(u,d=0):
    h=np.arange(1,J+1)
    ph=u[:,None]*h+d*pi/2
    return np.column_stack((np.ones(len(u))*(d==0),cos(ph)*h**d,sin(ph)*h**d))
def cap(t,u,i,v=a):
    # v dimension broadcasts against times and angles
    sgn=1-2*i
    t=np.array(t)[:,None]
    phase=.5*(pi-sgn*gamma)*t
    r=np.exp(-1j*u)
    k=np.exp(1j*(3*u+4*phase))
    w=cos(2*(u+phase))
    def xyz(h,z):
        h,z=np.broadcast_arrays(h,z)
        return np.stack([h.real,h.imag,sgn*z],axis=-1)
    return (xyz(K*(v*r-v**3*k/3),Z+gap*t+K*v*v*w),
            xyz(K*(r-v*v*k),2*K*v*w),
            xyz(-2*K*v*k,2*K*w))
def lips(t):
    u=np.arange(32)*2*pi/32
    ans=[]
    for i in (0,1):
        f,fr,frr=cap(t,u,i)
        z=(1-2*i)*L/(K*(1+a*a))
        ans.extend([f,z*fr,z*z*(frr-2*a*fr/(1+a*a))])
    mat=np.linalg.pinv(ang(u))
    return np.einsum('ij,jtuk,mu->timk',dual,np.array(ans),mat,optimize=True)
def gram(A,B):
    return (A*B).sum(-1,keepdims=True)
class Design:
    def __init__(self,t,x,u):
        self.t=t;self.x=x;self.u=u
        self.b=chebvander(2*t-1,T)
        self.jets=lips(t)
        self.p=[np.ascontiguousarray(SB(x,k)/L**k) for k in range(3)]
        self.q=[np.ascontiguousarray(ang(u,k)/R**k) for k in range(3)]
        self.target=(K*a*(1+a*a)+(3.64-K*a*(1+a*a))*sin(pi*x))**2/R**2
    def coeff(self,y):
        A=(self.b@y.reshape(T+1,-1)).reshape(-1,*sh[1:])*scaling
        C=np.empty((len(self.t),M,H,3))
        C[:,3:-3]=A;C[:,ix]=self.jets
        return C
    def jet(self,C,k,l):
        return self.q[l]@(self.p[k]@C.reshape(len(self.t),M,-1)).reshape(len(self.t),len(self.x),H,3)
    def adj(self,g,k,l):
        g=(self.q[l].T@g).reshape(len(self.t),len(self.x),H*3)
        return (self.p[k][:,3:-3].T@g).reshape(len(self.t),*sh[1:])
    def fun(self,y,tube):
        C=self.coeff(y)
        U=self.jet(C,1,0); V=self.jet(C,0,1)
        A=gram(U,U); B=gram(U,V); D=gram(V,V)
        n=A.size
        diff=lambda s:s-s.mean(axis=0,keepdims=True)
        E,F,G=map(diff,[A,B,D])
        reg=.002
        dr=D-self.target[None,:,None,None]
        val=np.sum(E*E+2*F*F+G*G+reg*((A-1)**2+dr**2))
        dU=4*((E+reg*(A-1))*U+F*V)
        dV=4*((G+reg*dr)*V+F*U)
        det=A*D-B*B
        low=np.minimum(0,det-.18)
        val+=.8*np.sum(low**2)
        dU+=3.2*low*(D*U-B*V)
        dV+=3.2*low*(A*V-B*U)
        UU=self.jet(C,2,0);UV=self.jet(C,1,1);VV=self.jet(C,0,2)
        sreg=.00003
        val+=sreg*(np.sum(UU**2)+2*np.sum(UV**2)+np.sum(VV**2))
        dUU=2*sreg*UU;dUV=4*sreg*UV;dVV=2*sreg*VV
        normal=np.cross(U,V)/np.sqrt(np.maximum(det,1e-29))
        for i,j in [(1.,0.),(0.,1.),(.7071067811865476,.7071067811865476),(.7071067811865476,-.7071067811865476)]:
            v=i*U+j*V
            w=i*i*UU+2*i*j*UV+j*j*VV
            q=gram(w,normal)
            err=np.maximum(abs(q)-.92*gram(v,v),0)
            val+=tube*np.sum(err**2)
            g=2*tube*err
            h=(g*np.sign(q))*normal
            wx=gram(w,U);wy=gram(w,V);di=1/np.maximum(det,1e-29)
            dU-=h*((D*wx-B*wy)*di)+1.84*i*g*v
            dV-=h*((A*wy-B*wx)*di)+1.84*j*g*v
            dUU+=i*i*h;dUV+=2*i*j*h;dVV+=j*j*h
        gc=self.adj(dU,1,0)+self.adj(dV,0,1)+self.adj(dUU,2,0)+self.adj(dUV,1,1)+self.adj(dVV,0,2)
        dg=(self.b.T@(scaling*gc).reshape(len(self.t),-1)).ravel()
        return val/n,dg/n
def initial():
    y=np.zeros(sh)
    x=np.array([knots[i+1:i+degree+1].mean() for i in range(3,M-3)])
    rad=K*a+(3.64-K*a)*sin(pi*x)
    y[0,:,1,0]=rad/scaling[1,0]
    y[0,:,J+1,1]=-rad/scaling[J+1,1]
    y[0,:,0,2]=(Z+.5*gap)*cos(pi*x)
    y[1,:,0,2]=.5*gap*cos(pi*x)
    return y.ravel()
def frame_jets(C,dsg):
    U,V=[dsg.jet(C,*ij) for ij in [(1,0),(0,1)]]
    A,B,D=gram(U,U),gram(U,V),gram(V,V);g=np.concatenate([A,B,D],-1)
    det=A*D-B*B
    N0=np.cross(U,V)/np.sqrt(np.maximum(det,1.e-29))
    l,m,n=[gram(N0,dsg.jet(C,*ij)) for ij in [(2,0),(1,1),(0,2)]]
    mean=(D*l-2*B*m+A*n)/(2*det)
    kap=abs(mean)+np.sqrt(np.maximum(0,mean**2-(l*n-m*m)/det))
    return g,det,kap
t0=time.time()
dsg=Design(np.linspace(0,1,T+4),np.linspace(0,1,3*N+1),np.arange(2*J+4)*pi/(2*J+4))
y=initial()
rng=np.random.default_rng(1704)
v=rng.normal(size=len(y));v/=np.linalg.norm(v)
eps=1.e-5
cost,diff=dsg.fun(y,penalty)
ad=diff.dot(v); fd=(dsg.fun(y+eps*v,penalty)[0]-dsg.fun(y-eps*v,penalty)[0])/(2*eps)
print("GRAD",ad,fd,abs(ad-fd),cost,flush=True)
assert abs(ad-fd)<1.e-6*max(1.,abs(ad))
hist=[]
for steps,pen in [(220,.15*penalty),(560,penalty),(540,penalty)]:
    rs=minimize(lambda x:dsg.fun(x,pen),y,jac=True,method="L-BFGS-B",options={"maxiter":steps,"maxcor":18,"ftol":1e-14,"gtol":1e-10,"maxls":40})
    y=rs.x
    hist.append([int(rs.nit),int(rs.nfev),float(rs.fun),float(np.linalg.norm(rs.jac)),str(rs.message)])
    print("SOLVE",word,hist[-1],time.time()-t0,flush=True)
t=np.linspace(0,1,4*T+5)
d2=Design(t,np.linspace(0,1,8*N+1),np.arange(4*J+4)*pi/(4*J+4))
C=d2.coeff(y)
g,det,kap=frame_jets(C,d2)
g0=g[0]
err=abs(g-g0[None])/np.maximum(np.stack([g0[...,0],np.sqrt(g0[...,0]*g0[...,2]),g0[...,2]],-1),1.e-14)
A0=err.max(axis=(0,1,2))
d3=Design(np.array([0.]),np.linspace(0,1,73),np.arange(80)*2*pi/80)
F=d3.jet(d3.coeff(y),0,0).reshape(-1,3)
for i in range(2):
    F=np.vstack((F,cap([0.],d3.u,i,np.linspace(0,a,14)[:,None])[0].reshape(-1,3)))
D0=max(cdist(F[j:j+256],F).max() for j in range(0,len(F),256))
mark=gap+2*K*a*a*cos(gamma/2)
print("FULL",word,*A0,float(err[-1].max()),det.min(),kap.max(),D0,mark,mark/D0,1/(D0*kap.max()),flush=True)
fn="actual-film.npz"
np.savez_compressed(fn,control=y.reshape(sh),word=word,knots=knots,history=json.dumps(hist),maxima=err.max(axis=(1,2)),kmax=kap.max(axis=(1,2)),detmin=det.min(axis=(1,2)),D0=D0,mark=mark)
data=open(fn,"rb").read()
print("DIGEST",len(data),hashlib.sha256(data).hexdigest())
