"""Integrate a marked period-energy difference using conforming and equilibrated Q3 tests.

The degree-three trial is defined by the loaded, literal binary64 scalar nodal values.
Each chart rectangle is integrated using outward tangent and polynomial range boxes.
An incomplete partition reports its own mass only.
"""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
from importlib import import_module
import hashlib
import json
from math import comb
from pathlib import Path

import numpy as np

Y=import_module('3f95_r262_c493_period_endpoint_boxes')
S,I,rat=Y.S,Y.I,Y.rat


def sum_axis(a,axis):
    n=a.l.shape[axis]
    error=S.D.up(np.sum(np.maximum(np.abs(a.l),np.abs(a.h)),axis=axis)*(4*n*2.**-52)+1e-295)
    return I(S.D.down(np.sum(a.l,axis=axis)-error),S.D.up(np.sum(a.h,axis=axis)+error))


def bernstein_transform(c,axis):
    # The Q3 nodes are exactly 0,1/3,2/3,1. Solve the two internal
    # Bernstein coefficients from the two internal sample equations.
    l=[c.take(i,axis=axis) for i in range(4)] if isinstance(c,np.ndarray) else [
        I(np.take(c.l,i,axis=axis),np.take(c.h,i,axis=axis)) for i in range(4)]
    rows=[l[0],rat(Q(1,6))*(-5*l[0]+18*l[1]-9*l[2]+2*l[3]),
                rat(Q(1,6))*(2*l[0]-9*l[1]+18*l[2]-5*l[3]),l[3]]
    return I(np.stack([r.l for r in rows],axis=axis),np.stack([r.h for r in rows],axis=axis))


def hull(values):
    return Y.N.hull(values)


def derivative(c,scale,axis):
    # Use endpoint pairs directly so every operation is rounded outwards.
    low=np.arange(c.l.shape[axis]-1);high=low+1
    l=I(np.take(c.l,low,axis=axis),np.take(c.h,low,axis=axis))
    h=I(np.take(c.l,high,axis=axis),np.take(c.h,high,axis=axis))
    return scale*(h-l)


def split(c,t):
    if not Q(0)<=t<=Q(1):raise ValueError('invalid Bernstein subdivision')
    a=[c[k] for k in range(len(c.l))]
    left=[a[0]];right=[a[-1]]
    while len(a)>1:
        a=[rat(1-t)*p+rat(t)*q for p,q in zip(a,a[1:])]
        left.append(a[0]);right.append(a[-1])
    return Y.T.stack(left),Y.T.stack(right[::-1])


def restrict(c,l,h):
    if l:_,c=split(c,l)
    if h<1:c,_=split(c,(h-l)/(1-l))
    return c


class Potential:
    def __init__(self,z,nr,nu):
        self.nr=nr;self.nu=nu
        z=np.reshape(z,(18*nr,3*nu))
        ix=(3*np.arange(6*nr)[:,None]+np.arange(4)[None,:])%(18*nr)
        iu=(3*np.arange(nu)[:,None]+np.arange(4)[None,:])%(3*nu)
        raw=I(z[ix[:,None,:,None],iu[None,:,None,:]])
        c=bernstein_transform(bernstein_transform(raw,2),3)
        self.dx=derivative(c,18*nr,2)
        self.du=derivative(c,3*nu,3)

    @lru_cache(maxsize=256)
    def block(self,j,ix,l,h,count,half):
        # Restrict both Bernstein derivatives on the exact radial and angular
        # subrectangle before taking their joint convex-hull range.
        idx=j*self.nr+ix
        result=[]
        for c in [self.dx,self.du]:
            d=I(np.moveaxis(c.l[idx],1,0),np.moveaxis(c.h[idx],1,0))
            d=restrict(d,l,h)
            d=I(np.moveaxis(d.l,2,0),np.moveaxis(d.h,2,0))
            segs=[]
            for k in range(count):
                z=restrict(d,Q(k,count),Q(k+1,count))
                segs.append(I(np.min(z.l,axis=(0,1)),np.max(z.h,axis=(0,1))))
            lo=np.stack([z.l for z in segs],axis=1).reshape(-1)
            hi=np.stack([z.h for z in segs],axis=1).reshape(-1)
            n=len(lo)//2;sl=slice(half*n,(half+1)*n)
            result.append(I(lo[sl],hi[sl]))
        return result


def area_sum(value):
    return sum_axis(value,-1)


def driver(shape,archive,obs,rx,ru,selected):
    raw=np.load(archive,allow_pickle=False)
    if str(raw['physical'])!=shape.physical or str(obs['physical'])!=shape.physical:
        raise ValueError('potentials and endpoint surface differ')
    nr,nu=int(raw['radial']),int(raw['angles'])
    if int(raw['degree'])!=3 or float(raw['shift_rate'])!=1 or len(raw['phases'])!=2 or tuple(raw['phases'])!=(0.,float(np.pi/3)):
        raise ValueError('expected periodic Q3 on the two reported endpoints')
    if (nu*ru)%2:raise ValueError('need paired half circles')
    for i in range(2):
        if hashlib.sha256(np.ascontiguousarray(raw['z'+str(i)],dtype='<f8').tobytes()).hexdigest()!=obs['potential_sha'][i]:
            raise ValueError('different nodal potential')
    # Rounding in the selection of the trials is permitted; each resulting
    # binary64 nodal value or constant is thereafter an exact test parameter.
    xi=np.array(obs['observed_directional_tests'][0]['period'])
    eta=np.array([[0.,-1.],[1.,0.]])@np.array(obs['observed_trial_matrices'][1])@xi
    pot=Potential(raw['z0']@xi,nr,nu);psi=Potential(raw['z1']@eta,nr,nu)
    total=[I(0),I(0),I(0)]
    mass=Q();n=nu*ru//2;cells=0
    for j in (selected if selected else range(8)):
        chart,x0,dx=Y.fractional_chart(j)
        x0,dx=Q(x0),Q(dx)
        edges={Q(0),Q(1),*(S.d*k/16 for k in range(17))}
        for i in range(nr*rx+1):
            v=(Q(i,nr*rx)-x0)/dx
            if 0<v<1:edges.add(v)
        edges=sorted(edges)
        for half in range(2):
            before=mass
            for left,right in zip(edges,edges[1:]):
                xl,xh=sorted([nr*(x0+dx*left),nr*(x0+dx*right)])
                mid=(xl+xh)/2;ix=mid.numerator//mid.denominator
                if not 0<=xl-ix<=xh-ix<=1:raise ArithmeticError('uncovered potential piece')
                ep=pot.block(chart,ix,xl-ix,xh-ix,ru,half);jp=psi.block(chart,ix,xl-ix,xh-ix,ru,half)
                e=[v+I(float(w)) for v,w in zip(ep,xi)]
                flux=[I(float(eta[1]))+jp[1],-I(float(eta[0]))-jp[0]]
                A,dA=shape.endpoint_forms(j,[(left,right)],half,n)
                B=Y.plus(A,dA)
                defect=tuple(a-b for a,b in zip(flux,Y.matrix_apply(B,e),strict=True))
                weight=(right-left)*abs(dx)/(6*2*n)
                for k,g in enumerate([Y.quadratic(dA,e),Y.quadratic(Y.adj(B),defect),Y.quadratic(A,e)]):
                    total[k]=total[k]+rat(weight)*area_sum(g)[0]
                mass+=n*weight;cells+=n
            if mass-before!=abs(dx)/12:raise ArithmeticError('half-chart mass mismatch')
        print(json.dumps(dict(piece=j,mass=str(mass),cells=cells,
              lower_gain=float(total[0].l),upper_penalty=float(total[1].h),upper_reference=float(total[2].h))),flush=True)
    if not selected and mass!=1:raise ArithmeticError('uncovered global torus')
    gain,defect,ref=total
    net=Q(float(gain.l))-max(Q(0),Q(float(defect.h)))
    cod=1+max(Q(0),net)/Q(float(ref.h))
    eps=(cod**2-1)/(cod**2+1)
    return dict(physical=shape.physical,metric=shape.initial,mass=str(mass),whole=(mass==1),cells=cells,
                ray=xi.tolist(),flux_period=eta.tolist(),lower_gain=float(gain.l),upper_flux_defect=float(defect.h),
                upper_reference=float(ref.h),directed_fixed_initial_epsilon_lower=
                (float(rat(eps).l) if mass==1 and eps>0 else 0.),claimed_positive=(mass==1 and eps>0))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('factory','field','exterior','reference','potentials','observation'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--arc',type=int,default=4096);p.add_argument('--rx',type=int,default=2);p.add_argument('--ru',type=int,default=2)
    p.add_argument('--pieces',nargs='+',type=int)
    a=p.parse_args()
    if a.pieces is not None and (len(set(a.pieces))!=len(a.pieces) or set(a.pieces)-set(range(8))):
        raise ValueError('invalid partial chart selection')
    s=Y.EndpointShape(a.factory,a.field,a.exterior,a.reference,a.arc)
    report=json.loads(a.observation.read_text().splitlines()[-1])
    print(json.dumps(driver(s,a.potentials,report,a.rx,a.ru,a.pieces),allow_nan=False),flush=True)
