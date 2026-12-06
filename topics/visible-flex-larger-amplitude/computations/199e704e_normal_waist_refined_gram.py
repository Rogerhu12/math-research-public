"""Directed 1e-11 Gram check on the fixed-target refinement of the reflected waist and both inner shoulders."""
import argparse,hashlib,importlib,json,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
w=importlib.import_module('199e704e_normal_waist_sleeve_check')
k=w.k;t=w.t;D=np.longdouble
PARENT='44a35df529002c0a34c9662b9893a095805b4fb6cc726c55dc2dafe1dd8e5c55'
FIELDS=('radius_knots','radius_accel','arc_start','arc_end','waist_perimeter_radius','waist_rho_bernstein')
def roots(N):
    if N&(N-1) or not 4096<=N<=32768 or np.finfo(D).nmant<63:raise ValueError('arithmetic format or angle count')
    u=2**112;m=N//4;cs={0:(u,u,0,0),m:(0,0,u,u)};span=m
    while span>1:
        for i in range(0,m,span):
            a,b=cs[i],cs[i+span];xl,xh,yl,yh=[a[j]+b[j] for j in range(4)]
            v0=math.isqrt(xl*xl+yl*yl);v1=1+math.isqrt(xh*xh+yh*yh)
            cs[i+span//2]=(u*xl//v1,-(-u*xh//v0),u*yl//v1,-(-u*yh//v0))
        span//=2
    co=[];si=[]
    for i in range(m):
        l,h,a,b=cs[i]
        if max(h-l,b-a)*10**24>u:raise ArithmeticError('angular root enclosure')
        co.append(D(str(l+h))/D(2*u));si.append(D(str(a+b))/D(2*u))
    c=np.array(co);s=np.array(si);vals=np.empty(N,np.clongdouble)
    vals.real=np.r_[c,-s,-c,s];vals.imag=np.r_[s,c,-s,-c]
    width=N.bit_length()-1;rev=np.array([int(format(i,'0%db'%width)[::-1],2) for i in range(N)])
    return rev,vals

def evaluate(a,rev,unit):
    # h is exact dyadic/rational on the cell. Begin with a correctly rounded binary64 conversion.
    h=np.asarray(a,dtype=np.float64);h[:,1:-1]*=2.
    norm=np.sum(abs(h),axis=(1,3)).max()
    if not norm<30.:raise ArithmeticError('absolute Fourier row guard')
    d,m=h.shape[:2];N=len(rev)
    z=np.zeros((d,3,N),dtype=np.clongdouble)
    z[...,rev[:m]]=(h[...,0]+1j*h[...,1]).swapaxes(1,2)
    for size in [2**v for v in range(1,N.bit_length())]:
        b=z.reshape(d,3,-1,size);half=size//2
        u=b[...,:half].copy();v=b[...,half:]*unit[:N//2:N//size]
        b[...,:half]=u+v;b[...,half:]=u-v
    out=z.real.swapaxes(1,2)
    if abs(out).max()>D('3.9'):raise ArithmeticError('physical value guard')
    return out

def psd(E,F,G,lim):
    # All exact entries are within 3e-13; strict subtraction uses an additional 1e-17 of slack.
    err=D('3.0001e-13');f=np.nextafter(abs(F)+err,np.inf);ff=np.nextafter(f*f,np.inf)
    for sign in (-1,1):
        u=np.nextafter(np.nextafter(lim-sign*E,-np.inf)-err,-np.inf);v=np.nextafter(np.nextafter(lim-sign*G,-np.inf)-err,-np.inf)
        if not (np.isfinite(u).all() and np.isfinite(v).all() and np.min(u)>0 and np.min(v)>0 and np.all(np.nextafter(u*v,-np.inf)>ff)):return False
    return True

def run(a):
    key=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    if key(a.parent)!=PARENT or key(a.world)!=a.sha:raise ValueError('archive identity')
    w0=np.load(a.parent,allow_pickle=False);d=np.load(a.world,allow_pickle=False)
    for name in FIELDS:
        if not np.array_equal(w0[name],d[name]):raise ValueError(name+' input differs')
    H=d['jet_coefficients'];D0=d['knots'];edges=list(map(Q,D0));K=np.arange(H.shape[2]);N=a.angles
    if edges!=sorted(set(edges)) or edges[0]!=0 or edges[-1]!=Q(float(d['arc_end'])) or H.shape!=(len(edges),3,len(K),3) or len(K)>513 or not np.isfinite(H).all() or H[:,:,[0,-1]].imag.any():raise ValueError('physical representation')
    if H[0,0,:,0].any() or H[0,1,:,1:].any() or H[0,2,:,0].any():raise ValueError('reflection seam parity')
    rev,unit=roots(N);metric=w.polynomials(d);lim=D('1e-11')*(1-D(20)*(D(2*(len(K)-1))/N)**2)-D('1e-27')
    fq=np.vectorize(lambda t:Q(float(t)),otypes=[object]);bad=[];cells=0;leaves=0;worst=D(0);best=0.
    def test(V,U,R2,rlo,depth):
        nonlocal leaves,worst,best
        E=k.elevate(k.prod(V,V),10)-1;F=k.elevate(k.prod(V,U),10)/rlo;G=(k.elevate(k.prod(U,U),10)-R2[:,None])/(rlo*rlo)
        zz=np.max(abs((E+G)/2)+np.hypot((E-G)/2,F));worst=max(worst,zz)
        if psd(E,F,G,lim):leaves+=1;best=max(best,float(zz));return True
        if depth>=a.depth:return False
        def split(P):
            left=[P[0]];right=[P[-1]]
            while len(P)>1:P=(P[1:]+P[:-1])/2;left.append(P[0]);right.append(P[-1])
            return np.stack(left),np.stack(right[::-1])
        l,r=split(V);m,n=split(U);c,b=split(R2)
        return test(l,m,c,rlo,depth+1) and test(r,n,b,rlo,depth+1)
    for i in range(a.start,min(a.end,len(edges)-1)):
        lo,hi=edges[i:i+2];J=fq(np.stack((H[i:i+2].real,H[i:i+2].imag),axis=-1));P,V=k.controls(*J,hi-lo);U=t.deriv(P,K)
        for x,y,R in metric:
            l=max(lo,x);r=min(hi,y)
            if r<=l:continue
            rr=w.subpoly(R,(l-x)/(y-x),(r-l)/(y-x));rlo=D(np.nextafter(min(k.bcoef(rr,len(rr)-1)),-np.inf));R2=k.bcoef(np.convolve(rr,rr),10).astype(D)
            if not rlo>D('.8') or max(abs(R2))>2:raise ArithmeticError('metric guard')
            Y=evaluate(k.restrict(V,(l-lo)/(hi-lo),(r-lo)/(hi-lo)),rev,unit);Z=evaluate(k.restrict(U,(l-lo)/(hi-lo),(r-lo)/(hi-lo)),rev,unit)
            cells+=1
            if not test(Y,Z,R2,rlo,0):bad.append(i)
        if i%50==0:print(json.dumps(dict(index=i,unresolved=len(bad),worst=float(worst),accepted=best)),flush=True)
    res=dict(sha=a.sha,start=a.start,end=min(a.end,len(edges)-1),intersections=cells,leaves=leaves,undecided=bad,raw_diagnostic=float(worst),max_accepted_diagnostic=best)
    print(json.dumps(res),flush=True)
    if bad or not cells:raise ArithmeticError('uncertified or missing cells')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('parent','world'):p.add_argument(n,type=Path)
    p.add_argument('sha');p.add_argument('--angles',type=int,default=16384);p.add_argument('--start',type=int,default=0);p.add_argument('--end',type=int,default=1000000);p.add_argument('--depth',type=int,default=3);run(p.parse_args())
