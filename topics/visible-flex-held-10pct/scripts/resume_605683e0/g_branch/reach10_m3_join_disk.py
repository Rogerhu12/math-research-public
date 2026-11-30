"""Build a polar Fourier/quintic disk sharing the actual prefix rim two-jet and bound its metric on every cell."""
import argparse
import json
import math
from pathlib import Path
import numpy as np

import reach10_m3_native_dn as dn


def series(values,cap=160):
    coeff=np.fft.rfft(values,axis=-2)/values.shape[-2]
    return coeff[...,:cap+1,:]


def values(coeff,N,derivative=0):
    m=np.arange(coeff.shape[-2])
    return np.fft.irfft(coeff*(1j*m[:,None])**derivative,n=N,axis=-2)*N


def stencil(i,n,h):
    start=min(max(i-3,0),n-7)
    indices=np.arange(start,start+7)
    d=indices-i;V=np.vstack([d.astype(float)**k for k in range(7)])
    right=np.zeros((7,2));right[1,0]=1/h;right[2,1]=2/h**2
    return indices,np.linalg.solve(V,right)


def product(A,B):
    # Product of two vector Bernstein polynomials, evaluated on an alias-free circle.
    p,q=len(A)-1,len(B)-1
    out=np.zeros((p+q+1,A.shape[1]))
    for i,a in enumerate(A):
        for j,b in enumerate(B):
            out[i+j]+=(math.comb(p,i)*math.comb(q,j)/math.comb(p+q,i+j))*np.sum(a*b,axis=-1)
    return out


def elevate(A,n):
    while len(A)<n+1:
        d=len(A);u=np.arange(1,d)/d
        A=np.concatenate([A[:1],u[:,None]*A[:-1]+(1-u[:,None])*A[1:],A[-1:]])
    return A


def l1(A):
    c=np.fft.rfft(A,axis=1)/A.shape[1]
    return float(np.max(np.abs(c[:,0])+2*np.abs(c[:,1:]).sum(axis=1)))


def warp(a,b):
    # w(r)=.04(15 x-24 x^3+10 x^5), x=r/.3, in local degree-five Bernstein form.
    poly=np.array([0.,.6,0.,-.96,0.,.4])
    u=a/.3;v=(b-a)/.3
    local=np.array([v**j*sum(poly[k]*math.comb(k,j)*u**(k-j) for k in range(j,6)) for j in range(6)])
    return np.array([sum(local[j]*math.comb(k,j)/math.comb(5,j) for j in range(k+1)) for k in range(6)])


def control(pos,d1,d2,i,h):
    A,B=pos[i:i+2];V,W=d1[i:i+2];P,Q=d2[i:i+2]
    return np.stack((A,A+h*V/5,A+2*h*V/5+h*h*P/20,B-2*h*W/5+h*h*Q/20,B-h*W/5,B))


def audit(pos,d1,d2,r,N):
    peaks=np.zeros(3);worst=[None]*3;h=r[1]-r[0]
    for i in range(len(r)-1):
        c=control(pos,d1,d2,i,h)
        U=values(np.diff(c,axis=0)*(5/h),N)
        T=values(c,N,1)
        w=warp(r[i],r[i+1])[:,None,None]
        E=1+product(w,w)
        er=l1(elevate(product(U,U),10)-E)
        if i==0:
            # Ft(0)=0 by construction. Divide its Bernstein polynomial by h*u exactly.
            V=T[1:]*(5/(h*np.arange(1,6)))[:,None,None]
            off=l1(product(U,V));et=l1(product(V,V)-1)
        else:
            off=l1(product(U,T))/r[i]
            rr=np.array([r[i],r[i+1]])[:,None,None]
            et=l1(product(T,T)-elevate(product(rr,rr),10))/r[i]**2
        for k,e in enumerate((er,off,et)):
            if e>peaks[k]:peaks[k]=e;worst[k]=i
    op=.5*(peaks[0]+peaks[2]+np.hypot(peaks[0]-peaks[2],2*peaks[1]))
    return dict(components=peaks.tolist(),worst_cell=worst,operator=float(op),
        scope='Bernstein radial hull and Fourier absolute sums, evaluated in binary64; no directed-roundoff claim')


def main(a):
    f=dn.unique(a.cap,'whole-cartesian.npz');disk=dn.read(f.parent/'return.json')
    sf=dn.unique(a.seam,'both-cartesian-two-jets.npz');seam=dn.read(sf.parent/'return.json')
    if (dn.hashfile(sf)!='8ccfe9f31da9b3f2de0d32efbc9927e2c6882f60c2afae61198027a683579755'
            or dn.hashfile(sf)!=seam['output_sha256'] or dn.hashfile(f)!=disk['cartesian_sha256']
            or seam['cap_sha256']!=disk['field_sha256']
            or seam['ring_sha256']!=disk['ring_sha256']):raise ValueError('Physical source mismatch')
    with np.load(f) as data:r=data['r'].copy();theta=data['theta'].copy();X=data['X'].copy()
    R=np.array(seam['rotation']);shift=np.array(seam['translation'])
    with np.load(sf) as z:
        target=[z['prefix_'+k].copy() for k in ('X','Xr','Xrr')]
        caprim=[z['disk_'+k].copy() for k in ('X','Xr','Xrr')]
        checks=[z['prefix_'+k].copy() for k in ('Xt','Xrt','Xtt')]
    r=r[::a.stride];X=X[::a.stride];h=r[1]-r[0];n=len(r)
    if r[-1]!=.3 or len(theta)!=768 or len(r)<100:raise ValueError('Incomplete physical polar disk')
    X=X@R.T+shift
    pos=series(X);del X
    d1=np.empty_like(pos);d2=np.empty_like(pos)
    for i in range(n):
        indices,weight=stencil(i,n,h)
        d1[i],d2[i]=np.einsum('ij,imk->jmk',weight,pos[indices])
    # At the smooth origin the first jet is the horizontal identity with the global
    # rigid frame. Threefold symmetry makes the vertical second jet isotropic.
    pole=pos[0,0].copy();poleSecond=d2[0,0,2].real
    pos[0]=0;pos[0,0]=pole
    d1[0]=0;d1[0,1,:]=np.array([.5,-.5j,0.])@R.T
    d2[0]=0;d2[0,0,2]=poleSecond
    # Impose the three actual radial boundary functions. The original cut chart is
    # identity through order two. Their trigonometric degrees are at most 3*24+1.
    # Tangential and mixed jets therefore follow by angular differentiation.
    radial=(pos,d1,d2)
    old=[series(v) for v in caprim]
    trace=[series(v) for v in target]
    for q,b,t in zip(radial,old,trace):
        # The directly exported disk endpoint jets replace one-sided finite differences.
        q[-1]=b
        t[74:]=0
    L=.3/16
    gaps=[(t-b)*L**j for j,(t,b) in enumerate(zip(trace,old))]
    polys=([0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5])
    first=n-1-(n-1)//16
    if (n-1)%16:raise ValueError('The fixed radial blend must start at a shared knot')
    u=np.arange(n-first)/((n-1)//16)
    for order,q in enumerate(radial):
        for poly,gap in zip(polys,gaps):
            weights=np.polynomial.polynomial.polyval(u,np.polynomial.polynomial.polyder(poly,order))/L**order
            q[first:]+=weights[:,None,None]*gap[None,:,:]
        q[-1]=trace[order]
    for q in (pos,d1,d2):
        q[:,0,:]=q[:,0,:].real
    rim_check=[np.max(np.linalg.norm(values(q[-1],len(theta),order)-t,axis=1))
               for q,order,t in zip((pos,d1,pos),(1,1,2),checks)]
    result=audit(pos,d1,d2,r,768)
    a.out.mkdir();field=a.out/'polar-quintic.npz'
    np.savez_compressed(field,r=r,position=pos,first=d1,second=d2)
    rec=dict(source_cap=dn.hashfile(f),source_seam=dn.hashfile(sf),field_sha256=dn.hashfile(field),
        stride=a.stride,angular_degree=160,radial_degree=5,radial_nodes=n,G=seam['G'],delta=seam['delta'],
        radius=.3,fixed_collar_width=L,center_second=poleSecond,absolute_rim_tangential_roundoff=[float(x) for x in rim_check],
        endpoint_changes=[float(np.max(np.linalg.norm(values(q[-1]-o,768),axis=1))) for q,o in zip((pos,d1,d2),old)],
        metric=result,exact_rim_rule='Use the common original prefix degree-73 X,Xr,Xrr at R; full rim two-jet follows by differentiation.',
        finite=True,complete_closed_surface=False)
    dn.dump(a.out/'return.json',rec);print(json.dumps(rec),flush=True)
    if not np.isfinite(result['operator']) or result['operator']>1e-6:raise RuntimeError('Finite disk metric gate failed')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cap','seam','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--stride',type=int,choices=(1,2,4),required=True)
    main(p.parse_args())
