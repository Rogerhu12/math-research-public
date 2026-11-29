#!/usr/bin/env python3
"""Resolve a sampled frozen bridge peak into actual signed material-angle harmonics."""
import json

import numpy as np


def components(V,U,g):
    e,w=g.T
    dot=lambda a,b:np.einsum('...i,...i->...',a,b)
    E=dot(V,V)/e[:,None]-1.
    G=dot(U,U)/w[:,None]-1.
    F=dot(V,U)/np.sqrt(e*w)[:,None]
    return (E+G)*.5,(E-G)*.5,F


def peak_groups(mean,dev,off,branch,max_mode):
    """Fix the eigenvector at the true sampled branch peak, then transform the whole signed scalar."""
    radius=np.hypot(dev,off)
    values=mean+(-1. if branch==0 else 1.)*radius
    j=int(np.argmax(abs(values)))
    rs=radius[j]
    side=(-1. if branch==0 else 1.)*(1. if values[j]>=0 else -1.)
    sign=1. if values[j]>=0 else -1.
    direction=np.array([dev[j]/rs,off[j]/rs]) if rs else np.array([1.,0.])
    scalar=sign*mean+side*(direction[0]*dev+direction[1]*off)
    n=len(scalar)
    coeff=np.fft.rfft(scalar)/n
    k=np.arange(len(coeff))
    factors=np.full(len(k),2.)
    factors[0]=1.
    if n%2==0:
        factors[-1]=1.
    actual=factors*np.real(coeff*np.exp(2j*np.pi*j*k/n))
    bounds=sorted({0,1,6,15,31,max_mode+1,2*max_mode+1,len(k)})
    bands=[]
    for a,b in zip(bounds,bounds[1:]):
        a=max(a,0);b=min(b,len(k))
        if a>=b:
            continue
        bands.append(dict(first=int(a),last=int(b-1),signed_at_peak=float(actual[a:b].sum()),
                          absolute_fourier_sum=float((factors[a:b]*abs(coeff[a:b])).sum())))
    coarse=np.fft.rfft(scalar[::2])/(n//2)
    for band in bands:
        lo,hi=band['first'],band['last']+1
        # Compare coefficients, not just the two different peak sites. For the
        # even-grid Nyquist term the one-sided convention changes, so omit it.
        hi=min(hi,len(coarse)-1)
        band['coarse_to_fine_l1_difference']=(float(np.sum(factors[lo:hi]*abs(coeff[lo:hi]-coarse[lo:hi])))
                                               if lo<hi else None)
    err=abs(float(actual.sum())-abs(values[j]))
    if err>1e-11*max(1.,abs(values[j])):
        raise ArithmeticError('Fourier bands failed to reconstruct the actual frozen branch peak')
    return dict(index=j,u=float(2*np.pi*j/(3*n)),branch=int(branch),signed_eigenvalue=float(values[j]),
                peak=float(abs(values[j])),coarse_peak=float(np.max(abs(values[::2]))),
                frozen_projector_double_angle=direction.tolist(),bands=bands,reconstruction_error=err)


def diagnose(proj,stage,x,n=16384):
    if stage.frozen is None or n<16384 or n&(n-1):
        raise ValueError('Require a frozen field and at least 16384 power-of-two sites per 2*pi/3 period')
    donor_modes=stage.ports.actual.shape[-1]-1
    finite_mode=max(donor_modes,stage.space[1])
    if n//2<=2*finite_mode:
        raise ValueError('Material-period angular Nyquist does not cover the complete finite Gram product')
    models=(stage.train,stage.common)
    sites={}
    for grid,(m,g) in enumerate(zip(models,stage.fixed)):
        V,U=[v.reshape(*m.shape,3) for v in m.jets(x,[(1,0),(0,1)])]
        mean,dev,off=components(V,U,g)
        radius=np.hypot(dev,off)
        for branch,values in enumerate((mean-radius,mean+radius)):
            i,j=np.unravel_index(np.argmax(abs(values)),values.shape)
            t=float(m.t[i])
            if t not in sites:
                sites[t]=dict(target=g[i].copy(),original=[])
            elif not np.array_equal(sites[t]['target'],g[i]):
                raise ArithmeticError('Repeated physical latitude has different frozen metric values')
            sites[t]['original'].append(dict(grid=grid,branch=branch,u=float(m.u[j]),peak=float(abs(values[i,j]))))
    t=np.array(sorted(sites))
    g=np.stack([sites[q]['target'] for q in t])
    u=2*np.pi*np.arange(n)/(3*n)
    allV=np.empty((len(t),n,3));allU=np.empty_like(allV)
    ports=stage.ports
    # Both observers can have a large complete physical inlet lift. Reuse their
    # already-built fields while limiting extra angular-source cache entries.
    caches=[getattr(ports,k,None) for k in ('_full_lift','_full_left','left_fields','left_tables','native_tables')]
    if hasattr(ports,'family'):
        caches.append(getattr(ports.family,'tables',None))
    keep=[set(cache) if isinstance(cache,dict) else set() for cache in caches]
    for a in range(0,n,64):
        stop=min(n,a+64)
        m=proj.design.Field(ports,proj.D,t,u[a:stop],*stage.space)
        V,U=[v.reshape(*m.shape,3) for v in m.jets(x,[(1,0),(0,1)])]
        allV[:,a:stop]=V;allU[:,a:stop]=U
        for cache,old in zip(caches,keep):
            if isinstance(cache,dict):
                for key in set(cache)-old:
                    del cache[key]
    mean,dev,off=components(allV,allU,g)
    probe=np.unique(np.array([0,n//13,n//5,n//3,n//2,n-1]))
    shifted=proj.design.Field(ports,proj.D,t,u[probe]+2*np.pi/3,*stage.space)
    sV,sU=[v.reshape(*shifted.shape,3) for v in shifted.jets(x,[(1,0),(0,1)])]
    sm,sd,so=components(sV,sU,g)
    periodic_error=max(float(np.max(abs(a-b[:,probe]))) for a,b in ((sm,mean),(sd,dev),(so,off)))
    if periodic_error>3e-9:
        raise ArithmeticError(('Actual metric period check failed',periodic_error))
    tail=proj.module('3f95_short_arc_hotspot_fourier_tail')
    bounds=tail.material_bounds(proj,stage,x,t,n)
    rows=[]
    for i,q in enumerate(t):
        # The raw bound holds for the true angular source. For this literal
        # observer, division by its frozen positive metric normalizes it.
        b=bounds[i]
        den=min(tail.q(z) for z in g[i])
        b['alias_l1_max_any_signed_rayleigh_on_literal_metric']=tail.rounded_upper(tail.q(b['raw_gram_tail_l1'])/den)
        rows.append(dict(t=float(q),frozen_metric=g[i].tolist(),complete_angular_tail=b,original=sites[q]['original'],
                         dense=[peak_groups(mean[i],dev[i],off[i],b,stage.space[1]) for b in (0,1)]))
    return dict(period='2*pi/3',period_samples=n,physical_frequency_per_harmonic=3,
                equivalent_full_circle_samples=3*n,material_nyquist=n//2,physical_nyquist=3*n//2,
                finite_inlet_mode=donor_modes,finite_gram_product_limit=2*finite_mode,
                complete_angular_tail_enclosed=True,sample_and_fft_roundoff_enclosed=False,
                field=proj.design.arrsha(x),periodic_replay_error=periodic_error,angular_band_limit_free_coefficients=stage.space[1],
                latitudes=rows,interpretation='The full analytic angular tail is bounded independently of both nested DFTs. Signed bins are floating observations; their point evaluations and FFT roundoff are not interval-certified. For the exact continuous target divide the raw bound by a certified lower bound on min(E,G).')


def self_test():
    n=1024
    u=2*np.pi*np.arange(n)/n
    # The constant upper eigenvector isolates exact harmonic groups while a hidden
    # high Fourier mode contributes at the off-axis actual peak.
    mean=.09+.017*np.cos(2*u-.3)+.008*np.sin(53*u+.17)
    dev=.015+.006*np.sin(17*u-.2)
    off=np.zeros(n)
    result=peak_groups(mean,dev,off,1,30)
    j=result['index']
    expected={0:.105,1:.017*np.cos(2*u[j]-.3),15:.006*np.sin(17*u[j]-.2),
              31:.008*np.sin(53*u[j]+.17)}
    error=max(abs(b['signed_at_peak']-expected.get(b['first'],0.)) for b in result['bands'])
    if error>3e-13:
        raise ArithmeticError(('Actual signed material Fourier bands differ',error,result))
    return dict(signed_band_error=float(error),signed_reconstruction_error=result['reconstruction_error'])


if __name__=='__main__':
    print(json.dumps(self_test(),allow_nan=False))
