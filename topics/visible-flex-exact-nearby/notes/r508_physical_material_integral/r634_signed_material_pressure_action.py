"""Signed material pressure multiplication on the real angle, in both Fourier parities."""
import argparse
import gzip
import hashlib
import json
import math
from pathlib import Path
from fractions import Fraction
import numpy as np
from r508_material_scalar import Ball,Scalar,ballstack,root_table
from r634_physical_gauss_pressure_model import calculate,report

def guard(v):
    return np.nextafter(np.maximum(0,v)*(1+1e-8)+1e-135,np.inf)

def disk_roots(n):
    """Powers of exp(i*2*pi/n), certified by positive Q160 half-angle recurrences."""
    scale=1<<160
    def divup(a,b):return -(-a//b)
    def mul(v,w):
        p=[x*y for x in v for y in w];return min(p)//scale,divup(max(p),scale)
    c,s=(0,0),(scale,scale)
    m=4
    while m<n:
        h=((scale+c[0])//2,divup(scale+c[1],2))
        c=(math.isqrt(scale*h[0]),math.isqrt(scale*h[1])+1)
        s=(s[0]*scale//(2*c[1]),divup(s[1]*scale,2*c[0]));m*=2
    if m!=n:raise ValueError('dyadic grid')
    x,y=(scale,scale),(0,0);a=np.zeros(n);b=np.zeros(n)
    for j in range(n//4):
        if x[1]-x[0]>scale>>80 or y[1]-y[0]>scale>>80:raise ArithmeticError('circle accuracy')
        u=(x[0]+x[1])//2/scale;v=(y[0]+y[1])//2/scale
        for k,(p,q) in enumerate(((u,v),(-v,u),(-u,-v),(v,-u))):
            a[j+k*n//4]=p;b[j+k*n//4]=q
        xc,xs,yc,ys=mul(x,c),mul(x,s),mul(y,c),mul(y,s)
        x,y=(xc[0]-ys[1],xc[1]-ys[0]),(xs[0]+yc[0],xs[1]+yc[1])
    return a+1j*b

class Circle:
    def __init__(self,n):
        self.n=n;self.roots=disk_roots(n);self.level=[];self.rev=np.zeros(n,dtype=np.int64)
        idx=np.arange(n,dtype=np.int64)
        for _ in range(n.bit_length()-1):self.rev=self.rev*2+(idx&1);idx>>=1
        h=1
        while h<n:
            self.level.append((h,self.roots[np.arange(h)*(n//(2*h))]))
            h*=2
    def transform(self,x,inverse=False):
        a=x[...,self.rev].astype(np.complex128,copy=True)
        for h,z in self.level:
            zz=z.conjugate() if inverse else z
            b=a.reshape((*a.shape[:-1],-1,2*h));u=b[...,:h].copy()
            v=b[...,h:]*zz;b[...,:h]=u+v;b[...,h:]=u-v
        if inverse:a/=self.n
        return a
    def read(self,c,sine=False):
        a=np.zeros((*c.c.shape[:-1],self.n),complex)
        a[...,:c.c.shape[-1]]=c.c
        t=self.transform(a)
        er=guard(np.sum(np.broadcast_to(c.r,c.c.shape),axis=-1,keepdims=True)+
                 4e-13*np.sum(abs(c.c),axis=-1,keepdims=True))
        return Ball(t.imag if sine else t.real,er)

def poly(c,x):
    t=c[-1]
    for p in reversed(c[:-1]):t=p+x*t
    return t

def fields(z,rows,ts,clock):
    # Coefficients in y at the requested real times. Each vector uses the recorded
    # scalar polynomial on its own interval and its exact two adjustment bubbles.
    ts=list(ts);vs=[];ps=[];qs=[];ws=[]
    i0=-1;one=Ball(1.);width=Ball(6.)-5.05
    for r,t in zip(rows,ts,strict=True):
        i=clock[r[2]]['i'];y=Ball(t);d=y-z.times[i]
        if i!=i0:v,p,h,cf=z.data(i);i0=i
        x=d/h
        if t<=5.05:bv=bp=(Ball(0.),Ball(0.))
        elif t>=6:
            bv=((y-6.)*(width/140)+width*width/280,-width*width/2520);bp=(width/140,Ball(0.))
        else:
            vlist=[];plist=[];Y=(y-5.05)/width
            for f in ((0,0,0,1,-3,3,-1),(0,0,0,-1,5,-9,7,-2)):
                vlist.append(poly([Ball(0.),Ball(0.)]+[one*a/((k+1)*(k+2)) for k,a in enumerate(f)],Y)*width*width)
                plist.append(poly([Ball(0.)]+[one*a/(k+1) for k,a in enumerate(f)],Y)*width)
            bv,bp=vlist,plist
        vs.append((poly([q/((k+1)*(k+2)) for k,q in enumerate(cf)],x)*d+p)*d+v+z.ca*bv[0]+z.cb*bv[1])
        ps.append(poly([q/(k+1) for k,q in enumerate(cf)],x)*d+p+z.ca*bp[0]+z.cb*bp[1])
        T=y-r[0]
        vals=[int(j)/2.**160 for j in r[3:]]
        enc=lambda j:Ball(vals[j],abs(vals[j])*2e-15+1e-145)
        u=[enc(j) for j in range(2,6)]
        L=Ball.endpoints(np.nextafter(vals[0],-np.inf),np.nextafter(vals[1],np.inf))+T*poly([u[0],u[1]/2,u[2]/6,u[3]/24],T)
        L=Ball(L.c,L.r+abs(vals[6])*(1+1e-12)+1e-135)
        arg=-2*L
        if arg.mag()>1.2:raise ArithmeticError('radius exponential')
        iw=one
        for k in range(24,0,-1):iw=1+arg*(iw/k)
        ws.append(Ball(iw.c,iw.r+1e-21))
        Q=poly([u[1],u[2],u[3]/2],T)
        dh=T.mag()
        rq=guard(abs(vals[8])+abs(vals[9])*dh+abs(vals[10])*dh**2/2+abs(vals[11])*dh**3/6)
        qs.append(Ball(Q.c,Q.r+rq))
    return ballstack(vs),ballstack(ps),ballstack(qs),ballstack(ws)

def multi(a):return Ball(a.c[...,None],a.r[...,None])

def signed(z,rows,ts,clock,grid,K):
    v,p,q,iw=fields(z,rows,ts,clock);k=np.arange(v.c.shape[-1])
    yv=grid.read(v);yp=grid.read(p);dy=grid.read(v*(-k),True)
    a=Ball(.43,2e-17);yc=Ball(grid.roots.real,2.3e-16)
    jac=(1+a*a+2*a*yc)/(1-a*a)
    W=2*yv-multi(iw)*(yp*yp+(3*jac*dy)*(3*jac*dy))
    if np.min(W.c-W.r)<.62:raise ArithmeticError('signed material positivity')
    # Exact binary coefficients of the interpolating inverse-square-root response
    # are only a trial. The polynomial residual pays every floating trial error.
    jf=np.fft.rfft(W.c**(-1.5),axis=-1)[:,:K+1].real/grid.n
    jf[:,1:]*=2
    P=grid.read(Ball(jf))
    E=(P*P)*(W*W*W)-1
    deg=2*K+3*2*(len(k))
    denom=1-.5*((deg*3.141592653589794)/grid.n)**2
    if denom<.1 or np.min(P.c[:,0]-P.r[:,0])<=0:raise ArithmeticError('angular validation')
    mag=guard(np.max(E.mag(),axis=-1)/denom)
    # W>=.6299-dW>.62 throughout. If |E|<1 and P(0)>0 then P is positive
    # everywhere, and |P-W^(-3/2)|<=|E|/.62^1.5 on the whole real circle.
    if np.max(mag)>=1:raise ArithmeticError('angular fit')
    c=-2*q.c[:,None]*jf
    er=guard(2*(q.mag()*mag/.62**1.5+q.r*np.sum(abs(jf),1))+1e-13*np.sum(abs(c),1))
    return c,er

def main():
    p=argparse.ArgumentParser()
    for k in ['core','radius','out']:p.add_argument(k,type=Path)
    p.add_argument('--stride',type=int,default=1)
    p.add_argument('--K',type=int,default=96)
    p.add_argument('--nodes',type=int,default=2048)
    p.add_argument('--endpoints',action='store_true')
    p.add_argument('--chunk',type=int,default=24)
    a=p.parse_args();raw=gzip.decompress(a.radius.read_bytes())
    assert hashlib.sha256(raw).hexdigest()=='1da65490886be70eea2df5ebe0e78ea05dd7a504a77463e23a6e9573259f0d84'
    grid=Circle(a.nodes);rs=json.loads(raw)['rows'];clockp=a.core/'r607-wave-clock.json'
    assert hashlib.sha256(clockp.read_bytes()).hexdigest()=='c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599'
    clock=sorted(json.loads(clockp.read_text()),key=lambda r:r['l']);z=Scalar(a.core/'meta.json',a.core/'jets.bin')
    ids=np.unique(np.r_[np.arange(0,len(rs),a.stride),len(rs)-1]);co=[];errors=[];times=[]
    if a.endpoints:ids=np.r_[ids,len(rs)]
    for j in range(0,len(ids),a.chunk):
        subset=ids[j:j+a.chunk];rows=[rs[min(i,len(rs)-1)] for i in subset]
        ts=([r[1] if i==len(rs) else r[0] for i,r in zip(subset,rows,strict=True)] if a.endpoints else [(r[0]+r[1])/2 for r in rows])
        vals,e=signed(z,rows,ts,clock,grid,a.K)
        co.extend(vals);errors.extend(e);times.extend(ts)
    np.savez_compressed(a.out,indices=ids,times=times,coefficients=co,supremum=errors)
    print('SIGNED_MATERIAL_MULTIPLIER',len(ids),a.K,max(errors),np.max(abs(np.asarray(co)[:,0])),np.max(abs(np.asarray(co)[:,1])),hashlib.sha256(a.out.read_bytes()).hexdigest())

if __name__=='__main__':main()
