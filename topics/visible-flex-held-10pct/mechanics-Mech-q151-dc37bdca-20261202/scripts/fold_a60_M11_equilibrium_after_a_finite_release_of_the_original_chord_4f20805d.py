"""Measure local free-chord equilibria and the free-chord fold using the original M11 fields."""
from io import BytesIO
from pathlib import Path
import hashlib
import json
import os
import shutil
import time
from tempfile import NamedTemporaryFile
from zipfile import ZipFile

import numpy as np

import fold_a60_M11_finite_chord_field_and_direct_equilibrium_actions_4f20805d as finite

direct, require, radial = finite.direct, finite.require, finite.radial
branch = direct.branch


def original_action(z, tag, proof):
    phase='direct_original_chord'
    support=proof['source_coverage'][phase]
    member=Path('points/original_chord')/tag/'states/blocks'/phase/'index.json'
    raw=z.read(str(member))
    require(hashlib.sha256(raw).hexdigest()==support['index_sha256'], 'Different signed original unit action')
    index=json.loads(raw)
    require(index['phase']==phase and index['contract_sha256']==support['contract_sha256']
            and index['completed']==index['total']==support['completed_blocks'], 'Partial original chord source')
    parts=[]
    done=0
    for entry in index['members']['action']:
        require(entry['file']==entry['sha256']+'.npz' and entry['start']==done,'Different original tangent action layout')
        raw=z.read(str(member.parent/entry['file']))
        require(hashlib.sha256(raw).hexdigest()==entry['sha256'],'Different material tangent action shard')
        with np.load(BytesIO(raw),allow_pickle=False) as f:
            data=f['values'].copy()
        require(data.dtype==np.float64 and data.shape==(entry['stop']-done,),'Different tangent action payload')
        done=entry['stop']
        parts.append(data)
    require(done==4525,'Incomplete M11 unit chord force')
    return np.concatenate(parts)


def save_field(folder,label,base,w,z,wz,C,h,identity):
    folder.mkdir(parents=True,exist_ok=True)
    with NamedTemporaryFile(dir=folder,suffix='.tmp',delete=False) as f:
        temp=Path(f.name)
        np.savez_compressed(f,affine_base=base,radial_tangent_base=w,normalized_chord_mm=z,
                            radial_chord_tangent=wz,h_mm=h,C_mm=C,contract=identity)
        f.flush()
        os.fsync(f.fileno())
    path=folder/(label+'.npz')
    os.replace(temp,path)
    return dict(member=str(path.relative_to(folder.parent.parent.parent)),sha256=radial.sha(path))


def original_material_markers(section,base,z):
    observations=[]
    for chart,side,q,u,label in direct.rank.phase.single.probe_sets(section.marker_parent):
        if label not in ('fixed_polar_markers','off_grid'):
            continue
        view=section.model.sample(chart,q,u,side)
        phi=section.direction(view)
        original=view.jets(section.x)
        actual=view.jets(base)+z*phi
        require(np.isfinite(actual).all(),'Nonfinite Cartesian jets on the original material markers')
        initial_normal=np.cross(original[1],original[2])
        current_normal=np.cross(actual[1],actual[2])
        initial_area=np.linalg.norm(initial_normal,axis=-1)
        current_area=np.linalg.norm(current_normal,axis=-1)
        valid=(initial_area>0)&(current_area>0)
        ratio=current_area[initial_area>0]/initial_area[initial_area>0]
        alignment=np.sum(current_normal[valid]*initial_normal[valid],axis=-1)/(current_area[valid]*initial_area[valid])
        observations.append(dict(chart=chart,side=int(side),set=label,material_q=q.tolist(),u_count=len(u),
            actual_chord_displacement_max_mm=float(np.max(np.linalg.norm(z*phi[0],axis=-1))),
            actual_field_displacement_relative_to_original_max_mm=float(np.max(np.linalg.norm(actual[0]-original[0],axis=-1))),
            maximum_absolute_six_jet_changes=np.max(abs(actual-original),axis=(1,2,3)).tolist(),
            material_points=int(initial_area.size),regular_before=int(np.count_nonzero(initial_area>0)),
            regular_after=int(np.count_nonzero(current_area>0)),
            minimum_area_relative_to_original=float(np.min(ratio)) if ratio.size else None,
            minimum_normal_dot_with_original=float(np.min(alignment)) if alignment.size else None))
    require(sum(s['set']=='fixed_polar_markers' for s in observations)==2,
            'The original two polar marker sets were not recovered')
    return observations


def equilibrate(a,role,tag,record,old,section,save):
    data=section.source
    row=data['relaxed_unit_coefficient']
    norm=section.scale
    x=section.x.copy()
    z=0.
    w=section.radial.copy()
    wz=-row['amplitude_coupling_N']*norm/row['quadratic_Nmm']
    D=section.D
    C,h=section.spec['C'],section.spec['h']
    marker=a.out/'points'/('free_'+tag)/'fields'
    if role=='fold':
        center=old['a60']['centers'][tag]
        dC_test=center['actual_derivative_tests']['steps_C_h_mm'][0]
    else:
        endpoint=old['roots'][role]
        dC_test=0.
    record.update(stage='finite release',original_h_mm=h,original_C_mm=C,
        original_scalar=row,original_direction=radial.digest(section.d),
        normalized_original_row_actions_before_correction=section.row_action.tolist(),
        normalized_jet_row_actions_after_correction=section.corrected_rows.tolist(),
        fixed_row_correction_sha256=radial.digest(section.row_correction),iterations=[])
    adjusted=False
    pending=None
    def resolved(value,origin,correction,source_error):
        # A correction is resolved when it is smaller than the distance to the requested comparison boundary.
        margin=abs(.02*abs(origin)-abs(value-origin))
        return abs(correction)<=max(source_error,min(.02*abs(origin),margin))
    first_z_force=None
    # Each iteration remeasures both the force and the selected true Hessian actions on the trial field.
    for n in range(24):
        name='release_%02d'%n
        dat,diag=section.evaluate(name,x,z,C,h,w,wz,derivative_step=dC_test)
        if z and 'first_finite_material_markers' not in record:
            record['first_finite_material_markers']=dict(h_mm=h,C_mm=C,normalized_chord_mm=z,
                observations=original_material_markers(section,x,z))
            save()
        if pending is not None:
            old_x,old_z,dx,dz,start_energy,predicted,step=pending
            tolerance=32*np.finfo(float).eps*abs(start_energy)
            if diag['energy_J']>start_energy-1.e-4*step*predicted+tolerance:
                record.setdefault('rejected_section_steps',[]).append(dict(iteration=n,step=step,energy_J=diag['energy_J']))
                step*=.5
                x=old_x-step*dx
                z=old_z-step*dz
                pending=(old_x,old_z,dx,dz,start_energy,predicted,step)
                save()
                continue
            pending=None
        size=len(x)
        g,zforce,amplitude_force=dat['g'][:size],dat['g'][-2],dat['g'][-1]
        hz=dat['HZ']
        hw=dat['HW']
        gD=D.T@g
        zD=D.T@hz[:size]
        wD=D.T@hw[:size]
        inverse_z=section.solve(zD)
        kz=hz[-2]-zD@inverse_z
        if first_z_force is None:
            first_z_force=abs(zforce)
            require(np.isclose(diag['energy_J'],section.spec['observed']['energy_J'],rtol=2e-8,atol=1e-18)
                    and max(abs(gD))<=max(2e-10,2*data['original_section']['fixed_section_force_inf']),
                    'The finite representation changed the original material energy or section')
        if not np.isfinite(kz) or kz<=0:
            record.update(stage='positive local free-chord stiffness unresolved',latest=diag,
                          fixed_section_relaxed_normalized_stiffness_N_per_mm=float(kz))
            save()
            return
        def reduce(residual, chord):
            y=section.solve(residual)
            delta=(chord-zD@y)/kz
            return y-delta*inverse_z, float(delta)
        face, travel = reduce(gD,zforce)
        wt, wtravel = reduce(wD,hw[-2])
        tangent_residual_energy=wD@wt+hw[-2]*wtravel
        k=hw[-1]-tangent_residual_energy
        force=amplitude_force-(wD@face+hw[-2]*travel)
        face_energy=abs(gD@face+zforce*travel)/2000
        source_floor=max(2e-11,1.1*data['original_section']['fixed_section_force_inf'])
        section_ok=max(abs(gD))<=source_floor and abs(zforce)<=.02*max(first_z_force,1e-14)
        # Bound the effect of the remaining tangent residual in the measured stiffness units.
        k_scale=abs(section.spec['k']) if role!='fold' else abs(center['dk_dC_N_per_mm2']*center['linear_h_C_resolution_mm'][1])
        tangent_ok=abs(tangent_residual_energy)<=.02*max(abs(k),k_scale)
        diag.update(original_fixed_direction_force_inf=float(max(abs(gD))),normalized_chord_force_N=float(zforce),
            relaxed_amplitude_force_N=float(force),direct_radial_work_N=float(amplitude_force),fixed_section_correction_J=float(face_energy),
            measured_normalized_k_N_per_mm=float(kz),measured_slope_N_per_mm=float(k),
            direct_tangent_slope_N_per_mm=float(hw[-1]),remaining_tangent_correction_N_per_mm=float(tangent_residual_energy),
            chord_radial_reciprocity_N_per_mm=[float(hz[-1]),float(hw[-2])],
            fixed_section_stationary=bool(section_ok),radial_tangent_resolved=bool(tangent_ok))
        if role=='fold':
            full=(dat['nearby_k'][1]-dat['nearby_k'][0])/(2*dC_test)
            half=(dat['nearby_k'][3]-dat['nearby_k'][2])/dC_test
            kC=(4*half-full)/3
            Fh=(3*amplitude_force-2*dat['membrane_force'][0])/h
            require(np.all(np.isfinite([kC,Fh])) and Fh!=0 and kC!=0,'Fold derivative is unresolved')
            # Use the archived wall derivative only as a predictor. Force and curvature in both equations are measured afresh.
            J=np.array([[Fh,k],[center['dk_dh_N_per_mm2'],kC]])
            dh,dc=np.linalg.solve(J,[-force,-k])
            rank_resolved=(np.sign(Fh)==np.sign(center['dr_dh_N_per_mm']) and
                           np.sign(kC)==np.sign(center['dk_dC_N_per_mm2']) and abs(half-full)<.02*abs(kC))
            diag.update(dr_dh_N_per_mm=float(Fh),dk_dC_N_per_mm2=float(kC),dk_dC_coarse_and_half=[float(full),float(half)],
                        predictor_only_archived_dk_dh_N_per_mm2=center['dk_dh_N_per_mm2'],local_fold_transverse=bool(rank_resolved))
            located=(rank_resolved and resolved(h,section.spec['h'],dh,center['linear_h_C_resolution_mm'][0])
                     and resolved(C,section.spec['C'],dc,center['linear_h_C_resolution_mm'][1]))
        else:
            dh=0.
            dc=-force/k if k!=0 else np.nan
            rank_resolved=(k>0) if role=='minimum' else (k<0)
            size_interval=endpoint['accuracy']['linearized_distance_mm']
            located=rank_resolved and np.isfinite(dc) and resolved(C,section.spec['C'],dc,size_interval)
            diag.update(radial_local_energy_scale_J=float(force**2/(2*abs(k)*1000)) if k else None,
                        expected_branch_slope=bool(rank_resolved),original_radial_resolution_mm=size_interval)
        require(np.isfinite([dh,dc]).all(),'Nonfinite local root correction')
        diag.update(next_h_C_correction_mm=[float(dh),float(dc)],state=save_field(marker,name,x,w,z,wz,C,h,section.identity))
        record['iterations'].append(diag)
        save()
        if adjusted and section_ok and tangent_ok and located:
            diag['original_material_marker_measurements']=original_material_markers(section,x,z)
            record.update(stage='finite free-chord local fold' if role=='fold' else 'finite free-chord local root',
                          accepted=diag,signed_energy_change_J=diag['energy_J']-section.spec['observed']['energy_J'],
                          relative_h_change=abs(h-section.spec['h'])/abs(h),
                          relative_C_change=abs(C-section.spec['C'])/abs(C))
            if role=='fold':
                record['local_h_resolution_mm']=max(abs(dh),center['source_force_error_N']/abs(Fh))
                record['hc_change_including_local_residual_within_2pct']=bool(abs(h-section.spec['h'])+record['local_h_resolution_mm']<=.02*abs(h))
            save()
            return
        # Bring the fixed-section field and radial tangent up to date before changing h or C.
        if not section_ok:
            dx=D@face
            pending=(x,z,dx,travel,diag['energy_J'],2*face_energy,1.)
            x=x-dx
            z-=travel
        w=w-D@wt
        wz-=wtravel
        if section_ok and tangent_ok:
            step=min(1., .02*abs(h)/max(abs(dh),1e-300), .02*max(abs(C),1.)/max(abs(dc),1e-300))
            x=x+(step*dc)*w
            z+=step*dc*wz
            C+=step*dc
            h+=step*dh
            adjusted=True
        require(np.isfinite(x).all() and np.isfinite([z,wz,h,C]).all(), 'Nonfinite finite-release field')
    record['stage']='finite field or radial correction still unresolved'
    save()


def run(a,p,tmp):
    role=p['role']
    require(role in ('fold','minimum','saddle') and
            radial.sha(Path(finite.__file__))==p['finite_operator_sha256'] and
            radial.sha(Path(direct.__file__))==p['direct_worker'][1], 'Different measured M11 operators')
    plan=direct.archive.checked(a,p['direct_request'])
    require(all(radial.sha(a.base/path)==sig for path,sig in plan['operators'].items()), 'Different source kernel or frame operator')
    doc=direct.archive.checked(a,p['measured_chord'])
    proof=direct.archive.checked(a,plan['measured'])
    ident=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['measured_chord'][1]])
    require(doc['role']==plan['role']==role and doc['source_archive']==plan['archive']
            and doc['local_release_evidence']['positive_above_measured_spread'], 'Positive measured local chord is unresolved')
    branch.bound(branch.restore,__file__=__file__)(a,ident,tmp)
    radial.save(a.out/'identity.json',dict(contract=ident,request_sha256=a.request_sha))
    result=dict(role=role,contract=ident,original_source=p['measured_chord'],by_rule={},accepted_two_source=None)
    out=a.out/'finite_M11_free_chord_local_branch.json'
    def save():
        summary={k:v for k,v in result.items() if k!='by_rule'}
        summary['by_rule']={}
        for tag,row in result['by_rule'].items():
            leaf=a.out/('finite_'+tag+'_source_history.json')
            radial.save(leaf,row)
            summary['by_rule'][tag]={k:v for k,v in row.items() if k not in ('iterations','rejected_section_steps')}
            summary['by_rule'][tag]['history']=dict(member=leaf.name,sha256=radial.sha(leaf),
                bytes=leaf.stat().st_size,measured_iterations=len(row.get('iterations',[])))
        radial.save(out,summary)
    save()
    states=direct.source_states(a,plan,proof)
    frame_request=direct.archive.checked(a,plan['frame_registration'])
    output=a.out
    a.out=tmp/'physical_frame';a.out.mkdir(exist_ok=True)
    try:
        _,_,old,setup,keep,added,_,_=direct.native.recover_frame(a,frame_request,tmp)
    finally:
        a.out=output
    model,_,_,_,D,_,_=setup
    old_d,_=direct.rank.residual_direction(old[0],old[2])
    direction=np.zeros(model.size);direction[keep]=old_d
    require(D.shape==(4525,4516) and radial.digest(direction)==doc['direction']['M11']
            and a.chord_coordinate==doc['affine_coefficient'],'Different original M11 physical chord')
    actions={}
    source=tmp/'direct.zip'
    direct.archive.download(p['direct_archive'],source)
    with ZipFile(source) as z:
        raw=z.read('measured_original_chord_at_M11_affine_field.json')
        require(hashlib.sha256(raw).hexdigest()==p['measured_chord'][1], 'Different two-source direct receipt')
        for tag in ('G3','G5'):
            actions[tag]=original_action(z,tag,doc['sources'][tag])
    source.unlink()
    source=tmp/'deformed.zip'
    direct.archive.download(plan['archive'],source)
    try:
        with ZipFile(source) as z:
            for order in (3,5):
                tag='G'+str(order);original=doc['sources'][tag];spec=states[tag]
                require(original['state']==spec,'Different actual positive-wall field')
                folder=tmp/('deformed_'+tag);folder.mkdir(exist_ok=True)
                x,meta,mat,coverage=direct.read_state(a,z,spec,order,setup,folder)
                shutil.rmtree(folder)
                H=mat['H'];corr=original['original_section']
                require(radial.digest(.5*(H+H.T))==corr['H_sha256'] and radial.digest(mat['force'])==corr['g_sha256']
                        and coverage==original['original_source'],'Different original deformed tangent and force')
                a.target_h_mm=spec['h']
                rec={};result['by_rule'][tag]=rec
                with direct.native.frame.own.traced.wall.sampled_wall(a,model,spec['h'],ident,'finite_original_chord_'+tag):
                    section=finite.MaterialRelease(a,setup,x,H,spec,original,actions[tag],direction,order,ident)
                    section.marker_parent=old[0].common.phase_parent
                    equilibrate(a,role,tag,rec,proof,section,save)
                del H,mat,section
    finally:
        source.unlink(missing_ok=True)
    groups=result['by_rule']
    if all('accepted' in groups[key] for key in ('G3','G5')):
        values={tag:groups[tag]['accepted'] for tag in ('G3','G5')}
        result['accepted_two_source']=dict(by_rule={k:{j:v[j] for j in (
            'state','h_mm','C_mm','energy_J','membrane_J','bending_J','relaxed_amplitude_force_N','measured_slope_N_per_mm',
            'normalized_chord','material_displacement_rms_from_chord_mm','physical_rows')} for k,v in values.items()},
            relative_source_h_difference=abs(values['G3']['h_mm']-values['G5']['h_mm'])/values['G5']['h_mm'],
            relative_source_C_difference=abs(values['G3']['C_mm']-values['G5']['C_mm'])/abs(values['G5']['C_mm']))
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
