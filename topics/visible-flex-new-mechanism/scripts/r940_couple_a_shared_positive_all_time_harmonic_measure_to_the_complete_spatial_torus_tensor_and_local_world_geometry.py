"""Couple the whole positive registered harmonic measure to the same local Cartesian physical directions as both metric and tube inequalities."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import csr_matrix,hstack,vstack
from local_world_exchange import main


def full_time_density(path,knots,nw,ng):
    dat=np.load(path/'full-temporal-positive-physical-area-measure-and-its-compact-torus-shape-responses.npz')
    if not np.array_equal(knots,dat['knots']):raise ArithmeticError('world time grids differ')
    n=len(knots);k=dat['k'];w=dat['w'];err=dat['residual'];sel=dat['selected'];source=dat['derivative']
    done=dat['computed'];left=dat['knots_index'];bary=dat['knots_weights']
    norm=float(np.max(abs(err)))
    if abs(sum(w)-1)>1e-10 or np.min(w)<0:raise ArithmeticError('shared comparison requires a positive probability measure')
    if source.shape[2]!=nw-3:raise ValueError('incompatible local Cartesian coefficient grid')
    blocks=[];bound=[];nphysical=n*nw
    for j in range(len(k)):
        ids=np.flatnonzero(sel[:,j]);req=np.flatnonzero(sel[:,j]|(w>0))
        if np.any(~done[req,j]):raise ArithmeticError('a required physical time or positive mixture atom is absent')
        D=np.zeros((len(w),nphysical),complex)
        for i in req:
            pos=int(left[i])*nw
            for block in range(2):
                off=pos+block*nw
                D[i,off:off+nw-3]+=bary[i,block]*source[i,j]
        dc=w@D
        for d in (np.ones(len(ids),complex),-np.ones(len(ids),complex),1j*np.ones(len(ids)),
                  -1j*np.ones(len(ids)),err[ids,j]/np.maximum(abs(err[ids,j]),1e-25)):
            rate=(np.conj(d[:,None])*(D[ids]-dc)).real/norm
            # Simultaneous true changes must at least maintain these physical
            # branches. A predicted reduction in the complete tensor gate
            # also requires a small reduction of the near-active harmonic branches.
            eps_column=-.01*np.ones((len(ids),1))
            rows=hstack([csr_matrix(rate),csr_matrix((len(ids),ng-nphysical-1)),eps_column],format='csr')
            blocks.append(rows);bound.extend(1.-(np.conj(d)*err[ids,j]).real/norm+2e-10)
    ans=vstack(blocks,format='csr')
    print('one common positive measured physical harmonic center in the full registered tensor cones',
          norm,ans.shape,ans.nnz,flush=True)
    return ans,np.asarray(bound)


def run():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    field=np.load(p/'actual-local-cartesian-shape-direction-and-entire-spatial-comparison-target.npz')
    audit=json.loads((p/'complete-sparse-local-torus-linear-exchange-with-shared-physical-diameter-and-target.json').read_text())
    tt=field['times'];xyz=field['xyz'].transpose(0,3,1,2).reshape(len(tt),-1)
    c=np.c_[xyz,field['return_derivative']];dc=field['target_increment'];d=audit['history'][audit['retained']]['delta']
    x=np.r_[c.ravel(),dc.T.ravel(),field['endpoint_translation_increment'],field['relative_cap'],d]
    M,b=full_time_density(p,tt,c.shape[1],len(x))
    excess=float(np.max(M@x-b))
    summary=dict(earlier_retained_metric_rate=d,maximum_new_harmonic_row_excess=excess,
                 violating_new_rows=int(np.sum(M@x>b+2e-8)))
    print('old local shape direction independently tested on all-time positive density rows',summary,flush=True)
    (out/'earlier-physical-direction-on-the-new-all-time-density-loads.json').write_text(json.dumps(summary))
    if excess<=2e-8:
        print('earlier direction meets the new measured linear rows; use its existing nonlinear trial',flush=True)
        return
    main(full_time_density,warm=(c,dc,d))


if __name__=='__main__':run()
