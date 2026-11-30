"""One common spatial weight from the full material Gram at every measured time."""
import hashlib
import json

import numpy as np


def site_error(v,w,a,b):
    """Generalized spectral norm relative to the positive target with tangent columns a,b."""
    dot=lambda x,y:np.einsum("...i,...i->...",x,y)
    e=dot(a,a)
    if np.any(e<=0):
        raise ValueError("Nonpositive first target tangent norm")
    cross=dot(a,b)/e
    transverse=b-cross[...,None]*a
    g=dot(transverse,transverse)
    if np.any(g<=0):
        raise ValueError("Degenerate shifted material frame")
    # Orthonormalize the target in its own chart, including the mixed term.
    p=v/np.sqrt(e)[...,None]
    q=(w-cross[...,None]*v)/np.sqrt(g)[...,None]
    x,y,z=dot(p,p)-1,dot(p,q),dot(q,q)-1
    return abs((x+z)/2)+np.hypot((x-z)/2,y)


def phase_peak_weights(v,w,cache,end,phase,*,current=None,ratio=16.,power=2.):
    """Return the *weight*, before its square root, on the fixed material site grid.

    cache[(spatial_frequency, "cos"|"sin")] contains two true Cartesian
    tangent corrections. current(h), when supplied, returns the two complete
    physical tangents of the starting time-dependent family instead.
    """
    if v.shape!=w.shape or v.ndim!=3 or v.shape[-1]!=3:
        raise ValueError("Expected (radial,angle,3) physical tangents")
    if not 1<=ratio<=16 or not np.isfinite(power) or power<=0:
        raise ValueError("Invalid spatial-weight ratio or exponent")
    envelope=np.zeros(v.shape[:-1])
    highest=(-1.,None,None)
    count=0
    for h,j in phase:
        if current is None:
            x=v.copy();y=w.copy()
            for (freq,parity),(dv,du) in cache.items():
                if parity=="cos":factor=-2*np.sin(freq*h/2)**2
                elif parity=="sin":factor=np.sin(freq*h)
                else:raise ValueError("Unknown time-harmonic parity")
                x+=factor*dv;y+=factor*du
        else:
            x,y=current(h)
        a,b=end if j is None else (np.roll(v,int(j),axis=1),np.roll(w,int(j),axis=1))
        error=site_error(x,y,a,b)
        if not np.all(np.isfinite(error)):raise ArithmeticError("Nonfinite full-metric spatial weight")
        ix=np.unravel_index(np.argmax(error),error.shape)
        peak=float(error[ix])
        if peak>highest[0]:highest=(peak,float(h),list(map(int,ix)))
        np.maximum(envelope,error,out=envelope)
        count+=1
    if not count:raise ValueError("Need at least one genuine measured phase")
    top=highest[0]
    weights=np.ones_like(envelope)
    if top>0:weights+=(ratio-1)*(envelope/top)**power
    weights/=weights.mean()
    lo,hi=float(weights.min()),float(weights.max())
    if not 0<lo or hi/lo>ratio*(1+3e-15):raise ArithmeticError("Common spatial weight escaped its ratio")
    weights.setflags(write=False)
    return weights,dict(phases=count,maximum=top,maximum_h=highest[1],maximum_site=highest[2],
                        minimum_weight=lo,maximum_weight=hi,ratio=hi/lo,mean=float(weights.mean()),
                        weight_sha256=hashlib.sha256(weights.astype("<f8").tobytes()).hexdigest())


def fixture():
    rng=np.random.default_rng(20261130)
    n,m=7,15
    v=rng.normal(size=(n,m,3));v[...,0]+=2.
    w=rng.normal(size=(n,m,3));w[...,1]+=2.;w+=.45*v
    cache={(3,p):tuple(.004*rng.normal(size=v.shape) for _ in range(2)) for p in ("cos","sin")}
    phase=[(0.,0),(-2*np.pi/m,1),(-4*np.pi/m,2),(-1.035,None)]
    end=(.55*v+.21*w,-.12*v+1.21*w)
    def current(h):
        ca=-2*np.sin(3*h/2)**2;si=np.sin(3*h)
        return tuple(z+ca*a+si*b for z,a,b in zip((v,w),cache[3,"cos"],cache[3,"sin"],strict=True))
    wt,receipt=phase_peak_weights(v,w,cache,end,phase)
    cb,_=phase_peak_weights(v,w,{},end,phase,current=current)
    errors=[]
    for h,j in phase:
        gt=end if j is None else tuple(np.roll(z,j,axis=1) for z in (v,w))
        X=np.stack(current(h),axis=-1);Y=np.stack(gt,axis=-1)
        I=X.swapaxes(-1,-2)@X;G=Y.swapaxes(-1,-2)@Y
        inv=np.linalg.inv(np.linalg.cholesky(G))
        E=inv@(I-G)@inv.swapaxes(-1,-2)
        explicit=abs(np.linalg.eigvalsh(E)).max(axis=-1)
        error=site_error(*current(h),*gt)
        errors.append(float(np.max(abs(error-explicit)/np.maximum(1.,explicit))))
    # A single sqrt(w) at each physical site commutes with the temporal DFT.
    r=rng.normal(size=(12,n,m,3))
    sw=np.sqrt(wt)[None,:,:,None]
    commutation=float(abs(np.fft.rfft(r*sw,axis=0)-np.fft.rfft(r,axis=0)*sw).max())
    if max(errors)>5e-13 or np.max(abs(cb-wt))>2e-14 or commutation>2e-13:
        raise ArithmeticError((errors,commutation))
    print(json.dumps(dict(stage="true-mixed-Gram-phase-spatial-weight-fixture",
        relative_eigensolver_error=max(errors),temporal_commutator=commutation,**receipt)),flush=True)


if __name__=="__main__":fixture()
