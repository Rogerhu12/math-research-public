"""Embed the measured 64-ring M9+24 shell in M11 and add only its native Fourier border."""
from copy import copy

import numpy as np
from scipy.linalg import cho_factor, cho_solve, cholesky, solve_triangular

import amplitude_local_angular_order_4f20805d as angular
import fold_measured_24_material_space_4f20805d as materials
from amplitude_angular_M9_reference_border_4f20805d import rectangle
from koiter_block_tangent_kernel_4f20805d import local_material_tangent
from fold_source_checkpoint_4f20805d import max_relative, reference_probes
from fold_a90_connected_pair_actual_center_4f20805d import branch, fold, physical, radial, require


def shell_at_M11(old):
    base=old.phase_parent
    require(type(old) is materials.CommonMaterialShell and base.M==9 and len(old.basis.extra)==39
            and base.size==3720 and old.size==3744 and base.basis.shape==(19,65,3),
            'Expected the complete measured M9 + 24 definition')
    higher,levels=angular.build(base,11)
    model=copy(old)
    model.phase_parent=higher
    model.physical_sample_cache=None
    model.old_label_error_upper=np.zeros_like(old.old_label_error_upper)
    model.M=11
    model.basis=copy(higher.basis)
    model.basis.extra=[*higher.basis.extra,*old.basis.extra[-24:]]
    model.size=model.basis.size+len(model.basis.extra)
    model.s=copy(higher.s)
    model.s.basis,model.s.size=model.basis,model.size+2
    model.s.xrest=np.zeros(model.s.size)
    model.s._last=model._reference=None
    kept=np.r_[higher.angular_parent_indices,np.arange(higher.size,model.size)]
    added=np.arange(19*65*3,23*65*3)
    require(model.size==4524 and len(kept)==3744 and len(added)==780 and
            np.array_equal(np.sort(np.r_[kept,added]),np.arange(model.size)) and
            all(x is y for x,y in zip(old.basis.extra,model.basis.extra,strict=True)),
            'Incomplete M11 displacement embedding')
    for angle in materials.phase.DEGREES:
        oldseed=base.phase_seed(angle)
        newseed=higher.phase_seed(angle)
        require(np.array_equal(newseed[higher.angular_parent_indices],oldseed)
                and not np.any(newseed[added]),'Changed material snapshot seed')
    model.angular_parent_indices=kept
    model.gauge=model.pose_rows(model.registration_weights,model.grid.yr[0])
    model.observables=angular.material_rows(model)
    delta=max(np.max(abs(model.gauge[:,kept]-old.gauge)),
              np.max(abs(model.observables[:,kept]-old.observables)))
    require(delta<1e-9,'Changed old physical gauge or harmonic rows')
    model.gauge[:,kept]=old.gauge
    model.observables[:,kept]=old.observables
    jets=angular.audit_new_jets(higher,9)
    require(jets['cartesian_coordinates']==780,'Wrong newly measured Fourier columns')
    return model,kept,added,dict(levels=levels,physical_new_columns=jets,retained_control_error=float(delta))


def native_border(a,identity,old,model,kept,added):
    require(old.h==model.h==.024 and old._reference.shape==(3744,3744),
            'Use the native 64-ring reference at its original wall')
    signature=branch.nested.signature(dict(run=identity,role='native_M11_plus24',h_mm=model.h,
        original=radial.digest(old._reference),keep=radial.digest(kept),add=radial.digest(added)))
    stored=branch.sweeps.take_metric(a.out,signature,model.size)
    zero=np.zeros(model.size)
    probes=reference_probes(model.size)
    action=model.hessian_action(zero)
    if stored is None:
        tensor=local_material_tangent(model,zero)
        left=rectangle(model,tensor,19)
        right=rectangle(model,tensor.swapaxes(-1,-2),19)
        del tensor
        H=np.empty((model.size,model.size))
        H[np.ix_(kept,kept)]=old._reference
        columns=.5*(left+right)
        asym=float(np.linalg.norm(left-right)/max(1.,np.linalg.norm(columns)))
        require(asym<=1e-7,'Native M11 Fourier cross-actions disagree')
        H[:,added]=columns
        H[added,:]=columns.T
        last=columns[added]
        H[np.ix_(added,added)]=.5*(last+last.T)
        del left,right,columns
        verify=max_relative(H@probes,np.column_stack([action(x) for x in probes.T]))
        require(verify<=2e-8,'Current M11 native three HVPs disagree with its restored and new blocks')
        info=dict(reference_h_mm=model.h,retained=3744,added=780,old_sha256=radial.digest(old._reference),
            new_sha256=radial.digest(H),maximum_three_action_relative=verify,relative_rectangular_skew=asym)
        branch.sweeps.retain_metric(a.out,signature,{'direct':H},info)
    else:
        H,info=stored[0]['direct'],stored[1]
        require(info['old_sha256']==radial.digest(old._reference) and info['new_sha256']==radial.digest(H)
                and max_relative(H@probes,np.column_stack([action(x) for x in probes.T]))<=2e-8,
                'Stored M11 natural border does not belong to this chart')
    require(np.array_equal(H[np.ix_(kept,kept)],old._reference) and np.array_equal(H,H.T),
            'Stored M9 natural block changed')
    model._reference=H
    return info


def build(a,identity,setup):
    old,off0,A0,L0,D0,grid,rules=setup
    model,kept,added,proof=shell_at_M11(old)
    proof['natural_reference']=native_border(a,identity,old,model,kept,added)
    off,A=model.projected_equator(np.pi/2)
    require(np.array_equal(off,off0) and np.allclose(A[:,kept],A0,rtol=0,atol=1e-12),
            'Changed source amplitude axes')
    H=model._reference
    constraints=np.vstack((model.gauge,A))
    coord=a.out/'reference_matrices'/identity/'M11_physical_coordinates.npz'
    index=coord.with_suffix('.json')
    if index.exists():
        import json
        rec=json.loads(index.read_bytes())
        require(rec['contract']==identity and rec['sha256']==radial.sha(coord)
                and rec['natural_sha256']==radial.digest(H),'Different M11 coordinates in the restored reference')
        with np.load(coord,allow_pickle=False) as z:
            D,L=z['D'],z['L']
        require(D.shape==(4524,4516) and L.shape==(4524,2)
                and not np.any(D[added,:3736]),'Changed restored M9 subspace')
    else:
        oldrows=constraints[:,kept]
        scale=np.linalg.norm(oldrows,axis=1)
        lift,_,rank,_=np.linalg.lstsq(oldrows/scale[:,None],-constraints[:,added]/scale[:,None],rcond=None)
        require(rank==8,'M9 derivatives cannot enforce all six pose and two harmonic controls')
        oldgram=D0.T@(old._reference@D0)
        oldfactor=cho_factor((oldgram+oldgram.T)/2,lower=True)
        lift-=D0@cho_solve(oldfactor,D0.T@(old._reference@lift+H[np.ix_(kept,added)]))
        del oldgram,oldfactor
        raw=np.zeros((model.size,len(added)))
        raw[kept]=lift
        raw[added]=np.eye(len(added))
        gram=raw.T@(H@raw)
        gram=.5*(gram+gram.T)
        block=solve_triangular(cholesky(gram,lower=True),raw.T,lower=True).T
        D=np.zeros((model.size,D0.shape[1]+len(added)))
        D[kept,:D0.shape[1]]=D0
        D[:,D0.shape[1]:]=block
        L=np.zeros((model.size,2));L[kept]=L0
        L-=block@np.linalg.solve(block.T@(H@block),block.T@(H@L))
        coord.parent.mkdir(parents=True,exist_ok=True)
        branch.sweeps.write_npz(coord,D=D,L=L)
        radial.save(index,dict(contract=identity,sha256=radial.sha(coord),natural_sha256=radial.digest(H)))
    err=float(np.linalg.norm(D.T@(H@D)-np.eye(D.shape[1]),ord=np.inf))
    aff=float(max(np.max(abs(constraints@D)),np.max(abs(model.gauge@L)),np.max(abs(A@L-np.eye(2)))))
    require(D.shape==(4524,4516) and err<1e-5 and aff<1e-8,'Incomplete physical M11 fixed-C/S space')
    proof.update(new_size=model.size,old_fixed_rank=D0.shape[1],new_fixed_rank=D.shape[1],
        added_rank=len(added),retained_indices_sha256=radial.digest(kept),whitening_infinity=err,
        control_and_pose_max=aff,fixed_basis_sha256=radial.digest(D),lift_sha256=radial.digest(L),
        source_geometry_grid=grid,old_35_target_scope='Same 24 resolved columns and 11 legacy labels as the source.')
    a.reference_whitening_error=err
    return (model,off,A,L,D,grid,rules),kept,added,proof
