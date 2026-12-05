"""Restrict the two source cells crossing the actual polar blending interface before certifying the pure side."""
import json,sys
from fractions import Fraction as F
from itertools import groupby
from pathlib import Path

import numpy as np
from flint import ctx
import r939_enclose_the_normal_cone_of_the_one_remaining_spindle_radial_interval_before_bounding_its_normal_accelerations as nc

high=nc.high
h=nc.h
sub=high.sub
ref=high.ref
c=high.c
a=c.atlas


def restricted_coefficients(q,err,left,right):
    degree=q.shape[2]-1;scale=1<<27
    eye=np.array([[F(i==j) for j in range(degree+1)] for i in range(degree+1)],dtype=object)
    weights=[]
    for j in range(degree+1):
        v=eye
        for z in [left]*(degree-j)+[right]*j:v=(1-z)*v[:-1]+z*v[1:]
        if sum(v[0])!=1 or min(v[0])<0:raise ArithmeticError('invalid blossom')
        weights.append([int(x*scale) for x in v[0]])
    W=np.array(weights,dtype=np.int64)
    p=np.moveaxis(q,2,0)
    if int(np.max(abs(p)))*int(W.sum(axis=1).max())>=1<<61:raise OverflowError('restricted integer Bernstein product')
    out=(W@p.reshape(degree+1,-1))//scale
    out=np.moveaxis(out.reshape(p.shape),0,2)
    # Each exact restricted coefficient is a convex combination of original coefficients.
    # The separate errors are the original rounding, weight floors, and one final division.
    absol=np.abs(q).max(axis=(0,1,2))
    e=err+1+((degree+1)*absol+scale-1)//scale
    return out,e


def run(cfg,out):
    ctx.prec=144
    with np.load('input/movie-0.npz') as z:
        lim=a.frac(z['pole'])-a.frac(z['outer'])*a.frac(z['S'])
    with np.load('atlas/time-radial-fourier-enclosures.npz') as z:
        raw=[z[f'field_{j}'] for j in range(3)];e0=[z[f'error_{j}'] for j in range(3)]
        ss=list(map(a.frac,z['source_radial']));tt=list(map(a.frac,z['source_times']));ix=z['radial_indices']
    with np.load('repaired/normal-fields.npz') as z:rows=z['rows'];weights=z['coefficients']
    grid=[];f=[];errs=[];src=[]
    for i,si in enumerate(ix):
        sa,sb=ss[si:si+2];lo=max(sa,-lim);hi=min(sb,lim)
        if lo>=hi or (lo==sa and hi==sb):continue
        f.append([]);errs.append([])
        for j,field in enumerate(raw):
            v,ee=restricted_coefficients(field[:,:,i],e0[j],(lo-sa)/(sb-sa),(hi-sa)/(sb-sa))
            f[-1].append(v);errs[-1].append(ee)
        grid.append((lo,hi));src.append(int(si))
    if len(src)!=2:raise ValueError(('boundary-crossing intervals',src))
    report=dict(input=47495688726,source_cells=src,
                exact_intervals=[[str(l),str(r)] for l,r in grid],threshold=cfg['curvature_threshold'],rounds=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    B=cfg['curvature_threshold'];assert a.frac(B)<F('1.3875')
    base=cfg['base_sectors']
    pending=np.array([(e,0,i,0,j) for e in range(len(tt)-1) for i in range(2) for j in range(base)],np.int32)
    start=cfg.get('completed_level',-1)
    if start>=0:
        with np.load(f'previous/boundary-cell-level-{start}.npz') as record:
            assert list(record['source'])==src and int(record['n'])==base*2**start
            pending=record['boxes'].copy()
        report['recovered_pending']=len(pending);save()
    specs=[(a.frac(w),tuple(map(a.frac,[r[0],r[3],r[2],r[5]]))) for w,r in zip(weights,rows)]
    for level in range(start+1,cfg['levels']+1):
        n=base*2**level;table=h.endpoints(n,raw[0].shape[-3])
        trig=[ref.sine_cosine(n,r) for r in rows]
        remaining=[];proved=0;tested=0;affected=0;worst=0.;area=0.
        if level:
            kids=[]
            for dt in (0,1):
                for ds in (0,1):
                    for da in (0,1):
                        v=pending.copy()
                        v[:,1]=2*v[:,1]+dt;v[:,3]=2*v[:,3]+ds;v[:,4]=2*v[:,4]+da;kids.append(v)
            pending=np.vstack(kids)
        order=np.lexsort(tuple(pending[:,j] for j in [4,3,2,1,0]))
        for (ep,ti,i,ri),group in groupby(pending[order],key=lambda row:tuple(row[:4])):
            ids=np.array([w[4] for w in group],int)
            ta,tb=ref.restrict(tt,ep,ti,level);sa,sb=ref.restrict(grid[i],0,ri,level)
            sp=ref.exact_box(sa,sb);tp=ref.exact_box(ta,tb)
            charts=[ref.subpieces(ref.subpieces(v[ep],ti,level,0),ri,level,1) for v in f[i]]
            er=[v+3*level+(5-j)*level+j for j,v in enumerate(errs[i])]
            q=[h.elevate(v,5) for v in charts]
            pc=[sub.point_coeff(v) for v in charts]
            for first in range(0,len(ids),24):
                use=ids[first:first+24];seq=[(1,0),(0,1),(2,0),(1,1),(0,2)]
                mid=[sub.at(pc[j],use,n,p) for j,p in seq]
                J=[h.corner(q[j],er[j],p,table,n,use) for j,p in seq]
                for k,(coef,(cs,ws,ct,wt)) in enumerate(specs):
                    if not coef or sa>=cs+ws or sb<=cs-ws or ta>=ct+wt or tb<=ct-wt:continue
                    si,co=trig[k]
                    corr=ref.bump(tp,sp,((si[0,use],si[1,use]),(co[0,use],co[1,use])),rows[k])
                    if corr is None:continue
                    affected+=1
                    for l,w in enumerate(corr):
                        z=ref.add_vector(w,rows[k,8:11],weights[k])
                        fix=tuple(np.tile(b,(48,1)) for b in z);J[l]=c.add(J[l],fix)
                        mid[l]+=(z[0]+z[1])/2
                ev,axes=sub.principal(mid)
                worst=max(worst,float(np.max(abs(ev))))
                try:
                    ok=nc.run_batch(J,mid,axes,B,24)[0]
                except (AssertionError,ValueError,FloatingPointError,np.linalg.LinAlgError):
                    ok=h.controls_positive(J,mid,axes,B,24)
                good=int(ok.sum());tested+=len(use);proved+=good
                area+=good*float((tb-ta)*(sb-sa))/n
                remaining.extend((ep,ti,i,ri,v) for v in use[~ok])
        pending=np.asarray(remaining,np.int32).reshape(-1,5)
        np.savez_compressed(out/f'boundary-cell-level-{level}.npz',boxes=pending,n=n,source=src)
        rec=dict(level=level,tested=tested,proved=proved,remaining=len(pending),nonempty_correction_patches=affected,
                 midpoint_diagnostic=worst,certified_parameter_measure_over_2pi=area)
        report['rounds'].append(rec);save()
        print('BOUNDARY_SOURCE_CORE',level,json.dumps(rec),flush=True)
        if not len(pending):break
    report['completed_both_exact_pure_fragments']=len(pending)==0;save()


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
