"""Nonlinear Kirchhoff--Love / Koiter shell in mm, N and MPa, in material charts.
Exact q151 phase and lobing amplitude are enriched by Cartesian, pole-regular
real spherical harmonics of intrinsic meridian distance. Data stay in --cache.
"""
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.optimize import minimize
from scipy.special import sph_harm_y

R,W,L=.295,.06395095586840946,1.9162102857354486
D=(2.9798748+2.98005629)/2
E,NU,T=1300.,.38,.6
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def cap_slope(q):
    x=q/R
    return W*(30*x-20*x**3+6*x**5)/16


def cap_speed(q):
    return np.hypot(1.,cap_slope(q))


DC=quad(cap_speed,0,R,epsabs=1e-14)[0]
HALF=DC+L


def partitions(a,b,n,extra):
    edges=np.unique(np.r_[np.linspace(a,b,n+1),[v for v in extra if a<v<b]])
    z,w=np.polynomial.legendre.leggauss(4)
    return (np.concatenate([(x+y+(y-x)*z)/2 for x,y in zip(edges[:-1],edges[1:])]),
            np.concatenate([(y-x)*w/2 for x,y in zip(edges[:-1],edges[1:])]))


def c2_mask(d,dq,dqq,width):
    f=np.clip((d-.1*D)/width,0,1)
    fp=30*f**2*(1-f)**2/width
    fpp=60*f*(1-f)*(1-2*f)/width**2
    return f**3*(10+f*(-15+6*f)),fp*dq,fpp*dq*dq+fp*dqq


def mul_jets(y,mask):
    v,vq,vqq=[a[:,None,None] for a in mask]
    return np.stack((v*y[0],v*y[1]+vq*y[0],v*y[2],v*y[3]+2*vq*y[1]+vqq*y[0],
                     v*y[4]+vq*y[2],v*y[5]))


def components(y,theta,inverse=False):
    c,s=np.cos(theta)[None,None,:],np.sin(theta)[None,None,:]
    if inverse:s=-s
    return np.stack([c*y[...,0]+s*y[...,1],-s*y[...,0]+c*y[...,1],y[...,2]],axis=-1)


def dot(a,b):
    return np.einsum('...i,...i->...',a,b)


def forms(y):
    _,p,q,r,s,t=y
    cross=np.cross(p,q)
    jac=np.linalg.norm(cross,axis=-1)
    n=cross/np.maximum(jac,1e-18)[...,None]
    return (dot(p,p),dot(p,q),dot(q,q)),(dot(n,r),dot(n,s),dot(n,t)),n,jac


class Grid:
    def __init__(self,cache,nr,nt,width=.05,ss=2):
        self.u=np.arange(nt)*2*np.pi/nt
        self.nr,self.nt,self.width,self.ss=nr,nt,width*D,ss
        cp=Path(cache)/f'ritzgrid6_{nr}_{nt}_{width:.5f}_{ss}.npz'
        if cp.exists():
            with np.load(cp) as d:
                for k in d.files:setattr(self,k,d[k])
            return
        from q151_geometry import Q151Geometry
        geom=Q151Geometry.from_cache(cache)
        names='q w d dq dqq side polar polq polqq y0 yr samples'.split()
        out={k:[] for k in names}
        ug=np.arange(nt*ss)*2*np.pi/(nt*ss)
        edges=[.1*D,.1*D+self.width]
        # No quadrature node resolves r<1e-5. That disk has source area
        # <=pi*1e-10 per pole. Published curvatures and areas bound omitted
        # bulk contribution; exact zero at natural reference is retained.
        for side in [1,-1]:
            for chart in ['shoulder','cap']:
                if chart=='shoulder':
                    q,w=partitions(0,L,nr,[L+DC-v for v in edges])
                    d=DC+L-q;dq=-np.ones_like(q);dqq=np.zeros_like(q)
                else:
                    q,w=partitions(0,R,max(2,(nr+5)//6),[])
                    d=np.array([quad(cap_speed,0,x,epsabs=1e-14)[0] for x in q])
                    dq=cap_speed(q);x=q/R
                    dqq=cap_slope(q)*W*(30-60*x*x+30*x**4)/(16*R*dq)
                fac=side*np.pi/(2*HALF)
                polar=np.pi/2+fac*(d-HALF)
                source=np.array(geom.jets(chart,q,ug,side=side))*150/geom.height
                rev=np.array(geom.jets(chart,q,self.u,side=side,reference='revolution'))*150/geom.height
                vals=[q,w,d,dq,dqq,np.full_like(q,side),polar,fac*dq,fac*dqq,
                      source[:,:,::ss,:],rev,components(source,ug)]
                for k,v in zip(names,vals):out[k].append(v)
        for k,v in out.items():
            setattr(self,k,np.concatenate(v,axis=1 if k in ('y0','yr','samples') else 0))
        np.savez_compressed(cp,**{k:getattr(self,k) for k in names})

    def phase(self,a):
        if not hasattr(self,'spec'):
            self.spec=np.fft.fft(self.samples,axis=2)/self.samples.shape[2]
            self.k=np.fft.fftfreq(self.samples.shape[2],d=1/self.samples.shape[2])
        val=self.spec*np.exp(-1j*self.k*a)[None,None,:,None]
        def ev(y):
            folded=y.reshape(6,len(self.q),self.ss,self.nt,3).sum(axis=2)
            return components(np.fft.ifft(folded,axis=2).real*self.nt,self.u,True)
        return (self.y0 if abs(a)<1e-14 else ev(val)),ev(val*(-1j*self.k[None,None,:,None]))


class Basis:
    """Global Cartesian components; independent real harmonics for each degree."""
    def __init__(self,g,mask,K,M):
        self.m=np.r_[0,np.repeat(np.arange(1,M+1),2)]
        sin=np.r_[False,np.tile([False,True],M)]
        self.H=[np.where(sin[None,:],np.sin(g.u[:,None]*self.m+o*np.pi/2),
                 np.cos(g.u[:,None]*self.m+o*np.pi/2))*self.m**o for o in range(3)]
        mats=[np.empty((len(g.q),M+1,K)) for _ in range(3)]
        for m in range(M+1):
            for j in range(K):
                f,df,ddf=sph_harm_y(m+j,m,g.polar,0,diff_n=2)
                f,df,ddf=f.real,df.real[:,0],ddf.real[:,0,0]
                fq,fqq=df*g.polq,ddf*g.polq**2+df*g.polqq
                vals=(mask[0]*f,mask[0]*fq+mask[1]*f,mask[0]*fqq+2*mask[1]*fq+mask[2]*f)
                for i,v in enumerate(vals):mats[i][:,m,j]=v
        self.B=[v[:,self.m,:].copy() for v in mats]
        self.shape=(len(self.m),K,3)
        self.size=int(np.prod(self.shape))
        self.extra=[]

    def apply(self,c):
        z=c[:self.size].reshape(self.shape)
        mer=[np.einsum('rmk,mkc->rmc',b,z) for b in self.B]
        y=np.stack([np.einsum('rmc,um->ruc',mer[i],self.H[j],optimize=True) for i,j in ORD])
        for v,f in zip(c[self.size:],self.extra):y+=v*f
        return y

    def adj(self,field):
        g=np.zeros(self.shape)
        for n,(i,j) in enumerate(ORD[1:]):
            z=np.einsum('ruc,um->rmc',field[n],self.H[j],optimize=True)
            g+=np.einsum('rmk,rmc->mkc',self.B[i],z)
        return np.r_[g.ravel(),[np.vdot(field,f[1:]).real for f in self.extra]]


class Ritz:
    def __init__(self,grid,K,M,held='free',natural='q151',cache=None,preload=None):
        self.g=grid
        m=c2_mask(grid.d,grid.dq,grid.dqq,grid.width)
        on=np.ones_like(grid.side,bool) if held=='both' else (grid.side==1) if held=='one' else np.zeros_like(grid.side,bool)
        self.mask=tuple(np.where(on,z,1. if j==0 else 0.) for j,z in enumerate(m))
        self.held,self.natural=held,natural
        self.basis=Basis(grid,self.mask,K,M)
        self.preload=preload
        if preload is not None:
            target,_=grid.phase(preload)
            for side in ([-1] if held=='one' else [-1,1] if held=='free' else []):
                # These additional modes are the corrections on the released
                # pads of the exact same two-pad initial deformation.
                missing=tuple(np.where(grid.side==side,v-(1. if j==0 else 0.),0.) for j,v in enumerate(m))
                self.basis.extra.append(mul_jets(target-grid.y0,missing))
        self.size=2+self.basis.size+len(self.basis.extra)
        self.xrest=np.zeros(self.size)
        if natural=='revolution':self.xrest[1]=-1
        self.yN=grid.y0 if natural=='q151' else grid.yr
        self.a,self.b,_,jac=forms(self.yN)
        a,b,c=self.a;det=jac**2
        self.ai=(c/det,-b/det,a/det);self.detai=1/det
        self.weights=jac*grid.w[:,None]*getattr(grid,'uw',2*np.pi/grid.nt)
        self.Cm=E*T/(2*(1-NU**2));self.Cb=E*T**3/(24*(1-NU**2))
        self.cache=cache;self.K=K;self.M=M
        self._last=None

    def phase_fields(self,angle):
        if self._last is None or self._last[0]!=angle:
            ph,dph=self.g.phase(angle)
            self._last=(angle,mul_jets(ph-self.g.y0,self.mask),
                        mul_jets(ph-self.g.yr,self.mask),mul_jets(dph,self.mask))
        return self._last[1:]

    def invariant(self,d,C):
        a,b,c=self.ai;x,y,z=d
        tr=a*x+2*b*y+c*z
        v=(1-NU)*self.detai
        scale=2*C*self.weights
        return C*self.weights*(tr*tr-2*v*(x*z-y*y)),(scale*(tr*a-v*z),scale*(tr*b+v*y),scale*(tr*c-v*x))

    def value(self,x,details=False):
        ph,amp,angle=self.phase_fields(x[0])
        y=self.g.y0+ph+x[1]*amp+self.basis.apply(x[2:])
        a,b,n,jac=forms(y)
        eps=tuple((i-j)/2 for i,j in zip(a,self.a));kap=tuple(i-j for i,j in zip(b,self.b))
        wm,S=self.invariant(eps,self.Cm);wb,B=self.invariant(kap,self.Cb)
        um,ub=wm.sum(),wb.sum()
        _,p,q,r,s,t=y
        v=lambda z:z[...,None]
        gn=v(B[0])*r+2*v(B[1])*s+v(B[2])*t
        gc=(gn-v(dot(gn,n))*n)/v(np.maximum(jac,1e-18))
        fy=np.stack((v(S[0])*p+v(S[1])*q+np.cross(q,gc),v(S[1])*p+v(S[2])*q+np.cross(gc,p),
                     v(B[0])*n,2*v(B[1])*n,v(B[2])*n))
        grad=np.r_[(1+x[1])*np.vdot(fy,angle[1:]).real,np.vdot(fy,amp[1:]).real,self.basis.adj(fy)]
        if not details:return float(um+ub),grad
        def eigs(d):
            a,b,c=d;ai=self.ai
            tr=ai[0]*a+2*ai[1]*b+ai[2]*c
            disc=np.sqrt(np.maximum(.25*tr**2-self.detai*(a*c-b*b),0))
            return float(np.min(.5*tr-disc)),float(np.max(.5*tr+disc))
        z1=eigs(tuple(e+T*k/2 for e,k in zip(eps,kap)));z2=eigs(tuple(e-T*k/2 for e,k in zip(eps,kap)))
        ie=np.argsort(abs(self.g.d-HALF))[:getattr(self.g,'eqRepresentative',2)]
        rad=np.linalg.norm(y[0,ie,:,:2],axis=-1)
        if hasattr(self.g,'uw'):
            # In a mirror-reduced quadrant the sin(2u) moment cancels under reflection.
            phase=np.cos(2*self.g.u) if self.g.u[-1]<=np.pi/2+1.e-12 else np.exp(-2j*self.g.u)
            harmonic=np.mean(np.sum(rad*phase*self.g.uw,axis=1))/np.pi
        else:
            harmonic=2*np.mean(rad*np.exp(-2j*self.g.u))
        return dict(U=float(um+ub),Um=float(um),Ub=float(ub),gradInf=float(abs(grad).max()),
                    phaseDeg=float(np.rad2deg(x[0])),lobeScale=float(1+x[1]),
                    equatorR2=float(abs(harmonic)),equatorR2AngleDeg=float(-np.angle(harmonic,deg=True)/2),
                    maxDispMm=float(np.linalg.norm(y[0]-self.g.y0[0],axis=-1).max()),
                    minAreaRatio=float(np.min(jac*np.sqrt(self.detai))),
                    faceStrainMin=min(z1[0],z2[0]),faceStrainMax=max(z1[1],z2[1]),
                    midStrainMin=eigs(eps)[0],midStrainMax=eigs(eps)[1])

    def hessian(self,x,ind):
        H=np.empty((len(ind),len(ind)))
        for i,j in enumerate(ind):
            h=2e-5 if j==0 else 5e-6 if j==1 else 1e-4
            a=x.copy();b=x.copy();a[j]+=h;b[j]-=h
            H[:,i]=(self.value(a)[1][ind]-self.value(b)[1][ind])/(2*h)
        return (H+H.T)/2

    def conditioner(self,lock=False,symmetric=False,phase_symmetry=False,a90=False):
        ind=np.arange(self.size)
        if lock:ind=ind[ind!=0]
        if self.held=='free':ind=ind[~np.isin(ind,[2,3,4])]
        if symmetric or phase_symmetry:
            if not lock or self.preload is not None:
                raise ValueError('reflection symmetry requires unpreloaded natural revolution at phase 0')
            keep=[1]
            for h,m in enumerate(self.basis.m):
                sine=h>0 and h%2==0
                for j in range(self.K):
                    for c in range(3):
                        if c==2:
                            allowed=((phase_symmetry or not sine) and m%2==0 and j%2==1)
                        else:
                            allowed=((phase_symmetry or sine==(c==1)) and m%2==1 and j%2==0)
                        if allowed:keep.append(2+(h*self.K+j)*3+c)
            ind=ind[np.isin(ind,keep)]
        if a90:
            # All in-plane mirror-even modes (both meridian parities permit a
            # one-pad fixture), free phase, and every low-m=1/2 Cartesian
            # component up to meridian index 7 for independent perturbation.
            keep=[0,1]+list(range(2+self.basis.size,self.size))
            for h,m in enumerate(self.basis.m):
                sine=h>0 and h%2==0
                for j in range(self.K):
                    for c in range(3):
                        mirror=(c==2 and m%2==0 and not sine) or (c<2 and m%2==1 and sine==(c==1))
                        if mirror or (m in (1,2) and j<8):keep.append(2+(h*self.K+j)*3+c)
            ind=ind[np.isin(ind,keep)]
        key=f'H7n{self.size}a{int(a90)}s{int(symmetric)}p{int(phase_symmetry)}_{self.g.nr}_{self.g.nt}_{self.g.width:.6f}_{self.K}_{self.M}_{self.held}_{self.natural}_{int(lock)}_{self.preload}.npz'
        path=Path(self.cache)/key if self.cache else None
        if path and path.exists():
            with np.load(path) as saved:H=saved['H']
        else:
            ref=self.xrest.copy()
            if self.natural=='revolution' and self.held!='free':ref[1]=0
            if self.natural=='q151' or self.held=='free':
                from ritz_tangent import reference_tangent
                H=reference_tangent(self,ref,ind)
            else:
                H=self.hessian(ref,ind)
            if path:np.savez_compressed(path,H=H)
        val,vec=eigh(H)
        floor=max(1e-5,1e-8*max(abs(val)))
        return ind,vec/np.sqrt(np.maximum(abs(val),floor)),val

    def relax(self,x,wh,maxiter=900,bounds=None):
        ind,P,lam=wh
        def fg(z):
            trial=x.copy();trial[ind]+=P@z
            f,g=self.value(trial)
            return f,P.T@g[ind]
        result=minimize(fg,np.zeros(P.shape[1]),jac=True,method='L-BFGS-B',bounds=bounds,
                        options=dict(maxiter=maxiter,ftol=2e-15,gtol=1e-7,maxcor=18,maxls=35))
        xf=x.copy();xf[ind]+=P@result.x
        obs=self.value(xf,True)
        f,g=self.value(xf)
        obs.update(iterations=int(result.nit),converged=bool(result.success),message=str(result.message),
                   whitenedGradInf=float(abs(P.T@g[ind]).max()),activeGradInf=float(abs(g[ind]).max()))
        return xf,obs
