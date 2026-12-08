"""Couple the whole positive registered harmonic measure to the same local Cartesian physical directions as both metric and tube inequalities."""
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


if __name__=='__main__':main(full_time_density)
