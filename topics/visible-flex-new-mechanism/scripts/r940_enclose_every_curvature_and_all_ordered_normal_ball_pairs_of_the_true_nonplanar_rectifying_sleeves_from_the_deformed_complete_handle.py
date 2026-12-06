"""Outward tests on full periodic developable strips. Their adjoining nondevelopable sleeves are separate."""
import importlib
import json
import math
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from flint import acb,arb,ctx

base=importlib.import_module('r940_certify_the_whole_hard_diameter_marked_chord_and_every_signed_cross_pair_of_two_long_tilted_polar_handles')
rat=base.binary


def plus(x,y,t=1):
    return [v+t*w for v,w in zip(x,y)]


def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),arb(0))


def cross(x,y):
    return [x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]


def pdot(x,y):
    out={}
    for a,X in x.items():
        for b,Y in y.items():out[a+b]=out.get(a+b,acb(0))+sum((u*v for u,v in zip(X,Y)),acb(0))
    return out


def pcross(x,y):
    out={}
    for a,X in x.items():
        for b,Y in y.items():out[a+b]=plus(out.get(a+b,[acb(0)]*3),cross(X,Y))
    return out


def deriv(comp,n):
    return {j:[v*acb(0,j)**n for v in row] for j,row in comp.items()}


def veval(comp,co,si):
    out=[v.real for v in comp[0]]
    for k in range(1,max(comp)+1):
        out=plus(out,[v.real*co[k]-v.imag*si[k] for v in comp[k]],2)
    return out


def ev(comp,co,si):
    c=comp[0].real
    return c+2*sum((comp[k].real*co[k]-comp[k].imag*si[k] for k in range(1,max(comp)+1)),arb(0))


def lo(x):return math.nextafter(float(x.lower()),-math.inf)
def hi(x):return math.nextafter(float(x.upper()),math.inf)
def mid(x):return float(x.mid())


class Curve:
    def __init__(self,c,rad,L,r,cfg,amplitude):
        self.L=L;self.r=r;self.pi=arb.pi();self.rad=rad
        X={j:[acb(rat(z.real),rat(z.imag)) for z in row] for j,row in enumerate(c)}
        first=[2*z.real for z in X[1]];second=[-2*z.imag for z in X[1]]
        first=[t/dot(first,first).sqrt() for t in first]
        second=plus(second,first,-dot(first,second))
        second=[t/dot(second,second).sqrt() for t in second]
        circ=[acb(rad*a/2,-rad*b/2) for a,b in zip(first,second)]
        for j in list(X):
            if j:
                start=circ if j==1 else [acb(0)]*3
                X[j]=[v+amplitude*(w-v) for v,w in zip(start,X[j])]
        X.update({-j:[v.conjugate() for v in row] for j,row in list(X.items()) if j})
        self.X=X;self.V=deriv(X,1);self.A=deriv(X,2);JJ=deriv(X,3);KK=deriv(X,4)
        self.C=pcross(self.V,self.A)
        self.polys=[pdot(self.V,self.V),pdot(self.C,self.C),pdot(self.C,JJ),
                    pdot(self.C,KK),pdot(self.V,self.A),pdot(self.C,pcross(self.V,JJ))]
        self.n=cfg['angular_cells'];S=arb(0);self.harm=max(max(v) for v in self.polys)
        for j in range(cfg['length_cells']):
            c,s=self.trigs(j,cfg['length_cells'])
            S+=ev(self.polys[0],c,s).sqrt()
        self.scale=rad/(S/cfg['length_cells'])
        if not self.scale>0:raise ValueError('global arc length')
        self.data=[self.cell(j,self.n) for j in range(self.n)]
        self.speed=arb(max(hi(v[4]) for v in self.data));self.q=arb(max(hi(abs(v[5])) for v in self.data))
        self.curvature=max(hi(v[7]) for v in self.data)
        self.jac=min(lo(v[6]) for v in self.data)
        self.positive=min(lo(v[8]) for v in self.data)

    def trigs(self,j,n):
        left=2*self.pi*j/n;right=2*self.pi*(j+1)/n;v=left.union(right)
        return [arb(1)]+[(m*v).cos() for m in range(1,self.harm+1)],[arb(0)]+[(m*v).sin() for m in range(1,self.harm+1)]

    @lru_cache(maxsize=32000)
    def cell(self,j,n):
        co,si=self.trigs(j,n);ss,cc,t,u,v,w=[ev(p,co,si) for p in self.polys]
        if not (ss>0 and cc>0):raise ValueError('tangent or Frenet curvature')
        scale=self.scale;sq=ss.sqrt();cq=cc.sqrt();speed=scale*sq
        k=cq/(scale*sq**3);amp=sq**3/cq**3;q=t*amp
        qp=(u*amp+3*q*(v/ss-w/cc))/speed
        # Scale about a fixed point; translations have no influence on any chord or normal.
        b=[scale*x for x in veval(self.X,co,si)]
        T=[x/sq for x in veval(self.V,co,si)];B=[x/cq for x in veval(self.C,co,si)]
        D=plus(B,T,q);N=cross(B,T)
        jac=arb(1).union(1+self.L*qp);floor=jac.lower()
        curve=arb(1000000) if not floor>0 else k*(1+q*q)/floor
        cen=[[mid(h) for h in a] for a in [b,D,N]]
        return b,D,N,cen,speed,q,jac,curve,k

    @lru_cache(maxsize=8192)
    def near_sep(self,sep,n):
        d=self.speed*2*self.pi*sep/n+2*self.L*self.q
        return self.L**2+d**2<=(self.r*self.pi)**2

    def pair(self,i,j,n):
        if self.near_sep(min(abs(i-j),n-abs(i-j))+1,n):return 1.,'short'
        bv,dv,nv,midv,*_=self.cell(i,n)
        bw,dw,_,midw,*_=self.cell(j,n)
        w=plus(bw,bv,-1);U=np.asarray(midv[1]);V=np.asarray(midw[1]);R=mid(self.r);L=mid(self.L)
        aims=np.asarray(midw[0])-np.asarray(midv[0]);E=U@U;G=V@V;F=U@V;d=E*G-F*F
        res=[]
        for sign in [-1.,1.]:
            a=aims-sign*R*np.asarray(midv[2]);au=a@U;av=a@V
            cand=[(s,np.clip((s*F-av)/G,0,L)) for s in [0.,L]]
            cand.extend([(np.clip((au+t*F)/E,0,L),t) for t in [0.,L]])
            if d>1e-13:
                s=(G*au-F*av)/d;t=(F*au-E*av)/d
                if 0<=s<=L and 0<=t<=L:cand.append((s,t))
            s,t=min(cand,key=lambda st:np.linalg.norm(a+st[1]*V-st[0]*U))
            aa,bb=rat(float(s)),rat(float(t))
            delta=plus(plus(plus(w,nv,-sign*self.r),dw,bb),dv,-aa)
            f=dot(delta,delta)-self.r**2
            fs=-2*dot(dv,delta);ft=2*dot(dw,delta)
            val=f+(-aa*fs).union((self.L-aa)*fs)+(-bb*ft).union((self.L-bb)*ft)
            res.append(lo(val))
        return min(res),'far'

    def cover(self,cfg):
        n=self.n;Q=[(i,j) for i in range(n) for j in range(n)]
        norm=0.;layer=[];witness=None
        for level in range(cfg['pair_levels']+1):
            fresh=[];short=far=0;minimum=1.e50
            for i,j in Q:
                value,typ=self.pair(i,j,n)
                if value>0:
                    if typ=='short':short+=1
                    else:far+=1;minimum=min(minimum,value)
                else:
                    witness=[i,j,n,value]
                    for a in (0,1):
                        for b in (0,1):fresh.append((2*i+a,2*j+b))
            norm+=(short+far)/n**2;layer.append([n,len(Q),short,far,len(fresh)//4,minimum if far else None])
            if not fresh:Q=[];break
            if len(fresh)>cfg['largest_pending']:Q=fresh;n*=2;break
            Q=fresh;n*=2
        return dict(layers=layer,covered=norm,remaining=len(Q),last_sample=witness),Q,n


def run(cfg,inp,out):
    ctx.prec=100;out.mkdir(parents=True,exist_ok=True)
    _,B,_,_=base.turn(arb.pi()/2,416,12);rad=rat(cfg['nose_scale'])*B[-1];L=rat(cfg['length']);r=rat(cfg['r'])
    rows=[]
    for t in cfg['times']:
        f=np.load(next(inp.rglob(f'true-isometric-flat-band-and-its-two-real-sleeves-{t:.8f}.npz')))
        for ia in range(cfg['time_cells']):
            ntime=cfg['time_cells'];amplitude=(arb(ia)/ntime).union(arb(ia+1)/ntime)
            o=Curve(f['b'],rad,L,r,cfg,amplitude);good=(rat(o.curvature)*r<1 and o.jac>0 and o.positive>0)
            if good:stats,left,n=o.cover(cfg)
            else:stats,left,n={},[],0
            row=dict(time=t,amplitude_cell=ia,amplitude_denominator=ntime,scale=[lo(o.scale),hi(o.scale)],
                curvature_upper=o.curvature,positive_curvature_lower=o.positive,
                material_jac_lower=o.jac,focal_passed=good,coverage=stats)
            print('DIRECTED_ACTUAL_NONPLANAR_FLAT_SLEEVE',json.dumps(row),flush=True);rows.append(row)
            if left:np.savez_compressed(out/f'angular-pairs-pending-{t:.8f}-{ia}.npz',pairs=np.asarray(left),denominator=n)
            (out/'all-five-actual-periodic-strips.json').write_text(json.dumps(rows,indent=1)+'\n')
            o.cell.cache_clear();o.near_sep.cache_clear()


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
