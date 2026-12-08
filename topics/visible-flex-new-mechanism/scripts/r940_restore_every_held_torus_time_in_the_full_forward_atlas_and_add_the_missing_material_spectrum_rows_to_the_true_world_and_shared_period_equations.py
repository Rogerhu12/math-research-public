"""Recover previously omitted physical metric rows on the full held material atlas from the actual saved world frames."""
from pathlib import Path
import json
import numpy as np
from explicit_forward_torus import ForwardTorus,registered_shear,pull
from common_invariant_step import forward_forms
from intrinsic_reduced_world import tensor_deltas
from sparse_cartesian_world import SiteRows,invariant_tensor_loads
from return_jets import PeriodAreaReturn,invariants
from canonical_joint_normal import material,B,report


def preclock(F,t,z,chart):
    c=F.coefficients(t)
    if chart:
        q,J=registered_shear(z,np.broadcast_to(np.eye(2),(len(z),2,2)).copy(),c['material_shear'])
    else:
        q=z;J=np.broadcast_to(np.eye(2),(len(z),2,2)).copy()
    x,U=pull(c['chart'],q-c['shift'])
    W,Q=F.forward(t,x)
    if np.max(abs(Q[:,1:3].swapaxes(1,2)-U))>3e-9:raise ArithmeticError('actual physical forward chart mismatch')
    Y=np.zeros_like(W);Y[:,0]=W[:,0]
    Y[:,1:3]=np.linalg.solve(U,np.broadcast_to(np.eye(2),(len(z),2,2))).swapaxes(1,2)@W[:,1:3]
    return q,J,Y


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    raw=dict(np.load(p/'actual-local-cartesian-shape-direction-and-entire-spatial-comparison-target.npz'))
    cmp=np.load(p/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz')
    bank=np.load(p/'complete-sparse-cartesian-torus-stations-and-shared-positive-tensor.npz')
    saved=np.load(p/'actual-complete-local-torus-world-step-0.npz')
    checks=[np.load(p/f'actual-complete-local-torus-world-step-{i}.npz')['worst'] for i in range(5)]
    G0=ForwardTorus(p,0);ts=saved['time'];knots=bank['times'];shape=tuple(bank['shape'])
    if not np.array_equal(ts,G0.t):raise ArithmeticError('world time identity mismatch')
    z=np.vstack([bank['sites'],material((43,53),.173)])
    split=np.r_[0,len(bank['sites'])-31*37,len(bank['sites']),len(z)]
    g,ch,props=forward_forms(raw,cmp,z)
    Q=np.linalg.inv(np.linalg.cholesky(g));Qt=Q.swapaxes(1,2)
    ch=Q@ch@Qt;dp=Q@np.asarray(props)@Qt
    wk=material((67,73),0.);times=[];labels=[];cm=[];jac=[];initial=[]
    stored_mismatch=0.;min_implicit=np.inf;nm=3*np.prod(shape)
    for j,t in enumerate(ts):
        q,J,Y=preclock(G0,t,z,True)
        T=J.swapaxes(1,2)@Y[:,1:3];N=Q@T;A=N@N.swapaxes(1,2)
        ev=np.linalg.eigvalsh(A)
        if j==0 and len(z)!=len(bank['sites'])+43*53:raise ArithmeticError('missing material block')
        errors=np.max(abs(ev-1),axis=1)
        m=[float(errors[a:b].max()) for a,b in zip(split[:-1],split[1:])]
        stored_mismatch=max(stored_mismatch,float(np.max(abs(m-saved['worst'][j,:,0]))))
        if stored_mismatch>2e-7:raise ArithmeticError(('snapshot, registered sites or target differs',j,stored_mismatch))
        ids=[]
        for a,b in zip(split[:-1],split[1:]):
            for h,sign in [(0,-1),(1,1)]:
                e=sign*(ev[a:b,h]-1)
                ids.extend(a+np.argsort(-e)[:15])
        for v in checks:
            ids.extend(split[:-1]+v[j,:,1].astype(int))
        ids=np.unique(ids)
        _,_,W=preclock(G0,t,wk,False)
        op=PeriodAreaReturn(W,np.zeros_like(W),B,1.,(67,73));_,o=invariants(W,(67,73))
        E=SiteRows(wk,W,shape,op,B,1.).sum_rows(invariant_tensor_loads(o))
        ret=np.linalg.inv(E[:,nm:]);fixed=ret@E[:,:nm]
        min_implicit=min(min_implicit,float(np.linalg.svd(E[:,nm:],compute_uv=False)[-1]))
        st=SiteRows(q[ids],Y[ids],shape,op,B,1.);sigma=J[ids]@Qt[ids]
        rx,ry=sigma[:,:,0],sigma[:,:,1]
        ii=np.arange(len(ids));u=st.metric(ii,rx).toarray();v=st.metric(ii,ry).toarray()
        mix=.5*(st.metric(ii,rx+ry).toarray()-u-v)
        jac0=np.stack([u,mix,v],axis=1)
        full=np.concatenate((jac0[:,:,:nm]-jac0[:,:,nm:]@fixed,jac0[:,:,nm:]@ret),axis=2)
        times.extend([j]*len(ids));labels.extend(ids);initial.extend(A[ids]);jac.extend(full)
        if (j+1)%16==0:
            print('new actual held contact sites and their Cartesian and shared H/A metric rows',
                  j+1,len(ts),len(times),stored_mismatch,flush=True)
    np.savez_compressed(out/'extra-real-held-time-and-material-whitened-torus-metric-rows.npz',times=ts,
            knot_time=knots,sites=z,time_index=times,site_index=labels,A=initial,jacobian=jac,
            target_chart=ch,target_shared=dp,range_offsets=split)
    report(out,'all-held-material-torus-shape-and-comparison-row-identity.json',
        dict(time_count=len(ts),material_count=len(z),extra_rows=len(times),target_capsules=2,
             recovered_physical_eigenvalue_extremum_discrepancy=stored_mismatch,
             minimum_invariant_linear_return=min_implicit,original_worst=float(np.max(saved['worst'][:,:,0]))))
    print('actual full held spectrum response recovered',len(ts),len(z),len(times),stored_mismatch,min_implicit,flush=True)

if __name__=='__main__':main()
