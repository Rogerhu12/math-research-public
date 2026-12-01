"""Certify a necessary non-affine change on each returned B1 endpoint using its flat material annulus."""
import argparse
from fractions import Fraction as Q
from itertools import combinations
import json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.optimize import linprog


def circle(a):
    d=1+a*a
    return (1-a*a)/d,2*a/d


def site(w,p,side):
    ct,st=circle(w);cp,sp=circle(p)
    # theta=2 atan(w), r=LENGTH*theta/pi on the upper disk. Both the
    # analytic constants and their source binary values obey 13<LENGTH<14.
    # Use w-w**3/3 <= atan(w) <= w and 3 < pi < 22/7.
    if not (2*13*(w-w**3/3)*7/22>Q(305,1000) and 2*14*w/3<Q(113,100)):
        raise ValueError('a witness ray left the flat part of the frozen material')
    return (side*st*cp,side*st*sp,-ct),(side*ct*cp,side*ct*sp,st)


def patterns():
    return [(Q(1,n),Q(j,9),side) for n in (20,16,13,11,9)
            for j in range(-8,10) for side in (-1,1)]


def probe(centres,widths,P,labels):
    pos,der=(np.array(x,float) for x in zip(*(site(*tag) for tag in labels),strict=True))
    den=widths+((pos[:,None]-centres[None])**2).sum(axis=2)
    raw=den**-3;d=6*(der@centres.T)/den**4
    Z=raw@P/raw.sum(axis=1)[:,None];V=(d@P-d.sum(axis=1)[:,None]*Z)/raw.sum(axis=1)[:,None]
    return np.stack([V[:,i]*V[:,j] for i,j in combinations_with_diagonal()],axis=1)


def combinations_with_diagonal():
    return ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))


def choose(values):
    # Floating optimization selects labels only. All reported lower bounds use
    # independently recomputed rational jet enclosures at these labels.
    scale=np.maximum(abs(values).max(axis=0),1.e-25);A=values/scale
    n=len(A);M=np.c_[np.r_[A,-A],-np.ones(2*n)]
    sol=linprog([0.]*6+[1.],A_ub=M,b_ub=np.r_[np.ones(n),-np.ones(n)],
                bounds=[(None,None)]*6+[(0.,None)],method='highs')
    if sol.success:
        weight=abs(sol.ineqlin.marginals[:n])+abs(sol.ineqlin.marginals[n:])
        residual=abs(A@sol.x[:6]-1.)
        leading=np.lexsort((np.arange(n),-residual,-weight))[:12]
    else:leading=np.unique(np.linspace(0,n-1,12,dtype=int))
    trials=[]
    for ids in combinations(leading,7):
        subset=A[list(ids)]
        _,sv,U=np.linalg.svd(subset.T,full_matrices=True)
        if sv[-1]<=1.e-15*max(1.,sv[0]):continue
        b=U[-1];score=abs(b.sum())/abs(b).sum()
        trials.append((float(score),tuple(map(int,ids))))
    # Include well spread rather than exclusively coactive sets if the LP degenerates.
    for k in range(19):
        ids=tuple(map(int,np.linspace(k,n-1-k,7,dtype=int)))
        trials.append((0.,ids))
    return list(dict.fromkeys(z[1] for z in sorted(trials,reverse=True)[:4]+trials[-4:]))


def exact_vector(label,centres,widths,P):
    s,ds=site(*label)
    w=[];dw=[]
    for c,h in zip(centres,widths,strict=True):
        z=h+sum((a-b)**2 for a,b in zip(s,c,strict=True))
        w.append(1/z**3);dw.append(6*sum(a*b for a,b in zip(ds,c,strict=True))/z**4)
    mass=sum(w);dtotal=sum(dw);v=[]
    for cp in zip(*P,strict=True):
        f=sum(a*b for a,b in zip(w,cp,strict=True))/mass
        v.append((sum(a*b for a,b in zip(dw,cp,strict=True))-dtotal*f)/mass)
    return tuple(v)


def determinant(table):
    a=[list(row) for row in table];last=1;sign=1;n=len(a)
    for k in range(n-1):
        i=next((i for i in range(k,n) if a[i][k]),None)
        if i is None:return 0
        if i!=k:a[i],a[k]=a[k],a[i];sign=-sign
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                v=pivot*a[i][j]-a[i][k]*a[k][j]
                a[i][j],rest=divmod(v,last)
                if rest:raise ArithmeticError('non-exact Bareiss quotient')
        last=pivot
    return sign*a[-1][-1]


def certify(sets,labels,model,P):
    sites=[[Q(float(x)) for x in c] for c in model['centres']]
    widths=list(map(lambda x:Q(float(x)),model['squared_radii']))
    controls=[[Q(float(x)) for x in p] for p in P]
    cache={};best=Q(0);witness=None;seen=0
    for ids in sets:
        for i in ids:
            if i not in cache:cache[i]=exact_vector(labels[i],sites,widths,controls)
        # For the TRUE degree-six signed minors, the dyad cancellation is the
        # cofactor identity of a 7-by-6 matrix. Only their magnitudes need enclosure.
        for bits in (64,128,224):
            Q0=1<<bits
            rows=[[round(Q0*cache[k][i]*cache[k][j]) for i,j in combinations_with_diagonal()] for k in ids]
            co=[];errs=[]
            for k in range(7):
                m=rows[:k]+rows[k+1:];co.append((-1)**k*determinant(m))
                scale=max(abs(z) for row in m for z in row)+1
                # Determinant expansion: 6! products, 6 one-factor perturbations
                # per product, each factor error <=1/2 and every factor < scale.
                errs.append(2160*scale**5)
            error=sum(errs);den=sum(map(abs,co))+error
            lower=max(Q(0),Q(abs(sum(co))-error,den));seen+=1
            if lower>best:
                best=lower;witness=dict(labels=[[str(x) for x in labels[k]] for k in ids],bits=bits,
                    integer_signed_minors=list(map(str,co)),absolute_minor_error_bounds=list(map(str,errs)))
            if lower>0 and error*10**10<den:break
    # Give a downward decimal rational and retain short integer minors permitting replay.
    scale=10**14;bound=(best*scale).__floor__()
    return dict(radial_material_Gram_error_lower=str(Q(bound,scale)),rules_out_tolerance=bound*10**6>scale,
                minimum_direction_tests=7,sets_tried=len(sets),determinant_enclosures=seen,
                exact_vectors_evaluated=len(cache),witness=witness)


def main(parent,output):
    out=Path(output);out.mkdir(parents=True,exist_ok=True)
    old=json.loads((parent/'summary.json').read_bytes())
    if (not old['complete'] or old['new_spatial_acceptances']!=0 or old['exclusive_scientific_ns']!=3237758771524
        or old['frozen_metric']!='R940B11-once-frozen-true-source-metric-46483652941-and-phase-dependent-closed-sphere-v1'):
        raise ValueError('expected both official rational B1 bodies on their original metric')
    model=old['rational_field']
    if model['power']!=3:raise ValueError('different positive rational kernels')
    centers=np.array(model['centres']);widths=np.asarray(model['squared_radii'])
    labels=patterns();state=dict(source_run=46739532659,parent_scientific_ns=old['exclusive_scientific_ns'],
        fixed_metric=old['frozen_metric'],rows=[],complete=False,exclusive_scientific_ns=0)
    def write():
        tmp=out/'state.tmp';tmp.write_text(json.dumps(state,allow_nan=False,separators=(',',':'))+'\n')
        tmp.replace(out/'summary.json')
    with np.load(parent/'two-full-rational-physical-endpoint-positions.npz',allow_pickle=False) as z:
        for name in ('best_observed_new_endpoint_body','independent_physical_image_proposal'):
            tag=old[name][1];P=z[tag]
            if not any(v['tag']==tag and 'union' in v for b in old['branches'] for v in b['complete_fields']):
                raise ValueError('true observed endpoint fields required')
            for k,t in ((0,0.),(3,1.)):
                start=perf_counter_ns()
                try:
                    proposal=choose(probe(centers,widths,P[k],labels))
                    result=certify(proposal,labels,model,P[k])
                    state['rows'].append(dict(body=tag,time=t,**result))
                finally:
                    state['exclusive_scientific_ns']+=perf_counter_ns()-start
                    write()
    state['complete']=True;write()
    print('R940B1_EXACT_ANNULUS_STRETCH_WITNESSES',json.dumps(dict(complete=True,rows=[
        {k:r[k] for k in ('body','time','radial_material_Gram_error_lower','rules_out_tolerance')}
        for r in state['rows']],exclusive_scientific_ns=state['exclusive_scientific_ns'])),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('parent',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();main(a.parent,a.out)
