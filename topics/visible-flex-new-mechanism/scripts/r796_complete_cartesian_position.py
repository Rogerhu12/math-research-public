"""An actual periodic Cartesian position on both complete real annuli, with free true-Darboux rim controls."""
import numpy as np

import r775_periodic_material_controls as scalar
import r775_same_position_primitive as old
import r796_darboux_position_lift as lift


DER=lift.DER


def count(degree,half):
    return 3+3*len(scalar.scalar_tags(degree,half))


def angular_axes(sigma,perimeter):
    rate=2*np.pi/perimeter
    z=np.asarray(sigma)*rate;zero=np.zeros_like(z);one=np.ones_like(z)
    e=np.stack((zero,np.cos(z),np.sin(z)),axis=-1)
    w=np.stack((zero,-np.sin(z),np.cos(z)),axis=-1)
    x=np.stack((one,zero,zero),axis=-1);o=np.zeros_like(x)
    return ((x,o,o),(e,rate*w,-rate*rate*e),(w,-rate*e,-rate*rate*w))


def evaluate(sample,spec,degree,q,second=True,variables=None):
    g=sample['source'];q=np.asarray(q);a=q if variables is None else np.asarray(variables)
    if len(a)!=count(degree,g['perimeter']/2.):raise ValueError('R796 complete Cartesian control count')
    packed=a.ndim==2
    if not packed:a=a[:,None]
    k=a.shape[1]
    if a.ndim!=2:raise ValueError('expected one coefficient or a complete column block')
    end=6 if second else 3
    shape=(end,len(g['ell']),len(g['sigma']),3,k)
    out=np.zeros(shape,dtype=np.result_type(a,float))
    if variables is None:out+=g['ref'][:end,...,None]
    if np.any(a[:3]):
        cov=lift.six_columns(spec,g['ell'],g['sigma'])[:end]
        out+=np.einsum('lrscj,jb->lrscb',cov,a[:3],optimize=True)
    coeff=a[3:].reshape(-1,3,k)
    for axis,(E,Es,Ess) in enumerate(angular_axes(g['sigma'],g['perimeter'])):
        v=coeff[:,axis]
        if not np.any(v):continue
        d=scalar.scalar_bundle(g,degree,v,second)
        def apply(f,B):return f[:,:,None,:]*B[None,:,:,None]
        for i in range(end):out[i]+=apply(d[i],E)
        out[2]+=apply(d[0],Es)
        if second:
            out[4]+=apply(d[1],Es)
            out[5]+=2*apply(d[2],Es)+apply(d[0],Ess)
    return out if packed else out[...,0]


def linearized(sample,spec,degree,q,first,last):
    n=len(q);direction=np.zeros((n,last-first))
    direction[first:last]=np.eye(last-first)
    return evaluate(sample,spec,degree,q,False,direction)


def subset(sample,begin,end):
    g=sample['source'];ell=g['ell']
    # Keep only native quantities read by evaluate, original physical Gram and forced-mask code.
    give={k:g[k] for k in ('sigma','perimeter','sleeve_weight','sleeve_weight_s','sleeve_weight_ss')}
    give.update({k:g[k][begin:end] for k in ('ell','h','a','b')})
    give['ref']=g['ref'][:,begin:end]
    return dict(source=give)


def endpoint_difference(build,phase,degree,q,spec,native_at,ell):
    # Half-turn closure is tested before making the second copy. Physical YZ is anti-periodic about the actual centre.
    half=build.ring.length/2.;s=np.array([0.,half])
    j=evaluate(dict(source=native_at(ell,s)),spec,degree,q,True)
    mirror=j[:,:,0]*np.array([1.,-1.,-1.])
    mirror[0,:,1:]+=2*build.target(phase).origin
    return dict(ell=ell,actual_first=j[:,:,0],actual_second=j[:,:,1],
                error=np.linalg.norm(j[:,:,1]-mirror,axis=-1).max(axis=1))
