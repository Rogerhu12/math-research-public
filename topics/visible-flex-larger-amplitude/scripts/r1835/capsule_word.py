"""Star-kernel capsule seeds and local shape-operator constraints on the low shoulder."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
import jax
jax.config.update('jax_enable_x64',True)
import jax.numpy as jn
import star_port_geometry as g

R=.997
TIMES=5
L=5.2
CONF={'geometry7':(7,4.,.002),'coupled7':(7,2.,.1),
      'geometry11':(11,4.,.003),'coupled11':(11,1.6,.25)}
NANG=9


def dot(a,b):
    return (a*b).sum(axis=-1)


def nrm(a):
    return jn.sqrt(jn.maximum(dot(a,a),1.e-24))


def port(t,theta,disk):
    fn=(lambda q:g.disk(t,0.,q,False)) if disk else (lambda q:g.belt(t,1.04,q))
    z=g.inverse(fn,theta)
    P,S,T,SS,ST,TT=z
    a=(P[:,:2]**2).sum(axis=1);r2=(P*P).sum(axis=1)
    ds=g.cross(P,S)/a;dt=g.cross(P,T)/a
    def ah(X,Y,XY,dx):
        return (g.cross(Y,X)+g.cross(P,XY)-2*dx*(P[:,:2]*Y[:,:2]).sum(axis=1))/a
    q1=-ds/dt
    q2=-(ah(S,S,SS,ds)+2*q1*ah(S,T,ST,ds)+q1*q1*ah(T,T,TT,dt))/dt
    V=S+q1[:,None]*T
    W=SS+2*q1[:,None]*ST+q1[:,None]**2*TT+q2[:,None]*T
    ell=dot(P,V)/r2;ell2=(dot(V,V)+dot(P,W))/r2-2*ell**2
    p,ps,pss=g.slopejet(z);fi=np.arctan(p);fi1=ps/(1+p*p)
    fi2=pss/(1+p*p)-2*p*ps**2/(1+p*p)**2
    a0=np.arcsin(R/np.sqrt(r2));a1=-np.tan(a0)*ell
    a2=np.tan(a0)*(ell**2/np.cos(a0)**2-ell2)
    b=a1/fi1
    return np.stack([fi,a0,b,(a2-b*fi2)/fi1**2],axis=-1)


def vectors(fi,th,xp):
    a=xp.cos(fi)
    return xp.stack([a*xp.cos(th),a*xp.sin(th),xp.sin(fi)],axis=-1)


def capsule(t,dirs):
    p,n=g.raw_cloud(t,96,False);h=g.height(t,False)
    c=np.vstack([p-n,[0.,0,h-1],[0.,0,1-h]]);c2=dot(c,c)
    out=[]
    for off in range(0,len(dirs),384):
        d=dirs[off:off+384];aa=d@c.T
        cross=np.sqrt(np.maximum(c2-aa**2,0.))
        lam=np.clip(aa/np.maximum(cross*np.sqrt(c2),1.e-14),0.,1.)
        rad=lam*aa+np.sqrt(np.maximum(1-(lam*cross)**2,0.))
        out.extend(np.maximum(rad.max(axis=1),1.))
    return np.asarray(out)


def angular(z,xp):
    return xp.stack([xp.ones_like(z)]+[fn(m*z) for m in (2,4,6,8)
                     for fn in (xp.cos,xp.sin)],axis=-1)


def splinebasis(x,n,xp):
    a=xp.abs(x[...,None]*(n-1)-xp.arange(n))
    return xp.where(a<1.,(4-6*a*a+3*a**3)/6,
                    xp.where(a<2.,(2-a)**3/6,0.))


def field(x,theta,A,B,coef,n,xp):
    w=B[...,0]-A[...,0];y=1-x
    v=(y**3*(1+3*x+6*x*x)*A[...,1]+x**3*(1+3*y+6*y*y)*B[...,1]
       +x*y**3*(1+3*x)*w*A[...,2]-y*x**3*(1+3*y)*w*B[...,2]
       +.5*(x*x*y**3*A[...,3]+y*y*x**3*B[...,3])*w*w)
    basis=splinebasis(x,n,xp);an=angular(theta,xp)
    if coef is None:return v,None
    v+=64*x**3*y**3*xp.einsum('t...a,t...b,tab->t...',basis,an,coef)
    # Identity throughout the hard value range with a C2 positive continuation.
    v=xp.where(v<.14,.14+.08*xp.tanh((v-.14)/.08),v)
    v=xp.where(v>1.4,1.4+.12*xp.tanh((v-1.4)/.12),v)
    return v,None


def hard(t,th):
    flat=th.ravel()
    vals,inv=np.unique(flat,return_inverse=True)
    return [port(t,vals,k)[inv].reshape(th.shape+(4,)) for k in (False,True)]


def init(n):
    q=g.TAU*np.arange(96)/96
    x,th=np.meshgrid(np.linspace(0,1,47),q,indexing='ij')
    x=x.ravel();th=th.ravel()
    ph=angular(th,np);bb=splinebasis(x,n,np)
    basis=((64*x**3*(1-x)**3)[:,None,None]*bb[:,:,None]*ph[:,None,:]).reshape(len(x),-1)
    M=basis.T@basis+.018*np.eye(n*NANG)
    seeds=[];trace=[]
    for t in np.linspace(0,1,TIMES):
        a,b=hard(t,th);fi=a[:,0]+x*(b[:,0]-a[:,0])
        target=np.arcsin(R/capsule(t,vectors(fi,th,np)))
        base,_=field(x,th,a,b,None,n,np)
        c=np.linalg.solve(M,basis.T@(target-base))
        trace.append(float(abs(base+basis@c-target).max()))
        seeds.append(np.r_[c,np.zeros(15)])
    return np.stack(seeds).ravel(),trace


def worlddata(t,x,th):
    a,b=hard(t,th)
    return np.concatenate([x[...,None],th[...,None],a,b],axis=-1)


def matdata(t,s,q):
    z=g.features(t,s,q,L,False).reshape(s.shape+(7,))
    _,th,p0,gap,u,_,on=np.moveaxis(z,-1,0)
    a,b=hard(t,th)
    p=p0+gap*u;fi=np.arctan(p);x=(fi-a[...,0])/(b[...,0]-a[...,0])
    val=np.zeros(s.shape)
    for m,fn in [(s<0,lambda m:g.belt(t,1.04+s[m],q[m])[0]),
                 (s>L,lambda m:g.disk(t,s[m]-L,q[m],False)[0])]:
        if m.any():val[m]=np.arcsin(R/g.norm(fn(m)))
    return np.concatenate([x[...,None],th[...,None],a,b,on[...,None],val[...,None]],axis=-1)


class Grid:
    def __init__(self,n,nx,nq,nt,fine):
        self.n=n;self.nc=n*NANG+15;self.nt=nt
        ts=np.linspace(0,1,nt)
        self.clock=jn.asarray(CubicSpline(np.linspace(0,1,TIMES),np.eye(TIMES),axis=0,
                                         bc_type='natural')(ts))
        self.cq=(8.e-5 if fine else 1.7e-4);self.cx=self.cq*.8
        self.sh=3.e-5 if fine else 7.e-5
        q=g.TAU*np.arange(nq)/nq
        xv=np.unique(np.r_[np.linspace(0,1,nx),[.006,.028,.972,.994]])
        x,th=np.meshgrid(xv,q,indexing='ij');x=x.ravel();th=th.ravel();self.count=len(x)
        st=np.array([(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)])
        xx=x[None]+st[:,0,None]*self.cx;qq=th[None]+st[:,1,None]*self.cq
        sm,mm=np.meshgrid(L*xv,q,indexing='ij');sm=sm.ravel();mm=mm.ravel()
        ss=sm[None]+st[:5,0,None]*self.sh;qm=mm[None]+st[:5,1,None]*self.cq
        self.a=jn.asarray(np.stack([worlddata(t,xx,qq) for t in ts]))
        self.m=jn.asarray(np.stack([matdata(t,ss,qm) for t in ts]))
        self.hard=np.equal(sm,0)|np.equal(sm,L)
        self.world=jax.jit(self.eval);self.vg=jax.jit(jax.value_and_grad(self.loss))

    def positions(self,data,c,material):
        x,th=data[...,0],data[...,1];a=data[...,2:6];b=data[...,6:10]
        if material:
            on=data[...,10];ang=angular(th,jn)[...,:5]
            for j,(lo,hi) in enumerate(((0,1),(0,.62),(.38,1))):
                v=jn.clip((x-lo)/(hi-lo),0.,1.);d=c[:,self.n*NANG+5*j:self.n*NANG+5*(j+1)]
                h=jn.tanh(jn.einsum('t...a,ta->t...',ang,d))
                x=x+(hi-lo)*40*v**4*(1-v)**4*h*on
        fi=a[...,0]+x*(b[...,0]-a[...,0])
        coef=c[:,:self.n*NANG].reshape(self.nt,self.n,NANG)
        v,_=field(x,th,a,b,coef,self.n,jn)
        if material:v=jn.where(on>0,v,data[...,11])
        return (R/jn.sin(v))[...,None]*vectors(fi,th,jn)

    def eval(self,x):
        c=self.clock@x.reshape(TIMES,self.nc)
        Z=self.positions(self.a,c,False);P=Z[:,0]
        X=(Z[:,1]-Z[:,2])/(2*self.cx);Y=(Z[:,3]-Z[:,4])/(2*self.cq)
        XX=(Z[:,1]+Z[:,2]-2*P)/self.cx**2
        YY=(Z[:,3]+Z[:,4]-2*P)/self.cq**2
        XY=(Z[:,5]-Z[:,6]-Z[:,7]+Z[:,8])/(4*self.cx*self.cq)
        cr=jn.cross(Y,X);ar=nrm(cr);N=cr/ar[...,None]
        E,F,G=dot(X,X),dot(X,Y),dot(Y,Y)
        l,m,n=-dot(N,XX),-dot(N,XY),-dot(N,YY)
        mean=(G*l-2*F*m+E*n)/(2*ar**2);gauss=(l*n-m*m)/ar**2
        dev=jn.sqrt(jn.maximum(mean**2-gauss,0.)+1.e-18)
        K=jn.stack([mean-dev,mean+dev],axis=-1)
        M=self.positions(self.m,c,True)
        S=(M[:,1]-M[:,2])/(2*self.sh);T=(M[:,3]-M[:,4])/(2*self.cq)
        e,f,gq=dot(S,S),dot(S,T),dot(T,T)
        a,b,d=e.mean(0),f.mean(0),gq.mean(0)
        det=jn.maximum(a*d-b*b,1.e-16);i=a**-.5;k=jn.sqrt(a/det);j=-b*k/a
        white=jn.stack([i*i*e-1.,i*(j*e+k*f),j*j*e+2*j*k*f+k*k*gq-1.],axis=-1)
        return white,jn.stack([e,f,gq],axis=-1),K,dot(P,N),nrm(P),ar,nrm(jn.cross(T,S))

    def loss(self,x,kw,gw,ref):
        mg,_,curv,supp,rad,_,_=self.eval(x)
        sim=lambda u,d:2*d*d*(jn.sqrt(1+(u/d)**2)-1)
        ex=jn.maximum(abs(curv)-1/R,0.);sv=jn.maximum(R-supp,0.)
        w=sim(ex,3.)
        return (kw*(w.mean()+.12*jn.sqrt((w*w).mean()+1.e-14))
                +9*(sv**2).mean()+1.4*jn.sqrt((sv**4).mean()+1.e-14)
                +gw*((mg**2).mean()+.16*jn.sqrt((mg**4).mean()+1.e-15))
                +14*jn.mean(jn.maximum(rad[0]-4.98,0.)**2)
                +.0003*jn.mean((x-ref)**2))

    def fit(self,x,nit,kw,gw,seed):
        hist=[]
        def fun(x):
            f,p=self.vg(jn.asarray(x),kw,gw,seed);v=np.asarray(p);y=float(f)
            if not np.isfinite(y) or not np.isfinite(v).all():raise ValueError('nonfinite fit')
            hist.append([y,float(np.linalg.norm(v))]);return y,v
        z=minimize(fun,x,jac=True,method='L-BFGS-B',
                   options=dict(maxiter=nit,maxcor=18,maxls=24,ftol=2e-12,gtol=5e-8))
        return z.x,dict(it=int(z.nit),eval=int(z.nfev),why=str(z.message),history=hist)

    def check(self,x):
        white,forms,curv,supp,rad,ar,ma=map(np.asarray,self.world(jn.asarray(x)))
        e,f,gq=forms[0].T
        er=abs(forms-forms[:1])/np.stack([e,np.sqrt(e*gq),gq],axis=-1)
        return dict(metric=er.max(axis=(0,1)).tolist(),white=float(abs(white).max()),
                    hard_ref_error=er[:,self.hard].max(axis=(0,1)).tolist(),
                    curvature=[float(curv.min()),float(curv.max())],
                    polar_support=float(supp.min()),peak_initial=float(rad[0].max()),
                    peak_all=float(rad.max()),world_J=float(ar.min()),material_J=float(ma.min()))


def main():
    g.calibration();name=os.environ['CAPSULE_STAR'];n,kw,gw=CONF[name]
    x,mis=init(n);seed=x.copy();recs=[];out={'seed':seed}
    for level,(ns,nq,nt,nit) in enumerate(((17,28,5,65),(27,44,7,95))):
        G=Grid(n,ns,nq,nt,False)
        if level==0:
            print('CAPSULE_START',json.dumps(dict(seed=G.check(x),radius_seed_error=mis)),flush=True)
        x,hist=G.fit(x,nit,kw,gw,jn.asarray(seed))
        C=Grid(n,2*ns-1,2*nq,2*nt-1,True)
        d=C.check(x);d.update(level=level,n=n,kw=kw,gw=gw)
        print('CAPSULE_RETURN',json.dumps(d,allow_nan=False),flush=True)
        d['fit']=hist;recs.append(d);out['level'+str(level)]=x
        Path('capsule_word.json').write_text(json.dumps(recs,allow_nan=False)+'\n')
        np.savez_compressed('capsule_word.npz',**out)
if __name__=='__main__':main()
