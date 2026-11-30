"""Assess a physical harmonic moment on shape 41 and enclose conforming triangle contributions."""
import argparse
import concurrent.futures
import io
import heapq
import json
import multiprocessing
from collections import deque
from fractions import Fraction as Q
from pathlib import Path
import time
import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import PI,hull
from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import LEFT,RIGHT,T,mesh,boxes
from r937_harmonic_material_flow_and_affine_curvature_steps_from_forty_one_accepted_updates import receive,PARENT,checked,member,save_state
from r937_normalized_harmonic_area_moments_and_two_spatial_adjoints import sample
from r937_subcell_cubic_enclosures_for_the_retained_cartesian_layers import Full
from r937_directed_harmonic_area_moments_on_the_actual_conforming_pair import Trial,verdict,root_area,divide
from r937_two_adjoint_residuals_with_conforming_periodic_raviart_thomas_fluxes import build,DirectedGoal

PAIR='0b4147df5c4b9b19ba914e32e1fc03dfc6805b02c33f3acb6a96864dca81f8a8'
RULE=(16,27,.41)
ETA=Q(1,10**6)
WORK=None


def diagnose(w,B):
    per=2*np.pi
    measure=w['measure'];area=measure.sum();U,Ae=w['energy'];scale=Q(round(per/Ae*2**22),2**22)
    if scale<=0:raise ValueError('nonpositive Hodge scale')
    V=w['Dy'];X=w['T'][:,0];Y=w['T'][:,1];p=np.cross(X,Y);rho=np.linalg.norm(p,axis=1)
    N=p/rho[:,None];a=V[:,0,0,None]*Y-V[:,0,1,None]*X;b=V[:,1,0,None]*Y-V[:,1,1,None]*X
    res=a+float(scale)*np.cross(N,b);G=float(w['weight']@((res*res).sum(axis=1)/rho))
    e2=G/float(scale)**2
    candidates=[]
    for n in (1,2,3,4,5,6):
        moment=measure@np.exp(1j*n*w['angle'])/area
        ph=Q(round(np.angle(moment)/per*32768),32768)
        candidates.append((abs(moment)/n,n,ph,abs(moment)))
    selected=sorted(candidates,reverse=True)[:2];ops=[];records=[]
    for _,n,ph,absolute in selected:
        o=build(w,n,ph,*RULE);ops.append(o);z=o['info']
        # R=1 is optimistic. This floating score only sets the public work allocation.
        Bb=float(B);D=np.sqrt(e2/(per*Bb))*max(1.,Bb/np.pi)
        rms=np.sqrt(z['residual_source_squared']/area)
        debit=rms*D+np.sqrt(z['residual_flux_squared']*e2)/area+.5*n*n*D*D
        real=float(measure@np.cos(n*w['angle']-per*float(ph))/area)
        lower=real-z['energy_cross']/area-debit
        records.append(dict(**z,trial_abs=float(absolute),trial_projection=real,
                     optimistic_float_after_debit=lower,optimistic_R=1.,squared_hodge=G,
                     floating_energy_gap=e2,angular_l2_estimate=D,criterion_certified=False))
    return scale,ops,records


def strings(x):
    if isinstance(x,(list,tuple)):return [strings(z) for z in x]
    return str(x)


def worker(task):
    sector,indices,limit,maxdepth=task
    F,trial,goals,obs,out=WORK
    cols=4+2*len(obs)+4*len(goals);lo=[Q(0)]*cols;hi=lo.copy();paid_area=Q(0)
    pending=deque((i,j,side,'') for i,j,side in indices);bounds={};limited=[];paid=0;errors={};queue=[];refinements=0
    # Each node's path identifies an exact quarter of the preceding triangle.
    def triangle(i,j,side,path):
        tr=trial.cell(i,j,side)
        for digit in path:tr=divide(tr)[int(digit)]
        return tr
    def write(done):
        rec=dict(sector=sector,root_count=len(indices),resolved_integral_area=str(paid_area),
                 boxes_read=paid,unresolved=len(pending)+len(limited),complete=done and not pending and not limited,
                 lower=strings(lo),upper=strings(hi),recent_errors=errors,
                 paid_leaves=list(bounds),pending=list(pending),depth_limit=limited,completed_refinements=refinements)
        save_state(out/('sector-'+str(sector)+'.json'),rec)
    def add(key,values):
        bounds[key]=values
        width=max(float(v.hi-v.lo) for v in values)
        if len(key[3])<maxdepth:heapq.heappush(queue,(-width,key))
        for k,v in enumerate(values):lo[k]+=v.lo;hi[k]+=v.hi
    def pull(key):
        nonlocal paid
        i,j,side,path=key;tr=triangle(i,j,side,path);paid+=1
        return trial.read(i,j,side,tr,F,obs,goals)
    st=time.monotonic();last=st
    # Resolve coarse cells before performing any width-driven refinement. On
    # partial covers there is no extrapolation from observed area or angles.
    while pending and time.monotonic()-st<limit:
        i,j,side,path=pending.popleft();tr=triangle(i,j,side,path)
        try:values=pull((i,j,side,path))
        except ArithmeticError as err:
            errors[str(err)]=errors.get(str(err),0)+1
            if len(path)<maxdepth:pending.extend((i,j,side,path+str(d)) for d in range(4))
            else:limited.append((i,j,side,path))
        else:
            add((i,j,side,path),values);paid_area+=root_area(tr)
        if time.monotonic()-last>20:write(False);last=time.monotonic()
    while not pending and not limited and queue and time.monotonic()-st<limit:
        _,key=heapq.heappop(queue);i,j,side,path=key
        children=[(i,j,side,path+str(d)) for d in range(4)]
        try:values=[pull(c) for c in children]
        except ArithmeticError as err:
            errors[str(err)]=errors.get(str(err),0)+1
            continue
        old=bounds.pop(key)
        for k,v in enumerate(old):lo[k]-=v.lo;hi[k]-=v.hi
        for z,vals in zip(children,values,strict=True):add(z,vals)
        refinements+=1
        if time.monotonic()-last>20:write(False);last=time.monotonic()
    write(True)
    return sector,paid,paid_area,lo,hi,len(pending)+len(limited)


def main(a):
    W,S,C,base,parent,_,_=receive(a)
    st=dict(base_spatial_steps=41,parent=PARENT,pair_archive=PAIR,complete=False,continuous_exclusion=False,
            area_profile='one',registration='all diffeomorphisms preserving both ends',phase_period_turns=1)
    def save():save_state(a.out/'summary.json',st)
    save()
    try:
        with checked(a.latest,PAIR) as archive:
            doc=json.loads(member(archive,'summary.json'))
            if doc['base_spatial_steps']!=41 or doc['parent']!=PARENT or not doc['complete'] or doc.get('error'):
                raise ValueError('actual 41 harmonic checkpoint mismatch')
            with np.load(io.BytesIO(member(archive,'actual-41-raw-harmonic.npz')),allow_pickle=False) as f:
                saved={k:f[k].copy() for k in ('r','theta','primal','conjugate','winding')}
        w=sample(S,*RULE,data=saved)
        with checked(a.thomson_archive,a.thomson_sha) as z:B=json.loads(member(z,'summary.json'))['true_target_width']
        if B['upper'] is None or B['area_lower'] is None or Q(B['lower'])<=0 or Q(B['area_lower'])<=0:
            raise ValueError('missing complete positive frozen-width and area inputs')
        width=hull(Q(B['lower']),Q(B['upper']))
        scale,ops,diag=diagnose(w,(width.lo+width.hi)/2)
        obs=[(op['n'],'one') for op in ops]
        st.update(nominal=diag,scale=str(scale),actual_theta_count=len(w['theta']),
                  scalar_and_angular_stationarity=w['normalized_residual'],frozen_width=B)
        for i,op in enumerate(ops):
            np.savez_compressed(a.out/('flux-trial-'+str(i)+'.npz'),nr=RULE[0],na=RULE[1],offset=RULE[2],
                   r=w['r'],constant=w['corrections'][:,0],angle_turn=w['corrections'][:,1]/(2*np.pi),
                   adjoint=op['p'],phase_turn=str(op['phase']),frequency=op['n'],center=op['center'],
                   common_edge_nodes=op['edges'],common_edge_flux=op['flux'])
        save()
        trial=Trial(w['r'],len(w['theta']),w['corrections'][:,0],w['corrections'][:,1]/(2*np.pi),scale)
        _,exact=S.collapsed();F=Full(W,exact);goals=[DirectedGoal(z,trial.na) for z in ops]
        roots=[(i,j,s) for j in range(trial.na) for i in range(len(trial.r)-1) for s in (0,1)]
        wanted=max(z['optimistic_float_after_debit'] for z in diag)>1.e-5
        if a.force_full or wanted:active=roots;seconds=a.seconds
        else:
            pick=np.unique(np.linspace(0,len(roots)-1,12,dtype=int));active=[roots[int(i)] for i in pick]
            seconds=min(a.seconds,100)
        st.update(total_root_triangles=len(roots),active_root_triangles=len(active),work_seconds_per_sector=seconds,
                  full_coverage_requested=len(active)==len(roots));save()
        global WORK
        WORK=(F,trial,goals,obs,a.out);parts=3;rows=[]
        with concurrent.futures.ProcessPoolExecutor(max_workers=parts,mp_context=multiprocessing.get_context('fork')) as pool:
            tasks=[pool.submit(worker,(j,active[j::parts],seconds,a.depth)) for j in range(parts)]
            for future in concurrent.futures.as_completed(tasks):
                rows.append(future.result());st['sectors_finished']=len(rows);save()
        measure=sum(z[2] for z in rows);st['covered_radial_times_turn_area']=str(measure)
        st['unresolved_root_count_outside_requested_subset']=len(roots)-len(active)
        if len(active)==len(roots) and all(not z[-1] for z in rows):
            if measure!=RIGHT-LEFT:raise ArithmeticError('full triangle partition failed area reconciliation')
            Dmax=Q(0);splits=mesh()
            for a0,b0 in zip(splits[:-1],splits[1:],strict=True):
                for _,_,m,d,c in boxes(a0,b0):Dmax=max(Dmax,d.hi)
            R=(hull(Dmax,Dmax).sq()*width/Q(B['area_lower'])).sqrt().hi
            total=[hull(sum(z[3][i] for z in rows),sum(z[4][i] for z in rows)) for i in range(len(rows[0][3]))]
            st['directed']=verdict(total,measure,obs,scale,ETA,width,R,goals)
            st['continuous_exclusion']=st['directed']['strict_exclusion']
        else:st['directed']=dict(complete=False,strict_exclusion=None)
        st['complete']=True
    except Exception as err:
        st['error']=type(err).__name__+': '+str(err);raise
    finally:
        save();print(json.dumps(st,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four',
              'radius_run','radius_sha','true_peaks','parent','thomson_archive','thomson_sha','current','latest','out'):
        p.add_argument(k,type=str if k.endswith('_sha') else Path)
    p.add_argument('--seconds',type=int,default=480);p.add_argument('--depth',type=int,default=8)
    p.add_argument('--force-full',action='store_true');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);main(a)
