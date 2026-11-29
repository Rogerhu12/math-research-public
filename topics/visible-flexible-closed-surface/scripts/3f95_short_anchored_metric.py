"""Freeze positive rotational bridge metrics and match the two radial port germs."""
import argparse
import hashlib
import importlib.util
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import chebval,chebfit


def flat_step(x):
    x=np.asarray(x);out=np.zeros_like(x,dtype=float)
    out[x>=1]=1
    inside=(x>0)&(x<1);y=x[inside]
    from scipy.special import expit
    out[inside]=expit(1/(1-y)-1/y)
    return out


def join_germs(t,raw,length,width):
    t=np.asarray(t);raw=np.asarray(raw)
    if np.any(raw<=0) or raw.shape!=(len(t),2):raise ValueError('Nonpositive radial field')
    if not 0<width<.5:raise ValueError('The two germ collars must be disjoint')
    left=1-flat_step((t-width/3)/(2*width/3))
    right=1-flat_step(((1-t)-width/3)/(2*width/3))
    x=.16+length*t
    r=.675+length*(1-t)
    le=np.column_stack([np.ones_like(t),(1+10*x**4)**2])
    ri=np.column_stack([1+(.000055*(r/.5)**(-17))**2,r**2])
    return np.exp((1-left-right)[:,None]*np.log(raw)+left[:,None]*np.log(le)+right[:,None]*np.log(ri))


def evaluate(t,logcheb,length,width):
    t=np.asarray(t)
    base=np.exp(np.column_stack([chebval(2*t-1,c) for c in np.asarray(logcheb)]))
    return join_germs(t,base,length,width)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('collar',type=Path);p.add_argument('port',type=Path)
    p.add_argument('seed',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--width',type=float,default=.0001);p.add_argument('--degree',type=int,default=64)
    o=p.parse_args()
    spec=importlib.util.spec_from_file_location('bridge',Path(__file__).with_name('3f95_short_curvature_bridge.py'))
    b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)
    end=b.Endpoints(o.collar,o.port)
    with np.load(o.seed) as z:
        if end.state_sha!=str(z['collarSHA']) or end.port_sha!=str(z['portSHA']):raise ValueError('Different physical mouths')
        x=z['x'];L=float(z['length']);sp,mo=int(z['spans']),int(z['modes'])
    n=max(4*o.degree+1,257)
    t=(1-np.cos(np.pi*np.arange(n)/(n-1)))/2
    u=(np.arange(181)+.5)*np.pi/(3*181)
    rows=[]
    for start in range(0,n,8):
        f=b.Field(end,t[start:start+8],u,sp,mo,L,operator=False)
        e,_,g=f.metric(x);rows.extend(np.stack([a.reshape(f.shape).mean(axis=1) for a in (e,g)],axis=1))
    coef=chebfit(2*t-1,np.log(rows),o.degree).T
    result=evaluate(t,coef,L,o.width)
    print('Maximum nodal relative fit difference',np.max(abs(result/rows-1)))
    with o.out.open('xb') as h:
        np.savez_compressed(h,logChebyshev=coef,length=L,width=o.width,collarSHA=end.state_sha,
                            portSHA=end.port_sha,seedSHA=hashlib.sha256(o.seed.read_bytes()).hexdigest())


if __name__=='__main__':main()
