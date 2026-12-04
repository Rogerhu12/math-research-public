"""Natural cross entries between two registered sets of physical material variations."""
import json
from pathlib import Path
import time

import numpy as np
from scipy.linalg import cho_factor, cho_solve, cholesky, solve_triangular
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_radial_finish_4f20805d as pieces
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps
import amplitude_nested_equilibria_4f20805d as nested
import fold_source_blocks_4f20805d as blocks
from koiter_block_tangent_kernel_4f20805d import local_material_tangent
from amplitude_multithickness_source_geometry_4f20805d import require


def relative(a,b):
    return float(np.linalg.norm(a-b)/max(1.,np.linalg.norm(b)))


def probes(n,nb,old_n):
    k=np.arange(n)+1.
    P=np.column_stack((np.sin(.619*k), np.cos(.713*k), np.sin(.137*k)))
    P[nb:,0]=0.
    P[:nb,1]=0.;P[old_n:,1]=0.
    P[:old_n,2]=0.
    P/=np.linalg.norm(P,axis=0)
    return P


def reference(a,shell,old_solver,rule,identity):
    old=shell.legacy; canonical=shell.canonical
    selected=shell.canonical_indices
    nb=old.basis.size; nold=old.size
    full=shell.size; r=len(selected)
    require(nb==2970 and nold==2985 and full==nold+r and rule.meta['order']==3,'Wrong shared source space')
    Ho=old._reference; Hc=canonical._reference
    bulk_error=relative(Ho[:nb,:nb],Hc[:nb,:nb])
    require(bulk_error<=2e-8,'Different source quadratic forms on the independently registered bulk')
    cols=nb+selected
    H=np.empty((full,full))
    H[:nold,:nold]=Ho
    H[:nb,nold:]=Hc[:nb,cols]
    H[nold:,:nb]=Hc[cols,:nb]
    H[nold:,nold:]=Hc[np.ix_(cols,cols)]
    coords=dict(rule=rule.meta,held_matrix=radial.digest(Ho),canonical_matrix=radial.digest(Hc),
                selected=selected.tolist(),native_extras=[radial.digest(x) for x in shell.basis.extra],
                retained_space=identity,script=radial.sha(Path(__file__)))
    contract=nested.signature(coords)
    folder=a.out/'natural_cross'/contract
    folder.mkdir(parents=True,exist_ok=True)
    pointer=folder/'cursor.json'
    P=probes(full,nb,nold)
    arrays=dict(forward=np.zeros((15,r)), reverse=np.zeros((r,15)), actions=np.zeros_like(P),
                replay=np.zeros((39,6)))
    positions=blocks.spans(rule)
    require(len(positions)==328,'Wrong G3 coverage')
    start=0;last=None
    if pointer.is_file():
        saved=json.loads(pointer.read_bytes())
        start=saved['done']
        require(0<start<=328 and saved['contract']==contract and saved['file']==f'block_{start}.npz',
                'Wrong natural cross prefix')
        last=folder/saved['file']
        require(radial.sha(last)==saved['sha256'],'Changed natural cross prefix')
        with np.load(last,allow_pickle=False) as z:
            for key,value in arrays.items():
                require(z[key].shape==value.shape and np.isfinite(z[key]).all(),'Invalid natural cross array')
                value[:]=z[key]
        shell.max_source_reconstruction=np.maximum(shell.max_source_reconstruction,arrays['replay'])
    zero=np.zeros(full)
    for i,(chart,side,sl) in enumerate(positions[start:],start+1):
        tile=pieces.ChartBlock(rule,chart,side,sl)
        (block,_,_),=radial.SplitQuadrature(shell,tile,False).blocks()
        t=local_material_tangent(block,zero)
        nr,nt=t.shape[:2]
        def material(items):
            return np.stack([v[1:].transpose(1,2,0,3).reshape(nr,nt,15) for v in items],axis=-1)
        A=material(block.basis.extra[:15]);B=material(block.basis.extra[15:])
        arrays['forward']+=A.reshape(-1,15).T@(t@B).reshape(-1,r)
        arrays['reverse']+=B.reshape(-1,r).T@(t@A).reshape(-1,15)
        action=block.hessian_action(zero)
        for j in range(P.shape[1]):
            arrays['actions'][:,j]+=action(P[:,j])
        arrays['replay'][:]=np.maximum(arrays['replay'],shell.max_source_reconstruction)
        if i%8==0 or i==len(positions) or time.monotonic()>=a.deadline:
            file=folder/f'block_{i}.npz'
            sweeps.write_npz(file,**arrays)
            radial.save(pointer,dict(contract=contract,done=i,file=file.name,sha256=radial.sha(file)))
            if last and last!=file:last.unlink(missing_ok=True)
            last=file
            if i<328 and time.monotonic()>=a.deadline:
                raise TimeoutError('Saved true natural cross through G3 block '+str(i))
    H[nb:nold,nold:]=arrays['forward']
    H[nold:,nb:nold]=arrays['reverse']
    skew=relative(arrays['forward'],arrays['reverse'].T)
    errors=[relative(H@p,g) for p,g in zip(P.T,arrays['actions'].T,strict=True)]
    require(skew<=1e-7 and max(errors)<=2e-8,'Missing or changed physical natural cross or retained action')
    H=(H+H.T)*.5
    shell._reference=H
    W=old_solver.W
    old_g=old.gauge
    require(relative(old_g,shell.gauge[:,:nold])<=1e-9,'Different retained rigid gauge')
    gscale=np.linalg.norm(old_g,axis=1)
    Y=np.linalg.lstsq(old_g/gscale[:,None],-shell.gauge[:,nold:]/gscale[:,None],rcond=None)[0]
    G=W.T@(Ho@W)
    Y-=W@cho_solve(cho_factor((G+G.T)*.5),W.T@(Ho@Y+H[:nold,nold:]))
    Z=np.vstack((Y,np.eye(r)))
    Gz=Z.T@(H@Z)
    lz=np.linalg.eigvalsh((Gz+Gz.T)*.5)
    require(np.min(lz)>0,'Natural complement is unresolved in the registered physical directions')
    U=cholesky((Gz+Gz.T)*.5,lower=False)
    Z=solve_triangular(U.T,Z.T,lower=True).T
    Wfull=np.column_stack((np.vstack((W,np.zeros((r,W.shape[1])))),Z))
    metric=Wfull.T@(H@Wfull)
    worst=float(np.linalg.norm(metric-np.eye(metric.shape[0]),ord=np.inf))
    gauge=float(np.max(abs(shell.gauge@Wfull)))
    require(Wfull.shape==(full,full-6) and worst<1e-5 and gauge<1e-8,
            'Full physical natural normalization or gauge unresolved; all directions retained')
    shell.whitening=Wfull
    shell.whitening_min=max(0.,1.-worst)
    return dict(contract=contract,old_sha256=coords['held_matrix'],canonical_sha256=coords['canonical_matrix'],
                selected_indices=selected.tolist(),missing_cross_shape=[15,r],source_blocks=328,
                resumed_from=start,components_cross_skew=skew,common_bulk_relative=bulk_error,full_HVP_relative=errors,
                matrix_sha256=radial.digest(H),lowest_unscaled_added_natural_eigenvalue=float(lz[0]),
                unmodified_old_whitener_columns=W.shape[1],full_normalization_infinity_norm=worst,full_gauge_max=gauge,
                source_reconstruction_max=float(np.max(arrays['replay'])),deformed_tangent_spectrum=False)
