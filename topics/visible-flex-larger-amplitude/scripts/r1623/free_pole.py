"""Shared physical positions through x=4 to a free smooth polar disk."""
from pathlib import Path
import os, json, hashlib
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import null_space,solve
from scipy.optimize import least_squares
from numpy.polynomial.chebyshev import chebvander, chebder
import math

word=int(os.environ['FREE_FIELDS'])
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
    return (y[1],-Q*y[0],-2*P,L/y[0]**2)
ode=solve_ivp(rhs,[0,55],[1.,0.,0.,0.],method='DOP853',rtol=5.e-14,atol=5.e-15,dense_output=True)
assert ode.success


def shape(x):
    x=np.asarray(x);g,gp,lh=ode.sol(x.ravel())[:3].reshape((3,)+x.shape)
    P,Q=pot(x);r=1/g;u=gp/g;h=np.exp(lh)
    l=L*r*r;rp=-r*u;ap=-r*h*(u+2*P);eta=ap/l
    b=h*(u+P/2)/L;bp=-eta*rp
    return r,rp,l,h,r*h,ap,b,bp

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
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix, vstack, eye, diags
from scipy.sparse.linalg import spsolve
def dot(a,b):return np.sum(a*b,-1)
def vec(*x):return np.stack(np.broadcast_arrays(*x),axis=-1)
def src(x,q,m):
    r,rp,zp,h,a,ap,b,bp=shape(x);P,Q=pot(x)
    z=ode.sol(x.ravel())[3].reshape(x.shape)
    u=-rp/r;up=-Q-u*u;t=2*(Q+P*P)
    rpp=r*(u*u-up);app=a*((u+2*P)**2-up-2*t)
    bpp=h/L*(2*P*u*(u+2*P)-up*(u+2*P)-u*(up+2*t))
    C=np.cos(2*q);S=np.sin(2*q)
    def V(r,a,z,b):return vec(r+m*a*C,-.5*m*a*S,z+m*b*C)
    def W(r,a,b):return vec(-1.5*m*a*S,r,-2*m*b*S)
    return np.stack((V(r,a,z,b),V(rp,ap,zp,bp),W(r,a,b),
        V(rpp,app,-2*u*zp,bpp),W(rp,ap,bp),vec(-r-3*m*a*C,-1.5*m*a*S,-4*m*b*C)))

from scipy.sparse import kron,hstack
from scipy.optimize import brentq
from numpy.polynomial import Polynomial as Poly
def grid(n,d,audit):
    nu=(4 if audit else 2)*n+8
    x=4*np.arange(nu+1)/nu
    if audit:x=np.unique(np.r_[x,4+np.arange(-18,1)*.008])
    npole=(4 if audit else 2)*d+9
    t=(np.arange(npole)+(.284 if audit else .5))/npole
    edge=shape(4.)[0]
    y=[brentq(lambda z:float(shape(z)[0])-edge*b,4.,48.) for b in t[::-1]]
    return np.r_[x,y]

def radial(x,n,d,j,vertical):
    coord=x<=4
    knots=np.r_[[0.]*5,np.linspace(0.,4.,n+1),[4.]*5]
    nc=len(knots)-6
    p=BSpline(knots,np.eye(nc),5)
    raw=np.stack([p(np.minimum(x,4.),i) for i in range(3)])
    E=np.stack([p(4.,i)[-3:] for i in range(3)])
    t=shape(np.maximum(x,4.))[0]/shape(4.)[0]
    u=-shape(np.maximum(x,4.))[1]/shape(np.maximum(x,4.))[0]
    t1=-u*t
    t2=(pot(np.maximum(x,4.))[1]+2*u*u)*t


    m=abs(2*j+int(not vertical))
    y=Poly([0.,1.])
    tail=[]
    for l in range(d+1):
        v=y**m*(1-y*y)**l
        tail.append(np.stack([v(t),v.deriv()(t)*t1,v.deriv(2)(t)*t1**2+v.deriv()(t)*t2]))
    tail=np.stack(tail,-1)
    lift=np.linalg.solve(E,tail[:,0,:])
    A=np.eye(nc)[:,3:-3]
    if not vertical:
        a=np.zeros((nc,1));a[:3]=1.
        A=np.hstack((a,A))
    Z=raw@A
    Z[:,~coord,:]=0
    tail[:,coord,:]=raw[:,coord,-3:]@lift
    return np.concatenate([Z,tail],axis=-1)
def angular(q,j,vertical):
    k=2*j
    c=np.cos(q*k);s=np.sin(q*k);z=0*c
    if vertical:return np.stack((vec(z,z,c),vec(z,z,-k*s),vec(z,z,-k*k*c)))
    g=k+1
    y=vec(c,s,z)
    return np.stack((y,g*vec(-s,c,z),-g*g*y))
def basis(x,q,n,J,d,amp):
    tags=[];ops=[[] for _ in range(6)]
    for a in [0,1]:
        for j in range(-J if not a else 0,J+1):
            if amp==0 and j%2:continue
            B=radial(x,n,d,j,a)
            z=angular(q,j,a)
            tags.extend((a,j,l) for l in range(B.shape[-1]))
            for i,(dx,dq) in enumerate([(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]):
                ops[i].append(kron(csr_matrix(B[dx]),csr_matrix(z[dq].reshape(-1,1)),format='csr'))
    return tags,[hstack(cols,format='csr') for cols in ops]

def contraction(v):
    n=len(v)
    return csr_matrix((v.ravel(),np.arange(3*n),np.arange(0,3*n+1,3)),shape=(n,3*n))
def a(x):return x[:,None]
class Join:
    def __init__(self,amp,n,J,d,m,audit=False):
        self.amp=amp
        self.x=x=grid(n,d,audit)
        self.q=q=(np.arange((7 if audit else 3)*J+15)+(.2417 if audit else 0.))*np.pi/((7 if audit else 3)*J+15)
        self.base=src(x[:,None],q,amp).reshape(6,-1,3)
        self.tags,self.ops=basis(x,q,n,J,d,amp)
        self.n,self.d=n,d
        self.edge=np.flatnonzero(x==4)[0]
        self.contrast=np.array([30.*(1-a)*(j%2)*(l==0) for a,j,l in self.tags])
        A,H,D,*_=known(x[:,None],q)
        self.a,self.b,self.c=(1/D).ravel(),(-H/(A*D)).ravel(),(1/A).ravel()
        self.wc=[.018,.055,.006][m]
        self.ws=.3
    def ev(self,y,jac=False,audit=False):
        X,U,V,S,P,Q=[x+(t@y).reshape(-1,3) for t,x in zip(self.ops,self.base)]
        A,B,C=self.a,self.b,self.c
        u=a(A)*U+a(B)*V;v=a(C)*V
        g0=dot(u,u)-1;g1=dot(u,v);g2=dot(v,v)-1
        G=.5*abs(g0+g2)+np.hypot(.5*(g0-g2),g1)
        E,F,H=dot(U,U),dot(U,V),dot(V,V);det=E*H-F*F
        N=np.cross(V,U)/a(np.sqrt(det))
        l,m,n=dot(N,S),dot(N,P),dot(N,Q)
        t=np.sqrt(H/det);r=-F*t/H;s=1/np.sqrt(H)
        hxx=l*t*t+2*m*t*r+n*r*r;hxq=s*(m*t+n*r);hqq=n*s*s
        avg=.5*(hxx+hqq)
        angle=.5*np.arctan2(2*hxq,hxx-hqq)+np.where(avg<0,np.pi/2,0)
        R=t*np.cos(angle);T=r*np.cos(angle)+s*np.sin(angle)
        curvature=l*R**2+2*m*R*T+n*T*T
        beta=np.array([1.,1.,.12])
        supp=dot(X*beta,N)/dot(N*beta,N)
        if audit:
            Z=G.reshape(len(self.x),-1)
            i,j=np.unravel_index(G.argmax(),Z.shape)
            p=dot(X,X).reshape(len(self.x),-1)
            return dict(gram=G.max(),x=self.x[i],q=self.q[j],wall=Z[:self.edge].max(),cap=Z[self.edge:].max(),contrast=self.contrast@y/30.,seam=Z[self.edge].max(),waist=Z[0].max(),
                C=abs(curvature).max(),supmin=supp.min(),w0=p[0].min()**.5,w1=p[0].max()**.5,
                mean=np.mean(X.reshape(len(self.x),-1,3)[-1,:,2]))
        hot=abs(curvature)>3.005
        cold=supp<.342
        val=np.r_[g0,np.sqrt(2.)*g1,g2,self.wc*(abs(curvature[hot])-3.005),self.ws*(supp[cold]-.342),self.contrast@y]
        if not jac:return val
        I,dx,dq,dxx,dxq,dqq=self.ops
        rows=[contraction(2*a(A)*u)@dx+contraction(2*a(B)*u)@dq,
              np.sqrt(2.)*(contraction(a(A)*v)@dx+contraction(a(B)*v+a(C)*u)@dq),
              contraction(2*a(C)*v)@dq]
        def count(Z):
            return (H*dot(U,Z)-F*dot(V,Z))/det,(E*dot(V,Z)-F*dot(U,Z))/det
        def sub(t,h):
            return t[np.flatnonzero(np.repeat(h,3))]
        if hot.any():
            tt,ss=count(a(R*R)*S+a(2*R*T)*P+a(T*T)*Q)
            Z=a(2*curvature)*(a(R)*U+a(T)*V)
            def sp(v,t):return contraction(v[hot])@sub(t,hot)
            M=sp(a(R**2)*N,dxx)+sp(a(2*R*T)*N,dxq)+sp(a(T*T)*N,dqq)
            M-=sp(a(tt)*N+a(R)*Z,dx)+sp(a(ss)*N+a(T)*Z,dq)
            rows.append(diags(self.wc*np.sign(curvature[hot]))@M)
        if cold.any():
            den=dot(N*beta,N)
            tu,tv=count((X-2*a(supp)*N)*beta/a(den))
            def sc(v,t):return contraction(v[cold])@sub(t,cold)
            rows.append(self.ws*(sc(N*beta/a(den),I)-sc(a(tu)*N,dx)-sc(a(tv)*N,dq)))
        rows.append(csr_matrix(self.contrast.reshape(1,-1)))
        return val,vstack(rows,format='csr')


def transfer(y,f,g):
    x=np.r_[np.linspace(0.,4.,120),np.linspace(4.00001,14.,90)]
    w=np.zeros(len(g.tags))
    for a,j in set((a,k) for a,k,l in f.tags):
        i=[u for u,b in enumerate(f.tags) if b[:2]==(a,j)]
        r=[u for u,b in enumerate(g.tags) if b[:2]==(a,j)]
        s=radial(x,f.n,f.d,j,a)[0]
        t=radial(x,g.n,g.d,j,a)[0]
        if r:w[r]=np.linalg.lstsq(t,s@y[i],rcond=1.e-13)[0]
    return w
import hashlib
rows=[];states={}
orders=[[(10,4,2),(18,7,3),(28,10,4)],[(12,4,2),(19,7,3),(30,9,5)],[(13,5,3),(22,8,4),(32,10,6)]][word]
amps=[[.332,.331,.32,.28,.24,.16,.08,0.],[0.,.16,.28,.32],[0.,.08,.24]][word]
rng=np.random.default_rng(619)
for ia,m0 in enumerate(amps):
    old=None
    for j,(n,m,d0) in enumerate(orders):
        f=Join(m0,n,m,d0,word);f.n=n
        if old is None:y=np.zeros(len(f.tags))
        else:y=transfer(y,old,f)
        if not rows:
            v,J=f.ev(y,True)
            g=rng.normal(size=len(y));g/=np.linalg.norm(g)
            err=max(abs((f.ev(y+g*1.e-7)-f.ev(y-g*1.e-7))/(2.e-7)-J@g))
            print('CAL',err,max(abs(v)),flush=True)
            assert err<1.e-5
            if m0==e:assert max(abs(v))<1.e-9
        if m0!=e:
            mu=4.e-6
            for it in range([21,16,12][j]):
                r,A=f.ev(y,True)
                g=A.T@r;M=(A.T@A).tocsc();s=r@r
                d=M.diagonal().clip(1.e-6)
                for trial in range(13):
                    p=spsolve(M+diags(mu*d,format='csc'),-g)
                    v=f.ev(y+p)
                    if v@v<s:
                        y+=p;mu=max(mu*.28,1.e-10);break
                    mu*=7.
                else:break
                if s-v@v<1.e-9*s:break
        old=f;states["p%d_%d"%(ia,j)]=y
        score=Join(m0,n,m,d0,word,True).ev(y,audit=True)
        v=dict(amp=m0,n=n,J=m,d=d0,**score)
        print('FREE',json.dumps(v),flush=True)
        rows.append(v)
        Path('free.json').write_text(json.dumps(rows))
        np.savez_compressed('free.npz',**states)
for name in ('free.json','free.npz'):
    data=Path(name).read_bytes();print('DIGEST',name,len(data),hashlib.sha256(data).hexdigest())
