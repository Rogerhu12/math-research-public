"""Use the returned full JL bridge as data for a quartic Cauchy collar and a free whole bridge."""
import argparse
import hashlib
import json
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq
from scipy.sparse.linalg import LinearOperator, lsmr

from r938_fit_the_full_J12_quartic_bridge_and_gnomonic_positive_disk import (
    Inlet, clean, digest, dump, spectrum, development)
from r938_restore_the_returned_J12_cap_and_impose_every_hard_physical_rim_trace import (
    PositiveDisk, ReturnedModel, coeff, grid, support_read)


def slide(t, a, b, order=0):
    """One through a and zero after b; four derivatives agree at both knots."""
    x=np.asarray((t-a)/(b-a))
    y=np.where(x.real<=0,0,np.where(x.real>=1,1,x))
    if order==0:
        return 1-y**5*(126+y*(-420+y*(540+y*(-315+70*y))))
    if order==1:
        return -630*y**4*(1-y)**4/(b-a)
    return -2520*y**3*(1-y)**3*(1-2*y)/(b-a)**2


def waves(c, n, shift=0.):
    """Re sum c_j exp(2 i j u). Never identifies the last retained mode with Nyquist."""
    c=np.asarray(c); j=np.arange(c.shape[-1])
    if 2*j[-1]>=n:
        raise ValueError('Fourier evaluation grid does not resolve all modes')
    z=.5*n*c*np.exp(2j*np.pi*shift*j/n)
    z[...,0]=n*c[...,0].real
    return np.fft.irfft(z,n=n,axis=-1)


def old_coeffs(model, z, t):
    c,res=model.spectral_fields(t)
    cc=[a.copy() for a in c]
    for val,(j,l,m,n) in zip(z,res):
        for a,v in zip(cc,(l,m,n)):
            a[:,j]+=val*v
    return cc


class Metric:
    def __init__(self, parent, cut, join):
        self.parent=parent; self.cut=cut; self.join=join
        self.t0=parent.inlet.t

    def __call__(self,t):
        t=np.asarray(t)
        s=self.t0+t
        f,fp,fpp=self.parent.metric(t)
        a=1+s**4/64-f
        b=s**3/16-fp
        c=3*s*s/16-fpp
        h=slide(t,self.cut,self.join)
        hp=slide(t,self.cut,self.join,1)
        hpp=slide(t,self.cut,self.join,2)
        return f+h*a,fp+h*b+hp*a,fpp+h*c+2*hp*b+hpp*a


def spectrum_report(t, fields, metric, u):
    l,m,n=fields; p,v,acc=metric(t)
    e=l*n-m*m+acc[:,None]/p[:,None]
    i,j=np.unravel_index(abs(e).argmax(),e.shape)
    z=np.fft.rfft(e,axis=-1)/e.shape[-1]
    energy=np.abs(z)**2
    energy[:,1:]*=2
    if e.shape[-1]%2==0:
        energy[:,-1]*=.5
    groups={}
    for lo,hi in [(0,0),(1,5),(6,21),(22,25),(26,55),(56,100),(101,128),(129,192),(193,10**6)]:
        band=energy[:,lo:hi+1].sum(axis=1)
        groups[f'{lo}:{hi}']=[float(np.sqrt(band.mean())),float(np.sqrt(band[i]))]
    radial=[]
    for a,b in [(0,.003),(.003,.012),(.012,.03),(.03,.08),(.08,.18),(.18,.4),(.4,.8),(.8,3.)]:
        ix=np.flatnonzero((t>=a)&(t<b))
        if len(ix):
            ii,jj=np.unravel_index(abs(e[ix]).argmax(),e[ix].shape)
            radial.append([a,b,float(np.sqrt(np.mean(e[ix]**2))),float(abs(e[ix[ii],jj])),
                           float(t[ix[ii]]),float(u[jj])])
    # At a frozen two-form the best unconstrained common additive K removes the angular
    # mean. This is a diagnostic only: changing p also changes Codazzi and its primitives.
    shape=l*n-m*m
    return dict(gauss_rms=np.sqrt(np.mean(e**2)),gauss_peak=abs(e[i,j]),worst=[t[i],u[j]],
        radius_regions=radial,fft_rms_and_at_worst_radius=groups,
        common_offset_relaxed_rms=np.sqrt(np.mean((shape-shape.mean(axis=1)[:,None])**2)),
        radial_fixed_form_curvature_range=[shape.mean(axis=1).min(),shape.mean(axis=1).max()],
        max_principal=float(max(np.max(abs(x)) for x in spectrum(l,m,n))))


def cauchy(metric, raw, t, j, nu, rtol):
    """Projected physical angular PDE. Pad the nonlinear quotients before truncation."""
    k=2*np.arange(j+1)
    init=np.zeros((3,j+1),complex)
    init[:,:raw.shape[1]]=raw
    l0,m0,n0=waves(init,nu)
    p0,_,a0=metric(np.array(0.))
    r0=l0*n0-m0*m0+a0/p0
    if l0.min()<=.01:
        raise ValueError('angular round inlet has no positive first principal component')
    def deriv(c):
        return waves(c*(1j*k),nu)
    def read(tt, lm):
        l,m=waves(lm,nu)
        if l.min()<=.006:
            raise ArithmeticError('Cauchy angular field lost its noncharacteristic component')
        p,v,acc=metric(np.array(tt))
        n=(m*m-acc/p+r0*slide(np.array(tt),0.,min(.0015,t[-1]/5)))/l
        return l,m,n,p,v
    def rhs(tt,y):
        lm=y.reshape(2,-1)
        l,m,n,p,v=read(tt,lm)
        nc=coeff(n,j+1)
        return np.stack((coeff((deriv(lm[1])+v*(n-l))/p,j+1),
                         coeff((deriv(nc)-2*v*m)/p,j+1))).ravel()
    sol=solve_ivp(rhs,(0.,float(t[-1])),init[:2].ravel(),method='DOP853',
        t_eval=t,atol=rtol*.03,rtol=rtol,max_step=t[-1]/48)
    if not sol.success or sol.y.shape[-1]!=len(t):
        raise ArithmeticError('incomplete short Cauchy evolution: '+sol.message)
    ans=np.empty((3,len(t),j+1),complex)
    for it,(tt,y) in enumerate(zip(t,sol.y.T)):
        lm=y.reshape(2,-1)
        l,m,n,p,v=read(tt,lm)
        ans[:,it]=[lm[0],lm[1],coeff(n,j+1)]
    physical=[waves(v,nu) for v in ans]
    return ans,dict(nfev=sol.nfev,retained_last_half_frequency=j,angular_evaluation=nu,
        inherited_initial_gauss=float(np.max(abs(r0))),min_ell=float(physical[0].min()),
        min_p_second=float(np.min(metric(t)[2])),
        field=spectrum_report(t,physical,metric,np.pi*np.arange(nu)/nu))


def cubic(knots, y, dy):
    return CubicHermiteSpline(knots,y,dy,axis=0)


def localized(t, a, b):
    t=np.asarray(t); x=(t-a)/(b-a)
    y=np.clip(x.real,0,1)
    return y**3*(1-y)**3,3*y**2*(1-y)**2*(1-2*y)/(b-a)


class Data:
    def __init__(self,old,hard,metric,j,cfg,cauchy_t,collar):
        self.parent=old; self.metric=metric; self.j=j;self.cfg=cfg
        self.inlet=old.inlet;self.d=old.d; self.collar=cfg['collar']; self.k=2*np.arange(j+1)
        self.k[0]=1   # formulas for nonzero modes only; the mean has separate equations below
        self.cauchy_t=cauchy_t; self.knots=np.unique(np.r_[cauchy_t,
            np.linspace(self.collar,self.d,cfg['baseline_radial']),self.d*grid(97),
            cfg['blend_end'],cfg['metric_join'],*[v for _,w,_,_ in old.hmin for v in (w,self.d-w)]])
        t=self.knots; pc,vc,_=metric(t)
        po,_,_=old.metric(t); nc=j+1
        raw=old_coeffs(old,hard,t)
        l,m,n=[np.pad(v,((0,0),(0,nc-v.shape[1]))) for v in raw]
        # Existing n and m are the true parent finite field, reweighted to the new p.
        bb=po[:,None]**2*m
        db=1j*self.k[None,:]*po[:,None]*n
        bb[:,0]=n[:,0]
        # A spline approximation of the parent mean only; every terminal mean trace
        # and its complete Codazzi moment will be imposed again.
        db[:,0]=np.gradient(n[:,0].real,t,edge_order=2)
        pm=metric(cauchy_t)[0]
        bc=pm[:,None]**2*collar[1]
        dc=1j*self.k[None,:]*pm[:,None]*collar[2]
        bc[:,0]=collar[2,:,0]
        dc[:,0]=np.gradient(bc[:,0].real,cauchy_t,edge_order=2)
        f=cubic(cauchy_t,bc,dc)
        cl=np.minimum(t,self.collar)
        # Beyond the genuine new Cauchy prefix, continue its last B jet by an exponentially tapered affine function only
        # through a compact transition. Both value and first derivative are blended.
        dt=(t-cl)[:,None]
        rate=.13*self.k[None,:]; rate[:,0]=0
        q=f(cl); qp=f(cl,1)
        amp=qp+rate*q
        decay=np.exp(-rate*dt)
        color=decay*(q+amp*dt)
        slope=decay*(qp-rate*amp*dt)
        w=slide(t,self.collar,cfg['blend_end'])[:,None]
        wt=slide(t,self.collar,cfg['blend_end'],1)[:,None]
        b=(1-w)*bb+w*color
        db=(1-w)*db+w*slope+wt*(color-bb)
        self.base=cubic(t,b,db)
        # Shape traces include the full finite Fourier inlet and full polynomial disk.
        self.left=np.pad(old.inshape,((0,0),(0,nc-old.inshape.shape[-1])))
        self.right=np.pad(old.outshape,((0,0),(0,nc-old.outshape.shape[-1])))
        self.measured_ends=[np.max(abs(b[-1,1:]-(po[-1]**2*self.right[1,1:]))),
                             np.max(abs(b[0,1:]-(po[0]**2*self.left[1,1:])))]
        self.free_knots=np.unique(np.r_[self.collar,self.collar+(.2-self.collar)*grid(cfg['inner_free_knots']),
                                        .2+(self.d-.2)*grid(cfg['outer_free_knots'])])
        # Interpolate only the internal values and slopes; the two ends have zero 1-jet.
        nk=len(self.free_knots)
        vals=np.zeros((nk,2*nk-4));der=np.zeros_like(vals)
        vals[1:-1,:nk-2]=np.eye(nk-2)
        slope_scale=2/(self.free_knots[2:]-self.free_knots[:-2])
        der[1:-1,nk-2:]=np.diag(slope_scale)
        self.free=cubic(self.free_knots,vals,der)
        self.nd=vals.shape[1]
        self.breaks=np.unique(np.r_[self.knots,self.free_knots,cfg['pulse_start']])
        self.qx,self.qw=leggauss(cfg['gauss_order'])

    def pieces(self,s):
        p,v,acc=self.metric(s)
        gp=(p*acc-v*v)/p**2
        H=self.k[None,:]**2/p[:,None]**2+gp[:,None]
        # Compute exact analytic directional derivative away from the C4 joining knots.
        jv=1.e-24j;pp,vv,aa=self.metric(s+jv)
        hp=((self.k[None,:]**2+pp[:,None]*aa[:,None]-vv[:,None]**2)/pp[:,None]**2).imag/1.e-24
        h,dh=localized(s,self.cfg['pulse_start'],self.d)
        pulse=h[:,None]*H/(1+self.k[None,:]**2)
        dpulse=(dh[:,None]*H+h[:,None]*hp)/(1+self.k[None,:]**2)
        H[:,0]=v; pulse[:,0]=h*v; dpulse[:,0]=dh*v+h*acc
        b=self.base(s);db=self.base(s,1)
        q=self.free(np.maximum(s,self.collar))
        dq=self.free(np.maximum(s,self.collar),1)
        return p,v,acc,H,pulse,dpulse,b,db,q,dq

    def sampled(self,t,with_cols):
        t=np.asarray(t)
        edge=np.unique(np.r_[self.breaks,t]); ix=np.searchsorted(edge,t)
        wide=np.diff(edge)
        qq=(edge[1:]+edge[:-1])[:,None]/2+wide[:,None]*self.qx/2
        weights=wide[:,None]*self.qw/2
        def primitive(a):
            a=a.reshape((len(wide),len(self.qx))+a.shape[1:])
            weight=weights[(slice(None),slice(None))+(None,)*(a.ndim-2)]
            y=(a*weight).sum(axis=1)
            return np.concatenate([np.zeros_like(y[:1]),np.cumsum(y,axis=0)])
        pq,vq,_,Hq,pulseq,_,bq,_,fq,_=self.pieces(qq.ravel())
        prog=primitive(Hq*bq);pun=primitive(Hq*pulseq)
        p,v,acc,H,pulse,dpulse,b,db,q,dq=self.pieces(t)
        den=pun[-1]
        if np.min(den)<=1e-12:
            raise ArithmeticError('vanishing signed-Codazzi moment corrector')
        p0,v0,_=self.metric(np.array(0.));pt,vt,_=self.metric(np.array(self.d))
        la,ma,na=self.left;lb,mb,nb=self.right
        d0=p0*la-v0*p0*ma/(1j*self.k)
        dt=pt*lb-vt*pt*mb/(1j*self.k)
        target=(dt-d0)*self.k/1j
        target[0]=pt*lb[0]-p0*la[0]
        add=(target-prog[-1])/den
        b=b+pulse*add;db=db+dpulse*add
        inte=prog[ix]+pun[ix]*add
        l=(d0+1j/self.k*inte+v[:,None]/p[:,None]*b/(1j*self.k))/p[:,None]
        m=b/p[:,None]**2;n=db/(1j*self.k*p[:,None])
        l[:,0]=(p0*la[0]+inte[:,0])/p
        m[:,0]=p0**2*ma[0]/p**2;n[:,0]=b[:,0]
        if not with_cols:
            return (l,m,n),None
        # H_k splits into k²/p² + g'; only three radial primitive matrices are required.
        f0=primitive(vq[:,None]*fq)
        f1=primitive(fq/pq[:,None]**2)
        hf=(Hq[:,1]-self.k[1]**2/pq**2)
        f2=primitive(hf[:,None]*fq)
        norm=(self.k[:,None]**2*f1[-1]+f2[-1]);norm[0]=f0[-1]
        norm=norm/den[:,None]
        bdir=q[:,None,:]-pulse[:,:,None]*norm
        dbdir=dq[:,None,:]-dpulse[:,:,None]*norm
        idir=self.k[None,:,None]**2*f1[ix,None,:]+f2[ix,None,:]
        idir[:,0,:]=f0[ix,:];idir-=pun[ix,:,None]*norm
        dl=(idir-v[:,None,None]/p[:,None,None]*bdir)/(p[:,None,None]*self.k[None,:,None])
        dm=bdir/p[:,None,None]**2
        dn=-dbdir/(p[:,None,None]*self.k[None,:,None])
        dl[:,0,:]=idir[:,0,:]/p[:,None]
        dm[:,0,:]=0;dn[:,0,:]=bdir[:,0,:]
        return (l,m,n),(dl,dm,dn)

class View:
    def __init__(self,data,t,count,shift,cols=True):
        self.data=data;self.t=np.asarray(t);self.count=count;self.shift=shift
        self.u=(np.arange(count)+shift)*np.pi/count
        self.base,self.cols=data.sampled(t,cols)
        self.ph=np.exp(2j*np.pi*shift*np.arange(data.j+1)/count)
        self.p,self.v,self.acc=data.metric(t)

    def fields(self,x,scaled=False):
        if scaled:
            x=x*self.scale
        v=[]
        for q,b,phase in zip(self.cols,self.base,[1,-1j,1]):
            v.append(waves(b+phase*np.einsum('tja,ja->tj',q,x),self.count,self.shift))
        return v

    def change(self,x):
        return [waves(phase*np.einsum('tja,ja->tj',q,x),self.count,self.shift)
                for q,phase in zip(self.cols,[1,-1j,1])]

    def transpose(self,ys):
        out=0
        for y,q,phase in zip(ys,self.cols,[1,-1j,1]):
            # Re sum c_j e^(2iju) uses no extra factor two in its real transpose.
            qy=(np.fft.rfft(y,axis=-1)[:,:self.data.j+1]
                *np.conj(self.ph[None,:]*phase)).real
            out=out+np.einsum('tja,tj->ja',q,qy)
        return out

    def raw(self,fields,target,w):
        l,m,n=fields
        lo,hi=spectrum(l,m,n)
        e=l*n-m*m+self.acc[:,None]/self.p[:,None]
        return np.stack((e,w*np.maximum(hi-target,0),w*np.maximum(-lo-target,0)))

    def alignment(self,x,target,guard):
        f=self.fields(x)
        r=self.raw(f,target,guard)
        l,m,n=f;half=np.hypot((l-n)/2,m)
        sa=np.divide((l-n)/4,half,out=np.zeros_like(l),where=half>1e-12)
        sb=np.divide(m,half,out=np.zeros_like(l),where=half>1e-12)
        lo,hi=spectrum(l,m,n)
        maskhi=guard*(hi>target);masklo=-guard*(lo<-target)
        J=np.array([[n,-2*m,l],
            [maskhi*(.5+sa),maskhi*sb,maskhi*(.5-sa)],
            [masklo*(.5-sa),-masklo*sb,masklo*(.5+sa)]])
        factor=(1+np.minimum(3,abs(r[0])))**.5
        factor/=np.sqrt(r[0].size)
        def mat(z):
            ds=self.change(z.reshape(x.shape)*self.scale)
            return (np.einsum('abtu,btu->atu',J,ds)*factor).ravel()
        def adj(y):
            z=np.einsum('abtu,atu->btu',J,y.reshape(r.shape)*factor)
            return (self.transpose(z)*self.scale).ravel()
        jac=LinearOperator((r.size,x.size),matvec=mat,rmatvec=adj,dtype=float)
        return jac,r*factor,factor


def radial_nodes(d,cut,join,n,gh=False):
    """Independent radii in every region. Exact seams are always included."""
    pieces=[]
    for a,b,count in [(0,cut,15),(cut,join,28),(join,d,n)]:
        if gh:
            ar=(1-np.cos(np.pi*(np.arange(count)+.5)/count))/2
            pieces.append(a+(b-a)*ar)
        else:
            pieces.append(a+(b-a)*grid(count))
    return np.unique(np.r_[0,cut,join,d,*pieces])


def run(o,report,push,checkpoint):
    c=json.loads(o.config.read_bytes()); old=json.loads(o.old_config.read_bytes())
    hc=json.loads(o.hard_config.read_bytes());ret=json.loads(o.hard_summary.read_bytes())
    table={'hard_summary':o.hard_summary,'hard_final':o.hard_final,'hard_held':o.hard_held,
           'inlet':o.inlet,'old_config':o.old_config,'hard_config':o.hard_config}
    for name,path in table.items():
        if digest(path)!=c['input_sha256'][name]:
            raise ValueError('unexpected input: '+name)
    if (ret['source_sha256']!=c['hard_source_sha256'] or
            ret['held_fields']['sha256']!=digest(o.hard_held) or ret['final_state']['sha256']!=digest(o.hard_final) or
            ret['config_sha256']!=digest(o.hard_config) or ret['source_parents']['inlet']!=digest(o.inlet) or
            ret['source_parents']['old_config']!=digest(o.old_config)):
        raise ValueError('raw official hard-cap identities disagree')
    with np.load(o.hard_final,allow_pickle=False) as f:
        z=f['parent_coefficients'].copy();zc=f['null_coefficients'].copy()
        diskc=f['disk_c'].copy(); signature=str(f['model_signature'])
        if str(f['source_sha256'])!=ret['source_sha256']:
            raise ValueError('hard coefficient parent differed')
    inlet=Inlet(o.inlet,digest(o.inlet))
    nb=old['radial_modes']*(old['angular_modes']+1)
    disk=PositiveDisk(old,z[nb:-4],hc);disk.c=diskc
    parent=ReturnedModel(inlet,old,z,disk,hc)
    metric=Metric(parent,c['collar'],c['metric_join'])
    with np.load(o.hard_held,allow_pickle=False) as f:
        if str(f['model_signature'])!=signature or not np.array_equal(f['null_coefficients'],zc):
            raise ValueError('held fields and actual hard coefficients differ')
        t=f['t']-inlet.t;u=f['u']
        ell,em,en=(f[s] for s in ('l','m','n'))
        report['parent_unchanged_held']=spectrum_report(t,[ell,em,en],parent.metric,u)
        diskmax=max(np.max(abs(v)) for v in spectrum(f['disk_l'],f['disk_m'],f['disk_n']))
    test=np.linspace(0.,c['metric_join'],201)
    p,v,a=parent.metric(test); crosses=np.flatnonzero(a[1:]*a[:-1]<=0)
    report['common_profiles']=dict(saved_controls=parent.pctrl,
            old_third_at_rim=parent.metric(np.array(1e-24j))[2].imag/1e-24,
            new_third_at_rim=3*inlet.t/8,
            old_first_type_change=float(brentq(lambda s:parent.metric(np.array(s))[2],
                  test[crosses[0]],test[crosses[0]+1])) if len(crosses) else None,
            new_quartic_prefix=c['collar'],same_old_profile_after=c['metric_join'],
            trial_max_delta_p=float(np.max(abs(metric(test)[0]-p))),
            trial_min_p=float(np.min(metric(np.linspace(0,parent.d,1025))[0])))
    push('input',report['common_profiles'])
    ct=np.linspace(0,c['collar'],c['collar_radial'])
    fields,diag=cauchy(metric,parent.inshape,ct,c['fine_modes'],c['fine_angles'],c['fine_rtol'])
    low,d0=cauchy(metric,parent.inshape,ct,c['coarse_modes'],c['coarse_angles'],c['coarse_rtol'])
    nu=c['fine_angles']
    l0,m0,n0=waves(parent.inshape,nu)
    k0=2*np.arange(parent.inshape.shape[-1])
    du=waves(parent.inshape*(1j*k0[None,:]),nu)
    pp,vv,aa=metric(np.array(0.))
    lk=(du[1]+vv*(n0-l0))/pp
    mk=(du[2]-2*vv*m0)/pp
    kp=-3*inlet.t/(8*pp)+aa*vv/pp**2
    nk=(2*m0*mk+kp-n0*lk)/l0
    data_modes=c['fine_modes']+1
    bpp=(1j*2*np.arange(data_modes))*coeff(vv*n0+pp*nk,data_modes)
    report['analytic_inlet_target']=dict(noncharacteristic_min=l0.min(),Kprime=kp,
        normal_t_range=[nk.min(),nk.max()],outer_B_second_amplitude=np.max(abs(bpp[22:])),
        fine_first_secant_normal_t_error=np.max(abs(waves((fields[2,1]-fields[2,0])/(ct[1]-ct[0]),nu)-nk)),
        scope='The reference uses the complete finite inlet and first differential Gauss law; the semidiscrete RHS is angularly projected.')
    report['cauchy_pair']=dict(coarse=d0,fine=diag,
        physical_two_resolution_max=[np.max(abs(waves(a,nu)-waves(b,nu))) for a,b in zip(fields,low)],
        end_original_t=inlet.t+c['collar'])
    report['cauchy_state']=checkpoint('actual-cauchy-collar',t=ct,l=fields[0],m=fields[1],n=fields[2])
    push('collar',report['cauchy_pair'])
    data=Data(parent,zc,metric,c['fine_modes'],c,ct,fields)
    shape=(data.j+1,data.nd)
    sig=hashlib.sha256((signature+digest(o.config)+digest(o.hard_final)).encode()).hexdigest()
    x=np.zeros(shape)
    if o.resume:
        if digest(o.resume)!=o.resume_sha256:
            raise ValueError('wrong resumed state')
        with np.load(o.resume,allow_pickle=False) as f:
            if str(f['signature'])!=sig or f['x'].shape!=x.shape:
                raise ValueError('resume from different whole bridge')
            x=f['x'].copy()
    tr=radial_nodes(data.d,c['collar'],c['blend_end'],c['fit_radial'])
    fit=View(data,tr,c['fit_angles'],.25)
    # Geometric column scaling approximates the change in the complete tensor, not just B.
    norm=np.sqrt(sum((q*q).mean(axis=0) for q in fit.cols))
    fit.scale=1/np.maximum(norm,.015)
    f=fit.fields(x);report['initial_new_bridge']=spectrum_report(tr,f,metric,fit.u)
    report['bridge_controls']=dict(shape=shape,free=int(x.size),free_radii=data.free_knots,
        retained_angular_physical_max=int(2*data.j),angles=len(fit.u),
        cubic_primitives='complete B and integral HB, scalar mean n and integral v*n',
        base_endpoint_value_errors=data.measured_ends)
    report['new_initial_state']=checkpoint('new-complete-bridge-initial',x=x,signature=sig)
    push('bridge-initial',report['initial_new_bridge'])
    target,guard=c['curvature_target'],c['curvature_weight']
    rng=np.random.default_rng(5319)
    op,rr,fac=fit.alignment(x,target,guard)
    xx=rng.standard_normal(x.size);xx/=np.linalg.norm(xx)
    y=rng.standard_normal(rr.size);y/=np.linalg.norm(y)
    fd=(fit.raw(fit.fields(x+1e-6*fit.scale*xx.reshape(shape)),target,guard)-
        fit.raw(fit.fields(x-1e-6*fit.scale*xx.reshape(shape)),target,guard))*fac/(2e-6)
    ja=op@xx
    report['jacobian_checks']=dict(dot=abs(y@ja-xx@op.rmatvec(y)),
        centered_relative=np.linalg.norm(ja-fd.ravel())/max(1e-12,np.linalg.norm(ja)))
    if max(report['jacobian_checks'].values())>2e-5:
        raise ArithmeticError('matrix-free whole-bridge Jacobian failed')
    report['steps']=[]
    for it in range(c['gn_steps']):
        op,r,w=fit.alignment(x,target,guard)
        res=lsmr(op,-r.ravel(),damp=c['damping'],maxiter=c['lsmr_steps'],
                 atol=3e-7,btol=3e-7)
        dx=res[0].reshape(shape)*fit.scale
        actual=None
        for trial in range(9):
            h=2.**(-trial);candidate=x+h*dx
            rnew=fit.raw(fit.fields(candidate),target,guard)*w
            if np.linalg.norm(rnew)<np.linalg.norm(r)*(1-1e-7):
                actual=dict(fraction=h,weighted_before=np.linalg.norm(r),weighted_after=np.linalg.norm(rnew))
                x=candidate
                break
        row=dict(it=it,lsmr_iterations=res[2],lsmr_flag=res[1],actual=actual)
        report['steps'].append(row)
        report['last_state']=checkpoint('whole-bridge-step-'+str(it),x=x,signature=sig,
            knots=data.knots,coef=data.base.c,common_knots=data.free_knots)
        push('step',row)
        if actual is None:
            break
    tf=radial_nodes(data.d,c['collar'],c['blend_end'],c['held_radial'],True)
    hold=View(data,tf,c['held_angles'],.5)
    f=hold.fields(x)
    check=spectrum_report(tf,f,metric,hold.u)
    end=[waves(a,c['held_angles'],.5) for a in (data.left,data.right)]
    check['true_finite_inlet_3seam']=[float(np.max(abs(a[0]-b))) for a,b in zip(f,end[0])]
    check['true_finite_polar_3seam']=[float(np.max(abs(a[-1]-b))) for a,b in zip(f,end[1])]
    check['endpoint_Gauss_peak']=[float(np.max(abs(f[0][i]*f[2][i]-f[1][i]**2+
                                     hold.acc[i]/hold.p[i]))) for i in [0,-1]]
    report['held']=check
    report['held_field_state']=checkpoint('whole-bridge-fine-fields',x=x,signature=sig,t=tf+inlet.t,u=hold.u,
        l=f[0],m=f[1],n=f[2],p=hold.p,v=hold.v,acc=hold.acc)
    report['final_state']=checkpoint('whole-bridge-final',x=x,signature=sig,base_knots=data.knots,
        base_coef=data.base.c,free_knots=data.free_knots,left=data.left,right=data.right,
        disk_c=diskc,pctrl=parent.pctrl,source_parent=signature)
    push('held',check)
    # Reconstruct the complete physical world from one genuine initial pose, twice around the half-period.
    nr,na,nd=c['physical_grid']
    times=radial_nodes(data.d,c['collar'],c['blend_end'],nr)
    wv=View(data,times,na//2,.5);wf=[np.tile(a,(1,2)) for a in wv.fields(x)]
    uf=2*np.pi*(np.arange(na)+.5)/na;rpol=np.linspace(0,1,nd)
    b=dict(p=wv.p,v=wv.v,acc=wv.acc,l=wf[0],m=wf[1],n=wf[2])
    prob=SimpleNamespace(b=SimpleNamespace(u=uf,x=times/data.d),mer=SimpleNamespace(d=data.d),
        disk=SimpleNamespace(r=rpol),inlet=inlet,raw=lambda z:(b,disk.evaluate(rpol,uf)))
    report['development']=development(prob,x,o.out)
    path=o.out/'registered-development.npz'
    report['world_state']=dict(file=path.name,bytes=path.stat().st_size,sha256=digest(path))
    report['physical_support']=support_read(path,max(diskmax,check['max_principal']))
    report['status']='completed changed common metric collar and whole angular bridge; see held residuals'
    report['scope']='All nonlinear fields and developments are finite readings. The short Cauchy evolution and new bridge do not transfer a certified immersion, closed image, whole-metric error or reach.'


def main():
    ap=argparse.ArgumentParser()
    for a in ['config','old-config','hard-config','hard-summary','hard-final','hard-held','inlet','out']:
        ap.add_argument('--'+a,type=Path,required=True)
    ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    o=ap.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns()
    report=dict(status='started',source_sha256=digest(Path(__file__)),config_sha256=digest(o.config),
        old_33_fit_repeated=0,old_24_fit_repeated=0,old_shoulder_repeated=0,old_disk_newton_repeated=0)
    def push(name,row):
        report['science_ns']=time.perf_counter_ns()-start
        dump(o.out/'summary.json',report)
        print('GLOBAL_CAUCHY_STAGE',name,json.dumps(clean(row),separators=(',',':'),allow_nan=False),flush=True)
    def checkpoint(name,**kwargs):
        p=o.out/(name+'.npz')
        np.savez_compressed(p,**kwargs)
        return dict(file=p.name,bytes=p.stat().st_size,sha256=digest(p))
    try:
        run(o,report,push,checkpoint)
        push('completed',report['physical_support'])
        print('GLOBAL_CAUCHY_RETURN',json.dumps(clean(report),separators=(',',':'),allow_nan=False),flush=True)
    except Exception as e:
        report.update(status='failed; earlier actual checkpoints retained',error=repr(e))
        push('error',repr(e));raise


if __name__=='__main__':
    main()
