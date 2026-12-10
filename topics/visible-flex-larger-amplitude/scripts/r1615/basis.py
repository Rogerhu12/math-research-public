"""Two coupled angular modes: spectral constraint plus full marked position experiment."""
from pathlib import Path
import os, json, hashlib
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import null_space,solve
from scipy.optimize import least_squares
from numpy.polynomial.chebyshev import chebvander, chebder
import math

word=int(os.environ['PAIR_METRIC'])
B,L,e=.5704,.2415,.332

def elevate(c):
    k=np.arange(len(c)+1)/len(c)
    return (1-k)*np.r_[c,0.]+k*np.r_[0.,c]
ref=elevate(elevate(np.r_[0.,np.arange(1,6)*np.array([1.4375,.546,.502,.565,1.])/5]))
def pot(x):
    t=np.tanh(x);w=t*t
    f=np.polynomial.polynomial.polyval(w,coeff)
    y=np.polynomial.polynomial.polyval(w,dcoeff)
    p=B*t*f
    return p,B*(1-w)*(.5*f+w*y)-p*p
def rhs(x,y):
    P,Q=pot(x)
    return (y[1],-Q*y[0],-2*P,L/y[0]**2)
def tail(x,u):
    p,q=pot(x)
    return (u[1],12*p*u[1]-24*(q+p*p)*u[0])
def model(p,long=False):
    global L,K,coeff,dcoeff,ode,other,f0,E2,E6
    L=.2415+.022*p[-3];K=ref+np.r_[np.array([.02,.225,.42,.37,.36,.4,.34])*p[:7],0.]
    E6=.011*p[-1];E2=e+.015*p[-2]
    coeff=np.zeros(8)
    for i,v in enumerate(K):
        for j in range(8-i):coeff[i+j]+=v*math.comb(7,i)*(-1)**j*math.comb(7-i,j)
    dcoeff=np.arange(1,8)*coeff[1:]
    T=19 if long else 10
    ode=solve_ivp(rhs,[0,9],[1.,0.,0.,0.],method='DOP853',rtol=3.e-11,atol=2.e-13,dense_output=True)
    if not ode.success or np.min(ode.y[0])<.3:return None
    other=solve_ivp(tail,[T,0],[1.,0.],method='DOP853',rtol=3.e-11,atol=1.e-13,dense_output=True)
    if not other.success:return None
    f0,df=other.y[:,-1]
    return np.array([df/np.hypot(f0,df),f0])
def geom(x,q):
    g,gp,lh,z=ode.sol(x[:,0])[:,:,None]
    f,fx=other.sol(x[:,0])[:,:,None]/f0
    r=1/g;u=gp/g;h=np.exp(lh)
    P,Q=pot(x);up=-Q-u*u
    s=r*r
    def vec(*a):return np.stack([np.broadcast_to(w,(len(x),len(q))) for w in a],-1).copy()
    X=vec(r,0,z);U=vec(-r*u,0,L*s);V=vec(0,r,0)
    A=vec(r*(u*u-up),0,-2*L*u*s);D=vec(0,-r*u,0);C=vec(-r,0,0)
    for m,h0,h1 in [(2,E2*h,-2*E2*P*h),(6,E6*h**3*f,E6*h**3*(fx-6*P*f))]:
        co=np.cos(m*q);si=np.sin(m*q);j=m-1/m
        a=r*h0;ax=r*(h1-u*h0);axx=-2*u*ax-(m*m-1)*Q*a
        b=(u*h0-h1/(m*m))/L;bx=u*(h1-u*h0)/L
        bxx=(up*(h1-u*h0)+u*(-m*m*Q*h0-up*h0-u*h1))/L
        X+=vec(a*co,-a*si/m,b*co)
        U+=vec(ax*co,-ax*si/m,bx*co)
        V+=vec(-j*a*si,0,-m*b*si)
        A+=vec(axx*co,-axx*si/m,bxx*co)
        D+=vec(-j*ax*si,0,-m*bx*si)
        C+=vec(-j*m*a*co,-j*a*si,-m*m*b*co)
    return r,u,P,Q,X,U,V,A,D,C
def budget(dense=False):
    x=np.linspace(0.,8,401 if dense else 81)[:,None]
    q=np.linspace(0.,np.pi/2,121 if dense else 15)
    r,u,P,Q,Y,X,T,A,D,C=geom(x,q)
    N=np.cross(T,X);N/=np.sqrt(d(N,N))[...,None]
    ls,ms,ns=d(N,A),d(N,D),d(N,C)
    E,H,G=d(X,X),d(X,T),d(T,T);det=E*G-H*H
    avg=(G*ls+E*ns-2*H*ms)/(2*det)
    C=abs(avg)+np.sqrt(np.maximum(0.,avg**2-(ls*ns-ms*ms)/det))
    W=np.array([1.,1.,.12])
    S=d(Y*W,N)/d(N*W,N)
    DD=2*np.sqrt(d(Y,Y))
    if dense:return [DD.max(),C.max(),S.min(),2*abs(E2+E6)/DD.max(),r.min()]
    return np.r_[np.maximum(DD-3.28,0).ravel(),
           np.maximum(DD-9.96*(E2+E6),0).ravel(),np.maximum(C-3.014,0).ravel(),
           np.maximum(.336-S,0).ravel()]
def obj(p):
    a=model(p)
    if a is None or abs(a[1])<1.e-5:return np.full(81*15*4+11,300.)
    target=[.45,-.45,.80,-.80,.25,-.25][word]
    rg=.012*p
    rg[-1]=.4*(p[-1]-target)
    return np.r_[budget(),6*a[0],rg]
def find():
    rng=np.random.default_rng(616+word)
    points=[]
    for it in range(65):
        p=np.r_[rng.normal(0.,.85,7),rng.uniform(-.5,1),0.,.05]
        a=model(p)
        if a is not None and abs(a[1])>1.e-4:
            points.append((p,a))
    seeds=[]
    for k,(p,a) in enumerate(points):
        for z,b in points[:k]:
            if a[0]*b[0]>=0 or a[1]*b[1]<0:continue
            x=(p*b[0]-z*a[0])/(b[0]-a[0])
            r0=obj(x);seeds.append((r0@r0,len(seeds),x))
    candidates=sorted(seeds)[:15]
    p=candidates[min(word,len(candidates)-1)][-1] if candidates else np.zeros(10)
    return p.clip(-6.2,6.2)
def d(a,b):return np.sum(a*b,axis=-1)
def tr(a,b):return np.sum(a*b[...,None],axis=-2)
def ave(a,w):return np.mean(a*w,axis=1,keepdims=True)
def primitive(q):
    m=len(q);v=q[:,None]-q
    freq=np.arange(1,m,2)
    def I(f):return (2/m)*np.sum(np.sin(v[...,None]*f)/f,axis=-1)
    return I(freq),I(freq+1)
class Ring:
    def __init__(self,amp,n,J,mode,audit=False):
        self.amp,self.n,self.mode=amp,n,mode
        nx,nq=(2*n+6,4*J+14) if not audit else (4*n+16,8*J+26)
        # Cluster x at the waist and change of sign. Include the far cap.
        j=2*np.arange(1,J+1)
        if amp==0:j=j[j%4==0]
        self.j=j;self.h=len(j)
        eta=[.51,.39,.46][mode]
        if audit:
            x=np.linspace(0.,7.45,nx)
        else:
            v=np.cos(np.arange(nx)*np.pi/nx);x=np.arctanh(np.sqrt(.5*(1-v)))/eta
            x=np.minimum(x,8.)
        q=(np.arange(nq)+(.373 if audit else 0))*np.pi/nq
        self.x,self.q=x,q
        nu=np.arange(1,nq,2)
        self.rim=(2/nq)*np.sum(np.sin((np.array([0.,np.pi/2])[:,None]-q)[...,None]*nu)/nu,axis=-1)
        self.goal=2*amp*(E2+E6)
        self.penalty=45.
        self.I,self.Iz=primitive(q)
        x=x[:,None]
        r,u,P,Q,W,X,T,B2,K,Q2=geom(x,q)
        X=X/r[...,None];T=T/r[...,None];K=K/r[...,None]
        self.r=r;self.rho=rho=-u;self.z0=L*r
        self.A=A=np.sqrt(d(T,T))
        self.Ax=d(K,T)/A
        self.H=H=d(X,T)/A
        self.D2=d(X,X)-H*H
        self.D=np.sqrt(self.D2)
        self.T=np.arctan(-amp*T[...,0])
        self.Tx=-amp*(K[...,0]-rho*T[...,0])/(1+(amp*T[...,0])**2)
        self.v=amp*T[...,2];self.vx=amp*K[...,2]
        self.S=np.sin(q[:,None]*j)
        t=np.tanh(eta*x);b0=chebvander((2*t*t-1).ravel(),n-1)
        b1=(b0[:,:-1]@chebder(np.eye(n)))*(4*eta*t*(1-t*t))
        w=np.tanh(.83*x)
        l=np.where(j==2,1,2)
        H=r**l*w**3
        K=r**l*(rho*l*w**3+2.49*w*w*(1-w*w))
        G=np.broadcast_to(r**2,H.shape);G1=2*rho*G
        F=np.concatenate((G,H),axis=1)[...,None];K=np.concatenate((G1,K),axis=1)[...,None]
        self.B=b0[:,None,:]*F
        self.Bx=b1[:,None,:]*F+b0[:,None,:]*K
        self.Bx[:,len(j):]+=rho[...,None]*self.B[:,len(j):]
        self.weight=np.ones_like(self.A)
        if mode==1:self.weight*=np.sqrt(.16+np.minimum(.84,x/1.1))
        if mode==2:self.weight/=np.maximum(.28,r**.75)
    def prim(self,a,b):
        def I(t,P):
            s=t.shape
            return (t.reshape(s[0],s[1],-1).transpose(0,2,1)@P.T).transpose(0,2,1).reshape(s)
        v=I(a,self.I)
        return np.stack((v.real,v.imag,I(b,self.Iz)),axis=2)
    def ev(self,y,jac=False,audit=False):
        q=self.q;S=self.S
        def seq(M):return np.split(np.einsum('ijk,jk->ij',M,y.reshape(-1,self.n)),2,axis=1)
        t,v=seq(self.B);tx,vx=seq(self.Bx)
        T=self.T+t@S.T;tx=self.Tx+tx@S.T
        v=self.v+v@S.T;vx=self.vx+vx@S.T
        A,H,D=self.A,self.H,self.D
        C2=A*A-v*v
        if C2.min()<.04:return None
        C=np.sqrt(C2);cx=(A*self.Ax-v*vx)/C
        U=np.exp(1j*(q+T))
        K=1j*U*C;F=U*(-tx*C+1j*cx)
        T=np.stack((K.real,K.imag,v),-1)/A[...,None]
        W=self.prim(F,vx)
        z=T[...,2];f=d(W,T);a=ave(1-z*z,A);b=ave(W[...,2]-f*z,A)
        c=ave(d(W,W)-f*f-self.D2,A)
        dl=b*b-a*c
        if dl.min()<=0:return None
        Z=(np.sqrt(dl)-b)/a
        W[...,2]+=Z
        h=d(W,T);m=(h-H)/D;k=(d(W,W)-h*h-self.D2)/self.D2
        res=np.stack((m,.5*k),axis=2)*self.weight[...,None]
        h1,h2=self.rim[0]@K[0].real,self.rim[1]@K[0].imag
        pin=h1-h2-self.goal
        out=np.append(res.ravel(),self.penalty*pin)
        if audit:
            g=.5*abs(k+m*m)+np.hypot(.5*(k+m*m),m)
            i,l=np.unravel_index(g.argmax(),g.shape)
            P=self.prim(K,v)*self.r[...,None]
            Y=W*self.r[...,None];Q=T*(A*self.r)[...,None]
            normal=np.cross(Q,Y);normal/=np.linalg.norm(normal,axis=2,keepdims=True)
            from scipy.integrate import cumulative_simpson
            P[...,2]+=cumulative_simpson(Z*self.r,x=self.x,axis=0,initial=0)
            A0=np.gradient(Y,self.x,axis=0,edge_order=2)
            B0=np.stack((F.real,F.imag,vx),axis=2)*self.r[...,None]
            def dq(V):
                w=np.concatenate((V,V*[-1,-1,1]),axis=1)
                return np.fft.ifft(np.fft.fft(w,axis=1)*(1j*np.fft.fftfreq(w.shape[1],1/w.shape[1]))[None,:,None],axis=1).real[:,:len(q)]
            C0=dq(Q)
            l0=d(A0,normal);m0=d(B0,normal);n0=d(C0,normal)
            E=d(Y,Y);H=d(Y,Q);G=d(Q,Q);det=E*G-H**2
            hm=(E*n0+G*l0-2*H*m0)/(2*det)
            kc=abs(hm)+np.sqrt(np.maximum(0.,hm**2-(l0*n0-m0**2)/det))
            beta=np.array([1.,1.,.12])
            sup=d(P*beta,normal)/d(normal*beta,normal)
            return dict(pin=pin,half=[h1,h2],target=self.goal,gram=g.max(),shear=abs(m).max(),transverse=abs(k).max(),x=self.x[i],q=q[l],
                support=sup.min(),curv=kc[self.x<5.5].max(),v=(Z/self.z0).min(),
                angular=abs(d(T,T)-1).max(),mean=abs(ave(k*self.D2,A)).max())
        if not jac:return out
        # Local derivative with respect to angular coefficients and x velocities
        zero=np.zeros_like(F);c0=-v/C
        def packed(*a):return (np.stack(a,axis=-1)[...,None]*S[None,:,None,:]).reshape(A.shape+(-1,))
        dk=packed(1j*K,1j*U*c0,zero,zero)
        z0=np.zeros_like(v);j1=np.ones_like(v)
        dv=packed(z0,j1,z0,z0)
        angularD=dk
        dT=np.stack((dk.real,dk.imag,dv),axis=2)/A[...,None,None]
        dF=packed(1j*F,U*(-tx*c0-1j*(vx+cx*c0)/C),-U*C,1j*U*c0)
        dW=self.prim(dF,packed(z0,z0,z0,j1))
        dh=tr(dW,T)+tr(dT,W)
        de=tr(dW,W)-h[...,None]*dh
        dz=-ave(de,A[...,None])/np.sqrt(dl)[...,None]
        df=(dh+z[...,None]*dz)/D[...,None]
        dk=(de+(W[...,2]-h*z)[...,None]*dz)/self.D2[...,None]
        local=np.stack((df,dk),2)*self.weight[...,None,None]
        J,Q=np.split(local,2,axis=-1)
        M=J[...,None]*self.B[:,None,None,:,:]+Q[...,None]*self.Bx[:,None,None,:,:]
        rimD=self.rim[0]@angularD[0].real-self.rim[1]@angularD[0].imag
        Jpin=rimD[:2*self.h,None]*self.B[0]
        return out,np.vstack((M.reshape(len(out)-1,-1),self.penalty*Jpin.ravel()))

p=find()
print("FIRST",p.tolist(),flush=True)
sol=least_squares(obj,p,max_nfev=115,x_scale='jac',ftol=1.e-11,bounds=(-7.,7.))
p=sol.x
for scale in [8.,80.,800.]:
    ctl=p.copy()
    def finish(h):
        v=obj(h)
        v[-11]*=scale
        return np.r_[v,.09*(h-ctl)]
    p=least_squares(finish,p,max_nfev=17,x_scale='jac',bounds=(-7.,7.)).x
other_res=model(p,True)
report=dict(p=p.tolist(),E2=E2,E6=E6,evans=other_res.tolist(),L=L,K=K.tolist(),initial=budget(True))
print('PAIR',json.dumps(report),flush=True)
Path('pair.json').write_text(json.dumps(report))
rows=[];states={}
orders=[(8,5),(14,8),(19,10)]
amps=[1.,.86,.66,.44,.22,0.]
olds={}
def dump():
    Path('wings.json').write_text(json.dumps(rows));np.savez_compressed('wings.npz',**states)
for ia,amp in enumerate(amps):
    cur={}
    for i,(n,J) in enumerate(orders):
        f=Ring(amp,n,J,word%3)
        labels=[(l,h,k) for l in range(2) for h in f.j for k in range(n)]
        old=cur.get(i-1,olds.get(0,{}) if word%3!=2 else {})
        y=np.array([old.get(k,0.) for k in labels])
        if f.ev(y) is None:y*=0.
        if f.ev(y) is None:
            print("NO_ROOT",amp,n,J,flush=True);continue
        if amp==.86 and i==0:
            u,G=f.ev(y,True)
            dr=np.random.default_rng(609).normal(size=len(y));dr/=np.linalg.norm(dr)
            err=max(abs((f.ev(y+dr*1.e-6)-f.ev(y-dr*1.e-6))/(2.e-6)-G@dr))
            print("VALIDATE",amp,np.max(abs(u)),err,flush=True)

            assert err<1.e-5
        if amp!=1.:
            mu=1.e-5
            for it in range([20,16,12][i]):
                u,A=f.ev(y,True);s=u@u;g=A.T@u;M=A.T@A
                diag=M.diagonal().clip(1.e-8)
                for k in range(15):
                    step=solve(M+np.diag(diag*mu),-g,assume_a='pos')
                    v=f.ev(y+step);gain=-1 if v is None else s-v@v
                    if gain>0:
                        y+=step
                        rate=gain/(step@(mu*diag*step-g))
                        mu=max(1.e-12,mu*(.23 if rate>.7 else .87 if rate>.18 else 1.7))
                        break
                    mu*=6.
                else:break
                if gain<1.e-10*s:break
        cur[i]=dict(zip(labels,y))
        check=Ring(amp,n,J,word%3,True)
        score=check.ev(y,audit=True)
        if score is None:score=dict(failed='root')
        res=dict(amp=amp,n=n,J=J,**score)
        print("WINGS",json.dumps(res),flush=True)
        rows.append(res);states['r%d_%d'%(ia,i)]=y;dump()
    olds=cur
dump()
for name in ('pair.json','wings.json','wings.npz'):
    data=Path(name).read_bytes();print('DIGEST',name,len(data),hashlib.sha256(data).hexdigest())
