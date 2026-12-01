"""Verify separate candidate tensors after exact conservation of the alternating time sum."""
import argparse
from fractions import Fraction
from importlib import import_module
from itertools import permutations
from pathlib import Path
import sys

import numpy as np


def fractions(row):
    return [Fraction.from_float(float(x)) for x in row]


def candidate(base, direction, alpha):
    parent=base.reshape(base.shape[0],-1)
    wish=(base+alpha*direction).reshape(parent.shape)
    result=wish.copy()
    signs=(-1.)**np.arange(len(parent))
    unchanged=0
    for k in range(parent.shape[1]):
        start=signs*parent[:,k]
        target=signs*wish[:,k]
        initial=sum(fractions(start))
        terms=fractions(target)
        error=initial-sum(terms)
        if error==0:continue
        # Keep three of five proposed values fixed. Select the fourth and take
        # the exact required residual for the fifth. The original tuple is
        # always a feasible last resort.
        best=start
        cost=float(np.dot(start-target,start-target))
        for i,j in permutations(range(len(start)),2):
            required=terms[i]+terms[j]+error
            if required:
                n=abs(required.numerator)
                quantum=Fraction(n&-n,required.denominator)
                limit=quantum*(2**53-1)
                wanted=min(limit,max(-limit,terms[j]))
            else:
                wanted=terms[j]
            first=float(required-wanted)
            for a in (first,np.nextafter(first,np.inf),np.nextafter(first,-np.inf)):
                second=required-Fraction.from_float(float(a))
                b=float(second)
                if Fraction.from_float(b)!=second:continue
                loss=(float(a)-target[i])**2+(b-target[j])**2
                if loss < cost:
                    best=target.copy();best[i],best[j]=a,b
                    cost=loss
        if sum(fractions(best))!=initial:raise ArithmeticError('stored time sum changed')
        result[:,k]=signs*best
        unchanged+=int(np.array_equal(start,best))
    distance=float(np.linalg.norm(wish-parent))
    return result.reshape(base.shape), dict(fallback_unchanged_components=unchanged,
           spatial_components=parent.shape[1],relative_adjustment=float(np.linalg.norm(wish-result)/max(distance,1e-300)))


def run(C,a,physical_geometry,ceiling):
    mean=import_module('3f95_r262_positive_branch_mean')
    stage=import_module('3f95_r262_near_physical_stage')
    p=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    for name in ('parent','shoulder','warm','out'):p.add_argument('--'+name,required=True,type=Path)
    for name in ('spans','modes','time-degree','radial','angles','phases','exchange-radial','exchange-angles','exchange-phases'):
        p.add_argument('--'+name,required=True,type=int)
    for name in ('material-floor','material-headroom','diameter-search','curvature-search'):
        p.add_argument('--'+name,required=True,type=float)
    p.add_argument('--offset-search',type=float,default=1.8)
    q,_=p.parse_known_args()
    s=C.R.Space(q.shoulder,q.parent,q.spans,q.modes,q.time_degree)
    for name in ('material_floor','material_headroom','diameter_search','curvature_search','offset_search'):
        setattr(s,name,getattr(q,name))
    c=C.R.load_field(q.warm,s,True)
    specs=[(q.radial,q.angles,q.phases,.5),(q.radial+5,q.angles+13,q.phases+2,.231),
           (q.radial+11,q.angles+25,q.phases+4,.137),(q.exchange_radial,q.exchange_angles,q.exchange_phases,.137)]
    grids=[C.R.B.Grid(s,r,u,h,o,'fixed-initial-true-trials-'+str(i)) for i,(r,u,h,o) in enumerate(specs)]
    def measure(x):
        rows=[g.evaluate(x) for g in grids]
        mat=s.material(x)
        return dict(peaks=[row['peak'] for row in rows],maximum=max(row['coorientation_max_debt'] for row in rows),
            mean=sum(r['positive_debt_sum_squared'] for r in rows)/sum(r['all_material_time_points'] for r in rows),
            K=max(row['K'] for row in rows),material=mat['material_lower'],normal_pose=max(r['normal_pose_max_debt'] for r in rows),
            physical=bool(physical_geometry(s,rows,mat) and mat['material_lower']>=s.material_floor+s.material_headroom
                          and all(r['minimum_area']>1e-4 and r['normal_pose_max_debt']<=1e-8 for r in rows)))
    old=measure(c)
    signature=mean.grid_signature(grids)
    d,rays=stage.physical_candidate(a.projected_packet,C,grids,c,[old['maximum'],old['mean']],ceiling,signature,a.radius)
    record=a.projected_packet/f'priced-{a.radius:g}.npz'
    for exponent in range(8):
        alpha=2.**-exponent
        y,rounding=candidate(c,d,alpha)
        # Verify every final literal component. In particular, this checks
        # the unmodified fast path and confirms that the mathematical initial
        # P, all spatial derivatives and the induced metric agree everywhere.
        for before,after in zip(c.reshape(len(c),-1).T,y.reshape(len(c),-1).T,strict=True):
            if sum(fractions(((-1.)**np.arange(len(c)))*before))!=sum(fractions(((-1.)**np.arange(len(c)))*after)):
                raise ArithmeticError('different initial immersion')
        stats=measure(y)
        margins=[]
        for i,g in enumerate(grids):
            with g.slice(0):
                jets=np.stack([g.base[0,...,k,:]+g.apply(y,k)[0] for k in range(6)],axis=2)
            for ig,(ih,ir,iu),sg,pq,floor in rays.values():
                if i==ig:
                    if ih!=0:raise ValueError('retained row refers to a future phase')
                    margins.append(C.curvature_functional(jets[ir,iu],pq,sg)-floor)
        accepted=stats['physical'] and max(stats['peaks'])<=ceiling and min(margins)>=0 and stats['maximum']<=old['maximum'] and stats['mean']<old['mean']*(1-1e-8)
        if a.require_paired_decrease:
            accepted=bool(accepted and max(stats['peaks'])<max(old['peaks'])*(1-1e-8))
        C.R.emit('literal-fixed-initial-nonlinear-trial',parent=C.R.sha(c),proposal=C.R.sha(d),field=C.R.sha(y),
                 fraction=alpha,rounding=rounding,old=old,new=stats,retained_min=float(min(margins)),accepted=bool(accepted))
        if accepted:
            q.out.mkdir(parents=True,exist_ok=True)
            arch=C.R.save(q.out/'field-1.npz',s,y)
            C.R.emit('accepted-literal-fixed-initial-tensor',field=C.R.sha(y),archive=arch,
                     original_direction_archive=stage.digest(record),parent=C.R.sha(c),grid=signature,retained=len(rays))
            return


def main():
    p=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    p.add_argument('--projected-packet',required=True,type=Path)
    p.add_argument('--radius',type=float,default=2.)
    p.add_argument('--require-paired-decrease',action='store_true')
    a,rest=p.parse_known_args()
    e=import_module('3f95_r262_corotating_registered')
    source=e.load
    def load(name):
        m=source(name)
        if name=='3f95_r262_near_metric_discovery':
            original=m.install
            def install(C,restore,pricing,geom,ceiling,*args,**kwargs):
                result=original(C,restore,pricing,geom,ceiling,*args,**kwargs)
                restore.main=lambda active:run(active,a,geom,ceiling)
                return result
            m.install=install
        return m
    sys.argv[1:]=rest
    e.load=load
    e.main()


if __name__=='__main__':main()
