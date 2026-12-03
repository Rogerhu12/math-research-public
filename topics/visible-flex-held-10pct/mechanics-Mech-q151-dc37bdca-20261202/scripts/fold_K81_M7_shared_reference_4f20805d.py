"""Extend an actual shared K65/M7 natural metric at the registered angle's reference thickness."""
import json
import os
from pathlib import Path
import numpy as np

import amplitude_local_angular_order_4f20805d as angular
import amplitude_multithickness_registered_sweeps_4f20805d as archive
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_radial_equilibrium_4f20805d as radial
import fold_original48_native_M7_components_4f20805d as common
import fold_source_checkpoint_4f20805d as cp
import fold_wall_K81_native_reference_border_4f20805d as radial_border
from fold_source_center_4f20805d import require


def reference(a,base,high,p,tmp):
    require('existing_components' in p,'This K81 angular run requires the returned common physical components')
    low5=nested.nested_shell(base,65)
    low5._geom=high._geom
    low,_=angular.build(low5,7)
    ids=cp.indices_for_parent(high,65)
    extras=zip(low.basis.extra,high.basis.extra,strict=True)
    require(low.size==2940 and high.size==3660 and len(ids)==low.size and low.h==high.h and
        all(u is v for u,v in extras) and all(np.array_equal(u,v[:,:,:65]) for u,v in zip(low.basis.B,high.basis.B,strict=True)) and
        all(np.array_equal(u,v) for u,v in zip(low.basis.H,high.basis.H,strict=True)) and
        np.allclose(high.gauge[:,ids],low.gauge,rtol=2e-12,atol=2e-13) and
        np.allclose(high.observables[:,ids],low.observables,rtol=2e-12,atol=2e-13),
        'K65/M7 coefficients do not represent the same fields and controls inside K81/M7')
    lowH,old=common.common_components(a,low,p,tmp)
    require(old['reused_rows']==old['done']==len(low.grid.q),
            'The actual K65/M7 membrane and bending forms must be reused from the signed producer')
    metadir=a.out/'reference_matrices'
    state=json.loads((metadir/old['state']/'index.json').read_bytes())
    raw=cp.grid_identity(high)
    same_raw=state['audit']['raw_native_grid']==raw
    tag=nested.signature(dict(source=radial.sha(Path(__file__)),parent_components=p['existing_components'],
        seed_h_mm=high.h,parent_matrix=radial.digest(lowH),retained=radial.digest(ids),native_grid=raw))
    new=np.setdiff1d(np.arange(high.size),ids)
    require(len(new)==720,'Expected 16 new meridian degrees for every angular and Cartesian coordinate')
    materials=archive.take_metric(a.out,tag,high.size)
    if materials is None:
        if not same_raw:
            # Never splice matrices assembled at unequal material coordinates.
            H=high.reference_stiffness()
            first=0
        else:
            folder=metadir/(tag+'-radial-coupling')
            folder.mkdir(parents=True,exist_ok=True)
            cursor=folder/'cursor.json'
            first=0
            prev=None
            B=np.zeros((high.size,len(new)))
            if cursor.exists():
                d=json.loads(cursor.read_bytes())
                first=d['done'];prev=folder/d['member']
                require(d['contract']==tag and radial.sha(prev)==d['sha256'] and
                    0<=first<=len(high.grid.q) and first%2==0,'Different K81/M7 radial-coupling prefix')
                with np.load(prev,allow_pickle=False) as z:B=z['columns']
                require(B.shape==(high.size,len(new)) and np.isfinite(B).all(),'Invalid saved coupling columns')
            def checkpoint(done,values):
                nonlocal prev
                dest=folder/f'{done}.npz'
                if prev==dest:return
                archive.write_npz(dest,columns=values)
                tmp_ptr=cursor.with_suffix('.tmp')
                tmp_ptr.write_text(json.dumps(dict(contract=tag,done=done,member=dest.name,sha256=radial.sha(dest)))+'\n')
                os.replace(tmp_ptr,cursor)
                if prev is not None:prev.unlink()
                prev=dest
            radial_border.accumulate(a.deadline,high,first,new,B,checkpoint)
            H=np.empty((high.size,high.size))
            H[np.ix_(ids,ids)]=lowH
            H[:,new]=B
            H[np.ix_(new,ids)]=B[ids].T
            H[np.ix_(new,new)]=(B[new]+B[new].T)/2
        audit=dict(shared_components=old,shared_material_axes_exact=same_raw,retained_dimension=len(ids),
            added_dimension=len(new),coupling_resume_row=first,native_rows=len(high.grid.q),
            native_metric_reference_h_mm=high.h,retained_block_reused=same_raw)
        archive.retain_metric(a.out,tag,{'direct':H},audit)
    else:
        H,audit=materials[0]['direct'],materials[1]
    probes=cp.reference_probes(high.size)
    physical=high.hessian_action(np.zeros(high.size))
    err=cp.max_relative(H@probes,np.column_stack([physical(v) for v in probes.T]))
    require(np.isfinite(H).all() and np.array_equal(H,H.T) and err<=1e-8 and
        (not same_raw or np.array_equal(H[np.ix_(ids,ids)],lowH)),'K81/M7 reference does not reproduce natural Hessian actions')
    return H,dict(audit,native_reference_action_relative=err,identity=tag,matrix_sha256=radial.digest(H))
