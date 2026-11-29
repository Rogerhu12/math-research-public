#!/usr/bin/env python3
"""Choose trial steps using the actual quadratic 2x2 frozen Gram spectrum of an affine field."""
import json
import numpy as np


def polynomials(V,U,dV,dU,g):
    e,w=np.sqrt(g).T
    v=V/e[:,None,None];z=U/w[:,None,None]
    dv=dV/e[:,None,None];dz=dU/w[:,None,None]
    dot=lambda a,b:np.einsum('tuc,tuc->tu',a,b)
    entries=((dot(v,v)-1.,dot(v,z),dot(z,z)-1.),
             (2*dot(v,dv),dot(v,dz)+dot(dv,z),2*dot(z,dz)),
             (dot(dv,dv),dot(dv,dz),dot(dz,dz)))
    # For symmetric [[E,F],[F,G]], ||.|| = |mean| + hypot(difference,F).
    return np.stack([np.stack(((E+G)*.5,(E-G)*.5,F)) for E,F,G in entries])


def score(table,alpha):
    a=(table[2]*alpha+table[1])*alpha+table[0]
    m,d,f=a
    r=np.hypot(d,f)
    values=np.abs(m)+r
    i,j=np.unravel_index(np.argmax(values),values.shape)
    n=r[i,j]
    cov=np.array([1. if m[i,j]>=0 else -1.,d[i,j]/n if n>0 else 1.,f[i,j]/n if n>0 else 0.])
    # Fixed covectors in {+/-1} x unit circle underestimate every later
    # spectrum. At this sample point and alpha the polynomial touches it.
    cut=table[:,:,i,j]@cov
    return float(values[i,j]),cut


def min_quadratic(cut,lo,hi):
    c,b,a=cut
    if a>0:
        t=min(hi,max(lo,-.5*b/a))
        return (a*t+b)*t+c
    return min((a*lo+b)*lo+c,(a*hi+b)*hi+c)


def alpha_candidates(tables,initial,budget=18):
    if len(tables)!=2 or len(initial)!=2 or min(initial)<=0:
        raise ValueError('Need two finite positive baseline spectra')
    base=(max(initial),initial[1])
    scales=set([0.,2.,4.]+[2.**(-j) for j in range(13)])
    proposals={}
    cuts=[]
    def test(a):
        values=[]
        for table,scale in zip(tables,base):
            value,cut=score(table,a)
            values.append(value)
            cuts.append(cut/scale)
        proposals[a]=dict(alpha=float(a),union=max(values),common=values[1],
                          merit=max(v/s for v,s in zip(values,base)))
    for a in sorted(scales):
        test(a)
    predicted_at_zero=proposals[0.]
    if max(abs(predicted_at_zero[k]-p) for k,p in zip(('union','common'),base))>max(8e-13,2e-10*max(base)):
        raise ArithmeticError('Literal Gram line at zero differs from the two original observers')
    for _ in range(budget):
        samples=sorted(proposals)
        best=min(p['merit'] for p in proposals.values())
        options=[]
        for lo,hi in zip(samples,samples[1:]):
            if hi-lo<2e-7:
                continue
            lower=max(min_quadratic(c,lo,hi) for c in cuts)
            # Sampling aids the search. Every accepted coefficient field
            # is checked with the full original nonlinear geometry and metric.
            if lower<best-1e-10:
                options.append((lower,lo,hi))
        if not options:
            break
        _,lo,hi=min(options)
        test(.5*(lo+hi))
    rows=sorted((p for a,p in proposals.items() if a>0 and p['merit']<1.),
                key=lambda p:(p['merit'],p['union'],p['common']))
    return rows,dict(probes=len(proposals),smallest_merit=min(p['merit'] for p in proposals.values()),
                     maximum_alpha=4.)


def proposals(model_pair,x,delta,metrics,old):
    tables=[]
    for m,g in zip(model_pair,metrics):
        keys=((1,0),(0,1))
        V,U=[v.reshape(*m.shape,3) for v in m.jets(x,keys)]
        motion=[]
        for key in keys:
            R,A=m.factors[key]
            dr=R@delta.reshape(R.shape[1],A.shape[2])
            motion.append(np.einsum('tk,uck->tuc',dr,A,optimize=True))
        tables.append(polynomials(V,U,*motion,g))
    rows,evidence=alpha_candidates(tables,old)
    # Keep a sample of lower alphas even if their modeled merit is weak.
    # Those can satisfy a curved active geometry wall missed by a longer step.
    fallback=[1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125,.0009765625]
    ranks=list(dict.fromkeys([p['alpha'] for p in rows[:8]]+fallback))
    return ranks,evidence


def self_test():
    rng=np.random.default_rng(357)
    v=rng.normal(size=(4,5,3));u=rng.normal(size=v.shape)
    p=rng.normal(size=v.shape);b=rng.normal(size=v.shape);g=.7+rng.random((4,2))
    table=polynomials(v,u,p,b,g)
    err=0.;violation=0.
    for a in np.linspace(-.7,2.25,27):
        peak,cut=score(table,a)
        z=np.stack([(v+a*p)/np.sqrt(g[:,0,None,None]),(u+a*b)/np.sqrt(g[:,1,None,None])],axis=-1)
        true=float(np.max(abs(np.linalg.eigvalsh(z.swapaxes(-2,-1)@z-np.eye(2)))))
        err=max(err,abs(peak-true))
        for t in np.linspace(-.7,2.25,13):
            height=score(table,t)[0]
            violation=max(violation,(cut[2]*t+cut[1])*t+cut[0]-height)
    v=np.array([[[1.05,0.,0.]]]);u=np.array([[[0.,1.05,0.]]])
    p=np.array([[[-.035,0.,0.]]]);b=np.array([[[0.,-.035,0.]]])
    a=polynomials(v,u,p,b,np.ones((1,2)))
    start=score(a,0.)[0]
    rows,info=alpha_candidates([a,a],[start,start])
    dyadic=min(score(a,2.**k)[0] for k in range(-12,3))
    if err>5e-12 or violation>2e-12 or rows[0]['union']>dyadic*.001:
        raise ArithmeticError(('True line spectrum or supporting quadratics differ',err,violation,rows[0]))
    return dict(dense_eigenvalue_error=err,supporting_polynomial_violation=violation,
                best_alpha=rows[0]['alpha'],new_peak=rows[0]['union'],dyadic_peak=dyadic,probes=info['probes'])


if __name__=='__main__':
    print(json.dumps(self_test(),allow_nan=False))
