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


def direction(rows,walls,metric,newton,peak,radius,return_vector=None):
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
    physical=[newton] if return_vector is None else [newton,return_vector]
    A=np.column_stack([green,-green,*[jac@v.ravel() for v in physical],-epigraph])/peak
    objective=np.r_[np.full(2*len(b),1e-5),np.zeros(len(physical)),1.]
    budget=np.r_[np.ones(2*len(b)),np.zeros(len(physical)+1)]
    result=linprog(objective,A_ub=np.vstack([A,budget]),b_ub=np.r_[-b/peak,radius],
                   bounds=[(0,None)]*(2*len(b))+[(-1,1)]+[(0,1)]*(len(physical)-1)+[(0,None)],method='highs')
    if not result.success:
        return None
    coeffs=result.x
    w=(coeffs[:len(b)]-coeffs[len(b):2*len(b)])*scales
    beta=coeffs[2*len(b):-1]
    delta=(w@Z).reshape(newton.shape)+sum(q*v for q,v in zip(beta,physical))
    return delta,float(beta[0]) if len(beta)==1 else beta.tolist(),float(coeffs[-1])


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


def trial_curvature_rows(d,trial,limit,ceiling,peak):
    E,F,G,det=d.first
    result=[]
    for col in (0,1):
        ids=trial.candidates(abs(trial.K[:,col]),limit)
        p,q=(x[ids] for x in trial.dirs[col])
        norm=np.sqrt(E[ids]*p*p+2*F[ids]*p*q+G[ids]*q*q)
        p,q=p/norm,q/norm
        V,U,A,B,C=(x[ids] for x in (d.V,d.U,d.A,d.B,d.D))
        tangent=p[:,None]*V+q[:,None]*U
        acc=p[:,None]**2*A+2*(p*q)[:,None]*B+q[:,None]**2*C
        normal=d.N[ids]
        k=D.dot(acc,normal)
        av,au=D.dot(acc,V),D.dot(acc,U)
        av,au=(G[ids]*av-F[ids]*au)/det[ids],(E[ids]*au-F[ids]*av)/det[ids]
        vp,up=d.basis(1,ids),d.basis(2,ids)
        dd=p[:,None,None]**2*d.basis(3,ids)+2*(p*q)[:,None,None]*d.basis(4,ids)+q[:,None,None]**2*d.basis(5,ids)
        dd=dd-av[:,None,None]*vp-au[:,None,None]*up
        first=p[:,None,None]*vp+q[:,None,None]*up
        j=dd[:,:,:,None]*normal[:,None,None,:]-first[:,:,:,None]*(2*k[:,None]*tangent)[:,None,None,:]
        sign=np.sign(trial.K[ids,col])
        result.append((.035*sign[:,None,None,None]*j,.035*(sign*k-ceiling)))
    return result


def regularized_operator(original,coarse,scale,strength,points):
    from scipy.sparse.linalg import LinearOperator
    if not strength:return original
    length=.28
    R=P.BandRiesz(coarse,length)
    factors=np.stack([np.stack([np.tril(chol[0]) for chol in block.f]) for block in R.blocks])
    weight=strength*np.sqrt(points)/length**2
    def apply_flat(x,transpose):
        data=x.reshape(2,coarse.one.nr,coarse.nu,3).transpose(0,2,1,3)
        arr=(factors if transpose else factors.swapaxes(-1,-2)) @ data
        return arr.transpose(0,2,1,3).reshape(-1,3)
    def mv(x):
        val=weight*apply_flat(x.reshape(-1,3)*scale[:,None],False)
        return np.r_[original.matvec(x),val.ravel()]
    def rmv(y):
        extra=apply_flat(y[original.shape[0]:],True)
        return original.rmatvec(y[:original.shape[0]])+(weight*extra*scale[:,None]).ravel()
    out=LinearOperator((original.shape[0]+original.shape[1],original.shape[1]),matvec=mv,rmatvec=rmv,dtype=float)
    rng=np.random.default_rng(423)
    a=rng.normal(size=out.shape[1]);b=rng.normal(size=out.shape[0])
    lhs=out.matvec(a)@b;rhs=a@out.rmatvec(b)
    assert abs(lhs-rhs)<1e-10*(1+abs(lhs)+abs(rhs)),(lhs,rhs)
    return out


def outer_support(space,cut):
    lower=(space.arc.length(5,np.array([cut]))[0]-space.l1)/space.outer
    upper=(space.arc.length(0,np.array([1-cut]))[0]-space.l1+space.total)/space.outer
    assert 0<lower<.5<upper<1
    knots=space.one.bs.t
    indices=np.arange(space.one.nr)+3
    active=(knots[indices]>=lower)&(knots[indices+6]<=upper)
    assert active.any()
    return np.r_[active,np.zeros_like(active)]


def solve(o):
    parent=D.module('3f95_strong_waist_complete_rolled_shoulder').Outer(o.seed)
    with np.load(o.warm,allow_pickle=False) as f:
        meta={k:f[k] for k in f.files if k!='c'}
        c=f['c']
    assert D.X.sha(c)==o.expected
    assert str(meta['physics'])==D.module('3f95_strong_waist_complete_rolled_shoulder').EXPECTED and str(meta['target'])==D.TARGET
    anchor=None
    if o.anchor:
        if not o.anchor_expected:raise ValueError('explicit coefficient SHA required for the curvature restoration field')
        with np.load(o.anchor,allow_pickle=False) as f:
            assert all(np.array_equal(f[k],v) for k,v in meta.items()) and f['c'].shape==c.shape
            anchor=f['c']
        assert D.X.sha(anchor)==o.anchor_expected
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
    gauss=module('3f95_short_waist_rolled_gauss_step') if o.gauss else None
    gauss_ref=[gauss.target(D.X.J.Waist(),g) for g in grids] if gauss else []
    sparse=module('3f95_short_waist_rolled_sparse_contacts') if o.stream else None
    pack=sparse.pack if sparse else list
    R=P.BandRiesz(s,o.length)
    support=outer_support(s,o.outer_start) if o.outer_start else None
    if support is not None:
        if anchor is not None:raise ValueError('return-field secant must not move the protected annulus')
        original_inverse=R.inverse
        def supported_inverse(jac):
            mask=support[None,:,None,None]
            return original_inverse(jac*mask)*mask
        R.inverse=supported_inverse
        print('outer_support',o.outer_start,int(support.sum()),'of',s.nr,flush=True)
    assess=lambda field:[g.evaluate(field) for g in grids]
    obs=assess(c);validation=held.evaluate(c)
    print('start',json.dumps(dict(field=o.expected,grids=obs,held=validation)),flush=True)
    ceiling=1/o.radius-o.safety
    if anchor is not None:
        print('return_field',o.anchor_expected,json.dumps(assess(anchor)+[held.evaluate(anchor)]),flush=True)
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
        if support is not None:scale*=outer_support(coarse,o.outer_start).repeat(coarse.nu)
        rhs=np.r_[-(res*sw[:,None]).ravel(),np.zeros(op.shape[1]),conditions]
        op=regularized_operator(op,coarse,scale,o.sobolev,len(v))
        if o.sobolev:rhs=np.r_[rhs,np.zeros(op.shape[1])]
        if gauss:
            if it==0:print('gauss_derivative',gauss.check(coarse_grids[it%3],parent_data[it%3],scale),flush=True)
            op,rhs,defect=gauss.combine(op,coarse_grids[it%3],scale,parent_data[it%3],*gauss_ref[it%3],rhs,o.gauss)
            print('gauss_residual',defect,flush=True)
        sol=lsmr(op,rhs,atol=1e-9,btol=1e-9,maxiter=o.iterations)
        newton=lift(coarse,s,sol[0].reshape(-1,3)*scale[:,None])
        if support is not None:assert not np.any(newton.reshape(s.nr,s.nu,3)[~support])
        rows=[r for d in parent_data for r in pack(d.metric(d,o.sites))]
        wall_ceiling=ceiling if support is not None else min(ceiling,1/.370-.0005)
        walls=[w for d in parent_data for w in pack([(j,b-peak) for j,b in d.walls(4,wall_ceiling,peak,scale=.035)])]
        seeds=assess(c+newton)
        if o.trial_walls:
            for d,g in zip(parent_data,score_grids):
                walls.extend(pack(trial_curvature_rows(d,P.Physical(g,c+newton),2,ceiling-.0003,peak)))
        rejected={}
        log=dict(istop=sol[1],iters=sol[2],normr=sol[3],trial=[r['peak'] for r in seeds],trial_K=max(r['K'] for r in seeds),rounds=[])
        for exchange in range(o.exchange):
            choices=[]
            return_vector=None if anchor is None else anchor-c
            propose=sparse.prices(rows,walls,R,newton,peak,return_vector) if sparse else None
            for trust in (3.,10.):
                answer=propose(trust) if propose else direction(rows,walls,R,newton,peak,trust,return_vector)
                if answer is None:continue
                delta,beta,linear=answer
                whole=assess(c+delta);worst=max(q['peak'] for q in whole)
                choices.append((worst,delta))
                log['rounds'].append([exchange,trust,beta,linear,worst])
                for alpha in (1.,.5,.25,.125,.06,.03,.012,.005):
                    y=c+alpha*delta
                    g=whole if alpha==1 else assess(y)
                    p=max(q['peak'] for q in g)
                    if best is not None and p>=best[0]:continue
                    if any(a['peak']>=b['peak'] for a,b in zip(g,obs)):
                        rejected['gram']=rejected.get('gram',0)+1;continue
                    if max(a['K'] for a in g)>=ceiling or max(a['rmax'] for a in g)>=1.848:
                        rejected['geometry']=rejected.get('geometry',0)+1;continue
                    test=held.evaluate(y)
                    if test['peak']>=validation['peak'] or test['K']>=ceiling or test['rmax']>=1.848:
                        rejected['fourth']=rejected.get('fourth',0)+1;continue
                    mat=D.material(s,y)
                    if mat>.185:
                        best=p,y,g,test,dict(round=exchange,trust=trust,beta=beta,alpha=alpha,mat=mat)
            if exchange+1<o.exchange and choices:
                delta=min(choices,key=lambda x:x[0])[1]
                for d,g in zip(parent_data,score_grids):
                    trial=P.Physical(g,c+delta)
                    rows.extend(pack(d.metric(trial,o.add_sites)))
                    if o.trial_walls:walls.extend(pack(trial_curvature_rows(d,trial,2,ceiling-.0003,peak)))
        log['rejected']=rejected
        del parent_data,rows,walls,op
        print('model',json.dumps(log),flush=True)
        if best is None:break
        _,c,obs,validation,chosen=best
        np.savez(o.out,c=c,**meta)
        if o.snapshots:
            o.snapshots.mkdir(exist_ok=True,parents=True)
            (o.snapshots/(D.X.sha(c)+'.npz')).write_bytes(o.out.read_bytes())
        print('accepted',json.dumps(dict(step=it+1,coeff=D.X.sha(c),grids=obs,hold=validation,choice=chosen)),flush=True)
    print('final',json.dumps(dict(field=D.X.sha(c),grids=obs,hold=validation)),flush=True)


if __name__=='__main__':
    q=argparse.ArgumentParser()
    for name in ('seed','warm','out'):q.add_argument(name,type=Path)
    q.add_argument('--expected',required=True);q.add_argument('--rad',type=int,default=72);q.add_argument('--angles',type=int,default=111)
    q.add_argument('--steps',type=int,default=12);q.add_argument('--sites',type=int,default=5);q.add_argument('--add-sites',type=int,default=3)
    q.add_argument('--iterations',type=int,default=85);q.add_argument('--exchange',type=int,default=3)
    q.add_argument('--coarse-spans',type=int,default=32);q.add_argument('--coarse-degree',type=int,default=11)
    q.add_argument('--outer-start',type=float,default=0.);q.add_argument('--snapshots',type=Path)
    q.add_argument('--stream',action='store_true');q.add_argument('--anchor',type=Path);q.add_argument('--anchor-expected')
    q.add_argument('--gauss',type=float,default=0.)
    q.add_argument('--sobolev',type=float,default=0.)
    q.add_argument('--trial-walls',action='store_true');q.add_argument('--radius',type=float,default=.3695);q.add_argument('--safety',type=float,default=0.)
    q.add_argument('--coarse-curvature',type=float,default=0.)
    q.add_argument('--length',type=float,default=.062)
    solve(q.parse_args())
