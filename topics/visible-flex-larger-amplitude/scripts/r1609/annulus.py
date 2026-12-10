"""True dihedral annulus x in [0,4], q-frame with three angles and a measured elliptic cap rim."""
from pathlib import Path
import os, json, hashlib
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import null_space,solve
from scipy.optimize import least_squares
from numpy.polynomial.chebyshev import chebvander, chebder
import math

word=int(os.environ['ANNULUS_BVP'])
B,L,e=.5704,.2415,.332
K=np.array([1.4375,.546,.502,.565,1.])
def pot(x):
    t=np.tanh(x);w=t*t
    def b(c):
        n=len(c)-1
        return sum(math.comb(n,j)*a*w**j*(1-w)**(n-j) for j,a in enumerate(c))
    P=B*t*w*b(K)
    Q=B*(1-w)*(1.5*w*b(K)+w*w*b(4*np.diff(K)))-P*P
    return P,Q
def rhs(x,y):
    P,Q=pot(x)
    return (y[1],-Q*y[0],-2*P)
ode=solve_ivp(rhs,[0,55],[1.,0.,0.],method='DOP853',rtol=5.e-14,atol=5.e-15,dense_output=True)
assert ode.success


import zipfile,io
with zipfile.ZipFile('cap.zip') as fp:
    name,=[z for z in fp.namelist() if z.endswith('disk_to_normal.json')]
    raw=fp.read(name)
    print("CAP_INPUT",name,len(raw),hashlib.sha256(raw).hexdigest())
    cap=json.loads(raw)
assert cap['X']==4
caprows=cap["stages"][-1]["rows"]

def shape(x):
    x=np.asarray(x);g,gp,lh=ode.sol(x.ravel()).reshape((3,)+x.shape)
    P,Q=pot(x);r=1/g;u=gp/g;h=np.exp(lh)
    l=L*r*r;rp=-r*u;ap=-r*h*(u+2*P);eta=ap/l
    b=h*(u+P/2)/L;bp=-eta*rp
    return r,rp,l,h,r*h,ap,b,bp

def base(x,q,amp,f=None):
    r,rp,zp,h,a,ap,b,bp=shape(x) if f is None else f
    C=np.cos(2*q);S=np.sin(2*q)
    T=np.arctan(1.5*amp*h*S)
    speed=np.sqrt(r*r+e*e*S*S*(2.25*a*a+4*b*b))
    psi=np.arcsin(-2*amp*b*S/speed)
    u=rp+amp*ap*C;v=-.5*amp*ap*S;w=zp+amp*bp*C
    H=u*np.cos(T)+v*np.sin(T);K=w*np.cos(psi)-(v*np.cos(T)-u*np.sin(T))*np.sin(psi)
    assert np.min(K.real)>0
    return np.stack((T,psi,np.arctan(H/K)),axis=-1)
def known(x,q):
    r,rp,zp,h,a,ap,b,bp=shape(x)
    C=np.cos(2*q);S=np.sin(2*q)
    def vec(*xs):return np.stack(np.broadcast_arrays(*xs),axis=-1)
    U=vec(rp+e*ap*C,-e*.5*ap*S,zp+e*bp*C)
    V=vec(-e*1.5*a*S,r,-e*2*b*S)
    R=vec(-e*1.5*ap*S,rp,-e*2*bp*S)
    Q=vec(-r-3*e*a*C,-e*1.5*a*S,-4*e*b*C)
    dot=lambda f,g:np.sum(f*g,axis=-1)
    gxx=dot(U,U);gxq=dot(U,V);Q2=dot(V,V)
    A=np.sqrt(Q2);Ac=dot(V,Q)/A;Ax=dot(V,R)/A
    H=gxq/A;Hq=(dot(U,Q)+dot(R,V)-H*Ac)/A
    D=np.sqrt(gxx-H*H);Dq=(dot(U,R)-H*Hq)/D
    return A,H,D,Ax,Hq,Dq
def field(x,q,amp):
    x=np.asarray(x);xx=x[:,None]
    U=base(xx,q,amp);Uq=base(xx,q+1.e-18j,amp).imag*1.e18
    r,rp,zp,h,a,ap,b,bp=shape(x)
    P,Q=pot(x);g=-rp/r
    up=-Q-g*g;hp=-2*P*h
    w=g+P/2;wp=P*P-g*g
    hx=-(g+2*P)*a
    app=a*((g+2*P)**2-up-4*(Q+P*P))
    bpp=hp/L*(-g*(g+2*P))-h/L*(up*(g+2*P)+g*(up+4*(Q+P*P)))
    ff=shape(x)
    df=(rp,r*(g*g-up),-2*g*zp,hp,hx,app,bp,bpp)
    Ux=base(xx,q,amp,[(u+1.e-18j*v)[:,None] for u,v in zip(ff,df)]).imag*1.e18
    Uq[...,0]+=1
    return np.concatenate((U,Ux,Uq),axis=-1)

def end_target(amp):
    q=np.arange(1024)*np.pi/1024
    row,=[z for z in caprows if abs(z['alpha']-amp)<1.e-10]
    co=np.array(row['Neumann'])[:,0]
    N=co[0]+2*np.cos(np.outer(q,np.arange(1,len(co))))@co[1:]
    A,H,D,Ax,Hq,Dq=known(4.,q)
    W=field([4.],q,amp)[0]
    p=W[:,1];cp=np.cos(p)
    b=-np.arccos(-N/cp)
    Tq=(W[:,7]*np.cos(b)+(Ax-Hq)/D)/(cp*np.sin(b))
    diff=Tq-W[:,6]
    z=2*np.fft.rfft(diff).real[1:49]/len(q)
    j=2*np.arange(1,len(z)+1)
    if amp==0:z[::2]=0.
    if amp==e:
        assert max(abs(z))<1.e-5
        z[:]=0
    return j,z/j,float(np.mean(diff))

def rad(n,t):
    p=2*t*t-1
    R=chebvander(p,n-1)
    D=(R[:,:-1]@chebder(np.eye(n)))*t[:,None]
    return R,D
def bases(x,q,n,J,amp):
    v=x/4;R,D=rad(n,v)
    A=np.ones(len(x))
    H=np.column_stack((1-v*v,v*(1-v*v),v))
    Dv=np.column_stack((-.5*v,.25*(1-3*v*v),.25*A))
    items=[];ys=[]
    for k in range(J+1):
        if amp==0 and k%2:continue
        a=2*k
        for j in range(3):
            if k==0 and j!=2:continue
            f=np.sin(a*q) if j!=2 else np.cos(a*q)
            d=a*np.cos(a*q) if j!=2 else -a*np.sin(a*q)
            idx=np.array([j,j+3,j+6])
            G=R*H[:,j:j+1];K=D*H[:,j:j+1]+R*Dv[:,j:j+1]
            ys.append((j,np.arange(len(items),len(items)+n),
                [G[:,None,:]*f[None,:,None],K[:,None,:]*f[None,:,None],G[:,None,:]*d[None,:,None]]))
            items.extend((k,j,i) for i in range(n))
    return items,ys
def integrate(x):
    R=chebvander(x/2-1,len(x)-1)
    T=2*np.polynomial.chebyshev.chebint(np.linalg.inv(R),axis=0)
    P=chebvander(x/2-1,len(x))@T
    return P-P[0]
class Fit:
    def __init__(self,amp,n,J,mode,audit=False):
        nx,nq=(2*n+9,5*J+19) if not audit else (3*n+18,9*J+36)
        x=2-2*np.cos(np.pi*np.arange(nx)/(nx-1))
        q=np.pi*(np.arange(nq)+(.3121 if audit else 0.))/nq
        self.x,self.q=x,q;self.amp=amp
        self.M=known(x[:,None],q)
        self.base=field(x,q,amp)
        j,z,self.drift=end_target(amp)
        T=np.sin(np.outer(q,j))@z;Tq=np.cos(np.outer(q,j))@(z*j)
        self.base[...,0]+=(x[:,None]/4)**4*T
        self.base[...,3]+=(x[:,None]/4)**3*T
        self.base[...,6]+=(x[:,None]/4)**4*Tq
        self.labels,self.mats=bases(x,q,n,J,amp)
        self.mode=mode
        self.weight=np.ones_like(self.M[0])/(self.M[0]*self.M[2])
        if mode==1:self.weight*=np.sqrt(.15+np.sin(np.pi*np.arange(nx)[:,None]/(nx-1)))
        if mode==2:self.weight*=1+(x[:,None]<2)
    def ev(self,y,jac=False,audit=False):
        A,H,D,Ax,Hq,Dq=self.M
        W=self.base.copy()
        for j,I,V in self.mats:
            for l,t in enumerate(V):W[...,j+3*l]+=t@y[I]
        T,p,b,tx,px,bx,tq,pq,bq=np.moveaxis(W,-1,0)
        cp=np.cos(p);sp=np.sin(p);sb=np.sin(b);cb=np.cos(b)
        f=cp*sb*tq-cb*pq;h=bq+sp*tq
        a0=Ax-Hq-D*f
        a1=cp*(H*tq-A*tx)-Dq*sb-D*h*cb
        a2=A*px-H*pq-Dq*cb+D*h*sb
        R=np.stack((a0,a1,a2),axis=-1)
        if audit:
            return W,R
        u=(R*self.weight[...,None]).ravel()
        if not jac:return u
        def vec(a,b,c):return np.stack(np.broadcast_arrays(a,b,c),axis=-1)
        ax=vec(0,-A*cp,0);aq=vec(-D*cp*sb,H*cp-D*sp*cb,D*sp*sb)
        dv=vec(D*sp*sb*tq,-sp*(H*tq-A*tx)-D*cp*tq*cb,D*cp*tq*sb)
        dx=vec(0,0,A);dq=vec(D*cb,0,-H)
        rv=vec(-D*(cp*cb*tq+sb*pq),-Dq*cb+D*h*sb,Dq*sb+D*h*cb)
        rq=vec(0,-D*cb,D*sb)
        Q=[(None,ax,aq),(dv,dx,dq),(rv,None,rq)]
        J=np.empty(u.shape+(len(y),),order='F')
        for j,I,V in self.mats:
            src=sum((Y*self.weight[...,None])[...,None]*t[:,:,None,:] for Y,t in zip(Q[j],V) if Y is not None)
            J[:,I]=src.reshape(len(u),len(I))
        return u,J
    def audit(self,y):
        W,R=self.ev(y,audit=True)
        A,H,D,Ax,Hq,Dq=self.M
        T,p,b,tx,px,bx,tq,pq,bq=np.moveaxis(W,-1,0)
        cp=np.cos(p);sp=np.sin(p);sb=np.sin(b);cb=np.cos(b)
        si=np.sin(self.q+T);co=np.cos(self.q+T)
        def xyz(*z):return np.stack(z,axis=-1)
        T0=xyz(-cp*si,cp*co,sp)
        R0=xyz(co,si,0*sp);V0=xyz(sp*si,-sp*co,cp)
        U0=sb[...,None]*R0+cb[...,None]*V0
        Xx=H[...,None]*T0+D[...,None]*U0
        Xq=A[...,None]*T0
        J=integrate(self.x)
        residual=R[...,0:1]*T0+R[...,1:2]*R0+R[...,2:]*V0
        mat=lambda B:(J@B.reshape(len(J),-1)).reshape(B.shape)
        Q=Xq-mat(residual)
        V=Q/A[...,None];U=(Xx-H[...,None]*V)/D[...,None]
        dot=lambda u,v:np.sum(u*v,axis=-1)
        A1=dot(U,U)-1;A2=dot(V,V)-1;A3=dot(U,V)
        cost=.5*abs(A1+A2)+np.hypot(.5*(A1-A2),A3)
        l=(-cp*cb*tq-sb*pq)/A;m=(bq+sp*tq)/A
        h=(bx+sp*tx-H*m)/D
        C=.5*abs(l+h)+np.hypot(.5*(l-h),m)
        w=np.linalg.norm(residual,axis=-1)/(D*A)
        i,j=np.unravel_index(np.argmax(w),w.shape)
        k=mat(Xx)
        height=k[-1,:,2]-self.amp*shape(4.)[6]*np.cos(2*self.q)
        return dict(amp=self.amp,drift=self.drift,gram=cost.max(),C=C.max(),
          E=w.max(),x=self.x[i],q=self.q[j],rms=np.mean(w*w)**.5,
          dz=np.ptp(height),lip=np.min(cp),junction=np.max(abs(cost[-1])))

rows=[];states={}
orders=[[(8,4),(14,7),(21,10)],[(9,5),(16,8),(22,11)],[(10,6),(15,9),(19,12)]][word]
amps=[[.332,.331,.32,.28,.24,.16,.08,0],[0,.08,.16,.24,.28,.32,.331],[.28,.16,0]][word]
olds={}
for ia,amp in enumerate(amps):
    cur={}
    for i,(n,J) in enumerate(orders):
        f=Fit(amp,n,J,word)
        if i==0 and olds and word!=2:
            old=olds[0]
        elif i==0:old={}
        else:old=cur[i-1]
        y=np.array([old.get(k,0.) for k in f.labels])
        if not rows:
            u,G=f.ev(y,True)
            d=np.random.default_rng(608).normal(size=len(y));d/=np.linalg.norm(d)
            err=max(abs((f.ev(y+d*1.e-6)-f.ev(y-d*1.e-6))/(2.e-6)-G@d))
            print("VALIDATE",amp,np.max(abs(u)),err,flush=True)
            if amp==e:assert max(abs(u))<1.e-9
            assert err<1.e-6
        if amp!=e:
            def step(y):
                r,A=f.ev(y,True);return r@r,A.T@r,A.T@A
            mu=1.e-5
            for it in range([23,16,12][i]):
                s,g,M=step(y)
                diag=M.diagonal().clip(1.e-7)
                for k in range(12):
                    d=solve(M+np.diag(diag*mu),-g,assume_a='pos')
                    v=f.ev(y+d);gain=s-v@v
                    if gain>0:
                        y+=d
                        rate=gain/(d@(mu*diag*d-g))
                        mu=max(1.e-12,mu*(.23 if rate>.7 else .87 if rate>.18 else 1.7))
                        break
                    mu*=6.
                else:break
                if gain<1.e-10*s:break
        cur[i]=dict(zip(f.labels,y))
        check=Fit(amp,n,J,word,True)
        res=dict(n=n,J=J,**check.audit(y))
        print("WELD",json.dumps(res),flush=True)
        rows.append(res);states["fit%d_%d"%(ia,i)]=y
        Path("fits.json").write_text(json.dumps(rows))
        np.savez_compressed("fits.npz",**states)
    olds=cur
for name in ("fits.json","fits.npz"):
    data=Path(name).read_bytes();print("DIGEST",name,len(data),hashlib.sha256(data).hexdigest())
