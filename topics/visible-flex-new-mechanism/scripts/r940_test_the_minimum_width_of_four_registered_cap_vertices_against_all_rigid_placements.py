"""Price the four frozen material positions under all rigid placements.

For each tetrahedron compute the exact squared minimum width of its convex
hull from the four face normals and three pairs of opposite edges. The actual
saved one-sided world positions are rationalized once, to a 10^-10 lattice,
and the Euclidean rounding allowance is recorded separately.
"""
import argparse
import itertools
import json
from fractions import Fraction as F
from pathlib import Path
import numpy as np

def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def width(x):
    normals=[]
    for t in itertools.combinations(range(4),3):
        i,j,k=t
        normals.append(('face-'+''.join(map(str,t)),cross(sub(x[j],x[i]),sub(x[k],x[i]))))
    for i,j,k,l in [(0,1,2,3),(0,2,1,3),(0,3,1,2)]:
        normals.append((f'edge-{i}{j}-{k}{l}',cross(sub(x[j],x[i]),sub(x[l],x[k]))))
    prices=[]
    for name,v in normals:
        mag=dot(v,v)
        if mag:
            a=[dot(v,p) for p in x]
            prices.append((F((max(a)-min(a))**2,mag*10**20),name))
    return min(prices),prices

def evaluate(p):
    with np.load(p) as d:
        L=float(d['period']);ss=d['material_s'];ii=[int(np.argmin(abs(ss-i*L/4))) for i in range(4)]
        if max(abs(ss[ii]-np.arange(4)*L/4))>1e-10: raise ValueError('missing actual material labels')
        xx=d['upper_x'][ii];hard=d['hard_x'][ii];T=d['hard_forward'][ii];U=d['U'][ii]
    x=[tuple(round(F.from_float(float(a))*10**10) for a in q) for q in xx]
    (w,best),prices=width(x)
    ans=dict(stem=p.stem,numerator=str(w.numerator),denominator=str(w.denominator),width=float(w)**.5,
        witness=best,common_slab=.486,all_pose_excluded=w>F(4860000002,10**10)**2,
        point_motion_lower=max(0,(float(w)**.5-.486-2e-10)/2),
        world_1e10=x,material_s=ss[ii].tolist(),terminal_hard_xyz=hard.tolist(),terminal_hard_T=T.tolist(),
        initial_lengths=U.tolist(),seven_widths={name:float(a)**.5 for a,name in prices})
    return ans

def main(args):
    rows=[evaluate(p) for p in sorted(args.source.rglob('*-upper-rim-all-registration.npz'))]
    if len(rows)!=9: raise ValueError(('missing complete input',len(rows)))
    args.out.mkdir(parents=True,exist_ok=True)
    (args.out/'all-nine-registered-tetrahedra.json').write_text(json.dumps(rows,indent=2))
    for r in rows:
        print('TETRAHEDRON',r['stem'],r['width'],r['all_pose_excluded'],r['point_motion_lower'],flush=True)
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('source',type=Path);parser.add_argument('out',type=Path)
    main(parser.parse_args())
