"""Actual coupled Gram corrections in soft meridian directions.

This is an auxiliary coarse solve for the SAME frozen physical problem.
The original residual, geometry, material witness and complete metric remain
unchanged. Every accepted trial is checked against the original full residual
and strict inactive geometry. No discarded SVD direction is called an equation
solution; the whole world basis remains available to the full solver afterward.
"""
from __future__ import annotations
import argparse,gc,hashlib,json,time
from pathlib import Path
import numpy as np
from scipy.linalg import eigh,lstsq
from larger_clock_frozen_blocks import load_model,MeridianBlocks
from larger_torus_finite_clock import save
from larger_torus_spectral_chord import dot
from larger_torus_smooth_step import EPS

def strict_geometry(model,x):
    z=model.build(x)
    rows=[*z['values'],z['marks'],z['pairvals']]
    worst=max((float(np.max(v)) for v in rows if v.size),default=-np.inf)
    return worst<=-EPS,worst

def soft_basis(model,x,angular,per_block,relative_floor):
    pre=MeridianBlocks(model,x,relative_floor)
    vectors=[];record=[]
    for ids,block in pre.blocks:
        modes=model.modes[ids]
        j=int(modes[0,2]);k=int(modes[0,3])
        if k!=0 or j>=angular:continue
        take=min(per_block,len(ids))
        eig,vec=eigh(block,subset_by_index=(len(ids)-take,len(ids)-1),
                     check_finite=False,driver='evr')
        for c in range(take):
            v=np.zeros(model.count);v[ids]=vec[:,c];vectors.append(v)
        record.append(dict(angularIndex=j,timeIndex=k,count=take,
                           inverseReferenceScales=eig.tolist()))
    del pre;gc.collect()
    if not vectors:raise ValueError('No coarse directions selected')
    basis=np.column_stack(vectors)
    error=float(np.max(abs(basis.T@basis-np.eye(len(vectors)))))
    if error>1e-10:raise ArithmeticError(('basis orthogonality',error))
    return basis,record

def gram_rows(model,x):
    _,s,q=model.first(x)
    return np.array([dot(s,s)/model.weights[0],
                     dot(s,q)/model.weights[1],dot(q,q)/model.weights[2]]).reshape(-1)

def actual_columns(model,x,basis):
    _,s,q=model.first(x)
    a=np.empty((3*model.size,basis.shape[1]),order='F')
    for j in range(basis.shape[1]):
        _,ds,dq=model.first(basis[:,j])
        a[:,j]=np.array([2*dot(s,ds)/model.weights[0],
            (dot(ds,q)+dot(s,dq))/model.weights[1],
            2*dot(q,dq)/model.weights[2]]).reshape(-1)
    return a

def main():
    p=argparse.ArgumentParser()
    p.add_argument('state',type=Path);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--ns',type=int,default=192)
    p.add_argument('--nq',type=int,default=10)
    p.add_argument('--nt',type=int,default=4)
    p.add_argument('--angular',type=int,default=4)
    p.add_argument('--per-block',type=int,default=2)
    p.add_argument('--passes',type=int,default=3)
    p.add_argument('--relative-floor',type=float,default=1e-7)
    p.add_argument('--rcond',type=float,default=1e-12)
    p.add_argument('--backtracks',type=int,default=12)
    args=p.parse_args()
    if args.passes<1 or args.per_block<1 or args.backtracks<1:raise ValueError('Positive budgets')
    model,x,prior=load_model(args.state,args.ns,args.nq,args.nt)
    frozen=[prior[k].copy() for k in ('pin_frequency','pin_coefficient')]
    anchor=x.copy();amplitude=float(prior.get('amplitude',.01))
    args.out.parent.mkdir(parents=True,exist_ok=True)
    pairs=model.exchange(x)
    initial=model.assess(x)
    ok,worst=strict_geometry(model,x)
    if not ok:raise ValueError(('Original geometry is active; use the full solver',worst))
    print(json.dumps(dict(inputSHA256=hashlib.sha256(args.state.read_bytes()).hexdigest(),
        initial=initial,pairScreen=pairs,originalGeometryMaximum=worst)),flush=True)
    save(args.out,model,x,amplitude)
    for outer in range(args.passes):
        start=time.monotonic();old=model.assess(x)
        residual=model.residual(x,anchor,0.)
        initial_cost=float(residual@residual/2)
        basis,blocks=soft_basis(model,x,args.angular,args.per_block,args.relative_floor)
        a=actual_columns(model,x,basis)
        if outer==0:
            v=np.random.default_rng(1386).normal(size=basis.shape[1])
            v/=np.linalg.norm(v);direction=basis@v;h=1e-6
            finite=(gram_rows(model,x+h*direction)-gram_rows(model,x-h*direction))/(2*h)
            analytic=a@v
            error=float(np.linalg.norm(finite-analytic)/max(1e-30,np.linalg.norm(analytic)))
            if error>2e-7:raise ArithmeticError(('actual coarse derivative',error))
            print(json.dumps(dict(actualCoarseCentralDifferenceRelativeError=error,
                completeMetricRows=int(a.shape[0]),coarseColumns=int(a.shape[1]))),flush=True)
            del finite,analytic,direction
        rhs=-residual[:3*model.size].copy();del residual
        scale=np.linalg.norm(a,axis=0)
        if np.any(scale==0):raise ArithmeticError('A selected physical direction has zero actual derivative')
        a/=scale[None,:]
        sol,_,rank,singular=lstsq(a,rhs,cond=args.rcond,lapack_driver='gelsd',
                                 check_finite=False)
        linear=rhs-a@sol
        projected_error=float(np.linalg.norm(a.T@linear)/
                              max(1e-30,np.linalg.norm(a.T@rhs)))
        predicted_cost=float(linear@linear/2)
        delta=basis@(sol/scale)
        del a,basis,rhs,linear;gc.collect()
        accepted=False;trials=[]
        for back in range(args.backtracks):
            alpha=2.**(-back);trial=x+alpha*delta
            ok,worst=strict_geometry(model,trial)
            if not ok:
                trials.append(dict(alpha=alpha,strictGeometry=False,geometryMaximum=worst))
                continue
            rr=model.residual(trial,anchor,0.);cost=float(rr@rr/2);del rr
            actual=model.assess(trial)
            trials.append(dict(alpha=alpha,strictGeometry=True,cost=cost,
                relativeGram=actual['relativeGram'],geometryMaximum=worst))
            # Preserve both the original complete least-square objective and
            # the actual sampled operator error; neither replaces the later
            # all-domain Fourier certificate.
            if cost<initial_cost and actual['relativeGram']<old['relativeGram']:
                x=trial;accepted=True;break
        if not all(np.array_equal(getattr(model,k),v)
                   for k,v in zip(('pin_frequency','pin_coefficient'),frozen)):
            raise ArithmeticError('The whole metric arrays changed')
        pairs=model.exchange(x)
        ok,worst=strict_geometry(model,x)
        if not ok:raise ArithmeticError(('Newly exchanged original geometry is active',worst))
        save(args.out,model,x,amplitude)
        print(json.dumps(dict(passIndex=outer,coarseBlocks=blocks,rank=int(rank),
            singularValues=singular.tolist(),actualColumnNorms=scale.tolist(),
            projectedNormalRelativeError=projected_error,
            initialCost=initial_cost,predictedLinearCost=predicted_cost,
            physicalCoefficientStepNorm=float(np.linalg.norm(delta)),
            accepted=accepted,trials=trials,final=model.assess(x),
            pairScreen=pairs,elapsed=time.monotonic()-start)),flush=True)
        if not accepted:break
    with np.load(args.out,allow_pickle=False) as out:
        if not all(np.array_equal(out[k],v)
                   for k,v in zip(('pin_frequency','pin_coefficient'),frozen)):
            raise ArithmeticError('The saved complete tensor changed')
    print(json.dumps(dict(outputSHA256=hashlib.sha256(args.out.read_bytes()).hexdigest(),
        wholeMetricArraysUnchanged=True)),flush=True)

if __name__=='__main__':main()
