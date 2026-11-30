"""Price a full metric Newton displacement and solve for its joint correction from actual spectral contacts."""
import argparse
import copy
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse.linalg import lsmr


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


P=module('3f95_short_waist_rolled_peak_exchange')
D=P.D


def direction(rows,walls,metric,newton,peak,radius):
    J=np.concatenate([jac for jac,_ in rows+walls])
    b=np.concatenate([value for _,value in rows+walls])
    n_contacts=sum(len(value) for _,value in rows)
    Z=metric.inverse(J).reshape(len(b),-1)
    jac=J.reshape(len(b),-1)
    gram=jac@Z.T
    norms=np.sqrt(np.maximum(1e-18,np.diag(gram)))
    scales=(peak/np.median(norms[:n_contacts]))/norms
    green=gram*scales
    epigraph=np.r_[np.ones(n_contacts),np.zeros(len(b)-n_contacts)]
    A=np.column_stack([green,-green,jac@newton.ravel(),-epigraph])/peak
    objective=np.r_[np.full(2*len(b),1e-5),0.,1.]
    budget=np.r_[np.ones(2*len(b)),0.,0.]
    result=linprog(objective,A_ub=np.vstack([A,budget]),b_ub=np.r_[-b/peak,radius],
                   bounds=[(0,None)]*(2*len(b))+[(-1,1),(0,None)],method='highs')
    if not result.success:
        return None
    coeffs=result.x
    w=(coeffs[:len(b)]-coeffs[len(b):2*len(b)])*scales
    return (w@Z).reshape(newton.shape)+coeffs[-2]*newton, float(coeffs[-2]), float(coeffs[-1])


def lift(coarse,fine,c):
    from scipy.interpolate import BSpline
    old,new=coarse.one.bs.t,fine.one.bs.t
    nk=len(coarse.ks)
    assert np.array_equal(coarse.ks,fine.ks[:nk]) and fine.spans%coarse.spans==0
    dest=np.zeros((2,fine.one.nr,fine.nu,3));panels=c.reshape(2,coarse.one.nr,coarse.nu,3)
    inds=np.r_[0,np.arange(1,nk+1),1+len(fine.ks)+np.arange(nk)]
    for band,src in enumerate(panels):
        b=BSpline(old,np.pad(src,((3,3),(0,0),(0,0))),5)
        for knot,mult in zip(*np.unique(new,return_counts=True)):
            count=mult-np.count_nonzero(old==knot)
            if count:b=b.insert_knot(knot,int(count))
        assert np.array_equal(b.t,new)
        dest[band][:,inds,:]=b.c[3:-3]
    return dest.reshape(-1,3)


def solve(o):
    parent=D.module('3f95_strong_waist_complete_rolled_shoulder').Outer(o.seed)
    with np.load(o.warm,allow_pickle=False) as f:
        meta={k:f[k] for k in f.files if k!='c'}
        c=f['c']
    assert D.X.sha(c)==o.expected
    assert str(meta['physics'])==D.module('3f95_strong_waist_complete_rolled_shoulder').EXPECTED and str(meta['target'])==D.TARGET
    n=int(meta['spans'])
    assert np.array_equal(meta['ks'],np.arange(1,len(meta['ks'])+1)) and str(meta['radial'])=='clamped-two-bands' and int(meta['equator_multiplicity'])==3
    s=D.Bands(parent,n,len(meta['ks']))
    grids=[D.Grid(s,o.rad+dr,o.angles+da,off,h*np.pi/3) for dr,da,off,h in [(0,0,.531,0),(9,15,.293,1),(17,29,.732,.41)]]
    held=D.Grid(s,o.rad+23,o.angles+38,.385,.7*np.pi/3)
    coarse=D.Bands(parent,o.coarse_spans,o.coarse_degree)
    coarse_grids=[]
    for g in grids+[held]:
        cg=copy.copy(g)
        cg.S=coarse
        angular=[D.csr_matrix(D.X.A.J.fs(g.u-g.h,coarse.ks,k)) for k in (0,1,2)]
        r=[coarse.factors(j,t) for j,t in g.block]
        cg.B=[D.X.A.tensor.Maps([(z[a],angular[b]) for z in r]) for a,b in D.X.J.JET]
        coarse_grids.append(cg)
    R=P.BandRiesz(s,o.length)
    assess=lambda field:[g.evaluate(field) for g in grids]
    obs=assess(c);validation=held.evaluate(c)
    print('start',json.dumps(dict(field=o.expected,grids=obs,held=validation)),flush=True)
    for it in range(o.steps):
        best=None
        peak=max(q['peak'] for q in obs)
        train=grids[it%3]
        row,res,v,u,h=train.evaluate(c,True)
        weight=1+20*(h/row['peak'])**3
        score_grids=grids+[held]
        parent_data=[P.Physical(g,c) for g in score_grids]
        contacts=[]
        conditions=[]
        if o.coarse_curvature:
            for d,cg in zip(parent_data,coarse_grids):
                view=copy.copy(d);view.S=coarse;view.g=cg
                for jac,z in view.walls(9,2.695,0.,scale=1.):
                    active=z>-.085
                    if np.any(active):
                        contacts.append(jac[active].reshape(np.sum(active),-1)*o.coarse_curvature)
                        conditions.extend(-np.maximum(0.,z[active])*o.coarse_curvature)
        contact=np.concatenate(contacts) if contacts else None
        op,sw,scale=coarse_grids[it%3].system(v,u,weight,.15,contact)
        sol=lsmr(op,np.r_[-(res*sw[:,None]).ravel(),np.zeros(op.shape[1]),conditions],atol=1e-9,btol=1e-9,maxiter=o.iterations)
        newton=lift(coarse,s,sol[0].reshape(-1,3)*scale[:,None])
        rows=[r for d in parent_data for r in d.metric(d,o.sites)]
        walls=[(j,b-peak) for d in parent_data for j,b in d.walls(4,1/.370-.0005,peak,scale=.035)]
        seeds=assess(c+newton)
        log=dict(istop=sol[1],iters=sol[2],normr=sol[3],trial=[r['peak'] for r in seeds],trial_K=max(r['K'] for r in seeds),rounds=[])
        for exchange in range(o.exchange):
            choices=[]
            for trust in (3.,10.):
                answer=direction(rows,walls,R,newton,peak,trust)
                if answer is None:continue
                delta,beta,linear=answer
                whole=assess(c+delta);worst=max(q['peak'] for q in whole)
                choices.append((worst,delta))
                log['rounds'].append([exchange,trust,beta,linear,worst])
                for alpha in (1.,.5,.25,.125,.06,.03,.012,.005):
                    y=c+alpha*delta
                    g=whole if alpha==1 else assess(y)
                    p=max(q['peak'] for q in g)
                    if (best is not None and p>=best[0]) or any(a['peak']>=b['peak'] for a,b in zip(g,obs)):continue
                    if max(a['K'] for a in g)>=1/.3695 or max(a['rmax'] for a in g)>=1.848:continue
                    test=held.evaluate(y)
                    if test['peak']>=validation['peak'] or test['K']>=1/.3695 or test['rmax']>=1.848:continue
                    mat=D.material(s,y)
                    if mat>.185:
                        best=p,y,g,test,dict(round=exchange,trust=trust,beta=beta,alpha=alpha,mat=mat)
            if exchange+1<o.exchange and choices:
                delta=min(choices,key=lambda x:x[0])[1]
                for d,g in zip(parent_data,score_grids):
                    rows.extend(d.metric(P.Physical(g,c+delta),o.add_sites))
        del parent_data,rows,walls,op
        print('model',json.dumps(log),flush=True)
        if best is None:break
        _,c,obs,validation,chosen=best
        np.savez(o.out,c=c,**meta)
        print('accepted',json.dumps(dict(step=it+1,coeff=D.X.sha(c),grids=obs,hold=validation,choice=chosen)),flush=True)
    print('final',json.dumps(dict(field=D.X.sha(c),grids=obs,hold=validation)),flush=True)


if __name__=='__main__':
    q=argparse.ArgumentParser()
    for name in ('seed','warm','out'):q.add_argument(name,type=Path)
    q.add_argument('--expected',required=True);q.add_argument('--rad',type=int,default=72);q.add_argument('--angles',type=int,default=111)
    q.add_argument('--steps',type=int,default=12);q.add_argument('--sites',type=int,default=5);q.add_argument('--add-sites',type=int,default=3)
    q.add_argument('--iterations',type=int,default=85);q.add_argument('--exchange',type=int,default=3)
    q.add_argument('--coarse-spans',type=int,default=32);q.add_argument('--coarse-degree',type=int,default=11)
    q.add_argument('--coarse-curvature',type=float,default=0.)
    q.add_argument('--length',type=float,default=.062)
    solve(q.parse_args())
