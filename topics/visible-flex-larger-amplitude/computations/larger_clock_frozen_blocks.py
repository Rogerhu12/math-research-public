"""Refine a whole frozen metric with an invertible meridian block preconditioner.

Every nonlinear residual, geometric inequality, and full Cartesian derivative
is inherited unchanged from FrozenMetricClock. Only the linear coordinates of
the unknown coefficient vector are changed. The approximate rotational Gram
is used exclusively to choose a positive definite right preconditioner; its
metric and geometry are never substituted for those of the actual movie.
"""
from __future__ import annotations
import argparse, gc, hashlib, json, time
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import least_squares
from scipy.sparse.linalg import LinearOperator
from larger_clock_frozen_metric import FrozenMetricClock
from larger_torus_finite_clock import save

class MeridianBlocks:
    def __init__(self, model, x, relative_floor=1e-5):
        if not 0 < relative_floor < 1:
            raise ValueError('A strictly positive eigenvalue floor is required')
        modes=model.modes;self.count=model.count;self.blocks=[];self.receipt=[]
        a=model.unpack(x)
        r=model.S[0,False]@a[0,:,0,model.nt]
        rs=model.S[1,False]@a[0,:,0,model.nt]
        zs=model.S[1,True]@a[2,:,0,model.nt]
        we,wf,wg=[np.asarray(w)[:,0,0] for w in model.weights]
        if np.min(we)<=0 or np.min(wg)<=0:
            raise ValueError('Nonpositive preconditioner weights')
        common=np.sqrt(len(model.q)*len(model.u)/2)
        for j in range(model.nq):
            refk=1 if j==0 else 0
            ref=np.flatnonzero((modes[:,2]==j)&(modes[:,3]==refk))
            keys=[(int(modes[i,0]),int(modes[i,1])) for i in ref]
            where={k:i for i,k in enumerate(keys)}
            D=np.zeros((3*len(model.s),len(ref)))
            m=2*j
            for col,(c,n) in enumerate(keys):
                odd=(j%2==1) if c<2 else (j%2==0)
                s=model.S[0,odd][:,n];ds=model.S[1,odd][:,n]
                if c==0:
                    E=2*rs*ds/we;F=-m*rs*s/wf;G=2*r*s/wg
                elif c==1:
                    E=np.zeros_like(s);F=(r*ds-rs*s)/wf;G=2*r*m*s/wg
                else:
                    E=2*zs*ds/we;F=-m*zs*s/wf;G=np.zeros_like(s)
                D[:,col]=np.concatenate([E,F,G])*common
            normal=D.T@D
            eigen,vectors=eigh(normal,check_finite=False,driver='evd')
            high=float(eigen[-1])
            if not high>0:raise ArithmeticError('Zero meridian block')
            floor=relative_floor**2*high
            inv=(vectors/np.sqrt(np.maximum(eigen,floor))[None,:])@vectors.T
            self.receipt.append(dict(angularIndex=j,columns=len(ref),
                largestSingularValue=float(np.sqrt(high)),
                smallestSquaredEigenvalue=float(eigen[0]),
                singularFloor=float(np.sqrt(floor)),
                clippedEigenvalues=int(np.count_nonzero(eigen<floor))))
            for k in np.unique(modes[modes[:,2]==j,3]):
                ids=np.flatnonzero((modes[:,2]==j)&(modes[:,3]==k))
                loc=[where[(int(modes[i,0]),int(modes[i,1]))] for i in ids]
                block=inv[np.ix_(loc,loc)]
                if j==0 and k==0:
                    block=block/np.sqrt(2)
                self.blocks.append((ids,block))
        covered=np.concatenate([ids for ids,_ in self.blocks])
        if not np.array_equal(np.sort(covered),np.arange(self.count)):
            raise ArithmeticError('The block change omitted or repeated a coefficient')
    def apply(self, value, adjoint=False):
        value=np.asarray(value).reshape(-1)
        out=np.empty(self.count)
        for ids,block in self.blocks:out[ids]=(block.T if adjoint else block)@value[ids]
        return out

def load_model(path,ns,nq,nt,over=2,build_geometry=True):
    with np.load(path,allow_pickle=False) as z:
        prior={k:z[k].copy() for k in z.files}
    model=FrozenMetricClock(ns,nq,nt,over=over,mark_s=float(prior['mark_s']))
    x=np.zeros(model.count)
    for mode,value in zip(prior['modes'],prior['x']):
        key=tuple(map(int,mode))
        if key not in model.index:
            if value!=0:raise ValueError('Requested resolution discards an existing world mode')
        else:x[model.index[key]]=value
    model.install_pin(prior['pin_frequency'],prior['pin_coefficient'])
    if build_geometry:
        model.targets(x)
    else:
        em=model.pinned[0].mean(axis=(1,2),keepdims=True)
        gm=model.pinned[2].mean(axis=(1,2),keepdims=True)
        model.weights=[np.broadcast_to(w,model.shape) for w in (em,np.sqrt(em*gm),gm)]
    for name in ('mark_floor','minimum_area','gauge_target'):
        if name in prior:setattr(model,name,float(prior[name]))
    return model,x,prior


def operator_check(args):
    from larger_torus_spectral_chord import dot,turn
    model,x,_=load_model(args.state,args.ns,args.nq,args.nt,build_geometry=False)
    pre=MeridianBlocks(model,x,args.relative_floor)
    _,S,Q=model.first(x)
    rng=np.random.default_rng(1377)
    v=rng.normal(size=model.count);v/=np.linalg.norm(v)
    delta=pre.apply(v)
    _,dS,dQ=model.first(delta)
    rows=np.array([2*dot(S,dS)/model.weights[0],
        (dot(dS,Q)+dot(S,dQ))/model.weights[1],2*dot(Q,dQ)/model.weights[2]])
    w=rng.normal(size=rows.shape)
    a,b,c=[w[i]/model.weights[i] for i in range(3)]
    aS=2*a*S+b*Q;aQ=b*S+2*c*Q
    adj=model.raw_adjoint({(0,0):-turn(aQ),(1,0):aS,(0,1):aQ})
    lhs=float(np.sum(rows*w));rhs=float(v@pre.apply(adj,adjoint=True))
    adj_error=abs(lhs-rhs)/max(1.,abs(lhs),abs(rhs))
    del w,a,b,c,aS,aQ,adj
    def weighted_gram(y):
        _,s,q=model.first(y)
        return np.array([dot(s,s)/model.weights[0],dot(s,q)/model.weights[1],
                         dot(q,q)/model.weights[2]])
    h=1e-4
    finite=(weighted_gram(x+h*delta)-weighted_gram(x-h*delta))/(2*h)
    fd_error=float(np.linalg.norm(finite-rows)/max(1e-30,np.linalg.norm(rows)))
    if adj_error>2e-10 or fd_error>2e-7:
        raise ArithmeticError((adj_error,fd_error))
    print(json.dumps(dict(preconditionedWholeGramAdjointRelativeError=adj_error,
        preconditionedWholeGramCentralDifferenceRelativeError=fd_error,
        rows=rows.shape,coefficients=model.count,blocks=pre.receipt)),flush=True)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('state',type=Path);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--ns',type=int,default=160);p.add_argument('--nq',type=int,default=8)
    p.add_argument('--nt',type=int,default=3);p.add_argument('--passes',type=int,default=2)
    p.add_argument('--max',type=int,default=15);p.add_argument('--lsmr-max',type=int,default=250)
    p.add_argument('--relative-floor',type=float,default=1e-5)
    p.add_argument('--fine-over',type=int,default=3)
    p.add_argument('--operator-check-only',action='store_true')
    args=p.parse_args();args.out.parent.mkdir(parents=True,exist_ok=True)
    if args.operator_check_only:
        operator_check(args);return
    model,x,prior=load_model(args.state,args.ns,args.nq,args.nt)
    frozen=(prior['pin_frequency'].copy(),prior['pin_coefficient'].copy())
    anchor=x.copy();amplitude=float(prior.get('amplitude',.01))
    pairs=model.exchange(x)
    print(json.dumps(dict(inputSHA256=hashlib.sha256(args.state.read_bytes()).hexdigest(),
        initial=model.assess(x),pairScreen=pairs)),flush=True)
    save(args.out,model,x,amplitude)
    for outer in range(args.passes):
        start=time.monotonic();origin=x.copy()
        pre=MeridianBlocks(model,x,args.relative_floor)
        print(json.dumps(dict(passIndex=outer,preconditioner=pre.receipt)),flush=True)
        def residual(y):return model.residual(origin+pre.apply(y),anchor,0.)
        def jacobian(y):
            raw=model.operator(origin+pre.apply(y),anchor,0.)
            return LinearOperator(raw.shape,
                matvec=lambda v:raw.matvec(pre.apply(v)),
                rmatvec=lambda v:pre.apply(raw.rmatvec(v),adjoint=True),dtype=float)
        count=[0]
        def callback(intermediate_result):
            count[0]+=1;world=origin+pre.apply(intermediate_result.x)
            save(args.out,model,world,amplitude)
            print(json.dumps(dict(passIndex=outer,iteration=count[0],
                cost=float(intermediate_result.cost),
                elapsed=time.monotonic()-start)),flush=True)
        sol=least_squares(residual,np.zeros(model.count),jac=jacobian,
            tr_solver='lsmr',tr_options=dict(atol=1e-12,btol=1e-12,
            maxiter=args.lsmr_max,regularize=True),x_scale=1.,
            max_nfev=args.max,ftol=2e-13,xtol=2e-13,gtol=1e-12,callback=callback)
        x=origin+pre.apply(sol.x)
        if not (np.array_equal(model.pin_frequency,frozen[0])
                and np.array_equal(model.pin_coefficient,frozen[1])):
            raise ArithmeticError('The complete frozen metric changed')
        pairs=model.exchange(x)
        save(args.out,model,x,amplitude)
        print(json.dumps(dict(passIndex=outer,cost=float(sol.cost),
            optimality=float(sol.optimality),status=int(sol.status),
            evaluations=int(sol.nfev),elapsed=time.monotonic()-start,
            grid=model.assess(x),pairScreen=pairs)),flush=True)
        del sol,pre
    if args.fine_over>2:
        del model;gc.collect()
        fine,xf,last=load_model(args.out,args.ns,args.nq,args.nt,over=args.fine_over)
        print(json.dumps(dict(fine=fine.assess(xf),finePairScreen=fine.exchange(xf,120))),flush=True)
    with np.load(args.out,allow_pickle=False) as out:
        if not all(np.array_equal(out[k],a) for k,a in zip(('pin_frequency','pin_coefficient'),frozen)):
            raise ArithmeticError('Saved whole metric arrays changed')
    print(json.dumps(dict(outputSHA256=hashlib.sha256(args.out.read_bytes()).hexdigest(),
        wholeMetricArraysUnchanged=True)),flush=True)

if __name__=='__main__':main()
