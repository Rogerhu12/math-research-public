"""Actual H010/F1.875 K57 material carrier with an added free, compact cubic meridian family."""
from copy import copy
import json
from types import SimpleNamespace
import shutil
import time

import numpy as np
from scipy.linalg import cholesky, solve_triangular

import amplitude_H010_phase5_actual_K49_K57_membrane_location_4f20805d as located
import amplitude_local_angular_order_4f20805d as angular
import amplitude_local_meridian_basis_4f20805d as mer
import amplitude_multithickness_registered_sweeps_4f20805d as checkpoints
from amplitude_radial_profile_4f20805d import RemainingRule
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent
from q151_ritz import ORD
from free_shell_4f20805d import Field

radial,require=located.radial,located.require


class LocalCarrier(mer.LocalShell):
    def sample(self,chart,q,u,side):
        cache=getattr(self,'registered_cache',None)
        if cache is None:
            return super().sample(chart,q,u,side)
        key=(chart,side,radial.digest(q),radial.digest(u))
        if key not in cache['safe']:
            return super().sample(chart,q,u,side)
        path=cache['path']/('-'.join(map(str,key))+'.npz')
        labels=('y0','q','u','side','d','dq','dqq')
        if path.exists():
            with np.load(path,allow_pickle=False) as archive:
                b=copy(self.basis)
                b.B=[archive['B'+str(i)] for i in range(3)]
                b.H=[archive['H'+str(i)] for i in range(3)]
                b.extra=list(archive['extra'])
                view=Field()
                view.grid=SimpleNamespace(**{k:archive[k] for k in labels})
                view.basis,view.size=b,self.size
                return view
        view=super().sample(chart,q,u,side)
        data={k:getattr(view.grid,k) for k in labels}
        data.update({'B'+str(i):v for i,v in enumerate(view.basis.B)})
        data.update({'H'+str(i):v for i,v in enumerate(view.basis.H)})
        data['extra']=np.stack(view.basis.extra)
        amount=sum(np.asarray(v).nbytes for v in data.values())+65536
        if cache['bytes']+amount<cache['budget'] and shutil.disk_usage(cache['path']).free>amount+3*1024**3:
            tmp=path.with_suffix('.tmp')
            with tmp.open('wb') as stream:np.savez(stream,**data)
            tmp.replace(path)
            cache['bytes']+=path.stat().st_size
        return view

    def whitener(self,gauge=None):
        require(gauge is not None and np.array_equal(gauge,self.gauge) and
                getattr(self,'local_metric_ready',False),'Registered local source metric is missing')
        self.last_whitened_min=max(0.,1.-self.local_whitening_error)
        return self.local_whitening


def build(old,x,rule,targets):
    original=np.asarray(old._geom.data['knots'])
    indices=[int(np.argmin(abs(original-t))) for t in targets]
    edges=original[indices]
    require(len(indices)==len(set(indices)) and max(abs(edges-targets))<.005 and
            edges[0]==0 and edges[-1]>.875 and np.all(np.diff(edges)>0),'Unidentified measured shoulder spans')
    shell=mer.build(old,edges)
    shell.__class__=LocalCarrier
    shell.local_metric_ready=False
    ids=shell.parent_indices
    y=np.zeros(shell.size)
    y[ids]=x
    require(len(x)==len(ids)==old.size==1980 and shell.basis.shape[0]==11 and old.K==57 and old.M==5 and
            np.array_equal(y[ids],x) and np.count_nonzero(np.delete(y,ids))==0 and
            all(l is r for l,r in zip(old.basis.extra,shell.basis.extra,strict=True)),
            'Actual nonzero material phase coordinates were not preserved')
    diff=np.zeros(6);norm=np.ones(6)
    nfun=len(shell.local_functions)
    err=np.zeros((6,11,nfun));size=np.ones_like(err)
    def verify(basis,grid):
        independent=angular.spline_jets(grid,shell.local_functions)
        for column in range(11):
            m=(column+1)//2
            a=m*grid.u
            trig=((np.ones_like(a),np.zeros_like(a),np.zeros_like(a)) if column==0 else
                  (np.cos(a),-m*np.sin(a),-m*m*np.cos(a)) if column%2 else
                  (np.sin(a),m*np.cos(a),-m*m*np.sin(a)))
            for k,(dr,du) in enumerate(ORD):
                actual=basis.B[dr][:,column,old.K:]
                want=independent[dr]
                az=max(abs(basis.H[du][:,column]-trig[du]))
                delta=np.max(abs(actual-want),axis=0)*max(abs(basis.H[du][:,column]))+az*np.max(abs(want),axis=0)
                err[k,column]=np.maximum(err[k,column],delta)
                size[k,column]=np.maximum(size[k,column],np.max(abs(want),axis=0)*max(abs(trig[du])))
    def equal_jets(a,b):
        nonlocal diff,norm
        diff=np.maximum(diff,np.max(abs(a-b),axis=(1,2,3)))
        norm=np.maximum(norm,np.max(abs(a),axis=(1,2,3)))
    verify(shell.basis,shell.grid)
    equal_jets(old.jets(x),shell.jets(y))
    adj=0.
    rng=np.random.default_rng(201056)
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            qq=rule.axes[chart][0]
            if chart=='shoulder':
                where=np.clip(np.searchsorted(qq,edges),0,len(qq)-1)
                q=np.unique(np.r_[0.,old.grid.q[old.rings],qq[where],qq[np.maximum(0,where-1)],qq[::397]])
            else:q=qq[::19]
            u=rule.u[[0,1,13,51,116,193,254]]+.423*np.pi/256
            for start in range(0,len(q),8):
                axis=q[start:start+8]
                a=old.sample(chart,axis,u,side);b=shell.sample(chart,axis,u,side)
                equal_jets(a.jets(x),b.jets(y));verify(b.basis,b.grid)
                v=rng.normal(size=shell.size)
                applied=b.basis.apply(v);f=rng.normal(size=applied.shape)
                lhs=float(b.jet_adjoint(f)@v);rhs=float(np.vdot(f,applied))
                adj=max(adj,abs(lhs-rhs)/max(1.,abs(lhs),abs(rhs)))
    oldoff,oldrows=old.projected_equator(np.deg2rad(5.))
    off,rows=shell.projected_equator(np.deg2rad(5.))
    cs=off+rows@y
    require(max(diff/norm)<=1e-9 and np.max(err/size)<=1e-7 and adj<=1e-8 and
            max(abs(cs-oldoff-oldrows@x))<=1e-9 and max(abs(shell.gauge@y-old.gauge@x))<=1e-8,
            'Physical parent, independent new cubic six-jets, controls or adjoint changed')
    return shell,y,dict(retained_dof=old.size,new_dof=shell.size,added_cubic_dof=3*11*nfun,
        original_ring_q=old.grid.q[old.rings].tolist(),source_span_indices=indices,positive_knots=edges.tolist(),
        additional_carriers=0,sampled_transfer_by_jet=(diff/norm).tolist(),
        independent_new_column_bound_by_jet=np.max(err/size,axis=(1,2)).tolist(),sampled_adjoint_relative=adj,
        signed_x_sha256=radial.digest(x),zero_embedded_x_sha256=radial.digest(y),retained_indices_sha256=radial.digest(ids),
        material_C_S_mm=cs.tolist(),same_trial_phase_labels_and_masks=True,meridian_support_moves_the_equatorial_rings=True)


def metric(a,shell,rule,sig):
    root=a.out/'natural_prefix'
    root.mkdir(exist_ok=True)
    saved=checkpoints.take_metric(a.out,sig,shell.size)
    if saved:return saved[0]['direct'],saved[1]
    ptr=root/'cursor.json';old=None
    H=np.zeros((shell.size,shell.size))
    n=0;peak=0.;skews=0.
    if ptr.is_file():
        old=json.loads(ptr.read_bytes())
        require(old['contract']==sig and radial.sha(root/'reference_matrices'/old['slot']/'index.json')==old['index_sha256'],
                'Different registered natural prefix')
        (mat,rec)=checkpoints.take_metric(root,old['slot'],shell.size)
        H=mat['direct'];n=int(rec['blocks']);peak=rec['largest_HVP_relative'];skews=rec['skew_sum']
        require(n==old['blocks'],'Inconsistent prefix')
    total=2*sum((len(q)+7)//8 for q,w in rule.axes.values())
    require(total==654 and 0<=n<=total and len(rule.u)==256,'Expected original G3/256 source orbit')
    rest=RemainingRule(rule,n)
    zero=np.zeros(shell.size)
    z=np.sin(.63*np.arange(1,shell.size+1));z/=np.linalg.norm(z)
    for b,_,_ in radial.SplitQuadrature(shell,rest,False).blocks():
        h=cartesian_tangent(b,zero)
        direct=b.hessian_action(zero)(z)
        e=float(np.linalg.norm(h@z-direct)/max(1.,np.linalg.norm(direct)))
        require(np.isfinite(e) and e<=2e-8,'Source block disagrees with physical HVP')
        peak=max(peak,e);skews+=np.linalg.norm(h-h.T)
        H+=.5*(h+h.T);n+=1
        if n%32==0 or time.monotonic()>=a.deadline:
            slot=sig+'-'+str(n)
            partial=dict(blocks=n,largest_HVP_relative=peak,skew_sum=skews)
            checkpoints.retain_metric(root,slot,{'direct':H},partial)
            now=dict(contract=sig,slot=slot,blocks=n,index_sha256=radial.sha(root/'reference_matrices'/slot/'index.json'))
            radial.save(ptr,now)
            if old is not None and old['slot']!=slot:shutil.rmtree(root/'reference_matrices'/old['slot'])
            old=now
            if n<total and time.monotonic()>=a.deadline:raise TimeoutError('Saved source natural matrix prefix')
    require(n==total and not rest.skip and np.array_equal(H,H.T),'Incomplete natural matrix')
    skew=float(skews/np.linalg.norm(H))
    require(skew<=1e-7,'Asymmetric source natural operator')
    rec=dict(blocks=n,maximum_HVP_relative=peak,skew_upper_bound=skew,physical_matrix_sha256=radial.digest(H),
             source=rule.meta,used_as_natural_metric=True)
    checkpoints.retain_metric(a.out,sig,{'direct':H},rec)
    shutil.rmtree(root)
    return H,rec


def install_metric(shell,H,oldsolver):
    """Congruence using the true old physical gauge basis before scaling and Cholesky. No eigenvalue floor."""
    ids=shell.parent_indices;n=shell.size
    extra=np.setdiff1d(np.arange(n),ids)
    W=oldsolver.W
    T=np.zeros((n,W.shape[1]+len(extra)))
    T[ids,:W.shape[1]]=W
    T[np.ix_(extra,np.arange(W.shape[1],T.shape[1]))]=np.eye(len(extra))
    T[ids,W.shape[1]:]=-np.linalg.pinv(oldsolver.s.gauge)@shell.gauge[:,extra]
    require(T.shape==(n,n-6) and np.max(abs(shell.gauge@T))<1e-8,'Lost a free physical coordinate or rigid gauge')
    A=T.T@(H@T);A=.5*(A+A.T)
    d=np.diag(A)
    require(np.isfinite(d).all() and min(d)>0,'Unresolved natural direction')
    scales=np.sqrt(d)
    chol=cholesky(A/scales[:,None]/scales[None,:],lower=True)
    Z=solve_triangular(chol,(T/scales[None,:]).T,lower=True).T
    error=float(np.linalg.norm(Z.T@(H@Z)-np.eye(len(A)),ord=np.inf))
    gauge=float(np.max(abs(shell.gauge@Z)))
    require(np.isfinite(error) and error<1e-5 and gauge<1e-8,'Full physical natural metric remains unresolved')
    shell.local_whitening=Z;shell.local_whitening_error=error;shell.local_metric_ready=True;shell._reference=H
    return dict(gauged_dimension=T.shape[1],new_scalar_meridian_columns=len(extra)//33,
                complete_reference_gram_inf=error,whitened_gauge_maximum=gauge,physical_eigenvalues_clipped=False)
