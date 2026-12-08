"""Build the signed scalar Fourier-block preconditioner from original R497 cubics."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

import numpy as np

from matched_compact_condensation import cells, load_zip

ANCHOR=5.244888502563817


def collect(bank, layout, out):
    runs=json.loads(layout.read_text())
    used={}
    result=[]
    for name,offset,l,r,n,*_ in runs:
        if name not in used:
            used={name:{off:(float(a),float(b),[float(z[0]) if len(z) else 0. for z in coeff])
                        for off,a,b,_,coeff in cells(load_zip(bank/name))}}
        a,b,co=used[name][offset]
        result.append([a,b,l,r,n,*co])
    np.savez_compressed(out,runs=np.array(result))
    if len(result)!=8770 or sum(int(r[4]) for r in result)!=218467:
        raise ValueError('compact run count')


def forms():
    # Polynomial basis on [0,1]: midpoint height, endpoint jump, and
    # three zero-end bubbles with derivatives the shifted Legendre modes.
    basis=[[1],[F(-1,2),1],[0,-1,1],[0,1,-3,2],[0,-1,6,-10,5]]
    der=[[k*v for k,v in enumerate(b) if k] for b in basis]
    def matrices(sh):
        return np.array([[[float(sum(F(x)*y/(p+q+k+1)
                     for p,x in enumerate(f) for q,y in enumerate(g)))
                 for f in sh]for g in sh]for k in range(4)])
    return matrices(basis),matrices(der)


def prepare(data, output):
    arr=np.load(data)['runs']
    first=[];width=[];indices=[]
    for i,(a,b,l,r,n,*_) in enumerate(arr):
        n=int(n);h=(r-l)/n
        first.append(l+h*np.arange(n))
        width.append(np.full(n,h))
        indices.append(np.full(n,i,dtype=int))
    first=np.concatenate(first);width=np.concatenate(width);indices=np.concatenate(indices)
    mid=int(np.searchsorted(first,ANCHOR))
    if mid>=len(first) or mid==0:raise ValueError('anchor outside annulus')
    if first[mid]!=ANCHOR:
        i=mid-1
        if not first[i]<ANCHOR<=first[i]+width[i]+1e-13:raise ValueError('anchor crosses scheduling gap')
        # Preserve both pieces of the containing signed cubic at the exact
        # common interior height. A sub-ulp sliver uses the existing node.
        if abs(first[mid]-ANCHOR)<1e-13:
            pass
        elif abs(first[i]-ANCHOR)<1e-13:
            mid=i
        else:
            width=np.insert(width,mid,first[mid]-ANCHOR)
            width[i]=ANCHOR-first[i]
            first=np.insert(first,mid,ANCHOR)
            indices=np.insert(indices,mid,indices[i])
    print('actual reference split',len(first),mid,repr(first[mid]),flush=True)
    M,K=forms()
    dest=output/'mean-matrix.bin'
    with dest.open('wb') as block:
        for begin in range(0,len(first),4096):
            sl=slice(begin,min(begin+4096,len(first)))
            row=arr[indices[sl]]
            h=width[sl]
            v0=(2*first[sl]-row[:,0]-row[:,1])/(row[:,1]-row[:,0])
            ds=2*h/(row[:,1]-row[:,0])
            def poly(channel):
                c0,c1,c2,c3=(-row[:,5+4*channel+k] for k in range(4))
                return np.column_stack((c0+v0*(c1+v0*(c2+v0*c3)),
                            ds*(c1+2*v0*c2+3*v0*v0*c3),
                            ds*ds*(c2+3*v0*c3),ds**3*c3))
            def combine(c,G):
                return np.einsum('tk,kab->tab',c,G)
            u=combine(poly(0),K)+h[:,None,None]**2*combine(poly(3),M)
            w=combine(poly(2),M)
            inv=np.linalg.inv(np.linalg.cholesky(u[:,2:,2:]))
            t=inv@w[:,2:,2:]@inv.swapaxes(1,2)
            eig,rot=np.linalg.eigh(t)
            phi=rot.swapaxes(1,2)@inv
            x=phi@u[:,2:,:2]; y=phi@w[:,2:,:2]
            direct=[u[:,0,0],u[:,0,1],u[:,1,1],w[:,0,0],w[:,0,1],w[:,1,1]]
            flat=np.stack((eig,x[:,:,0],x[:,:,1],y[:,:,0],y[:,:,1]),axis=2)
            np.column_stack((h,*direct,flat.reshape(len(h),15))).astype('<f8').tofile(block)
    (output/'mean-matrix.meta').write_text(f'{len(first)} {mid}\n')
    print('panels',len(first),'anchor',first[mid],'row bytes',22*8,flush=True)

if __name__=='__main__':
    if sys.argv[1]=='collect':collect(*map(Path,sys.argv[2:]))
    else:prepare(*map(Path,sys.argv[2:]))
