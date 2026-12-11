"""Direct whole-latitude reconstruction with one material chart and all closed-surface rows."""
import json
import os
import math
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator, make_interp_spline
from scipy.integrate import cumulative_simpson
from scipy.optimize import minimize
from scipy.spatial import cKDTree
import jax
jax.config.update("jax_enable_x64",True)
import jax.numpy as j
import star_port_geometry as geo
import meridian_star as new

TAU=2*np.pi
RHO=.997
L=5.2
NBASE=129
NSEED=512
DELTA=.03
J=np.array([[0.,-1,0],[1.,0,0],[0,0,-1.]])
dot=lambda x,y:j.sum(x*y,axis=-1)
length=lambda x:j.sqrt(j.maximum(dot(x,x),1.e-30))
jnorm=lambda x:np.sqrt(np.sum(x*x,axis=-1))
fft=lambda x:j.fft.fft(x,axis=-2)
ifft=lambda x:j.fft.ifft(x,axis=-2).real

def raw(t,y,q):
    z=new.features(float(t),y,q,L)
    s,th,pb,gap,u,on,za,zb,da,db,dda,ddb=z.T
    p=pb+gap*u
    b=u**3*(10-15*u+6*u*u);v=u-1;cap=.65
    w=(1-b)*(za+cap*np.tanh((da*u+.5*dda*u*u)/cap))+b*(zb+cap*np.tanh((db*v+.5*ddb*v*v)/cap))
    ep=max(1-4*t,0.)**4/4.981
    r=np.exp(w)/(1+ep*np.exp(w))/np.sqrt(1+p*p)
    return r[:,None]*np.stack((np.cos(th),np.sin(th),p),axis=-1)

def raw_jets(t,ys,qs,h=1.8e-5):
    y,q=np.broadcast_arrays(ys,qs);sh=y.shape
    y=y.ravel();q=q.ravel()
    ev=lambda a,b:raw(t,y+a,q+b)
    P=ev(0,0)
    a,b,c,d=ev(h,0),ev(-h,0),ev(2*h,0),ev(-2*h,0)
    S=(8*(a-b)-c+d)/(12*h)
    SS=(-c+16*a-30*P+16*b-d)/(12*h*h)
    a,b,c,d=ev(0,h),ev(0,-h),ev(0,2*h),ev(0,-2*h)
    T=(8*(a-b)-c+d)/(12*h)
    TT=(-c+16*a-30*P+16*b-d)/(12*h*h)
    ST=(ev(h,h)-ev(h,-h)-ev(-h,h)+ev(-h,-h))/(4*h*h)
    Z=np.stack((P,S,T,SS,ST,TT))
    for endpoint in (0.,L):
        mask=abs(y-endpoint)<1.e-13
        if mask.any():
            z=geo.belt(t,1.04,q[mask]) if endpoint==0 else geo.disk(t,0.,q[mask],False)
            Z[:,mask]=z
    return Z.reshape((6,)+sh+(3,))

def radial_basis(y,n,deriv=0):
    from numpy.polynomial import Polynomial as Poly
    u=np.asarray(y)/L
    env=64*Poly([0,1])**3*Poly([1,-1])**3
    return np.stack([(env*math.comb(n-1,i)*Poly([0,1])**i*Poly([1,-1])**(n-1-i)).deriv(deriv)(u)/L**deriv for i in range(n)],axis=-1)

def smooth_gate(y):
    from numpy.polynomial import Polynomial as Poly
    P=Poly([0,0,0,10,-15,6])
    def factor(x,sg):
        u=np.clip(x/DELTA,0,1)
        a=P(u)
        b=P.deriv()(u)*sg/DELTA
        c=P.deriv(2)(u)/DELTA**2
        mask=(x>0)&(x<DELTA)
        return a,np.where(mask,b,0.),np.where(mask,c,0.)
    a,b,c=factor(np.asarray(y),1.)
    d,e,f=factor(L-np.asarray(y),-1.)
    return a*d,b*d+a*e,c*d+2*b*e+a*f

@lru_cache(maxsize=64)
def mother(t):
    # This is a fixed finite function. Its radial derivatives use its own quintic spline.
    tiny=np.array([.0007,.002,.006,.014,.03,.065,.14,.28,.50])
    ys=np.unique(np.r_[np.linspace(0,L,33),tiny,L-tiny])
    qs=TAU*np.arange(NBASE)/NBASE
    qseed=np.linspace(0,TAU,NSEED+1)
    yy,qq=np.meshgrid(ys,qseed,indexing="ij")
    P=raw(t,yy,qq).reshape(len(ys),NSEED+1,3)
    P[:,-1]=P[:,0]
    curves=[]
    dense=np.linspace(0,TAU,4*NSEED+1)
    for row in P:
        sp=CubicSpline(qseed,row,axis=0,bc_type="periodic")
        arc=cumulative_simpson(jnorm(sp(dense,1)),x=dense,initial=0)
        inv=PchipInterpolator(arc/arc[-1]*TAU,dense)
        curves.append(sp(inv(qs)))
    curves=np.stack(curves)
    a=geo.belt(t,1.04,qs);b=geo.disk(t,0.,qs,False)
    curves[0]=a[0];curves[-1]=b[0]
    spl=make_interp_spline(ys,curves,k=5,axis=0,
                          bc_type=([(1,a[1]),(2,a[3])],[(1,b[1]),(2,b[3])]))
    return spl

def base_fields(t,y,q):
    spl=mother(float(t))
    coeff=np.stack([np.fft.fft(spl(y,d),axis=1)/NBASE for d in range(3)])
    modes=np.fft.fftfreq(NBASE)*NBASE
    kernel=np.exp(1j*q[:,None]*modes[None,:])
    B=[]
    for d in range(3):
        B.append(np.einsum("ykc,qk->yqc",coeff[d],kernel).real)
    V=[]
    for d in range(3):
        V.append(np.einsum("ykc,qk->yqc",coeff[d]*(1j*modes)[None,:,None],kernel).real)
    C=[v.mean(axis=1) for v in B]
    v,vy,vyy=V;r=jnorm(v)
    H=r.mean(axis=1)
    Hy=((v*vy).sum(axis=-1)/r).mean(axis=1)
    Hyy=(((vy*vy+v*vyy).sum(axis=-1)-((v*vy).sum(axis=-1)/r)**2)/r).mean(axis=1)
    return np.stack(V),np.stack(C),np.stack((H,Hy,Hyy))

def angular(q,m):
    return np.stack([np.ones_like(q)]+[fn(k*q) for k in range(1,m+1) for fn in (np.cos,np.sin)],axis=-1)

def time_basis(t):
    # Quadratic interpolation at 0, .5, 1 is a single continuous material family.
    t=np.asarray(t)
    return np.stack((2*(t-.5)*(t-1),4*t*(1-t),2*t*(t-.5)),axis=-1)

def median_fields(v,vy,vyy):
    eye=j.eye(3)
    def at(c):
        z=v-c[...,None,:];r=length(z)
        n=z/r[...,None]
        A=(eye-n[..., :,None]*n[...,None,:])/r[...,None,None]
        return n,r,A
    def step(_,c):
        n,r,A=at(c)
        M=j.mean(A,axis=-3)
        d=j.linalg.solve(M,j.mean(n,axis=-2)[...,None])[...,0]
        fac=j.minimum(1.,.65*j.min(r,axis=-1)/(length(d)+1.e-25))
        return c+d*fac[...,None]
    c=jax.lax.fori_loop(0,40,step,j.mean(v,axis=-2))
    n,r,A=at(c);M=j.mean(A,axis=-3)
    cy=j.linalg.solve(M,j.mean(j.einsum("...qij,...qj->...qi",A,vy),axis=-2)[...,None])[...,0]
    z=vy-cy[...,None,:]
    ny=j.einsum("...qij,...qj->...qi",A,z)
    ry=dot(n,z)
    Ay=-(ny[..., :,None]*n[...,None,:]+n[..., :,None]*ny[...,None,:])/r[...,None,None]-A*(ry/r)[...,None,None]
    rhs=j.einsum("...qij,...qj->...qi",A,vyy)+j.einsum("...qij,...qj->...qi",Ay,z)
    cyy=j.linalg.solve(M,j.mean(rhs,axis=-2)[...,None])[...,0]
    nyy=j.einsum("...qij,...qj->...qi",A,vyy-cyy[...,None,:])+j.einsum("...qij,...qj->...qi",Ay,z)
    closure=j.max(abs(j.mean(n,axis=-2)))
    eig=j.min(j.linalg.eigvalsh(M))
    return n,ny,nyy,closure,j.min(r),eig

def rot(om,d,dd):
    # Stable body angular velocity and its material derivative.
    z=dot(om,om);r=j.sqrt(j.maximum(z,1.e-16))
    co=j.cos(r);si=j.sin(r);zz=j.maximum(z,1.e-16)
    a=j.where(z<1.e-6,.5-z/24+z*z/720-z**3/40320,(1-co)/zz)
    b=j.where(z<1.e-6,1/6-z/120+z*z/5040-z**3/362880,(r-si)/(r*zz))
    az=j.where(z<1.e-6,-1/24+z/360-z*z/13440,(r*si-2*(1-co))/(2*zz*zz))
    bz=j.where(z<1.e-6,-1/120+z/2520-z*z/120960,(r*(1-co)-3*(r-si))/(2*r*zz*zz))
    sinc=j.where(z<1.e-6,1-z/6+z*z/120-z**3/5040,si/r)
    zero=j.zeros_like(z)
    W=j.stack((zero,-om[...,2],om[...,1],om[...,2],zero,-om[...,0],-om[...,1],om[...,0],zero),axis=-1).reshape(om.shape[:-1]+(3,3))
    R=j.eye(3)+sinc[...,None,None]*W+a[...,None,None]*j.matmul(W,W)
    x=j.cross(om,d);xx=j.cross(om,x)
    wz=d-a[...,None]*x+b[...,None]*xx
    zd=2*dot(om,d)
    wd=dd-(az*zd)[...,None]*x-a[...,None]*j.cross(om,dd)+(bz*zd)[...,None]*xx+b[...,None]*(j.cross(d,x)+j.cross(om,j.cross(om,dd)))
    return R,wz,wd

class Grid:
    def __init__(self,nr,m,nq,ny,nt,micro,offset=0.,raw_h=1.8e-5,ys=None,phases=None):
        assert nq%2==1
        self.nr=nr;self.m=m;self.nq=nq;self.na=2*m+1
        self.q=TAU*(np.arange(nq)+offset)/nq
        self.y=np.unique(np.r_[np.linspace(0,L,ny),micro,L-np.asarray(micro)]) if ys is None else np.asarray(ys)
        self.ts=np.linspace(0,1,nt) if phases is None else np.asarray(phases)
        self.ny=len(self.y);self.nt=len(self.ts);self.n=self.ny*nq
        self.count=nr*(3*self.na+7)
        self.tb=j.asarray(time_basis(self.ts))
        self.rad=j.asarray(np.stack([radial_basis(self.y,nr,d) for d in range(3)]))
        self.ang=j.asarray(angular(self.q,m))
        V=[];C=[];H=[];raws=[];hardp=[];hardn=[]
        yy,qq=np.meshgrid(self.y,self.q,indexing="ij")
        gate=smooth_gate(self.y)
        # Raw jets matter only on the two actual port collars.
        active=gate[0]<1-1.e-14
        for t in self.ts:
            v,c,h=base_fields(t,self.y,self.q);V.append(v);C.append(c);H.append(h)
            rw=np.zeros((6,self.ny,nq,3))
            if active.any():
                rw[:,active]=raw_jets(t,yy[active],qq[active],raw_h)
            raws.append(rw)
            p,n=geo.raw_cloud(float(t),max(80,nq),False)
            hi=geo.height(float(t),False)
            p=np.vstack((p,[0,0,hi],[0,0,-hi]))
            n=np.vstack((n,[0,0,1],[0,0,-1]))
            hardp.append(p);hardn.append(n)
        self.v=j.asarray(np.stack(V));self.center=j.asarray(np.stack(C));self.h=j.asarray(np.stack(H))
        self.raw=j.asarray(np.stack(raws));self.gate=j.asarray(np.stack(gate))
        self.hp=j.asarray(np.stack(hardp));self.hn=j.asarray(np.stack(hardn));self.nh=len(hardp[0])
        self.modes=j.asarray(np.fft.fftfreq(nq)*nq)
        self.inv=j.asarray(np.where(np.arange(nq)==0,0.,1/(1j*np.where(np.arange(nq)==0,1,np.fft.fftfreq(nq)*nq))))
        self.j=j.asarray(J)
        self.world=jax.jit(self.geometry)
        self.vg=jax.jit(jax.value_and_grad(self.loss))

    def unpack(self,x):
        coeff=(self.tb@x.reshape(3,self.count)).reshape(self.nt,self.nr,3*self.na+7)
        sh=coeff[:,:,:3*self.na].reshape(self.nt,self.nr,self.na,3)
        pose=coeff[:,:,3*self.na:3*self.na+6]
        lh=coeff[:,:,-1]
        return sh,pose,lh

    def geometry(self,x):
        sh,pose,lh=self.unpack(x)
        sp=j.einsum("dyr,trac,qa->tdyqc",self.rad,sh,self.ang)
        pp=j.einsum("dyr,trc->tdyc",self.rad,pose)
        logh=j.einsum("dyr,tr->tdy",self.rad,lh)
        h,hy,hyy=j.moveaxis(self.h,1,0)
        a,ay,ayy=j.moveaxis(sp,1,0)
        vv=j.moveaxis(self.v,1,0)
        V=vv[0]+h[:,:,None,None]*a
        Vy=vv[1]+hy[:,:,None,None]*a+h[:,:,None,None]*ay
        Vyy=vv[2]+hyy[:,:,None,None]*a+2*hy[:,:,None,None]*ay+h[:,:,None,None]*ayy
        T,Ty,Tyy,closure,minr,meig=median_fields(V,Vy,Vyy)
        forder=lambda a:ifft(fft(a)*(1j*self.modes)[None,None,:,None])
        primitive=lambda a:ifft(fft(a)*self.inv[None,None,:,None])
        T0=T-j.mean(T,axis=-2,keepdims=True)
        Ty0=Ty-j.mean(Ty,axis=-2,keepdims=True)
        lh0,lh1,lh2=j.moveaxis(logh,1,0)
        ex=j.exp(lh0);hh=h*ex;hh1=(hy+h*lh1)*ex
        hh2=(hyy+2*hy*lh1+h*(lh2+lh1*lh1))*ex
        Q=primitive(T);Qy=primitive(Ty);Qyy=primitive(Tyy)
        P=hh[:,:,None,None]*Q
        Py=hh1[:,:,None,None]*Q+hh[:,:,None,None]*Qy
        Pyy=hh2[:,:,None,None]*Q+2*hh1[:,:,None,None]*Qy+hh[:,:,None,None]*Qyy
        Pq=hh[:,:,None,None]*T0
        Pyq=hh1[:,:,None,None]*T0+hh[:,:,None,None]*Ty0
        Pqq=hh[:,:,None,None]*forder(T)
        po,poy,poyy=j.moveaxis(pp,1,0)
        R,om,omy=rot(po[...,:3],poy[...,:3],poyy[...,:3])
        transform=lambda z:j.einsum("tyab,tyqb->tyqa",R,z)
        cc,cy,cyy=j.moveaxis(self.center,1,0)
        FP=transform(P)+(cc+po[...,3:])[:,:,None,:]
        FS=transform(Py+j.cross(om[:,:,None,:],P))+(cy+poy[...,3:])[:,:,None,:]
        FT=transform(Pq)
        FSS=transform(Pyy+2*j.cross(om[:,:,None,:],Py)+j.cross(omy[:,:,None,:],P)+j.cross(om[:,:,None,:],j.cross(om[:,:,None,:],P)))+(cyy+poyy[...,3:])[:,:,None,:]
        FST=transform(Pyq+j.cross(om[:,:,None,:],Pq))
        FTT=transform(Pqq)
        w,wy,wyy=[z[None,:,None,None] for z in self.gate]
        R0,RS,RT,RSS,RST,RTT=j.moveaxis(self.raw,1,0)
        F=(1-w)*R0+w*FP
        S=(1-w)*RS+w*FS+wy*(FP-R0)
        U=(1-w)*RT+w*FT
        SS=(1-w)*RSS+w*FSS+2*wy*(FS-RS)+wyy*(FP-R0)
        ST=(1-w)*RST+w*FST+wy*(FT-RT)
        TT=(1-w)*RTT+w*FTT
        E,B,G=dot(S,S),dot(S,U),dot(U,U)
        cross=j.cross(U,S);area=length(cross);N=cross/area[...,None]
        ell,mid,enn=dot(N,SS),dot(N,ST),dot(N,TT)
        mean=(G*ell-2*B*mid+E*enn)/(2*area*area)
        gauss=(ell*enn-mid*mid)/(area*area)
        dev=j.sqrt(j.maximum(mean*mean-gauss,0)+1.e-24)
        curv=j.stack((mean-dev,mean+dev),axis=-1)
        ea,bb,gg=j.mean(E,axis=0),j.mean(B,axis=0),j.mean(G,axis=0)
        det=j.maximum(ea*gg-bb*bb,1.e-24)
        aa=1/j.sqrt(ea);ccw=j.sqrt(ea/det);bb0=-bb*ccw/ea
        rows=j.stack((aa*aa*E-1,aa*(bb0*E+ccw*B),bb0*bb0*E+2*bb0*ccw*B+ccw*ccw*G-1),axis=-1)
        flat=lambda z:z.reshape(self.nt,self.n,3)
        f,n=flat(F),flat(N)
        allp=j.concatenate((self.hp,f,f@self.j.T),axis=1)
        alln=j.concatenate((self.hn,n,n@self.j.T),axis=1)
        return allp,alln,rows,curv,j.stack((E,B,G),axis=-1),area,j.stack((closure,minr,meig)),F,S,U

    def select(self,z):
        P,N=map(np.asarray,z[:2]);A=P-RHO*N;B=P+RHO*N
        ids=[];stats=[]
        for p,n,a,b in zip(P,N,A,B):
            dist,ind=cKDTree(b).query(a,k=5)
            src=np.repeat(np.arange(len(p)),5)
            dst=ind.ravel()
            fixed=(src<self.nh)&(dst<self.nh)
            dst=np.where(fixed,src,dst)
            # Add both directed local pairs. They retain curvature information near the diagonal.
            local=np.arange(self.n).reshape(self.ny,self.nq)+self.nh
            aa=[];bb=[]
            for off in (0,self.n):
                for step,axis in ((1,1),(2,1),(1,0)):
                    target=np.roll(local,-step,axis=axis)
                    ok=np.ones_like(local,dtype=bool)
                    if axis==0:ok[-step:]=False
                    aa.append((local[ok]+off).ravel());bb.append((target[ok]+off).ravel())
            aa=np.concatenate(aa);bb=np.concatenate(bb)
            src=np.r_[src,aa,bb];dst=np.r_[dst,bb,aa]
            d2=((a[src]-b[dst])**2).sum(axis=1)
            chord2=((p[src]-p[dst])**2).sum(axis=1)
            debt=np.maximum((4*RHO*RHO-d2)/np.maximum(chord2,.0025**2),0)
            stats.append((float(dist.min()),float(debt.max()),float(np.maximum(2*RHO-dist,0).max())))
            ids.append((src,dst))
        # The count can vary with the nearest hard witnesses, so pad by a repeated harmless self-pair.
        nmax=max(len(a) for a,b in ids)
        si=[];di=[]
        for a,b in ids:
            k=nmax-len(a)
            si.append(np.r_[a,np.repeat(self.nh,k)])
            di.append(np.r_[b,np.repeat(self.nh,k)])
        return (j.asarray(np.stack(si)),j.asarray(np.stack(di))),stats

    def loss(self,x,selection,kw,bw):
        P,N,row,curv,_,area,root,F,_,_=self.geometry(x)
        si,di=selection
        take=lambda z,i:j.take_along_axis(z,i[...,None],axis=1)
        a=take(P-RHO*N,si);b=take(P+RHO*N,di)
        pa=take(P,si);pb=take(P,di)
        viol=j.maximum((4*RHO*RHO-dot(a-b,a-b))/j.maximum(dot(pa-pb,pa-pb),.0025**2)-2.e-10,0.)
        excess=j.maximum(abs(curv)-1/RHO,0.)
        support=dot(P[:,self.nh:],N[:,self.nh:])
        star=j.maximum(1.-support,0.)
        rad=j.maximum(length(P[0])-4.98,0.)
        areas=j.maximum(.03-area,0.)
        robust=lambda v:j.mean(v*v)+.06*j.sqrt(j.mean(v**4)+1.e-24)
        return (robust(row)+kw*j.mean(2*(j.sqrt(1+excess*excess)-1))
                +bw*robust(viol)+3*robust(star)+10*robust(rad)+3*robust(areas)
                +1.e-8*j.mean(x*x)+100*root[0]*root[0])

    def fit(self,x,nit,kw,bw):
        hist=[];last=None
        def fun(x):
            nonlocal last
            z=self.world(j.asarray(x));idx,stats=self.select(z)
            f,df=self.vg(j.asarray(x),idx,kw,bw)
            f=float(f);df=np.asarray(df)
            if not np.isfinite(f) or not np.isfinite(df).all():
                raise FloatingPointError("nonfinite full physical loss")
            rec=dict(loss=f,rows=float(np.max(abs(np.asarray(z[2])))),curv=float(np.max(abs(np.asarray(z[3])))),
                     balls=np.max(stats,axis=0).tolist(),gradient=float(np.linalg.norm(df)),root=np.asarray(z[6]).tolist())
            hist.append(rec);last=x.copy()
            if len(hist)%10==0:print("LATITUDE_STEP",json.dumps(dict(evaluation=len(hist),**rec),allow_nan=False),flush=True)
            return f,df
        def save(x):
            np.savez_compressed("latitude_latest.npz",x=x,nr=self.nr,m=self.m,nq=self.nq)
            Path("latitude_latest.json").write_text(json.dumps(hist,allow_nan=False)+"\n")
        out=minimize(fun,x,method="L-BFGS-B",jac=True,bounds=[(-1.7,1.7)]*len(x),
                     callback=save,options=dict(maxiter=nit,maxls=15,maxcor=14,gtol=1.e-8,ftol=2.e-12))
        save(out.x)
        return out.x,dict(iterations=int(out.nit),evaluations=int(out.nfev),message=str(out.message),history=hist)

    def check(self,x):
        z=self.world(j.asarray(x));P,N,row,c,met,area,rt,F,S,T=map(np.asarray,z)
        _,stats=self.select(z)
        den=np.stack((met[0,:,:,0],np.sqrt(met[0,:,:,0]*met[0,:,:,2]),met[0,:,:,2]),axis=-1)
        er=abs(met-met[:1])/den
        return dict(rows=er.max(axis=(0,1,2)).tolist(),white=float(abs(row).max()),
                    boundary_rows=er[:,[0,-1]].max(axis=(0,1,2)).tolist(),
                    curvature=float(abs(c).max()),rolling_by_phase=stats,
                    initial_radius=float(jnorm(P[0]).max()),radius=float(jnorm(P).max()),
                    minimum_star=float((P*N).sum(axis=-1).min()),minimum_area=float(area.min()),
                    root=rt.tolist(),nr=self.nr,m=self.m,nq=self.nq,ny=self.ny,nt=self.nt)

def elevate(x,n0,m0,n1,m1):
    a0=2*m0+1;a1=2*m1+1
    p=x.reshape(3,n0,3*a0+7)
    q=np.zeros((3,n1,3*a1+7))
    for i in range(n1):
        for k in range(n0):
            if 0<=i-k<=n1-n0:
                w=math.comb(n0-1,k)*math.comb(n1-n0,i-k)/math.comb(n1-1,i)
                q[:,i,:3*a0]+=w*p[:,k,:3*a0]
                q[:,i,3*a1:]+=w*p[:,k,3*a0:]
    return q.ravel()

def consistency(grid,x):
    # The radial derivative is checked against positions of the same finite reconstruction.
    ys=np.array([.012,.04,.4,1.4,2.7,4.3,L-.04,L-.012])
    out=[]
    for h in (2.e-4,6.e-5,2.e-5):
        a=Grid(grid.nr,grid.m,grid.nq,2,1,[],ys=np.r_[ys-h,ys,ys+h],phases=[.5])
        z=a.world(j.asarray(x));P=np.asarray(z[7])[0];S=np.asarray(z[8])[0]
        n=len(ys)
        err=abs((P[2*n:]-P[:n])/(2*h)-S[n:2*n])
        out.append(dict(h=h,maximum=float(err.max()),by_y=err.max(axis=(1,2)).tolist()))
    print("LATITUDE_DERIVATIVE",json.dumps(out,allow_nan=False),flush=True)
    if out[-1]["maximum"]>2.e-3 or out[-1]["maximum"]>1.5*out[-2]["maximum"]+2.e-6:
        raise AssertionError("actual radial derivative consistency")
    return out

def main():
    geo.calibration()
    records=[];saved={}
    nr,m,nq=4,2,65
    x=np.zeros(3*nr*(3*(2*m+1)+7))
    A=Grid(nr,m,nq,17,5,[.003,.012,.024,.06])
    print("LATITUDE_REFERENCE",json.dumps(A.check(x),allow_nan=False),flush=True)
    consistency(A,x)
    for level,(nr,m,nq,ny,nit) in enumerate(((4,2,65,17,26),(6,3,97,23,42))):
        if level:
            x=elevate(x,4,2,nr,m)
            A=Grid(nr,m,nq,ny,5,[.003,.012,.024,.06])
        x,hist=A.fit(x,nit,.10,1.2)
        val=Grid(nr,m,2*nq+1,2*ny-1,9,[.0015,.007,.018,.027,.043,.09],offset=.37,raw_h=1.e-5)
        ret=val.check(x);ret["level"]=level
        print("LATITUDE_RETURN",json.dumps(ret,allow_nan=False),flush=True)
        ret["optimization"]=hist;records.append(ret)
        saved["x"+str(level)]=x.copy()
        np.savez_compressed("latitude_states.npz",**saved)
        Path("latitude_results.json").write_text(json.dumps(records,allow_nan=False)+"\n")
    consistency(A,x)
    print("LATITUDE_COMPLETE",len(records),flush=True)
if __name__=="__main__":main()
