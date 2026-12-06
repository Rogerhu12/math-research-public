"""Transfer original exact focal cells only when all actual new initial fields vanish on their spatial height ranges."""
import json
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import sys
import time
import numpy as np


def norm_up(v):
    n=sum(Q(float(i))**2 for i in v);b=1<<90
    return Q(isqrt(n.numerator*b*b//n.denominator)+1,b)


def bound_fields(src):
    layers=[]
    for k in range(4):
        with np.load(src/f'accepted-initial-physical-focal-release-{k}.npz') as a:
            rows=[]
            for C,e,v,r,c in zip(*(a[n] for n in ('centers','normals','tangents','radii','coeff')),strict=True):
                if c==0:continue
                r=Q(float(r));cz=Q(float(C[2]));vel=Q(float(c))*Q(float(e[2]))*r*r*norm_up(v)**2/2
                rows.append((cz-r,cz+r,min(vel,0),max(vel,0)))
            layers.append(rows)
    with np.load(src/'accepted-joint-initial-physical-field.npz') as a:
        new=[(Q(float(c[2]))-Q(float(r)),Q(float(c[2]))+Q(float(r))) for c,r,k in zip(a['center'],a['radius'],a['co'],strict=True) if k!=0]
    return layers,new


def image_z(l,r,layers):
    # The first budget acts horizontally. The last original BallField has displacement norm <.000725.
    # Its input radius is <=1.785, so the positive final radial compression loses no more than
    # .9*(1.785725-1.77930) in any component. See the exact original initial control audit.
    ball=Q(725,1000000);loss=Q(9,10)*(Q(1785,1000)+ball-Q(17793,10000))
    l,r=l-ball-loss,r+ball+loss
    for layer in layers:
        # These are successive original compact fields; update after each possible application.
        for lo,hi,p,q in layer:
            if r<lo or l>hi:continue
            l+=p;r+=q
    return l,r


def main(cfg,src,out):
    tic=time.perf_counter();layers,new=bound_fields(src);stats=[]
    def check(l,r):
        a,b=image_z(l,r,layers)
        return dict(input=[str(l),str(r)],physical_z=[str(a),str(b)],possible_new_fields=[i for i,(left,right) in enumerate(new) if a<=right and b>=left])
    def area(table):
        return sum((Q(v['z'][1])-Q(v['z'][0]))*len(v['failed'])/v['sectors'] for v in table)
    prev=json.loads((src/'remaining-initial-spindle-after-adaptive-directional-sectors.json').read_text());remain=json.loads((src/'remaining-initial-cells-after-live-and-frozen-normal-inversion.json').read_text())
    for name,table in [('incoming',prev),('remaining',remain)]:
        memo={};entered=[];separated=[];w=Q(0);total=area(table)
        for row in table:
            l,r=map(Q,row['z']);d=memo.get((l,r));
            if d is None:d=check(l,r);memo[l,r]=d
            measure=(r-l)*len(row['failed'])/row['sectors']
            if d['possible_new_fields']:entered.append(row)
            else:separated.append(row);w+=measure
        (out/f'physical-height-comparison-{name}.json').write_text(json.dumps(list(memo.values())))
        (out/f'new-initial-identity-{name}.json').write_text(json.dumps(separated));(out/f'new-initial-possible-intersection-{name}.json').write_text(json.dumps(entered))
        stats.append(dict(family=name,area=str(total),identical_area=str(w),identical_fraction=float(w/total),
               remaining_possible_rows=len(entered),all_heights=check(min(map(lambda v:Q(v['z'][0]),table)),max(map(lambda v:Q(v['z'][1]),table)))))
    cov=Q(stats[0]['identical_area'])-Q(stats[1]['identical_area'])
    # If a child is separated while its coarser parent is undecided, the simple difference
    # undercounts transferred area. Never replace this lower bound by an equality.
    new_covered=max(Q(),cov)
    doc=dict(comparisons=stats,transferred_newly_proved_area_lower=str(new_covered),
             all_new_support_vertical_ranges=[[str(a),str(b)] for a,b in new],
             original_compact_counts=[len(q) for q in layers],elapsed_seconds=time.perf_counter()-tic)
    (out/'summary.json').write_text(json.dumps(doc));print('REGISTERED_NEW_INITIAL_IDENTITY_TRANSFER',json.dumps({k:v for k,v in doc.items() if k!='all_new_support_vertical_ranges'}),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
