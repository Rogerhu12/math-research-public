#!/usr/bin/env python3
"""Free regular polar Hopf field + full-annulus Codazzi moment solver.

The upper material chart runs from an actual Poisson-clock oval to the
unique material pole, with the lower cap its reflection. No screw pose
or Fourier interpolation between cone states is prescribed. The pole Gauss
equation is built into its smooth Cartesian form. Independent angular and
radial differentiation of reconstructed XYZ is retained, including the
difference between signed frames and actual position jets at finite fit.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import least_squares
import r938_scalar_gauss_cap_with_both_exact_shape_moments as gc

base=gc.base; he=gc.he; saddle=gc.saddle
B=1/.235
TIMES=he.TIMES
TRAIN=(.125,.375,.625,1.)
D=.55
RHO=np.tan(D/2)


def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


class Waist:
    def __init__(self,n=2048):
        self.n=n; w=base.old.oval(1.,n)
        k=-gc.dot(w[3],w[2]); self.fft=np.fft.fft(k)/n
        self.freq=np.fft.fftfreq(n,1/n).astype(int); self.uf=2*np.pi*np.arange(n)/n
        self.c2=float(2*self.fft[2].real)

    def exact(self,s,u):
        n=len(u); X,E,UU,N,_=base.old.oval(s,n) if s in (0,1) else (None,None,None,None,None)
        if X is not None:
            X=X.copy(); X[:,2]=.1155
            return X,E,UU,N,-gc.dot(N,UU),0.
        k=self.freq; filt=np.zeros(len(k)); even=(k%2==0); filt[even]=s**(np.abs(k[even])/2)
        coef=self.fft*filt; coef[0]=1.
        integ=np.zeros_like(coef); nz=k!=0; integ[nz]=coef[nz]/(1j*k[nz])
        def evaluate(nodes,coeff):
            return (np.exp(1j*nodes[:,None]*k)@coeff).real
        angle=self.uf+(np.fft.ifft(integ)*len(k)).real-integ.sum().real
        ts=np.column_stack((-np.sin(angle),np.cos(angle),np.zeros(len(k))))
        tc=np.fft.fft(ts,axis=0)/len(k); c=np.zeros_like(tc); c[nz]=tc[nz]/(1j*k[nz,None])
        X=evaluate(u,c); X[:,2]=.1155
        angle=u+evaluate(u,integ)-integ.sum().real
        N=np.column_stack((np.cos(angle),np.sin(angle),np.zeros(n)))
        E=np.column_stack((-np.sin(angle),np.cos(angle),np.zeros(n)))
        kk=evaluate(u,coef)
        return X,E,-kk[:,None]*N,N,kk,float(np.linalg.norm(tc[0]))


def beta_functions(x,m):
    S=.5*(m+1)*(m+2)*x**m-m*(m+2)*x**(m+1)+.5*m*(m+1)*x**(m+2)
    f=.5*m*(m+1)*(m+2)*x**(m-1)*(1-x)**2
    return S,f


class Source:
    def __init__(self,profile,mode):
        self.inner=profile; self.mode=mode
        self.pc=float(profile.p(profile.outer)); self.flat=.002
        if mode is None:
            self.outer=gc.LongSaddle(profile); self.h=self.outer.h; self.tail=self.outer.tail; self.shelf=0.
            self.begin=self.outer.length
        else:
            self.h=mode['h']; self.shelf=mode['shelf']; self.angle=mode['beta']; self.degree=mode['degree']
            x,w=saddle.rule(48); x=(x+1)/2; w=w/2
            ps=self.pc+self.h*np.dot(w,np.cos(self.angle+(base.DS-self.angle)*x*x*(3-2*x)))+self.shelf*np.cos(self.angle)
            self.tail=(1-ps)/np.dot(w,np.sin((np.pi/2-self.angle)*beta_functions(x,self.degree)[0]))
            self.begin=self.flat+self.tail+self.shelf+self.h
        self.end=self.begin+profile.outer-D
        self.outer_edges=np.unique([0.,self.flat,self.flat+self.tail,self.flat+self.tail+self.shelf,self.begin])
        self.edges=np.unique(np.r_[self.outer_edges,self.begin+profile.outer-
               profile.edges[(profile.edges>D)&(profile.edges<profile.outer)],self.end])

    def angles(self,t):
        x=np.clip((t-self.flat)/self.tail,0,1); S,f=beta_functions(x,self.degree)
        t2=self.flat+self.tail+self.shelf; y=np.clip((t-t2)/self.h,0,1)
        beta=np.where(t<=self.flat,np.pi/2,np.where(t<self.flat+self.tail,np.pi/2-(np.pi/2-self.angle)*S,
                   self.angle+(base.DS-self.angle)*y*y*(3-2*y)))
        nb=np.where(t<=self.flat,0.,np.where(t<self.flat+self.tail,(np.pi/2-self.angle)*f/self.tail,
                       -(base.DS-self.angle)*6*y*(1-y)/self.h))
        return beta,nb

    def outer_values(self,t,order=32):
        if self.mode is None:
            v=self.outer.hi-t
            p,q,pp=self.outer.values(v,()); z=self.outer.z(v,(),order)
            sy=np.sqrt(1-q*q)
            return p,z,q,sy,-pp/sy
        x,w=saddle.rule(order); p=np.ones(t.shape); z=np.full(t.shape,.1155)
        for left,right in zip(self.outer_edges[:-1],self.outer_edges[1:]):
            width=np.clip(t-left,0,right-left); loc=left+width[...,None]*(x+1)/2
            ang,_=self.angles(loc); p-=width/2*np.einsum('...i,i->...',np.cos(ang),w)
            z+=width/2*np.einsum('...i,i->...',np.sin(ang),w)
        beta,nb=self.angles(t)
        return p,z,np.cos(beta),np.sin(beta),nb

    def values(self,t,order=32):
        v=self.inner.outer-np.maximum(0,t-self.begin); mask=t>self.begin
        P,Z,q,sy,nb=self.outer_values(np.minimum(self.begin,t),order)
        if np.any(mask):
            v=v[mask]; P[mask]=self.inner.p(v); q[mask]=self.inner.p(v,1); sy[mask]=np.sqrt(1-q[mask]**2)
            nb[mask]=-self.inner.p(v,2)/sy[mask]
            Z[mask]+=self.inner.z(v)-self.inner.z(self.inner.outer)
        return P,Z,q,sy,nb


class Grid:
    def __init__(self,source,n,rad):
        self.src=source; self.n=n; self.u=2*np.pi*np.arange(n)/n
        self.k=np.arange(n//2+1); self.nf=len(self.k); self.rho=RHO
        interval=[]
        for lo,hi in zip(source.edges[:-1],source.edges[1:]):
            count=max(6,round(rad*(hi-lo)/source.end)+1)
            part=np.linspace(lo,hi,count); interval.extend(part if not interval else part[1:])
        self.t=np.array(interval); self.flat=source.flat; self.edges=source.edges
        self.p,self.z,self.pv,self.sy,normal=source.values(self.t)
        self.pt=-self.pv; self.K=normal*self.sy/self.p
        self.form0=np.stack((self.sy/self.p,np.zeros(len(self.t)),normal))
        x=np.clip((self.t-self.flat)/(source.end-self.flat),0,1); self.x=x
        b=gc.bump(x); self.pair=np.column_stack(((1-x)*b,x*b))
        w=(self.t-(source.begin-source.h))/source.h
        self.pair1=np.column_stack((gc.bump((w-.10)/.32),gc.bump((w-.58)/.32)))
        # Give the special first-mode moment bubbles actual support on coarse
        # and refined grids even for a short negative layer.
        if not (np.any(self.pair1[:,0]>0) and np.any(self.pair1[:,1]>0)): raise ValueError('unresolved saddle bubbles')
        self.transforms=[gc.transfer(v,self.p,self.pt,self.t) for v in (self.pair,self.pair1)]
        self.lift=self.kernel(x*x*(3-2*x))
        self.free=[]
        for j in (2,3,4):
            profile=gc.bump(x)*np.polynomial.legendre.legval(2*x-1,[0]*j+[1])
            for k in (0,2,4,6):
                self.free.append(self.project(profile[:,None]*np.cos(k*self.u)[None,:]))
        self.free=np.stack(self.free,axis=-1)
        self.rd=np.linspace(D,0,max(15,rad//2+1)); self.disk_time=self.t[-1]+D-self.rd
        self.disk_p=np.sin(self.rd); self.disk_z=self.z[-1]+np.cos(self.rd)-np.cos(D)

    def kernel(self,end_lift):
        p,pt,t=self.p,self.pt,self.t; pc=p[-1]
        arr=np.zeros((4,3,len(t),self.nf),complex)
        for k in self.k:
            basis=self.pair1 if k==1 else self.pair; I,Dd,F=self.transforms[int(k==1)]
            n=np.zeros((len(t),4),complex); n[:,3]=end_lift
            ii,dd,ff=gc.transfer(n,p,pt,t); l0=np.array([1.,0,0,0])
            wantL=np.array([0.,pc,0,0])-l0-dd[-1]+k*k*ff[-1]
            if k:
                wantI=np.zeros(4,complex); wantI[2]=pc**2/(1j*k); wantI-=ii[-1]
                mat=np.stack((I[-1],Dd[-1]-k*k*F[-1]))
                co=np.linalg.solve(mat,np.stack((wantI,wantL))); n+=basis@co
            else:
                n+=basis[:,0,None]*(wantL/Dd[-1,0])
            ii,dd,ff=gc.transfer(n,p,pt,t)
            for j,a in enumerate(((l0+dd-k*k*ff)/p[:,None],1j*k*ii/p[:,None]**2,n)):
                arr[:,j,:,k]=a.T
        return arr

    def project(self,v):
        nh=gc.fft(v); p=self.p; k=self.k[None,:]
        I,Dd,F=gc.transfer(nh,p,self.pt,self.t)
        lh=(Dd-k*k*F)/p[:,None]; mh=1j*k*I/p[:,None]**2
        end=np.stack((np.zeros(self.nf),-lh[-1],-mh[-1],-nh[-1]))
        corr=np.einsum('cjrf,cf->jrf',self.lift,end)
        data=np.stack((lh,mh,nh))+corr
        return .3*np.fft.irfft(data,n=self.n,axis=2)*self.n


POWERS=((0,0),(2,0),(1,1),(0,2),(4,0),(3,1),(2,2),(1,3),(0,4))
def disk_basis(g):
    z=np.tan(g.rd[:,None]/2)*np.exp(1j*g.u[None,:]); w=z/RHO; lam=2/(1+abs(z)**2)
    out=[]
    for i,j in POWERS:
        val=w**i*w.conj()**j
        z1=i*w**max(i-1,0)*w.conj()**j/RHO if i else 0*val
        z2=j*w**i*w.conj()**max(j-1,0)/RHO if j else 0*val
        out.append(np.stack((val,z1,z2)))
    return np.stack(out,axis=-1),z,lam


def disk_fields(g,coeff):
    b,z,lam=g.diskbasis
    v=np.einsum('jruk,bk->bjru',b,coeff,optimize=True)
    q,qz,qb=v[:,0],v[:,1],v[:,2]
    H=np.sqrt(1+abs(q)**2/lam**4)
    hz=((q.conj()*qz+q*qb.conj())/lam**4+abs(q)**2*(1+abs(z)**2)**3*z.conj()/4)/(2*H)
    C=RHO*(qb-lam**2*hz)
    f=q*np.exp(2j*g.u)/lam**2
    return np.stack((H-f.real,f.imag,H+f.real),axis=1),C


def combined(g,d,s,par):
    nfree=g.free.shape[-1]; one=nfree+len(POWERS)
    powers=np.array([2,1,2,3]*3+[1]+[max(2,abs(i-j+2)//2) for i,j in POWERS[1:]])
    co=s**powers*(par[:,:one]+(1-s)*par[:,one:])
    pd,cr=disk_fields(g,co[:,nfree:])
    des=pd[:,:,0]-g.form0[:,-1][None,:,None]
    start=np.broadcast_to(d['curvature']-1,(len(par),g.n))
    bc=np.concatenate((start[:,None],des),axis=1)
    modes=np.fft.rfft(bc,axis=2)/g.n
    exact=np.einsum('cjrf,bcf->bjrf',g.lift,modes,optimize=True)
    ann=g.form0[None,:,:,None]+np.fft.irfft(exact,n=g.n,axis=3)*g.n
    ann+=np.einsum('jruk,bk->bjru',g.free,co[:,:nfree],optimize=True)
    return ann,pd,cr


def make_material(g,waist,s):
    X,E,UU,N,curv,close=waist.exact(s,g.u); T=np.zeros_like(X); T[:,2]=1
    return dict(X=X,e=E,UU=UU,N=N,T=T,curvature=curv,closure=close)

def rot(v,K,c,s):
    return c[...,None]*v+s[...,None]*np.cross(K,v)+(1-c)[...,None]*gc.dot(K,v)[...,None]*K


def forward(g,d,ann,pd,calibrated=True):
    f=np.concatenate((ann,pd[:,:,1:]),axis=2)
    t,p,z,q,sy,n0=g.full
    sz=(len(f),g.n,3); X=np.broadcast_to(d['X'],sz).copy(); E=np.broadcast_to(d['e'],sz).copy()
    T=np.broadcast_to(d['T'],sz).copy(); out=[(X,E,T)]; inc=[]
    for i,dt in enumerate(np.diff(t)):
        m=(f[:,1,i]+f[:,1,i+1])/2
        delta=np.arccos(q[i])-np.arccos(q[i+1])
        n=(f[:,2,i]+f[:,2,i+1])/2
        if calibrated: n=n-(n0[i]+n0[i+1])/2+delta/dt
        sp=np.hypot(n,m); axis=(m[...,None]*T-n[...,None]*E)/np.maximum(sp,1e-30)[...,None]
        ang=dt*sp; mid=rot(T,axis,np.cos(ang/2),np.sin(ang/2)); dpr=p[i+1]-p[i]; dz=z[i+1]-z[i]
        step=dt*mid
        if calibrated:
            step+=(-q[i]*dpr+sy[i]*dz-dt*np.cos(delta/2))*T
            step+=(sy[i]*dpr+q[i]*dz+dt*np.sin(delta/2))*np.cross(E,T)
        X=X+step; ca=np.cos(ang); ss=np.sin(ang); E,T=rot(E,axis,ca,ss),rot(T,axis,ca,ss)
        out.append((X,E,T)); inc.append(step)
    return tuple(np.stack([v[j] for v in out],axis=1) for j in range(3))+(np.stack(inc,axis=1),)


def ang(a,k=1):
    # Angular axis next to Cartesian component; material n is always odd.
    f=np.fft.rfft(a,axis=-2); w=(1j*np.arange(f.shape[-2]))**k
    return np.fft.irfft(f*w[:,None],n=a.shape[-2],axis=-2)


def polar_stats(g,X,E,T):
    si=np.sin(g.u)[None,:,None]; co=np.cos(g.u)[None,:,None]
    ex=-si*E[:,-1]-co*T[:,-1]; ey=co*E[:,-1]-si*T[:,-1]
    diff=lambda a:a-a.mean(axis=1,keepdims=True)
    return diff(X[:,-1]),diff(ex),diff(ey)


def chord_subset(g,d,X,E,T):
    inds=np.unique(np.r_[np.linspace(0,len(g.t)-1,5).round().astype(int),
                    len(g.t)+(len(g.rd)-2)//2,X.shape[1]-2])
    u=np.arange(0,g.n,max(1,g.n//14)); xx=X[:,inds][:,:,u]; nn=np.cross(E[:,inds][:,:,u],T[:,inds][:,:,u])
    # Include real interior upper waist cylinder marks, with reflected copies
    # provided by ordered_pairs; the symmetry plane is omitted to avoid double labels.
    ring=np.broadcast_to(d['X'][u],(len(X),2,len(u),3)).copy()
    ring[:,0,:,2]=.01; ring[:,1,:,2]=.063
    rn=np.broadcast_to(d['N'][u],ring.shape)
    return np.concatenate((ring,xx),axis=1),np.concatenate((rn,nn),axis=1)


def objective(g,data,par,spatial):
    result=[]; nbat=len(par)
    def add(z,w):
        q=z.reshape(nbat,-1); result.append(w*q/np.sqrt(q.shape[1]))
    for s,d in data.items():
        ann,pd,cr=combined(g,d,s,par)
        l,m,n=ann[:,0],ann[:,1],ann[:,2]
        add(l*n-m*m-g.K[None,:,None],.35)
        add(cr.real,.8); add(cr.imag,.8)
        for f in (ann,pd):
            a,b,c=f[:,0],f[:,1],f[:,2]; ka=abs((a+c)/2)+np.hypot((a-c)/2,b)
            add(np.maximum(0,ka/B-1),1.7)
        if spatial:
            X,E,T,inc=forward(g,d,ann,pd); px,ex,ey=polar_stats(g,X,E,T)
            add(px,3.5); add(ex,1.2); add(ey,1.2)
            j=np.unique(np.linspace(0,len(g.t)-1,7).round().astype(int))
            U=ang(X[:,j]-d['X'][None,None])+d['e'][None,None]
            add(U/g.p[j][None,:,None,None]-E[:,j],1.2)
            xx,nn=chord_subset(g,d,X,E,T)
            if 'active' not in d: d['active']=saddle.prior.ordered_pairs(xx[0],nn[0],maximum=40)[1]
            obs=np.stack([saddle.prior.ordered_pairs(x0,n0,d['active'])[0] for x0,n0 in zip(xx,nn)])
            add(np.maximum(0,obs/B-1),1.6)
    return np.concatenate(result,axis=1)


def fit(g,data,seed,iters,path,dest,out,start):
    v=seed.copy(); hist=[]; best=[np.inf]; stage=[0]
    def keep(x,score,reason):
        f=dest/'retained_free_pole.npz'; tmp=dest/'retained_free_pole.tmp.npz'
        np.savez_compressed(tmp,fields=x,stage=stage[0],squared_norm=score); tmp.replace(f)
        out['retained']=dict(fields=x.tolist(),stage=stage[0],score=float(score),reason=reason,
                              state=f.name,sha256=digest(f),elapsed_ns=time.perf_counter_ns()-start)
        saddle.write_json(path,out)
    for j in range(2):
        stage[0]=j; best[0]=np.inf; prev=[None,None]
        def value(x):
            if prev[0] is not None and np.array_equal(prev[0],x): return prev[1]
            res=objective(g,data,x[None],j>0)[0]; sc=float(res@res)
            if sc<best[0]*(1-1e-5): best[0]=sc; keep(x,sc,'evaluated nonlinear state')
            prev[:]=[x.copy(),res]
            return res
        def jac(x):
            old=value(x); eps=2e-6*(1+abs(x)); mats=[]
            for keys in np.array_split(np.arange(len(x)),(len(x)+5)//6):
                vv=np.broadcast_to(x,(len(keys),len(x))).copy(); vv[np.arange(len(keys)),keys]+=eps[keys]
                dr=objective(g,data,vv,j>0)
                mats.append((dr-old)/eps[keys,None])
            return np.concatenate(mats).T
        initial=float(np.linalg.norm(value(v)))
        z=least_squares(value,v,jac=jac,bounds=(-7.,7.),x_scale='jac',max_nfev=iters[j],
                        tr_solver='lsmr',ftol=1e-7,gtol=1e-7,xtol=1e-7)
        v=z.x; keep(v,z.fun@z.fun,'accepted nonlinear state')
        hist.append(dict(stage=j,nfev=z.nfev,initial=initial,final=float(np.linalg.norm(z.fun)),message=z.message))
    return v,hist


def radial_jet(t,edges,X,steps):
    """Differentiate positions twice. Recenter through the exact same increments
    that built the XYZ array, avoiding cancellation on the true narrow shoulder."""
    d1=np.empty_like(X); d2=np.empty_like(X); seen=set(); joints=[0.,0.]; ordinary=[0.,0.]
    for lo,hi in zip(edges[:-1],edges[1:]):
        ids=np.flatnonzero((t>=lo-1e-13)&(t<=hi+1e-13))
        if len(ids)<5: raise ValueError('too few actual positions in a physical interval')
        for j,k in enumerate(ids):
            a=min(max(0,j-2),len(ids)-5); sel=ids[a:a+5]
            rr=t[sel]-t[k]; sc=max(abs(rr))
            matrix=np.stack([(rr/sc)**p for p in range(5)])
            weights=np.linalg.solve(matrix,np.eye(5)[:,[1,2]])
            local=np.stack([np.sum(steps[k:x],axis=0) if x>=k else -np.sum(steps[x:k],axis=0) for x in sel])
            def D(arr):
                return (np.einsum('j,juc->uc',weights[:,0],arr)/sc,
                        2*np.einsum('j,juc->uc',weights[:,1],arr)/sc**2)
            v,a2=D(local); ab1,ab2=D(X[sel]-X[k])
            ordinary[0]=max(ordinary[0],float(gc.norm(ab1-v).max()))
            ordinary[1]=max(ordinary[1],float(gc.norm(ab2-a2).max()))
            if k in seen:
                joints[0]=max(joints[0],float(gc.norm(v-d1[k]).max()))
                joints[1]=max(joints[1],float(gc.norm(a2-d2[k]).max()))
            d1[k]=v; d2[k]=a2; seen.add(k)
    return d1,d2,joints,ordinary


def validate(g,d,s,vec):
    ann,disk,cr=combined(g,d,s,vec[None]); forms=np.concatenate((ann,disk[:,:,1:]),axis=2)[0]
    X,E,T,steps=forward(g,d,ann,disk); xl,ex,ey=polar_stats(g,X,E,T)
    x,e,fr,inc=X[0],E[0],T[0],steps[0]
    t,p,z,q,sy,refn=g.full; U=ang(x-d['X'])+d['e']; UU=ang(x-d['X'],2)+d['UU']
    V,VV,joints,ordinary=radial_jet(t,np.r_[g.edges,t[-1]],x,inc); UV=ang(V)
    positive=np.flatnonzero(p>1e-10)
    J=np.stack((x,U,V,UU,UV,VV))[:,positive]
    shape=(len(positive),g.n)
    mt=np.stack((np.broadcast_to(p[positive,None],shape),np.zeros(shape),np.ones(shape)))
    err,k1,k2,area,N=saddle.prior.spatial(J,mt)
    op=(abs(err[0]+err[2])+np.hypot(err[0]-err[2],2*err[1]))/2
    aa,mm,nn=forms; intended=abs((aa+nn)/2)+np.hypot((aa-nn)/2,mm)
    xx,norm=chord_subset(g,d,X,E,T)
    # Use independently differentiated normals for all the available nonpole
    # cap marks; the fixed waist cylinder already has exact prescribed normals.
    probe=np.unique(np.r_[np.linspace(0,len(g.t)-1,5).round().astype(int),
                        len(g.t)+(len(g.rd)-2)//2,len(t)-2])
    uid=np.arange(0,g.n,max(1,g.n//14)); norm[0,2:]=N[probe][:,uid]
    chord,ids=saddle.prior.ordered_pairs(xx[0],norm[0])
    diskK=disk[:,0]*disk[:,2]-disk[:,1]**2-1
    dg=dict(s=s,waist_closure_mean_tangent=d['closure'],gauss_annulus=float(np.max(abs(ann[:,0]*ann[:,2]-ann[:,1]**2-g.K[:,None]))),
          disk_exact_gauss_error=float(np.max(abs(diskK))),disk_codazzi_scaled=float(np.max(abs(cr))),
          physical_pole_spread=float(gc.norm(xl).max()),pole_cartesian_frame_spread=[float(gc.norm(ex).max()),float(gc.norm(ey).max())],
          true_gram=float(op.max()),three_gram=[float(abs(a).max()) for a in err],
          true_curvature=float(np.max(np.maximum(abs(k1),abs(k2)))),shape_curvature=float(intended.max()),
          sampled_full_reflected_normal_chord=float(1/np.max(chord)),positive_radius_min=float(p[positive].min()),
          meridian_t_where_worst_gram=float(t[np.unravel_index(np.argmax(op),op.shape)[0]]),
          independent_radial_vs_frame=float(gc.norm(V-fr).max()),second_jet_one_sided=joints,absolute_vs_recentered_radial=ordinary,
          three_shape_seam=np.max(abs(ann[0,:,-1]-disk[0,:,0]),axis=1).tolist())
    if s==0:
        ref=np.stack((p[:,None]*np.cos(g.u),p[:,None]*np.sin(g.u),np.broadcast_to(z[:,None],x.shape[:-1])),axis=-1)
        dg['source_X']=float(gc.norm(x-ref).max())
        uncal=forward(g,d,ann,disk,calibrated=False)[0][0]
        dg['source_X_unadjusted_midpoint']=float(gc.norm(uncal-ref).max())
    take=np.unique(np.r_[np.linspace(0,len(t)-1,11).round().astype(int),len(g.t)-1])
    return dg,np.stack((x[take],np.cross(e[take],fr[take])))


def choose_mode(path):
    if not path: return None
    source=json.loads(Path(path).read_text())
    for row in source['refined']:
        fit=row['root_refinement'][-1]
        if fit.get('root') is None or fit['analytic_max_meridian']>=B or fit['reference_radius_upper_sampled']>=1.175: continue
        return dict(h=row['h'],shelf=row['shelf'],degree=row['degree'],beta=fit['root'],
                    A=fit['sphere_A'],origin=digest(path))
    raise ValueError('no qualifying physical first-mode root in requested receipt')

def init_vector(g,waist,mode,previous):
    nf=g.free.shape[-1]; n=nf+len(POWERS)
    x=np.zeros((2,n)); origin={}
    if previous:
        record=json.loads(Path(previous).read_text())
        if record.get('initial_metric')!='straight .105 cylinder, .135 saddle, .002 flat and a longer beta(5,3) closing turn':
            raise ValueError('warm state belongs to another earlier cap solver')
        old=np.array(record['levels'][0]['scalar_controls']).reshape(2,2,9)
        for j in range(2):
            for h,ind in enumerate([0,3,5,7]): x[:,4*j+h]=.25/.3*old[:,j,ind]
        origin['old_even_scalar_warm_hash']=digest(previous)
    if mode:
        q1=-waist.c2*mode['A']/RHO**2
        x[0,nf]=np.clip(q1/3,-3,3); x[1,nf]=np.clip(q1-x[0,nf],-6.5,6.5)
        origin['unclipped_exact_first_mode_q1']=q1
    return np.clip(x.ravel(),-6.8,6.8),origin


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--geometry',choices=('long105','mode'),required=True)
    ap.add_argument('--mode-summary'); ap.add_argument('--previous-summary')
    ap.add_argument('--fit-evals',nargs=2,type=int,default=(8,10))
    ap.add_argument('--output',default='r938_free_polar_gauss.json')
    ap.add_argument('--state-dir',default='r938_free_polar_gauss_states')
    args=ap.parse_args()
    if args.geometry=='mode' and not args.mode_summary: ap.error('mode needs its actual science receipt')
    mode=choose_mode(args.mode_summary) if args.geometry=='mode' else None
    he.geometry('short-wide'); start=time.perf_counter_ns(); dest=Path(args.state_dir); dest.mkdir(parents=True,exist_ok=True)
    out=dict(geometry=args.geometry,fixed_material_mode=mode,source_sha256=digest(__file__),
             physical_clock='Poisson average in angle 2u of the original terminal marked curvature',
             reference_certificate=gc.reference_certificate() if mode is None else 'sampled source in original mode receipt',
             annulus='true belt through cone and original smooth shoulder to d=.55',
             disk='free regular complex real-coefficient fields, exact spherical Gauss',
             physical_curvature_design=B,train=TRAIN,levels=[])
    waist=Waist(); vec=None
    for level,(n,r) in enumerate(((49,45),(81,85),(129,155))):
        tic=time.perf_counter_ns(); prof=he.IntegratedProfile((384,500,720)[level])
        source=Source(prof,mode); g=Grid(source,n,r); g.diskbasis=disk_basis(g)
        g.full=tuple(np.concatenate((x,y[1:])) for x,y in zip(
              (g.t,g.p,g.z,g.pv,g.sy,g.form0[2]),
              (g.disk_time,g.disk_p,g.disk_z,np.cos(g.rd),np.sin(g.rd),np.ones_like(g.rd))))
        data={s:make_material(g,waist,s) for s in TIMES}
        info=dict(n=n,ann_rows=len(g.t),polar_rows=len(g.rd),times=[])
        if vec is None:
            seed,origin=init_vector(g,waist,mode,args.previous_summary); out['seed']=origin
            vec,info['fit']=fit(g,{s:data[s] for s in TRAIN},seed,args.fit_evals,args.output,dest,out,start)
        info['frozen_fields']=vec.tolist(); state=dict(u=g.u,t=g.full[0],frozen_fields=vec)
        for s,d in data.items():
            dg,rows=validate(g,d,s,vec); info['times'].append(dg)
            state['s'+str(round(s*1000))+'_rows_XN']=rows
        file=dest/f'free_polar_cap_n{n}.npz'; np.savez_compressed(file,**state)
        info['state_file']=dict(name=file.name,sha256=digest(file)); info['elapsed_ns']=time.perf_counter_ns()-tic
        out['levels'].append(info); out['elapsed_ns']=time.perf_counter_ns()-start; saddle.write_json(args.output,out)
        end=info['times'][-1]; ref=info['times'][0]
        print(json.dumps(dict(n=n,s0_gram=ref['true_gram'],s0_X=ref['source_X'],end={j:end[j] for j in
            ('gauss_annulus','disk_codazzi_scaled','three_shape_seam','physical_pole_spread',
             'pole_cartesian_frame_spread','true_gram','true_curvature','sampled_full_reflected_normal_chord')})),flush=True)


if __name__=='__main__':
    main()
