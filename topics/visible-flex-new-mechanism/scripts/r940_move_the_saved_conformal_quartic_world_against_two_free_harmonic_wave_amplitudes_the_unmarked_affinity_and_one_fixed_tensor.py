"""Fit two freely alignable intrinsic Fourier amplitudes, affinity, and one full metric on changed physical tori."""
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import json
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from class_reserve import interp
from density_mob import Family
from mobius import coordinates
import physically_correct_the_obstructing_complex_mode_on_the_equal_period_quartic_torus as first
from normalized_physical_affinity_and_marked_mode_of_the_original_quartic_torus import Phase
from common_scale_signs_on_the_actual_quartic_torus import MarkedEndpoints
from saved_physical_pole_clock_before_freeing_both_wave_phases import ID,ZIP

OUT='isoperiodic_physical_pole_changes_with_two_free_complex_phases_and_area_affinity.json'
PAR='joint_full_spectrum_and_two_phase_free_harmonic_amplitude_clocks.npz'


def measurements(s,b,derivative=False):
    w,J=coordinates(b,s.X);m=s.J/w**2;m/=m.sum()
    f=np.column_stack((s.wave[:,0]+1j*s.wave[:,1],np.exp(1j*s.second_angle)))
    mu=m@f;mod=abs(mu);root=np.sqrt(s.d*m)
    ob=np.r_[root.sum(),mod]
    if not derivative:return ob
    # A smoothed differential at a vanishing amplitude is used only in the proposal.
    # All subsequent nonlinear prices use the actual, unsmoothed absolute value.
    q=(m@(J/w[:,None]))-J/w[:,None]
    dm=(2*m[:,None]*f).T@q
    rows=np.vstack((root@q,(mu.conj()[:,None]*dm).real/np.maximum(mod[:,None],1e-12)))
    return ob,rows


def sparse_clock(times,T,sts,b,trust,w,require_end):
    n=3*len(T);A=[];B=[];V=[];rhs=[]
    def add(t,di,c,r):
        j=min(np.searchsorted(T,t,side='right')-1,len(T)-2);u=(t-T[j])/(T[j+1]-T[j])
        for h,v in [(j,1-u),(j+1,u)]:
            A.extend([len(rhs)]*3);B.extend(3*h+np.arange(3));V.extend(v*di)
        for h,v in c:
            A.append(len(rhs));B.append(h);V.append(v)
        rhs.append(float(r))
    O=np.array([measurements(s,q) for s,q in zip(sts,b)])
    r0=np.maximum(np.ptp(O,axis=0),[.0001,.001,.001])
    for it,(t,s,q) in enumerate(zip(times,sts,b)):
        o,der=measurements(s,q,True)
        data,_,sv,ds,ct,dc=s.at(q,True)
        for val,v in zip(sv,ds):add(t,v,[(n,-1)],-val)
        for val,v in zip(ct,dc):add(t,v,[],max(.999985,val)-val)
        for j in range(3):
            e=(o[j]-O[0,j])/r0[j]
            for sign in (1,-1):
                add(t,sign*der[j]/r0[j],[(n+1+j,-1)],-sign*e)
            if it==len(times)-1:
                for sign in (1,-1):
                    add(t,sign*der[j]/r0[j],[(n+4+j,-1)],-sign*e)
                if require_end and abs(e)>1e-8:
                    add(t,np.sign(e)*der[j]/r0[j],[],-.035*abs(e))
    cost=np.r_[np.zeros(n),1.,[w]*3,[3*w]*3]
    lp=linprog(cost,A_ub=coo_matrix((V,(A,B)),shape=(len(rhs),n+7)).tocsr(),b_ub=rhs,
               bounds=[(0,0)]*3+[(-trust,trust)]*(n-3)+[(0,None)]*7,method='highs')
    meta=dict(status=int(lp.status),message=lp.message,rows=len(rhs),strict_linear_endpoint=require_end,trust=trust,weight=w)
    if not lp.success:return None,meta
    meta.update(peak=float(lp.x[n]),ranges=(lp.x[n+1:n+4]*r0).tolist(),endpoint=(lp.x[n+4:]*r0).tolist())
    return lp.x[:n].reshape(-1,3),meta


def price(st,b):
    q=first.price(st,b);m=np.array([measurements(s,x) for s,x in zip(st,b)])
    q.update(intrinsic_range=np.ptp(m,axis=0).tolist(),intrinsic_end=abs(m[-1]-m[0]).tolist())
    return q


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    z=read('bound_complete_physical_parent.json')
    if (z['run'],z['sha256'])!=(ID,ZIP):raise ArithmeticError('wrong previously measured pole-clock family')
    last=read(first.OUT)
    with np.load(p/first.FIELD,allow_pickle=False) as f:
        T=f['times'].copy();C=f['coefficients'].copy();den=int(f['denominator'])
    if den!=first.DEN or not last['finished']:raise ArithmeticError('incomplete pole-clock bank')
    idx=last['choice']
    if idx is None:
        ids=[i for i,x in enumerate(C) if np.any(x[-1])]
        if not ids:raise ArithmeticError('no previously changed endpoint')
        idx=min(ids,key=lambda i:last['trials'][i]['wave_amp_end'])
    base=C[idx];whole=first.bounds_for_old_parent();marks=MarkedEndpoints(p)
    archive=np.load(p/'geometry-reserved-canonical-conformal-controls.npz');fam=Family(p)
    times=np.unique(np.r_[T,(T[:-1]+T[1:])/2]);sts=first.make_phases(fam,archive,times,(47,53))
    b=np.array([interp(t,T,base/den) for t in times]);fd=[];sing=[]
    for s,x in zip(sts,b):
        jac=measurements(s,x,True)[1];sing.append(np.linalg.svd(jac,compute_uv=False))
    for i in (len(b)//2,len(b)-1):
        v=np.array([.6,.15,-.35]);h=1e-6
        du=(measurements(sts[i],b[i]+h*v)-measurements(sts[i],b[i]-h*v))/(2*h)
        fd.append(float(max(abs(du-measurements(sts[i],b[i],True)[1]@v))))
    if max(fd)>3e-7:raise ArithmeticError('real amplitude derivatives')
    pool=[base];names=[['saved',int(idx)]];lps=[];seen={base.tobytes()}
    for trust,w,hard in [(.013,.08,True),(.027,.35,True),(.04,.7,True),(.022,.22,False),(.035,1.2,False)]:
        direction,meta=sparse_clock(times,T,sts,b,trust,w,hard);lps.append(meta)
        if direction is None:continue
        for gain in (1.,.5,.25,.125,.0625,.03125):
            c=base+np.rint(direction*(gain*den)).astype(np.int64)
            if c.tobytes() in seen:continue
            seen.add(c.tobytes());pool.append(c);names.append([len(lps)-1,gain])
    del sts
    np.savez_compressed(out/PAR,times=T,coefficients=pool,denominator=den)
    t=np.unique(np.r_[times,(np.arange(83)+.237)/83,(3*T[:-1]+T[1:])/4])
    st=first.make_phases(fam,archive,t,(79,87));rows=[];mc={}
    original=price(st,np.zeros((len(t),3)))
    for i,c in enumerate(pool):
        b=np.array([interp(x,T,c/den) for x in t])
        q=price(st,b);d=first.directed_cost(T,c,whole)
        key=tuple(c[-1]); 
        if key not in mc:mc[key]=marks.compare([F(int(z),den) for z in key],whole[-1][-1])
        q.update(labels=names[i],old_tube_transfer=d,endpoint_certificate=mc[key]);rows.append(q)
    old=rows[0];ids=[]
    for i,q in enumerate(rows[1:],1):
        cert=q['endpoint_certificate']
        if min(x[1] for x in cert['signed'])<=.3 or cert['hausdorff']<=0 or max(q['signed']+[q['focus']])>=1:continue
        if max(q['sides'])>=min(max(old['sides']),max(original['sides']))-1e-10:continue
        if np.any(np.asarray(q['intrinsic_end'])>=np.minimum(old['intrinsic_end'],original['intrinsic_end'])):continue
        ids.append(i)
    choice=min(ids,key=lambda i:max(rows[i]['sides']),default=None)
    result=dict(finished=True,baseline_index=int(idx),choice=choice,lps=lps,finite_difference=fd,
                smallest_response_singular=float(np.min(sing)),endpoint_response_singular=sing[-1].tolist(),
                original=original,measurements=rows,stations=[len(t),79,87])
    (out/OUT).write_text(json.dumps(result))
    score=lambda q:max(np.asarray(q['intrinsic_end'])/np.maximum(original['intrinsic_end'],1e-8))
    best=min(range(1,len(rows)),key=lambda i:score(rows[i]),default=None)
    print('actual unmarked joint amplitude changes',len(pool),fd,'original',original,'changed parent',old,'accepted',choice,
          None if choice is None else rows[choice],'best three intrinsic rows',best,None if best is None else rows[best],
          'terminal singular values',sing[-1].tolist(),flush=True)

if __name__=='__main__':
    main()
