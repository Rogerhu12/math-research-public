"""Adaptive signed-curvature enclosures on the unresolved pure-core rectangles only."""
import json,sys
from collections import defaultdict
from itertools import groupby
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from flint import arb,ctx
import r939_check_both_signs_of_the_principal_curvature_tensor_on_whole_spindle_parameter_boxes as c

a=c.atlas
add,sub,mul,neg,square=c.add,c.sub,c.mul,c.neg,c.square
T=c.T;Q=a.Q


def exact_box(lo,hi):
    return np.nextafter(float(lo),-np.inf),np.nextafter(float(hi),np.inf)


def fixed(x):
    return np.asarray(x),np.asarray(x)


def pow_positive(z,n):
    z=(np.maximum(z[0],0),np.maximum(z[1],0))
    if n==1:return z
    if n==2:return square(z)
    if n==3:return mul(square(z),z)
    if n==4:return square(square(z))
    raise ValueError(n)


def stimes(x,k):
    return mul(x,fixed(k))


def sine_cosine(n,row):
    u=a.av(a.frac(row[1]));ss=[];cc=[]
    for j in range(n):
        phase=arb((2*j+1)*arb.pi()/n-u,arb.pi()/n)
        for fun,out in [(phase.sin(),ss),(phase.cos(),cc)]:
            # Rational-radius outer interval. Include at least one final binary unit.
            lo=np.nextafter(float(fun.lower()),-np.inf)
            hi=np.nextafter(float(fun.upper()),np.inf)
            if not (fun>a.av(a.frac(lo)) and fun<a.av(a.frac(hi))):
                raise ArithmeticError('trigonometric box')
            out.append((lo,hi))
    return tuple(np.array(p).T for p in (ss,cc))


def bump(tlim,slim,trig,r):
    st,ut,tt,ws,wu,wt,ls,lu=r[:8]
    ds=sub(slim,fixed(st));si,co=trig
    ct=pow_positive(sub(fixed(1.),square(mul(sub(tlim,fixed(tt)),exact_box(1/a.frac(wt),1/a.frac(wt))))),4)
    if ct[1]==0:return None
    wr=exact_box(1/a.frac(ws)**2,1/a.frac(ws)**2);wa=exact_box(1/a.frac(wu)**2,1/a.frac(wu)**2)
    z=sub(sub(fixed(1.),mul(square(ds),wr)),stimes(mul(sub(fixed(1.),co),wa),2.))
    q=pow_positive(z,4);qd=stimes(pow_positive(z,3),4.);qdd=stimes(pow_positive(z,2),12.)
    zs=stimes(mul(ds,wr),-2.);zu=stimes(mul(si,wa),-2.)
    g=add(stimes(ds,ls),stimes(si,lu));gu=stimes(co,lu);g2=square(g)
    qs=mul(qd,zs);qu=mul(qd,zu)
    qss=sub(mul(qdd,square(zs)),stimes(mul(qd,wr),2.))
    qsu=mul(qdd,mul(zs,zu))
    quu=sub(mul(qdd,square(zu)),stimes(mul(qd,mul(co,wa)),2.))
    h=stimes(g2,.5);hs=stimes(g,ls);hu=mul(g,gu)
    J=[add(mul(hs,q),mul(h,qs)),add(mul(hu,q),mul(h,qu)),
       add(add(mul(square(fixed(ls)),q),stimes(mul(hs,qs),2.)),mul(h,qss)),
       add(add(add(mul(stimes(gu,ls),q),mul(hs,qu)),mul(hu,qs)),mul(h,qsu)),
       add(add(mul(sub(square(gu),mul(g,stimes(si,lu))),q),stimes(mul(hu,qu),2.)),mul(h,quu))]
    return [mul(v,ct) for v in J]


def add_vector(X,r,weight):
    return np.stack([mul(X,mul(fixed(weight),fixed(k)))[0] for k in r],axis=-1),np.stack(
             [mul(X,mul(fixed(weight),fixed(k)))[1] for k in r],axis=-1)


def subpieces(table,index,level,axis):
    p=np.moveaxis(table,axis,0)
    for l in range(level-1,-1,-1):p=c.split(p)[(index>>l)&1]
    return np.moveaxis(p,0,axis)


def restrict(t,n,i,level):
    h=(t[n+1]-t[n])/2**level
    return t[n]+i*h,t[n]+(i+1)*h


def jets(q,err,orders,tables,n,ids):
    tab=[v[:,ids] for v in tables]
    controls=[c.angular(q,err,p,tab,len(ids)) for p in range(max(orders)+2)]
    mags=(abs(q).reshape(-1,*q.shape[-3:]).max(axis=0)+err)
    h=c.up(np.pi/n+2e-15);k=np.arange(q.shape[-3],dtype=np.int64)
    result=[]
    for p in orders:
        m1=np.maximum(abs(controls[p+1][0]),abs(controls[p+1][1]))
        m2=(mags*(k**(p+2))[:,None,None]).sum(axis=(0,2))/Q
        if np.max(m2)>1e8:raise OverflowError('angular variation')
        tail=c.up((h*m1+.5*h*h*m2)*1.0000000000001+2e-12)
        result.append((c.down(controls[p][0]-tail),c.up(controls[p][1]+tail)))
    return result


def run(cfg,out):
    ctx.prec=144
    with np.load('atlas/time-radial-fourier-enclosures.npz') as z:
        f=[z[f'field_{i}'] for i in range(3)];e=[z[f'error_{i}'] for i in range(3)]
        s=list(map(a.frac,z['source_radial']));t=list(map(a.frac,z['source_times']));ix=z['radial_indices']
    with np.load('repaired/normal-fields.npz') as z:
        rows=z['rows'];cw=z['coefficients']
    start=cfg.get('completed_level',0)
    if start:
        with np.load(f'previous/pending-pure-core-{start}.npz') as z:
            pending=z['boxes'].copy()
            if int(z['level'])!=start or int(z['n'])%2**start:
                raise ValueError('subdivision coordinates do not agree with the recorded level')
            na=int(z['n'])//2**start
    else:
        with np.load('boxes/remaining-pure-core-boxes.npz') as z:
            old=z['boxes'];na=int(z['sectors'])
        pending=np.column_stack([old[:,:3],np.zeros(len(old),dtype=np.int32),old[:,3]])
    report=dict(parent=cfg['source_run'],source_boxes=len(pending),initial_level=start,rounds=[])
    B=cfg['curvature_threshold']
    for level in range(start+1,cfg['depth']+1):
        # Split all three coordinates independently; a child outside all normal supports is tested with just the core.
        n=na*2**level;tables=c.lookup(n,f[0].shape[-3])
        trig=[sine_cosine(n,r) for r in rows]
        # Group angular sectors before subdividing the two nonperiodic variables.
        order=np.lexsort(tuple(pending[:,j] for j in [4,3,2,1,0]))
        remaining=[];allcount=0;proved=0;correction_gated=0
        for (ep,ti,i,ri),g in groupby(pending[order],key=lambda x:tuple(x[:4])):
            base_ids=np.array([x[4] for x in g],dtype=int)
            ids=np.sort(np.r_[2*base_ids,2*base_ids+1])
            for ht in range(2):
                jt=2*ti+ht
                ta,tb=restrict(t,ep,jt,level+1)
                jtfields=[subpieces(v[ep,:,i],jt,level+1,0) for v in f]
                for hr in range(2):
                    jr=2*ri+hr
                    sa,sb=restrict(s,ix[i],jr,level)
                    vals=[subpieces(v,jr,level,1) for v in jtfields]
                    err=[q+(level+1)*3+level*(5-j) for j,q in enumerate(e)]
                    U,UU=jets(vals[0],err[0],[1,2],tables,n,ids)
                    P,SU=jets(vals[1],err[1],[0,1],tables,n,ids)
                    SS=jets(vals[2],err[2],[0],tables,n,ids)[0]
                    field=[P,U,SS,SU,UU];sp=exact_box(sa,sb);tp=exact_box(ta,tb)
                    for j,r in enumerate(rows):
                        if cw[j]==0:continue
                        center,ws,tc,wt=map(a.frac,[r[0],r[3],r[2],r[5]])
                        if sa>=center+ws or sb<=center-ws or ta>=tc+wt or tb<=tc-wt:continue
                        si,co=trig[j]
                        corr=bump(tp,sp,((si[0,ids],si[1,ids]),(co[0,ids],co[1,ids])),r)
                        if corr is None:continue
                        correction_gated+=len(ids)
                        field=[add(dq,add_vector(addition,r[8:11],cw[j])) for dq,addition in zip(field,corr)]
                    ok=c.curv(*field,B);allcount+=len(ok);proved+=int(ok.sum())
                    remaining.extend((ep,jt,i,jr,j) for j in ids[~ok])
        pending=np.asarray(remaining,dtype=np.int32).reshape(-1,5)
        row=dict(level=level,cells=allcount,certified=proved,unresolved=len(pending),t_sectors=2**(1+level)*len(t[:-1]),
                 n=n,radial_subcells=2**level,corrected_trials=correction_gated)
        report['rounds'].append(row)
        np.savez_compressed(out/f'pending-pure-core-{level}.npz',boxes=pending,level=level,n=n)
        (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
        print('REFINED_PURE_CORE',json.dumps(row),flush=True)
        if len(pending)==0:break
    return report


if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());run(cfg,Path(sys.argv[2]))
