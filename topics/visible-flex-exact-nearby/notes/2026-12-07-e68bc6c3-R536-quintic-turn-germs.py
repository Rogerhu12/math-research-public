"""Exact dyadic check of the R536 quintic cells, their germ jets, and smoothing constants."""
from fractions import Fraction as Q
from math import ceil
import json

# Binary64 head fields of selectPhysicalDirections, on the signed R497 packet.
anchor = 5.244888502563817
end = 11.969690529955187
state_sha = "27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203"
time_sha = "86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8"
cache_sha = "089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb"
cuts = [0.,4.65,5.05,anchor,6.,6.6,end]
nodes = []
for l, r in zip(cuts,cuts[1:]):
    n = ceil((r-l)*(2600 if 4.65<=l and r<=6.6 else 1450))
    nodes.extend(l+(r-l)*j/n for j in range(n))
nodes.append(end)
grid = list(map(Q,nodes))
assert len(grid)==19602
lengths = [r-l for l,r in zip(grid,grid[1:])]
assert min(lengths)>Q(1,2610)

root_bounds = [
    ("4.67141821484562359210","4.67141821484562359212"),
    ("6.23092033107797819747","6.23092033107797819750")
]
def down(x, n=24):
    a=10**n
    k=x.numerator*a//x.denominator
    return f"{k//a}.{k%a:0{n}d}"
def up(x,n=24):
    a=10**n
    k=-((-x.numerator*a)//x.denominator)
    return f"{k//a}.{k%a:0{n}d}"

# Bernstein coefficients of derivatives of a cubic: the first is split at 0.
samples=[Q(-1),Q(-1,2),Q(1,2),Q(1)]
lagrange=[]
for i,xi in enumerate(samples):
    p=[Q(1)]
    for j,xj in enumerate(samples):
        if i==j:continue
        t=[Q(0)]*(len(p)+1)
        for k,v in enumerate(p):
            t[k]-=v*xj/(xi-xj)
            t[k+1]+=v/(xi-xj)
        p=t
    lagrange.append(p)
rows=[[0,1,-2,3],[0,1,-1,0],[0,1,0,0],[0,1,1,0],[0,1,2,3],
      [0,0,2,-6],[0,0,2,6],[0,0,0,6]]
norms=[sum(abs(sum(x*y for x,y in zip(p,row))) for p in lagrange) for row in rows]
assert norms==[9,4,3,4,9,24,24,24]
def jets(width):
    M=Q("2.966")*Q("1.006e-9")
    return [up(M*c*(2/width)**k) for k,c in enumerate([9,24,24],1)]
roots=[]
for a,b in root_bounds:
    lo,hi=Q(a),Q(b)
    i=next(j for j in range(len(lengths)) if grid[j]<lo<hi<grid[j+1])
    l,r=grid[i:i+2]
    roots.append(dict(index=i,left=nodes[i],right=nodes[i+1],leftMargin=down(lo-l),
                      rightMargin=down(r-hi),jet345=jets(r-l)))
assert [r["index"] for r in roots]==[6798,10854]
print(json.dumps(dict(state=state_sha,time=time_sha,raw=cache_sha,anchor=anchor,end=end,
                      cells=len(lengths),minLength=down(min(lengths)),
                      lagrangeRowSums=[int(x) for x in norms],roots=roots,
                      allPieceJet345=jets(min(lengths))),indent=2))
