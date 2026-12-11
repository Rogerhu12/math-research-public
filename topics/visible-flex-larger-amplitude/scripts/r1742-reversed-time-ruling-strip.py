"""Slide a closed space geodesic in its material angle with a return at opposite time.
Every candidate contains a true developable strip s<=r0.
The free departure from it vanishes to infinite order.
"""
import os,time,json,hashlib
import numpy as np
from numpy import pi
from scipy.optimize import minimize
from scipy.interpolate import BSpline,CubicSpline
from scipy.spatial.distance import cdist
from numpy.polynomial.chebyshev import chebvander
import torch as t
t.set_num_threads(1)
t.set_default_dtype(t.float64)
case=int(os.environ["HIGHER_POWER"])
# initial/final yaw and tangent lift; r0, cap, free width, resolution and curvature cost
A,d,B,P,r0,yaw,a,H,C,L,N,J,T,pen,slide=[
 (.440,.454,.014,.021,.080,0.,.28,.79,1.05,1.34,13,5,6,.0009,.04),
 (.463,.451,.021,.027,.110,-.04,.19,.88,.80,1.55,14,6,7,.002,-.04),
 (.438,.462,.011,.024,.120,.075,.40,.90,.35,1.40,12,5,7,.008,.08),
 (.456,.442,-.026,-.016,.06,.22,.31,.83,1.53,1.45,14,5,8,.03,-.11),
 (.459,.450,.012,.010,.100,-.12,.36,.91,2.3,1.49,13,6,7,.00015,-.06),
 (.449,.469,.024,.019,.040,.16,.225,.76,.71,1.68,15,7,8,.0015,.05)][case]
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
def waist(tau,x,nq):
    # Use the material angle on the grid per half-turn.
    # All differentiation of v,u below is at fixed film time.
    n0=4096
    U0=np.arange(n0)[None,:]*pi/n0
    angle=A+(d-A)*tau[:,None]**2
    b=B+(P-B)*tau[:,None]**2
    psi=U0-angle*np.sin(2*U0)
    ga=b*np.cos(2*psi)
    beta=np.angle(np.exp(1j*ga).mean(-1,keepdims=True))
    delta=ga-beta
    ds=-2*b*np.sin(2*psi)
    dss=-4*b*np.cos(2*psi)
    y=np.cos(delta)
    q0=np.hypot(y,ds)
    tors=(y*dss+np.sin(delta)*ds**2)/q0**2+np.sin(delta)
    alpha=tors/q0
    slope=(y*y/q0).mean(-1)
    v=(np.arange(nq)*pi/nq)[None,None,:]
    out=np.zeros((4,len(tau),len(x),2,nq))
    margin=10.
    # Cutoff chi and its actual s derivatives.
    chi=np.zeros((3,len(x)))
    chi[0,x<=0]=1
    I=(x>0)&(x<.30)
    y=x[I]
    h=(y/.115)**3*np.exp(-.021/y)/(1-y/.30)
    r=3/y+.021/y**2+1/(.30-y)
    rp=-3/y**2-.042/y**3+1/(.30-y)**2
    chi[:,I]=np.stack([np.exp(-h),-np.exp(-h)*h*r/L,np.exp(-h)*(h*h*r*r-h*(r*r+rp))/L**2])
    ugrid=np.arange(n0+1)*pi/n0
    for it in range(len(tau)):
        spl=CubicSpline(ugrid,np.r_[alpha[it],alpha[it,0]],bc_type="periodic")
        av=angle[it,0];bv=b[it,0]
        lsel=np.flatnonzero(x<.30)
        ss=r0+L*x[lsel,None]
        vv=v[0]+.5*pi*tau[it]
        u=np.broadcast_to(vv,(len(ss),nq)).copy()
        for _ in range(6):
            u-=(u+ss*spl(u)-vv)/(1+ss*spl(u,1))
        assert np.max(np.abs(u+ss*spl(u)-vv))<2e-12
        w=spl(u)
        den=1+ss*spl(u,1)
        margin=min(margin,den.min())
        us=-w/den
        uss=-(2*spl(u,1)*us+ss*spl(u,2)*us**2)/den
        psi=u-av*np.sin(2*u)
        k=1-2*av*np.cos(2*u)
        ks=4*av*np.sin(2*u)
        z=bv*np.cos(2*psi)-beta[it,0]
        w1=-2*bv*np.sin(2*psi)
        w2=-4*bv*np.cos(2*psi)
        out[0,it,lsel,0]=psi-vv
        out[0,it,lsel,1]=z
        out[1,it,lsel,0]=k*us
        out[1,it,lsel,1]=w1*k*us
        out[2,it,lsel,0]=ks*us**2+k*uss
        out[2,it,lsel,1]=w2*(k*us)**2+w1*(ks*us**2+k*uss)
        out[3,it,lsel,0]=k/den-1
        out[3,it,lsel,1]=w1*k/den
    return tns(slope),tns(chi),tns(out),margin
class Grid:
    def __init__(self,tau,x,Nq):
        self.tau=tns(tau)
        self.x=tns(x)
        self.slope,self.chi,self.dev,self.margin=waist(tau,x,Nq)
        tm=len(tau)
        u=t.arange(Nq)*pi/Nq
        self.u=u
        self.eq=t.exp(1j*u)
        self.a=[harmonics(u,j).T.contiguous() for j in range(2)]
        self.p=[tns(sb(np.maximum(0.,x),j)/L**j) for j in range(3)]
        self.time=tns(chebvander(tau,T))
        f=2*t.fft.fftfreq(Nq,d=1./Nq)
        self.Hanti=1/(1j*(1+f))
        self.Zanti=t.where(f==0,t.zeros_like(f),1/(1j*f))
        self.weight=tns(np.r_[2,np.ones(len(tau)-2),2])[:,None,None]
        self.weight/=self.weight.mean()
        theta=self.tau[:,None,None,None]*pi*t.arange(1,J+1)[None,None,None,:]
        self.ro=(t.cos(theta),t.sin(theta))
        self.target=1+(a-1)*tns(x)[None,:,None]**2
        self.corners=t.zeros((tm,3*D,6))
        g=1+C*C*a*a
        # fields log r, tangent yaw correction, tilt phase.
        self.corners[:,0,3]=np.log(a)
        self.corners[:,0,4]=-L/(a*np.sqrt(g))
        self.corners[:,0,5]=-L**2*(C*C/g**2+1/(g*a*a))
        self.corners[:,D,3]=yaw*self.tau
        ang=A+(d-A)*self.tau**2
        tilt=B+(P-B)*self.tau**2
        self.corners[:,D+J+1,0]=-ang
        self.corners[:,2*D+1,0]=tilt
        self.corners[:,2*D,0]=r0*self.slope
        self.corners[:,2*D,1]=L*self.slope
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
        c=t.cat((self.lips[:,:3],inter,self.lips[:,3:]),1)
        moving=c[:,:,D:].reshape(len(self.tau),M,2,D)
        co,si=self.ro
        z=moving[:,:,:,0:1]
        x,y=moving[:,:,:,1:].split(J,-1)
        rot=t.cat((z,co*x+si*y,co*y-si*x),-1)
        return t.cat((c[:,:,:D],rot.flatten(2)),2)
    def fields(self,y):
        c=self.spline(y)
        def jets(j,k):
            Y=self.p[j]@c
            ga,ph,zh=Y.split(D,-1)
            # mean height in constant mode of tilt slot
            U=self.a[k]
            return ga@U,ph@U,zh[...,1:]@U[1:],zh[...,0:1]
        a0,a1,a2,au=[jets(j,k) for j,k in [(0,0),(1,0),(2,0),(0,1)]]
        u0,u1,u2,uu=self.dev
        b0,b1,b2=(w1[None,:,None] for w1 in self.chi)
        ss=r0+L*self.x[None,:,None]
        h1=self.slope[:,None,None]
        zero=0.
        def fuse(i,r,s,t,v):
            d0,d1,d2,du=r-a0[i],s-a1[i],t-a2[i],v-au[i]
            return a0[i]+b0*d0,a1[i]+b0*d1+b1*d0,a2[i]+b0*d2+2*b1*d1+b2*d0,au[i]+b0*du
        g,gs,gss,gu=fuse(0,zero,zero,zero,zero)
        p,ps,pss,pu=fuse(1,*[q[:,:,0] for q in (u0,u1,u2,uu)])
        w,ws,wss,wu=fuse(2,*[q[:,:,1] for q in (u0,u1,u2,uu)])
        z,zs,zss,_=fuse(3,ss*h1,h1,zero,zero)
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
            loss=loss+penalty*t.relu(co-3.46*dot(n,n))**2
        loss=loss.mean()+.024*t.mean((diff(E)**2+2*diff(F)**2/(G+.08))**2)*100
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
        self.e=e.numpy();self.k=k.numpy()
        return [r.numpy() for r in (X,e.amax((1,2)),k.amax((1,2)),d.amin((1,2)),abs(M0).amin((1,2)),X[:,1:,:,2].amin((1,2)))]
def initial():
    tau=np.linspace(-1.,1.,T+7)
    c=Grid(tau,np.array([0.,1.]),16)
    x=tns(np.array([knots[i+1:i+degree+1].mean() for i in range(3,M-3)]))[:,None]
    interp=t.cat((1-3*x*x+2*x**3,x*(1-x)**2,x*0,3*x*x-2*x**3,x*x*(x-1),x*0),1)
    y=(interp@c.corners.transpose(1,2))
    g=y[0,:,:D]/scale
    v=t.einsum('jt,txbc->xjbc',t.linalg.pinv(c.time),y[:,:,D:].reshape(len(tau),M-6,2,D)/scale)
    return t.cat((g,v.flatten(1)),dim=1).reshape(-1).numpy()
t0=time.time()
v=initial()
gr=Grid(np.linspace(-1.,1.,T+7),np.linspace(0,1,3*N+1),64)
rng=np.random.default_rng(1742)
w=rng.normal(size=len(v));w/=np.linalg.norm(w)
eps=1.e-5
loss,jac=gr.loss(v,pen,.002)
ad=jac@w
fd=(gr.loss(v+eps*w,pen,.002)[0]-gr.loss(v-eps*w,pen,.002)[0])/(2*eps)
print("GRAD",case,loss,ad,fd,abs(ad-fd),flush=True)
assert abs(ad-fd)<1e-5*max(1.,abs(ad))
hist=[]
for steps,weight,reg in [(310,.08*pen,.006),(760,pen,.001),(1050,pen,.00006)]:
    res=minimize(lambda y:gr.loss(y,weight,reg),v,jac=True,method="L-BFGS-B",options={"maxiter":steps,"maxcor":22,"maxls":36,"ftol":1e-15,"gtol":1e-10})
    v=res.x.copy()
    hist.append([int(res.nit),int(res.nfev),float(res.fun),float(np.linalg.norm(res.jac)),str(res.message)])
    print("STAGE",case,hist[-1],time.time()-t0,flush=True)
def physical():
    times=np.linspace(-1.,1.,4*T+9)
    reports=[]
    at=[]
    collar=[]
    xm=np.r_[np.linspace(-r0/L,0.,9)[:-1],np.linspace(0,1,7*N+1)]
    for tt in np.array_split(times,7):
        g=Grid(np.r_[0.,tt],xm,256)
        result=g.audit(v)
        reports.append([r[-len(tt):] for r in result[1:]])
        for ia,ta in enumerate(tt,1):
            rec=[]
            for field in [g.e[ia,:,:,0],g.e[ia,:,:,1],g.k[ia]]:
                i,j=np.unravel_index(np.argmax(field),field.shape)
                rec+= [field[i,j],ta,xm[i],pi*j/256]
            at.append(rec)
            collar.append([g.e[ia,:9].max(),g.k[ia,:9].max(),g.margin])
    return [np.concatenate(r) for r in zip(*reports)],np.array(at),np.array(collar)
(err,kap,det,amplitude,zmin),where,collar=physical()
for j in [0,4,8]:
    print("PEAK",case,j,*where[where[:,j].argmax(),j:j+4],flush=True)
print("BELT",case,collar[:,0].max(),collar[:,1].max(),collar[:,2].min(),flush=True)
def rims(n):
    g=Grid(np.array([0.,1.]),np.r_[np.linspace(-r0/L,0.,7)[:-1],np.linspace(0.,1.,77)],n)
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
    g=Grid(np.array([0.,-.19,.58,1.]),np.linspace(0,1,19),q)
    return [p[...,::(q//32),:].numpy() for p in g.fields(tns(v))[:6]]
a1=spot(128);a2=spot(512)
changes=[abs(u-w).max() for u,w in zip(a1,a2)]
print("GRID",case,*changes,flush=True)
def seam():
    g=Grid(np.linspace(-1.,1.,33),np.array([-r0/L]),512)
    pos=g.fields(tns(v))[:6]
    dd=t.tensor([1.,-1.,-1.])
    hh=t.tensor([-1.,-1.,1.])
    out=[]
    for p1,jj in zip(pos,[1,-1,-1,1,1,1]):
        p1=p1[:,0]
        reflected=t.cat([p1[:,:1],p1[:,1:].flip(1)*hh],1).flip(0)
        out.append(float(abs(p1-jj*dd*reflected).max()))
    vel=pos[1]
    T0=pos[2];G0=dot(T0,T0)
    rr=t.linalg.cross(T0,vel)
    err=[float(e0.abs().max()) for e0 in (dot(vel,vel)-1,dot(T0,vel),G0-1,dot(rr,pos[3])*dot(rr,pos[5])-dot(rr,pos[4])**2)]
    return out+err
test=seam()
print("SEAM",case,*test,flush=True)
print("FULL",case,*err.max(0),err[[0,-1]].max(),kap.max(),det.min(),amplitude.min(),zmin.min(),D0,mark,mark/D0,1/(D0*kap.max()),flush=True)
# Interior free tilt bound. The first layers use the analytic waist instead.
y=v.reshape(sh)[:,D:].reshape(M-6,T+1,2,D)[:,:,1,1:]*scale.numpy()[1:]
j=np.arange(T+1)
tt=pi*(np.arange(1024)+.5)/1024
ys=np.einsum('bt,mtj->mbj',np.cos(tt[:,None]*j),y)
pad=(abs(y)*j[None,:,None]).sum(axis=1)*pi/2048.
buf=abs(ys)+pad[:,None,:]
bound=float(np.hypot(buf[:,:,:J],buf[:,:,J:]).sum(-1).max())
print("TILT",case,bound,flush=True)
name="ruling-slide.npz"
np.savez_compressed(name,v=v.reshape(sh),case=case,knots=knots,err=err,kap=kap,det=det,height=zmin,amplitude=amplitude,D0=D0,mark=mark,where=where,collar=collar,changes=changes,seam=test,tilt=bound,history=json.dumps(hist))
raw=open(name,"rb").read()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
