"""Replace the two separated groups of uncertified time slabs by exact, rescaled physical donors."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,math,os
import numpy as np
from flint import arb,ctx
from restored_refined_shape_driver import donor_data,law,movie,metric,move,target,focus,KNOTS,RUN,ZIP,NEWRUN,NEWZIP
OUT='three_physical_bridges_between_the_refined_torus_and_its_rescaled_verified_rolling_donors.json'
PAR='retained_torus_with_real_rescaled_caps_and_true_linear_cartesian_bridges_on_the_refined_static_target.npz'
UNIT=1<<16
PREFIX='coupled-material-scale-1'
MISSING={0:9660,1:77,2:79,3:2879,4:3266,430:5921,431:5697}
def main():
    ctx.prec=194;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    raw,rows,K,P,d,rd,ref,f,fd,prod,tau=donor_data(p);ff,fd=metric.refine(f,fd)
    hist=json.loads((p/'nine_saved_refined_shape_coefficients.json').read_text());j=1
    if hist['finished'] or hist['selected'] is not None or len(hist['trials'])!=9 or (hist['source'],hist['archive'],hist['patch'],hist['patch_archive'])!=(RUN,ZIP,NEWRUN,NEWZIP):raise ValueError('wrong retained nine shape trials')
    row=hist['trials'][j];hh=np.array(row['hs'],np.int64);xx=np.array(row['physical_clock']);fc=ff+hh.reshape(ff.shape)
    if xx.shape!=(len(KNOTS),) or not np.array_equal(xx,np.rint(xx*2**24)/2**24):raise ValueError('inexact temporal controls')
    U=law.Basis(law.grid(law.SH,0),*ff.shape,0).b[0];Y=move(K,P-K,U,hh/fd,xx)
    tube=row['tube'];old=np.loadtxt(p/(PREFIX+'-continuous-new-full-step-slab-counts.txt'),dtype=np.int64,ndmin=2)
    if tube['inherited'] or set(tube['certified_slabs'])!=set(range(435))-set(MISSING) or tube['remaining_box_counts']!=[sum(MISSING.values()),0]:raise ValueError('wrong incomplete physical family')
    if old.shape!=(435,13) or set(old[:,0])!=set(range(435)) or np.any(old[:,-1]) or {int(t[0]):int(t[5]) for t in old if t[5]}!=MISSING:raise ValueError('not the full original rolling ledger')
    accepted_target=row['target_curvature']
    if accepted_target['remaining'] or not arb(accepted_target['mass'][0])>4*arb.pi():raise ValueError('missing fixed-target curvature proof')
    cap=[F(*q['endpoint']['D_rational']) for q in [*rows,row]]
    law.DEN=d;cert=law.parent.certified;cert.DEN=d;cert.prepare();cover=law.parent.cover
    if cert.diameter(Y[0])!=cap[2] or law.endpoints(Y,raw,cap[2])!=row['endpoint']:raise ValueError('reconstructed material body differs')
    nets=[v.astype(np.int64,copy=False) for v in (K,P,Y)];den=d*UNIT
    law.DEN=den;cert.DEN=den;cover.DEN=den
    bounds=np.array([np.max(np.abs(v)) for v in nets]);assert np.all(bounds*float(2*UNIT)<2**52)
    early=np.array([[(3+x)/97,(70+y)/101] for x,y in ((.74993896484375,.45989990234375),(.6800537109375,.2445068359375),(.843231201171875,.48040771484375),(.651397705078125,.24993896484375))])
    sites=np.vstack([early,law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433),law.grid((43,47),.491)])
    B=law.Basis(sites,*law.SH,1);W=target(sites,ref,rd,prod[0]/8,prod[1]/prod[2],fc,fd)
    info=dict(finished=False,refined_world=hashlib.sha256(Y.tobytes(order='C')).hexdigest(),refined_diameter=[cap[2].numerator,cap[2].denominator],old_unfinished=MISSING,refined_log_metric=fc.tolist(),fixed_curvature=accepted_target,trials=[],selected=None)
    def save():(o/OUT).write_text(json.dumps(info))
    save()
    def material(mat,num,k):return B.jets((nets[mat][k]*num).astype(np.float64)/den)[:,1:3]
    def price(T):
        lo,hi=law.eig(T,W);return (float(lo.min()),float(hi.max()))
    saved={};hold={}
    prev=None
    for k in range(436):
        T=material(2,UNIT,k);saved[(k,0)]=price(T)
        if prev is not None:saved[(k-1,1)]=price((prev+T)/2)
        prev=T
    def T(k,what):
        m,g=what;key=(k,m,g)
        if key not in hold:hold[key]=material(m,g,k)
        return hold[key]
    def screen(tags):
        result=[]
        for k in range(436):
            result.append(saved[k,0] if tags[k]==(2,UNIT) else price(T(k,tags[k])))
            if k<435:result.append(saved[k,1] if tags[k]==tags[k+1]==(2,UNIT) else price((T(k,tags[k])+T(k+1,tags[k+1]))/2))
        low=min(z[0] for z in result);hi=max(z[1] for z in result)
        return dict(lower=low,upper=hi,peak=max(1-low,hi-1))
    def build(tags):return np.stack([nets[m][k]*num for k,(m,num) in enumerate(tags)])
    price_base=[min(s[0] for s in saved.values()),max(s[1] for s in saved.values())];info['base_on_new_grid']=price_base
    pending=[];eps={};seen=set()
    for a in (0,1):
        na=math.floor(UNIT*cap[2]/cap[a]);initial=F(na,UNIT)*cap[a]
        if na<=0 or not initial<=cap[2]:raise ArithmeticError('wrong initial scaling direction')
        for b in (0,1):
            nb=math.ceil(UNIT*initial/cap[b])
            for e,l,h in ((5,430,432),(7,430,432),(5,429,433),(9,429,435)):
                tags=[(2,UNIT)]*436;tags[:e+1]=[(a,na)]*(e+1);tags[l:h+1]=[(b,nb)]*(h-l+1)
                key=tuple(tags)
                if key in seen:continue
                seen.add(key);ends=(tags[0],tags[-1])
                if ends not in eps:
                    m0,n0=ends[0];m1,n1=ends[1];x0=nets[m0][0]*n0;x1=nets[m1][-1]*n1
                    C=min(initial,cert.diameter(x0));ep=law.endpoints(np.stack((x0,x1)),raw,C);eps[ends]=(C,ep)
                C,ep=eps[ends];price0=screen(tags);idx=len(info['trials'])
                bridge=[k for k in range(435) if tags[k]!=tags[k+1]]
                rr=dict(caps=[a,b],scales=[na,nb,UNIT],breaks=[e,l,h],bridge=bridge,endpoint=ep,independent=price0)
                info['trials'].append(rr);save()
                print('refined frozen torus with new true bridges',idx,[a,b,e,l,h],bridge,price0,ep['signed'],flush=True)
                if ep['valid']:pending.append((price0['peak'],idx,tags,C))
    stop=int(os.environ['BOUR_SCIENCE_START'])+307*60
    for _,idx,tags,C in sorted(pending,key=lambda z:z[0]):
        new=build(tags);rr=info['trials'][idx];inherited={}
        for k in range(435):
            if tags[k]!=tags[k+1]:continue
            m,num=tags[k]
            if (m==2 and k in MISSING) or F(num,UNIT)*cap[m]<C or not np.array_equal(new[k:k+2],nets[m][k:k+2]*num):raise ValueError(('unproved inherited geometry',k,m))
            inherited[k]=m
        if set(range(435))-set(inherited)!=set(rr['bridge']):raise ValueError('missing new connecting slab')
        test=law.prices(new,B,W)
        if abs(test['peak']-rr['independent']['peak'])>2.e-12:raise ValueError('screen and true new controls differ')
        rr['independent']=test;cover_data=dict(inherited=inherited);rr['tube']=cover_data;save()
        if not movie.geometry(cover,new,rr['endpoint'],inherited,rr['bridge'],stop,cover_data,save,'refined-cap-bridges-'+str(idx)):continue
        info['selected']=idx;np.savez_compressed(o/PAR,controls=new,clock=tau,reference_controls=ref,reference_spatial_denominator=rd,spatial_denominator=den,log_metric=fc,log_metric_denominator=fd,initial_product=prod,choice=idx,scaled_source_per_knot=np.array(tags),world_sha256=hashlib.sha256(new.tobytes(order='C')).hexdigest())
        save();break
    info['finished']=True;save();print('selected repaired refined world on its fixed tensor',info['selected'],flush=True)
if __name__=='__main__':main()
