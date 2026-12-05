"""Audit exact Bernstein side jets of the stored reference, without changing its evaluator."""
import json,sys,time
from fractions import Fraction as F
from pathlib import Path
import numpy as np

def end_jets(row,d,right):
    c=list(reversed(row)) if right else row
    sign=-1 if right else 1
    return [c[0],sign*5*(c[1]-c[0])/d,20*(c[2]-2*c[1]+c[0])/d**2]

def controls(a,b,d):
    return [a[0],a[0]+d*a[1]/5,a[0]+2*d*a[1]/5+d*d*a[2]/20,
            b[0]-2*d*b[1]/5+d*d*b[2]/20,b[0]-d*b[1]/5,b[0]]

def audit(c,breaks,periodic):
    knots=list(map(F.from_float,breaks.tolist()))
    n=len(knots)-1
    if c.shape[0]!=6 or c.shape[1]!=n:raise ValueError(('Expected quintic Bernstein patches',c.shape,n))
    if any(b<a for a,b in zip(knots,knots[1:])):raise ValueError('Nonmonotone knot sequence')
    positive=[i for i in range(n) if knots[i+1]>knots[i]]
    empty=n-len(positive)
    if not positive:raise ValueError('No physical polynomial interval')
    c=c[:,positive]
    knots=[knots[i] for i in positive]+[knots[positive[-1]+1]]
    n=len(positive)
    polys=[[F.from_float(float(v)) for v in c[:,j]] for j in range(n)]
    widths=[b-a for a,b in zip(knots,knots[1:])]
    left=[end_jets(p,h,False) for p,h in zip(polys,widths)]
    right=[end_jets(p,h,True) for p,h in zip(polys,widths)]
    highest=[F(0)]*3;peak=[None]*3;count=[0]*3;changes=[F(0)]*3
    nl=[v.copy() for v in left];nr=[v.copy() for v in right]
    for i in range(0 if periodic else 1,n):
        j=(i-1)%n
        for k in range(3):
            jump=right[j][k]-left[i][k]
            if jump:count[k]+=1
            if abs(jump)>highest[k]:
                highest[k]=abs(jump);peak[k]=(i,str(jump))
            nl[i][k]=nr[j][k]=(left[i][k]+right[j][k])/2
    for i in range(n):
        h=widths[i];new=controls(nl[i],nr[i],h)
        if end_jets(new,h,False)!=nl[i] or end_jets(new,h,True)!=nr[i]:raise ArithmeticError('Common Hermite reconstruction')
        differences=[a-b for a,b in zip(new,polys[i])]
        for k in range(3):
            changes[k]=max(changes[k],max(map(abs,differences)))
            differences=[(5-k)*(b-a)/h for a,b in zip(differences,differences[1:])]
    return dict(cells=n,zero_width_spans_ignored=empty,joins=n-int(not periodic),nonzero=count,worst=list(map(float,highest)),peak=peak,
                proposed_common_mean_jet_bernstein_bounds=list(map(str,changes)),rational_widths=True)

def main():
    folder,out=map(Path,sys.argv[2:4]);start=time.perf_counter();rows=[]
    def emit(kind,**fields):
        r=dict(kind=kind,seconds=time.perf_counter()-start,**fields);rows.append(r)
        (out/'summary.json').write_text(json.dumps(rows,allow_nan=False))
        print('REGISTERED_SEAM_EXACT',kind,json.dumps(r),flush=True)
    with np.load(folder/'outer-real-meridians-0.npz') as f:
        c=f['coeff'];knots=f['breaks'];C=c.reshape(6,len(knots)-1,-1)
        for i in range(C.shape[2]):emit('radial_support',component=i,**audit(C[:,:,i],knots,False))
    with np.load(folder/'outer-positive-field-0.npz') as f:
        for side in range(2):
            c=f[f'fixed_angular_patches_{side}'];n=c.shape[1];knots=np.r_[2*np.pi*np.arange(n)/n,2*np.pi]
            emit('frozen_periodic_section',side=side,**audit(c.reshape(6,n),knots,True))
    with np.load(folder/'complete-analytic-waist-0.000-4096.npz') as f:
        s,u,source,means=[f[k] for k in ('s','u','source','means')]
        if s[0]!=0 or source.shape!=(len(s),3,len(u),3) or means.shape!=(len(s),3,3):
            raise ValueError(('Unexpected native shoulder format',s.shape,u.shape,source.shape,means.shape))
        for i,cols,targets in ((0,[2],[0.]),(1,[0,1],[0.,0.]),(2,[2],[0.]),(1,[2],[1.])):
            raw=source[0,i][:,cols];m=means[0,i][cols]
            emit('waist_component',radial_order=i,components=cols,constant_angular_source=bool((raw==raw[:1]).all()),
                 source_oscillation=np.ptp(raw,axis=0).tolist(),actual_means=m.tolist(),means_match=bool(np.array_equal(m,targets)))
    emit('complete',material_reference_changed=False,new_physical_evaluations=0,new_pde_solves=0)
if __name__=='__main__':main()
