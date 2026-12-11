"""Moving nonplanar geodesic with fixed negative or flat Gaussian waist data.
Half-turn rather than reflection weld. The three true moving two-jets are
computed in the Frenet frame. The angular speed is fixed throughout.
"""
import os,time,json,hashlib
import numpy as np
from numpy import pi
from scipy.optimize import minimize
from scipy.interpolate import BSpline
from scipy.spatial.distance import cdist
from numpy.polynomial.chebyshev import chebvander
import torch as t
t.set_num_threads(1)
t.set_default_dtype(t.float64)
case=int(os.environ["HIGHER_POWER"])
# signed yaw magnitudes, tilt endpoints, K, cap, collar, penalty and height
A,d,B,P,K,yaw,a,H,C,L,N,J,T,pen,slide=[
 (.460,.425,.002,.003,0.,.0,.36,.82,.8,1.36,11,4,5,.001,.03),
 (.455,.455,.031,.046,-.08,.1,.29,.74,1.7,1.52,12,5,6,.006,-.06),
 (.439,.45,.010,-.013,-.04,-.16,.42,.88,.40,1.45,13,6,6,.013,.05),
 (.46,.437,.014,.011,.035,.0,.26,1.01,1.95,1.71,13,6,7,.0003,-.18),
 (.435,.465,-.019,.028,-.19,.18,.33,.92,.20,1.49,12,5,6,.035,0.),
 (.469,.450,.023,.026,-.10,-.10,.21,.85,.63,1.61,15,6,8,.002,.07)][case]
def tns(x):return t.as_tensor(x,dtype=t.float64)
def split(c):return t.stack([c.real,c.imag],-1)
def tri(c,y):return t.cat((split(c),y[...,None]),-1)
def dot(A,B):return (A*B).sum(-1)
def mean(V):return V.mean(-1,keepdim=True)
def norm(V):return t.sqrt(dot(V,V))
def polar_height(tau):return H+slide*tau
degree=5
knots=np.r_[np.zeros(degree),np.linspace(0,1,N+1),np.ones(degree)]
M=len(knots)-degree-1
sb=BSpline(knots,np.eye(M),degree)
ix=np.r_[0:3,M-3:M]
dual=tns(np.linalg.inv(np.vstack([sb(x,j) for x in (0.,1.) for j in range(3)])[:,ix]))
D=2*J+1
modes=tns(np.r_[0,np.arange(1,J+1),np.arange(1,J+1)])
scale=.23/(1+.32*modes**2)
sh=(M-6,D+(T+1)*2*D)
def harmonics(u,der=0):
    order=2*t.arange(1,J+1,dtype=t.float64)
    z=(1j*order)**der*t.exp(1j*u[:,None]*order)
    return t.cat(((1-der)*t.ones((len(u),1)),z.real,z.imag),1)
def incoming(tau,nq):
    # Exact formulas interpreted with continuous means and derivatives.
    # A finer grid computes the geometry before sampling it in the objective.
    n0=2048
    assert n0%nq==0
    u=np.arange(n0)[None,:]*pi/n0
    v=tau[:,None]
    def der(y):return np.fft.ifft(2j*np.fft.fftfreq(n0,d=1/n0)*np.fft.fft(y)).real
    ang=A*(1-v)-d*v
    tilt=B*(1-v)+P*v
    p=-ang*np.sin(2*u)
    delta=tilt*(np.cos(2*u)-np.cos(6*u)/9)
    cd,sd=np.cos(delta),np.sin(delta)
    k=1-2*ang*np.cos(2*u)
    dp=(-8./3)*tilt*np.sin(2*u)**3
    r=np.hypot(k*cd,dp)
    c=k*cd/r;e=dp/r
    tau0=c*der(e)-e*der(c)+k*sd
    ell=(tau0**2+K)/r
    ps=-tau0*c/cd
    ds=-tau0*e
    pss=(der(ell)*c-ell*tau0*e+2*sd*ps*ds)/cd
    dss=der(ell)*e+ell*tau0*c-ps**2*sd*cd
    h=np.stack([v[:,0]*0,(c*cd).mean(-1)*L,(ell*e*cd).mean(-1)*L**2],1)
    W=np.stack([delta,ds*L,dss*L**2],1)
    W-=W.mean(-1,keepdims=True)
    Y=np.stack([ps*0,ps*L,pss*L**2],1)
    # The constant-in-s angles themselves are stored as exact harmonics below.
    W[:,0]=0
    S=np.stack([Y,W],1)
    return h,tns(np.stack([S,der(S)],1)[...,::(n0//nq)])
class Grid:
    def __init__(self,tau,x,Nq):
        self.tau=tns(tau)
        self.x=tns(x)
        tm=len(tau)
        u=t.arange(Nq)*pi/Nq
        self.u=u
        self.eq=t.exp(1j*u)
        self.a=[harmonics(u,j).T.contiguous() for j in range(2)]
        self.p=[tns(sb(x,j)/L**j) for j in range(3)]
        self.time=tns(chebvander(2*tau-1,T))
        f=2*t.fft.fftfreq(Nq,d=1./Nq)
        self.Hanti=1/(1j*(1+f))
        self.Zanti=t.where(f==0,t.zeros_like(f),1/(1j*f))
        self.weight=tns(np.r_[2,np.ones(len(tau)-2),2])[:,None,None]
        self.weight/=self.weight.mean()
        self.target=1+(a-1)*tns(x)[None,:,None]**2
        self.corners=t.zeros((tm,3*D,6))
        g=1+C*C*a*a
        # fields log r, tangent yaw correction, tilt phase.
        self.corners[:,0,3]=np.log(a)
        self.corners[:,0,4]=-L/(a*np.sqrt(g))
        self.corners[:,0,5]=-L**2*(C*C/g**2+1/(g*a*a))
        self.corners[:,D,3]=yaw*self.tau
        ang=A*(1-self.tau)-d*self.tau
        tilt=B*(1-self.tau)+P*self.tau
        self.corners[:,D+J+1,0]=-ang
        self.corners[:,2*D+1,0]=tilt
        self.corners[:,2*D+3,0]=-tilt/9
        self.corners[:,0,2]=-K*L*L
        h,Q=incoming(tau,Nq)
        self.corners[:,2*D,:3]=tns(h)
        self.extra={}
        for j,k0 in [(0,0),(1,0),(2,0),(0,1)]:
            w0=self.p[j][:,:3]@dual[:3,:3]
            self.extra[j,k0]=t.einsum('ij,tbjq->btiq',w0,Q[:,k0])
        self.corners[:,2*D,3]=polar_height(self.tau)-.5*C*a*a
        self.corners[:,2*D,4]=L*C*a/np.sqrt(g)
        self.corners[:,2*D,5]=-L*L*C/g**2
        self.lips=(self.corners@dual.T).transpose(1,2)
    def spline(self,y):
        v=y.reshape(sh)
        common=(v[:,:D]*scale).expand(len(self.tau),-1,-1)
        mix=v[:,D:].reshape(M-6,T+1,2,D)*scale
        film=t.einsum('ta,xabc->txbc',self.time,mix)
        inter=t.cat((common,film.flatten(2)),dim=2)
        return t.cat((self.lips[:,:3],inter,self.lips[:,3:]),1)
    def fields(self,y):
        c=self.spline(y)
        def jets(j,k):
            Y=self.p[j]@c
            ga,ph,zh=Y.split(D,-1)
            # mean height in constant mode of tilt slot
            U=self.a[k]
            dp,dw=self.extra[j,k]
            return ga@U,ph@U+dp,zh[...,1:]@U[1:]+dw,zh[...,0:1]
        g,p,w,z=jets(0,0)
        gs,ps,ws,zs=jets(1,0)
        gu,pu,wu,_=jets(0,1)
        gss,pss,wss,zss=jets(2,0)
        W=t.exp(g+1j*w)
        M0=mean(W)
        Ws=W*(gs+1j*ws)
        Wss=W*((gs+1j*ws)**2+gss+1j*wss)
        ls=mean(Ws)/M0
        theta=t.angle(M0)
        ths=ls.imag
        thss=(mean(Wss)/M0-ls**2).imag
        Z=W*t.exp(-1j*theta)
        Ds=gs+1j*(ws-ths)
        Zs=Z*Ds; Zu=Z*(gu+1j*wu)
        Zss=Z*(Ds**2+gss+1j*(wss-thss))
        B0=1j*t.exp(1j*p)
        V=B0*Z.real
        Vs=B0*(Zs.real+1j*ps*Z.real)
        Vu=B0*(Zu.real+1j*(pu+1)*Z.real)
        Vss=B0*(Zss.real+2j*ps*Zs.real+(1j*pss-ps**2)*Z.real)
        def primitive(x,y,h):
            h0=t.fft.ifft(t.fft.fft(x)*self.Hanti)*self.eq
            z0=t.fft.ifft(t.fft.fft(y)*self.Zanti).real+h
            return tri(h0,z0)
        X=primitive(V,Z.imag,z)
        U=primitive(Vs,Zs.imag,zs)
        UU=primitive(Vss,Zss.imag,zss)
        return X,U,tri(V*self.eq,Z.imag),UU,tri(Vs*self.eq,Zs.imag),tri(Vu*self.eq,Zu.imag),M0
    def loss(self,yn,penalty,reg):
        y=tns(yn).requires_grad_(True)
        X,U,V,UU,UV,VV,M0=self.fields(y)
        E,F,G=dot(U,U),dot(U,V),dot(V,V)
        def diff(p):return p-(self.weight*p).mean(0,keepdim=True)
        d=E*G-F*F
        N=t.linalg.cross(U,V)*t.rsqrt(t.clamp_min(d,1e-16))[...,None]
        loss=self.weight*(diff(E)**2+2*diff(F)**2/(G+.08))
        loss=loss+reg*((E-1)**2+2*F*F+(G-self.target**2)**2)
        loss=loss+3*t.relu(.36*self.target**2-d)**2
        loss=loss+2*t.relu(.023*self.x[None,:,None]-X[...,2]+X[:,0:1,:,2])**2
        loss=loss+2*t.relu(.60*self.target-abs(M0))**2
        loss=loss+reg*.001*(dot(UU,UU)+2*dot(UV,UV)+dot(VV,VV))
        for k in range(4):
            i,j=np.cos(k*pi/4),np.sin(k*pi/4)
            n=i*U+j*V
            co=abs(dot(N,i*i*UU+2*i*j*UV+j*j*VV))
            loss=loss+penalty*t.relu(co-3.65*dot(n,n))**2
        loss=loss.mean()
        loss.backward()
        return loss.item(),y.grad.numpy().copy()
    def audit(self,yn):
        X,U,V,UU,UV,VV,M0=self.fields(tns(yn))
        E,F,G=dot(U,U),dot(U,V),dot(V,V)
        d=E*G-F*F
        nv=t.linalg.cross(U,V)*t.rsqrt(t.clamp_min(d,1e-16))[...,None]
        l,m,n=[dot(nv,W) for W in [UU,UV,VV]]
        mu=(G*l+E*n-2*F*m)/(2*d)
        k=abs(mu)+t.sqrt(t.clamp_min(mu**2-(l*n-m*m)/d,0))
        e=t.stack([abs(E-E[0])/E[0],abs(F-F[0])/t.sqrt(E[0]*G[0]),abs(G-G[0])/G[0]],-1)
        return [r.numpy() for r in (X,e.amax((1,2)),k.amax((1,2)),d.amin((1,2)),abs(M0).amin((1,2)),X[:,1:,:,2].amin((1,2)))]
def initial():
    tau=np.linspace(0,1,T+4)
    c=Grid(tau,np.array([0.,1.]),16)
    x=tns(np.array([knots[i+1:i+degree+1].mean() for i in range(3,M-3)]))[:,None]
    interp=t.cat((1-3*x*x+2*x**3,x*(1-x)**2,x*0,3*x*x-2*x**3,x*x*(x-1),x*0),1)
    y=(interp@c.corners.transpose(1,2))
    g=y[0,:,:D]/scale
    v=t.einsum('jt,txbc->xjbc',t.linalg.pinv(c.time),y[:,:,D:].reshape(len(tau),M-6,2,D)/scale)
    return t.cat((g,v.flatten(1)),dim=1).reshape(-1).numpy()
t0=time.time()
v=initial()
gr=Grid(np.linspace(0,1,T+4),np.linspace(0,1,3*N+1),64)
rng=np.random.default_rng(1734)
w=rng.normal(size=len(v));w/=np.linalg.norm(w)
eps=1.e-5
loss,jac=gr.loss(v,pen,.002)
ad=jac@w
fd=(gr.loss(v+eps*w,pen,.002)[0]-gr.loss(v-eps*w,pen,.002)[0])/(2*eps)
print("GRAD",case,loss,ad,fd,abs(ad-fd),flush=True)
assert abs(ad-fd)<1e-5*max(1.,abs(ad))
hist=[]
for steps,weight,reg in [(280,.12*pen,.010),(640,pen,.0018),(840,pen,.00011)]:
    res=minimize(lambda y:gr.loss(y,weight,reg),v,jac=True,method="L-BFGS-B",options={"maxiter":steps,"maxcor":22,"maxls":36,"ftol":1e-15,"gtol":1e-10})
    v=res.x.copy()
    hist.append([int(res.nit),int(res.nfev),float(res.fun),float(np.linalg.norm(res.jac)),str(res.message)])
    print("STAGE",case,hist[-1],time.time()-t0,flush=True)
def physical():
    times=np.linspace(0,1,4*T+5)
    results=[]
    for sl in np.array_split(times,5):
        g=Grid(sl,np.linspace(0,1,6*N+1),256)
        # compare every phase to the same actual initial metric within the audit
        if sl[0]!=0:
            g=Grid(np.r_[0.,sl],np.linspace(0,1,6*N+1),256)
        out=g.audit(v)
        results.append([r[-len(sl):] for r in out[1:]])
    return [np.concatenate(r) for r in zip(*results)]
err,kap,det,amplitude,zmin=physical()
def rims(n):
    # at least two times
    g=Grid(np.array([0.,1.]),np.linspace(0,1,77),n)
    X=g.audit(v)[0]
    z=X[0,:,:,0]+1j*X[0,:,:,1]
    F=np.concatenate([np.stack((h.real,h.imag,X[0,:,:,2]),-1).reshape(-1,3) for h in [z,-z]])
    w=np.linspace(0,a,11)[:,None]*np.exp(2j*pi*np.arange(2*n)/(2*n))
    F=np.vstack([F,np.stack((w.real,w.imag,H-C*abs(w)**2/2),-1).reshape(-1,3)])
    F=np.vstack([F,F*np.array([1,-1,-1])])
    diameter=max(cdist(F[i:i+144],F).max() for i in range(0,len(F),144))
    marked=np.linalg.norm(X[:,0,:,:2],axis=-1)
    return diameter,np.max(abs(marked[0]-marked[1]))
D0,mark=rims(64)
def spot(q):
    g=Grid(np.array([0.,.19,.58,1.]),np.linspace(0,1,19),q)
    return [p[...,::(q//32),:].numpy() for p in g.fields(tns(v))[:6]]
a1=spot(128);a2=spot(512)
changes=[abs(u-w).max() for u,w in zip(a1,a2)]
print("GRID",case,*changes,flush=True)
def seam():
    g=Grid(np.linspace(0.,1.,33),np.array([0.]),512)
    pos=g.fields(tns(v))[:6]
    dd=t.tensor([1.,-1.,-1.])
    hh=t.tensor([-1.,-1.,1.])
    out=[]
    for p1,jj in zip(pos,[1,-1,-1,1,1,1]):
        p1=p1[:,0]
        reflected=t.cat([p1[:,:1],p1[:,1:].flip(1)*hh],1)
        out.append(float(abs(p1-jj*dd*reflected).max()))
    vel=pos[1]
    T0=pos[2];G0=dot(T0,T0)
    rr=t.linalg.cross(T0,vel)
    err=[float(e0.abs().max()) for e0 in (dot(vel,vel)-1,dot(T0,vel),G0-1,dot(rr,pos[3])*dot(rr,pos[5])-dot(rr,pos[4])**2-K)]
    return out+err
test=seam()
print("SEAM",case,*test,flush=True)
print("FULL",case,*err.max(0),err[-1].max(),kap.max(),det.min(),amplitude.min(),zmin.min(),D0,mark,mark/D0,1/(D0*kap.max()),flush=True)
# Interior free tilt bound. The first layers use the analytic waist instead.
y=v.reshape(sh)[:,D:].reshape(M-6,T+1,2,D)[:,:,1,1:]*scale.numpy()[1:]
j=np.arange(T+1)
tt=pi*(np.arange(1024)+.5)/1024
ys=np.einsum('bt,mtj->mbj',np.cos(tt[:,None]*j),y)
pad=(abs(y)*j[None,:,None]).sum(axis=1)*pi/2048.
buf=abs(ys)+pad[:,None,:]
bound=float(np.hypot(buf[:,:,:J],buf[:,:,J:]).sum(-1).max())
print("TILT",case,bound,flush=True)
name="spatial-geodesic.npz"
np.savez_compressed(name,v=v.reshape(sh),case=case,knots=knots,err=err,kap=kap,det=det,height=zmin,amplitude=amplitude,D0=D0,mark=mark,changes=changes,seam=test,tilt=bound,history=json.dumps(hist))
raw=open(name,"rb").read()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
