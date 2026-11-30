"""A finite-Fourier Codazzi extension that carries the registered positive Darboux axis through the same whole shell."""
from functools import lru_cache
from pathlib import Path
from unittest.mock import patch
import hashlib
import json

import numpy as np
from scipy.interpolate import BSpline
import r938_integrated_polar_codazzi_with_two_endpoint_moments as single
import r938_periodic_darboux_whole_first_bridge_and_physical_six as frames
from r938_registered_darboux_shooting_and_true_enneper_frames import sinc_family as near_sinc
from r938_registered_darboux_shooting_and_true_enneper_frames import L,EPS,gram_radius,Model as PositiveModel
from r938_refine_real_positive_darboux_ray_and_relative_pose import inputs as positive_inputs
from r938_periodic_darboux_whole_first_bridge_and_physical_six import hard_state

VERSION='R938-full-circle-Codazzi-lift-of-the-selected-physical-ray-and-both-open-hard-collars-v1'
ANGLE=np.pi/2
M=4
FREQ=2*M
LABELS=[('axis_profile',t,j) for t in ('k','omega','angular') for j in range(8)]
LABELS += [('off_axis',j,n,f) for j in range(2) for n in range(1,4) for f in ('cos','sin')]
BAND=.055


def full_sinc(z,n):
    z=np.asarray(z)
    if np.any(z<0) or not np.isfinite(z).all():raise ArithmeticError('invalid physical screw angle')
    a=np.empty_like(z);b=np.empty_like(z);small=z<=.25
    a[small],b[small]=near_sinc(z[small],n)
    zz=z[~small];t=np.sqrt(zz);f=np.sin(t)/t;g=2*np.sin(t/2)**2/zz
    if n==1:a[~small]=f;b[~small]=(np.cos(t)-f)/(2*zz)
    elif n==2:a[~small]=g;b[~small]=(f-2*g)/(2*zz)
    elif n==3:
        j=(1-f)/zz;a[~small]=j;b[~small]=(g-3*j)/(2*zz)
    else:raise ValueError('unknown screw coefficient')
    return a,b


def knots(n):
    return np.r_[np.zeros(4),np.linspace(0.,1.,n-2)[1:-1],np.ones(4)]


def turn(t):
    u=np.clip(t,0.,1.);active=(t>0)&(t<1)
    return (u**4*(35.+u*(-84.+u*(70.-20.*u))),
            140*u**3*(1-u)**3*active,420*u*u*(1-u)**2*(1-2*u)*active)


def window(s):
    a,x,xx=turn((s-EPS)/BAND);b,y,yy=turn((L-s-EPS)/BAND)
    return (a*b,(x*b-a*y)/BAND,(xx*b-2*x*y+a*yy)/BAND**2)


def profiles(s,n):
    v=BSpline(knots(n),np.eye(n),3);u=s/L;h,d,j=window(s)
    return np.stack((h[:,None]*v(u),d[:,None]*v(u)+h[:,None]*v(u,1)/L,
            j[:,None]*v(u)+2*d[:,None]*v(u,1)/L+h[:,None]*v(u,2)/L**2))


@lru_cache(maxsize=1)
def anchor():
    datum=json.loads(Path('selected-actual-ray.json').read_bytes())
    q=np.asarray(datum['q'],dtype='<f8')
    if q.shape!=(32,) or hashlib.sha256(q.tobytes()).hexdigest()!=datum['q_sha']:raise ValueError('different positive ray')
    s=np.unique(np.r_[np.linspace(0.,L,151),EPS,2*EPS,EPS+BAND,L-EPS-BAND,L-2*EPS,L-EPS])
    tab=single.table(tuple(s));idx=np.searchsorted(tab.nodes,s)
    v=np.exp(1j*np.arange(single.FREQ+1)*ANGLE);v[1:]*=2
    base=np.einsum('bsn,n->sb',tab.values[:,:,:,0][:,idx,:],v).real
    if base.shape!=(len(s),3):raise ValueError('material samples must precede the three axial components')
    target=np.stack(PositiveModel.coefficients(positive_inputs(s,16,knots(16)),q)[:3],axis=1)
    P=profiles(s,22)[0];w=np.sqrt(np.gradient(s))
    coef,_,rank,_=np.linalg.lstsq(w[:,None]*P,(target-base)*w[:,None],rcond=1.e-11)
    if rank!=P.shape[1] or not np.isfinite(coef).all():raise ArithmeticError('failed smooth axial source fit')
    fit=P@coef+base
    return coef,dict(q_sha=datum['q_sha'],source=datum['source'],rank=int(rank),
                  maximum_axial_curvature_reconstruction_error=np.max(abs(fit-target),axis=0).tolist())


def variations(s):
    a,b=profiles(s,22),profiles(s,8);coef,_=anchor()
    v=np.zeros((3,3,len(s),37))
    for t,scale in enumerate((.35,.11,.045)):
        v[t,:,:,0]=a@coef[:,t]
        v[t,:,:,1+8*t:1+8*(t+1)]=scale*b
    return v


def fourier():
    n=96;phi=np.arange(n)*2*np.pi/n;y=phi-ANGLE;u=M*y
    van=3-4*np.cos(u)+np.cos(2*u)
    h=[np.ones(n),np.sin(u)/M,(1-np.cos(u))/M**2,van,np.sin(2*u)-2*np.sin(u)]
    off=[(1-np.cos(y))**2*fn(j*y) for j in (1,2,3) for fn in (np.cos,np.sin)]
    return np.fft.rfft(np.array(h+off),axis=1)[:,:FREQ+1]/n


class Transfer:
    def __init__(self,edges):
        centers=(edges[:-1]+edges[1:])/2;s=self.nodes=np.unique(np.r_[edges,centers])
        gauss,w=np.polynomial.legendre.leggauss(12);half=np.diff(s)/2
        pts=s[:-1,None]+half[:,None]*(1+gauss);weights=half[:,None]*w
        p=pts.ravel();ds=weights.ravel();D,U,DD,_=gram_radius(p);dn,un,jj,_=gram_radius(s)
        Hs=np.r_[np.cumsum(np.sum(weights/np.square(D.reshape(pts.shape)),axis=1)[::-1])[::-1],0.]
        sub=(s[1:,None]-pts)/2;fine=pts[:,:,None]+sub[:,:,None]*(1+gauss)
        df=gram_radius(fine.ravel())[0].reshape(fine.shape)
        hp=(Hs[1:,None]+sub*np.sum(w/(df*df),axis=2)).ravel()
        def radial(x,d,u,j,h):
            jets=variations(x)
            k,ks=jets[0,:2];o,os=jets[1,:2];a,as_,ass=jets[2]
            dd,uu,aa=d[:,None],u[:,None],j[:,None]
            V=uu*(a-k)+dd*as_
            B=[k,2*uu*o+dd*os,2*uu*V+dd*(aa*(a-k)+uu*(2*as_-ks)+dd*ass)]
            def clip(v):return turn(v)[0]
            win=clip((x-.09)/.12)*clip((L-.09-x)/.12)
            basis=np.column_stack((d,u,d*h))
            narrow=profiles(x,8)[0][:,[2,5]]
            return B,basis,win,narrow
        B,F,win,ng=radial(p,D,U,DD,hp);Bn,Fn,wn,ngn=radial(s,dn,un,jj,Hs)
        mat=(F.T*(ds*win))@F
        sigma=np.linalg.svd(mat,compute_uv=False)
        if sigma[-1]<=1.e-11 or not np.isfinite(sigma).all():raise ArithmeticError('three radial moment rows unresolved')
        right=np.array([0.,1.,1/(4*M*M)])
        dual=np.linalg.solve(mat,right);zero=np.linalg.solve(mat,(F.T*ds)@ng)
        uc=-(ds*U)@(B[0]+B[2]/M**2)/3
        us=(2/(3*M))*(ds*(U-M*M*D*hp))@B[1]
        basis=fourier()
        def total(raw,forms,wt,narrow):
            W=wt*(forms@dual);v=np.stack(raw+[W[:,None]*uc,W[:,None]*us],axis=1)
            spec=np.einsum('shc,hn->snc',v,basis[:5],optimize=True)
            other=narrow-wt[:,None]*(forms@zero)
            for j in range(2):
                for m in range(6):spec[:,:,25+6*j+m]+=.45*other[:,j,None]*basis[5+m]
            return spec
        t=total(B,F,win,ng);tn=total(Bn,Fn,wn,ngn)
        n=np.arange(FREQ+1);sh=(len(s)-1,len(w),FREQ+1,37)
        def cum(v):
            vals=np.einsum('gq,gqnc->gnc',weights,v.reshape(sh),optimize=True)
            return np.concatenate([np.zeros_like(vals[:1]),np.cumsum(vals,axis=0)])
        di=cum(D[:,None,None]*t)
        dj=cum((U[:,None]-n[None,:]**2*(D*hp)[:,None])[:,:,None]*t)
        om=1j*n[None,:,None]*di/dn[:,None,None]**2
        ac=(dj+n[None,:,None]**2*Hs[:,None,None]*di)/dn[:,None,None]
        self.values=np.stack((tn,om,ac))
        # The original complete two-hard-collar Codazzi base is retained without any of its free modes.
        base=single.table(tuple(edges))
        if not np.array_equal(base.nodes,s):raise ValueError('incompatible angular integration labels')
        self.values[:,:,:single.FREQ+1,0]+=base.values[:,:,:,0]
        ax=np.exp(1j*n*ANGLE);ax[1:]*=2
        dif=np.einsum('bsnc,n->bsc',np.stack((tn,om,ac)),ax).real-variations(s)[:,0]
        closure=[np.max(abs(om[-1])),np.max(abs(ac[-1]))]
        self.details=dict(anchor=anchor()[1],three_moment_singular_values=sigma.tolist(),
              dual_debit=float(np.max(abs(mat@dual-right))),axis_lift_max=np.max(abs(dif),axis=(1,2)).tolist(),
              endpoint_moments=base.details,terminal_perturbation_by_kind=np.array(closure).tolist(),
              complete_original_hard_collars=True,actual_metric='R924',full_g_verified=False)
        if not np.isfinite(self.values).all():raise ArithmeticError('nonfinite Fourier transport')
        if max(closure)>1.e-4:raise ArithmeticError('terminal curvature moment numerical debt: '+str(closure))


@lru_cache(maxsize=5)
def transfer(edges):return Transfer(np.asarray(edges))


class Model(single.Model):
    def __init__(self,n,m,nr,na,sign):
        self.n,self.m,self.sign=n,m,sign
        # Splitting at all source knots keeps the quadrature and the two physical meshes on one field.
        e=np.sort(np.r_[np.linspace(0,L,nr+1),EPS,2*EPS,.018,.05,EPS+.065,EPS+BAND,.09,.21,
                    L-.21,L-.09,L-EPS-BAND,L-EPS-.065,L-.05,L-.018,L-2*EPS,L-EPS,knots(22)*L,knots(8)*L])
        self.edges=e[np.r_[True,np.diff(e)>1.e-13]];self.ds=np.diff(self.edges);self.s=self.edges[:-1]+self.ds/2
        self.phi=2*np.pi*np.arange(na)/na;self.meta={key:gram_radius(x) for key,x in (('edge',self.edges),('center',self.s))}
        self.p0,self.f0=hard_state(0.,self.phi,False);self.p1,self.f1=hard_state(L,self.phi,True)
        self.hard={}
        for i,(a,b) in enumerate(zip(self.edges[:-1],self.edges[1:],strict=True)):
            if a<L-EPS and b>EPS:continue
            side=a>=L-EPS;p,f=hard_state(a,self.phi,side);q,g=hard_state(b,self.phi,side)
            ft=f.transpose(0,2,1);self.hard[i]=(ft@g,np.einsum('aij,aj->ai',ft,q-p))
        self.table=transfer(tuple(self.edges))
        self.vec=np.exp(1j*np.outer(np.arange(FREQ+1),self.phi));self.vec[1:]*=2
        self.index={key:np.searchsorted(self.table.nodes,x) for key,x in (('center',self.s),('edge',self.edges))}


    def meridians(self,q):
        with patch.object(frames,'sinc_family',full_sinc):
            return super().meridians(q)


class Atlas(single.Atlas):
    def __init__(self,q,sign=1,nr=36,na=40):
        with patch.object(single,'Model',Model):
            super().__init__(q,sign,nr,na)
        f=self.raw['raw_frame']
        self.info['raw_rotation_orthogonality_debit']=float(np.max(abs(f.swapaxes(-1,-2)@f-np.eye(3))))
        if not np.isfinite(f).all() or self.info['raw_rotation_orthogonality_debit']>1.e-9:
            raise ArithmeticError('registered screw step lost its orthogonal physical frame')

    def derivative(self,direction):
        with patch.object(single,'sinc_family',full_sinc):
            return super().derivative(direction)


class World(single.World):
    def cached(self,q):
        key=np.asarray(q,dtype='<f8').tobytes()
        if key in self.cache:
            self.cache.move_to_end(key);return self.cache[key]
        result=Atlas(q);self.cache[key]=result
        if len(self.cache)>40:self.cache.popitem(last=False)
        return result
    def material(self,t,p,a,shape=(),values=(),direction=(),da=0.,certification=None):
        if list(shape[:36])!=LABELS:raise ValueError('unknown fixed-ray variations')
        return super().material(t,p,a,single.LABELS+list(shape[36:]),values,direction,da,certification)


class Candidate(single.Candidate):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs);old=self.world
        self.world=World.__new__(World);self.world.__dict__.update(vars(old))
        self.names=LABELS+self.names[36:];self.port_id=[VERSION,anchor()[1]['q_sha'],self.port_id,self.names]
    def pack(self,q,old_a,old_b):
        v=super().pack(q,old_a,old_b);v[338:374]=0.;return v
