"""Continuous Gram bounds on the three physical R395 rolled shoulders."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from mpmath import iv


def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


angular=load('3f95_r262_waist_rolled_angular_bounds')
iv.dps=40
I=angular.as_iv
BUDGET=Q(3,10**13)
# Hermite shape functions and derivatives in the unit radial coordinate.
H=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
   [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]]


def poly(c,x):
    v=iv.mpf(0)
    for t in c[::-1]:v=v*x+t
    return v


def samples(m):
    out=[]
    for j in range(m+1):
        t=(1+iv.cos(j*iv.pi/m))/2
        out.append((t,[[poly(h,t) for h in H],[poly([i*h[i] for i in range(1,6)],t) for h in H]]))
    return out


def metric(r):
    R=I(Q(28,25));L=I(Q(1,10));eps=I(Q(1,400));r0=I(Q(51,50))
    v,d,dd=R**5/3,3*R**4*L,I(Q(96,5))*R**3*L*L
    c=[0,0,0,10*v-4*d+dd/2,-15*v+7*d-dd,6*v-3*d+dd/2]
    t=(r-r0)/L
    C=poly(c,t);D=poly([i*c[i] for i in range(1,6)],t)/L
    return 1+(eps*D)**2/2,r*r+9*(eps*C)**2/2


def distributed_product(a,b):
    """Accumulate no more than twelve modes per complex dot product."""
    blocks=[(a[:,i:i+12]@b[i:i+12]).real for i in range(0,len(b),12)]
    while len(blocks)>1:
        blocks=[blocks[i]+blocks[i+1] if i+1<len(blocks) else blocks[i]
                for i in range(0,len(blocks),2)]
    return blocks[0]


def check(path,tab,stations,n=8192,m=20):
    base,unit,angular_err,root_err,inv_err=tab
    if np.any(angular_err>=np.array([2e-15,2e-15,4e-15,2e-15,2e-14])) or root_err>1e-15:
        raise ValueError('Angular sample enclosure')
    if any(np.max(abs(z))>=20 for z in base):raise ValueError('Seam frame cap')
    with np.load(path,allow_pickle=False) as archive:radii,coeff,tag=[archive[k] for k in ('radii','coeff','source')]
    if any(z!=np.complex128 for z in [coeff.dtype]) or not np.all(np.isfinite(coeff)) or not np.all(coeff[0]==0):
        raise ValueError('Actual finite clamped Fourier correction required')
    kmax=coeff.shape[2]-1
    if kmax>252 or coeff.shape!=(97,3,kmax+1,3) or radii[0]!=float(Q(51,50)) or radii[-1]!=float(Q(267,250)):
        raise ValueError('Wrong shoulder domain or shape')
    rr=[Q(float(r)) for r in radii]
    rr[0],rr[-1]=Q(51,50),Q(267,250)
    if min(b-a for a,b in zip(rr,rr[1:]))<=Q(1,2500) or np.max(abs(coeff))>=.9:raise ValueError('Complex tail coefficient cap')
    k=np.arange(kmax+1)
    roots=unit[(np.arange(n)[:,None]*k[None,:])%n].copy()
    roots[:,1:]*=2
    peak=np.zeros(3);aggregate=0.;max_tangent=0.;max_weight_error=0.
    T,e,A,eu,Au=base
    for i in range(len(rr)-1):
        a,b=rr[i:i+2];width=I(b-a)
        ctrl=coeff[i:i+2].reshape(6,kmax+1,3)
        # Positive sums. Inflate for every summand and binary sum before gates.
        cm=abs(ctrl.real)+abs(ctrl.imag)
        sums=np.max(2*cm.sum(axis=1),axis=1)*(1+1e-12)+1e-280
        sums_k=np.max(2*(cm*k[None,:,None]).sum(axis=1),axis=1)*(1+1e-12)+1e-280
        W=[];L=[];E=[];G=[]
        for t,shapes in stations:
            r=I(a)+t*width
            l,lr=angular.pair(r-I(rr[0]));ep,gp=metric(r);ep,er=angular.pair(ep);gp,gr=angular.pair(gp)
            if lr>5e-17 or max(er,gr)>2e-15 or max(ep,gp)>1.9:raise ValueError('Real exact radial metric cap')
            L.append(l);E.append(ep);G.append(gp);weights=[]
            for j,shape in enumerate(shapes):
                w=np.array([angular.pair(z*(width**(kk%3))/width**j) for kk,z in enumerate(shape)])
                total=sums if j==1 else sums_k
                size=(abs(w[:,0])+w[:,1])@total
                err=(w[:,1]+3e-15*abs(w[:,0]))@total
                aggregate=max(aggregate,size);max_weight_error=max(max_weight_error,err)
                weights.append(w[:,0])
            W.append(weights)
        if aggregate>=1.6 or max_weight_error>=5e-15:raise ValueError('Physical Fourier accumulation cap')
        C=np.einsum('naj,jkc->nakc',np.asarray(W),ctrl,optimize=False)
        vcoef=C[:,1].transpose(1,0,2).reshape(kmax+1,-1)
        ucoef=(C[:,0]*(1j*k)[None,:,None]).transpose(1,0,2).reshape(kmax+1,-1)
        shape=(n,len(W),3)
        l=np.asarray(L)[None,:,None]
        V=distributed_product(roots,vcoef).reshape(shape)+e[:,None,:]+l*A[:,None,:]
        U=distributed_product(roots,ucoef).reshape(shape)+float(rr[0])*T[:,None,:]+l*eu[:,None,:]+(.5*l*l)*Au[:,None,:]
        max_tangent=max(max_tangent,np.max(abs(V)),np.max(abs(U)))
        if max_tangent>=1.1:raise ValueError('Cartesian dot-product cap')
        gram=np.array([np.max(abs(np.sum(V*V,axis=2)-np.asarray(E))),
                       np.max(abs(np.sum(V*U,axis=2))),
                       np.max(abs(np.sum(U*U,axis=2)-np.asarray(G)))])
        peak=np.maximum(peak,gram)
    if not np.all(np.isfinite(peak)):raise ValueError('Nonfinite observed supremum')
    # At cutoff 1280 the two-sided residual tail is <1e-19
    # for |Im u|<=.12 and holomorphic sup < 10^46.
    tail=Q(1,10**19);piUpper=Q(22,7)
    cutoff=1280
    if 2*iv.mpf(10)**46*iv.exp(-I(Q(3,25))*(cutoff+1))/(1-iv.exp(-I(Q(3,25))))>=I(tail):raise ValueError('Analytic tail')
    angle_factor=1/(1-(cutoff*piUpper/n)**2/2)
    radial_factor=1/(1-(10*piUpper/(2*m))**2/2)
    if min(angle_factor,radial_factor)<=1:raise ValueError('Insufficient norming grid')
    entries=[radial_factor*(angle_factor*(Q(float(x))+BUDGET+tail)+tail) for x in peak]
    upper=max(entries[0]+entries[1],entries[2]+entries[1])
    # E,G < 2 on this radial arc (exact at witnessed samples, normalized lower).
    lower=max(Q(0),max(Q(float(x)) for x in peak)-BUDGET)/2
    return dict(field=hashlib.sha256(path.read_bytes()).hexdigest(),radial_cells=96,angular_samples=n,
                radial_cosine_samples=m+1,exact_tail=str(tail),entry_sample_max=peak.tolist(),
                sample_budget=str(BUDGET),bound_upper=str(upper),bound_lower=str(lower),
                upper=float(upper),lower=float(lower),largest_fourier_bound=aggregate,
                weighted_roundoff_bound=max_weight_error,cartesian_velocity=max_tangent,
                angular_interval_error=np.asarray(angular_err).tolist(),inverse_error=inv_err)


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('files',nargs='+',type=Path)
    args=a.parse_args();n,m=8192,20
    tab=angular.angular(n);st=samples(m)
    for path in args.files:print(json.dumps(check(path,tab,st,n,m)),flush=True)
