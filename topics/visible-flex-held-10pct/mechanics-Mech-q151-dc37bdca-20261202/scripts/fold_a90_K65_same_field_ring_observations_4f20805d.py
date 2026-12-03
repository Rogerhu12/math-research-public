"""Reproject the same signed 90-degree K65 physical gradient and Hessian at the two measured material ring pairs."""
from copy import copy
import numpy as np
from scipy.linalg import cho_factor,cho_solve,eigh

import fold_source_checkpoint_4f20805d as cp
import amplitude_radial_equilibrium_4f20805d as radial


def need(value,reason):
    if not value:
        raise ValueError(reason)


def material_rows(shell,x,latitudes):
    # All rows belong to the original 64-ring trial field. Only the two measurement locations are exchanged.
    need(len(latitudes)==2 and latitudes[0]==latitudes[1],'Expected the signed symmetric near-equator pair')
    u=shell.grid.u
    need(len(u)==128,'Changed original material azimuths')
    er=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
    A=np.zeros((2,shell.size))
    offset=np.zeros(2)
    physical=np.zeros(2)
    for side,q in zip((-1,1),latitudes,strict=True):
        sample=shell.sample('shoulder',np.array([q]),u,side)
        y=sample.jets(x)[0]
        for i,trig in enumerate((np.cos,np.sin)):
            # A real second-harmonic Fourier amplitude contributes 2/N, averaged over the two hemispheres.
            f=(er*(trig(2*u)/len(u))[:,None])[None,:,:]
            A[i]+=sample.position_adjoint(f)
            offset[i]+=np.vdot(f,sample.grid.y0[0]).real
            physical[i]+=np.vdot(f,y).real
    need(np.max(abs(offset+A@x-physical))<1e-9,'Position row does not reproduce the actual two-ring field')
    return offset,A,physical


def section(shell,solver,off,rows):
    shifted=copy(shell)
    shifted.natural_observables=off
    shifted.observables=rows
    shifted.natural_C=float(off[0])
    s=copy(solver)
    s.s=shifted
    s._last_control=None
    offset,A,_,_,_,L,D,_=s.control(90.,True)
    need(D.shape==(2160,2152) and np.linalg.norm(A@D,ord=np.inf)<1e-7 and
            np.max(abs(A@L-np.eye(2)))<1e-8,'Invalid two-harmonic affine lifts or fixed section')
    return offset,A,L,D


def quantities(derivatives,D,L,h,original=None):
    H0=derivatives['H']
    g=derivatives['force']
    gh=(g+2*derivatives['force_bend'])/h
    H=(H0+H0.T)/2
    need(H.shape==(2160,2160) and np.isfinite(H).all() and np.isfinite(g).all(),'Invalid signed complete physical operator')
    reduced=D.T@H@D
    red=(reduced+reduced.T)/2
    projected=D.T@g
    raw=L.T@g
    values=dict(complete_fixed_dimension=len(red),projected_inf=float(np.max(abs(projected))),
        projected_l2=float(np.linalg.norm(projected)),raw_C_S_reaction_N=raw.tolist(),
        physical_H_sha256=radial.digest(H0),physical_gradient_sha256=radial.digest(g),
        physical_bending_gradient_sha256=radial.digest(derivatives['force_bend']))
    if original is None:
        ev=eigh(red,eigvals_only=True,check_finite=False)
        minimum,maximum=float(ev[0]),float(ev[-1])
        nneg=int(np.count_nonzero(ev < -1e-7));nzero=int(np.count_nonzero(np.abs(ev)<=1e-7))
        close=abs(minimum-1e-7)<=max(3e-7,1e-10*max(1.,abs(maximum))) or (minimum>0 and maximum/minimum>1e10)
        values.update(fixed_spectrum_source='reduced from the same signed physical H',lambda_min=minimum,lambda_max=maximum,
                      negative=nneg,near_zero=nzero,close_to_original_weak_mode_boundary=bool(close))
    else:
        minimum,maximum=original['fixed_section_lambda_min'],original['fixed_section_lambda_max']
        close=not original['fixed_section_minimum_resolved']
        values.update(fixed_spectrum_source='signed original physical section',lambda_min=minimum,lambda_max=maximum,
                      negative=original['negative'],near_zero=original['near_zero'],close_to_original_weak_mode_boundary=bool(close))
    if minimum<=1e-7 or close:
        return {**values,'Schur_resolved':False}
    HL=H@L
    coupling=D.T@HL
    eliminated=cho_solve(cho_factor(red,lower=True,check_finite=False),coupling,check_finite=False)
    W=L-D@eliminated
    schur=L.T@HL-coupling.T@eliminated
    direct=W.T@H@W
    values.update(Schur_resolved=True,C_S_Schur_complement_N_per_mm=schur.tolist(),relaxed_C_S_tangent_N_per_mm=direct.tolist(),
        maximum_schur_difference_N_per_mm=float(np.max(abs(schur-direct))),effective_C_S_reaction_N=(W.T@g).tolist(),
        effective_C_S_reaction_wall_derivative_N_per_mm=(W.T@gh).tolist(),
        residual_of_curvature_elimination=np.linalg.norm(D.T@(H@W),axis=0).tolist())
    if original is not None:
        values['signed_original']={k:original[k] for k in ('projected_inf','projected_l2','force_N','relaxed_radial_force_N',
                                  'k_N_per_mm','direct_schur_N_per_mm','dr_dh_N_per_mm')}
        need(abs(raw[0]-original['force_N'])<1e-8 and abs((W.T@g)[0]-original['relaxed_radial_force_N'])<1e-8 and
             abs(direct[0,0]-original['k_N_per_mm'])<3e-7 and abs(schur[0,0]-original['direct_schur_N_per_mm'])<3e-7,
             'The raw 64-ring physical forces or unshifted curvature did not replay')
    return values


def evaluate(model,solver,parents,other,source48,metric_source):
    """parents[3/5] are original.recover dictionaries; use an already available signed K65/.024 native metric."""
    need(model.K==65 and model.M==5 and model.size==2160 and solver.s is model and model._reference is not None and
            len(model.grid.u)==128 and other['K']==65 and other['angle_deg']==45 and other['order']==5 and
            other['mode']=='fold' and other['status']=='solved','Wrong existing shells or measurement controls')
    profile={}
    tables={}
    src=parents[5]['m']
    x=parents[5]['x']
    h=src['h_mm']
    old=src['original_ring_q']
    new=other['original_ring_q']
    need(src['angle_deg']==90 and src['K']==65 and src['M']==5 and src['mode']=='fold' and src['status']=='solved' and
       old==model.grid.q[model.rings].tolist() and old!=new and set(parents)=={3,5},'Wrong original physical fold or prior')
    actual_jets=cp.sampled_jets(model,x)
    signed_checks={}
    orig_offset,orig_rows=model.projected_equator(np.pi/2)
    orig_control=orig_offset+orig_rows@x
    need(abs(orig_control[0]-src['C_mm'])<=1e-8 and abs(orig_control[1])<=1e-8 and
         np.max(abs(model.gauge@x))<=1e-8,'The signed 90-degree field no longer meets its original section')
    for order,v in parents.items():
        m=v['m'];e=v['e']
        jets=[cp.max_relative(a,b) for a,b in zip(actual_jets,e['jets'],strict=True)]
        rdiff=cp.max_relative(orig_rows,e['control_rows'])
        odiff=float(np.max(abs(orig_offset-e['offset'])))
        need(max(jets)<1e-9 and rdiff<=1e-10 and odiff<=1e-9,'The original physical field or its affine controls changed')
        signed_checks['G'+str(order)]=dict(six_jet_relative=jets,control_rows_relative=rdiff,offset_error_mm=odiff)
        need(m['order']==order and m['status']=='solved' and h==m['h_mm'] and m['C_mm']==src['C_mm'] and
            m['x_sha256']==radial.digest(v['x'])==radial.digest(x) and m['original_ring_q']==old and
            cp.max_relative(model._reference@cp.reference_probes(model.size),e['reference_actions'])<1e-9 and
            cp.max_relative(model.gauge,e['gauge'])<1e-9,'G3/G5 field, frame or registered native metric differs')
    for label,latitude,natural in [('64',old,src['natural_C_mm']),('48',new,other['natural_C_mm'])]:
        off,A,pos=material_rows(model,x,latitude)
        original=label=='64'
        row_error=cp.max_relative(model.observables,A) if original else None
        natural_error=abs(off[0]-natural)
        need(natural_error<=1e-8 and (not original or row_error<=1e-7),'Native Fourier row or original natural amplitude did not replay')
        if original:
            # Reuse the original native row bytes for all old-operator comparisons after the independent field audit.
            so,SA,L,D=section(model,solver,model.natural_observables,model.observables)
        else:
            so,SA,L,D=section(model,solver,off,A)
        controls=so+SA@x
        tables[label]=dict(material_q=latitude,natural_C_mm=float(off[0]),direct_canonical_2harmonic_mm=pos.tolist(),
            observed_rotated_C_S_mm=controls.tolist(),C_fraction_of_own_amplitude=float(controls[0]/off[0]),
            S_error_to_original_zero_mm=float(controls[1]),C_error_to_assigned_original_C_mm=float(controls[0]-src['C_mm']),
            C_error_to_assigned_original_fraction_mm=float(controls[0]-src['C_mm']/src['natural_C_mm']*off[0]),
            gauge_max_abs=float(np.max(abs(model.gauge@x))),natural_amplitude_replay_error_mm=float(natural_error),
            both_native_rows_relative_replay=row_error,canonical_control_row_sha256=radial.digest(A))
        for order,v in parents.items():
            rec=quantities(v['arrays'],D,L,h,v['m']['latest_observation'] if original else None)
            profile.setdefault('G'+str(order),{})[label]=rec
    return dict(x_sha256=radial.digest(x),h_mm=h,physical_center_producer_by_source={k:v['receipt'] for k,v in parents.items()},
         body_registration='original 64-ring trial shell and its six linear pose conditions',M=5,K=65,angle_deg=90,
         other_ring_witness=source48,existing_natural_metric=metric_source,signed_original_witness=signed_checks,ring_evaluation=tables,physical_derivatives=profile,
         new_source_blocks=0,new_equilibria=0,new_critical_thickness_at_changed_measuring_ring=False,
         cross_angle_common_ring_or_azimuthal_convergence_assumed=False)
