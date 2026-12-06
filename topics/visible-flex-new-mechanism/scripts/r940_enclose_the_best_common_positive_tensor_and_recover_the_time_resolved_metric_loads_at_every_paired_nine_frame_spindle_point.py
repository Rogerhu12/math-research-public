"""Bound the best positive definite common tensor at every retained nine-time material point."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy import sparse
import clarabel


def cone(m):
    return np.array([.5*(m[0,0]+m[1,1]),.5*(m[0,0]-m[1,1]),m[0,1]])


def sym(v):
    return np.array([[v[0]+v[1],v[2]],[v[2],v[0]-v[1]]])


def positive(m):
    s,v=np.linalg.eigh((m+m.T)/2);return (v*np.maximum(s,0))@v.T


def center(original):
    # Normalize by the true initial Gram solely for numerical conditioning.
    L=np.linalg.cholesky(original[0]);li=np.linalg.inv(L)
    a=li@original@li.T
    c=np.array([cone(m) for m in a]);n=len(c)
    A=np.zeros((n,2,3,4));b=np.zeros((n,2,3))
    A[:,0,:,:3]=-np.eye(3);b[:,0]=-c
    A[:,1,:,:3]=np.eye(3);A[:,1,:,3]=-c
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=80
    settings.tol_feas=2.e-10;settings.tol_gap_abs=2.e-10;settings.tol_gap_rel=2.e-10
    sol=clarabel.DefaultSolver(sparse.csc_matrix((4,4)),np.array([0.,0.,0.,1.]),sparse.csc_matrix(A.reshape(-1,4)),b.ravel(),
        [clarabel.SecondOrderConeT(3) for _ in range(2*n)],settings).solve()
    raw=np.asarray(sol.x);Y=sym(raw[:3]);rawdual=np.asarray(sol.z).reshape(n,2,3)
    if not np.isfinite(raw).all() or not np.isfinite(rawdual).all():raise ArithmeticError('Invalid numerical tensor-center candidate')
    # The following primal and dual repairs work for any finite candidate, independently of solver status.
    mu=max(0.,-np.linalg.eigvalsh(Y-a).min())+4.e-13;Y+=mu*np.eye(2)
    inv=np.linalg.inv(np.linalg.cholesky(a));t=np.linalg.eigvalsh(inv@Y@inv.transpose(0,2,1)).max()+4.e-13
    p,q=[np.array([positive(.5*sym(v[j])) for v in rawdual]) for j in (0,1)]
    residual=(p-q).sum(axis=0);shift=np.linalg.norm(residual)+4.e-13
    p[0]+=shift*np.eye(2);q[0]+=residual+shift*np.eye(2)
    denom=(q*a).sum();numer=(p*a).sum()
    if denom<=0:raise ArithmeticError('Zero positive normalization')
    l=numer/denom;cot=li.T@(p-l*q)@li/denom
    g=L@(((1+t)/(2*t))*Y)@L.T
    # dt/dI_j for an exact saddle point, a measured stress for these repaired finite arrays.
    score=(p+q)*a
    if l>t+2.e-7:raise ArithmeticError(('Primal and dual disagree',l,t))
    return g,(l-1)/(l+1),(t-1)/(t+1),cot,score.sum(axis=(1,2)),str(sol.status)


def read(path):
    with np.load(path) as d:return d['G'].copy(),d['x'].copy(),d['u'].copy()


def table(src,i):
    def file(j):
        if j==0:return f'accepted-joint-reference-{i+2}.npz'
        if j==3:return f'actual-forty-source-middle-material-layout-{i}.npz'
        if j in (7,8):return f'accepted-true-positive-time-world-{j}-{i}.npz'
        return f'paired-nine-time-world-{j}-{i}.npz'
    mats=[];X=None
    for j in range(9):
        g,x,u=read(src/file(j))
        if X is None:X,U=x,u
        elif not np.array_equal(x,X) or not np.array_equal(u,U):raise ArithmeticError('Different material sample points')
        mats.append(g)
    return X,U,np.stack(mats,axis=1)


def pairs(g):
    out=[]
    for i in range(9):
        for j in range(i+1,9):
            l=np.linalg.inv(np.linalg.cholesky(g[:,i]));ev=np.linalg.eigvalsh(l@g[:,j]@l.transpose(0,2,1))
            t=np.maximum(ev[:,1],1/ev[:,0]);v=(t-1)/(t+1)
            out.append((float(v.max()),i,j,int(np.argmax(v))))
    return sorted(out,reverse=True)


def main(cfg,src,out):
    clock=time.perf_counter();summary=[]
    for k in (0,1):
        x,u,g=table(src,k);results=[center(m) for m in g]
        H,lo,hi,cot,score,state=map(np.asarray,zip(*results,strict=True))
        i=int(np.argmax(lo));P=pairs(g)
        np.savez_compressed(out/f'nine-time-positive-common-tensor-primal-dual-{k}.npz',x=x,u=u,all_material_tensors=g,
            feasible_center=H,lower_epsilon=lo,upper_epsilon=hi,moving_time_stress=cot,dual_strength=score,status=state)
        L=np.linalg.inv(np.linalg.cholesky(g[:,0]));vals=np.linalg.eigvalsh(L[:,None]@g@L.transpose(0,2,1)[:,None]);by=np.max(abs(vals-1),axis=(0,2))
        ids=np.argsort(lo)[::-1];top=[]
        for h in ids:
            if any(np.hypot(x[h]-r['x'],np.sin((u[h]-r['u'])/2)/np.pi)<.032 for r in top):continue
            which=np.argsort(score[h])[::-1][:4]
            top.append(dict(id=int(h),x=float(x[h]),u=float(u[h]),lower=float(lo[h]),upper=float(hi[h]),
                  controlling_anchors=which.tolist(),weights=score[h,which].tolist()))
            if len(top)==9:break
        q=dict(layout=k,points=len(x),best_common_metric_lower=float(lo[i]),best_common_metric_upper=float(hi.max()),
            maximum_primal_dual_gap=float(np.max(hi-lo)),raw_status=dict(zip(*[d.tolist() for d in np.unique(state,return_counts=True)],strict=True)),
            ordered_pairs=P[:8],fixed_initial_metric_by_time=by.tolist(),active_locations=top)
        summary.append(q);print('REGISTERED_NINE_TIME_COMMON_TENSOR_CENTERS',json.dumps(q,allow_nan=False),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(layouts=summary,seconds=time.perf_counter()-clock),allow_nan=False))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
