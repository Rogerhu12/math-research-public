"""Continuous area normalization of an entire physical R453 family, with unchanged initial metric."""
import argparse
from fractions import Fraction as Q
from importlib.util import module_from_spec,spec_from_file_location
from math import comb
from pathlib import Path
import json
import numpy as np


def local(name):
    spec=spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    top=module_from_spec(spec);spec.loader.exec_module(top);return top


A=local('3f95_r262_r453_registered_area_cover')
G,N,S,I,rat=A.G,A.N,A.S,A.I,A.rat


def summation(vectors):
    return [sum(x,I(0)) for x in zip(*vectors)]


def coefficients(left,right,deriv_left,deriv_right):
    normals=[];slopes=[]
    for k in range(5):
        pairs=[(i,k-i) for i in range(3) if 0<=k-i<3]
        normals.append(summation([S.cross(left[i],right[j]) for i,j in pairs]))
        slopes.append(summation([v for i,j in pairs for v in
                                 (S.cross(deriv_left[i],right[j]),S.cross(left[i],deriv_right[j]))]))
    d=[];dp=[]
    for k in range(9):
        indices=[i for i in range(5) if 0<=k-i<5]
        d.append(sum((S.dot(normals[i],normals[k-i]) for i in indices),I(0)))
        dp.append(2*sum((S.dot(slopes[i],normals[k-i]) for i in indices),I(0)))
    # Retain the nonnegative square for use under a square root.
    d[0]=S.norm2(normals[0])
    return d,dp


def bernstein_range(power,steps=32):
    """Outward scalar polynomial range by exact affine reparameterization on each subinterval."""
    deg=len(power)-1;out_min=np.inf;out_max=-np.inf
    for at in range(steps):
        start=Q(at,steps);width=Q(1,steps)
        c=[sum((rat(comb(j,k)*start**(j-k)*width**k)*power[j]
                for j in range(k,deg+1)),I(0)) for k in range(deg+1)]
        for i in range(deg+1):
            b=sum((rat(Q(comb(i,k),comb(deg,k)))*c[k] for k in range(i+1)),I(0))
            out_min=min(out_min,float(b.l));out_max=max(out_max,float(b.h))
    return I(out_min,out_max)


class Surface(A.Area):
    def __init__(self,exterior,field,angles,arc):
        super().__init__(exterior,field,Q(),angles,arc)
        c=self.native.correct.exact
        if len(c)!=3:raise ValueError('time degree two on the exact original R453 tensor required')
        self.h1=N.PeriodicSpace((2*c[1]-6*c[2])[None,...])
        self.h2=N.PeriodicSpace((6*c[2])[None,...])

    def slabs(self,j,sub,center=True):
        raw,q,qp,qpp,_=self.native.native(j,sub,self.az,self.cn,self.sn)
        qp,qpp=N.expand(qp),N.expand(qpp)
        vjets=[A.radial_vector(z,q,qp,qpp,self.correct_az) for z in (self.base,self.h1,self.h2)]
        if j in (6,7):
            x=S.rows([S.box(l,h) for l,h in sub]);radius=1+x/50
            raw[1]=(rat(Q(1,50)),I(0),I(0));raw[2]=(I(0),radius,I(0))
            raw[3]=(I(0),I(0),I(0));raw[4]=(I(0),rat(Q(1,50)),I(0))
        vjets[0]=[A.plus(y,z) for y,z in zip(raw,vjets[0])]
        left,right,lv,rv=[[p[slot] for p in vjets] for slot in (1,2,3,4)]
        det,dp=coefficients(left,right,lv,rv)
        base=det[0].sqrt()
        if np.min(base.l)<=0:raise ArithmeticError('refine a degenerate enclosure')
        lam=I(((det[0].l.min(axis=1)+det[0].h.max(axis=1))*.5)[:,None])
        r=I(A.magnitude(det[0]/lam-1).h.max(axis=1)[:,None])/self.norm
        if np.max(r.h)>=1:raise ArithmeticError('positive sqrt expansion scale required')
        # A degree-D numerator multiplies the truncated inverse sqrt.
        p=(self.n-1)//self.det_degree-1
        if p<3:raise ValueError('too few physical angles for inverse-root quadrature')
        tau=S.powi(r,p+1)/(1-r)
        # For all phases d(t)-d(0) has these eight-degree time Bernstein
        # controls. Each control is an angular polynomial of degree det_degree.
        delta_controls=[sum((rat(Q(comb(i,k),comb(8,k)))*det[k] for k in range(1,i+1)),I(0))
                        for i in range(1,9)]
        gamma=I(np.maximum.reduce([A.magnitude(x).h.max(axis=1)[:,None] for x in delta_controls]))/self.norm
        dmin=lam*(1-r)
        eta=gamma/dmin
        # L - (sqrt(d_true)-sqrt(d0)) = delta^2 / [2 sqrt(d0) (sqrt(d_true)+sqrt(d0))^2].
        # The lower endpoint of sqrt(1-eta) is rounded down again explicitly.
        root=I(np.maximum(0.,np.nextafter(1-eta.h,-np.inf))).sqrt()
        remainder=gamma.square()/(2*dmin*dmin.sqrt()*(1+root).square())

        area_tail=2*lam.sqrt()*tau
        errors=[area_tail]+[I(A.magnitude(d).h.max(axis=1)[:,None])/self.norm*tau/lam.sqrt() for d in det[1:]]
        vals=[base]+[d/(2*base) for d in det[1:]]
        nodal=[G.M.mean(d) for d in vals]
        lip=0.
        if j in (6,7):
            # Uniform operator bound for both real derivatives over all tau.
            total=sum((I(np.max((2500*S.norm2(v)+S.norm2(u)/radius.square()).h))/self.norm
                       ).sqrt() for v,u in zip(left,right))
            lip=float(total.h)
        if not center:
            return nodal,errors,lip
        mids=[((l+h)/2,(l+h)/2) for l,h in sub]
        at,_,_=self.slabs(j,mids,False)
        w=S.rows([rat(h-l) for l,h in sub])
        slopes=[dp[0]/(2*base)]+[(dk/2-d*dp[0]/(4*det[0]))/base for d,dk in zip(det[1:],dp[1:])]
        ans=[]
        for mid,old,der,err in zip(at,nodal,slopes,errors):
            der=G.M.mean(der)
            spread=w*(I(der.h)-I(der.l))/8
            centered=mid+I(-spread.h,spread.h)
            lo=np.maximum(old.l,centered.l);hi=np.minimum(old.h,centered.h)
            if np.any(lo>hi):raise ArithmeticError('inconsistent radial integrals')
            ans.append(I(lo,hi)+I(-err.h,err.h))
        return ans,lip,remainder


def cover(surface,rad):
    cuts=sorted({Q(i,rad) for i in range(rad+1)} |
                {v for l,h,*_ in surface.native.root.pieces for v in (l,h)} |
                {S.d,Q(21,100),Q(706,1000),Q(906,1000)})
    total=[I(0) for j in range(9)];marks=I(0);nonlinear=I(0)
    for j in range(8):
        groups={};lip=0.
        for l,h in zip(cuts,cuts[1:]):
            groups.setdefault((h<=S.d,h<=Q(21,100),l>=Q(706,1000) and h<=Q(906,1000)),[]).append((l,h))
        for group in groups.values():
            for k in range(0,len(group),4):
                sub=group[k:k+4]
                terms,bound,rem=surface.slabs(j,sub);lip=max(lip,bound)
                nonlinear=nonlinear+sum((rat(h-l)*I(float(rem.h[i,0])) for i,(l,h) in enumerate(sub)),I(0))
                for order,z in enumerate(terms):
                    total[order]=total[order]+sum((rat(h-l)*z[i,0] for i,(l,h) in enumerate(sub)),I(0))
        if j in (6,7):
            eta=rat(Q(696,10**6))
            marks=marks+(3 if j==6 else 1)*rat(Q(99,10000)**2/2)*(2*I(lip)*eta+eta.square())
        print(json.dumps(dict(stage='completed-time-polynomial-area-chart',piece=j,radial=len(cuts)-1,
                              coefficients=[A.interval_pair(q) for q in total])),flush=True)
    area=total[0]+I(-marks.h,marks.h)
    if float(area.l)<=0:raise ArithmeticError('initial closed positive area')
    linear=bernstein_range([I(0),*total[1:]])
    ratio=(linear+I(-nonlinear.h,0)+I(-2*marks.h,2*marks.h))/area
    upper=max(0.,float(ratio.h))
    return dict(initial_area_over_2pi=A.interval_pair(area),maximum_relative_area_excess=upper,
                relative_area_change=A.interval_pair(ratio),concavity_remainder_over_2pi=float(nonlinear.h),
                mark_allowance_over_2pi=float(marks.h),linear_change_over_2pi=A.interval_pair(linear),
                origin_gram_upper='.0048320357126238',radial_cover=len(cuts)-1,angles=surface.n)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('factory','exterior','reference','discovery'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--arc',type=int,default=16000);p.add_argument('--angles',type=int,default=1024)
    p.add_argument('--radial',type=int,default=256);a=p.parse_args()
    field=N.D.load_field(a.factory,a.exterior,a.reference,a.discovery)
    if (field.physical!='56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e' or
            field.original.metric_id!=G.OWN or N.D.rank.file_sha(a.discovery)!=G.ARCH):
        raise ValueError('R453 area-normalized family requires its exact two input identities')
    result=cover(Surface(a.exterior,field,a.angles,a.arc),a.radial)
    # The old sphere diameter is a certified upper bound on the unchanged initial image.
    scale=I(1)/(1+I(result['maximum_relative_area_excess'])).sqrt()
    tube=(rat(Q(367,1000))*scale);D0=rat(Q('3.6685086914405443'))
    ratio=I(*result['relative_area_change']); old=rat(Q('.0048320357126238'))
    spectral=(I(1)+I(-old.h,old.h))/(1+ratio)-1
    print(json.dumps(dict(stage='whole-family-exact-constant-area-physical-normalization',native=field.physical,
      fixed_metric=field.original.metric_id,discovery=G.ARCH,scale_lower=float(scale.l),
      tube_lower=float(tube.l),ratio_lower=float((tube/D0).l),
      normalized_whole_gram_upper=float(max(-spectral.l,spectral.h)),source=N.D.rank.file_sha(__file__),**result)),flush=True)
