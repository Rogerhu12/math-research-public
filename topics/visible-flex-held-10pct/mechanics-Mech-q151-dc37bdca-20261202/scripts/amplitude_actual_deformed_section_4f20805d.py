"""Complete source tangents at already signed shell fields; no new equilibrium or natural-H assembly."""
import json
import os
import tempfile
from pathlib import Path
import time
import numpy as np
from scipy.linalg import eigh, solve

import amplitude_radial_equilibrium_4f20805d as radial
from fold_source_blocks_4f20805d import tiles, save_block_manifest
from fold_source_checkpoint_4f20805d import atomic_json
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

GATE=radial.GATE
SIGN_GATE=1e-7


def require(ok,message):
    if not ok:
        raise ValueError(message)


def saved_probes(folder,identity,model,D,J,x):
    """Keep physical probes across BLAS choices; the H accumulator never depends on a new D hash."""
    folder.mkdir(parents=True,exist_ok=True)
    data=folder/'physical_probes.npz'
    receipt=folder/'physical_probes.json'
    if receipt.is_file():
        meta=json.loads(receipt.read_bytes())
        require(meta['identity']==identity and radial.sha(data)==meta['npz_sha256'],'Different signed physical probes')
        with np.load(data,allow_pickle=False) as z:
            probes=z['probes'].copy()
            gauge=z['gauge']
            harmonic=z['harmonic']
            require(str(z['x_sha256'])==radial.digest(x) and probes.shape==(model.size,2) and
                    np.isfinite(probes).all(),'Probe field or dimension differs')
            require(np.allclose(gauge,model.gauge,atol=2e-13,rtol=2e-12) and
                    np.allclose(harmonic,J,atol=2e-13,rtol=2e-12),'Material/body controls changed')
    else:
        v=np.arange(1,D.shape[1]+1)
        Z=np.column_stack((np.sin(.713*v),np.cos(.439*v)))
        Z/=np.linalg.norm(Z,axis=0)
        probes=D@Z
        probes/=np.sqrt(np.sum(probes*(model._reference@probes),axis=0))
        np.savez_compressed(data,probes=probes,gauge=model.gauge,harmonic=J,x_sha256=radial.digest(x))
        atomic_json(receipt,dict(identity=identity,npz_sha256=radial.sha(data),
                                physical_sha256=radial.digest(probes)))
    require(np.max(abs(model.gauge@probes))<1e-8 and
            np.max(abs(J@probes))<1e-8,'Probe left the exact fixed-control section')
    require(np.max(abs(np.sum(probes*(model._reference@probes),axis=0)-1))<2e-8,
            'Restored physical probe natural norm changed')
    return probes


def complete_assembly(q,x,probes,D,guard):
    n=len(x)
    acc=dict(H=np.zeros((n,n)),force=np.zeros(n),totals=np.array([0.,0.,np.inf,0.]),
             strain=np.zeros(3),probe_fd=np.zeros((n,2)))
    def update(saved,s,j0,sign,index):
        y=s.jets(x)
        full,g=s.energy_gradient(x)
        _,jac,e,k=s.forms_at(y)
        em=s.s.invariant(e,s.Cm)[0].sum()
        eb=s.s.invariant(k,s.Cb)[0].sum()
        require(abs(float(em+eb-full))<=1e-9*max(1.,abs(float(full))),'Energy split changed')
        saved['totals'][0]+=em
        saved['totals'][1]+=eb
        saved['force']+=g
        saved['totals'][2]=min(saved['totals'][2],float(np.min(jac/j0)))
        for j,v in enumerate((e,e-sign*s.h*k/2,e+sign*s.h*k/2)):
            a,b,c=v
            mean=.5*(s.s.ai[0]*a+2*s.s.ai[1]*b+s.s.ai[2]*c)
            radius=np.sqrt(np.maximum(0.,mean**2-s.s.detai*(a*c-b*b)))
            saved['strain'][j]=max(saved['strain'][j],float(np.max(abs(mean)+radius)))
        h=cartesian_tangent(s,x)
        vector=probes[:,index%2]
        direct=s.hessian_action(x)(vector)
        error=float(np.linalg.norm(h@vector-direct)/max(np.linalg.norm(direct),np.finfo(float).tiny))
        require(np.isfinite(error) and error<=2e-8,'Full local Hessian differs from analytic HVP')
        saved['totals'][3]=max(saved['totals'][3],error)
        saved['H']+=h
        for j,vector in enumerate(probes.T):
            step=1e-4
            saved['probe_fd'][:,j]+=(s.energy_gradient(x+step*vector)[1]-
                                    s.energy_gradient(x-step*vector)[1])/(2*step)
    data,count=tiles(q,'full_section',x,(probes,),acc,guard,update)
    raw=data['H']
    scale=max(1.,float(np.linalg.norm(raw)))
    skew=float(np.linalg.norm(raw-raw.T)/scale)
    H=(raw+raw.T)/2
    physical_fd=np.linalg.norm(H@probes-data['probe_fd'],axis=0)/np.maximum(np.linalg.norm(H@probes,axis=0),1.)
    action=D.T@(H@probes)
    fd=np.linalg.norm(action-D.T@data['probe_fd'],axis=0)/np.maximum(np.linalg.norm(action,axis=0),1.)
    require(skew<=1e-7 and np.max(fd)<=2e-5 and np.isfinite(H).all() and
            data['totals'][2]>0,'Complete physical Hessian validation failed')
    return H,data['force'],dict(source_blocks=count,membrane_J=float(data['totals'][0]/1000),
        bending_J=float(data['totals'][1]/1000),total_J=float(sum(data['totals'][:2])/1000),
        min_area_ratio=float(data['totals'][2]),local_HVP_relative_max=float(data['totals'][3]),
        skew_relative=skew,physical_centered_gradient_relative=physical_fd.tolist(),
        original_projected_centered_gradient_relative=fd.tolist(),
        quadrature_mid_abs=float(data['strain'][0]),quadrature_exterior_abs=float(data['strain'][1]),
        quadrature_interior_abs=float(data['strain'][2]),symmetric_H_sha256=radial.digest(H),
        full_gradient_sha256=radial.digest(data['force']))


def atomic_npz(path,**arrays):
    """Write the array first and publish its signed JSON pointer only after rename."""
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,suffix='.npz',delete=False) as stream:
        temporary=Path(stream.name)
        try:
            np.savez_compressed(stream,**arrays)
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise
    try:
        os.replace(temporary,path)
    finally:
        temporary.unlink(missing_ok=True)


def physical_coefficients(model,D,R,v):
    """Recover an already saved physical vector in a fresh equivalent natural basis."""
    coeff=solve(R,D.T@(model._reference@v),assume_a='pos',check_finite=True)
    err=float(np.linalg.norm(D@coeff-v))
    require(err<=1e-9*max(1.,float(np.linalg.norm(v))),'Saved physical vector left this section')
    return coeff,err


def spectrum_once(folder,identity,model,solver,x,D,R,H,control,case,audit):
    """Persist completed all-mode diagonalization before any optional weak-mode integrations."""
    file=folder/'complete_spectrum.npz'
    meta=folder/'complete_spectrum.json'
    binding=dict(identity=identity,x_sha256=radial.digest(x),
        H_sha256=audit['symmetric_H_sha256'],H0_sha256=radial.digest(model._reference),
        case=case,dimension=D.shape[1])
    if meta.is_file():
        receipt=json.loads(meta.read_bytes())
        require(receipt['binding']==binding and radial.sha(file)==receipt['npz_sha256'],
                'Completed spectrum belongs to another physical operator')
        with np.load(file,allow_pickle=False) as z:
            lam=z['eigenvalues'].copy()
            physical=z['lowest_physical_dx'].copy()
            lift=z['canonical_lift'].copy()
            relaxed=z['relaxed_physical_lift'].copy()
            require(np.allclose(z['gauge'],model.gauge,atol=2e-13,rtol=2e-12) and
                    np.allclose(z['control'],control,atol=2e-13,rtol=2e-12),
                    'Completed spectrum has different physical controls')
        require(lam.shape==(D.shape[1],) and np.all(np.diff(lam)>=0) and np.isfinite(lam).all()
                and physical.shape==(model.size,),'Malformed completed spectrum')
        reused=True
    else:
        A=D.T@H@D
        A=(A+A.T)/2
        lam,V=eigh(A,R,check_finite=True)
        physical=D@V[:,0]
        lift=np.empty((model.size,0))
        relaxed=np.empty((model.size,0))
        if case=='zero90':
            _,_,_,_,_,lift,_,_=solver.control(0.,True)
            safe=float(np.min(abs(lam)))>max(SIGN_GATE,np.finfo(float).eps*len(lam)*float(np.max(abs(lam))))
            if safe:
                coupling=D.T@(H@lift)
                # Full generalized eigensystem: inverse(A)=V diag(1/lambda) V^T.
                relaxed=lift-D@(V@((V.T@coupling)/lam[:,None]))
        atomic_npz(file,eigenvalues=lam,lowest_physical_dx=physical,canonical_lift=lift,
                   relaxed_physical_lift=relaxed,gauge=model.gauge,control=control)
        receipt=dict(binding=binding,npz_sha256=radial.sha(file),all_modes=True,
            eigenvalues_sha256=radial.digest(lam),physical_mode_sha256=radial.digest(physical),
            saved_before_optional_mode_test=True)
        atomic_json(meta,receipt)
        del A,V
        reused=False
    require(np.max(abs(model.gauge@physical))<1e-8 and np.max(abs(control@physical))<1e-8,
            'Completed lowest physical vector violates the exact section')
    return lam,physical,lift,relaxed,dict(**receipt,reused_completed_diagonalization=reused)


def lowest_specific(q,x,model,D,R,H,lam,physical,metric_lower,guard):
    coeff,reconstruction=physical_coefficients(model,D,R,physical)
    norm=float(coeff@R@coeff)
    require(norm>0,'Saved lowest mode has nonpositive natural norm')
    expected=float(physical@H@physical/norm)
    action=D.T@(H@physical)
    residual0=float(np.linalg.norm(action-expected*(R@coeff)))
    scale=np.sqrt(metric_lower*norm)
    eigen_error=float(residual0/scale)
    same_mode_gap=abs(expected-float(lam[0]))
    threshold=SIGN_GATE if lam[0]>=0 else -SIGN_GATE
    distance=abs(float(lam[0])-threshold)
    high=max(1.,float(np.max(abs(lam))))
    needed=bool(distance<=max(3e-7,1e-10*high) or
                (lam[0]>0 and abs(lam[-1]/lam[0])>1e10))
    result=dict(needed=needed,saved_mode_eigenvalue=expected,natural_norm_squared=norm,
        physical_reconstruction_error=reconstruction,saved_mode_initial_residual=residual0,
        projected_residual_eigenvalue_bound=eigen_error,saved_vs_lowest_eigenvalue_gap=same_mode_gap,
        lowest_eigenpair_relative_residual=float(np.linalg.norm(action-lam[0]*(R@coeff))/max(1.,np.linalg.norm(action))),
        signed_threshold=threshold,finite_precision_assembled_operator_only=True,
        one_direction_FD_is_whole_operator_bound=False)
    allowance=max(eigen_error,same_mode_gap)
    if needed:
        acc=dict(analytic=np.zeros(len(x)),fd=np.zeros((len(x),2)))
        def update(saved,s,j0,sign,index):
            saved['analytic']+=s.hessian_action(x)(physical)
            for j,step in enumerate((1e-4,5e-5)):
                saved['fd'][:,j]+=(s.energy_gradient(x+step*physical)[1]-
                                  s.energy_gradient(x-step*physical)[1])/(2*step)
        actual,_=tiles(q,'lowest_mode',x,(physical,),acc,guard,update)
        projected=D.T@np.column_stack((actual['analytic'],actual['fd']))
        values=coeff@projected/norm
        residuals=np.linalg.norm(projected-expected*(R@coeff)[:,None],axis=0)
        residual_bounds=residuals/scale
        allowance=float(max(allowance,np.max(abs(values-expected)),np.max(residual_bounds)))
        result.update(steps=[1e-4,5e-5],rayleigh=values.tolist(),
            projected_residual_l2=residuals.tolist(),
            projected_residual_eigenvalue_bounds=residual_bounds.tolist())
    signed_margin=expected-SIGN_GATE if lam[0]>SIGN_GATE else (
        -SIGN_GATE-expected if lam[0]<-SIGN_GATE else -np.inf)
    result.update(observed_error=float(allowance),signed_margin=None if not np.isfinite(signed_margin) else float(signed_margin),
        margin_resolved=bool(signed_margin>allowance))
    return result


def zero_schur(model,solver,x,D,R,H,g,lam,lift,relaxed,positive,negative):
    off,J,_,_,_,current_lift,_,_=solver.control(0.,True)
    require(lift.shape==(model.size,2) and np.max(abs(off+J@x))<1e-8 and
            np.max(abs(J@lift-np.eye(2)))<1e-9 and np.max(abs(J@D))<1e-8 and
            np.max(abs(model.gauge@lift))<1e-8,'Zero control plane changed')
    force=lift.T@g
    p=D.T@g
    free=solver.W.T@g
    result=dict(canonical_C_S_mm=(off+J@x).tolist(),canonical_reaction_N=force.tolist(),
        free_registered_projected_inf=float(np.max(abs(free))),
        free_registered_projected_l2=float(np.linalg.norm(free)),
        free_registered_stationarity_pass=bool(np.max(abs(free))<=GATE),
        section_is_positive=bool(positive),fixed_section_negative_modes=int(np.count_nonzero(lam < -SIGN_GATE)),
        fixed_section_smallest_abs_eigenvalue=float(np.min(abs(lam))),rays={},schur_available=False,
        canonical_saved_lift_sha256=radial.digest(lift))
    if np.linalg.norm(force)>0:
        result['unrestricted_control_descent_N']=float((-lift@(force/np.linalg.norm(force)))@g)
    corr=K=direct=None
    if relaxed.shape==(model.size,2):
        require(np.max(abs(J@relaxed-np.eye(2)))<1e-8 and
                np.max(abs(model.gauge@relaxed))<1e-8,'Saved relaxed physical lift changed')
        corr,reconstruction=physical_coefficients(model,D,R,lift-relaxed)
        K=relaxed.T@H@relaxed
        coupling=D.T@(H@lift)
        direct=lift.T@H@lift-coupling.T@corr
        result.update(schur_available=True,
            schur_interpretation='relaxed_minimum_section' if positive else 'stationary_section_not_verified_as_minimum',
            relaxed_force_N=(relaxed.T@g).tolist(),relaxed_stiffness_N_per_mm=K.tolist(),
            direct_schur_N_per_mm=direct.tolist(),relaxed_harmonic_jacobian=(J@relaxed).tolist(),
            projected_H_relaxation_residual=float(np.max(abs(D.T@(H@relaxed)))),
            physical_lift_reconstruction_error=reconstruction,
            generalized_section_abs_condition=float(np.max(abs(lam))/np.min(abs(lam))))
    directions={0:(1.,0.),30:(.5,np.sqrt(3.)/2),45:(0.,1.),60:(-.5,np.sqrt(3.)/2),90:(-1.,0.)}
    for angle,direction in directions.items():
        u=np.asarray(direction)
        ray=lift@u
        gamma=(len(g)+3)*np.finfo(float).eps
        gamma/=1-gamma
        roundoff=float(gamma*((abs(lift)@abs(u))@abs(g)))
        row=dict(direction_C_S=u.tolist(),raw_one_sided_derivative_N=float(u@force),
            fixed_lift_second_derivative_N_per_mm=float(ray@H@ray),
            force_dot_roundoff_estimate_N=roundoff)
        error=roundoff
        if corr is not None:
            finite_error=float(np.linalg.norm(corr@u)*np.linalg.norm(p))
            row.update(relaxed_one_sided_derivative_N=float(u@(relaxed.T@g)),
                finite_section_force_error_bound_N=finite_error,
                relaxed_ray_stiffness_N_per_mm=float(u@K@u),direct_ray_schur_N_per_mm=float(u@direct@u))
            error+=finite_error
        margin=SIGN_GATE+error
        derivative=row['raw_one_sided_derivative_N']
        if derivative < -margin:
            label='feasible_descent_toward_positive_amplitude'
        elif derivative > margin and positive:
            label='one_sided_local_minimum_in_current_discrete_section'
        elif derivative > margin and negative:
            label='saddle_in_fixed_phase_section'
        else:
            label='first_order_or_section_stability_unresolved'
        row.update(original_force_floor_N=SIGN_GATE,force_margin_N=margin,
                   classification=label,finite_precision_not_a_continuum_proof=True)
        result['rays'][str(angle)]=row
    return result


def inspect(a,folder,model,solver,row,x,parent,rule,identity,case,expected_gradient=None):
    folder.mkdir(parents=True,exist_ok=True)
    path=folder/'tangent.json'
    if path.is_file():
        previous=json.loads(path.read_bytes())
        require(previous['identity']==identity,'Different completed physical tangent')
        if previous.get('complete'):
            return previous
    fixed=row['target_mm'] is not None
    off,J,_,_,_,L,D,radial_norm=solver.control(row['degree'],fixed)
    C,S=(off+J@x).tolist()
    require(D.shape[0]==model.size and D.shape[1]==model.size-6-(2 if fixed else 1) and
            abs(S)<1e-8 and np.max(abs(model.gauge@x))<1e-8 and
            (abs(C-row['target_mm'])<1e-8 if fixed else C>1e-7),'Different source control section')
    # Finite-difference probes for a free-amplitude section retain only its S row.
    control=J if fixed else J[1:2]
    probes=saved_probes(folder,identity,model,D,control,x)
    q=radial.SplitQuadrature(model,rule,False)
    q.fold_output=folder
    q.fold_external={}
    q.fold_coverage={}
    q.fold_skipped_indices=[]
    q.fold_cost_log=[]
    q.fold_source_contract=identity
    record=dict(schema='q151-actual-complete-source-tangent-v2',identity=identity,case=case,
        complete=False,x_sha256=radial.digest(x),control=row,C_mm=C,S_mm=S,
        physical_coordinates=model.size,all_feasible_coordinates=D.shape[1],
        source_rule=rule.meta,source_equilibrium_was_previously_verified=True,
        natural_metric_used_as_stability=False,adjacent_eigenvalue_2pct_gate_added=False)
    atomic_json(path,record)
    def guard():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Complete physical tangent checkpoint is preserved')
    try:
        H,g,audit=complete_assembly(q,x,probes,D,guard)
        stationarity=radial.assess(model,solver,row,x,g)
        same_energy=abs(audit['total_J']-parent['total_J'])<=1e-8*abs(parent['total_J'])+1e-12
        require(stationarity['stationarity_pass'] and stationarity['constraint_pose_pass'] and same_energy,
                'Complete tangent sweep lost the accepted source field energy or equilibrium')
        if expected_gradient is not None:
            replay=float(np.linalg.norm(g-expected_gradient)/max(1.,np.linalg.norm(expected_gradient)))
            require(replay<=2e-8,'Complete tangent gradient differs from the archived same-field source gradient')
            record['archived_gradient_relative_replay']=replay
        guard()
        R=D.T@model._reference@D
        R=(R+R.T)/2
        metric_error=float(np.linalg.norm(R-np.eye(len(R)),np.inf))
        require(np.isfinite(metric_error) and metric_error<1.,'Natural section is not certified positive by its stored whitening')
        lam,physical,canonical_lift,relaxed_lift,cache=spectrum_once(
            folder,identity,model,solver,x,D,R,H,control,case,audit)
        # Completed spectrum and its physical witnesses already survive a timeout in this test.
        specific=lowest_specific(q,x,model,D,R,H,lam,physical,1-metric_error,guard)
        residual=specific['lowest_eigenpair_relative_residual']
        positive=bool(lam[0]>SIGN_GATE and residual<=SIGN_GATE and specific['margin_resolved'])
        negative=bool(lam[0]<-SIGN_GATE and residual<=SIGN_GATE and specific['margin_resolved'])
        record.update(complete=True,status='assembled',assembly=audit,source_stationarity=stationarity,
            source_energy_replay_difference_J=audit['total_J']-parent['total_J'],
            natural_section_identity_infinity_norm=metric_error,
            natural_section_positive_lower_bound=1-metric_error,
            generalized=dict(n=len(lam),lambda_min=float(lam[0]),lambda_max=float(lam[-1]),
                negative=int(np.count_nonzero(lam < -SIGN_GATE)),near_zero=int(np.count_nonzero(abs(lam)<=SIGN_GATE)),
                lowest_ten=lam[:10].tolist(),eigenvalues_sha256=radial.digest(lam),
                lowest_eigenpair_residual=residual,all_modes_assembled=True,sign_gate=SIGN_GATE),
            completed_spectral_cache=cache,lowest_specific_test=specific,classification='positive_on_full_tangent' if positive else
                'negative_feasible_direction' if negative else 'near_zero_or_numerically_unresolved',
            actual_complete_H_blocks_preserved=True,source_blocks=q.fold_coverage,
            source_phase_times=q.fold_cost_log)
        if case=='zero90':
            record['zero_harmonics']=zero_schur(model,solver,x,D,R,H,g,lam,canonical_lift,relaxed_lift,positive,negative)
        if not fixed:
            dC=D[:,0]/radial_norm
            axis=L[:,0]
            record['phase_only_interior']=dict(C_positive=True,amplitude_is_free=True,
                whole_fixed_S_tangent=D.shape[1],measured_C_derivative=float(J[0]@dC),
                measured_S_derivative=float(J[1]@dC),amplitude_first_variation_N=float(dC@g),
                phase_constraint_reaction_N=float(axis@g),
                implied_torque_Nm=float(2*C*(axis@g)/1000),reported_torque_Nm=parent.get('torque_Nm'))
        elif case=='full90':
            record['amplitude_release']=dict(C_reaction_N=stationarity['C_reaction_N'],
                positive_C_force_means_feasible_decrease_toward_lower_C=bool(stationarity['C_reaction_N']>0),
                fixed_C_classification_is_not_phase_only_minimum=True)
        if not positive:
            file=folder/'lowest_mode_for_followup.npz'
            atomic_npz(file,physical_dx=physical,x_sha256=radial.digest(x),
                eigenvalue=float(lam[0]),classification=record['classification'])
            record['lowest_mode_for_followup']=dict(file=file.name,sha256=radial.sha(file))
        save_block_manifest(folder)
        atomic_json(path,record)
        return record
    except TimeoutError:
        save_block_manifest(folder)
        record.update(status='partial_time_budget',source_blocks=q.fold_coverage)
        atomic_json(path,record)
        return record
