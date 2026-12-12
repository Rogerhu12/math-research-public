"""Change the scale on each physical time interval containing a genuine focal overload, preserving the actual initial image."""
from fractions import Fraction as F
from pathlib import Path
import json
import os
import subprocess
import time

import numpy as np
import actual_registered_ninth_family as original
import attained_dyadic_world_continuous_verifier as cover
import reach_preserving_registered_affine_parent as parent
from selected_registered_world_after_the_material_disks import RUN, HASH, CHART

VERIFY='continuous_focal_and_double_normal_check_on_the_actual_registered_ninth_world.json'
OUT='piecewise_positive_physical_scales_and_rolling_certificates_on_the_registered_ninth_world.json'
PAR='certified_per_slab_scales_and_frozen_full_initial_metric_on_the_ninth_world.npz'
UNIT=1<<13
GROW=(0,1,2,4,8,12,16,24,32,48,64,96,128,192,256)


def cap_for(cap,a):
    x=cap*UNIT/a
    n=-(-x.numerator*10**8//x.denominator)
    return F(n,10**8)


def certificate_key(row):
    return int(row[0]),int(row[1])


def run_cell(j,cap,a,stats,stop):
    # Round upward, so the certified radius covers the nominal rational threshold.
    effort=stop-time.time()-25
    if effort<=0:raise TimeoutError
    threshold=cap_for(cap,a);tag=2**32
    Path('chosen-full-step-slabs.txt').write_text(f'{j} {tag}\n')
    subprocess.run(['./c4reach',str(threshold.numerator),str(threshold.denominator)],check=True,timeout=effort)
    row=list(map(int,stats.read_text().splitlines()[-1].split()))
    if certificate_key(row)!=(j,tag):raise ArithmeticError('returned a different physical time cell')
    return row


def load(p):
    K,tk,den,ep=original.restore(p)
    R=json.loads((p/VERIFY).read_text())
    if (R['source'],R['zip'])!=(RUN,HASH) or not R['finished'] or R['strict_failures']!=2:
        raise ValueError('wrong pair of strictly failing contact witnesses')
    cap=F(*ep['D_rational']);lower=F(*ep['D_lower_rational'])
    if F(*R['radius_upper'])*10!=cap or F(*R['radius_necessary'])*10!=lower:raise ValueError('wrong diameter normalization')
    d=json.loads((p/parent.CHART_DATA).read_text())
    b=json.loads((p/'released_terminal_material_labels_on_the_certified_two_end_physical_torus.json').read_text())
    with np.load(p/parent.CHART_MEM,allow_pickle=False) as z:
        if int(z['denominator'])!=parent.chart.DEN or not np.array_equal(b['nodes'],z['nodes']):raise ValueError('wrong chart')
        layers=z['layers'].copy()
    if not d['finished'] or not all(parent.clock.valid(x,b['guards']) for x in d['patches']) or any(np.any(x[0]) or min(parent.chart.diagonal_bound(x))<=0 for x in layers):
        raise ValueError('invalid positive registration')
    witnesses=json.loads((p/original.REPORT).read_text())['signed']
    if sorted(int(g['sign']) for g in witnesses)!=[-1,1]:raise ValueError('missing attained signed witnesses')
    return K,tk,den,ep,R,cap,lower,parent.clock.Clock(list(layers),d['patches']),np.asarray(b['nodes']),witnesses


def gain_on(line,u):
    for v,w,a,b in line:
        if u<=w+1e-13:
            x=min(1.,max(0.,(u-v)/(w-v)))
            return ((1-x)*a+x*b)/UNIT
    raise ArithmeticError('time law undefined')


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,tk,den,ep,R,cap,lower,layers,tn,guards=load(p);cover.DEN=den;cover.OUT=o
    stop=int(os.environ['BOUR_SCIENCE_START'])+318*60
    cover.prove(K,ep,[],stop,{},lambda:None)
    binary=o/'world-time-spline-sites.bin';stats=o/'continuous-new-full-step-slab-counts.txt'
    with binary.open('wb') as f:
        for a in K:(a.astype('<f8')/den).tofile(f)
    leaves={};fail=[];tests=[];hot={}
    D=dict(finished=False,source=RUN,source_sha=HASH,chart=CHART,original_endpoint=ep,
           actual_failed_witnesses=R['witnesses'],unit=UNIT,certificates=leaves,tests=tests)
    def save():(o/OUT).write_text(json.dumps(D))
    for r in R['witnesses']:
        if r.get('cap_failure'):
            hot.setdefault(int(r['knot']),[]).append(r)
    active=list(dict.fromkeys([0,*sorted(hot),len(tk)-2,*range(len(tk)-1)]))
    width=K[0].size*8
    try:
        for j in active:
            intervals=[(0,1,0)];kept=[]
            while intervals:
                start,end,depth=intervals.pop(0);denom=1<<depth
                if time.time()>stop-60:raise TimeoutError
                if depth:
                    if int(np.max(np.abs(K[j:j+2])))*denom>=2**53:raise ArithmeticError('integer subdivision would exceed the exact mantissa')
                    left=(denom-start)*K[j]+start*K[j+1];right=(denom-end)*K[j]+end*K[j+1]
                    if max(np.max(np.abs(left)),np.max(np.abs(right)))>=2**53:
                        raise ArithmeticError('subinterval endpoint needs more than 53 exact mantissa bits')
                    with binary.open('r+b') as f:
                        f.seek(j*width);(left.astype('<f8')/(den*denom)).tofile(f);(right.astype('<f8')/(den*denom)).tofile(f)
                options=GROW
                if j==0 and start==0:options=(0,)
                passed=False
                for extra in options:
                    if depth==0 and any(int(v.get('working_lower',0))*UNIT>(UNIT+extra)*int(v.get('unit',10**10)) for v in hot.get(j,[])):
                        continue
                    a=UNIT+extra;row=run_cell(j,cap,a,stats,stop)
                    tests.append([j,start,end,depth,a,row]);passed=not(row[5] or row[-1])
                    if passed:
                        kept.append([start,end,depth,a]);break
                if not passed:
                    if j==0 and start==0 and depth<6:
                        intervals=[(2*start,start+end,depth+1),(start+end,2*end,depth+1)]+intervals
                    else:fail.append([j,start,end,depth])
            if j==0:
                with binary.open('r+b') as f:
                    f.seek(j*width);(K[j:j+2].astype('<f8')/den).tofile(f)
            leaves[str(j)]=kept;D['failures']=fail;save()
            if j in hot or len(leaves)%40==0:print('actual corrected radius by physical slab',j,kept,flush=True)
    except (TimeoutError,subprocess.TimeoutExpired):
        D['time_limit']=True;save();return
    finally:binary.unlink(missing_ok=True)
    if fail:
        holes={f[0] for f in fail}
        certified=[j for j in range(len(tk)-1) if str(j) in leaves and j not in holes]
        D.update(finished=True,continuous=False,fully_covered_original_slabs=certified)
        save();print('remaining physical contact intervals',fail,'independently covered old slabs',len(certified),flush=True);return
    if len(leaves)!=len(tk)-1:raise ArithmeticError('incomplete radius cover')
    path=[];pieces=[]
    for j in range(len(tk)-1):
        for v,w,k,g in sorted(leaves[str(j)],key=lambda z:F(z[0],1<<z[2])):
            pieces.append((j,F(v,1<<k),F(w,1<<k),g))
    knot=[pieces[0][3]]+[max(a[3],b[3]) for a,b in zip(pieces,pieces[1:])]+[pieces[-1][3]]
    if knot[0]!=UNIT:raise ArithmeticError('initial scale changed')
    law={j:[] for j in range(len(tk)-1)}
    for i,(j,v,w,a) in enumerate(pieces):
        if min(knot[i:i+2])<a:raise ArithmeticError('invalid physical transfer')
        law[j].append([float(v),float(w),knot[i],knot[i+1]])
        path.append([j,v.numerator,v.denominator,w.numerator,w.denominator,knot[i],knot[i+1]])
    terminal=knot[-1]*parent.DEN//UNIT
    if terminal*UNIT!=knot[-1]*parent.DEN:raise ArithmeticError('inexact physical endpoint')
    end=parent.registered_ends(K,den,ep,layers,guards,terminal*np.eye(3,dtype=np.int64))
    if any(not isinstance(v,int) for row in path for v in row):raise ArithmeticError('nonintegral scale storage')
    np.savez_compressed(o/PAR,source=RUN,chart=CHART,scale_unit=UNIT,pieces=np.array(path,np.int64))
    D.update(continuous=True,endpoint=end,law=path);save()
    q=np.unique(np.vstack([parent.core.parent.points((67,71),.561),parent.core.parent.points((61,67),.791),
                parent.core.parent.points((47,53),.381),*(np.asarray(v['q']) for v in guards)]),axis=0)
    T=np.unique(np.r_[tk,(tk[1:]+tk[:-1])/2,tn,(np.arange(151)+.321)/151,(np.arange(127)+.845)/127])
    init=parent.physics(K,tk,den,layers,tn,q,0.)
    white=np.linalg.inv(np.linalg.cholesky(init@init.swapaxes(1,2)))
    low=np.full(2,np.inf);high=np.zeros(2)
    for t in T:
        j,h=parent.chart.at(t,tk);scale=gain_on(law[j],h)
        z=white@parent.physics(K,tk,den,layers,tn,q,t);g=z@z.swapaxes(1,2)
        gap=np.hypot(g[:,0,0]-g[:,1,1],2*g[:,0,1]);tr=g[:,0,0]+g[:,1,1]
        m=.5*(tr-gap).min();M=.5*(tr+gap).max()
        low=np.minimum(low,[m,scale**2*m]);high=np.maximum(high,[M,scale**2*M])
    D.update(finished=True,grid=[len(T),len(q)],lower=low.tolist(),upper=high.tolist());save()
    print('scaled actual ninth world',max(knot)/UNIT,D['grid'],low,high,end,flush=True)


if __name__=='__main__':main()
