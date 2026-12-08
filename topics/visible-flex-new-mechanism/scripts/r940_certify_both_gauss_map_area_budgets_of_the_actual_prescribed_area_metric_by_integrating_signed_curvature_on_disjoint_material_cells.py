"""Price signed curvature integrals directly, retaining only disjoint positive contributions."""
import json
import math
from pathlib import Path
import time
import numpy as np
import r940_enclose_the_curvature_and_positive_gaussian_area_of_the_complete_fourier_and_quintic_torus_metric as core


def signed_integrals(ev,x,y):
    C,B=ev.values(x,y)
    z,ar=core.tensor(C,False,ev.nx,ev.ny)
    f0=(z*ar).d[0]
    z,ar=core.tensor(B,True,ev.nx,ev.ny)
    joint=z*ar
    # Iterated 1D midpoint inequality on [-1,1]^2. Each 1/6 is the exact
    # second-moment constant for one normalized integral.
    loss=core.widen((joint.d[3].mag()+joint.d[5].mag())/6)
    return core.dn(core.dn(f0.m-f0.r)-loss)


def main():
    start=time.monotonic()
    inp=np.load(next(Path('resolvent').rglob('new-area-preserving-implicit-torus-target-and-original-input.npz')))
    c,v=inp['base'],inp['controls'];r,s=v.shape;i,j=np.indices((r,s)).reshape(2,-1)
    first=core.Coeff(c,v,1);val=[]
    for lo in range(0,len(i),256):
        X=first.values(i[lo:lo+256],j[lo:lo+256])[0]
        t,a=core.tensor(X,False,r,s)
        val.extend((t*a).d[0].m.tolist())
    rank=np.argsort(-np.asarray(val));rank=rank[np.asarray(val)[rank]>0]
    logs=[];chosen=None
    for sub in (4,8,16,32,64):
        ev=core.Coeff(c,v,sub);im,jm=np.indices((sub,sub)).reshape(2,-1);score=0.;rows=[];n=0;tried=0
        # Each parent chosen from its center appears at most once; the ranking only
        # chooses a subset. The accumulation itself uses whole disjoint subsquares.
        for group in np.array_split(rank,max(1,math.ceil(len(rank)*sub*sub/1800))):
            if not len(group):continue
            x=(i[group,None]*sub+im).ravel();y=(j[group,None]*sub+jm).ravel()
            for q in range(0,len(x),1024):
                a,b=x[q:q+1024],y[q:q+1024];tried+=len(a)
                try:lb=signed_integrals(ev,a,b)
                except ArithmeticError:continue
                good=lb>0
                if good.any():
                    piece=core.dn(float(lb[good].sum())*(1.-1e-11)/int(ev.nx*ev.ny))
                    score=core.dn(score+piece);n+=int(good.sum())
                    rows.extend(zip(a[good].tolist(),b[good].tolist()))
            if score>14.:break
        logs.append([sub,tried,n,float(score)]);print('SIGNED MASS',logs[-1],flush=True)
        if score>13.:
            chosen=dict(sub=int(sub),positive_material_subcells=n,total_tested=tried,
                        positive_mass_lower=float(score),negative_mass_lower=float(score))
            np.savez_compressed('selected-disjoint-positive-gauss-area-cells.npz',
                 subdivision=sub,material_cells=np.array(rows,dtype=np.int32),source_grid=v.shape)
            break
    if chosen is None:raise ArithmeticError(('undecided signed integration budget',logs))
    chosen.update(history=logs,seconds=time.monotonic()-start,scale='any positive constant on this metric',
                  argument='integral positive part >= sum of positive signed cell integrals; total signed curvature on T2 equals zero')
    Path('true-gauss-area-budget-from-signed-cell-integrals.json').write_text(json.dumps(chosen))
    print('RESULT '+json.dumps(chosen,separators=(',',':')),flush=True)
if __name__=='__main__':main()
