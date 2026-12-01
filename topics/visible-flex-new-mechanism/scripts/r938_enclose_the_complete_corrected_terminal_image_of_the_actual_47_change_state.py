"""Cover the whole actual terminal image by a Euclidean ball and compare two true initial tips."""
import argparse
import hashlib
import heapq
import json
import time
import zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,down,up,total,negative_exponential,sincos,polynomial
from r938_whole_position_boxes_for_the_registered_47_change_strong_sphere import Position,material_shell,mild,long,centerline,data
from r938_true_spatial_directions_on_the_complete_rounded_strip import columns
from r938_shear_the_complete_strong_turn_and_measure_signed_curvature_area import full_partition
from r938_axial_compression_and_transverse_area_recovery_on_the_original_strong_turn import (
    axial_displacement,changed_width,finite_base,free_columns)
from r938_four_actual_round_corners_and_their_independent_relative_frames_on_the_long_turn import free_cap_frames
from r938_registered_material_support_and_two_unlocked_polar_chords_of_the_strong_surface import supported_fields

def proposals(model):
    labels,_,_=mild.material_grid(9,True)
    M=mild.chart(labels);reference=mild.position(M,mild.START)
    base=finite_base(reference,axial_displacement(M),changed_width(M),1.)
    tail=long.curved_base(M,1.,reference)
    old=columns(M)
    fields=np.concatenate((old,full_partition(M)-old,free_columns(M),long.broad(M),
                           free_cap_frames(M,reference),supported_fields(M,model.reg),tail-base),axis=2)
    native=base[:,0]+fields[:,0]@model.coeff
    n=len(native);gaps=[]
    for ids in np.array_split(np.arange(n),max(1,(n+79)//80)):
        coords=M[ids,0];small=np.stack([coords,coords],axis=-1)
        interval=model.evaluate(small)
        gaps.append(np.maximum(interval.lo-native[ids],native[ids]-interval.hi).max())
    gap=float(max(gaps))
    if not np.isfinite(gap) or gap>5.e-12:raise ArithmeticError(('source-position diagnostic disagrees',gap))
    c=(native.min(axis=0)+native.max(axis=0))/2
    r=float(np.linalg.norm(native-c,axis=1).max())
    def feas(v):return v[3]-np.sum((native-v[:3])**2,axis=1)
    def deriv(v):return np.column_stack([2*(native-v[:3]),np.ones(n)])
    ans=minimize(lambda v:v[3],np.r_[c,r*r],jac=lambda v:np.array([0.,0.,0.,1.]),
                 constraints=[{'type':'ineq','fun':feas,'jac':deriv}],method='SLSQP',
                 options={'maxiter':160,'ftol':1.e-12})
    center=ans.x[:3] if np.isfinite(ans.x).all() else c
    return center,dict(selected_center=center.tolist(),initial_estimate=c.tolist(),sample_count=n,
        sampled_radius=float(np.linalg.norm(native-center,axis=1).max()),sampled_position_discrepancy_above_its_box=gap,
        optimizer_succeeded=bool(ans.success),center_choice_is_part_of_the_proof=False)

def true_tip_bound(model):
    a=Box(mild.SIGMA);r=Box(mild.R)
    v=r.sq()-a.sq()/28
    tip=Box(mild.L)/2+a/2+Box(down(np.sqrt(v.lo)),up(np.sqrt(v.hi)))
    cut=np.zeros((2,3,2));cut[0,0]=[tip.lo,tip.hi];cut[1,0]=[-tip.hi,-tip.lo]
    x=model.evaluate(cut,reference=True)
    diff=x[0]-x[1]
    square=total(diff.sq(),0)
    return float(down(np.sqrt(max(0.,square.lo)))),cut.tolist()

def root(x):
    if np.any(x.lo<0):raise ArithmeticError('negative square root')
    return Box(np.maximum(0.,down(np.sqrt(x.lo))),up(np.sqrt(x.hi)))

def reference_diameter_upper():
    # Actual offsets use the clamped core point and either its normal or the outgoing straight frame.
    L,W,R=mild.L,mild.W,mild.R
    cuts=np.linspace(-L/2,L/2,129)
    x=centerline(Box(cuts[:-1],cuts[1:]),'mild')
    extent=Box(x.hi.max(axis=0))-Box(x.lo.min(axis=0))
    rectangle=root(total(extent.sq(),0)+Box(2*W).sq())
    coefficients=data('mild')[2]
    T=polynomial(Box(1.),coefficients.real),polynomial(Box(1.),coefficients.imag)
    c,s=sincos(Box(mild.START)*np.pi)
    dot=(T[0]*s+T[1]*c).abs()
    bound=max(1.,float((T[0].sq()+T[1].sq()+dot).hi),float((1.+dot).hi))
    stretch=root(Box(bound));offset=stretch*(Box(R)+root(Box(2.))*mild.SIGMA)
    return (rectangle+2*offset).hi.item(),dict(core_rectangle_diameter_upper=rectangle.hi.item(),
        outgoing_frame_upper=stretch.hi.item(),physical_material_offset_upper=offset.hi.item())

def quarter_observation(model):
    diameter,record=reference_diameter_upper()
    r=Box(mild.R);sigma=Box(mild.SIGMA)
    h=-r/root(Box(2.))
    u=Box(mild.L)/2+sigma/2+root(r.sq()/2-sigma.sq()/28)
    bounds=np.zeros((2,3,2))
    bounds[0,0]=[u.lo,u.hi];bounds[1,0]=[-u.hi,-u.lo]
    bounds[:,2]=[h.lo,h.hi]
    negative_exponential.fine=True
    try:
        a=model.evaluate(bounds,reference=True);b=model.evaluate(bounds)
    finally:negative_exponential.fine=False
    dist0=root(total((a[0]-a[1]).sq(),0));dist1=root(total((b[0]-b[1]).sq(),0))
    delta=(dist0-dist1).abs()/2
    ratio=delta/Box(diameter)
    gap=delta-Box(diameter)*Box(3.)/10
    record.update(reference_diameter_upper=diameter,exact_quarter_material_boxes=bounds.tolist(),
                  initial=[dist0.lo.item(),dist0.hi.item()],terminal=[dist1.lo.item(),dist1.hi.item()],
                  registered_displacement_lower=delta.lo.item(),ratio_lower=ratio.lo.item(),
                  threshold_gap_lower=gap.lo.item(),quarter_proves_material_threshold=bool(gap.lo>0),
                  exceeds_2979_over_10000=bool((10000*delta-2979).lo>0))
    return record

def longest_axis(b):
    return int(np.argmax((b[:,1]-b[:,0])/np.array([.95,.25,.20])))

def main():
    ap=argparse.ArgumentParser();ap.add_argument('request',type=Path);ap.add_argument('input',type=Path)
    ap.add_argument('out',type=Path);args=ap.parse_args();args.out.mkdir(exist_ok=True)
    cfg=json.loads(args.request.read_text());p=cfg['parent'];buf=args.input.read_bytes()
    if len(buf)!=p['bytes'] or hashlib.sha256(buf).hexdigest()!=p['sha256']:raise ValueError('actual ancestor ZIP mismatch')
    with zipfile.ZipFile(args.input) as z:
        names=[v for v in z.namelist() if Path(v).name=='state.json']
        if len(names)!=1:raise ValueError('expected one complete state')
        state=json.loads(z.read(names[0]))
    q=np.array(state['node_coefficients'],dtype='<f8')
    if not (q.ndim==3 and q.shape[2]==3 and np.isfinite(q).all()
        and hashlib.sha256(q.tobytes()).hexdigest()==p['coefficient_sha256']
        and state['identity']==p['identity'] and state['working_retained']==p['working_retained']
        and state['total_exclusive_ns']==p['exclusive_ns'] and state['time_nodes'][-1]==1.):
        raise ValueError('coefficients, prior fees, or donor identity differ')
    start=time.perf_counter_ns();admin_ns=0;stages={};leaves=[];pending=[];cover_upper=0.;geometry={}
    visited=0;skipped=0;serial=0;d0=0.;maxdepth=0
    def pay(k,f):
        tic=time.perf_counter_ns()
        try:return f()
        finally:stages[k]=stages.get(k,0)+time.perf_counter_ns()-tic
    def save(status,error=None):
        nonlocal admin_ns
        tic=time.perf_counter_ns()
        rows=np.array(leaves,dtype=float).reshape(-1,8)
        todo=np.array([[d,*b.ravel()] for d,_,b in pending],dtype=float).reshape(-1,7)
        np.savez_compressed(args.out/'entire-cover-and-frontier.npz',leaves=rows,pending=todo)
        cover_id=hashlib.sha256((args.out/'entire-cover-and-frontier.npz').read_bytes()).hexdigest()
        elapsed=tic-start-admin_ns
        exclusive={**stages,'numerical_control_and_tree':max(0,elapsed-sum(stages.values()))}
        upper=float(up(np.sqrt(cover_upper)))
        delta=float(down(down(d0-2*upper)/2))
        verified=bool(status=='finished' and not pending and len(leaves) and d0>2*upper)
        report=dict(identity=cfg['identity'],donor=p,success=verified,status=status,error=error,
            initial_tip_chord_lower=d0,terminal_ball_radius_upper_if_complete=upper if verified else None,
            image_distance_lower_if_complete=delta if verified else None,material_and_center=geometry,
            maximum_radius_on_passed_leaves=upper,visited=visited,proved_empty=skipped,
            covered=len(leaves),pending=len(pending),maximum_depth=maxdepth,scientific_exclusive_ns=exclusive,
            total_exclusive_ns=sum(exclusive.values()),cover_sha256=cover_id,
            entire_metric_and_reach_qualified=False)
        (args.out/'result.json').write_text(json.dumps(report,allow_nan=False))
        print('R938_REGISTERED_WHOLE_IMAGE',json.dumps(report,allow_nan=False),flush=True)
        admin_ns+=time.perf_counter_ns()-tic
    try:
        model=pay('recover_the_binary_generators_and_all_coefficient_blocks',
                 lambda:Position(q[-1],state['registration_basis_labels']))
        (center,geometry)=pay('choose_a_single_center_and_match_the_unaltered_position_evaluator',lambda:proposals(model))
        d0,tip=pay('true_material_tip_and_axial_chord',lambda:true_tip_bound(model))
        geometry['true_tip_boxes']=tip
        geometry['whole_initial_and_two_label_material_test']=pay('complete_initial_diameter_and_two_true_material_quarters',lambda:quarter_observation(model))
        save('initial diameter and two actual material quarters evaluated')
        if not d0>.98:raise ArithmeticError('the true fixed initial chord was not enclosed sharply enough')
        # Test a stricter bound than half the enclosed initial chord.
        limit=float(down(down(d0/2)-.001))
        limit2=float(down(limit*limit))
        domain=np.array([[-.50,.50],[-.13,.13],[-.106,.106]])
        pending=[(0,0,domain)];last=0
        while pending and visited<cfg['maximum_boxes'] and (time.perf_counter_ns()-start-admin_ns)<cfg['seconds']*1.e9:
            work=[heapq.heappop(pending) for _ in range(min(len(pending),cfg['batch_size']))]
            boxes=np.stack([b for _,_,b in work]);visited+=len(work)
            touched=pay('rounded_material_level_exclusion',lambda:material_shell(boxes))
            skipped+=int(np.count_nonzero(~touched))
            ids=np.flatnonzero(touched)
            if len(ids):
                def evaluate():
                    pts=model.evaluate(boxes[ids]);dist=total((pts-Box(center)).sq(),1)
                    if not np.isfinite(dist.hi).all() or np.any(pts.lo>pts.hi):
                        raise ArithmeticError('invalid Cartesian or sphere interval')
                    return dist.hi
                upper=pay('all_true_terminal_position_blocks_and_the_fixed_sphere',evaluate)
                for i,v in zip(ids,upper,strict=True):
                    depth,_,b=work[i];maxdepth=max(maxdepth,depth)
                    if v<limit2:
                        cover_upper=max(cover_upper,float(v));leaves.append([depth,*b.ravel(),float(v)])
                    else:
                        k=longest_axis(b);lo,hi=b[k];mid=(lo+hi)/2
                        if not lo<mid<hi:raise ArithmeticError('subdivision exhausted finite coordinate resolution')
                        for end in (0,1):
                            bb=b.copy();bb[k,end]=mid;serial+=1;heapq.heappush(pending,(depth+1,serial,bb))
            if visited-last>=30000:
                save('in progress');last=visited
        save('finished' if not pending else 'finite budget left unresolved boxes')
    except BaseException as exc:
        save('exception',repr(exc));raise

if __name__=='__main__':main()
