"""Retain the original M9 shell and the 24 independently sampled physical phase corrections."""
from copy import copy

import numpy as np
from scipy.linalg import cholesky, cho_factor, cho_solve, solve_triangular

import fold_true_material_phase_directions_4f20805d as phase
from fold_source_checkpoint_4f20805d import reference_probes,max_relative

radial,require=phase.radial,phase.require
SELECT=np.array([j for j,a in enumerate(phase.DEGREES) if a%15],dtype=int)
OLD_LABELS=np.array([j for j,a in enumerate(phase.DEGREES) if not a%15],dtype=int)


class CommonMaterialShell(phase.FreeShell):
    def sample(self,chart,q,u,side):
        cache=getattr(self,"physical_sample_cache",None)
        if cache is not None and cache.model is self:
            view=cache.sample(self,chart,q,u,side)
            if view.size==self.size and len(view.basis.extra)==len(self.phase_parent.basis.extra)+len(SELECT):
                return view
            cache.failure('layout_fallbacks','common24','Unexpected retained plus material coefficient layout')
        return self.uncached_sample(chart,q,u,side)

    def uncached_sample(self,chart,q,u,side):
        base=self.phase_parent
        view=base.sample(chart,q,u,side)
        raw=phase.material_columns(base,view,chart,q,u,side)
        supplied=[]
        # The old seeds represent the eleven common labels. Establish that at
        # the original physical scale even where their small difference alone
        # cannot be made into a reproducible normalized displacement.
        errors=[]
        for j in OLD_LABELS:
            delta=raw[j]
            error=np.max(abs(delta),axis=(1,2,3))
            if np.max(error)>=1e-7:
                target=phase.single.direct_source(base,chart,q,u,side,float(phase.DEGREES[j]))
                error/=np.maximum(1.,np.max(abs(target),axis=(1,2,3)))
            errors.append(error)
        self.old_label_error_upper=np.maximum(self.old_label_error_upper,errors)
        require(np.isfinite(errors).all(), 'Nonfinite old-seed reconstruction diagnostic')
        for j in SELECT:
            supplied.append(raw[j]/self.phase_units[j])
        view.basis=copy(view.basis)
        view.basis.extra=[*view.basis.extra,*supplied]
        view.size=self.size
        return view


def full_space(old, native, oldD, oldlift, saved, result):
    n=old.size
    kept=np.r_[np.arange(n),n+SELECT]
    require(n==3720 and oldD.shape==(3720,3712) and native.size==n+35,'Different original M9 dimensions')
    units=saved['units']
    require(np.array_equal(saved['resolved'][:35],np.isin(np.arange(35),SELECT)) and
            all(result['columns'][j]['native_reference_resolved'] for j in SELECT),'Different resolved phase family')
    model=copy(native)
    model.__class__=CommonMaterialShell
    model.phase_parent=old
    model.phase_units=units.copy()
    model.old_label_error_upper=np.zeros((len(OLD_LABELS),6))
    native_scale=native.phase_units
    require(np.max(abs(native_scale[SELECT]/units[SELECT]-1))<1e-10,'Different units for resolved phase coordinates')
    model.basis=copy(native.basis)
    base=len(old.basis.extra)
    model.basis.extra=[*old.basis.extra,*[native.basis.extra[base+j]*(native_scale[j]/units[j]) for j in SELECT]]
    model.size=n+len(SELECT)
    model.s=copy(native.s)
    model.s.basis,model.s.size=model.basis,model.size+2
    model.s.xrest=np.zeros(model.s.size); model.s._last=None
    model.gauge=model.pose_rows(model.registration_weights,model.grid.yr[0])
    model.observables=phase.angular.material_rows(model)
    limit=max(np.max(abs(model.gauge[:,:n]-old.gauge)),np.max(abs(model.observables[:,:n]-old.observables)))
    require(limit<1e-9,'Retained gauge or material rows changed')
    model.gauge[:,:n]=old.gauge;model.observables[:,:n]=old.observables
    off,A=model.projected_equator(np.pi/2)
    H=np.empty((model.size,model.size))
    H[:n,:n]=old._reference
    border=saved['native_border'][np.ix_(kept,SELECT)]
    H[:n,n:]=border[:n];H[n:,:n]=border[:n].T;H[n:,n:]=(border[n:]+border[n:].T)/2
    model._reference=H
    hv=model.hessian_action(np.zeros(model.size))
    actions=reference_probes(model.size)
    err=max_relative(H@actions,np.column_stack([hv(v) for v in actions.T]))
    require(err<2e-8,'Signed full common natural metric does not reproduce its direct physical actions')
    rows=np.vstack((model.gauge,A));scale=np.linalg.norm(rows[:,:n],axis=1)
    lift0,_,rank,_=np.linalg.lstsq(rows[:,:n]/scale[:,None],-rows[:,n:]/scale[:,None],rcond=None)
    require(rank==8,'Incomplete physical gauge or harmonic control')
    G0=oldD.T@(H[:n,:n]@oldD)
    factor=cho_factor((G0+G0.T)/2)
    lift0-=oldD@cho_solve(factor,oldD.T@(H[:n,:n]@lift0+H[:n,n:]))
    raw=np.vstack((lift0,np.eye(len(SELECT))))
    # For the small residual block use the measured physical HVPs as well as
    # its equivalent old/cross matrix multiplication before whitening it.
    direct=np.column_stack([hv(v) for v in raw.T])
    gram=raw.T@direct;gram=(gram+gram.T)/2
    reference=raw.T@(H@raw);reference=(reference+reference.T)/2
    eig,V=np.linalg.eigh(gram)
    difference=float(np.linalg.norm(gram-reference,ord=2))
    require(eig[0]>0 and eig[0]>difference, 'Joint natural rank is not resolved in all 24 material directions')
    inv=solve_triangular(cholesky(gram,lower=True).T,np.eye(len(SELECT)),lower=False)
    added=raw@inv
    allowed=np.zeros((model.size,oldD.shape[1]+len(SELECT)))
    allowed[:n,:oldD.shape[1]]=oldD;allowed[:,-len(SELECT):]=added
    L=np.vstack((oldlift,np.zeros((len(SELECT),2))))
    L-=added@np.linalg.solve(added.T@(H@added),added.T@(H@L))
    diagonals=allowed.T@(H@allowed)
    whitening=float(np.linalg.norm(diagonals-np.eye(allowed.shape[1]),ord=np.inf))
    constraints=max(np.max(abs(rows@allowed)),np.max(abs(model.gauge@L)),np.max(abs(A@L-np.eye(2))))
    require(whitening<1e-5 and constraints<1e-8 and allowed.shape==(3744,3736),'Unresolved complete fixed-section coordinates')
    # Repeat the native and independent cap/polar registration checks on the
    # final production sample (both original marker hemispheres).
    actual=np.zeros((35,6))
    for chart,side,q,u,_ in phase.single.probe_sets(old):
        view=model.sample(chart,q,u,side)
        for j,a in enumerate(phase.DEGREES):
            c=np.r_[old.phase_seed(a),np.zeros(len(SELECT))]
            if a%15:
                loc=int(np.flatnonzero(SELECT==j)[0]);c[n+loc]=units[j]
            truth=phase.single.direct_source(old,chart,q,u,side,float(a))
            diff=np.max(abs(view.jets(c)-truth),axis=(1,2,3))/np.maximum(1.,np.max(abs(truth),axis=(1,2,3)))
            actual[j]=np.maximum(actual[j],diff)
    require(np.max(actual[SELECT])<1e-7,'An added independent material phase failed its true six-jet registration')
    native_old_errors=[]
    for j in OLD_LABELS:
        residual=native.basis.extra[base+j]*native.phase_units[j]
        truth=old.jets(old.phase_seed(phase.DEGREES[j]))+residual
        error=np.max(abs(residual),axis=(1,2,3))/np.maximum(1.,np.max(abs(truth),axis=(1,2,3)))
        native_old_errors.append(error.tolist())
    report=dict(natural_h_mm=old.h,retained=old.size,added_physical_labels=[phase.DEGREES[j] for j in SELECT],
        old_seed_labels=[phase.DEGREES[j] for j in OLD_LABELS],independent_true_35_reconstruction_by_jet=actual.tolist(),
        old_native_true_seed_11_reconstruction_by_jet=native_old_errors,
        all_35_pass_on_native_and_independent_samples=bool(np.max(native_old_errors)<1e-7 and np.max(actual)<1e-7),
        natural_source='Original 64-ring native reference at seed thickness',natural_HVP_relative=err,
        residual_gram_min=float(eig[0]),residual_gram_max=float(eig[-1]),joint_gram_operator_replay_difference=difference,
        complete_natural_whitening_inf=whitening,complete_constraint_error=float(constraints),
        old_source_controls_maximum=float(limit),reference_sha256=radial.digest(H),active_indices=kept.tolist()[-24:])
    return model,off,A,L,allowed,kept,report
