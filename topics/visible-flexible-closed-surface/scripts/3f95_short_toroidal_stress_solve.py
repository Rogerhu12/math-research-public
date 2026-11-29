#!/usr/bin/env python3
"""Continue a three-stage physical torus with two genuine integral-gradient directions."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[name]="1"
import numpy as np
from scipy.linalg import solve
from scipy.optimize import linprog

HERE=Path(__file__).resolve().parent
def module(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
wall=module("3f95_short_toroidal_chart_measure_wall")
chain=module("3f95_short_toroidal_chart_successor")
X,A,B,D=wall.X,wall.A,wall.B,wall.D

def integral_directions(p,shape,inv):
    # The coarse derivative is taken in the actual position family: native
    # donor, local correction, and all three archived global tensors included.
    n,m=22,10
    nr,nc=n-1,3*m+2
    coarse=wall.Invariants(p,(nr,nc))
    zero=np.zeros((nr,nc))
    basis=np.eye(nr*nc).reshape(nr,nc,-1)
    val,raw=coarse.values(zero,basis)
    modes=np.array([k for k in range(m+1) for axis in range(3) if axis!=1 or k])
    diff0=np.diff(np.eye(nr),axis=0);diff1=np.diff(np.eye(nr),n=2,axis=0)
    radial=np.eye(nr)+2*diff0.T@diff0+7*diff1.T@diff1
    jac=np.stack((raw[0],.5*(raw[1]+raw[2])))
    smoothing=1/(1+(modes/5.)**4)
    smoothed=np.vstack([(solve(radial,j.reshape(nr,nc),assume_a="pos")*smoothing[None,:]).ravel() for j in jac])
    gram=jac@smoothed.T
    norms=np.sqrt(np.diag(gram));unit=gram/(norms[:,None]*norms[None,:])
    if not np.all(np.isfinite(unit)) or np.linalg.eigvalsh(unit)[0]<1e-7:
        raise ArithmeticError(("Indistinguishable physical area and capacity gradients",gram))
    scale=5*np.maximum(2e-6,abs(np.array([val[0],.5*(val[1]+val[2])])))
    coeff=smoothed.T@((solve(unit,np.diag(scale/norms),assume_a="pos"))/norms[:,None])
    # Greville interpolation places both physical coarse positions into the
    # finer chosen Cartesian basis. The selected field is the resulting
    # fine tensor; its integral derivative is independently evaluated below.
    N=shape[0]+1
    knots=np.r_[[0.]*5,np.linspace(0,1,N+1),[1.]*5]
    t=np.array([knots[i+1:i+6].mean() for i in range(len(knots)-6)])[3:-3]
    transfer=solve(D.base.radial(t,N,0),D.base.radial(t,n,0))
    out=[]
    for c in coeff.T:
        v=np.zeros(shape);v[:,:nc]=transfer@c.reshape(nr,nc);out.append(v)
    _,check=inv.values(np.zeros(shape),np.stack(out,axis=-1))
    response=np.vstack((check[0],.5*(check[1]+check[2])))
    err=np.max(abs(response-np.diag(scale)))
    if err>3e-9:raise ArithmeticError(("Incorrect fine true integral gradients",err,response,scale))
    print(json.dumps(dict(stage="two_true_integral_position_columns",baseline=val.tolist(),
        response=response.tolist(),requested=scale.tolist(),max_transfer_derivative_error=float(err))),flush=True)
    return out

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ("archive","manifest","data","out","chain"):
        ap.add_argument("--"+name,type=Path,required=True)
    ap.add_argument("--positions",type=Path,nargs="+",required=True)
    ap.add_argument("--steps",type=int,default=14)
    o=ap.parse_args();o.kind="pairs";o.out.mkdir(exist_ok=False)
    chain.install(X,o.chain,"chain");p=X.init(o);pdirs=[]
    for filename in o.positions:
        with np.load(filename) as z:
            if str(z["target"])!=p.frozen.identity or str(z["parent"])!=p.result["selected_field"]:
                raise ValueError("The proposed tensor is from another physical position")
            v=z["c"].copy()
            if pdirs and v.shape!=pdirs[0].shape:raise ValueError("Different Cartesian trial bases")
            pdirs.extend(wall.masks(v))
    shape=v.shape;inv=wall.Invariants(p,shape);pdirs.extend(integral_directions(p,shape,inv))
    dirs=np.stack(pdirs,axis=-1);del pdirs
    ps=np.array([g["peak"] for key in ("before","after") for g in p.result[key]])
    phase=np.remainder(ps[:,1],2*np.pi/3);phase=np.minimum(phase,2*np.pi/3-phase)
    t1=np.unique(np.r_[0.,1.,(np.arange(169)+.31)/169,np.linspace(0,.25,61)])
    u1=(np.arange(109)+.381)*np.pi/(3*109)
    t2=np.unique(np.r_[0.,1.,(np.arange(231)+.714)/231,np.linspace(.015,.214,88)])
    u2=np.unique(np.r_[0.,np.pi/3,(np.arange(139)+.651)*np.pi/(3*139)])
    t3=np.unique(np.r_[.045906474820143886,.16101438848920863,ps[:,0]])
    u3=np.unique(np.r_[0.,np.pi/3,phase,(np.arange(421)+.29)*np.pi/(3*421)])
    grids=[wall.Mesh(p,t,u,shape,label) for t,u,label in [(t1,u1,"original_training"),(t2,u2,"original_staggered"),(t3,u3,"actual_parent_peaks")]]
    co=np.zeros(shape);parameters=np.zeros(dirs.shape[-1]);old=[g.observe(co) for g in grids];base=np.array([r[0] for r in old])
    trust=.045;history=[]
    for step in range(1,o.steps+1):
        G=[];rhs=[]
        for j,g in enumerate(grids):
            mat,values=g.constraints(co,dirs,.88*old[j][0])
            G.append(np.column_stack((mat/base[j],-np.ones(len(mat)),np.zeros(len(mat)))))
            rhs.append(-values/base[j])
            wm,wb=g.curvature_planes(co,dirs,max(8.55,old[j][2]+1e-7))
            if len(wm):
                G.append(np.column_stack((wm,np.zeros((len(wm),2)))));rhs.append(wb)
        val,jac=inv.values(co,dirs)
        bound=np.maximum(abs(val),9.5e-7)
        avail=np.maximum(0.,abs(val)-7.5e-7)
        for sign in (1.,-1.):
            G.append(np.column_stack((sign*jac/bound[:,None],np.zeros(3),avail/bound)))
            rhs.append((bound-sign*val)/bound)
        G=np.vstack(G);rhs=np.concatenate(rhs)
        scores=[]
        for reward in (.055,.21):
            res=linprog(np.r_[np.zeros(len(parameters)),1.,-reward],A_ub=G,b_ub=rhs,
                bounds=[(-trust,trust)]*len(parameters)+[(0.,None),(0.,.30)],method="highs")
            if not res.success:raise RuntimeError(("The explicit zero-position, zero-progress feasible point was lost",res.message))
            delta=np.einsum("rcs,s->rc",dirs,res.x[:-2],optimize=True)
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                trial=co+alpha*delta
                ints=inv.values(trial)
                if not np.all(abs(ints)<np.maximum(1e-6,abs(val))):continue
                obs=[g.observe(trial) for g in grids]
                if all(v[0]<w[0] and v[1]==0. and v[2]<=max(8.615,w[2]-.000015) for v,w in zip(obs,old)):
                    scores.append((max(v[0]/b for v,b in zip(obs,base)),alpha,reward,res.x,trial,obs,ints))
                    break
        if not scores:
            trust*=.40
            print(json.dumps(dict(step=step,accepted=False,trust=trust,actual_integrals=val.tolist())),flush=True)
            if trust<8e-5:break
            continue
        score,alpha,reward,lp,co,old,ints=min(scores,key=lambda item:item[0]);parameters+=alpha*lp[:-2]
        trust=min(.10,trust*(1.25 if alpha>.5 else .9))
        history.append(dict(step=step,alpha=alpha,reward=reward,beta=float(lp[-1]),trust=trust,
            score=score,grids=old,true_integrals=ints.tolist()))
        print(json.dumps(history[-1]),flush=True)
        np.savez(o.out/"accepted.npz",c=co,parameters=parameters,base=p.result["selected_field"],target=p.frozen.identity)
    summary=dict(target=p.frozen.identity,parent=p.result["selected_field"],basis=[A.sha(f) for f in o.positions],
        dimension=len(parameters),before=base.tolist(),after=old,history=history,source=A.sha(Path(__file__)))
    (o.out/"result.json").write_text(json.dumps(summary)+"\n")

if __name__=="__main__":main()
