"""Construct two real transport trial charts from the signed meridian cubic bank.

The saved binary64 coefficients define exact trial polynomials. The scheduling
statistics are diagnostics. Their enclosure is a separate residual calculation.
"""
import argparse
import bisect
import json
import math
import struct
from pathlib import Path

import numpy as np

from matched_compact_condensation import load_zip


def cells(raw):
    if raw[:10]!=b'MTERM001\x08\x04':raise ValueError('unexpected signed bank')
    ptr=10
    while ptr<len(raw):
        offset=ptr
        l,r,*eps=struct.unpack_from('<10d',raw,ptr);ptr+=80
        coeff={}
        for ch in range(8):
            for t in range(4):
                n,=struct.unpack_from('<H',raw,ptr);ptr+=2
                if ch in (0,1,4):
                    coeff[ch,t]=np.frombuffer(raw,'<f8',count=n,offset=ptr)
                ptr+=8*n
        if ptr>len(raw):raise ValueError('incomplete time cubic')
        yield offset,(l,r,eps,coeff)


def samples(c,n,odd):
    a=np.zeros(n,complex)
    if len(c):
        a[0]=0 if odd else c[0]
        j=np.arange(1,len(c))
        v=c[1:]*(-1j if odd else 1)
        np.add.at(a,j%n,v);np.add.at(a,(-j)%n,v.conj())
    return np.fft.ifft(a).real*n


def design(bank,layout,metric,target,K=64,N=384,refined=False):
    left,right=4.671418214845624,6.230920331077978
    data=json.loads(layout.read_text())
    clocks=[json.loads(s) for s in metric.read_text().splitlines()]
    clocks.sort(key=lambda r:r['l']);clockEnds=[c['r'] for c in clocks]
    if any(a['r']!=b['l'] for a,b in zip(clocks,clocks[1:])):
        raise ValueError('clock discontinuity')
    selected=[r for r in data if r[3]>left and r[2]<right]
    nroot=384 if refined else 0
    graded=sorted([e+sg*.003*(i/nroot)**2 for e,sg in ((left,1),(right,-1))
                   for i in range(1,nroot+1)]) if refined else []
    archives={};pieces=[]
    for name,offset,lo,hi,*_ in selected:
        if name not in archives:
            archives[name]=dict(cells(load_zip(bank/name)))
        a,b,eps,c=archives[name][offset]
        lo=max(left,lo);hi=min(right,hi)
        i=bisect.bisect_right(clockEnds,lo)
        while lo<hi:
            stop=min(hi,clockEnds[i])
            if stop<=lo:raise ValueError('bad metric cut')
            if not a<=lo<stop<=b:raise ValueError('wrong cubic')
            times=np.linspace(lo,stop,1+max(1,math.ceil((stop-lo)/(.00028 if refined else .0004))))
            if refined:
                times=np.unique(np.r_[times,graded[bisect.bisect_right(graded,lo):bisect.bisect_left(graded,stop)]])
            pieces.extend((l,r,name,offset,i) for l,r in zip(times,times[1:]))
            lo=stop;i+=1
    if any(b[0]!=a[1] for a,b in zip(pieces,pieces[1:])):
        raise ValueError('open design interval')
    modes=np.arange(K+1);sgn=np.array([[-1.],[1.]])
    def values(U,deriv=0):
        v=U*(1j*modes)**deriv
        return np.fft.irfft(v,n=N,axis=-1)*N
    n=len(pieces);U=np.zeros((2,K+1),complex)
    arr=np.empty((n+1,2,K+1),complex);arr[n]=U
    dl=np.empty_like(arr[:-1]);dr=np.empty_like(dl)
    nodes=np.array([p[0] for p in pieces]+[right])
    minjac=1.;maxjac=1.;minD=1.;angle=0.;last=None
    for j in range(n-1,-1,-1):
        l,r,name,offset,i=pieces[j]
        if (name,offset)!=last:
            a,b,eps,c=archives[name][offset]
            co=np.array([[samples(c[ch,k],N,ch==1) for k in range(4)]
                         for ch in (0,1,4)])
            last=name,offset
        clock=clocks[i];cl,cr=clock['l'],clock['r']
        kc=np.mean(clock['k'],axis=1);lw=np.mean(clock['lw'],axis=1)
        def vel(t):
            v=(2*t-a-b)/(b-a);u=(2*t-cl-cr)/(cr-cl)
            D,S,H=((co[:,3]*v+co[:,2])*v+co[:,1])*v+co[:,0]
            if np.max(D)>-.02:raise ValueError('lost reference radial sign')
            k=np.polynomial.polynomial.polyval(u,kc)
            w=np.exp(np.polynomial.polynomial.polyval(u,lw))
            return 3*(S+sgn*np.sqrt(max(0.,-k))*H*H/w)/D
        def rhs(V,c):
            return np.fft.rfft(-c*(1+values(V,1)),axis=-1)[:,:K+1]/N
        vr,vm,vl=vel(r),vel((l+r)/2),vel(l)
        dt=l-r
        k1=rhs(U,vr);k2=rhs(U+dt*k1/2,vm)
        k3=rhs(U+dt*k2/2,vm);k4=rhs(U+dt*k3,vl)
        U=U+dt*(k1+2*k2+2*k3+k4)/6
        dr[j]=k1;dl[j]=rhs(U,vl);arr[j]=U
        jac=1+values(U,1)
        minjac=min(minjac,float(jac.min()));maxjac=max(maxjac,float(jac.max()))
        angle=max(angle,float(np.max(np.abs(values(U)))))
    if not .01<minjac<=maxjac<100 or not np.isfinite(arr).all():
        raise ValueError('failed chart design')
    if refined:
        # Define the opposite polynomial by exact mirror symmetry. Remove
        # roundoff-sized high coefficients before the independent residual test.
        plus={}
        for key,xx,eps in (('p',arr,5e-16),('l',dl,5e-14),('r',dr,5e-14)):
            v=xx[:,1,:].copy();v[abs(v)<eps]=0;plus[key]=v
        np.savez_compressed(target,nodes=nodes,**plus)
    else:
        np.savez_compressed(target,nodes=nodes,offset=arr,leftSlope=dl,rightSlope=dr)
    print(json.dumps(dict(pieces=n,degree=K,grid=N,maxOffset=angle,
                          sampleJacobian=[minjac,maxjac],
                          southMeanOffsets=arr[0,:,0].real.tolist(),
                          upperLastMode=float(np.abs(arr[:,:,-1]).max())),sort_keys=True))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for arg in ('bank','layout','metric','target'):p.add_argument(arg,type=Path)
    p.add_argument('--refined',action='store_true')
    a=p.parse_args()
    design(a.bank,a.layout,a.metric,a.target,256 if a.refined else 64,1536 if a.refined else 384,a.refined)
