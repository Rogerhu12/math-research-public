"""Apply the accepted full return-and-cap coefficients to the new low-frequency waist.

Use the true six-jet of the selected negative-curvature band. A local
coefficient continuation is centered so the retained solution is stationary
when the boundary perturbation vanishes, even if its true residual is nonzero.
"""
from pathlib import Path
import sys,json
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import spsolve
import full,dual,curved

def load_weighted_rim(index,phase):
    target=np.load('selected-root-control.npz');original=np.load(f'retained/d180-phase{index}-negative-belt.npz')
    def move(z):
        J=z['jets'][-1];n=len(J)
        if n%1024:raise ValueError(('full angular transfer',n))
        return curved.shift(J,.32*phase/.95)[::n//1024]
    a=move(target);b=move(original);D=a-b
    # X,v,s,vv,vs,ss in each independently evaluated data set.
    return np.stack(((D[:,0],D[:,2],D[:,5]),
                     (D[:,1],D[:,4],dual.ds(D[:,4],1)),
                     (D[:,3],dual.ds(D[:,3],1),dual.ds(D[:,3],2)))),np.max(np.linalg.norm(D,axis=2),axis=0)
def held(models,C,path=None):
    records=[m.view(C) for m in models]
    ans=dict(gram=max(v['gram'] for v in records),peak=max(v['peak'] for v in records),
       support=min(v['support_min'] for v in records),min_area=min(v['min_area'] for v in records),per_part={})
    for i in range(4):
        rows=[r['per_part'][str(i)] for r in records if str(i) in r['per_part']]
        ans['per_part'][str(i)]={k:(min(x[k] for x in rows) if k=='support' else max(x[k] for x in rows)) for k in ('gram','peak','support')}
    if path:
        data=[m.geometry(C) for m in models]
        np.savez_compressed(path,coeff=C,six=np.concatenate([v[0] for v in data]),N=np.concatenate([v[1] for v in data]),
            gram_error=np.concatenate([v[3] for v in data]),principal=np.concatenate([v[4] for v in data]))
    return ans
def main(idx,t):
    data=np.load('accepted/accepted-actual-full-return-and-cap.npz');raw,mask=full.dataset();C0=data['coeff']
    ids=np.flatnonzero(mask)
    m=full.Complete(raw,ids,data['centers'],data['scales'])
    parts=[(ix,full.Complete(raw,ix,data['centers'],data['scales'])) for ix in np.array_split(np.arange(len(mask)),8)]
    models=[p[1] for p in parts]
    D,edge=load_weighted_rim(idx,t);delta=dual.full_correction(raw,D)
    z=m.geometry(C0);M,res=m.linear(z);M=M.tocsr()
    _,_,_,P,Q,R=m.ops;regularizer=1.e-4*(P.T@P+2*Q.T@Q+R.T@R)+1.e-6*sp.eye(P.shape[1])
    Dpen=sp.block_diag([regularizer]*3,format='csr');A=(M.T@M+Dpen).tocsc()
    trial=dual.response(m,z,delta[ids]);dc=-spsolve(A,M.T@trial).reshape(3,-1).T
    base=held(models,C0);force0=M.T@res
    m.base+=delta[ids]
    for ix,p in parts:p.base+=delta[ix]
    path=Path('out');path.mkdir(exist_ok=True);rows=[]
    for a in (0.,.25,.5,1.,1.5):
        cc=C0+a*dc;r=held(models,cc)
        rows.append(dict(scale=a,work=m.view(cc),held=r))
    c=C0+dc;continuation=[]
    for it in range(3):
        z=m.geometry(c);J,r=m.linear(z);grad=J.T@r-force0+Dpen@(c-C0).T.ravel()
        depart=np.linalg.norm(grad)
        step=-spsolve((J.T@J+Dpen).tocsc(),grad).reshape(3,-1).T
        before=held(models,c);record=dict(step=it,stationarity=float(depart),before=before,accepted=False)
        for a in (1.,.5,.25,.125,.0625):
            l=c+a*step;X,v=m.linear(m.geometry(l));new=X.T@v-force0+Dpen@(l-C0).T.ravel()
            if np.linalg.norm(new)>=depart:continue
            check=held(models,l)
            if check['gram']>before['gram']+2.e-5 or check['peak']>before['peak']+.0005:continue
            c=l;record.update(accepted=True,scale=a,stationarity_after=float(np.linalg.norm(new)),after=check)
            break
        continuation.append(record)
        if not record['accepted']:break
    final=held(models,c,path/'accepted-new-waist-complete-cap-and-return.npz')
    np.savez_compressed(path/'physical-response-coefficients.npz',initial=C0,linear=dc,accepted=c,hard_delta=D,centers=data['centers'],scales=data['scales'])
    summary=dict(phase=t,retained=base,hard_six_change=edge.tolist(),uncompensated=rows[0]['held'],
       scales=rows,centered_continuation=continuation,final=final)
    (path/'summary.json').write_text(json.dumps(summary,indent=2))
    print('ACTUAL_ROOT_WAIST_COMPLETE_CAP',json.dumps(summary),flush=True)
if __name__=='__main__':main(int(sys.argv[1]),float(sys.argv[2]))
