"""Three rotating nonconvex arms on a closed arclength waist, joined
through a single free Cartesian annulus to an exact moving pole.
The other hemisphere is its space reflection. All times share coefficients.
"""
import os, json, time, hashlib
import numpy as np
from numpy import sin, cos, pi, exp
from numpy.polynomial.chebyshev import chebvander
from scipy.special import jv
from scipy.interpolate import BSpline
from scipy.optimize import minimize
from scipy.spatial.distance import cdist
case=int(os.environ["HIGHER_POWER"])
A,d,B,P,yaw,a,H,C,L,N,J,T,pen=[
 (.735,.020,.027,0.,0.,.33,.95,.60,1.55,11,4,5,.012),
 (.810,-.022,-.026,.055,.10,.41,1.08,1.20,1.56,13,4,6,.024),
 (.76,.014,.020,-.070,-.10,.235,.81,1.50,1.75,12,5,7,.001),
 (.790,.030,-.048,.043,.20,.30,1.04,.20,1.70,14,6,7,.047),
 (.726,.030,.032,.062,-.16,.38,.86,.85,1.44,12,5,6,.070),
 (.814,-.041,.015,-.055,.06,.24,.97,.35,1.60,13,6,6,.006)
][case]
# Mid-latitude material longitude u. Exact waist tangent is
# i exp(i u - i (A+d*t) sin(3*u+pi*t) + i (B*t+P*sin(pi*t)) sin(6*u+2*pi*t)).
# Fourier anti-derivative has zero mean. Whole first cell uses this exact
# time dependence at the clamped end, including its spatial derivatives.
def xyz(w,z):
    w,z=np.broadcast_arrays(w,z)
    return np.stack((w.real,w.imag,z),-1)
def waist(t,u):
    t=np.atleast_1d(t)[:,None]
    u=np.atleast_1d(u)[None,:]
    ang=3*u+pi*t
    A1=A+d*t; B1=B*t+P*sin(pi*t)
    V=1j*exp(1j*(u-A1*sin(ang)+B1*sin(2*ang)))
    W=1j*V*(1-3*A1*cos(ang)+6*B1*cos(2*ang))
    c=np.arange(-22,23);b=np.arange(-12,13)
    coeff=jv(c[None,:],-A1)[:,:,None]*jv(b[None,:],B1)[:,None,:]
    k=(c[:,None]+2*b).ravel()
    M=1+3*k
    z=(coeff.reshape(len(t),-1)*exp(1j*pi*t*k)/M)@exp(1j*M[:,None]*u)
    return [xyz(z,0.),xyz(V,0.),xyz(W,0.)]
def cap(t,u,r):
    e=exp(1j*(yaw*np.array(t)[:,None]+np.array(u)))
    return xyz(r*e,H-.5*C*r*r)
def ends(t,u):
    e=exp(1j*(yaw*t[:,None]+u[None,:]))
    g=1+C*C*a*a
    lips=waist(t,u)
    end=[]
    for j in range(3):
        E=e*1j**j
        poles=[xyz(a*E,(H-.5*C*a*a)*(j==0)),
        xyz(-E*L/np.sqrt(g),L*C*a/np.sqrt(g)*(j==0)),
        xyz(-E*(L**2*C*C*a/g**2),(-L**2*C/g**2)*(j==0))]
        corners=[lips[j],xyz(0*e,L*(j==0)),0*lips[j]]
        end.append(np.stack(corners+poles,axis=1))
    return end
def angular(u,k):
    # column group L: complex horizontal frequencies 1+3j, real vertical multiples of 3
    f=1+3*np.arange(-J,J+1)
    w=exp(1j*u[:,None]*f)*(1j*f)**k
    f=3*np.arange(1,J+1)
    h=exp(1j*u[:,None]*f)*(1j*f)**k
    z=np.column_stack((np.ones(len(u))*(k==0),h.real,h.imag))
    out=np.concatenate([xyz(w,0.),xyz(1j*w,0.),xyz(0*w,z)],axis=1)
    return np.ascontiguousarray(out.transpose(0,2,1).reshape(3*len(u),-1))
degree=5
knots=np.r_[np.zeros(degree),np.linspace(0,1,N+1),np.ones(degree)]
M=len(knots)-degree-1
sb=BSpline(knots,np.eye(M),degree)
ix=np.r_[0:3,M-3:M]
dmat=np.vstack([sb(x,j) for x in (0.,1.) for j in range(3)])
dual=np.linalg.inv(dmat[:,ix])
assert abs(dmat[:,3:-3]).max()<1e-12
K=2*J+1;D=3*K
shape=(T+1,M-6,D)
def dot(u,v): return np.sum(u*v,-1,keepdims=True)
order=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
freq=np.r_[np.tile(1+3*np.arange(-J,J+1),2),0,3*np.arange(1,J+1),3*np.arange(1,J+1)]
pre=1/(1+(freq/4.)**2)
class Grid:
    def __init__(self,t,x,u):
        self.t=t;self.x=x;self.u=u
        self.shape=(len(t),len(x),len(u),3)
        self.ctime=chebvander(2*t-1,T)
        self.bas=[np.ascontiguousarray(sb(x,k)/L**k) for k in range(3)]
        self.ang=[angular(u,k) for k in range(3)]
        boundary=ends(t,u)
        self.lip={}
        for i,j in order:
            self.lip[i,j]=((self.bas[i][:,ix]@dual)@boundary[j].reshape(len(t),6,-1)).reshape(self.shape)
        self.target=(1+(a-1)*x**2.3)[None,:,None,None]**2
    def controls(self,v):
        return (self.ctime@v.reshape(T+1,-1)).reshape(len(self.t),M-6,D)*pre
    def jet(self,c,i,j):
        return ((self.bas[i][:,3:-3]@c)@self.ang[j].T).reshape(self.shape)+self.lip[i,j]
    def adj(self,g,i,j):
        return self.bas[i][:,3:-3].T@(g.reshape(*self.shape[:2],-1)@self.ang[j])
    def loss(self,v,tube,reg):
        c=self.controls(v)
        X,U,V,UU,UV,VV=[self.jet(c,*ij) for ij in order]
        b=dot(U,U);e=dot(U,V);f=dot(V,V)
        n=b.size
        # optimize common metric at all times, twice-weighted real endpoint pair
        wt=np.ones(len(b));wt[[0,-1]]=2;wt=(wt/wt.mean())[:,None,None,None]
        db,de,df=[x-(wt*x).mean(0) for x in (b,e,f)]
        val=np.sum(wt*(db**2+2*de**2+df**2))+reg*np.sum((b-1)**2+(f-self.target)**2+2*e**2)
        B1=wt*db+reg*(b-1);E1=wt*de+reg*e;F1=wt*df+reg*(f-self.target)
        gu=4*(B1*U+E1*V)
        gv=4*(F1*V+E1*U)
        det=b*f-e*e
        low=np.minimum(det-.42*self.target,0)
        val+=2*np.sum(low**2)
        gu+=8*low*(f*U-e*V);gv+=8*low*(b*V-e*U)
        below=np.minimum(X[...,2:3]-.018*self.x[None,:,None,None],0)
        val+=3*np.sum(below**2)
        gx=np.zeros_like(X);gx[...,2:3]=6*below
        sm=reg*.0025
        val+=sm*np.sum(UU*UU+2*UV*UV+VV*VV)
        g1=2*sm*UU;g2=4*sm*UV;g3=2*sm*VV
        di=1/np.maximum(det,1.e-28)
        normal=np.cross(U,V)*np.sqrt(di)
        limit=3.55
        for i,j in [(1.,0.),(0.,1.),(2**-.5,2**-.5),(2**-.5,-2**-.5)]:
            v1=i*U+j*V;v2=i*i*UU+2*i*j*UV+j*j*VV
            q=dot(normal,v2)
            excess=np.maximum(abs(q)-limit*dot(v1,v1),0)
            val+=tube*np.sum(excess**2)
            weight=2*tube*excess
            z=weight*np.sign(q)*normal
            b1=dot(U,v2);b2=dot(V,v2)
            gu-=z*(di*(f*b1-e*b2))+2*limit*i*weight*v1
            gv-=z*(di*(b*b2-e*b1))+2*limit*j*weight*v1
            g1+=i*i*z;g2+=2*i*j*z;g3+=j*j*z
        jac=sum(self.adj(g,*ij) for g,ij in zip([gx,gu,gv,g1,g2,g3],order))
        return val/n,(self.ctime.T@(jac*pre).reshape(len(self.t),-1)).ravel()/n
    def audit(self,v):
        c=self.controls(v)
        X,U,V,UU,UV,VV=[self.jet(c,*ij) for ij in order]
        b,e,f=[dot(a,g) for a,g in ((U,U),(U,V),(V,V))]
        g=np.concatenate([b,e,f],-1)
        d=b*f-e*e
        normal=np.cross(U,V)/np.sqrt(np.maximum(d,1e-28))
        l,m,n=[dot(normal,y) for y in (UU,UV,VV)]
        mean=(f*l+b*n-2*e*m)/(2*d)
        curv=abs(mean)+np.sqrt(np.maximum(mean**2-(l*n-m*m)/d,0.))
        norm=np.concatenate([b[:1],np.sqrt(b[:1]*f[:1]),f[:1]],-1)
        err=abs(g-g[:1])/np.maximum(1e-15,norm)
        return X,err.max((1,2)),curv.max((1,2,3)),d.min((1,2,3)),X[:,1:,:,2].min((1,2))
def initial():
    # Hermite start with exact waist Fourier trace through the transition
    x=np.array([knots[i+1:i+degree+1].mean() for i in range(3,M-3)])[None,:,None,None]
    t=np.linspace(0,1,T+2);u=np.arange(12*J+9)*2*pi/(12*J+9)
    E=ends(t,u)[0]
    Y=sum(E[:,i:i+1]*w for i,w in enumerate(
        [1-3*x*x+2*x**3,x*(1-x)**2,0*x,3*x*x-2*x**3,x*x*(x-1),0*x]))
    F=Y.reshape(len(t),len(x[0]),-1)@np.linalg.pinv(angular(u,0)).T
    return (np.linalg.pinv(chebvander(2*t-1,T))@(F/pre).reshape(len(t),-1)).ravel()
start=time.time()
v=initial()
g=Grid(np.linspace(0,1,T+4),np.linspace(0,1,3*N+1),np.arange(5*J+5)*2*pi/(3*(5*J+5)))
y=np.random.default_rng(1722).normal(size=len(v));y/=np.linalg.norm(y)
eps=2e-6
fn,gv=g.loss(v,pen,.002)
ad=gv@y
fd=(g.loss(v+eps*y,pen,.002)[0]-g.loss(v-eps*y,pen,.002)[0])/(2*eps)
print("GRAD",case,fn,ad,fd,abs(ad-fd),flush=True)
assert abs(ad-fd)<2e-5*max(1.,abs(ad))
hist=[]
for steps,weight,reg in [(320,.1*pen,.01),(660,pen,.002),(780,pen,.00015)]:
    rs=minimize(lambda x:g.loss(x,weight,reg),v,jac=True,method="L-BFGS-B",options={"maxiter":steps,"maxcor":22,"maxls":36,"ftol":1.e-15,"gtol":1.e-10})
    v=rs.x.copy()
    hist.append([int(rs.nit),int(rs.nfev),float(rs.fun),float(np.linalg.norm(rs.jac)),str(rs.message)])
    print("STAGE",case,hist[-1],time.time()-start,flush=True)
t=np.linspace(0,1,4*T+5)
fine=Grid(t,np.linspace(0,1,9*N+1),np.arange(12*J+5)*2*pi/(3*(12*J+5)))
X,err,kap,det,zmin=fine.audit(v)
u=np.arange(126)*2*pi/126
p=Grid(np.array([0.]),np.linspace(0,1,69),u)
F=p.jet(p.controls(v),0,0).reshape(-1,3)
F=np.vstack([F,cap([0.],u,np.linspace(0,a,11)[:,None]).reshape(-1,3)])
F=np.vstack([F,F*np.array([1,1,-1])])
D0=max(cdist(F[i:i+256],F).max() for i in range(0,len(F),256))
r=np.linalg.norm(waist([0.,1.],[0.,pi/3])[0],axis=-1)
mark=abs(r[1]-r[0]).max()
print("RIM",case,*r.ravel(),flush=True)
print("FULL",case,*err.max(0),err[-1].max(),kap.max(),det.min(),zmin.min(),D0,mark,mark/D0,1/(D0*kap.max()),flush=True)
name="three-arm-film.npz"
np.savez_compressed(name,v=v.reshape(shape),case=case,knots=knots,history=json.dumps(hist),t=t,err=err,kap=kap,det=det,zmin=zmin,D0=D0,r=r)
raw=open(name,"rb").read()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
