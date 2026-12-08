"""Direct Rayleigh integral on a frozen meridian; no singular vector residual assumption."""
import argparse
import bisect
import hashlib
import json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from material_terminal_directed import roots
from material_terminal_moments import Bank
from r508_material_scalar import Ball,EPS


def gl8():
    coef=[35,0,-1260,0,6930,0,-12012,0,6435]
    def exact(x):
        out=Q(0)
        for a in reversed(coef):out=out*x+a
        return out
    nodes=[];weights=[]
    for guess in (.1834346424956498,.5255324099163290,.7966664774136267,.9602898564975363):
        lo=np.nextafter(np.nextafter(guess,-np.inf),-np.inf);hi=np.nextafter(np.nextafter(guess,np.inf),np.inf)
        if exact(Q.from_float(lo))*exact(Q.from_float(hi))>=0:raise ArithmeticError("unproved Gauss root")
        x=Ball.endpoints(lo,hi);d=Ball(0.)
        for k in range(8,0,-1):d=d*x+coef[k]*k
        y=Ball(2)/((1-x*x)*(d/128)*(d/128))
        nodes.extend([-x,x]);weights.extend([y,y])
    def stack(v):return Ball(np.array([b.c for b in v])[:,None],np.array([b.r for b in v])[:,None])
    return stack(nodes),stack(weights)


class Angular:
    def __init__(self,n=2048):
        self.n=n;self.root=roots(n)
        self.rev=np.array([int(format(i,'0%db'%(n.bit_length()-1))[::-1],2) for i in range(n)])
    def series(self,coeff,odd=False,half=False):
        a=np.asarray(coeff);n=self.n;m=a.shape[-1]
        x=np.zeros((*a.shape[:-1],n),complex)
        if not odd:x[...,0]=a[...,0]
        factor=(-1j if odd else 1.)*(1. if half else .5)
        x[...,1:m]=factor*a[...,1:];x[...,-m+1:]=np.conj(x[...,1:m][...,::-1])
        mass=np.sum(np.abs(x),axis=-1,keepdims=True)*(1+(n+8)*EPS)
        x=x[...,self.rev].copy()
        for k in range(1,n.bit_length()):
            h=1<<(k-1);stride=2*h;y=x.reshape(*x.shape[:-1],-1,stride)
            left=y[...,:h].copy();v=y[...,h:]*self.root[::n//stride][:h]
            y[...,:h]=left+v;y[...,h:]=left-v
        return Ball(x.real,32*EPS*n.bit_length()*mass+1e-225)


def muladd(co,x):
    out=co.at(3)
    for i in (2,1,0):out=out*x+co.at(i)
    return out


def wave(v,a,x,h):
    L=[Ball(np.ones_like(x.c)),x]
    for i in range(2,7):L.append(((2*i-1)*x*L[-1]-(i-1)*L[-2])/i)
    basis=[(1-x)*.5,(1+x)*.5]+[(L[i]-L[i-2])/(2*i-1) for i in range(2,7)]
    def calc(z):return sum((f*z.at(i) for i,f in enumerate(basis)),Ball(0.))
    dv=(v.at(1)-v.at(0)+sum((2*L[i-1]*v.at(i) for i in range(2,7)),Ball(0.)))/h
    return calc(v),dv,calc(a)


def digest(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()


def run(opts):
    nc=opts.trace/"nodes.npy";vt=opts.trace/"values.npy"
    if digest(nc)!="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff" or digest(vt)!="7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad":
        raise ValueError("different selected trace")
    blocked=np.load(nc);values=np.load(vt,mmap_mode="r");test=opts.test
    B=Bank(opts.bank,opts.clock,opts.head);F=Angular();q,w=gl8()
    g=np.arange(355)*3;total=Ball(0.);err=Ball(0.);jj=None;pieces=0;last=0.
    summaries=[]
    for folder in sorted(opts.inside,key=lambda p:json.loads((p/"summary.json").read_text())["first"]):
        ref=json.loads((folder/"summary.json").read_text());p=folder/"interiors.npy"
        if digest(p)!=ref["interiorSha256"]:raise ValueError("wrong signed meridians")
        # Each part must start where the previous part finished.
        if blocked[ref["first"]]!=last:raise ValueError("missing physical material cells")
        X=np.load(p,mmap_mode="r")
        for i in range(ref["first"],ref["end"]):
            l,r=blocked[i:i+2];h=Ball(r)-l
            coeff=np.vstack((values[i:i+2,:,test],X[i-ref["first"],:,:,test]))
            field=F.series(coeff);angular=F.series(-coeff*g,odd=True)
            # -coeff*g is rounded once; charge its exact product explicitly.
            angular.r=angular.r+np.sum(np.abs(coeff)*g,axis=-1,keepdims=True)*EPS*4+1e-225
            j=bisect.bisect_right(B.starts,l)-1
            left=l
            while left<r:
                item=B.rows[j][0];u,v=item[:2];right=min(v,r)
                if not u<=left<right:raise ValueError("different physical coverage")
                if jj!=j:
                    ctr=B.data(j)
                    model=[F.series(ctr[:,k],odd=(k==1),half=True) for k in range(4)];jj=j
                seg=Ball(right)-left
                def local(a,b):return ((Ball(left)-a)+(Ball(right)-b)+seg*q)/(Ball(b)-a)
                td=local(l,r);yd=local(u,v)
                rv,rt,ra=wave(field,angular,td,h)
                symbols=[muladd(z,yd) for z in model]
                tt=rt*rt;aa=ra*ra;vv=rv*rv
                energy=-(symbols[0]*tt+2*symbols[1]*rt*ra+symbols[2]*aa+symbols[3]*vv)
                avg=energy.sum(axis=-1)/F.n
                wt=Ball(w.c[:,0],w.r[:,0])
                total=total+(avg*wt).sum()*seg/2
                def mean(z):
                    t=z.sum(axis=-1)/F.n
                    return np.maximum(t.c+t.r,0.)*(1+8*EPS)+1e-180
                d,a0,v0=[mean(z) for z in (tt,aa,vv)]
                e=np.array(item[2:6])
                # Pointwise operator radii multiply L2 angular norms. Cauchy
                # at the integrated time level (the squares are polynomials);
                # their Gauss sum is exact. This avoids quadrature of a norm.
                I=[float(((Ball(z)*wt).sum()*seg/2).mag()) for z in (d,a0,v0)]
                error=(e[0]*I[0]+2*e[1]*np.sqrt(I[0]*I[1])+e[2]*I[1]+e[3]*I[2])*(1+30*EPS)+1e-180
                err=err+Ball(error)
                pieces+=1;left=right;j+=1
            last=r
        summaries.append([ref["end"],total.c,total.r,float(err.mag())])
        print(json.dumps(dict(end=ref["end"],preCap=total.hull(),bankError=float(err.mag()))),flush=True)
    if last!=blocked[-1] or last!=11.969690529955187:raise ValueError("incomplete meridian")
    cap=Ball(0.)
    for side,principal in ((0,.225620999),(-1,.143429934)):
        d=Ball(values[side,:,test]);cap=cap+(d*d*Ball(np.where(g,.5,1.))*Ball(g)*principal).sum()
    total=total+cap
    data=dict(test=test,panels=len(blocked)-1,commonCells=pieces,nominal=total.hull(),
              compressionError=float(err.mag()),capPrincipal=cap.hull(),partSummaries=summaries)
    opts.out.write_text(json.dumps(data)+"\n");print(json.dumps(data),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("clock","head","trace","out"):p.add_argument("--"+k,type=Path,required=True)
    for k in ("bank","inside"):p.add_argument("--"+k,type=Path,required=True,action="append")
    p.add_argument("--test",type=int,required=True)
    run(p.parse_args())
