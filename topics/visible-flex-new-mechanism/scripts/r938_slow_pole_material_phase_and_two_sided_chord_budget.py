#!/usr/bin/env python3
"""Use actual stored material cone X,V; no PDE, new curve, or BVP is solved.

For routes through the registered short ring to a rotational cone with the
same meridian length H, a C2 common-metric immersion with reach >= .1 D
has geodesic curvature in space at most B=5 along each smooth geodesic.
Take the two true orthogonal ring geodesics labelled (u,u+pi), followed by
the material meridians at their exit angles. Both paths have length
T=d+r_e+H, including the fixed source straight collar d, by central symmetry of the fixed source. Their only tangent
jump is <=delta=.000191, the true incidence bound. Both start vertically.
For their half tangent difference and their terminal half difference angle
beta, the norm along the two paths is at most

  min(sin min(pi/2,B*x+delta), sin min(pi/2,beta+delta+B*(T-x))).

This uses the spherical triangle inequality for their unit tangents and
bounds half the angle between them. The two endpoint deficits from one have
disjoint support since T>pi/B. Their integral bounds the vector displacement
of the two half chords. With b=min(pi/2,beta+delta), the upper bound is

  U = T - (pi/2-delta-cos(delta))/B - (pi/2-b-cos(b))/B.

Consequently |Rc-w|<=U for a common orthogonal R, where c and w are
individual half chords. Both the difference of chord lengths and the exact
weighted orthogonal Procrustes optimum for any nonnegative weights therefore
bound necessary discrepancies from below. A positive discrepancy excludes
that phase for the ideal input when accompanied by verified numerical errors.
Minima across finite phase samples and three refinements are floating
diagnostics. The analytic phase Lipschitz correction accounts only for the
continuous phase, not the approximation errors in the actual cone data.

Every candidate endpoint sigma has the exact time schedule sigma(t)=min(t,sigma).
The moving closed oval uses the original full clock t independently. All
ten stored times map to stored cone states without interpolation in time.
The source is invariant under a constant material phase and angular reversal
on its rotational mantle and pole. Restoring the rigid pole pose at t=0
then recovers the same initial surface. A material phase is different from
an ambient rotation. The test permits all latter rotations simultaneously.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
import r938_helical_pole_true_mantle_and_full_chiral_cap_bridge as he

base=he.base
EXPECTED='1b0df7f505af2c87fc4b68e1d283ddc46ffa372c95f86a521385bdef463375fa'
DELTA=.000191
B=5.


def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def phase_values(points,theta,count):
    n=len(points); freq=np.fft.fftfreq(n,1/n).astype(int)
    co=np.fft.fft(points,axis=0)/n
    buf=np.zeros((count,len(theta),3),complex)
    buf[freq%count]=np.exp(1j*freq[:,None]*theta[None,:])[:,:,None]*co[:,None,:]
    return (np.fft.ifft(buf,axis=0)*count).real


def precompute(pose,phi,re,profile,nphase,sign):
    X,V,_=pose; n=len(X); half=n//2
    y=phase_values(X,sign*phi,nphase); vv=phase_values(V,sign*phi,nphase)
    speed=np.linalg.norm(vv,axis=-1); vv/=speed[:,:,None]
    C=(y[:,:half]-y[:,half:])/2
    dv=np.linalg.norm(vv[:,:half]-vv[:,half:],axis=-1)/2
    angle=np.arcsin(np.clip(dv,0,1)); bb=np.minimum(np.pi/2,angle+DELTA)
    H=profile.far-profile.outer
    # In exact data antipodal lengths agree. The larger is conservative against roundoff.
    T=base.old.D_STRAIGHT+np.maximum(re[:half],re[half:])+H
    if T.min()<=np.pi/B: raise ValueError('endpoint deficit intervals may overlap')
    start=(np.pi/2-DELTA-np.cos(DELTA))/B
    U=T[None,:]-start-(np.pi/2-bb-np.cos(bb))/B
    return C,U,float(np.max(abs(speed-1)))


def moving_waist(s,n):
    points=base.old.oval(s,n)[0]; W=(points[:n//2]-points[n//2:])/2
    ax=np.abs(W[:,0]); ay=np.abs(W[:,1]); length=np.linalg.norm(W,axis=-1)
    groups=[np.ones(len(W),bool),ax>.65*ax.max(),ax>.85*ax.max(),ax>.95*ax.max(),
            ay>.75*ay.max(),length>.9*length.max()]
    return W,groups


def discrepancies(src,target):
    C,U,_=src; W,groups=target
    radii=np.linalg.norm(C,axis=-1); wr=np.linalg.norm(W,axis=-1)
    absolute=np.abs(radii-wr[None,:])-U
    each=absolute.max(axis=1); all_cost=[each]
    for group in groups:
        obs=C[:,group]; tar=W[group]; upper=U[:,group]; m=len(tar)
        cross=np.einsum('pni,nj->pij',obs,tar,optimize=True)/m
        singular=np.linalg.svd(cross,compute_uv=False)
        sq=np.mean(np.sum(obs*obs,axis=-1),axis=1)+np.mean(np.sum(tar*tar,axis=-1))-2*singular.sum(axis=1)
        all_cost.append(np.sqrt(np.maximum(sq,0))-np.sqrt(np.mean(upper*upper,axis=1)))
    return np.maximum.reduce(all_cost),absolute


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--summary',required=True); ap.add_argument('--states-dir',required=True)
    ap.add_argument('--output',default='r938_slow_pole_phase_and_symmetric_chords.json')
    args=ap.parse_args(); tic=time.perf_counter_ns()
    if digest(args.summary)!=EXPECTED: raise ValueError('wrong original helical receipt')
    parent=json.loads(Path(args.summary).read_text()); he.geometry('short-wide')
    out=dict(parent_sha256=EXPECTED,source_sha256=digest(__file__),B=B,incidence=DELTA,levels=[])
    for row in parent['levels']:
        p=he.IntegratedProfile(max(384,2*row['bend_steps']))
        state=Path(args.states_dir)/row['state_file']['name']
        if digest(state)!=row['state_file']['sha256']: raise ValueError('incorrect source checkpoint')
        with np.load(state) as st:
            phi=st['theta_ring']; re=st['r_ring']; n=len(phi)
            cones={s:st['s'+str(round(1000*s))+'_cone_XVA'] for s in he.TIMES}
        P=2*n; half=n//2; phases=2*np.pi*np.arange(P)/P
        ph_err=np.max(abs(np.angle(np.exp(1j*(phi[half:]-phi[:half]-np.pi)))))
        rec=dict(n=n,phases=P,opposite_length_discrepancy=float(np.max(abs(re[:half]-re[half:]))),
                 opposite_angle_discrepancy=float(ph_err),choices=[])
        targets={s:moving_waist(s,n) for s in he.TIMES}
        best={}
        for sign in (1,-1):
            # One true state is consumed at a time, avoiding a ten-state Fourier workspace.
            frozen={}
            for sigma,pose in cones.items():
                src=precompute(pose,phi,re,p,P,sign)
                for s in he.TIMES:
                    if sigma>s: continue
                    q,_=discrepancies(src,targets[s])
                    frozen[(sigma,s)]=(q,float(src[-1]))
                del src
            for stop in he.TIMES:
                costs=np.stack([frozen[(min(s,stop),s)][0] for s in he.TIMES])
                worst=costs.max(axis=0); ip=int(np.argmin(worst)); jp=int(np.argmax(costs[:,ip]))
                # From |C_theta|=pc and |V_theta|<=sqrt(a²+pc²B²), the
                # change in every radius, RMS norm, and terminal deficit is
                # at most this Lipschitz bound, for a fixed physical solution.
                # The derivative of the endpoint deficit w.r.t. sin(beta)
                # has magnitude <=1/B, including the added incidence delta.
                pc=float(p.p(p.outer)); a=float(p.p(p.outer,1))
                L=pc+np.hypot(a,pc*B)/B
                d=dict(stop=stop,sign=sign,best_phase=float(phases[ip]),min_worst=float(worst[ip]),
                    max_at_t=float(he.TIMES[jp]),zero_phase_worst=float(worst[0]),
                    phase_Lipschitz=L,continuous_phase_lower=float(worst[ip]-L*np.pi/P),
                    endpoint_min=float(costs[-1].min()),endpoint_at_selected=float(costs[-1,ip]),
                    inspected_speed_error=max(frozen[(min(s,stop),s)][1] for s in he.TIMES))
                rec['choices'].append(d)
                if stop not in best or best[stop]['min_worst']>d['min_worst']: best[stop]=d
        out['levels'].append(rec); out['elapsed_ns']=time.perf_counter_ns()-tic
        Path(args.output).write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
        print(json.dumps(dict(n=n,selected=[(v['stop'],v['sign'],v['best_phase'],v['min_worst'],
                v['continuous_phase_lower']) for v in best.values()])),flush=True)


if __name__=='__main__':
    main()
