"""First-order angular frames coupled to one free elliptic height, on a single shear.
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
    aid,sha,paid=[[16512336567,"1773ed057202208dcddfb5320ab5a3e2776ddd4890606f7105f63cd3f79c57d7",25],[16512476324,"754b2bbbe44b02ef6d53582ee92f60a680c13105eb146df60065ded758816162",25],[16511977056,"715929a2c26cbecbc1999342561743eea9dc8047e2b3790732dccacd69a5721a",25],[16512876741,"4f74d8066fe9f3669382693019a53ea39de6d92dc655a07b9bc3358c0937903e",30]][part]
    z=get_file(aid,sha)
    old=np.load(io.BytesIO(z.read('coupled-state.npz')),allow_pickle=False)
    assert old["paid"]==paid and old['d']==d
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
    r=j.sqrt(j.maximum(1.e-19,H**2-(h*c-b*b)/J))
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
def check(z,L,phase,nx,nq):
    x=X*.5*(1-np.cos(np.linspace(0,np.pi,nx)))
    q=2*np.pi*np.arange(nq)/nq
    U=generate(x,q,L,z,phase)
    r=np.asarray(calc(U[:,:,1:].reshape(-1,15),target(x,q)))
    P,H,V,R,S,T=np.moveaxis(U,2,0)
    N=np.cross(V,H)
    J=length(N)
    N/=J[...,None]
    shift=P[-1].mean(axis=0)-cap(q,phase,'rim')[0].mean(axis=0)
    jets=cap(q,phase,'rim').transpose(1,0,2);jets[:,0]+=shift
    match=np.max(np.abs(U[-1]-jets),axis=(0,2)).tolist()
    sigma=np.array([1,-1,1,1,-1,1])
    inversion=np.max(np.abs(U[0]+np.roll(U[0],nq//2,axis=0)*sigma[None,:,None]),axis=(0,2)).tolist()
    w=np.array([1.,1.,.12])
    result=dict(peaks=rowmaxima(r,x,q),halfChord=float(np.linalg.norm(P[0,0]-P[0,nq//2])/2),
            minArea=float(np.min(J)),waist=inversion,rim=match,translation=shift.tolist(),
            support=float(np.min(dot(w*P,N)-.33134*dot(w*N,N))),
            rim_diag=cap.diagnostics(phase))
    print("FULL_FIXED",json.dumps(result),flush=True)
    return result
def main():
    global scale
    part=int(os.environ["SECTION"])
    phase=[.5,.125,1/24,.5][part]
    D,M,nx,nq,limit=[(22,18,47,61,36),(22,18,47,61,36),(22,18,47,61,36),(29,25,61,82,45)][part]
    scale=.001
    old,cfg=recover(part)
    L=charts(D,M)
    ends=[float(np.linalg.norm(item[0][0,0])) for item in geometry(np.array([0.]),np.array([0.]))]
    mark=(1-phase)*ends[0]+phase*ends[1]
    z=warm_start(old,cfg,L,phase)
    initial=check(z,L,phase,93,228)
    model=Band(nx,nq,L,phase,mark)
    y,H,g=model.solve(z,True)
    vec=np.random.default_rng(5191+part).normal(size=z.shape);vec/=np.linalg.norm(vec)
    checks=[]
    for eps in (1e-6,1e-7,1e-8):
        diff=(model.solve(z+eps*vec)-model.solve(z-eps*vec))/(2*eps)
        checks.append([eps,float(abs(y@diff-g@vec)/(1+abs(g@vec))),float(abs(diff@diff-vec@H@vec)/(1+diff@diff))])
    print('DIFFERENTIAL',checks,flush=True)
    if max(checks[-1][1:])>5e-6:raise ArithmeticError('differential')
    init=dict(phase=phase,mark=mark,D=D,M=M,nx=nx,nq=nq,limit=limit,scale=scale)
    history=[];damping=1e-6;st=time.monotonic()
    def save():
        np.savez_compressed('coupled-state.npz',controls=z,config=[D,M,nx,nq],phase=phase,paid=len(history),damping=damping)
        Path('coupled-progress.json').write_text(json.dumps(dict(init=init,history=history))+'\n')
    save()
    for it in range(limit):
        if it:y,H,g=model.solve(z,True)
        diag=np.maximum(H.diagonal(),1e-9)
        rr=float(y@y);accepted=False
        for trial in range(21):
            HH=H.copy();HH.flat[::HH.shape[0]+1]+=damping*diag
            p=cho_solve(cho_factor(HH,lower=True,overwrite_a=True),-g)
            Y=model.solve(z+p)
            new=float(Y@Y);pred=float(-2*g@p-p@H@p)
            ratio=(rr-new)/max(1e-30,pred)
            if new<rr and pred>0:
                z+=p
                damping=max(1e-11,damping*(.32 if ratio>.81 else 2 if ratio<.14 else 1.))
                accepted=True;break
            damping*=5
        print('ACCEPT',it+1,accepted,rr,new,ratio,damping,trial+1,round(time.monotonic()-st,3),flush=True)
        if not accepted:break
        history.append(dict(it=it+1,cost=new,pred=pred,mu=damping));save()
    del model
    final=check(z,L,phase,165,412)
    report=dict(initial=initial,final=final,differential=checks,init=init,history=history)
    Path('coupled-report.json').write_text(json.dumps(report)+'\n')
    print('FINISHED_COUPLED',len(history),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()
