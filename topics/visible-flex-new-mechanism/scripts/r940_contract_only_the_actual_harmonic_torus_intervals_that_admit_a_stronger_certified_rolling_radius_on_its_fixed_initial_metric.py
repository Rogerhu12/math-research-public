"""Permit true spatial contraction at the tensor peaks by certifying larger tubes on the affected physical intervals."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import os
import subprocess
import time
import numpy as np
from flint import ctx
import repaired_harmonic_world as harmonic

repair=harmonic.repair
parent=repair.parent
UNIT=repair.UNIT
RUN=48941024517
HASH='dbb6c56f5f1689c610d2e3be277e0e29a0487ebe6be4bb2c9a3269b1a367153e'
OUT='selective_interval_contractions_with_a_larger_true_parent_rolling_radius_and_one_frozen_initial_metric.json'
PAR='positive_time_scales_after_certifying_stronger_tubes_on_only_the_high_strain_intervals.npz'


def clock_time(knots,j,s):
    if s==0:return float(knots[j])
    if s==1:return float(knots[j+1])
    return float(knots[j]+float(s)*(knots[j+1]-knots[j]))


def unpack(d,knots):
    cells=[];old=[];times=[]
    for j,i,b,u,v,g,h in d['law']:
        a=F(i,b);z=F(u,v)
        found=[w for l,r,k,w in d['certificates'][str(j)] if F(l,1<<k)==a and F(r,1<<k)==z]
        if len(found)!=1 or min(g,h)<found[0]:raise ValueError('stored scale could not be linked to its certified radius')
        if old and (old[-1]!=g or times[-1]!=clock_time(knots,j,a)):raise ValueError('physical time gap')
        if not old:old.append(g);times.append(clock_time(knots,j,a))
        old.append(h);times.append(clock_time(knots,j,z));cells.append((j,a,z,found[0]))
    if old[0]!=UNIT or old[-1]!=UNIT or times[0]!=0 or times[-1]!=1 or np.min(np.diff(times))<=0:
        raise ValueError('wrong end geometry')
    return cells,np.array(old,dtype=np.int64),np.array(times)


def generalized(T):
    G=T@T.swapaxes(1,2);g=G[:,0,0]+G[:,1,1];d=np.hypot(G[:,0,0]-G[:,1,1],2*G[:,0,1])
    return .5*(g-d),.5*(g+d)


def endpoint_prices(K,den,ep,guards):
    old=parent.clock.old;old.cert.DEN=den
    cap=F(*ep['D_rational'])
    X,Y=[old.cert.exact_point(K[-1],q) for q in ep['terminal_pair']]
    ds=sum((a-b)**2 for a,b in zip(X,Y));unit=10**13
    chord=F(isqrt(ds.numerator*unit**2//ds.denominator),unit)
    data=[]
    for g in guards:
        x,y=[[old.cert.exact_point(k,p) for p in g['q']] for k in (K[0],K[-1])]
        data.append((x,np.asarray(y,dtype=object),np.asarray(g['weights'],dtype=np.int64),int(g['sign'])))
    cache={}
    def price(k):
        if k in cache:return cache[k]
        s=F(int(k),UNIT);image=(s*chord-cap)/2;ans=[]
        for x,y,w,sign in data:
            d=old.macros.rigorous(x,s*y,w,sign)/cap;ans.append([sign,d.numerator,d.denominator])
        res=dict(valid=all(10*n>3*b for _,n,b in ans) and image>0,signed=ans,
                 image=[image.numerator,image.denominator],terminal_scale=[s.numerator,s.denominator])
        cache[k]=res;return res
    return price


def stronger_radius(K,den,cap,cell,a,binary,stats,stop):
    j,v,w,known=cell
    if a>=known:raise ValueError('redundant old reach test')
    d=max(v.denominator,w.denominator)
    if d&(d-1) or int(np.max(abs(K[j:j+2])))*d>=2**53:raise OverflowError('dyadic time section cannot be represented exactly')
    left=int(v*d);right=int(w*d)
    controls=np.stack([(d-left)*K[j]+left*K[j+1],(d-right)*K[j]+right*K[j+1]])
    width=K[0].size*8
    try:
        if d!=1:
            with binary.open('r+b') as f:
                f.seek(j*width);(controls.astype('<f8')/(d*den)).tofile(f)
        return repair.run_cell(j,cap,a,stats,stop)
    finally:
        if d!=1:
            with binary.open('r+b') as f:
                f.seek(j*width);(K[j:j+2].astype('<f8')/den).tofile(f)


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=180
    d=json.loads((p/harmonic.OUT).read_text())
    if not d.get('finished') or not d.get('continuous') or d['source']!=harmonic.RUN or not d['endpoint']['valid']:
        raise ValueError('different repaired harmonic world')
    K,tk,den,ep,_,cap,_,c,cn,guards=harmonic.read(p)
    with np.load(p/harmonic.PAR,allow_pickle=False) as z:
        if int(z['source'])!=harmonic.RUN or int(z['chart'])!=0 or z['pieces'].tolist()!=d['law']:raise ValueError('incorrect physical scale law')
    cells,old,nodes=unpack(d,tk);qfn=parent.core.parent.points
    def sites(shapes,offsets):
        return np.unique(np.vstack([*(qfn(a,b) for a,b in zip(shapes,offsets)),*(np.asarray(g['q']) for g in guards)]),axis=0)
    q=sites(((43,47),(37,41)),(.379,.761));T0=parent.physics(K,tk,den,c,cn,q,0.)
    W=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)));mid=(nodes[:-1]+nodes[1:])/2
    def value(t):
        m,M=generalized(W@parent.physics(K,tk,den,c,cn,q,t));return m.min(),M.max()
    vm=np.array([value(t) for t in mid]);vn=np.array([value(t) for t in nodes])
    lo=np.minimum(np.minimum(vn[:-1,0],vn[1:,0]),vm[:,0])
    hi=np.maximum(np.maximum(vn[:-1,1],vn[1:,1]),vm[:,1])
    def desired(eps):
        # Geometry is checked on each entire interval; these spectral proposals only select actual scales.
        opt=np.sqrt(2/(lo+hi))
        upper=np.sqrt((1+eps)/hi);lower=np.sqrt((1-eps)/lo)
        local=np.minimum(1.,np.maximum(.83,np.where(lower<=upper,upper,opt)))
        vals=np.r_[local[0],np.minimum(local[:-1],local[1:]),local[-1]]
        g=np.minimum(old,np.maximum(1,np.floor(vals*UNIT).astype(np.int64)))
        g[0]=UNIT
        return g
    thresholds=(.83,.80,.76,.70,.62);proposals=[desired(x) for x in thresholds]
    desired_floor=np.minimum(proposals[-1][1:],proposals[-1][:-1]);floors=np.array([z[3] for z in cells])
    oldmax=np.maximum(old[:-1],old[1:])/UNIT
    scores=np.maximum(1-oldmax**2*lo,oldmax**2*hi-1)
    tests=[];strong=[];price_end=endpoint_prices(K,den,ep,guards)
    if not price_end(UNIT)['valid']:raise ArithmeticError('original terminal witnesses did not reproduce')
    D=dict(finished=False,source=RUN,sha256=HASH,continuous_parent=True,reference='actual first physical metric',initial_diameter_upper=[cap.numerator,cap.denominator],radius=[(cap/10).numerator,(cap/10).denominator],tests=tests)
    def save():(o/OUT).write_text(json.dumps(D))
    stop=int(os.environ['BOUR_SCIENCE_START'])+303*60
    # Reserve time for the fresh all-time tensor price; unfinished stronger-radius requests inherit the exact original floor.
    proof_end=min(stop-38*60,time.time()+145*60)
    requested=[i for i in np.argsort(-scores) if desired_floor[i]<floors[i]]
    cover=repair.cover;cover.DEN=den;cover.OUT=o
    if requested:
        cover.prove(K,ep,[],proof_end,{},lambda:None)
        binary=o/'world-time-spline-sites.bin';stats=o/'continuous-new-full-step-slab-counts.txt'
        with binary.open('wb') as f:
            for a in K:(a.astype('<f8')/den).tofile(f)
        try:
            for i0 in requested:
                if time.time()>proof_end-60:break
                i=int(i0);target=int(desired_floor[i]);known=int(floors[i]);original=known
                # A failed interval enclosure need not imply a geometric counterexample.
                for ratio in (1.,.65,.35,.16,.07,.025):
                    trial=known-max(1,int(round((known-target)*ratio)))
                    if trial>=known or any(z[0]==i and z[1]==trial for z in tests):continue
                    row=stronger_radius(K,den,cap,cells[i],trial,binary,stats,proof_end)
                    passed=not(row[5] or row[-1]);tests.append([i,trial,passed,row])
                    if passed:floors[i]=trial;strong.append([i,original,trial]);break
                if len(tests)%8==0:D.update(new_certified_floors=strong);save()
        except (subprocess.TimeoutExpired,TimeoutError):
            D['stronger_radius_time_limit']=True
        finally:binary.unlink(missing_ok=True)
    floor_node=np.r_[floors[0],np.maximum(floors[:-1],floors[1:]),floors[-1]]
    if np.any(floor_node>old):raise ArithmeticError('the old certificate is not available')
    laws=[old.copy()];ends=[price_end(int(old[-1]))]
    for candidate in proposals:
        s=np.maximum(candidate,floor_node);s[0]=UNIT
        terminal=int(s[-1])
        if not price_end(terminal)['valid']:
            for k in np.unique(np.linspace(terminal,UNIT,33).round().astype(int)):
                if price_end(int(k))['valid']:s[-1]=k;break
        e=price_end(int(s[-1]))
        if not e['valid'] or np.any(np.minimum(s[:-1],s[1:])<floors):raise ArithmeticError('ineligible window')
        laws.append(s);ends.append(e)
    laws=np.stack(laws);np.savez_compressed(o/PAR,source=RUN,sha256=HASH,denominator=UNIT,knots=nodes,
                                           physical_scales=laws,certified_floors=floors,clock_definition="linear on the exact rational subinterval of each original physical knot pair",indices=np.array([[j,v.numerator,v.denominator,w.numerator,w.denominator] for j,v,w,_ in cells],dtype=np.int64))
    D.update(certified_stronger_cells=strong,changed_nodes=(laws!=old).sum(axis=1).tolist(),endpoints=ends,thresholds=thresholds,all_time_tube=True,normalized_harmonic_measure_and_period_matrix='unchanged at every time')
    save()
    qs=sites(((67,71),(61,67),(47,53)),(.561,.791,.381))
    ts=np.unique(np.r_[tk,nodes,mid,(np.arange(151)+.321)/151,(np.arange(127)+.845)/127,
                         (np.arange(109)+.637)/109])
    T0=parent.physics(K,tk,den,c,cn,qs,0.);W=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    low=np.full(len(laws),np.inf);high=np.full(len(laws),-np.inf)
    locations=np.zeros((len(laws),2,3));denom=float(UNIT)
    for i,t in enumerate(ts):
        m,M=generalized(W@parent.physics(K,tk,den,c,cn,qs,t));a,b=np.argmin(m),np.argmax(M)
        j,h=parent.at(t,nodes);scale=((1-h)*laws[:,j]+h*laws[:,j+1])/denom
        x=scale**2*m[a];y=scale**2*M[b]
        locations[x<low,0]=[t,*qs[a]];locations[y>high,1]=[t,*qs[b]]
        low=np.minimum(x,low);high=np.maximum(y,high)
        if (i+1)%200==0:D.update(priced=i+1,lower=low.tolist(),upper=high.tolist());save()
    peak=np.maximum(1-low,high-1)
    eligible=[j for j in range(1,len(laws)) if np.any(laws[j]!=old) and peak[j]<peak[0]-1.e-8]
    best=min(eligible,key=lambda j:peak[j],default=None)
    D.update(finished=True,selected=best,grid=[len(ts),len(qs)],lower=low.tolist(),upper=high.tolist(),worst=locations.tolist());save()
    print('stronger physical reach where true contraction reduces the registered tensor',len(tests),len(strong),best,D['grid'],list(zip(low,high)),D['changed_nodes'],flush=True)
    if best is not None:print('new certified contracting terminal pose',best,ends[best],locations[best],flush=True)


if __name__=='__main__':main()
