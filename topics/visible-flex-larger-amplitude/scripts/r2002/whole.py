"""Design the whole Cartesian sphere with a rotationally invariant metric free at every ring."""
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
b=d=0.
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
from scipy.linalg import null_space,solve_triangular
import urllib.request,zipfile,io
import fixed_dirichlet_cap as geom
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
def basis_x(x,D):
    return np.stack([[Chebyshev.basis(k).deriv(j)(2*x/X-1)*(2/X)**j for k in range(D+1)] for j in range(3)],axis=0).transpose(0,2,1)
def radial(x,y,m,D,K):
    R=1.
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
    rx,rxx=seam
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
def axes(x,y,q,m,d0,D,K,project):
    B=radial(x,y,m,D,K)@project
    f=np.sin(m*q) if d0 else np.cos(m*q)
    g=m*np.cos(m*q) if d0 else -m*np.sin(m*q)
    return B,np.stack([f,f,g,f,g,f])
def start_basis(part):
    global X,seam
    if part in [0,1]:
        fp=get_file(16010605737,'de52408f43da6981307569ee23709e90d43a6617caef8931b84d31c2ddc87850')
        files=[k for k in fp.namelist() if k.endswith('world.npz')]
        print('ARCHIVE',files,flush=True)
        content=next(bb for bb in map(fp.read,files) if hashlib.sha256(bb).hexdigest()=='115788fdcf0aaf48925814286f96e0c2f1e4e20eda595ffee266c99f52f537f3')
        with np.load(io.BytesIO(content),allow_pickle=False) as h:
            ell,k=float(h['disk_ell']),float(h['disk_a'])
            r=ell/(1+k)
            X=float(h['meridional'][-1]);seam=(-1./r,2*k/(1+k)/r**2)
            return [h[k].copy() for k in ['meridional','waist_center_jet','disk_radial','disk_jet']]
    u,up,*_=geom.state(1.);seam=(-u,u*u-up)
    return None
def seed(data,D,M,K,L):
    # Project one actual map. No fixed background is added to the unknown position.
    if data is None:
        x=np.linspace(0,X,211);y=np.linspace(0,1,91);q=2*np.pi*np.arange(128)/128
        Y=np.concatenate([np.stack(geometry(x,q)[0][:2],axis=2),np.stack(geom.raw(y,q,.332)[:2],axis=2)])
        Y[len(x):,:,1]*=geom.R
        F=np.fft.rfft(Y,axis=1).transpose(0,2,1,3)/len(q)
        scale=1.
    else:
        x,A,y,H=data
        F=np.concatenate([A[:,:2],H[:,:2]])[..., [2,1,0]];scale=1.223
    G=np.stack([F[...,0].real,-F[...,1].imag,F[...,2].real],axis=-1).copy()
    G[:,:,1:-1]*=2
    G*=scale
    card=np.array([G[0,0,1::2,0].sum(),G[0,0,1::2,1]@np.sin(np.arange(1,G.shape[2],2)*np.pi/2),G[np.argmin(y)+len(x),0,0,2]])
    G*=np.sign(card)
    if abs(card[0])<abs(card[1]):
        G[:,:,1::2,:2]=G[:,:,1::2,1::-1]*np.sin(np.arange(1,G.shape[2],2)*np.pi/2)[None,None,:,None]
        G[:,:,::2,2]*=np.cos(np.arange(0,G.shape[2],2)*np.pi/2)
    print('ACTUAL_AXIS',card,X,seam,flush=True)
    w=np.sqrt(np.r_[np.gradient(x),np.gradient(y)])[:,None]*np.array([1.,.2])[None,:]
    conf=[]
    for h in range(3):
        for m in range(int(h!=2),M+1,2):
            U=radial(x,y,m,D,K)[:2].transpose(1,0,2)@L[m]
            T=(U*w[:,:,None]).reshape(-1,L[m].shape[1])
            conf.append(np.linalg.lstsq(T,(G[:,:,m,h]*w).ravel(),rcond=2e-12)[0])
    return np.concatenate(conf)
def coordinates(nx,ny,nq,full=False):
    x=.5*X*(1-np.cos(np.linspace(0,np.pi,nx)))
    y=.5*(1+np.cos(np.linspace(0,np.pi,ny)))
    q=np.linspace(0,2*np.pi if full else .5*np.pi,nq,endpoint=not full)
    return x,y,q
def matrix(x,y,q,h,L,D,K):
    parts=[]
    for m in range(int(h!=2),len(L),2):
        U,Q=axes(x,y,q,m,h==1,D,K,L[m])
        parts.append(U[:,:,None,:]*Q[:,None,:,None])
    return np.concatenate(parts,axis=-1).transpose(1,2,0,3).copy()
def realize(x,y,q,z,L,D,K):
    A=np.zeros((len(x)+len(y),len(q),6,3))
    p=0
    for h in range(3):
        for m in range(int(h!=2),len(L),2):
            U,Q=axes(x,y,q,m,h==1,D,K,L[m])
            r=p+U.shape[-1]
            A[...,h]+=((U@z[p:r])[:,:,None]*Q[:,None,:]).transpose(1,2,0)
            p=r
    assert p==len(z)
    return A
def report(z,L,D,K,nx,ny,nq):
    x,y,q=coordinates(nx,ny,nq,True)
    A=realize(x,y,q,z,L,D,K)
    P,H,V,R,S,T=np.moveaxis(A,2,0)
    E=dot(H,H);G=dot(V,V);F=dot(H,V)
    e=E.mean(axis=1)[:,None];g=G.mean(axis=1)[:,None]
    de=E/e-1;dg=G/g-1;df=F/np.sqrt(e*g)
    spec=abs((de+dg)/2)+np.hypot((de-dg)/2,df)
    box=np.cross(V,H);box[nx:]*=-1
    area=length(box);N=box/area[...,None]
    t=dot(R,N);v=dot(S,N);w=dot(T,N)
    half=(G*t-2*F*v+E*w)/(2*area**2)
    k=abs(half)+np.sqrt(np.maximum(0,half**2-(t*w-v*v)/area**2))
    def peak(B):
        i,l=np.unravel_index(np.argmax(abs(B)),B.shape)
        return [float(B[i,l]),'shoulder' if i<nx else 'disk',float(x[i] if i<nx else y[i-nx]),float(q[l])]
    rx,rxx=seam
    join=A[nx].copy()
    join[:,1]=rx*H[nx];join[:,3]=rx**2*R[nx]+rxx*H[nx]
    join[:,4]=rx*(S[nx]+V[nx]);join[:,5]=T[nx]-H[nx]
    wit=float(P[0,0,0]-P[0,nq//4,1])
    D0=float(2*length(P).max())
    W=np.array([1.,1.,.0625])
    out=dict(peaks=list(map(peak,[de,df,dg,spec,k])),metric=[float(e.min()),float(e.max()),float(g.min()),float(g.max())],
        disk=float(spec[nx:].max()),area=float(area.min()),weighted=float((dot(P*W,N)-.332*dot(W*N,N)).min()),
        seam=float(abs(join-A[nx-1]).max()),waist=float(max(abs(H[0,:,:2]).max(),abs(P[0,:,2]).max(),abs(R[0,:,2]).max())),
        pole=float(np.ptp(P[-1],axis=0).max()),diameter=D0,witness=wit,ratio=wit/D0)
    print('FULL_SEED',json.dumps(out),flush=True)
    return out
def local(p,orient,initial):
    X,H,V,R,S,T=p
    E=H@H;F=H@V;G=V@V
    N=j.cross(V,H)*orient;J=N@N;N/=j.sqrt(J)
    a=N@R;b=N@S;c=N@T
    m=.5*(a*G+c*E-2*b*F)/J
    r=j.sqrt(j.maximum(1.e-22,m*m-(a*c-b*b)/J))
    W=j.array([1.,1.,.0625])
    support=(X-.332*N)@(W*N)
    sp=jax.nn.softplus
    return j.array([E,F,G,
        .18*sp(240*(m+r-2.965))/240,.18*sp(240*(r-m-2.965))/240,
        2*sp(490*(j.linalg.norm(X)-1.648))/490,
        .3*sp(325*(.008-support))/325,
        .5*sp(100*(.58-E/initial[0]))/100,
        .5*sp(100*(.58-G/initial[1]))/100,
        .5*sp(100*(E/initial[0]-1.65))/100,
        .5*sp(100*(G/initial[1]-1.65))/100])
op=jax.jit(jax.vmap(local))
jac=jax.jit(jax.vmap(jax.jacfwd(local)))
class Static:
    def __init__(self,D,K,L,nx,ny,nq,z):
        self.nx=nx;self.ny=ny;self.nq=nq
        x,y,q=coordinates(nx,ny,nq)
        self.I=[matrix(x,y,q,h,L,D,K) for h in range(3)]
        self.split=np.cumsum([U.shape[-1] for U in self.I])[:-1]
        self.w=np.ones(nq);self.w[[0,-1]]=.5;self.w/=(nq-1)
        self.side=np.repeat(np.r_[np.ones(nx),-np.ones(ny)],nq)
        A=self.eval(z)
        self.init=np.repeat((dot(A[:,:,1:3],A[:,:,1:3]).transpose(0,2,1)@self.w),nq,axis=0)
        w=np.split(z,self.split)
        self.wit=np.r_[self.I[0][0,0,0],-self.I[1][0,-1,0],np.zeros(len(w[2]))]
    def eval(self,z):
        return np.stack([I@m for I,m in zip(self.I,np.split(z,self.split))],axis=-1)
    def step(self,z,target,eps,normal=False):
        A=self.eval(z)
        args=(A.reshape(-1,6,3),self.side,self.init)
        V=np.array(op(*args)).reshape(self.nx+self.ny,self.nq,-1)
        W=self.w
        E,F,G=np.moveaxis(V[:,:,:3],2,0)
        e=(E@W)[:,None];g=(G@W)[:,None]
        u=E/e;v=G/g;f=F/np.sqrt(e*g)
        err=np.stack([u-1,f,v-1],axis=-1)
        a=np.sqrt(1+(err/eps)**2)
        V[:,:,:3]=err*a
        scale=1/np.sqrt(len(E)*self.nq)
        V*=scale
        pen=.15*(self.wit@z-target)
        res=np.r_[V.ravel(),pen]
        if not normal:return res
        H=np.array(jac(*args)).reshape(*V.shape,6,3)
        J=np.outer(self.wit,self.wit)*.15**2
        grad=(.15*pen)*self.wit
        for i in range(0,len(E),7):
            p=slice(i,i+7)
            R=np.concatenate([H[p,:,:,:,h]@self.I[h][p] for h in range(3)],axis=-1)
            dE,dF,dG=np.moveaxis(R[:,:,:3].copy(),2,0)
            de=(W[None,None,:]@dE)/e[p,:,None]
            dg=(W[None,None,:]@dG)/g[p,:,None]
            R[:,:,0]=dE/e[p,:,None]-u[p,:,None]*de
            R[:,:,1]=dF/np.sqrt(e[p,:,None]*g[p,:,None])-.5*f[p,:,None]*(de+dg)
            R[:,:,2]=dG/g[p,:,None]-v[p,:,None]*dg
            R[:,:,:3]*=(2*a[p]-1/a[p])[...,None]
            active=np.max(abs(H[p]),axis=(-2,-1))>1.e-16
            active[:,:,:3]=True
            Q=R[active]*scale
            J+=Q.T@Q;grad+=Q.T@V[p][active]
        return res,J,grad
def main():
    part=int(os.environ['SECTION'])
    D,M,K,nx,ny,nq,phases=[
        (24,23,8,59,22,51,[(.525,.012,36),(.606,.002,45),(.667,.0006,95)]),
        (32,29,10,73,27,62,[(.589,.009,54),(.667,.002,64),(.667,.0004,84)]),
        (24,23,8,59,22,51,[(.667,.15,52),(.667,.008,72),(.667,.0005,85)]),
        (32,29,10,73,27,62,[(.582,.075,43),(.667,.003,75),(.667,.00045,91)])][part]
    data=start_basis(part)
    L=position_space(D,M,K)
    z=seed(data,D,M,K,L)
    init=dict(D=D,M=M,K=K,nx=nx,ny=ny,nq=nq,part=part,phases=phases)
    model=Static(D,K,L,nx,ny,nq,z)
    saved=report(z,L,D,K,109,54,248)
    vec=np.random.default_rng(832+part).normal(size=z.shape);vec/=np.linalg.norm(vec)
    history=[];checks=[];audits=[];st=time.monotonic()
    def save():
        np.savez_compressed('coupled-state.npz',controls=z,config=[D,M,K,nx,ny,nq],X=X,seam=seam,part=part,paid=len(history),damping=damping)
        Path('coupled-progress.json').write_text(json.dumps(dict(init=init,history=history,checks=checks,audits=audits))+'\n')
    for stage,(target,eps,limit) in enumerate(phases):
        damping=[8.e-4,1.e-5,5.e-7][stage]
        if not stage:save()
        def go(z,normal=False):return model.step(z,target,eps,normal)
        for it in range(limit):
            r,H,g=go(z,True)
            if it==0:
                ck=[]
                for tau in [1e-6,1e-7,1e-8]:
                    diff=(go(z+tau*vec)-go(z-tau*vec))/(2*tau)
                    ck.append([tau,float(abs(r@diff-g@vec)/(1+abs(g@vec))),float(abs(diff@diff-vec@H@vec)/(1+diff@diff))])
                checks.append(ck);print('DIFFERENTIAL',ck,flush=True)
                if min(max(l[1:]) for l in ck)>1e-5:raise ArithmeticError('differential')
            rr=float(r@r);diag=np.maximum(H.diagonal(),1e-10);accepted=False
            for tr in range(23):
                A=H.copy();A.flat[::len(z)+1]+=damping*diag
                p=cho_solve(cho_factor(A,lower=True,overwrite_a=True),-g)
                y=go(z+p);v=float(y@y);pred=float(-2*g@p-p@H@p)
                ratio=(rr-v)/max(pred,1.e-30)
                if v<rr and pred>0:
                    z+=p;damping=max(1.e-12,damping*(.29 if ratio>.77 else 2.2 if ratio<.19 else 1.))
                    accepted=True;break
                damping*=4
            print('ACCEPT',stage,it+1,accepted,rr,v,ratio,damping,tr+1,model.wit@z,round(time.monotonic()-st,3),flush=True)
            if not accepted:break
            history.append(dict(stage=stage,iter=it+1,cost=v,pred=pred,mu=damping));save()
        audits.append(report(z,L,D,K,159,81,368));save()
    final=report(z,L,D,K,361,191,768)
    Path('coupled-report.json').write_text(json.dumps(dict(initial=saved,final=final,init=init,history=history,checks=checks,audits=audits))+'\n')
    print('FINISHED_COUPLED',len(history),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()
