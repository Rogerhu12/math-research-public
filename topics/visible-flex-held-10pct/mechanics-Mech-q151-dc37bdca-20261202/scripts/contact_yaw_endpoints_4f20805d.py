"""Read strict-yaw stored endpoints, laboratory orientations and material phase. No solve."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.spatial.transform import Rotation

from contact_cycle_4f20805d import Isometry
from contact_readback_4f20805d import model_class
from contact_waist_4f20805d import Contact, SIGNS
from contact_yaw_pose_audit_4f20805d import HeldPose, digest
from contact_yaw_relax_4f20805d import Equilibrium, Frames, correlation
from phase_enrichment_4f20805d import phase_angles
from q151_ritz import D


def wrap(deg,period):
    return float((deg+period/2)%period-period/2)


def rms(field,w):
    return float(np.sqrt(np.einsum('ru,ruc,ruc->',w,field,field,optimize=True)))


def aligned_rms(Y,A,w):
    y=Y-np.einsum('ru,ruc->c',w,Y)
    a=A-np.einsum('ru,ruc->c',w,A)
    C=np.einsum('ru,rui,ruj->ij',w,y,a,optimize=True)
    u,_,vt=np.linalg.svd(C)
    s=np.eye(3)
    s[2,2]=np.sign(np.linalg.det(u@vt))
    return rms(y@(u@s@vt)-a,w)


class Equator:
    def __init__(self,sh,nt):
        self.u=np.arange(nt)*2*np.pi/nt
        self.er=np.column_stack((np.cos(self.u),np.sin(self.u),np.zeros(nt)))
        self.second=2*np.exp(2j*self.u)/nt
        self.views=[sh.sample('shoulder',[0.],self.u,side) for side in (1,-1)]
        natural=np.mean([v.grid.y0[0,0] for v in self.views],axis=0)
        self.reference=self.harmonic(natural)

    def harmonic(self,points):
        return self.second@np.einsum('ij,ij->i',self.er,points)

    def evaluate(self,x):
        two=[v.jets(x)[0,0] for v in self.views]
        mean=(two[0]+two[1])/2
        return mean,self.harmonic(mean),float(np.max(np.linalg.norm(two[0]-two[1],axis=1)))


def covariance(points):
    xy=points[:,:2]-np.mean(points[:,:2],axis=0)
    return xy.T@xy/len(xy)


def covariance_axis(coarse,fine):
    C=covariance(fine)
    val,V=np.linalg.eigh(C)
    gap=float(val[1]-val[0])
    err=float(np.linalg.norm(C-covariance(coarse),2))
    resolved=gap>2*max(err,2.e-12*max(1.,abs(val[1])))
    return dict(eigenvalues_mm2=val.tolist(),anisotropy_gap_mm2=gap,angular_sampling_difference_mm2=err,
                axis_mod180_deg=float(np.rad2deg(np.arctan2(V[1,1],V[0,1]))%180) if resolved else None,
                angular_axis_resolved=bool(resolved))


def pose(Q,H,theta,held):
    k=Q[:,2]
    quat=Rotation.from_matrix(Q).as_quat()
    norm=float(np.hypot(quat[2],quat[3]))
    obs=correlation(Q,H)
    material_yaw=wrap(np.rad2deg(np.angle(obs)),360) if abs(obs)>1.e-10 else None
    return dict(body_axis_lab=k.tolist(),body_axis_tilt_deg=float(np.rad2deg(np.arccos(np.clip(k[2],-1,1)))),
                laboratory_projected_mean_yaw_deg=material_yaw,projected_correlation_magnitude_mm2=float(abs(obs)),
                commanded_yaw_error_deg=wrap(material_yaw-theta,360) if held and material_yaw is not None else None,
                body_x_axis_azimuth_deg=wrap(np.rad2deg(np.arctan2(Q[1,0],Q[0,0])),360)
                if np.hypot(Q[1,0],Q[0,0])>1.e-9 else None,
                swing_twist_reference_z_deg=wrap(2*np.rad2deg(np.arctan2(quat[2],quat[3])),360)
                if norm>1.e-9 else None,swing_twist_condition=norm)


def branches(rows,mode):
    """Use the shortest doubled-phase increment only as a sampling-dependent candidate."""
    last=None
    seg=-1
    for row in rows:
        phase=row['material_phase']
        if row['hand'] is not None:
            phase['continuation_status']='independent_release_endpoint'
            continue
        if mode!='continuation':
            phase['continuation_status']='independent_held_probe'
            continue
        alpha=phase['equator_alpha_mod180_deg']
        if alpha is None or not row['stationary']:
            phase['continuation_status']='unresolved_amplitude_or_stationarity'
            last=None
            continue
        reset=None
        if last is not None:
            previous=last['material_phase']
            delta=wrap(alpha-previous['equator_alpha_mod180_deg'],180)
            uncertainty=phase['observed_angle_halfwidth_deg']+previous['observed_angle_halfwidth_deg']
            if row['solver_negative_branch_restart']:
                reset='negative_direction_restart'
            elif abs(row['theta_deg']-last['theta_deg'])>=90-1.e-10:
                reset='drive_step_at_least_quarter_turn'
            elif abs(delta)+uncertainty>=90:
                reset='phase_increment_within_alias_boundary_uncertainty'
        if last is None or reset is not None:
            seg+=1
            unwrapped=wrap(alpha,180)
        else:
            unwrapped=last['material_phase']['candidate_unwrapped_deg']+delta
        phase.update(segment=seg,candidate_unwrapped_deg=unwrapped,
                     continuation_status=reset or ('segment_start' if last is None else
                     'nearest_doubled_phase_increment_pending_path_step_refinement'))
        last=row


def json_scalar(value):
    if isinstance(value,np.generic):
        return value.item()
    if isinstance(value,np.ndarray):
        return value.tolist()
    raise TypeError(f'unexpected result type {type(value).__name__}')


def sphere_wrench(cp,x,d,Q,shift,upper,penalty,saved_F,saved_M):
    """Check moments about the two-center line, independently recovering each pad force."""
    centers=cp.rest_centers.copy()
    centers[:,1]+=SIGNS*d
    axis=centers[1]-centers[0]
    separation=float(np.linalg.norm(axis))
    if separation<=1.e-12:
        raise ValueError('coincident pad centers have no line axis')
    axis/=separation
    forces=[]
    moments=[]
    sphere_defects=[]
    pressure=[]
    for c in centers:
        # A central normal force on a sphere has zero moment about its center.
        # Per-pad energies/shape gradients are discarded; this is a fixed-field readback.
        stats=dict(h_mm=cp.shell.h,
            fingers=[dict(active_area_mm2=0.,active_nodes=0,peak_overlap_mm=0.,pressure_normal_force_N=0.)])
        F=np.zeros(3)
        M=np.zeros(3)
        for band in cp.bands:
            _,_,_,m,f=band.contribution(x,Q,shift,c[None,:],cp.radius,penalty,stats)
            F+=f
            M+=m
        forces.append(F)
        pressure.append(float(stats['fingers'][0]['pressure_normal_force_N']))
        moments.append(M)
        sphere_defects.append(float(np.linalg.norm(M+np.cross(shift-c,F))))
    F=np.asarray(saved_F)
    M=np.asarray(saved_M)
    computed_F=np.sum(forces,axis=0)
    computed_M=np.sum(moments,axis=0)+np.cross(shift-upper,computed_F)
    numerator=float(axis@(M+np.cross(upper-centers[0],F)))
    scale=float(cp.radius*sum(np.linalg.norm(v) for v in forces))
    return dict(status='checked',axis_unit=axis.tolist(),centers_mm=centers.tolist(),upper_centroid_mm=upper.tolist(),
                saved_force_gradient_N=F.tolist(),saved_moment_about_upper_Nmm=M.tolist(),
                per_pad_force_gradient_N=[v.tolist() for v in forces],
                per_pad_force_on_shell_N=[(-v).tolist() for v in forces],
                per_pad_force_resultant_magnitude_N=[float(np.linalg.norm(v)) for v in forces],
                per_pad_outward_lab_y_center_force_N=[float(s*v[1]) for s,v in zip(SIGNS,forces)],
                per_pad_pressure_integral_N=pressure,per_pad_radius_mm=[cp.radius,cp.radius],
                per_sphere_center_moment_residual_Nmm=sphere_defects,
                duplicate_force_error_N=float(np.linalg.norm(computed_F-F)),
                duplicate_upper_moment_error_Nmm=float(np.linalg.norm(computed_M-M)),
                signed_center_line_moment_Nmm=numerator,absolute_center_line_moment_Nmm=abs(numerator),
                sum_pad_radius_times_force_norm_Nmm=scale,near_zero_scale_floor_Nmm=1.e-12,
                normalized_center_line_moment=None if scale<=1.e-12 else abs(numerator)/scale)


def wrench_summary(records):
    rows=[r['sphere_wrench'] for r in records if r.get('sphere_wrench',{}).get('status')=='checked']
    relative=[r['normalized_center_line_moment'] for r in rows if r['normalized_center_line_moment'] is not None]
    return dict(checked_states=len(rows),states_above_normalization_floor=len(relative),
                max_absolute_center_line_moment_Nmm=max((r['absolute_center_line_moment_Nmm'] for r in rows),default=None),
                max_normalized_center_line_moment=max(relative,default=None),
                max_duplicate_force_error_N=max((r['duplicate_force_error_N'] for r in rows),default=None),
                max_duplicate_upper_moment_error_Nmm=max((r['duplicate_upper_moment_error_Nmm'] for r in rows),default=None))


def held_wrenches(a):
    audit=json.loads(a.held_pose_audit.read_text())
    prod=json.loads(a.producer_cycle.read_text())
    if digest(a.producer_cycle)!=audit['cycle_sha256'] or digest(a.producer_states)!=audit['states_sha256']:
        raise ValueError('held-pose audit refers to different original JSON/NPZ')
    here=Path(__file__).resolve().parent
    for name in ('contact_waist_4f20805d.py','contact_yaw_pose_audit_4f20805d.py'):
        if digest(here/name)!=audit['replay_source_sha256'][name]:
            raise ValueError('held-pose evaluator differs from saved audit: '+name)
    Shell,model=model_class(prod,here,a.frozen_free_shell)
    if model!=audit['native_shell_sha256']:
        raise ValueError('held-pose native shell mismatch')
    par=prod['parameters']
    sh=Shell(a.cache,par['nr'],par['nt'],par['K'],par['M'],par['h'],
             angles=phase_angles(par.get('family_step_deg',15.)),grid_dir=a.grid_dir)
    cp=Contact(sh,audit['contact_radial_panels'],audit['contact_angular_nodes'],par['radius'])
    if not np.allclose(cp.rest_centers,prod['rest_centers_mm'],rtol=0,atol=1.e-10):
        raise ValueError('held-pose reference centers mismatch')
    records=[]
    with np.load(a.producer_states,allow_pickle=False) as z:
        X,d=z['x'],z['d']
        for row in audit['states']:
            i=row['index']
            theta=np.deg2rad(row['theta_deg'])
            original=prod['states'][i]
            if abs(np.rad2deg(theta)-original['theta_deg'])>1.e-9 or row['direction']!=original['direction']:
                raise ValueError('held-pose audit index or sweep label differs')
            trial=HeldPose(sh,cp,par,X[i],d[i],theta,audit['lever_mm'])
            alpha,Q,shift,_,_,_=trial.map(np.zeros(5))
            upper=Q@trial.center+shift
            identity=sphere_wrench(cp,X[i]+alpha*trial.v,d[i],Q,shift,upper,par['penalty'],
                                   row['force_N'],row['moment_at_upper_centroid_Nmm'])
            records.append(dict(index=i,theta_deg=row['theta_deg'],direction=row['direction'],sphere_wrench=identity))
    out=dict(scope='two-center line moment check from saved five-pose audit and original coefficient archive',
             identity='a dot [M_top + (c_top - c1) cross F] = 0 for central sphere contact forces',
             alignment_scope='force/moment reference check only; a prescribed yaw need not allow this rigid rotation',
             native_model_sha256=model,script_sha256=digest(Path(__file__)),
             inputs_sha256={str(f):digest(f) for f in (a.held_pose_audit,a.producer_cycle,a.producer_states)},
             summary=wrench_summary(records),records=records)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(out,indent=2,allow_nan=False,default=json_scalar)+'\n')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    source=p.add_mutually_exclusive_group(required=True)
    source.add_argument('--yaw-cycle',type=Path)
    source.add_argument('--held-pose-audit',type=Path,help='only recover both pad force vectors and line-moment identity')
    p.add_argument('--yaw-states',type=Path)
    p.add_argument('--producer-states',type=Path,help='required for a held-pose five-direction audit')
    p.add_argument('--producer-cycle',type=Path,required=True)
    p.add_argument('--cache',required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--frozen-free-shell',type=Path)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--nt',type=int,default=128)
    p.add_argument('--harmonic-floor-mm',type=float,default=1.e-8)
    a=p.parse_args()
    if a.held_pose_audit is not None:
        if a.producer_states is None:
            p.error('--held-pose-audit requires --producer-states')
        held_wrenches(a)
        return
    if a.yaw_states is None:
        p.error('--yaw-cycle requires --yaw-states')
    if a.nt<8 or a.nt%4 or a.harmonic_floor_mm<=0:
        p.error('positive near-zero floor and quadrantal angular grid required')
    meta=json.loads(a.yaw_cycle.read_text())
    producer=json.loads(a.producer_cycle.read_text())
    original=meta['identity']
    if digest(a.producer_cycle)!=original['cycle_sha256']:
        raise ValueError('original producer summary hash differs')
    here=Path(__file__).resolve().parent
    Shell,model=model_class(producer,here,a.frozen_free_shell)
    if model!=original['shell_sources_sha256']:
        raise ValueError('native shell source differs from strict-yaw archive')
    par=meta['parameters']
    sh=Shell(a.cache,par['nr'],par['nt'],par['K'],par['M'],par['h'],
             angles=phase_angles(par.get('family_step_deg',15.)),grid_dir=a.grid_dir)
    with np.load(a.yaw_states,allow_pickle=False) as z:
        if json.loads(z['metadata'].item())!=meta:
            raise ValueError('strict-yaw JSON and coefficient archive differ')
        arrays={key:z[key].copy() for key in ('x','d','Q','upper','tilt')}
    N=len(meta['records'])
    if any(arrays[k].shape!=(N,*dims) for k,dims in
           {'x':(sh.size,),'d':(2,),'Q':(3,3),'upper':(3,),'tilt':(2,)}.items()):
        raise ValueError('stored state dimensions do not match native shell')
    if not all(np.isfinite(v).all() for v in arrays.values()):
        raise ValueError('nonfinite strict-yaw coefficients or pose')
    source={f.name:digest(f) for f in [Path(__file__),here/'contact_yaw_relax_4f20805d.py',
            here/'contact_yaw_pose_audit_4f20805d.py',here/'contact_cycle_4f20805d.py',
            here/'contact_waist_4f20805d.py',here/'contact_readback_4f20805d.py',
            here/'phase_enrichment_4f20805d.py']}
    def state(i):
        return {key:values[i] for key,values in arrays.items()}
    released=any(r['task']['hand'] is not None for r in meta['records'])
    # Replay the exact production unpacking and energies at release time. These
    # calls evaluate the seed only; they never perform optimization or continuation.
    replay_ok=all(source.get(key)==val for key,val in original['solver_sources_sha256'].items())
    wrench_ok=source['contact_waist_4f20805d.py']==original['solver_sources_sha256']['contact_waist_4f20805d.py']
    if wrench_ok:
        cp=Contact(sh,par['contact_radial'],par['contact_angular'],par['radius'])
    if released and replay_ok:
        frames=Frames(sh,par['end']=='sync')
        opt=SimpleNamespace(lever_mm=original['settings']['lever_mm'])
        iso=Isometry(sh)
    w=sh.weights/sh.area
    A=sh.grid.y0[0]
    uw=sh.weights*((sh.grid.d<=.1*D)&(sh.grid.side>0))[:,None]
    uw=uw/uw.sum()
    center=np.einsum('ru,ruc->c',uw,A)
    eq=[Equator(sh,a.nt),Equator(sh,2*a.nt)]
    native_A=complex(*sh.natural_observables)
    records=[]
    loaded={}
    previous={}
    pairs=[]
    totals={}
    for i,row in enumerate(meta['records']):
        task=row['task']
        theta,step,hand=task['angle_deg'],task['step'],task['hand']
        st=state(i)
        x,Q,upper=st['x'],st['Q'],st['upper']
        if np.linalg.norm(Q.T@Q-np.eye(3))>1.e-8 or np.linalg.det(Q)<0:
            raise ValueError('invalid laboratory rotation')
        Y=sh.jets(x)[0]
        shift=upper-Q@center
        H=np.einsum('ru,rui,ruj->ij',uw,A-center,Y,optimize=True)
        ep=[q.evaluate(x) for q in eq]
        native=complex(*(sh.natural_observables+sh.observables@x))
        reported=complex(row['projected_C_mm'],row['projected_S_mm'])
        Z1,Z=ep[0][1],ep[1][1]
        if min(abs(eq[0].reference),abs(eq[1].reference),abs(native_A))<a.harmonic_floor_mm:
            raise ValueError('natural harmonic phase reference unresolved')
        uncertainty=max(a.harmonic_floor_mm,abs(Z-Z1*(eq[1].reference/eq[0].reference)),
                        abs(Z-native*(eq[1].reference/native_A)))
        resolved=abs(Z)>uncertainty
        material=dict(native_C_S_mm=[native.real,native.imag],
                      native_saved_C_S_error_mm=float(abs(native-reported)),
                      exact_equator_C_S_mm=[float(Z.real),float(Z.imag)],
                      natural_equator_C_S_mm=[float(eq[1].reference.real),float(eq[1].reference.imag)],
                      equator_amplitude_mm=float(abs(Z)),equator_seam_max_mm=max(e[2] for e in ep),
                      observed_harmonic_resolution_mm=float(uncertainty),
                      observed_angle_halfwidth_deg=float(.5*np.rad2deg(np.arcsin(uncertainty/abs(Z)))) if resolved else None,
                      equator_alpha_mod180_deg=float(.5*np.rad2deg(np.angle(Z/eq[1].reference))%180) if resolved else None,
                      body_family_fit_alpha_mod180_deg=row['fitted_alpha_mod180_deg'],
                      body_family_fit_rms_mm=row['fitted_family_rms_mm'],
                      body_fit_alpha_plus_command_mod180_deg=(wrap(row['fitted_alpha_mod180_deg']+theta,180)
                                                              if hand!='polar' else None))
        pstate=pose(Q,H,theta,hand!='polar')
        body=covariance_axis(ep[0][0],ep[1][0])
        lab=covariance_axis(ep[0][0]@Q.T,ep[1][0]@Q.T)
        rec=dict(index=i,step=step,theta_deg=theta,hand=hand,stationary=row['stationary'],
                solver_negative_branch_restart=any('perturbed_energies_Nmm' in h for h in row['coupled_stability']),
                natural_A_registered_body_rms_mm=rms(Y-A,w),natural_A_best_proper_rigid_rms_mm=aligned_rms(Y,A,w),
                upper_lab_centroid_mm=upper.tolist(),lab_transform_translation_mm=shift.tolist(),
                lab_rotation=Q.tolist(),finger_travel_mm=st['d'].tolist() if hand!='waist' else None,
                active_nodes=[f['active_nodes'] for f in row['fingers']],pose=pstate,
                projected_equator_covariance_axis_body=body,projected_equator_covariance_axis_lab=lab,
                material_phase=material,total_potential_J=row['total_potential_J'],
                membrane_J=row['membrane_J'],bending_J=row['bending_J'],surface_abs=row['surface_abs'],
                drive_torque_Nm=row['drive_torque_Nm'])
        if hand=='waist':
            rec['sphere_wrench']=dict(status='waist_pads_removed')
        elif not wrench_ok:
            rec['sphere_wrench']=dict(status='original_contact_kernel_source_mismatch')
        else:
            rec['sphere_wrench']=sphere_wrench(cp,x,st['d'],Q,shift,upper,par['penalty'],
                                               row['lab_force_gradient_N'],row['lab_moment_upper_Nmm'])
        if hand is not None:
            j=loaded[step]
            saved=meta['records'][j]
            expected=(saved['membrane_J']+saved['bending_J']) if hand=='waist' else saved['total_potential_J']
            rec['release']=dict(from_record=j,expected_initial_remaining_potential_J=expected,
                endpoint_minus_initial_remaining_J=row['total_potential_J']-expected,
                seed_replay_source_match=replay_ok)
            if replay_ok:
                problem=Equilibrium(frames,cp,iso,par,opt,state(j),np.deg2rad(theta),hand)
                initial,unpacked=problem.evaluate(problem.z0,True)
                s0=state(j)
                rec['release']['actual_seed_replay']=dict(
                    coefficient_inf_mm_or_native_units=float(np.max(abs(unpacked['x']-s0['x']))),
                    material_position_rms_mm=rms(sh.jets(unpacked['x'])[0]-sh.jets(s0['x'])[0],w),
                    lab_rotation_frobenius=float(np.linalg.norm(unpacked['Q']-s0['Q'])),
                    upper_centroid_error_mm=float(np.linalg.norm(unpacked['upper']-s0['upper'])),
                    finger_travel_error_mm=float(np.linalg.norm(unpacked['d']-s0['d'])) if hand=='polar' else None,
                    remaining_potential_J=initial['total_potential_J'],expected_error_J=initial['total_potential_J']-expected)
        else:
            loaded[step]=i
            key=round(theta%360,8)%360
            if key in previous:
                j=previous[key]
                old=state(j)
                A0=sh.jets(old['x'])[0]
                L0=A0@old['Q'].T+(old['upper']-old['Q']@center)
                prev=meta['records'][j]
                pairs.append(dict(first_record=j,second_record=i,first_step=prev['task']['step'],second_step=step,
                    shared_drive_mod360_deg=key,first_command_deg=prev['task']['angle_deg'],second_command_deg=theta,
                    shape_best_proper_rigid_rms_mm=aligned_rms(Y,A0,w),
                    lab_material_rms_mm=rms(Y@Q.T+shift-L0,w),
                    upper_centroid_difference_mm=float(np.linalg.norm(upper-old['upper'])),
                    pose_geodesic_deg=float(np.rad2deg(Rotation.from_matrix(Q@old['Q'].T).magnitude())),
                    finger_travel_difference_mm=(st['d']-old['d']).tolist(),
                    potential_difference_J=row['total_potential_J']-prev['total_potential_J'],
                    drive_torque_difference_Nm=row['drive_torque_Nm']-prev['drive_torque_Nm'],
                    surface_strain_difference=row['surface_abs']-prev['surface_abs']))
            else:
                previous[key]=i
            if original['settings']['mode']=='continuation' and step-1 in loaded:
                prev=meta['records'][loaded[step-1]]
                dtheta=theta-prev['task']['angle_deg']
                direction='increasing' if dtheta>=0 else 'decreasing'
                seg=totals.setdefault(direction,dict(intervals=0,trapezoidal_drive_work_J=0.,potential_change_J=0.))
                seg['intervals']+=1
                seg['trapezoidal_drive_work_J']+=.5*(row['drive_torque_Nm']+prev['drive_torque_Nm'])*np.deg2rad(dtheta)
                seg['potential_change_J']+=row['total_potential_J']-prev['total_potential_J']
        records.append(rec)
    branches(records,original['settings']['mode'])
    for t in totals.values():
        t['trapezoidal_work_minus_potential_J']=t['trapezoidal_drive_work_J']-t['potential_change_J']
    out=dict(scope='fixed saved fields, material-compatible proper rigid registration, angularly sampled equator',
             command_convention='imposed laboratory planar mean-yaw; body-axis tilt, body-x azimuth and reference-z swing/twist are separate',
             phase_scope='C+iS is a registered material harmonic; alpha+command is not the laboratory equator axis for a tilted shell',
             axis_scope='covariance axes use centrally projected actual equator positions with uniform material-angle sampling',
             winding_scope='nearest doubled-phase increments only; finite sampling and changes of basin can conceal entire periods',
             reconstruction_angular_nodes=[a.nt,2*a.nt],harmonic_floor_mm=a.harmonic_floor_mm,
             source_sha256=source,native_model_sha256=model,
             inputs_sha256={str(f):digest(f) for f in (a.yaw_cycle,a.yaw_states,a.producer_cycle)},
             two_center_wrench_summary=wrench_summary(records),center_line_identity_scope='force/moment reference check, not a fixed-yaw neutral-mode assertion',
             records=records,matched_drive_pairs=pairs,drive_work_by_direction=totals)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(out,indent=2,allow_nan=False,default=json_scalar)+'\n')


if __name__=='__main__':
    main()
