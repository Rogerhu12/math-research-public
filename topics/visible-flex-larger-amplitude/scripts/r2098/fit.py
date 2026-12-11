print(r'''"""First-order angular frames coupled to one free elliptic height, on a single shear.
Numerical development only. The stored controls are the actual finite states.
"""
import os, json, time, math, hashlib
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial,Legendre,Chebyshev
from scipy.special import eval_jacobi
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.linalg import cho_factor,cho_solve
import jax
jax.config.update("jax_enable_x64",True)
import jax.numpy as j
from actual_endpoints import phi,PARAMETERS
import directed_geometry as g

B=.5704;L=.2415*(1+PARAMETERS[0][3]);e=.332
b=.004;d=.00000294301450533
s=np.sqrt(1+b*b);c=np.sqrt(1+b*b+d*d);X=3.2
P=B*Polynomial([float(y) for y in phi])
P1=P.deriv()*Polynomial([1.,0.,-1.])
P2=P1.deriv()*Polynomial([1.,0.,-1.])
def ode(x,state):
    G,Gp,I,lh=state
    t=np.tanh(x);p=P(t)
    return [Gp,(p*p-.5*P1(t))*G,1/G**2,-2*p]
sol=solve_ivp(ode,(0.,27.),[1.,0.,0.,0.],method='DOP853',rtol=7e-14,atol=1e-15,max_step=.045,dense_output=True)
assert sol.success
rb=1/sol.sol(X)[0]
def jet(x):
    x=x[:,None];G,Gp,I,lh=sol.sol(x[:,0])[:,:,None]
    r=1/G;t=np.tanh(x);p=P(t);pp=P1(t);ppp=P2(t)
    h=np.exp(lh);u=Gp/G;up=p*p-.5*pp-u*u;upp=2*p*pp-.5*ppp-2*u*up
    w=u+p/2;wp=up+pp/2;wpp=upp+ppp/2
    a=r*h;am=-a*(u+2*p);amm=a*((u+2*p)**2-up-2*pp)
    f=h*w/L;fm=h*(wp-2*p*w)/L;fmm=h*(wpp-4*p*wp+(4*p*p-2*pp)*w)/L
    return [(r,a,f,L*I),(-u*r,am,fm,L*r*r),((u*u-up)*r,amm,fmm,-2*u*L*r*r)]
def p3(x,y,z):
    return np.stack(np.broadcast_arrays(x,y,z),axis=-1)
def dot(x,y):return np.sum(x*y,axis=-1)
def length(x):return np.sqrt(dot(x,x))
def mul(z,x):return z[...,None]*x
def det2(x,y):return x[...,0]*y[...,1]-x[...,1]*y[...,0]
def pair(row,q,k):
    r,a,f,z=row
    def cs(n):
        return n**k*np.cos(n*q+np.pi*k/2),n**k*np.sin(n*q+np.pi*k/2)
    z1,w1=cs(1);z2,w2=cs(2);z3,w3=cs(3)
    x=p3(r*z1,r*w1,z if not k else 0.)
    y=p3(e*a*(3*z1+z3)/4,e*a*(-3*w1+w3)/4,e*f*z2)
    p=x+y;m=x-y
    p0,p1,p2=np.moveaxis(p,-1,0);m0,m1,m2=np.moveaxis(m,-1,0)
    v=c*p0+d*m0
    return (p3((v+b*(m2-p2))/s,p1,(b*v+b*b*m2+p2)/s),p3((c*m0+d*p0)/s,m1,(b*v+s*s*m2)/s))
def geometry(x,q):
    j0,j1,j2=jet(x)
    return list(zip(pair(j0,q,0),pair(j1,q,0),pair(j0,q,1),pair(j2,q,0),pair(j1,q,1),pair(j0,q,2)))
def axis(data):
    pos,U,V,R,S,Y=data
    v=length(V);T=mul(1/v,V)
    a=dot(U,T);D0=U-mul(a,T);h=length(D0);D=mul(1/h,D0);N=np.cross(T,D)
    cp=length(T[...,:2]);alpha=np.arctan2(T[...,2],cp);th=np.arctan2(T[...,1],T[...,0])
    om=np.arctan2(N[...,2],D[...,2])
    def direction(Ui,Vi):
        vi=dot(T,Vi);Ti=mul(1/v,Vi-mul(vi,T))
        ai=dot(Ui,T)+dot(U,Ti)
        Bi=Ui-mul(ai,T)-mul(a,Ti)
        hi=dot(D,Bi);Di=mul(1/h,Bi-mul(hi,D))
        Ni=np.cross(Ti,D)+np.cross(T,Di)
        return (Ti[...,2]/cp,det2(T,Ti)/cp**2,
                (D[...,2]*Ni[...,2]-N[...,2]*Di[...,2])/cp**2,vi,ai,hi)
    rx=direction(R,S);rq=direction(S,Y)
    K=(dot(R,N)*dot(Y,N)-dot(S,N)**2)/(v*h)**2
    frame=np.stack([alpha,th,om,*rx[:3],*rq[:3]],axis=-1)
    intrinsic=np.stack([v,a,h,rq[4]-rx[3],rq[5],K],axis=-1)
    return frame,intrinsic
def dense(A):
    return A.reshape(-1,A.shape[-1])
def ref_frames(x,q):
    z,p=map(axis,geometry(x,q))
    err=np.max(abs(z[1]-p[1]))
    assert err<1e-8,err
    diff=p[0]-z[0]
    diff[...,:3]=np.arctan2(np.sin(diff[...,:3]),np.cos(diff[...,:3]))
    return dense(z[0]),dense(diff),dense(z[1])
def pair_basis(x,q,mx,kx,co):
    xx=2*x/X-1
    t=xx[:,None]
    base=np.polynomial.legendre.legvander(xx,kx-1)
    D=np.stack([Legendre.basis(i).deriv()(xx)*2/X for i in range(kx)],axis=1)
    out=np.zeros((len(x),len(q),9));ctl=co.reshape(-1,kx)
    offset=0
    for field in range(3):
        m0=int(field!=2);end=offset+mx+1-m0
        mm=np.arange(m0,mx+1)[:,None]
        T=np.cos(mm*q) if field==2 else np.sin(mm*q)
        Q=-mm*np.sin(mm*q) if field==2 else mm*np.cos(mm*q)
        W=(ctl[offset:end]/(1+mm+np.arange(kx))).T
        val=base@W;dx=D@W
        fix=(field==1)!=(mm[:,0]%2==0)
        j1=np.arange(kx)
        a=(-1)**(j1+kx)*j1*(j1+1)/(kx*(kx+1))
        Z=a@W[:,~fix]
        N=Legendre.basis(kx)
        val[:,~fix]-=N(xx)[:,None]*Z
        dx[:,~fix]-=N.deriv()(xx)[:,None]*(2/X)*Z
        dx[:,fix]=dx[:,fix]*(1+t)/2+val[:,fix]/X
        val[:,fix]*=(1+t)/2
        out[:,:,field]=val@T;out[:,:,field+3]=dx@T;out[:,:,field+6]=val@Q
        offset=end
    return dense(out)

def field_vectors(f):
    al,th,om,ax,tx,ox,aq,tq,oq=np.moveaxis(f,-1,0)
    ca,sa,co,so=np.cos(al),np.sin(al),np.cos(om),np.sin(om)
    t=p3(ca*np.cos(th),ca*np.sin(th),sa)
    w=p3(-sa*np.cos(th),-sa*np.sin(th),ca)
    u=p3(-np.sin(th),np.cos(th),0.)
    D=mul(co,w)+mul(so,u)
    return t,w,u,D
def derivative_q(a):
    n=a.shape[1];k=np.fft.fftfreq(n,1/n)
    return np.fft.ifft(np.fft.fft(a,axis=1)*(1j*k[None,:,None]),axis=1).real
def integrated(x,config,nx,nq,ts):
    # Develop the actual shoulder from the waist by the longitudinal vector and
    # independently recover its angular derivative by periodic differentiation.
    mx,kx,mc,kc,nt=config
    q=2*np.pi*np.arange(nq)/nq
    r=-np.cos(np.pi*np.arange(nx)/(nx-1));xx=X*(r+1)/2
    frame,delta,gin=ref_frames(xx,q)
    ncoef=(3*mx+1)*kx
    M=np.polynomial.chebyshev.chebvander(r,nx-1)
    mi=np.linalg.inv(M)
    Int=np.stack([Chebyshev.basis(i).integ(lbnd=-1)(r)*X/2 for i in range(nx)],axis=1)@mi
    Der=np.stack([Chebyshev.basis(i).deriv()(r)*2/X for i in range(nx)],axis=1)@mi
    v,a,h,*_=gin.T
    out=[]
    for t in ts:
        cc=np.polynomial.chebyshev.chebvander(np.array([2*t-1]),nt-1)[0]*4*t*(1-t)
        w=cc@x.reshape(nt,-1)
        raw=frame+t*delta
        raw+=pair_basis(xx,q,mx,kx,w[:ncoef])
        T,W,U,D=field_vectors(raw)
        Fx=(mul(a,T)+mul(h,D)).reshape(nx,nq,3)
        V=mul(v,T).reshape(nx,nq,3);k=np.fft.fftfreq(nq,1/nq)
        spec=np.fft.fft(V[0],axis=0);spec[0]=0.;k[0]=1
        curve=np.fft.ifft(spec/(1j*k[:,None]),axis=0).real
        F=curve[None]+(Int@Fx.reshape(nx,-1)).reshape(nx,nq,3)
        Fq=derivative_q(F)
        return xx,q,F,Fx,Fq
from cap_rim import CapRim
from scipy.linalg import null_space,solve_triangular
from scipy.linalg.blas import dsyrk
import urllib.request,zipfile,io
def get_file(which,sha):
    req=urllib.request.Request("https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/%d/zip"%which,headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"]})
    class RemoveAuth(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*a,**k):
            r=super().redirect_request(*a,**k)
            if r:r.remove_header("Authorization")
            return r
    with urllib.request.build_opener(RemoveAuth()).open(req,timeout=120) as resp:data=resp.read()
    assert hashlib.sha256(data).hexdigest()==sha
    return zipfile.ZipFile(io.BytesIO(data))
def recover(part):
    global cap
    disc=get_file(16506048369,"5063c269ad48b4c10b6e00a8fc867953856c8ae363521baab88d4671a7e96815")
    print('HEIGHT_CONTENTS',disc.namelist(),flush=True)
    name=next(x for x in disc.namelist() if x.endswith("holonomy-cap.npz"))
    cap=CapRim(io.BytesIO(disc.read(name)))
    aid,sha,paid=[[16513047516,"3fda4a799da4f71b5a79af47f80d92e0d21d7d03c174fe668f33d00ed1ee9fc5",36],[16512503192,"49b757e7e1cab0233740e9858c22f1ac966e5e150279a5ca5b52c5f2c42d2294",36],[16513082511,"23e99f56633930aa0c7f4197942c6e7a3a2305148c467d663e6e884cf62c303a",36],[16512972773,"5e47a0db2d5db27722449c429d3140df9e2bfd7ca7515502ca807894e3ebccc1",45]][part]
    z=get_file(aid,sha)
    old=np.load(io.BytesIO(z.read('coupled-state.npz')),allow_pickle=False)
    assert old["paid"]==paid and old['phase']==[.5,.125,1/24,.5][part]
    return old['controls'],tuple(old['config'])
def basis_x(x,D):
    return np.stack([[Chebyshev.basis(k).deriv(j)(2*x/X-1)*(2/X)**j for k in range(D+1)] for j in range(3)],axis=0).transpose(0,2,1)
def charts(D,M):
    E=basis_x(np.array([0.,X]),D)
    nodes,ww=np.polynomial.legendre.leggauss(D+1)
    P,Pr,Prr=basis_x(X*(nodes+1)/2,D)
    L=[]
    for m in range(M+1):
        C=np.vstack([E[[0,2] if not m%2 else [1],0], E[[1,2] if not m else [0,1,2],1]])
        C=C/np.linalg.norm(C,axis=1)[:,None]
        Z=null_space(C)
        S=np.vstack([P*(m+.1),Pr,.006*Prr])@Z
        S*=np.tile(np.sqrt(ww),3)[:,None]
        Q,U=np.linalg.qr(S,mode="reduced")
        A=Z@solve_triangular(U,np.eye(len(U)))
        assert np.max(abs(C@A))<3e-10
        L.append(A)
    return L
def baseline(x,q,phase):
    # Exact material rim jets with no fitted change of shape.
    # Differentiate the periodic traces of the position, x derivative and xx derivative.
    n=257;qs=2*np.pi*np.arange(n)/n
    z=cap(qs,phase,'rim')[[0,1,3]]
    z[0]-=z[0].mean(axis=0)
    # Exact mirror subspace. Suppress only the tiny parity residual of the interpolated return.
    z=.5*(z+z[:,(-np.arange(n))%n]*np.array([1.,-1.,1.]))
    f=np.fft.fft(z,axis=1)/n;freq=np.fft.fftfreq(n,1/n)
    t=Polynomial([0.,1/X]);u=t-1
    B=[t**3*(1-3*u+6*u**2),X*t**3*(u-3*u**2),.5*X**2*t**3*u**2]
    Y=np.exp(1j*q[:,None]*freq)
    out=[]
    for i,j0 in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
        R=np.stack([w.deriv(i)(x) for w in B],axis=-1)
        Q=np.einsum('qk,rkd->rqd',Y*(1j*freq)**j0,f).real
        out.append(np.einsum('nr,rqd->nqd',R,Q))
    return np.stack(out,axis=2)
def linear(x,q,L,sine,select=None):
    P=basis_x(x,len(L[0])-1);M=len(L)-1
    if select is not None:ix,iq=select
    Z=[]
    for m in range(int(sine),M+1):
        p=P@L[m]
        v=np.sin(m*q) if sine else np.cos(m*q)
        v1=m*np.cos(m*q) if sine else -m*np.sin(m*q)
        def row(i,t):
            if select is not None:return p[i,ix]*t[iq,None]
            return (p[i,:,None,:]*t[None,:,None]).reshape(len(x)*len(q),-1)
        Z.append(np.stack((row(0,v),row(1,v),row(0,v1),row(2,v),row(1,v1),row(0,-m*m*v)),axis=0))
    return np.concatenate(Z,axis=2)
def metrics(z,w):
    U,V,R,S,A=z.reshape(5,3)
    e,f,g=w;E=j.dot(U,U);G=j.dot(V,V);F=j.dot(U,V)
    N=j.cross(V,U);J=j.dot(N,N);N/=j.sqrt(J)
    h=j.dot(R,N);b=j.dot(S,N);c=j.dot(A,N)
    H=.5*(h*G-2*b*F+c*E)/J
    r=j.sqrt((h/E-H)**2+(b-F*h/E)**2/J+1.e-9)
    return j.array([E/e-1,(F-f)/j.sqrt(e*g),G/g-1,H+r,r-H])
def residual(z,w):
    r=metrics(z,w);gr=r[:3];k=r[3:]
    return j.concatenate((gr*j.sqrt(1+(gr/scale)**2),.10*jax.nn.softplus(142*(k-2.936))/142))
calc=jax.jit(jax.vmap(metrics))
err=jax.jit(jax.vmap(residual))
der=jax.jit(jax.vmap(jax.jacfwd(residual)))
def rowmaxima(r,x,q):
    where=np.argmax(abs(r),axis=0)
    return [[float(r[i,k]),float(x[i//len(q)]),float(q[i%len(q)])] for k,i in enumerate(where)]
def target(x,q):
    _,u,v,*_=geometry(x,q)[0]
    return np.stack([dot(u,u),dot(u,v),dot(v,v)],axis=-1).reshape(-1,3)
def warm_start(controls,cfg,L,phase):
    x,q,P,U,V=integrated(controls,cfg,83,208,[phase])
    capjet=baseline(x[-1:],q,phase)[0]
    A=np.vstack([U[-1],V[-1]]);B=np.vstack([capjet[:,1],capjet[:,2]])
    rot=np.angle(np.vdot(A[:,0]+1j*A[:,2],B[:,0]+1j*B[:,2]))
    W=np.array([[np.cos(rot),0.,np.sin(rot)],[0.,1.,0.],[-np.sin(rot),0.,np.cos(rot)]])
    y=P@W;u=U@W;v=V@W
    print('CAP_DISTANCE_BEFORE',rot,rowmax(np.vstack([u[-1]-capjet[:,1],v[-1]-capjet[:,2]])),rowmax(y[-1]-y[-1].mean(axis=0)-capjet[:,0]),flush=True)
    # Use the actual projected spatial data without another angular-frame iteration.
    F=np.stack((y,u,v),axis=2)
    p=np.arange(0,len(q)//2+1,2);x1=x[::2]
    Z=F[::2][:,p]-baseline(x1,q[p],phase)[:,:,:3]
    result=[None]*3
    for sine,fields in [(False,[0,2]),(True,[1])]:
        T=linear(x1,q[p],L,sine)
        J=np.vstack([T[0]*.6,T[1],T[2]])
        B=np.vstack([Z[:,:,i,:].reshape(-1,3)[:,fields]*(.6 if i==0 else 1.) for i in range(3)])
        coef=np.linalg.lstsq(J,B,rcond=1e-11)[0]
        for i,f in enumerate(fields):result[f]=coef[:,i]
    return np.concatenate(result)
def rowmax(x):return [float(np.max(abs(a))) for a in x.T]
def divisions(L):
    a=sum(v.shape[-1] for v in L);b=a-L[0].shape[-1]
    return [slice(0,a),slice(a,a+b),slice(a+b,2*a+b)]
def generate(x,q,L,z,phase):
    v=baseline(x,q,phase)
    for m,B in enumerate(divisions(L)):
        at=0
        for k in range(int(m==1),len(L)):
            A=L[k];sz=A.shape[-1]
            p=basis_x(x,A.shape[0]-1)@(A@z[B][at:at+sz])
            a=np.sin(k*q) if m==1 else np.cos(k*q)
            b=k*np.cos(k*q) if m==1 else -k*np.sin(k*q)
            for d0,(i,h) in enumerate([(0,a),(1,a),(0,b),(2,a),(1,b),(0,-k*k*a)]):
                v[:,:,d0,m]+=p[i,:,None]*h[None]
            at+=sz
    return v
class Band:
    def __init__(self,nx,nq,L,phase,mark):
        self.x=.5*X*(1-np.cos(np.linspace(0,np.pi,nx)))
        self.q=np.linspace(0,np.pi,nq)
        self.mark=mark
        self.base=baseline(self.x,self.q,phase).reshape(-1,6,3)
        self.goal=target(self.x,self.q)
        self.col=divisions(L)
        self.I=[linear(self.x,self.q,L,sine) for sine in [False,True]]
        self.factor=1/np.sqrt(len(self.goal))
    def solve(self,z,normal=False):
        X=self.base.copy()
        for k,B in enumerate(self.col):
            X[:,:,k]+=(self.I[k%2]@z[B]).T
        a=.5*(X[0,0]-X[len(self.q)-1,0]);t=np.linalg.norm(a)
        U=X[:,1:].reshape(-1,15)
        r=np.asarray(err(U,self.goal))*self.factor
        y=np.r_[r.ravel(),.75*(t-self.mark)]
        if not normal:return y
        h=np.asarray(der(U,self.goal)).reshape(len(X),5,5,3)
        g=np.zeros(len(z));H=np.zeros((len(z),len(z)))
        for j0 in range(0,len(X),640):
            ids=slice(j0,min(len(X),j0+640))
            nr=h[ids].shape[0]
            A=np.empty((nr,5,len(z)))
            for k,B in enumerate(self.col):
                A[:,:,B]=h[ids,:,:,k]@self.I[k%2][1:,ids,:].transpose(1,0,2)
            J=A.reshape(-1,len(z))*self.factor
            H+=J.T@J
            g+=J.T@r[ids].ravel()
        chord=np.concatenate([.375*(a[k]/t)*(self.I[k%2][0,0]-self.I[k%2][0,len(self.q)-1]) for k in range(3)])
        g+=chord*y[-1]
        H+=np.outer(chord,chord)
        return y,H,g
import fixed_dirichlet_cap as geom
def radial(x,y,m,D,K):
    R=geom.R
    sx=basis_x(x,D)
    a=np.zeros((6,len(x)+len(y),D+K+1))
    a[:,:len(x),:D+1]=sx[[0,1,0,2,1,0]]
    t=2*y*y-1
    def ym(k,f):
        return f*y**k if f else np.zeros_like(y)
    for j0 in range(K):
        z=eval_jacobi(j0,0,m,t)
        p=(j0+m+1)*eval_jacobi(j0-1,1,m+1,t) if j0 else np.zeros_like(y)
        h=(j0+m+1)*(j0+m+2)*eval_jacobi(j0-2,2,m+2,t) if j0>1 else np.zeros_like(y)
        u=y**m*z
        a[:,len(x):,D+1+j0]=np.array([u,(ym(m-1,m)*z+2*y**(m+1)*p)/R,
                                    ym(m-1,1 if m else 0)*z/R,
                    (ym(m-2,m*(m-1))*z+(4*m+2)*y**m*p+4*y**(m+2)*h)/R**2,
                    (ym(m-2,m-1 if m else 0)*z+2*y**m*p)/R**2,
                    (ym(m-2,m*(1-m))*z+2*y**m*p)/R**2])
    a[5,:len(x)]*=-m*m
    return a
def position_space(D,M,K):
    u,up,*_=geom.state(1.)
    rx=-u*geom.R;rxx=(u*u-up)*geom.R
    L=[]
    x0,w=np.polynomial.legendre.leggauss(D+1)
    y0,v=np.polynomial.legendre.leggauss(K*2+M+2)
    for m in range(M+1):
        E=radial(np.array([0.,X]),np.array([1.]),m,D,K)
        H=np.vstack([E[[0,3] if m%2==0 else [1],0],E[0,1]-E[0,2],
                 E[1,1]-rx*E[1,2],E[3,1]-rxx*E[1,2]-rx*rx*E[3,2]])
        H/=np.linalg.norm(H,axis=1)[:,None]
        Z=null_space(H)
        V=radial((x0+1)*X/2,(y0+1)/2,m,D,K)
        U=V*np.array([.03,1,m,.009,.009*m,.009])[:,None,None]*np.sqrt(np.r_[w,.45*v])[None,:,None]
        T=U.reshape(-1,Z.shape[0])@Z
        _,q=np.linalg.qr(T,mode='reduced')
        P=Z@solve_triangular(q,np.eye(len(q)))
        assert np.max(abs(H@P))<3e-10
        L.append(P)
    return L
def grids(nx,ny,nq,full=False):
    x=.5*X*(1-np.cos(np.linspace(0,np.pi,nx)))
    y=.5*(1+np.cos(np.linspace(0,np.pi,ny)))
    q=np.linspace(0,2*np.pi if full else np.pi/2,nq,endpoint=not full)
    return x,y,q
def original(x,y,q,t):
    P0,P1=geometry(x,q)
    Q0,Q1=geom.endpoints(y,q)
    AA=np.concatenate(([np.stack(P0,axis=2),np.stack(Q0,axis=2)]),axis=0)
    BB=np.concatenate(([np.stack(P1,axis=2),np.stack(Q1,axis=2)]),axis=0)
    def gram(A):
        u=A[:,:,1];v=A[:,:,2]
        return np.stack([dot(u,u),dot(u,v),dot(v,v)],axis=2)
    g=gram(AA)
    assert np.max(abs(g-gram(BB)))<5e-10
    return AA+t*(BB-AA),g.reshape(-1,3)
def raw_fields(x,y,q,t):
    F,_=original(x,y,q,t)
    G,_=original(x,y,q+np.pi,t)
    F=.5*(F+G*np.array([-1.,-1.,1.]))
    return F,togram(F).reshape(-1,3)
def modes(L,h):
    return range(int(h!=2),len(L),2)
def sep(L):
    n=[sum(L[m].shape[-1] for m in modes(L,h)) for h in range(3)]
    return [slice(sum(n[:h]),sum(n[:h+1])) for h in range(3)]
def axes(x,y,q,m,d0,D,K,project):
    B=radial(x,y,m,D,K)@project
    f=np.sin(m*q) if d0 else np.cos(m*q)
    g=m*np.cos(m*q) if d0 else -m*np.sin(m*q)
    return B,np.stack([f,f,g,f,g,f])
def matrices(x,y,q,L,h,D,K):
    parts=[]
    for m in modes(L,h):
        U,Q=axes(x,y,q,m,h%2,D,K,L[m])
        parts.append((U[:,:,None,:]*Q[:,None,:,None]).reshape(6,-1,U.shape[-1]))
    return np.concatenate(parts,axis=-1)
def fulljet(x,y,q,L,z,t,D,K):
    A,g=raw_fields(x,y,q,t)
    for h,B in enumerate(sep(L)):
        offset=0
        for m in modes(L,h):
            U,Q=axes(x,y,q,m,h%2,D,K,L[m])
            l=L[m].shape[-1]
            P=U@z[B][offset:offset+l]
            A[:,:,:,h]+=(P[:,:,None]*Q[:,None,:]).transpose(1,2,0)
            offset+=l
    return A,g
def togram(A):
    u=A[...,1,:];v=A[...,2,:]
    return np.stack((dot(u,u),dot(u,v),dot(v,v)),axis=-1)
def metric_max(Z,A):
    X=togram(Z);s=np.stack([A[...,0],np.sqrt(A[...,0]*A[...,2]),A[...,2]],axis=-1)
    return np.max(abs((X-A)/s),axis=(0,1)).tolist()
def safety(y,g0,side,first):
    z=y.reshape(6,3);r=metrics(y[3:],g0)
    N=j.cross(z[2],z[1])*side
    N=N/j.linalg.norm(N);W=j.array([1.,1.,.12])
    own=j.dot(W*(z[0]-.333*N),N)
    # positive inward weighted support margin and frozen initial diameter
    k=jax.nn.softplus(6600*(r[3:]-2.978))*.19/6600
    q=.60*first*jax.nn.softplus(19000*(j.linalg.norm(z[0])-1.6524))/19000
    w=.10*jax.nn.softplus(500*(.02-own))/500
    det=j.linalg.norm(j.cross(z[2],z[1]))/j.sqrt(g0[0]*g0[2]-g0[1]**2)
    a=.4*jax.nn.softplus(120*(.51-j.array([1+r[0],1+r[2],det])))/120
    return j.concatenate((r[:3],k,j.array([q,w]),a))
measure=jax.jit(jax.vmap(safety))
jetsafety=jax.jit(jax.vmap(jax.jacfwd(safety)))
def denominator(ts,p):
    from scipy.special import comb
    t=np.atleast_1d(ts)[:,None]
    n=len(p)
    b=np.r_[1.,np.exp(3*np.tanh(p))]
    j=np.arange(n+1)
    C=comb(n,j)*t**j*(1-t)**(n-j)*b[None,:]
    d=C.sum(axis=1)
    return d,C[:,1:]/d[:,None]*(3*(1-np.tanh(p)**2))[None,:],b
def interpolation(ts,z):
    from scipy.interpolate import BarycentricInterpolator
    p=z[-npar:];d,h,b=denominator(ts,p)
    R=BarycentricInterpolator(ts,z[:-npar].reshape(len(ts),-1)*d[:,None],axis=0)
    return lambda t: R(t)/denominator(t,p)[0][0]
def spectral(u,v,g,eps):
    # Each input Gram has already been centered and scaled by the seed form.
    f=g[1]/j.sqrt(g[0]*g[2])
    E=1+v[0];F=f+v[1];G=1+v[2]
    c=F/E;h=G-F*c
    d,w,z=u-v
    b=j.stack([d/E,j.sqrt(2.)*(w-c*d)/j.sqrt(E*h),(z-2*c*w+c*c*d)/h])
    return b*j.sqrt(1+(b@b)/eps**2)
rmetric=jax.jit(jax.vmap(spectral,in_axes=(0,0,0,None)))
rderiv=jax.jit(jax.vmap(jax.jacfwd(spectral,argnums=(0,1)),in_axes=(0,0,0,None)))
def physical(A,ref):
    E,F,G=np.moveaxis(ref,-1,0)
    D=E*G-F*F
    u,w,v=np.moveaxis(A-ref,-1,0)
    t=.5*(u*G-2*w*F+v*E)/D
    return abs(t)+np.sqrt(np.maximum(0,t*t-(u*v-w*w)/D))
class Shared:
    def __init__(self,nx,ny,nq,L,ts,D,K):
        self.ts=ts;self.nq=nq
        x,y,q=grids(nx,ny,nq)
        b,g=raw_fields(x,y,q,0.)
        c,_=raw_fields(x,y,q,1.)
        self.aa=b.reshape(-1,6,3);self.ab=c.reshape(-1,6,3)-self.aa
        self.side=np.repeat(np.r_[np.ones(nx),-np.ones(ny)],nq)
        self.goal=g;self.col=sep(L);self.n=self.col[-1].stop
        self.I=[matrices(x,y,q,L,h,D,K) for h in range(3)]
        self.factor=1/np.sqrt(len(g))
    def adj(self,y):
        count=self.weights.shape[0];nc=len(self.goal);idx=0
        grad=np.zeros((count,self.n))
        u=np.zeros((count,nc,self.dim))
        for a,(h,A,B,D) in enumerate(self.table):
            if a==count-1:
                grad[0]+=y[idx]*self.dc[0];grad[-1]-=y[idx]*self.dc[-1]
                idx+=1
            if a:
                w=y[idx:idx+3*nc].reshape(nc,3)*self.factor
                idx+=3*nc
                u[a,:,:3]=np.einsum('ij,ijk->ik',w,A)
                u[0,:,:3]+=np.einsum('ij,ijk->ik',w,B)
            end=idx+nc*(self.dim-3)
            u[a,:,3:]=y[idx:end].reshape(nc,-1)*self.factor;idx=end
        assert idx==len(y)
        jets=np.stack([np.einsum('ij,ijkl->ikl',u[a],h) for a,(h,*_) in enumerate(self.table)])
        for k,s in enumerate(self.col):
            grad[:,s]+=jets[:,:,:,k].transpose(0,2,1).reshape(count,-1)@self.I[k].reshape(-1,s.stop-s.start)
        p=sum(D.T@g for g,(_,_,_,D) in zip(grad,self.table))
        return np.r_[(self.weights.T@grad).ravel(),p]
    def step(self,z,normal):
        R=[];N=self.n;prev=None;cf=self.factor
        if normal:
            J=np.zeros((len(z),len(z)));grad=np.zeros_like(z)
        from scipy.interpolate import BarycentricInterpolator
        count=len(self.ts); tfit=.5*(1-np.cos(np.linspace(0,np.pi,2*count-1)))
        weights=BarycentricInterpolator(self.ts,np.eye(count),axis=0)(tfit)
        p=z[-npar:];mat=z[:-npar].reshape(count,N)
        ds,hs,_=denominator(self.ts,p);dy,hy,_=denominator(tfit,p)
        weights*=ds[None,:]/dy[:,None]
        if normal:self.table=[];self.weights=weights;self.dc=[]
        basep=count*N
        assert len(p)<count and np.max(abs(weights.sum(axis=1)-1))<5.e-12
        for a,(t,ww) in enumerate(zip(tfit,weights)):
            local=ww@mat
            if normal:
                deriv=mat.T@(ww[:,None]*(hs-hy[a]))
            A=self.aa+t*self.ab
            for h,B in enumerate(self.col):
                A[:,:,h]+=(self.I[h]@local[B]).T
            y=A.reshape(-1,18)
            flag=np.full(len(y),float(a==0))
            F=np.asarray(measure(y,self.goal,self.side,flag))
            match=A[0,0]
            m=np.linalg.norm(match)
            if a==0:m0=m
            relation=m0-m-.665
            if a==len(tfit)-1:R.append(np.array([.52*relation]))
            if a==0:
                base=F[:,:3]
                if normal:Q0=np.empty((len(F),3,N))
            else:
                val=np.asarray(rmetric(F[:,:3],base,self.goal,epsGram))
                R.append((val*cf).ravel())
                if normal:
                    AU,AV=map(np.asarray,rderiv(F[:,:3],base,self.goal,epsGram))
            R.append((F[:,3:]*cf).ravel())
            if not normal:continue
            h=np.asarray(jetsafety(y,self.goal,self.side,flag)).reshape(len(F),F.shape[1],6,3)
            dc=np.concatenate([.52*(match[k]/m)*self.I[k][0,0] for k in range(3)])
            if a==0:d0=dc;AU=AV=None
            self.table.append((h,AU,AV,deriv));self.dc.append(dc);self.dim=F.shape[1]
            gr=np.zeros(N);Acur=np.zeros((N,N))
            if a==len(tfit)-1:
                # Only first and last interpolation values enter the true end difference.
                gc=np.r_[d0,-dc]
                ids=np.r_[0:N,basep-N:basep]
                grad[ids]+=(.52*relation)*gc
                J[np.ix_(ids,ids)]+=np.outer(gc,gc)
            cross=np.zeros((N,N))
            for st in range(0,len(F),440):
                ids=slice(st,min(st+440,len(F)));ns=len(F[ids])
                A0=np.empty((ns,F.shape[1],N))
                for k,B in enumerate(self.col):
                    A0[:,:,B]=h[ids,:,:,k]@self.I[k][:,ids].transpose(1,0,2)
                A0*=cf
                if a==0:Q0[ids]=A0[:,:3]
                keep=np.flatnonzero(np.max(abs(h[ids,3:]),axis=(2,3)).ravel()>1e-14)
                G=A0[:,3:].reshape(-1,N)[keep]
                if len(keep):
                    Acur+=G.T@G
                    gr+=G.T@(F[ids,3:].ravel()[keep]*cf)
                if a:
                    GA=(AU[ids]@A0[:,:3]).reshape(-1,N)
                    GB=(AV[ids]@Q0[ids]).reshape(-1,N)
                    rhs=(val[ids]*cf).ravel()
                    gr+=GA.T@rhs;grad[:N]+=GB.T@rhs
                    Acur+=GA.T@GA;J[:N,:N]+=GB.T@GB
                    cross+=GA.T@GB
            grad[basep:]+=deriv.T@gr
            prod=deriv.T@Acur
            J[basep:,basep:]+=prod@deriv
            J[basep:,:N]+=deriv.T@cross
            for i,c0 in enumerate(ww):
                if abs(c0)<1e-15:continue
                b=slice(i*N,(i+1)*N);grad[b]+=c0*gr
                J[basep:,b]+=c0*prod
                for j0 in range(i+1):
                    k=c0*ww[j0]
                    if abs(k)>1e-16:J[b,j0*N:(j0+1)*N]+=k*Acur
                if a:
                    J[b,:N]+=c0*cross
                    if not i:J[:N,:N]+=c0*cross.T
        if normal:
            J[:basep,basep:]=J[basep:,:basep].T
            for i in range(1,count):
                J[:i*N,i*N:(i+1)*N]=J[i*N:(i+1)*N,:i*N].T
        r=np.concatenate(R)
        return (r,J,grad) if normal else r
def seed(L,D,K,ts):
    from scipy.interpolate import BarycentricInterpolator
    a,s,paid=[[16535141936,"4ac4db66cbcf077a236850768ad2ad0d6d8c67f3087a0ad846069d7062b7e2d3",126]][prior]
    archive=get_file(a,s)
    with np.load(io.BytesIO(archive.read('coupled-state.npz')),allow_pickle=False) as data:
        assert data['paid']==paid and len(data['ts'])==13 and int(data['npar'])==9
        ins=data['ts'];vec=data['controls'];w=vec[:-9].reshape(len(ins),-1);d0,m0,k0,*_=data['config']
        b=denominator([0.,1.],vec[-9:])[2]
    for j0 in range(len(b),npar+1):
        t=np.arange(1,j0)/j0
        b=np.r_[b[0],t*b[:-1]+(1-t)*b[1:],b[-1]]
    assert np.max(abs(np.log(b)))<3.
    p=np.arctanh(np.log(b[1:])/3)
    def lift(W):
        vals=BarycentricInterpolator(ins,W*denominator(ins,p)[0][:,None],axis=0)(ts)/denominator(ts,p)[0][:,None]
        return np.r_[vals.ravel(),p]
    old=position_space(d0,m0,k0)
    out=np.zeros((len(ins),sep(L)[-1].stop))
    for f,(a,b) in enumerate(zip(sep(old),sep(L))):
        ia=a.start;ib=b.start
        for m in modes(old,f):
            R=old[m];S=L[m]
            if m in modes(L,f):
                c=R@w[:,ia:ia+R.shape[1]].T
                h=np.zeros((D+1+K,len(ins)))
                h[:d0+1]=c[:d0+1];h[D+1:D+1+k0]=c[d0+1:]
                z=np.linalg.lstsq(S,h,rcond=1.e-12)[0]
                assert np.max(abs(S@z-h))<5.e-10
                out[:,ib:ib+S.shape[1]]=z.T
                ib+=S.shape[1]
            ia+=R.shape[1]
    return lift(out)
def integral_diag(J,N,area,x,y,ref):
    # Full sphere, using central inversion. The disk uses its regular polar frame.
    count=len(x)
    P,H,V,R,S,T=np.moveaxis(J,2,0)
    e=dot(H,H);f=dot(H,V);g=dot(V,V)
    k=-.5*(dot(N,R)*g-2*dot(N,S)*f+dot(N,T)*e)/(area*area)
    base=togram(J)
    dr=np.hypot((base[...,0]-ref[...,0])/ref[...,0],(base[...,2]-ref[...,2])/ref[...,2])
    def quad(n,L):
        v=np.polynomial.chebyshev.chebvander(-np.cos(np.linspace(0,np.pi,n)),n-1)
        j=np.arange(n,dtype=float)
        m=L/(1-np.where(j%2,0.,j)**2);m[1::2]=0.
        return np.linalg.solve(v.T,m)
    weights=4*np.pi*np.r_[quad(count,X),quad(len(y),geom.R)*geom.R*y]
    vals=area[:,:,None]*np.stack([np.ones_like(k),k,dot(P,N)/3,dr],axis=2)
    return (weights@vals.mean(axis=1)).tolist()
def validation(z,L,D,K,ts,nx,ny,nq,steps):
    from scipy.interpolate import BarycentricInterpolator
    x,y,q=grids(nx,ny,nq,True)
    B=interpolation(ts,z)
    out=[];wg=np.array([1.,1.,.12])
    for t in np.linspace(0,1,steps):
        J,g=fulljet(x,y,q,L,B(t),t,D,K)
        if t==0:ref=togram(J)
        P,H,V,R,S,T=np.moveaxis(J,2,0)
        N=np.cross(V,H);N[nx:]*=-1
        area=length(N);N/=area[...,None]
        k=np.asarray(calc(J[:,:,1:].reshape(-1,15),g))[:,3:]
        u,up,*_=geom.state(1.);rx=-u*geom.R;rxx=(u*u-up)*geom.R
        A=J[nx].copy()
        A[:,1]=rx*H[nx];A[:,2]=geom.R*V[nx]
        A[:,3]=rx*rx*R[nx]+rxx*H[nx];A[:,4]=rx*(geom.R*S[nx]+V[nx])
        A[:,5]=geom.R**2*T[nx]-geom.R*H[nx]
        seam=float(np.max(abs(A-J[nx-1])))
        waist=float(np.max(abs(J[0]+np.roll(J[0],nq//2,axis=0)*np.array([1,-1,1,1,-1,1])[None,:,None])))
        p=dict(t=float(t),AV=integral_diag(J,N,area,x,y,ref),gram=metric_max(J,ref),spec=float(physical(togram(J),ref).max()),area=float(area.min()),reachSupport=float(np.min(dot(wg*P,N)-.333*dot(wg*N,N))),
            k=float(k.max()),diameter=float(2*length(P).max()),seam=seam,waist=waist,halfChord=float(np.linalg.norm(P[0,0]-P[0,nq//2])/2))
        out.append(p);print('SHARED_FILM',json.dumps(p),flush=True)
    return out
def check_time(z,L,D,K,ts,nx,ny,nq):
    from scipy.interpolate import BarycentricInterpolator
    from scipy.fft import dct
    x,y,q=grids(nx,ny,nq,True)
    B=interpolation(ts,z)
    d=2*(len(ts)-1)
    rows=[]
    he=.5*(1-np.cos(np.linspace(0,np.pi,d+1)))
    den,_,positive=denominator(he,z[-npar:])
    div=dct(den**2,type=1)/d
    div[[0,-1]]*=.5
    for ind,t in enumerate(he):
        J,g=fulljet(x,y,q,L,B(t),t,D,K)
        gram=togram(J)
        if t==0:
            ref=gram;scale=gram.copy()
            scale[...,1]=np.sqrt(ref[...,0]*ref[...,2])
        rows.append(((gram-ref)/scale)*den[ind]**2)
    coef=dct(np.array(rows),type=1,axis=0)/d
    coef[[0,-1]]*=.5
    M=16*d
    a=np.arange(d+1)
    bound=np.sum(abs(coef)*a[:,None,None,None]**2,axis=0)*(.5*(.5*np.pi/M)**2)
    tt=np.linspace(0,np.pi,M+1)
    peak=np.zeros_like(bound)
    peakinfo=(-1,None);best=(-1,None);capmax=0.
    for theta in tt:
        v=np.tensordot(np.cos(theta*a),coef,axes=1)/denominator(.5*(1.-np.cos(theta)),z[-npar:])[0][0]**2
        p=np.abs(v)
        m=physical(ref+v*scale,ref)
        capmax=max(capmax,float(m[nx:].max()))
        if m.max()>best[0]:
            i,j=np.unravel_index(np.argmax(m),m.shape)
            best=(float(m.max()),[float((1.-np.cos(theta))*.5),'shoulder' if i<nx else 'cap',float(x[i] if i<nx else y[i-nx]),float(q[j])])
        peak=np.maximum(peak,p)
        if p.max()>peakinfo[0]:
            i,j,h=np.unravel_index(np.argmax(p),p.shape)
            peakinfo=(float(p.max()),[float((1.-np.cos(theta))*.5),'shoulder' if i<nx else 'cap',float(x[i] if i<nx else y[i-nx]),float(q[j]),int(h)])
    bound=(bound+peak*(.5*(.5*np.pi/M)**2*np.sum(a*a*abs(div))))/np.min(positive)**2
    info=dict(spectral=best,capmax=capmax,denominator=positive.tolist(),peak=peakinfo,rows=peak.max(axis=(0,1)).tolist(),time_upper=(peak+bound).max(axis=(0,1)).tolist(),near_seam=(peak+bound)[nx-1:nx+1].max(axis=(0,1)).tolist(),pole=(peak+bound)[nx:].max(axis=(0,1)).tolist())
    print('TIME_BOUND',json.dumps(info),flush=True)
    return info
def main():
    global epsGram,timepen,npar,prior
    part=int(os.environ['SECTION'])
    D,M,K,nx,ny,nq,nt,limit,epsGram,timepen,prior,npar=[
        (28,23,14,64,40,46,14,70,.0000016,0.,0,11),
        (31,25,15,67,41,45,13,59,.0000012,0.,0,10),
        (26,23,12,60,41,43,17,64,.0000009,0.,0,14)][part]
    ts=.5*(1-np.cos(np.linspace(0,np.pi,nt)))
    L=position_space(D,M,K)
    z=seed(L,D,K,ts)
    init=dict(npar=npar,prior=prior,D=D,M=M,K=K,nx=nx,ny=ny,nq=nq,nt=nt,limit=limit,scale=epsGram,timepen=timepen)
    print('SHARED_WORD',init,len(z),flush=True)
    initial=validation(z,L,D,K,ts,63,29,116,2*nt-1)
    model=Shared(nx,ny,nq,L,ts,D,K)
    def go(z,normal=False):return model.step(z,normal)
    y,H,g=go(z,True)
    vec=np.random.default_rng(5191+part).normal(size=z.shape);vec/=np.linalg.norm(vec)
    checks=[]
    for eps in (1e-8,1.e-9,1.e-10):
        diff=(go(z+eps*vec)-go(z-eps*vec))/(2*eps)
        checks.append([eps,float(abs(y@diff-g@vec)/(1+abs(g@vec))),float(abs(diff@diff-vec@H@vec)/(1+diff@diff))])
    print('DIFFERENTIAL',checks,flush=True)
    if min(max(c[1:]) for c in checks)>3e-5:raise ArithmeticError('differential')
    adjerror=np.linalg.norm(model.adj(y)-g)/(1e-14+np.linalg.norm(g))
    dualerror=abs(model.adj(diff)@vec-diff@diff)/(1+diff@diff)
    print('ADJOINT',adjerror,dualerror,flush=True)
    assert adjerror<1e-6 and dualerror<1e-4
    history=[];damping=[4.e-9,7.e-9,2.e-8][part];st=time.monotonic()
    def save():
        np.savez_compressed('coupled-state.npz',controls=z,config=[D,M,K,nx,ny,nq],npar=npar,ts=ts,paid=len(history),damping=damping)
        Path('coupled-progress.json').write_text(json.dumps(dict(init=init,history=history))+'\n')
    save()
    for it in range(limit):
        if it:
            del HH,H,C
            y,H,g=go(z,True)
        diag=np.maximum(H.diagonal(),1.e-9)
        rr=float(y@y);paid=0
        for trial in range(15):
            HH=H.copy(order='F');HH.flat[::HH.shape[0]+1]+=damping*diag
            try:C=cho_factor(HH,lower=True,overwrite_a=True,check_finite=False)
            except np.linalg.LinAlgError:
                damping*=10
                continue
            def solve(v):return cho_solve(C,v,check_finite=False)
            repeat=0
            while repeat<9:
                p=solve(-g)
                pred=-g@p+damping*((p*p)@diag)
                value=np.inf
                for step in ([1.,.33,.09] if repeat==0 else [1.,.45]):
                    x=step*p
                    a=go(z+x)
                    cost=a@a
                    estimate=step*(-(2-step)*(g@p)+step*damping*((p*p)@diag))
                    if cost<value:value=cost;best=x;Y=a;modeldec=estimate;which=step
                    if cost<rr+50*estimate and cost>rr-.94*estimate:
                        # Correct bending in the residual at this step. Keep its damping center.
                        for cut in range(3):
                            d=solve(-model.adj(a)-damping*diag*x+(1-step)*g)
                            b=go(z+x+d);cost2=b@b
                            if cost2>=cost:break
                            x=x+d;cost,a=cost2,b
                            if cost<value:value=cost;best=x;Y=a;modeldec=estimate;which=step
                            if cost<rr-.93*estimate:break
                    if value<rr-.18*estimate:break
                if not value<rr:break
                ratio=(rr-value)/max(modeldec,1.e-40)
                z+=best;rr=value;paid+=1;repeat+=1
                if repeat==1:first=ratio*which
                history.append(dict(it=it+1,cost=float(rr),pred=float(modeldec),mu=damping))
                if ratio<.2 or which<.5 or repeat==9:break
                g=model.adj(Y)
            if paid:
                damping=max(1.e-15,damping*(.24 if paid>=6 and first>.66 else .55 if paid>=3 and first>.55 else 3.5 if first<.18 else 1.))
                break
            damping*=14
        print('CYCLE',it+1,paid,len(history),rr,damping,trial+1,round(time.monotonic()-st,3),flush=True)
        if not paid:break
        save()
    del model,H,HH,C
    final=validation(z,L,D,K,ts,161,79,360,8*nt-7)
    bound=check_time(z,L,D,K,ts,161,79,360)
    report=dict(initial=initial,final=final,timebound=bound,differential=checks,init=init,history=history)
    Path('coupled-report.json').write_text(json.dumps(report)+'\n')
    print('FINISHED_COUPLED',len(history),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()
''',end="")
