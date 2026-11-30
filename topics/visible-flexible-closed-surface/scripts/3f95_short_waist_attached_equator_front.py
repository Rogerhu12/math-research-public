"""Attach a real equatorial curve front to a complete normalized waist, with two-jet parity."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly

def module(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+".py"))
    a=importlib.util.module_from_spec(sp);sp.loader.exec_module(a);return a
F=module("3f95_short_waist_free_parallel_shapes")
M,R,T=F.M,F.R,F.T


def mean_shapes(coef,m):
    n=max(256,4*m+16)
    # Each row contains the real world position and its first two meridian derivatives.
    pos=np.fft.irfft(coef,axis=2,n=n)*n
    u=np.arange(n)*2*np.pi/n
    er=np.stack((np.cos(u),np.sin(u),np.zeros(n)),axis=-1)
    et=np.stack((-np.sin(u),np.cos(u),np.zeros(n)),axis=-1)
    rad=np.sum(pos*er[None,None,:,:],axis=-1)
    tan=np.sum(pos*et[None,None,:,:],axis=-1)
    up=pos[...,2]
    rows=[rad.mean(axis=-1),up.mean(axis=-1)]
    for k in (3,6,9):
        co,si=np.cos(k*u),np.sin(k*u)
        b=2*(tan*si).mean(axis=-1)
        rows.extend((b,2*(up*co).mean(axis=-1),2*(rad*co).mean(axis=-1)+k*b))
    return np.stack(rows,axis=-1)


class Attached(F.Outer):
    def __init__(self,n,z,front):
        super().__init__(n,z)
        with np.load(front,allow_pickle=False) as f:
            if str(f['parent'])!=R.sha(z):raise ValueError("different equatorial physical parent")
            self.v0=float(f['v'][0])
            self.poly=BPoly.from_derivatives(f['v'],list(mean_shapes(f['coef'],int(f['modes']))))
        self.lo=self.v0;self.hi=1.;self.weight=1.
        self.physical_base=F.Outer(n,z)
        self.end=self.difference(np.array([1.]))

    def difference(self,v):
        r,z,b,c,h=self.physical_base.curve(5,v)
        p=np.stack([self.poly(v,d) for d in range(3)])
        ratio=M.multiply(r,M.power(p[:,:,0],-1))
        rows=[p[:,:,1]-z]
        for k in range(3):
            for j,old in enumerate((b,c,h)):
                rows.append(M.multiply(ratio,p[:,:,2+3*k+j])-old[:,:,k])
        return np.stack(rows,axis=2)

    def curve(self,j,t):
        r,z,b,c,h=self.physical_base.curve(j,t)
        if j not in (0,5) or self.weight==0:return r,z,b,c,h
        v=1-t if j==0 else t
        use=np.flatnonzero(v>=self.lo)
        if not len(use):return r,z,b,c,h
        vv=v[use]
        delta=self.difference(vv)
        s=vv-1
        vertical=(0,2,5,8)
        for a in range(3):
            if a<=1:
                delta[a]-=self.end[a]
            if a==0:
                delta[a]-=s[:,None]*self.end[1]
            if a==0:
                delta[a][:,vertical]-=.5*s[:,None]**2*self.end[2,0,vertical]
            elif a==1:
                delta[a][:,vertical]-=s[:,None]*self.end[2,0,vertical]
            else:
                delta[a][:,vertical]-=self.end[2,0,vertical]
        x=((vv-self.lo)/(self.hi-self.lo)).clip(0,1)
        L=self.hi-self.lo
        w=np.stack((x**3*(10-15*x+6*x*x),30*x**2*(1-x)**2/L,60*x*(1-x)*(1-2*x)/L**2))
        corr=np.zeros((3,len(t),10))
        for k in range(10):
            corr[:,use,k]=M.multiply(w,delta[:,:,k])*self.weight
        if j==0:
            corr[1]*=-1
            corr[:,:,vertical]*=-1
        z=z+corr[:,:,0]
        return r,z,b+corr[:,:,[1,4,7]],c+corr[:,:,[2,5,8]],h+corr[:,:,[3,6,9]]


def main(o):
    with np.load(o.parent,allow_pickle=False) as f:
        if str(f['basis'])!=F.LAYOUT or R.sha(f['c'])!=o.expected:raise ValueError("parent")
        p=Attached(int(f['spans']),f['c'].copy(),o.front)
    fit=[F.S.Mesh(p,57,74,.311),F.S.Mesh(p,72,91,.543)]
    test=F.S.Mesh(p,109,147,.793)
    p.weight=0
    orig=[m.stats(m.values()) for m in fit+[test]]
    print("parent",[(q["peak"],q["K"],q["at"]) for q in orig],flush=True)
    best=None
    for lo in sorted(set(max(p.v0,v) for v in (.82,.86,.89,.92,.94))):
        for width in (.03,.06,.11):
            hi=min(1.,lo+width)
            if hi<=lo:continue
            for alpha in (.03,.10,.25,.5,1.):
                p.lo,p.hi,p.weight=lo,hi,alpha
                scored=[m.stats(m.values()) for m in fit]
                val=max(q["peak"] for q in scored)
                if best is None or val<best[0]:
                    best=val,lo,hi,alpha,scored
    _,p.lo,p.hi,p.weight,fit_scores=best
    print("best",json.dumps(dict(lo=p.lo,hi=p.hi,weight=p.weight,fit=fit_scores,test=test.stats(test.values()))),flush=True)
    # The patch is also diagnosed on its fully physical tail; this does not imply a whole-field improvement.
    for v in (.9,.925,.95,.975,1.):
        if v<p.lo:continue
        for weight in (0.,p.weight,1.):
            old=p.weight;p.weight=weight
            local=F.S.Mesh(p,45,141,.421)
            local.t=np.array([v]);local.e,local.g=[x[:,None] for x in p.target(5,local.t)]
            st=local.stats(local.values())
            print("tail",v,weight,st["peak"],st["K"])
            p.weight=old
    for nr,nu,h,off in ((65,119,0.,.368),(83,143,1.,.571),(109,175,.413,.741)):
        print("independent complete",json.dumps(M.observe(p,nr,nu,h*T/2,off)),flush=True)


if __name__=="__main__":
    q=argparse.ArgumentParser()
    q.add_argument("parent",type=Path);q.add_argument("front",type=Path);q.add_argument("--expected",required=True)
    main(q.parse_args())
