"""Build an exactly C2 definition for the inner two meridians and both periodic angular sources."""
from fractions import Fraction as F
from bisect import bisect_right
from pathlib import Path
import json,time,sys
import numpy as np
from scipy.interpolate import BPoly
from r939_audit_the_exact_dyadic_second_order_joins_and_both_true_reflection_traces_of_the_fixed_spindle_reference import end_jets,controls

def split(c,t):
    rows=[list(c)]
    for _ in range(1,len(c)):
        r=rows[-1];rows.append([(1-t)*a+t*b for a,b in zip(r,r[1:])])
    return [r[0] for r in rows],[r[-1] for r in reversed(rows)]

def clipped(c,a,b):
    if b<1:c,_=split(c,b)
    if a>0:_,c=split(c,a/b)
    return c

def difference(c,k,h):
    out=list(c)
    for j in range(k):out=[(5-j)*(b-a)/h for a,b in zip(out,out[1:])]
    return out

def amend(old,knots,*,periodic=False,merge=F(1,10**11)):
    # Use exact dyadic coordinates in the saved interval. A periodic chart is later evaluated as period times normalized angle.
    raw=list(map(F.from_float,knots.tolist()));inds=[i for i in range(len(raw)-1) if raw[i+1]>raw[i]]
    if any(b<a for a,b in zip(raw,raw[1:])):raise ValueError('Negative knot span')
    grid=[raw[j] for j in inds]+[raw[inds[-1]+1]]
    polys=[[F.from_float(float(v)) for v in old[:,j]] for j in inds]
    n=len(polys);start=0;clusters=[]
    for j in range(n):
        if grid[j+1]-grid[j]>merge:
            clusters.append((start,j));start=j+1
    clusters.append((start,n))
    knots2=[];jets=[];flat=0
    for ix,(a,b) in enumerate(clusters):
        s=grid[a] if a==0 else grid[b] if b==n else (grid[a]+grid[b])/2
        cand=[]
        if a>0:cand.append(end_jets(polys[a-1],grid[a]-grid[a-1],True))
        if b<n:cand.append(end_jets(polys[b],grid[b+1]-grid[b],False))
        if len(cand)==0:raise ArithmeticError('No neighboring regular interval')
        knots2.append(s);jets.append([sum(col)/len(cand) for col in zip(*cand)])
        flat+=b-a
    if periodic:
        shared=[(a+b)/2 for a,b in zip(jets[0],jets[-1])]
        jets[0]=jets[-1]=shared
    # The mathematical primary data are single jets and rational knots, never rounded Bernstein controls.
    new=[controls(jets[i],jets[i+1],b-a) for i,(a,b) in enumerate(zip(knots2,knots2[1:]))]
    for i,p in enumerate(new):
        d=knots2[i+1]-knots2[i]
        if end_jets(p,d,False)!=jets[i] or end_jets(p,d,True)!=jets[i+1]:raise ArithmeticError('Common-jet reconstruction')
    stats={size:[F(0)]*3 for size in ('regular','merged')};loc={size:[None]*3 for size in stats}
    grid_all=sorted(set(grid)|set(knots2))
    for a,b in zip(grid_all,grid_all[1:]):
        mid=(a+b)/2;i=bisect_right(grid,mid)-1;j=bisect_right(knots2,mid)-1
        h=grid[i+1]-grid[i];d=knots2[j+1]-knots2[j];tag='merged' if h<=merge else 'regular'
        # Differentiate BEFORE restriction. This avoids artificial cancellation loss on one-ulp evaluation intervals.
        for k in range(3):
            oldp=clipped(difference(polys[i],k,h),(a-grid[i])/h,(b-grid[i])/h)
            newp=clipped(difference(new[j],k,d),(a-knots2[j])/d,(b-knots2[j])/d)
            score=max(abs(x-y) for x,y in zip(oldp,newp))
            if score>stats[tag][k]:stats[tag][k]=score;loc[tag][k]=(i,float(a),float(b))
    document=dict(knots=list(map(str,knots2)),jets=[[str(x) for x in v] for v in jets],periodic=periodic)
    measures=dict(old_nonempty=n,regular_new=len(new),short_spans_removed=flat,total_removed_width=str(sum((b-a for a,b in zip(grid,grid[1:]) if b-a<=merge),F(0))),
                  mixed_cluster_width=str(max(grid[b]-grid[a] for a,b in clusters)),
                  input_period=str(grid[-1]-grid[0]),exact_bounds={q:list(map(str,v)) for q,v in stats.items()},worst_sites=loc)
    return document,measures

class Shared:
    """Floating evaluation of a uniquely specified rational Hermite function and its actual derivatives."""
    def __init__(self,definitions,periodic):
        self.periodic=periodic;self.components=[]
        for doc in definitions:
            g=list(map(F,doc['knots']));j=[list(map(F,row)) for row in doc['jets']]
            if periodic and j[0]!=j[-1]:raise ArithmeticError('Nonperiodic trace')
            b=[controls(j[i],j[i+1],v-u) for i,(u,v) in enumerate(zip(g,g[1:]))]
            self.components.append(BPoly(np.array(b,dtype=float).T,np.array(g,dtype=float),extrapolate='periodic' if periodic else False))
    def __call__(self,z,nu=0):
        result=[p(z,nu=nu) for p in self.components]
        return result[0] if self.periodic and len(result)==1 else np.stack(result,axis=-1)

def main():
    folder,out=map(Path,sys.argv[2:4]);start=time.perf_counter();book=[];model={}
    def add(name,values):
        docs=[]
        for i,(c,g,periodic) in enumerate(values):
            d,m=amend(c,g,periodic=periodic);docs.append(d)
            r=dict(kind='reseal',seconds=time.perf_counter()-start,source=name,slot=i,**m)
            book.append(r);(out/'summary.json').write_text(json.dumps(book))
            print('REGISTERED_MERGED_JETS reseal',json.dumps(dict(r,exact_bounds={k:[float(F(x)) for x in v] for k,v in m['exact_bounds'].items()})),flush=True)
        model[name]=docs
    with np.load(folder/'outer-real-meridians-0.npz') as m:
        g=m['breaks'];p=m['coeff'].reshape(6,len(g)-1,-1)
        add('meridians',[(p[:,:,i],g,False) for i in range(p.shape[2])])
    with np.load(folder/'outer-positive-field-0.npz') as m:
        for j in range(2):
            c=m[f'fixed_angular_patches_{j}'];n=c.shape[1]
            add(f'angular_{j}',[(c.reshape(6,n),np.r_[2*np.pi*np.arange(n)/n,2*np.pi],True)])
    name='rational-shared-hermite-spindle-input.json'
    (out/name).write_text(json.dumps(model,separators=(',',':'))+'\n')
    import hashlib
    v=(out/name).read_bytes();r=dict(kind='complete',seconds=time.perf_counter()-start,
        model=dict(name=name,bytes=len(v),sha256=hashlib.sha256(v).hexdigest()),new_physical_evaluations=0,previous_reference_unchanged=True)
    book.append(r);(out/'summary.json').write_text(json.dumps(book));print('REGISTERED_MERGED_JETS complete',json.dumps(r),flush=True)
if __name__=='__main__':main()
