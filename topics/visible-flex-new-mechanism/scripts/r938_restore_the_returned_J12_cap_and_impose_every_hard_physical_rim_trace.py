"""Hard physical Fourier seams and a fixed-Dirichlet solve on the returned J12 disk."""
import argparse
import hashlib
import json
import os
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from numpy.polynomial import chebyshev as ch
from scipy.optimize import least_squares
from scipy.special import eval_jacobi
from r938_fit_the_full_J12_quartic_bridge_and_gnomonic_positive_disk import (
    Inlet, Meridian, Disk, clean, digest, dump, spectrum, development)


def coeff(raw, size):
    f=np.fft.rfft(raw,axis=0)/len(raw)
    f[1:]*=2
    if len(raw)%2==0:
        f[-1]*=.5
    return f[:size]


def disk_corrections(r,u,modes):
    rr,uu=np.meshgrid(r,u,indexing='ij')
    z=rr*np.exp(1j*uu)
    x,y=z.real,z.imag
    t=rr*rr
    w=np.sqrt(1+t)
    c,s=np.cos(uu),np.sin(uu)
    cols=[[],[],[]]
    for k,j in modes:
        # Re(z^k) P_j^(0,k)(2r²-1) times (1-r²) leaves Dirichlet data fixed.
        a=eval_jacobi(j,0,k,2*t-1)
        a1=(j+k+1)*eval_jacobi(j-1,1,k+1,2*t-1) if j else 0.
        a2=(j+k+1)*(j+k+2)*eval_jacobi(j-2,2,k+2,2*t-1) if j>=2 else 0.
        g=(1-t)*a; g1=(1-t)*a1-a; g2=(1-t)*a2-2*a1
        f=(z**k).real
        q=k*z**(k-1) if k else np.zeros_like(z)
        h=k*(k-1)*z**(k-2) if k>=2 else np.zeros_like(z)
        xx=(2*g1+4*x*x*g2)*f+4*x*g1*q.real+g*h.real
        yy=(2*g1+4*y*y*g2)*f-4*y*g1*q.imag-g*h.real
        xy=4*x*y*g2*f+2*g1*(y*q.real-x*q.imag)-g*h.imag
        # A single deterministic scale for all fit and held grids.
        scale=max(1,(k+2*j+2)**2*(j+1))
        for res, value in zip(cols, (w*(s*s*xx-2*s*c*xy+c*c*yy),
                    -w*w*(-s*c*xx+(c*c-s*s)*xy+s*c*yy),
                    w**3*(c*c*xx+2*s*c*xy+s*s*yy))):
            res.append(value/scale)
    return [np.stack(a,axis=-1) for a in cols]


class PositiveDisk:
    def __init__(self, old, h, cfg):
        self.old,self.h=old,h.copy()
        self.modes=[(2*k,j) for k in range(cfg['polar_modes']+1)
                    for j in range(cfg['polar_radial']+1) if k+j<=cfg['polar_total']]
        self.c=np.zeros(len(self.modes))
        self.log=[]
        self.cfg=cfg

    def evaluate(self,r,u):
        b=Disk(self.old,r,u).fields(self.h)
        t=disk_corrections(r,u,self.modes)
        return tuple(v+j@self.c for v,j in zip(b,t))

    def solve(self):
        nr,nu=self.cfg['disk_grid']
        r=(1-np.cos(np.linspace(0,np.pi,nr)))/2
        u=(np.arange(nu)+.25)*np.pi/nu
        base=Disk(self.old,r,u).fields(self.h)
        cols=disk_corrections(r,u,self.modes)
        for it in range(self.cfg['disk_iterations']+1):
            l,m,n=[v+j@self.c for v,j in zip(base,cols)]
            residual=l*n-m*m-1
            oldnorm=np.linalg.norm(residual)
            lo,hi=spectrum(l,m,n)
            self.log.append(dict(iteration=it,rms=np.sqrt(np.mean(residual**2)),peak=abs(residual).max(),
                                 min_eigen=lo.min(),max_eigen=hi.max()))
            if it==self.cfg['disk_iterations'] or oldnorm<1e-11:
                break
            if lo.min()<=0:
                raise ArithmeticError('returned disk is outside the sampled convex branch')
            jac=(n[...,None]*cols[0]+l[...,None]*cols[2]-2*m[...,None]*cols[1]).reshape(residual.size,-1)
            step=np.linalg.lstsq(jac,-residual.ravel(),rcond=1e-11)[0]
            for k in range(16):
                trial=self.c+step/2**k
                a,b,c=[v+j@trial for v,j in zip(base,cols)]
                if spectrum(a,b,c)[0].min()>self.cfg['disk_floor'] and np.linalg.norm(a*c-b*b-1)<oldnorm*(1-1e-13):
                    self.c=trial
                    break
            else:
                break


nodes,weights=np.polynomial.legendre.leggauss(40)


def integrate(fun,lo,hi):
    # Each output upper limit has an independent Gaussian panel. Bumps are integrated
    # only on their own support; no panel silently crosses an endpoint break.
    lo,hi=np.broadcast_arrays(lo,hi)
    return (hi-lo)/2*np.sum(weights*fun((lo+hi)[...,None]/2+(hi-lo)[...,None]*nodes/2),axis=-1)


def hermite(s):
    q=np.clip(s,0,1)
    one=1-q
    return ((1+4*q)*one**4, -20*q*one**3,
            q*one**4, (1-5*q)*one**3,
            q*q*one**4, 2*q*(1-3*q)*one**3)


class ReturnedModel:
    def __init__(self,inlet,old,z,polar,cfg):
        self.inlet,self.cfg,self.polar=inlet,cfg,polar
        self.mer=Meridian(inlet,old['bridge_length'])
        self.d=self.mer.d
        nb=old['radial_modes']*(old['angular_modes']+1)
        self.a=z[:nb].reshape(old['radial_modes'],-1)
        self.pctrl=z[-4:].copy()
        self.k=2*np.arange(129)
        self.inshape=np.stack([coeff(v[:256],129) for v in (inlet.l,inlet.m,inlet.n)])
        # Complete disk boundary, independent oversampling above twice its polynomial degree.
        rim=polar.evaluate(np.array([1.]),np.pi*np.arange(768)/768)
        self.outshape=np.stack([coeff(v[0],129) for v in rim])
        self.outshape[:,max(22,max(k+2*j+4 for k,j in polar.modes)):] = 0  # roundoff above maximal frequency
        self.nfree=cfg['free_radial']
        self.kfree=cfg['free_angular']
        self.nvar=self.nfree*(self.kfree+1)
        self.low=cfg['low_full_modes']
        self.hmin=[]
        self.free=[]
        self.moments=[]
        self.baselines=[]
        self.build()

    def metric(self,t):
        # Evaluate arrays in physical arclength from the saved inlet.
        return self.mer.fields(t/self.d,self.pctrl)

    def gp(self,t):
        p,v,acc=self.metric(t)
        return v/p,(p*acc-v*v)/p**2

    def H(self,t,k):
        p,v,acc=self.metric(t)
        return (k*k+p*acc-v*v)/p**2

    def oldn(self,t,j):
        x=t/self.d
        p,v,a=self.mer.fields(x,np.zeros(4))
        p0,v0,a0=self.mer.fields(np.array(0.),np.zeros(4))
        ref=-a/np.sqrt(1-v*v) if not j else 0.
        ref0=-a0/np.sqrt(1-v0*v0) if not j else 0.
        matter=ref+(1-x)**3*(self.inshape[2,j]-ref0)
        if j<self.a.shape[1]:
            matter=matter+x*ch.chebval(2*x-1,self.a[:,j])
        return matter

    def build(self):
        # At low frequencies the old n and old B are recovered on one accurately
        # integrated 129-point Chebyshev basis, without fitting their fields again.
        x=(1-np.cos(np.linspace(0,np.pi,129)))/2
        t=x*self.d
        p0,pt=self.inlet.p,self.metric(np.array(self.d))[0]
        g0=self.inlet.v/self.inlet.p
        gt=self.gp(np.array(self.d))[0]
        for j,k in enumerate(self.k):
            a,b,c=self.inshape[:,j]; A,B,C=self.outshape[:,j]
            if not k:
                self.meanbase=(a,b,c,A,B,C)
                continue
            iK=1j*k
            iB=p0*p0*b; eB=pt*pt*B
            iD=p0*a-g0*iB/iK; eD=pt*A-gt*eB/iK
            origin=(iB,iK*p0*c,iD)
            target=(eB,iK*pt*C,eD)
            if j<=self.low:
                # Stable forward Chebyshev transform at Lobatto nodes (ordered -1 to 1).
                from scipy.fft import dct
                pn=self.metric(t)[0]*self.oldn(t,j)
                co=dct(pn[::-1],type=1)/(len(t)-1)
                co[[0,-1]]*=.5
                prim=ch.chebint(co,lbnd=-1,scl=self.d/2)*iK
                prim[0]+=iB
                def oldB(s):
                    return ch.chebval(2*s/self.d-1,prim)
                xb=eB-oldB(self.d)
                xd=(iK*pt*C-iK*pt*self.oldn(np.array(self.d),j))*self.d
                def rawB(s):
                    h=hermite(1-s/self.d)
                    return oldB(s)+xb*h[0]-xd*h[2]
                # A positive weighted normalizer also works if H changes sign.
                def pulse(s):
                    y=s/self.d
                    return y*y*(1-y)**2*self.H(s,k)
                nom=integrate(lambda s:self.H(s,k)*pulse(s),0.,self.d)
                correction=((eD-iD)*k/1j-integrate(lambda s:self.H(s,k)*rawB(s),0.,self.d))/nom
                self.baselines.append((j,origin,target,prim.copy(),xb,xd,nom,correction))
            else:
                width=min(.36*self.d,self.cfg['layer_scale']/k)
                # Two endpoint Hermite layers extinguish both high angular traces in
                # the middle. The bounded B'/(ik) avoids a k² extension of raw n.
                ends=[]
                for side,(bb,bd,dd) in enumerate((origin,target)):
                    ar,br=(0.,width) if not side else (self.d-width,self.d)
                    sign=1 if not side else -1
                    def raw(s):
                        h=hermite((s if not side else self.d-s)/width)
                        return bb*h[0]+sign*width*bd*h[2]
                    def pf(s):
                        return hermite((s if not side else self.d-s)/width)[4]
                    mom=integrate(lambda s:self.H(s,k)*pf(s),ar,br)
                    want=(-dd if not side else dd)*k/1j
                    cc=(want-integrate(lambda s:self.H(s,k)*raw(s),ar,br))/mom
                    ends.append((bb,bd,cc))
                self.hmin.append((j,width,ends,iD))
            if j<=self.kfree:
                # B variations themselves vanish with first derivative at both ends.
                def phi(s):
                    y=s/self.d
                    return y*y*(1-y)**2
                def hp(s):
                    return self.H(s,k)
                den=integrate(lambda s:phi(s)*hp(s)**2,0.,self.d)
                norms=[]
                for ir in range(self.nfree):
                    def pr(s):
                        return ch.chebval(2*s/self.d-1,[0]*ir+[1])
                    norms.append(integrate(lambda s:hp(s)*phi(s)*pr(s),0.,self.d)/den)
                self.free.append((j,np.array(norms)))

    def spectral_fields(self,t):
        t=np.asarray(t)
        nt=len(t)
        p,v,acc=self.metric(t)
        g=v/p
        zeros=lambda: np.zeros((nt,len(self.k)),complex)
        lc,mc,nc=zeros(),zeros(),zeros()
        response=[]
        a,b,c,A,B,C=self.meanbase
        pt,vt,_=self.metric(np.array(self.d))
        p0=self.inlet.p
        def h0(s):
            return hermite(1-s/self.d)[0]
        def ann(s):
            xx=s/self.d
            return xx**2*(1-xx)**2
        def nmean(s):
            return self.oldn(s,0)+(C-self.oldn(np.array(self.d),0))*h0(s)
        def mf(s):
            return self.metric(s)[1]*ann(s)
        den=integrate(lambda s:self.metric(s)[1]*mf(s),0.,self.d)
        cm=(pt*A-p0*a-integrate(lambda s:self.metric(s)[1]*nmean(s),0.,self.d))/den
        def nm(s):
            return nmean(s)+cm*mf(s)
        nc[:,0]=nm(t)
        mc[:,0]=p0**2*b/p**2
        lc[:,0]=(p0*a+integrate(lambda s:self.metric(s)[1]*nm(s),np.zeros(nt),t))/p
        for ir in range(self.nfree):
            def ph(s):
                return ann(s)*ch.chebval(2*s/self.d-1,[0]*ir+[1])
            eta=integrate(lambda s:self.metric(s)[1]*ph(s),0.,self.d)/den
            def nf(s):
                return ph(s)-eta*mf(s)
            response.append((0,integrate(lambda s:self.metric(s)[1]*nf(s),0.,t)/p,np.zeros(nt),nf(t)))
        for j,origin,target,prim,xb,xd,nom,correction in self.baselines:
            k=self.k[j];iK=1j*k
            def totals(s,deriv=False):
                y=s/self.d;h=hermite(1-y)
                H=self.H(s,k)
                phi=ann(s)
                if not deriv:
                    return ch.chebval(2*y-1,prim)+xb*h[0]-xd*h[2]+correction*phi*H
                Hp=self.H(s+1.e-24j,k).imag/1.e-24
                phip=2*y*(1-y)*(1-2*y)/self.d
                return (ch.chebval(2*y-1,ch.chebder(prim))*2/self.d
                    +(-xb*h[1]+xd*h[3])/self.d+correction*(phip*H+phi*Hp))
            bt=totals(t)
            mc[:,j]=bt/p**2
            nc[:,j]=totals(t,True)/(iK*p)
            integral=integrate(lambda s:self.H(s,k)*totals(s),0.,t)
            lc[:,j]=(origin[2]+1j/k*integral+g*bt/iK)/p
        for j,width,ends,iD in self.hmin:
            k=self.k[j];iK=1j*k
            bt=np.zeros(nt,complex);db=bt.copy();inte=bt.copy()
            for side,(bb,bd,cc) in enumerate(ends):
                sign=1 if not side else -1
                def local(s,deriv=False):
                    h=hermite((s if not side else self.d-s)/width)
                    if not deriv:
                        return bb*h[0]+sign*width*bd*h[2]+cc*h[4]
                    return sign*(bb*h[1]+sign*width*bd*h[3]+cc*h[5])/width
                bt+=local(t);db+=local(t,True)
                start=0. if not side else self.d-width
                stop=width if not side else self.d
                inte+=integrate(lambda s:self.H(s,k)*local(s),start,np.clip(t,start,stop))
            mc[:,j]=bt/p**2
            nc[:,j]=db/(iK*p)
            lc[:,j]=(iD+1j/k*inte+g*bt/iK)/p
        for j,norms in self.free:
            k=self.k[j];iK=1j*k
            for ir,eta in enumerate(norms):
                co=[0]*ir+[1]
                def bf(s,deriv=False):
                    y=s/self.d
                    P=ch.chebval(2*y-1,co)
                    H=self.H(s,k)
                    if not deriv:
                        return -1j*ann(s)*(P-eta*H)
                    hp=self.H(s+1.e-24j,k).imag/1.e-24
                    pp=ch.chebval(2*y-1,ch.chebder(co))*2/self.d
                    ap=2*y*(1-y)*(1-2*y)/self.d
                    return -1j*(ap*(P-eta*H)+ann(s)*(pp-eta*hp))
                bt=bf(t)
                integ=integrate(lambda s:self.H(s,k)*bf(s),0.,t)
                response.append((j,(1j/k*integ+g*bt/iK)/p,bt/p**2,bf(t,True)/(iK*p)))
        return (lc,mc,nc),response


class Read:
    def __init__(self,model,x,u,with_columns):
        self.model=model;self.x=np.asarray(x);self.u=np.asarray(u)
        self.t=self.x*model.d
        self.p,self.v,self.acc=model.metric(self.t)
        self.cc,self.response=model.spectral_fields(self.t)
        self.ph=np.exp(1j*np.outer(model.k,u))
        self.bases=[(c@self.ph).real for c in self.cc]
        self.cols=None
        if with_columns:
            self.cols=[np.stack([(r[i][:,None]*self.ph[r[0]][None,:]).real
                                 for r in self.response],axis=-1) for i in (1,2,3)]

    def fields(self,v):
        if self.cols is not None:
            return [b+c@v for b,c in zip(self.bases,self.cols)]
        cc=[a.copy() for a in self.cc]
        for a,(j,l,m,n) in zip(v,self.response):
            for c,d in zip(cc,(l,m,n)):
                c[:,j]+=a*d
        return [(c@self.ph).real for c in cc]

    def rows(self,z,jac=False):
        l,m,n=self.fields(z)
        lo,hi=spectrum(l,m,n)
        det=l*n-m*m+self.acc[:,None]/self.p[:,None]
        w=self.model.cfg['shape_guard_weight']
        targ=self.model.cfg['shape_target']
        if not jac:
            return np.concatenate([det.ravel(),w*np.maximum(hi-targ,0).ravel(),
                       w*np.maximum(-lo-targ,0).ravel()])/np.sqrt(det.size)
        dl,dm,dn=self.cols
        dh=(dl+dn)/2
        dd=(((l-n)/4)[...,None]*(dl-dn)+m[...,None]*dm)/((hi-lo)/2)[...,None]
        return np.concatenate([(n[...,None]*dl+l[...,None]*dn-2*m[...,None]*dm).reshape(det.size,-1),
                   (w*(hi>targ)[...,None]*(dh+dd)).reshape(det.size,-1),
                   (-w*(lo<-targ)[...,None]*(dh-dd)).reshape(det.size,-1)])/np.sqrt(det.size)


def values(read,z):
    l,m,n=read.fields(z);model=read.model
    d=model.polar.evaluate(np.array([1.]),read.u)
    err=l*n-m*m+read.acc[:,None]/read.p[:,None]
    j=np.unravel_index(abs(err).argmax(),err.shape)
    lo,hi=spectrum(l,m,n)
    area=[]
    for idx in (0,-1):
        ang=read.u
        # The caller uses a whole or half period; complete the vector period by symmetry.
        half=abs((ang[1]-ang[0])*len(ang)-np.pi)<1e-10
        er=np.column_stack((np.cos(ang),np.sin(ang)))
        et=np.column_stack((-np.sin(ang),np.cos(ang)))
        du=read.p[idx]*(l[idx,:,None]*et+read.v[idx]*m[idx,:,None]*er)
        if half:
            du=np.r_[du,-du]
        fk=np.fft.fft(du,axis=0);freq=np.fft.fftfreq(len(du))*len(du)
        fk[0]=0;fk[1:]/=(1j*freq[1:])[:,None]
        f=np.fft.ifft(fk,axis=0).real
        area.append(np.pi*np.mean(f[:,0]*du[:,1]-f[:,1]*du[:,0])+np.pi*read.v[idx]**2)
    return dict(gauss_peak=abs(err[j]),gauss_rms=np.sqrt(np.mean(err**2)),
        worst_Gauss_at=[model.inlet.t+read.t[j[0]],read.u[j[1]]],
        max_principal=max(abs(lo).max(),abs(hi).max()),
        inlet_errors=[abs(v[0]-(c@read.ph).real).max() for v,c in zip((l,m,n),model.inshape)],
        seam_errors=[abs(v[-1]-w[0]).max() for v,w in zip((l,m,n),d)],
        area_quantity_in_out=area,
        constant_B_mismatch=abs(model.inlet.p**2*model.inshape[1,0]
                                 -read.p[-1]**2*model.outshape[1,0]))


class DevelopInput:
    def __init__(self,model,read,r):
        self.mer=model.mer;self.inlet=model.inlet;self.b=read
        self.disk=SimpleNamespace(r=r)
        self.model=model
    def raw(self,z):
        l,m,n=self.b.fields(z)
        return dict(p=self.b.p,v=self.b.v,acc=self.b.acc,l=l,m=m,n=n),self.model.polar.evaluate(self.disk.r,self.b.u)


def grid(n):
    return (1-np.cos(np.linspace(0,np.pi,n)))/2

def support_read(path,kmax):
    with np.load(path,allow_pickle=False) as f:
        x=f['position'];N=-f['frame'][:,:,:,2];time_axis=f['coord']
        dot=np.sum(x*N,axis=-1)
        p=f['p'];u=f['u']
        nr=len(x)-1  # a scattered putative pole has no regular polar tangent chart
        xt=np.gradient(x,time_axis,axis=0,edge_order=2)[:nr]
        modes=np.fft.fftfreq(len(u))*len(u)
        xu=np.fft.ifft(1j*modes[None,:,None]*np.fft.fft(x[:nr],axis=1),axis=1).real
        jac=np.cross(xu,xt)
        size=np.linalg.norm(jac,axis=-1)
        normalized=size/p[:nr,None]
        regular=normalized>1e-5
        normal=jac/np.maximum(size[...,None],1e-300)
        agreement=np.sum(normal*N[:nr],axis=-1)
        physical_dot=np.sum(x[:nr]*normal,axis=-1)
        maxrad=np.linalg.norm(x,axis=-1).max()
        spacing=max(1,x.reshape(-1,3).shape[0]//1000)
        cloud=x.reshape(-1,3)[::spacing]
        cloud=np.r_[cloud,cloud*np.array([1.,1.,-1.])]
        from scipy.spatial.distance import pdist
        ds=pdist(cloud).max()
        return dict(sampled_min_X_dot_transport_outward_N=dot.min(),
                    sampled_min_X_dot_position_cross_normal=(physical_dot[regular].min() if regular.any() else None),
                    min_cross_vs_transport_normal_dot=(agreement[regular].min() if regular.any() else None),
                    reversed_regular_position_normals=int((regular & (agreement<0)).sum()),
                    excluded_small_relative_area=int((~regular).sum()), position_normal_threshold=1e-5,
                    position_relative_area_extrema=[normalized.min(),normalized.max()],
                    worst_support_label=[float(time_axis[np.unravel_index(dot.argmin(),dot.shape)[0]]),
                                         float(f['u'][np.unravel_index(dot.argmin(),dot.shape)[1]])],
                    sampled_max_abs_kappa=kmax,sampled_local_radius=1/kmax,
                    selected_actual_pair_diameter=ds,twice_max_sampled_origin_radius=2*maxrad,
                    local_radius_over_selected_pair_D=1/(kmax*ds),
                    spherical_support_budget_read=min(dot.min(),1/kmax),
                    scope='Trial path-dependent upper and reflected lower point clouds. Without a single regular embedded sphere, uniform support, curvature and an upper bound for its true D, these quantities give no reach bound.')


def main():
    parser=argparse.ArgumentParser()
    for a in ('config','original-config','inlet','state','parent-summary','out'):
        parser.add_argument('--'+a,type=Path,required=True)
    parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    o=parser.parse_args();o.out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns()
    cfg=json.loads(o.config.read_bytes())
    old=json.loads(o.original_config.read_bytes())
    report=dict(status='started',source_sha256=digest(Path(__file__)),config_sha256=digest(o.config),
        old_fits_repeated=0,old_shoulder_solves=0,history=[])
    def save():
        report['science_ns']=time.perf_counter_ns()-start
        dump(o.out/'summary.json',report)
    def ckpt(name,**arrays):
        temp=o.out/(name+'.npz')
        np.savez_compressed(temp,model_signature=sig,source_sha256=report['source_sha256'],**arrays)
        return dict(file=temp.name,bytes=temp.stat().st_size,sha256=digest(temp))
    try:
        parent=json.loads(o.parent_summary.read_bytes())
        if any([digest(o.original_config)!=parent['config_sha256'],digest(o.state)!=parent['final_state']['sha256'],
                digest(o.inlet)!=parent['parent_npz_sha256'],digest(o.parent_summary)!=cfg['parent_summary_sha256']]):
            raise ValueError('parent state, original model or original material mismatch')
        with np.load(o.state,allow_pickle=False) as f:
            z=f['coefficients'].copy()
            if str(f['signature'])!=parent['signature'] or str(f['source_sha256'])!=parent['source_sha256']:
                raise ValueError('wrong parent coefficient identities')
        model_keys=('polar_modes','polar_radial','polar_total','low_full_modes','free_radial','free_angular','layer_scale')
        model_spec=json.dumps({k:cfg[k] for k in model_keys},sort_keys=True)
        sig=hashlib.sha256((digest(o.state)+digest(o.inlet)+model_spec).encode()).hexdigest()
        nb=old['radial_modes']*(old['angular_modes']+1)
        disk=PositiveDisk(old,z[nb:-4],cfg)
        inlet=Inlet(o.inlet,parent['parent_npz_sha256'])
        resumed=None
        if o.resume:
            if not o.resume_sha256 or digest(o.resume)!=o.resume_sha256:
                raise ValueError('uncertified resume identity')
            with np.load(o.resume,allow_pickle=False) as f:
                if str(f['model_signature'])!=sig or str(f['source_sha256'])!=report['source_sha256']:
                    raise ValueError('resume belongs to another numerical problem')
                disk.c=f['disk_c'].copy()
                resumed=f['null_coefficients'].copy()
        else:
            disk.solve()
        report['disk_iterations']=disk.log
        report['disk_state']=ckpt('dirichlet-disk',disk_c=disk.c,parent_coefficients=z,
                                  null_coefficients=np.zeros(cfg['free_radial']*(1+cfg['free_angular'])))
        save()
        r=grid(cfg['disk_checked'][0]);uu=(np.arange(cfg['disk_checked'][1])+.5)*np.pi/cfg['disk_checked'][1]
        l,m,n=disk.evaluate(r,uu);de=l*n-m*m-1;lo,hi=spectrum(l,m,n)
        report['independent_disk']=dict(relative_MA_max=abs(de).max(),relative_MA_rms=np.sqrt(np.mean(de**2)),
            sampled_min_principal=lo.min(),sampled_max_principal=hi.max(),
            boundary_rms=np.sqrt(np.mean(de[-1]**2)),boundary_max=abs(de[-1]).max(),
            fixed_original_Dirichlet_trace='exact polynomial factor 1-r^2',
            polar_control_count=len(disk.c))
        print('GLOBAL_HARD_DISK',json.dumps(clean(report['independent_disk'])),flush=True)
        model=ReturnedModel(inlet,old,z,disk,cfg)
        nr,na=cfg['fit_grid'];x=grid(nr);u=(np.arange(na)+.25)*np.pi/na
        fit=Read(model,x,u,True)
        initial=np.zeros(model.nvar) if resumed is None else resumed
        if initial.shape!=(model.nvar,) or not np.isfinite(initial).all():
            raise ValueError('bad bridge restart')
        report['source_parents']=dict(inlet=digest(o.inlet),old_coefficients=digest(o.state),old_config=digest(o.original_config),
            old_summary=digest(o.parent_summary),original_profile_controls=z[-4:].tolist())
        report['hard_initial']=values(fit,initial)
        report['hard_initial_state']=ckpt('hard-initial',disk_c=disk.c,null_coefficients=initial,parent_coefficients=z)
        save()
        print('GLOBAL_HARD_PROJECTION',json.dumps(clean(report['hard_initial'])),flush=True)
        rng=np.random.default_rng(44931)
        v=rng.normal(size=model.nvar);v/=np.linalg.norm(v)
        trial=initial+1e-5*rng.normal(size=len(initial));e=1e-5
        jv=fit.rows(trial,True)@v
        fd=(fit.rows(trial+e*v)-fit.rows(trial-e*v))/(2*e)
        report['jacobian_test']=np.linalg.norm(fd-jv)/max(1,np.linalg.norm(jv))
        if report['jacobian_test']>2e-6:
            raise ArithmeticError('nullspace Jacobian check failed')
        def callback(x):
            report['history'].append(float(np.linalg.norm(fit.rows(x))))
            if len(report['history'])%4==0 or len(report['history'])==1:
                report['last_state']=ckpt('hard-last',disk_c=disk.c,null_coefficients=x,parent_coefficients=z)
                save()
        # Dense analytic columns keep every finite constrained direction visible to TRF.
        result=least_squares(fit.rows,initial,jac=lambda x:fit.rows(x,True),bounds=(-cfg['bound'],cfg['bound']),
            x_scale='jac',method='trf',tr_solver='exact',max_nfev=cfg['bridge_evals'],callback=callback,
            ftol=3e-9,gtol=3e-9,xtol=3e-9)
        best=result.x
        report.update(nfev=int(result.nfev),njev=int(result.njev),termination=result.message,fit=values(fit,best),
            final_state=ckpt('hard-final',disk_c=disk.c,null_coefficients=best,parent_coefficients=z))
        save()
        del fit
        nr,na=cfg['held_grid']
        held=Read(model,grid(nr),(np.arange(na)+.5)*np.pi/na,False)
        report['held']=values(held,best)
        lh,mh,nh=held.fields(best)
        report['held_fields']=ckpt('hard-held-fields',t=inlet.t+held.t,u=held.u,l=lh,m=mh,n=nh,
            p=held.p,v=held.v,acc=held.acc,disk_r=r,disk_u=uu,disk_l=l,disk_m=m,disk_n=n,
            disk_c=disk.c,null_coefficients=best)
        # A separate complete 2pi period with genuine shifted labels for the spatial check.
        pr,pa,pd=cfg['spatial_grid']
        full=Read(model,grid(pr),2*np.pi*(np.arange(pa)+.5)/pa,False)
        report['physical']=development(DevelopInput(model,full,np.linspace(0,1,pd)),best,o.out)
        geom=o.out/'registered-development.npz'
        report['world_snapshot']=dict(name=geom.name,bytes=geom.stat().st_size,sha256=digest(geom))
        report['physical_support']=support_read(geom,max(report['held']['max_principal'],abs(lo).max(),abs(hi).max()))
        report['status']='completed hard physical seam, fixed Dirichlet disk and finite whole-domain diagnostics'
        report['scope']='This step keeps the complete returned common meridian and disk Dirichlet trace fixed. The Fourier seam targets the archived finite native inlet. Convexity, curvature, Gauss, position and full ordinary support readings are sampled; no smooth closure or reach conclusion follows.'
        save()
        print('GLOBAL_HARD_RETURN',json.dumps(clean(report),allow_nan=False,separators=(',',':')),flush=True)
    except Exception as ex:
        report.update(status='failed with earlier checkpoints preserved',error=repr(ex));save();raise


if __name__=='__main__':
    main()
