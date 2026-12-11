"""R1600 fixed actual endpoints. A single continuous Cartesian tangent film,
with prescribed angular metric and three spatial derivative columns.
The free functions include the two pole disks and the full equator.
"""
import os,time,hashlib,json
import numpy as np
from scipy.interpolate import BSpline
from scipy.integrate import solve_ivp,cumulative_simpson
from scipy.optimize import minimize
from numpy.polynomial.chebyshev import chebvander
import torch as t
t.set_num_threads(1)
t.set_default_dtype(t.float64)
from math import pi
case=int(os.environ["HIGHER_POWER"])
# rotation fraction; radial saturation, cells, angles, time, focal cost, field envelope
rotation,k0,N,J,T,pen,width=[
 (0.,.56,13,5,6,.0003,.6),
 (1.,.47,14,5,7,.0002,.75),
 (.29,.51,15,5,7,.002,.8),
 (-.65,.43,16,6,7,.0008,1.2),
 (.12,.37,16,6,8,.00007,1.1),
 (1.,.61,15,6,8,.005,.9)][case]
B=.5704;L=.2415;eps=.332
from numpy.polynomial import Polynomial
u=Polynomial([0.,1.])
poly=B*u**3*sum(p*m*(u*u)**i*(1-u*u)**(4-i) for i,(p,m) in enumerate(zip([1.4375,.546,.502,.565,1.],[1,4,6,4,1])))
def pq(x):
    s=np.tanh(x)
    p=poly(s)
    return p,.5*poly.deriv()(s)*(1-s*s)-p*p
def ode(x,y):
    U,lr,lh,z=y
    p,Q=pq(x);return [-Q-U*U,-U,-2*p,L*np.exp(2*lr)]
ref=solve_ivp(ode,[0.,19.],[0.]*4,method="DOP853",atol=7e-15,rtol=6e-14,max_step=.022,dense_output=True).sol
knots=np.r_[np.zeros(5),np.linspace(0,1,N+1),np.ones(5)]
M=len(knots)-6
spline=BSpline(knots,np.eye(M),5)
K=4*J+1
flat=(M,T+1,K)
scales=.075/(1+.35*t.arange(1,J+1)**2)
def cn(x):return t.as_tensor(x,dtype=t.float64)
def col(x):return cn(x)[None,:,None]
def av(x):return x.mean(-1,keepdim=True)
def dot(x,y):return (x*y).sum(-1)
def vec(a,b):return t.stack((a.real,a.imag,b),-1)
class D:
    def __init__(self,a,b=0.,c=0.,q=0.):self.a,self.b,self.c,self.q=a,b,c,q
    def __add__(f,g):
        if not isinstance(g,D):g=D(g)
        return D(f.a+g.a,f.b+g.b,f.c+g.c,f.q+g.q)
    __radd__=__add__
    def __neg__(f):return D(-f.a,-f.b,-f.c,-f.q)
    def __sub__(f,g):return f+(-g)
    def __rsub__(f,g):return (-f)+g
    def __mul__(f,g):
        if not isinstance(g,D):g=D(g)
        return D(f.a*g.a,f.a*g.b+f.b*g.a,f.c*g.a+2*f.b*g.b+f.a*g.c,f.q*g.a+f.a*g.q)
    __rmul__=__mul__
    def power(f,h):
        p=f.a**h;d=h*p/f.a
        return D(p,d*f.b,d*(f.c+(h-1)*f.b*f.b/f.a),d*f.q)
    def cis(f):
        p=t.exp(1j*f.a)
        return D(p,1j*f.b*p,(1j*f.c-f.b*f.b)*p,1j*f.q*p)
    def part(f,real):
        return D(*[(p.real if real else p.imag) for p in (f.a,f.b,f.c,f.q)])
class Grid:
    def __init__(self,x,y,nq):
        self.x=x;self.y=y
        q=t.arange(nq)*pi/nq
        self.q=q
        freq=2*t.fft.fftfreq(nq,d=1/nq)
        self.ih=1/(1j*(1+freq))
        self.iv=t.where(freq==0,0.,1/(1j*freq))
        self.eiq=t.exp(1j*q)
        U,lr,lh,z=ref(x);self.z0=cn(z)
        p0,Q=pq(x);r=np.exp(lr);h=np.exp(lh)
        Ux=-Q-U**2
        px=2*(Q+p0**2)
        b=h*(U+.5*p0)/L
        bx=-h*U*(U+2*p0)/L
        bxx=-2*p0*bx-h/L*(Ux*(U+2*p0)+U*(Ux+2*px))
        a=r*h;ax=-a*(U+2*p0)
        axx=a*((U+2*p0)**2-Ux-2*px)
        self.r=col(r)
        self.Zx=col(L*r*r)
        self.Zxx=col(-2*L*r*r*U)
        R=D(col(r),col(-U*r),col((Q+2*U**2)*r))
        A=D(col(a),col(ax),col(axx))
        V=D(col(b),col(bx),col(bxx))
        sn=t.sin(2*q);cs=t.cos(2*q)
        E0=col(r*r*(U*U+L*L*r*r))+eps**2*(col(ax*ax)*(1-.75*sn**2)+col(bx*bx)*cs**2)
        F0=-eps**2*col(1.5*ax*a+2*bx*b)*sn*cs
        G0=R*R+(A*A*2.25+V*V*4)*(eps**2)*D(sn,0.,0.,2*cs)*D(sn,0.,0.,2*cs)
        self.E0=E0;self.F0=F0;self.G0=G0.a
        self.norm0=t.sqrt(E0*G0.a)
        self.speed=G0.power(.5)
        ph=pi*(1-cn(y)[:,None,None])/2
        c0=t.cos(ph);s0=rotation*t.sin(ph)
        sy=D(c0*sn-s0*cs,0.,0.,2*(c0*cs+s0*sn))
        # Horizontal azimuth factor and unnormalized meridian plane pair
        W=A*sy*(1.5*eps)
        Z=V*sy*(-2*eps)
        d2=R*R+W*W
        self.Y=(R*1j-W)*d2.power(-.5)
        self.H=(d2.power(.5)+Z*1j)*(d2+Z*Z).power(-.5)
        self.target_d=E0*G0.a-F0**2
        w=np.tanh(k0*x);c=1/np.cosh(k0*x)
        m=1-c;mx=k0*c*w;mxx=k0*k0*c*(1-2*w*w)
        self.spl=[cn(z0) for z0 in [spline(m),spline(m,1)*mx[:,None],spline(m,2)*mx[:,None]**2+spline(m,1)*mxx[:,None]]]
        self.tm=cn((1-y[:,None]**2)*chebvander(y,T))
        # Cosine and sine coefficients are both free for positive frequencies.
        order=2*t.arange(1,J+1)
        ang=order[:,None]*q[None,:]
        self.harm=t.cat((t.cos(ang),t.sin(ang)),0)
        self.harmq=t.cat((-order[:,None]*t.sin(ang),order[:,None]*t.cos(ang)),0)
        # Smooth parity at waist and genuine Cartesian continuations at the pole
        th=np.tanh(width*x);tx=width*(1-th**2)
        Wt=D(col(th),col(tx),col(-2*width*th*tx))
        self.az=R*R
        self.tilt=Wt*Wt*Wt*R
        self.above=D(1.)+(R-1.)*cn(np.tile((np.arange(J)>0).astype(float),2))
        self.sy=cn(np.tile(scales.numpy(),2))
        self.phase=1-y*y
        self.wt=col(1+.7*np.exp(-((x-1.)/.93)**2))
    def fields(self,raw):
        V=raw.reshape(flat)
        temp=t.einsum('tk,xkj->txj',self.tm,V)
        ys=[s@temp for s in self.spl]
        heading=[v[:,:,:2*J]*self.sy for v in ys]
        tilt=[v[:,:,2*J:4*J]*self.sy for v in ys]
        a=D(*[p@self.harm for p in heading],heading[0]@self.harmq)*self.az
        w=D(*tilt)*self.above
        b=D(w.a@self.harm,w.b@self.harm,w.c@self.harm,w.a@self.harmq)*self.tilt
        Y=self.Y*a.cis()
        Z=self.H*b.cis()*self.speed
        m=av(Z.a);d=av(Z.b)/m
        ph=D(-t.angle(m),-d.imag,-(av(Z.c)/m-d*d).imag)
        Z=Z*ph.cis()
        L0=Y*Z.part(True)
        g=Z.part(False)
        vs=.052*ys[0][:,:,-1:]
        vel=self.Zx*(1+vs)
        acc=self.Zxx*(1+vs)+self.Zx*.052*ys[1][:,:,-1:]
        def primitive(x,y):
            return vec(t.fft.ifft(t.fft.fft(x)*self.ih)*self.eiq,t.fft.ifft(t.fft.fft(y)*self.iv).real)
        def height(h):
            return t.cat((h*0,h*0,h),-1)[:,:,None,:]
        F=primitive(L0.a,g.a)
        X=primitive(L0.b,g.b)+height(vel)
        Q=vec(L0.a*self.eiq,g.a)
        XX=primitive(L0.c,g.c)+height(acc)
        XQ=vec(L0.b*self.eiq,g.b)
        QQ=vec((1j*L0.a+L0.q)*self.eiq,g.q)
        return F,X,Q,XX,XQ,QQ,vel,abs(m)
    def measure(self,raw):
        F,X,Q,XX,XQ,QQ,vel,mean=self.fields(raw)
        E,U,G=dot(X,X),dot(X,Q),dot(Q,Q)
        det=E*G-U**2
        normal=t.linalg.cross(Q,X)*t.rsqrt(t.clamp_min(det,1e-36))[...,None]
        l,m,n=[dot(p,normal) for p in (XX,XQ,QQ)]
        tr=(G*l-2*U*m+E*n)/(2*det)
        k=abs(tr)+t.sqrt(t.relu(tr**2-(l*n-m*m)/det)+1.e-17)
        ee=(E-self.E0)/self.E0
        ff=(U-self.F0)/self.norm0
        gg=(G-self.G0)/self.G0
        return ee,ff,gg,k,det/self.target_d,normal,F,vel,mean/self.r
    def score(self,v,reg,curv):
        raw=cn(v).requires_grad_(True)
        e,f,_,k,d,N,F,vel,A=self.measure(raw)
        mismatch=e*e+2*f*f
        loss=self.wt*(mismatch+5*mismatch*mismatch)
        loss=loss+curv*t.relu(k-3.03)**2+3*t.relu(.78-d)**2+2*t.relu(.77-A)**2
        loss=loss+4*t.relu(-vel/self.Zx)**2
        loss=loss.mean()+reg*(raw*raw).mean()
        loss.backward()
        return loss.item(),raw.grad.numpy().copy()
    def report(self,v):
        ee,ff,gg,k,d,n,F,vel,A=self.measure(cn(v))
        # Independent center integration on this strictly increasing audit grid
        height=cn(cumulative_simpson(vel.numpy()[...,0],x=self.x,axis=1,initial=0.))
        f=F.clone();f[...,2]+=height[:,:,None]
        weight=t.tensor([1.,1.,.12])
        support=dot(f*weight,n)-.329*dot(n*weight,n)
        dia=2*t.sqrt(dot(f,f))
        e=t.stack([abs(ee),abs(ff),abs(gg)],-1)
        rows=t.cat([e.amax((1,2)),k.amax((1,2))[:,None],d.amin((1,2))[:,None],support.amin((1,2))[:,None],dia.amax((1,2))[:,None],A.amin((1,2))[:,None]],1)
        worst=e.amax(-1).numpy().reshape(len(self.y),-1).argmax(1)
        loc=np.stack((self.x[worst//len(self.q)],self.q.numpy()[worst%len(self.q)]),1)
        marked=t.linalg.vector_norm(f[:,0,[0,len(self.q)//2],:2],dim=-1)
        return rows.numpy(),loc,marked.numpy()
def grid(x,k,nq):
    return Grid(x,np.linspace(-1.,1.,k),nq)
def audits(v,refined):
    y=np.linspace(-1.,1.,(4 if refined else 2)*(T+2)+1)
    x=np.linspace(0.,12.,361 if refined else 245)
    out=[]
    for yy in np.array_split(y,10):
        g=Grid(x,yy,112 if refined else 68)
        out.append(g.report(v))
    return (y,*[np.concatenate(q) for q in zip(*out)])
t0=time.time()
x=np.r_[np.linspace(0.,1.9,31),np.linspace(2.,4.,15),np.linspace(4.2,7.,8),9.,12.]
g=grid(x,2*T+5,8*J+8)
v=np.zeros(M*(T+1)*K)
def exact_end_check():
    x=np.linspace(0.,14.,507)
    g0=Grid(x,np.array([-1.,1.]),96)
    q=g0.q.numpy()[None,:]
    U,lr,lh,z=ref(x)
    p,Q=pq(x);r=np.exp(lr);h=np.exp(lh)
    a=r*h;b=h*(U+p/2)/L
    err=[]
    f=g0.fields(cn(v))[0].numpy()
    for j,k in enumerate([-eps,eps]):
        exact=np.stack([r[:,None]*np.cos(q)+k*a[:,None]*np.cos(q)**3,r[:,None]*np.sin(q)-k*a[:,None]*np.sin(q)**3,k*b[:,None]*np.cos(2*q)],-1)
        err.append(abs(f[j]-exact).max())
    err.extend([float(abs(p).max()) for p in g0.measure(cn(v))[:3]])
    print("PIN",case,*err,flush=True)
    assert max(err)<1e-10
exact_end_check()
w=np.random.default_rng(1750).normal(size=v.shape)
w/=np.linalg.norm(w)
loss,jac=g.score(v,1e-6,pen*.1)
ad=jac@w
s=1e-5
fd=(g.score(v+s*w,1.e-6,pen*.1)[0]-g.score(v-s*w,1.e-6,pen*.1)[0])/(2*s)
print("GRAD",case,loss,ad,fd,abs(ad-fd),flush=True)
assert abs(ad-fd)<1.e-6
hist=[]
for steps,reg,curv in [(350,1.e-5,pen*.1),(750,3.e-7,pen),(1200,1.e-8,pen)]:
    result=minimize(lambda x:g.score(x,reg,curv),v,jac=True,method="L-BFGS-B",options={"maxiter":steps,"maxls":42,"ftol":1e-15,"maxcor":32,"gtol":2e-12})
    v=result.x.copy()
    hist.append([int(result.nit),int(result.nfev),float(result.fun),float(np.linalg.norm(result.jac)),str(result.message)])
    print("STAGE",case,hist[-1],time.time()-t0,flush=True)
data={}
for fine in [False,True]:
    y,row,loc,mark=audits(v,fine)
    i=row[:,:3].max(1).argmax()
    print("FULL",case,int(fine),*row[:,:4].max(0),row[:,4].min(),row[:,5].min(),row[:,6].max(),row[:,7].min(),y[i],*loc[i],flush=True)
    print("TIPS",case,int(fine),row[[0,-1],:3].max(),*mark[0],*mark[-1],*mark[len(y)//2],*row[len(y)//2,:4],flush=True)
    for nm,q in zip(["time","audit","where","marks"],[y,row,loc,mark]):data[nm+str(int(fine))]=q
name="true-vertical-quadratic.npz"
np.savez_compressed(name,case=case,v=v.reshape(flat),knots=knots,history=json.dumps(hist),**data)
raw=open(name,"rb").read()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
