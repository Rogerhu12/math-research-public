"""Actual R805 seed and analytic Cartesian basis two-jets on both periods."""
from functools import lru_cache
import numpy as np
import jax
jax.config.update("jax_enable_x64", True)
import jax.numpy as j
import r803_wide_dent_closed_track_torus as ref
import r805_halfturn_cauchy_torus as head
from r740_rolled_disk_seed import rule

P = ref.period(24)
A = ref.A
PI = np.pi
Q = np.array([1., -1., -1.])


@lru_cache(maxsize=1)
def head_table_kernel():
    n, w = map(j.asarray, rule(24))
    def point(v, alpha, number):
        f = lambda u: j.stack(head.head_corrections(u, alpha, number, n, w))
        return j.stack([f(v), jax.jacfwd(f)(v), jax.jacfwd(jax.jacfwd(f))(v)])
    return tuple(jax.jit(jax.vmap(lambda v, a, k=k: point(v,a,k),
                                 in_axes=(0,None))) for k in (0,1))


@lru_cache(maxsize=512)
def end_words(number, phase, amplitude, vwords):
    v = np.frombuffer(vwords, dtype="<f8")
    size = 64
    vals = []
    for begin in range(0, len(v), size):
        block = v[begin:begin+size]
        padded = np.pad(block,(0,size-len(block)),mode="edge")
        vals.append(np.asarray(head_table_kernel()[number](
            padded, amplitude*(1. if number == 0 else -.8)*np.sin(phase)**2))[:len(block)])
    return np.concatenate(vals)


@lru_cache(maxsize=384)
def frame_words(phase, swords):
    s = np.frombuffer(swords, dtype="<f8")
    base = ref.chart_jet(s, np.zeros_like(s), phase, 24)
    f,fs,_,fss,_,fvv = np.moveaxis(base,1,0)
    n = -fvv/A
    speed = np.linalg.norm(fs,axis=1)
    along = fs/speed[:,None]
    return (f - A*n,n,along,(speed-1.)/A,np.sum(fss*along,axis=1)/A)


def seed(s, v, phase, amplitude=.0003):
    s,v = np.broadcast_arrays(np.asarray(s,float),np.asarray(v,float))
    shape=s.shape
    us,si=np.unique(s.ravel(),return_inverse=True)
    uv,vi=np.unique(v.ravel(),return_inverse=True)
    center,n,along,k,ks=frame_words(float(phase),us.astype("<f8").tobytes())
    center,n,along,k,ks=(x[si] for x in (center,n,along,k,ks))
    c,sv=np.cos(v.ravel())[:,None],np.sin(v.ravel())[:,None]
    up=np.array([0.,0.,1.]);rad=c*n+sv*up;lam=1.+A*k[:,None]*c
    base=np.stack([center+A*rad,lam*along,A*(-sv*n+c*up),
                   A*ks[:,None]*c*along-lam*k[:,None]*n,
                   -A*k[:,None]*sv*along,-A*rad],axis=1)
    if phase == 0. or amplitude == 0.:
        return base.reshape(shape+(6,3))
    for number in (0,1):
        d=(s.ravel()-number*P/2.+P/2.)%P-P/2.
        use=np.flatnonzero(np.abs(d)<head.COLLAR)
        if len(use)==0:continue
        d=d[use];vsub,ix=np.unique(v.ravel()[use],return_inverse=True)
        # J has axes point, angular derivative, longitudinal Taylor coefficient, world.
        words=end_words(number,float(phase),float(amplitude),vsub.astype("<f8").tobytes())[ix]
        x=2*np.abs(d)/head.COLLAR-1.
        cut,p,pp=ref.ramp(x)
        # ramp() supplies derivative wrt its clipped polynomial coordinate;
        # exact zeros at either outside endpoint make it the clipped derivative too.
        w=1.-cut
        ws=-p*2*np.sign(d)/head.COLLAR
        wss=-pp*(2/head.COLLAR)**2
        def combine(z,ang,der):
            f=z[:,ang,0]+d[:,None]*z[:,ang,1]+.5*d[:,None]**2*z[:,ang,2]
            if der==0:return w[:,None]*f
            fp=z[:,ang,1]+d[:,None]*z[:,ang,2]
            if der==1:return ws[:,None]*f+w[:,None]*fp
            return wss[:,None]*f+2.*ws[:,None]*fp+w[:,None]*z[:,ang,2]
        for jj,(av,sd) in enumerate(((0,0),(0,1),(1,0),(0,2),(1,1),(2,0))):
            base[use,jj]+=combine(words,av,sd)
    return base.reshape(shape+(6,3))


def keys(ns,nv,family):
    bands=(0,1) if family=="localized-connection" else (0,)
    return [(m,k,sm,sk,l) for l in bands for m in range(ns+1)
            for k in range(nv+1) for sm in range(1+(m>0)) for sk in range(1+(k>0))]


def freedoms(axes, family):
    parity=np.array([(-1)**(i+j) for _,_,i,j,_ in axes])[:,None]
    physical=(parity==Q)
    signed=np.repeat(parity==1,3,axis=1)
    if family=="derived-frame":signed[:]=False
    return np.hstack((physical,physical,signed))


def scalar_weight(x, band):
    s,v=x
    tau=2*j.pi*s/P
    left=2*j.sin(tau/2.)**2
    vg=j.mod(v,2*j.pi)-j.pi
    sg=j.mod(s+P/2.,P)-P/2.
    def ramp(arg):
        u=j.clip(arg,0.,1.)
        return u**4*(35.+u*(-84.+u*(70.-20.*u)))
    # Both heads retain their full six positional jets and prescribed frame.
    ends=(1.-j.exp(-(j.sin(tau)/.13)**2))**2
    grip=1.-(1.-ramp((j.abs(sg)-.248)/.18))*(1.-ramp((j.abs(vg)-.10)/.29))
    layer=j.exp(-((2.-left)/.22)**2) + .65*j.exp(-(j.cos(v)/.34)**2)
    return ends*grip*(layer if band else 1.)


@lru_cache(maxsize=2)
def weights_kernel(band):
    fn=lambda x:scalar_weight(x,band)
    d=jax.jacfwd(fn);dd=jax.jacfwd(d)
    def pack(x):
        y=fn(x);g=d(x);h=dd(x)
        return j.stack((y,g[0],g[1],h[0,0],h[0,1],h[1,1]))
    return jax.jit(jax.vmap(pack))


def basis(s,v,axes):
    s,v=np.broadcast_arrays(np.asarray(s,float),np.asarray(v,float))
    ss=s.ravel()[:,None];vv=v.ravel()[:,None]
    m,k,sm,sk,band=np.array(axes).T
    mu=2*PI*m/P
    alpha=ss*mu+(1-sm)*PI/2
    beta=vv*k+(1-sk)*PI/2
    a,da=np.sin(alpha),np.cos(alpha)*mu
    b,db=np.sin(beta),np.cos(beta)*k
    raw=np.stack((a*b,da*b,a*db,-mu**2*a*b,da*db,-k**2*a*b),axis=1)
    points=np.column_stack((ss[:,0],vv[:,0]))
    for layer in np.unique(band):
        ii=np.flatnonzero(band==layer)
        # Contiguous rectangular basis channels preserve finite consumers' order.
        w=np.asarray(weights_kernel(int(layer))(points))
        f,x,y,xx,xy,yy=np.moveaxis(raw[:,:,ii],1,0)
        u,us,uv,uss,usv,uvv=[z[:,None] for z in w.T]
        upd=np.stack((u*f,u*x+us*f,u*y+uv*f,u*xx+2*us*x+uss*f,
                      u*xy+us*y+uv*x+usv*f,u*yy+2*uv*y+uvv*f),axis=1)
        raw[:,:,ii]=upd
    return raw


def physical(s,v,t,coeff,axes,family,amplitude):
    s,v=np.broadcast_arrays(np.asarray(s,float),np.asarray(v,float))
    base=seed(s,v,t,amplitude)
    if t==0.:return base
    coef=np.asarray(coeff)*freedoms(axes,family)
    chunks=[]
    for start in range(0,s.size,512):
        sl=slice(start,start+512)
        mat=basis(s.ravel()[sl],v.ravel()[sl],axes)
        chunks.append(np.einsum("pdk,ka->pda",mat,coef[:,:3]))
    return base+np.concatenate(chunks).reshape(s.shape+(6,3))
