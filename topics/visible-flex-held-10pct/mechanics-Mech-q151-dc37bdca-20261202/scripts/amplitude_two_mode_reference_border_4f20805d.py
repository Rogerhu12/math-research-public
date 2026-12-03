"""Accumulate the angular border of the natural source matrix from the signed preceding natural metric."""
import json
import shutil
import time
import numpy as np

import amplitude_source_field_bank_4f20805d as sourcebank
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps
import amplitude_radial_equilibrium_4f20805d as radial
from koiter_block_tangent_kernel_4f20805d import local_material_tangent

require=sweeps.require


from amplitude_angular_M9_reference_border_4f20805d import rectangle


def border(a,bank,big,old_H,old_axes,current_axes,sig):
    stored=sweeps.take_metric(a.out,sig,big.size)
    if stored is not None:
        return stored[0]['direct'],dict(stored[1],old_block_reused=old_axes==current_axes)
    require(old_axes==current_axes,'The retained metric and its new columns must use identical material nodes and weights')
    ids=big.angular_parent_indices
    first=2*(big.M-2)+1
    new=np.arange(first*big.basis.shape[1]*3,big.basis.size)
    require(len(ids)==len(old_H) and len(new)==4*big.basis.shape[1]*3 and np.array_equal(np.sort(np.r_[ids,new]),np.arange(big.size)),
            'Incomplete retained/new partition')
    root=a.out/'natural_border'
    root.mkdir(exist_ok=True)
    ptr=root/'cursor.json'
    shape=(big.size,len(new))
    col=np.zeros(shape)
    start=0
    worst=skew_sum=elapsed=0.
    previous=None
    probe=np.sin(.63*np.arange(1,big.size+1))
    probe/=np.linalg.norm(probe)
    znew=np.zeros(big.size)
    znew[new]=np.cos(.41*np.arange(1,len(new)+1))
    znew/=np.linalg.norm(znew)
    total=np.zeros_like(probe)
    if ptr.is_file():
        previous=json.loads(ptr.read_bytes())
        f=root/previous['file']
        start=previous['blocks']
        require(previous['contract']==sig and 0<start<=328 and f.name==f'border_{start}.npz' and
                radial.sha(f)==previous['sha256'],'Different partial angular natural border')
        with np.load(f,allow_pickle=False) as z:
            saved_cols=z['cols']
            saved_total=z['total']
            require(saved_cols.shape==shape and saved_total.shape==total.shape and
                    np.isfinite(saved_cols).all() and np.isfinite(saved_total).all(),'Invalid partial natural border')
            col[:]=saved_cols
            total[:]=saved_total
            del saved_cols,saved_total
        worst,skew_sum,elapsed=(previous[k] for k in ('worst_HVP','skew_sum','wall_seconds'))
    t0=time.monotonic()
    reader=radial.SplitQuadrature(big,sourcebank.RemainingRule(bank.rule,start),False) if start else bank
    zero=np.zeros(big.size)
    k=start
    if start<328:
        for k,(b,_,_) in enumerate(reader.blocks(),start+1):
            t=local_material_tangent(b,zero)
            left=rectangle(b,t,first)
            right=rectangle(b,t.swapaxes(-1,-2),first)
            action=b.hessian_action(zero)
            v=action(probe)
            w=action(znew)
            e1=np.linalg.norm(left@znew[new]-w)/max(1.,np.linalg.norm(w))
            e2=np.linalg.norm(right.T@probe-v[new])/max(1.,np.linalg.norm(v[new]))
            require(max(e1,e2)<=2e-8,'Rectangular analytic natural tangent failed the independent physical HVP')
            worst=max(worst,float(e1),float(e2))
            skew_sum+=float(np.linalg.norm(left-right))
            total+=v
            col+=.5*(left+right)
            del left,right,t,action
            if k%48==0 or k==328 or time.monotonic()>=a.deadline:
                f=root/f'border_{k}.npz'
                sweeps.write_npz(f,cols=col,total=total)
                info=dict(contract=sig,blocks=k,file=f.name,sha256=radial.sha(f),worst_HVP=worst,
                          skew_sum=skew_sum,wall_seconds=elapsed+time.monotonic()-t0)
                radial.save(ptr,info)
                if previous and previous['file']!=f.name:
                    (root/previous['file']).unlink(missing_ok=True)
                previous=info
                if k<328 and time.monotonic()>=a.deadline:
                    raise TimeoutError('Saved actual angular natural border at block '+str(k))
    require(k==328,'Incomplete angular border')
    H=np.empty((big.size,big.size))
    H[np.ix_(ids,ids)]=old_H
    H[:,new]=col
    H[new,:]=col.T
    # Both column directions were independently assembled; symmetrize their last-bit residue.
    nn=col[new,:]
    H[np.ix_(new,new)]=.5*(nn+nn.T)
    err=float(np.linalg.norm(H@probe-total)/max(1.,np.linalg.norm(total)))
    skew=skew_sum/max(1.,np.linalg.norm(H))
    require(err<=2e-8 and skew<=1e-7 and np.array_equal(H,H.T),'Assembled angular metric fails complete HVP or symmetry')
    audit=dict(source_blocks=328,old_block_reused=True,old_dimension=len(ids),added_columns=len(new),
         retained_matrix_sha256=radial.digest(old_H),border_skew_norm_over_full_matrix_norm=skew,maximum_native_HVP_relative=max(err,worst),
         complete_HVP_relative=err,wall_seconds=elapsed+time.monotonic()-t0,physical_matrix_sha256=radial.digest(H),
         used_as_metric_only=True,restored_blocks=start)
    sweeps.retain_metric(a.out,sig,{'direct':H},audit)
    shutil.rmtree(root)
    return H,audit
