"""Recoverable symmetric natural Koiter matrix on the 328 original G3 blocks."""
import json
from itertools import islice
from pathlib import Path
import shutil
import time

import numpy as np
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps
import amplitude_radial_equilibrium_4f20805d as radial
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

require=sweeps.require


def accumulate(a,bank,model,contract):
    complete=sweeps.take_metric(a.out,contract,model.size)
    if complete is not None:
        matrices,audit=complete
        return matrices['direct'],audit
    root=a.out/'natural_partial'
    root.mkdir(exist_ok=True)
    cursor=root/'cursor.json'
    previous=None
    done=0
    worst=asym_bound=wall_previous=0.
    if cursor.is_file():
        previous=json.loads(cursor.read_bytes())
        done=previous['blocks']
        identity=contract+'-'+str(done)
        index=root/'reference_matrices'/identity/'index.json'
        require(0<done<=328 and previous['contract']==contract and previous['identity']==identity and
                radial.sha(index)==previous['index_sha256'],'Different partial M7 physical matrix')
        matrices,record=sweeps.take_metric(root,identity,model.size)
        require(record['blocks']==done and record['contract']==contract,'Inconsistent source block prefix')
        H=matrices['direct']
        worst,asym_bound,wall_previous=map(record.get,('worst_HVP','asymmetry_norm_sum','wall_seconds'))
    else:
        H=np.zeros((model.size,model.size))
    start=time.monotonic()
    x=np.zeros(model.size)
    z=np.sin(.63*np.arange(1,model.size+1))
    z/=np.linalg.norm(z)
    def checkpoint(k):
        nonlocal previous
        identity=contract+'-'+str(k)
        partial=dict(contract=contract,blocks=k,worst_HVP=worst,asymmetry_norm_sum=asym_bound,
                     wall_seconds=wall_previous+time.monotonic()-start)
        sweeps.retain_metric(root,identity,{'direct':H},partial)
        index=root/'reference_matrices'/identity/'index.json'
        new=dict(contract=contract,blocks=k,identity=identity,index_sha256=radial.sha(index))
        radial.save(cursor,new)
        if previous is not None and previous['identity']!=identity:
            shutil.rmtree(root/'reference_matrices'/previous['identity'])
        previous=new
    count=done
    for count,(b,_,_) in enumerate(islice(bank.blocks(),done,None),done+1):
        h=cartesian_tangent(b,x)
        direct=b.hessian_action(x)(z)
        err=float(np.linalg.norm(h@z-direct)/max(1.,np.linalg.norm(direct)))
        require(np.isfinite(err) and err<=2e-8,'Natural M7 source block differs from independent analytic action')
        worst=max(worst,err)
        asym_sq=0.
        for i in range(0,model.size,64):
            sl=slice(i,min(i+64,model.size))
            row=h[sl]
            column=h[:,sl].T
            diff=row-column
            asym_sq+=float(np.vdot(diff,diff))
            H[sl]+=.5*(row+column)
        asym_bound+=np.sqrt(asym_sq)
        del h,row,column,diff
        if count%64==0 or time.monotonic()>=a.deadline:
            checkpoint(count)
            if count<328 and time.monotonic()>=a.deadline:
                raise TimeoutError('Saved source natural matrix after '+str(count)+' of 328 real blocks')
    require(count==328 and np.array_equal(H,H.T),'Missing original sources or nonsymmetric stored metric')
    relative=float(asym_bound/np.linalg.norm(H))
    require(relative<=1e-7,'Asymmetry bound of assembled natural source exceeds the original gate')
    audit=dict(source_blocks=count,skew_upper_bound=relative,maximum_native_HVP_relative=worst,
               wall_seconds=wall_previous+time.monotonic()-start,physical_matrix_sha256=radial.digest(H),
               used_as_metric_only=True,restored_blocks=done,symmetric_block_accumulation=True)
    sweeps.retain_metric(a.out,contract,{'direct':H},audit)
    shutil.rmtree(root)
    return H,audit
