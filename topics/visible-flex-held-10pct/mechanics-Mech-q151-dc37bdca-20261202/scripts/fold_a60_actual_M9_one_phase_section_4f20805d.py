"""Relax the measured M9/60-degree section at its original h,C,S with one true phase chord."""
import argparse
import io
import hashlib
import json
import tempfile
import time
import zipfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.linalg import cho_factor

import fold_a60_actual_M9_G3_single_phase_virtual_work_4f20805d as prior
import fold_single_phase_section_relax_4f20805d as step
from fold_source_checkpoint_4f20805d import atomic_json

fold, radial, require = prior.fold, prior.radial, prior.require


def load_json(base, path, expected):
    file = base/path
    require(radial.sha(file)==expected, 'Changed signed source '+str(path))
    return json.loads(file.read_bytes())


def original_factor(tmp, spec, D, center):
    """Read the old deformed physical matrix at the original x, solely for optimization."""
    producer=spec['metric']['source']['producer']
    run,_,case,artifact,archive_hash=producer.split('/')
    folder=tmp/(run+'-'+case)
    arch=folder/(artifact+'.zip')
    index_path=folder/spec['full_index']
    require(radial.sha(index_path)==spec['members'][spec['full_index']], 'Old source index changed')
    index=json.loads(index_path.read_bytes())
    require(index['phase']=='full_section' and index['completed']==index['total']==328,
            'The original physical section was incomplete')
    n=D.shape[0]
    require(n==3720 and D.shape[1]==3712, 'Unexpected old fixed-section dimensions')
    matrix=np.empty((n,n))
    start=0
    # prior.recover just verified this same ZIP and extracted its signed index in this private directory.
    with zipfile.ZipFile(arch) as z:
        for part in index['members']['H']:
            member=part['file']
            require(Path(member).name==member and member==part['sha256']+'.npz' and
                    part['start']==start<part['stop']<=matrix.size, 'Changed original physical Hessian layout')
            raw=z.read(str(Path(spec['full_index']).parent/member))
            require(hashlib.sha256(raw).hexdigest()==part['sha256'], 'Original physical Hessian shard changed')
            with np.load(io.BytesIO(raw),allow_pickle=False) as payload:
                v=payload['values']
                require(v.dtype==np.float64 and v.shape==(part['stop']-start,) and np.isfinite(v).all(),
                        'Invalid original physical tangent shard')
                matrix.ravel()[start:part['stop']]=v
            start=part['stop']
    require(start==matrix.size and center['fixed_section_lambda_min']>1.e-7,'Incomplete or unqualified signed preconditioner')
    reference=D.T@(matrix@D)
    del matrix
    factor=cho_factor((reference+reference.T)*.5,lower=True,check_finite=True)
    return factor,dict(physical_archive_sha256=archive_hash,full_section_index_sha256=radial.sha(index_path),
        old_fixed_section_directions=3712,old_true_minimum=center['fixed_section_lambda_min'],
        use='Search preconditioner for the old 3712 directions')


def resume(a,tmp,contract):
    if not a.resume:
        return
    run,attempt,case,_,_=a.resume.split('/')
    manifest=json.loads((a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json').read_bytes())
    names=[n for n in manifest['outputs'] if n in ('source.json','progress.json','section_result.json')
           or n.startswith(('states/','sweeps/','assessments/'))]
    root,_=prior.fetch.fetch_members(a,a.resume,names,tmp)
    identity=json.loads((root/'source.json').read_bytes())
    require(identity['contract']==contract and identity['plan_sha256']==a.plan_sha,'Different prior phase relaxation')
    import shutil
    for name in names:
        require(not Path(name).is_absolute() and '..' not in Path(name).parts,'Invalid restore path')
        dest=a.out/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        if not dest.exists():
            shutil.copyfile(root/name,dest)


def assess(x,g,obs,D,lift,shell,target):
    off,rows=shell.projected_equator(np.pi/3)
    cs=off+rows@x
    pose=float(np.max(abs(shell.gauge@x)))
    gf=D.T@g
    force=lift.T@g
    return dict(**obs,C_mm=float(cs[0]),S_mm=float(cs[1]),C_reaction_N=float(force[0]),
        S_constraint_reaction_N=float(force[1]),torque_Nm=float(2*cs[0]*force[1]/1000),
        fixed_section_gradient_inf=float(np.max(abs(gf))),fixed_section_gradient_l2=float(np.linalg.norm(gf)),
        old_3712_gradient_inf=float(np.max(abs(gf[:-1]))),added_gradient=float(gf[-1]),gauge_inf=pose,
        source_stationary=bool(max(abs(gf))<=target),physical_gradient_sha256=radial.digest(g),
        registration_min_eigen_mm2=float(shell.strains(x)['registration_min_eigen_mm2']))


def run(a,p,tmp):
    q=load_json(a.base,p['virtual_work_plan'],p['virtual_work_plan_sha256'])
    vr=load_json(a.base,p['signed_virtual_work'],p['signed_virtual_work_sha256'])
    receipt=load_json(a.base,p['source_receipt'],p['source_receipt_sha256'])
    require(vr['plan_sha256']==p['virtual_work_plan_sha256'] and vr['actual_source']==q['metric']['source'] and
            vr['single_new_coordinate_exceeds_engineering_margin'] and vr['source_blocks']==328 and
            receipt['solver_step']=='success' and receipt['outputs']['one_phase_virtual_work.json']['sha256']==p['signed_virtual_work_sha256'],
            'Missing the signed additional material descent')
    oldplan=load_json(a.base,q['fold_plan'],q['fold_plan_sha256'])
    require(oldplan['angle_deg']==60 and oldplan['original_grid']==[48,128,21,5] and oldplan['seed_h_mm']==.028,
            'Different original control rings or natural reference')
    x,m,e,g,H,mfsha=prior.recover(a,q,tmp)
    require(mfsha==vr['source_receipt_sha256'] and vr['actual_center']['x_sha256']==radial.digest(x)
            and m['h_mm']==q['h_mm'] and m['C_mm']==q['C_mm'], 'Wrong actual parent')
    b=fold.FreeShell(a.cache,*oldplan['original_grid'],oldplan['seed_h_mm'],grid_dir=a.grid_dir/'native')
    m5=fold.nested_shell(b,65)
    m5._geom=fold.Q151Geometry.from_cache(a.cache)
    m7,_=prior.angular.build(m5,7)
    old,_=prior.angular.build(m7,9)
    old._reference=H
    solver=fold.PathSolver(old,SimpleNamespace(maxiter=0,stationarity=radial.GATE))
    off,rows,_,_,_,lift,D,_=solver.control(60,True)
    native_grid=prior.cp.grid_identity(old)
    old_proof=prior.source.evidence(old,x,off,rows,e,m,native_grid,oldplan)
    require(np.max(abs(D.T@g))<=m['solver_tolerances']['inner'],'Old full gradient left its accepted section')
    new,jets=prior.probe.extend(old,x)
    saved_norm=vr['material_jets']['raw_native_jet_norm']
    ratio=new.chord_norm/saved_norm
    require(abs(ratio-1)<=1.e-12,'Different physical chord normalization')
    if ratio!=1.:
        new.basis.extra[-1]*=ratio
        new.chord_norm=saved_norm
        new.gauge=new.pose_rows(new.registration_weights,new.grid.yr[0])
        new.observables=prior.angular.material_rows(new)
    v,orth=prior.probe.orthogonal_direction(old,new,D,x,g)
    require(v is not None and orth['new_coordinate_identified'],'The original added chord is unavailable')
    g0=np.r_[g,vr['normalized_raw_new_coordinate_work']]
    require(abs(g0@v-vr['natural_normalized_virtual_work'])<1.e-9,'Replayed gradient or physical direction changed')
    A=np.zeros((3721,3713))
    A[:-1,:-1]=D
    A[:,-1]=v
    # Extend the original affine C,S lifts, then remove their component along the added unit vector.
    L=np.vstack((lift,np.zeros((1,2))))
    Hv=new.hessian_action(np.zeros(new.size))(v)
    L-=np.outer(v,Hv@L)/float(v@Hv)
    offset,control=new.projected_equator(np.pi/3)
    require(np.max(abs(control@L-np.eye(2)))<1.e-8 and np.max(abs(new.gauge@L))<1.e-8,
            'Extended physical control lifts failed')
    h,C=m['h_mm'],m['C_mm']
    G3,source_axes=prior.source.original.polynomial(radial.RadialRule(old._geom,3,128,16),old._geom,m['axes'])
    pair=load_json(a.base,*p['accepted_F15_G3_G5_pair'])
    baseline_g5=load_json(a.base,*p['accepted_F15_G5_progress'])
    original5=pair['centers']['G5']
    require(pair['both_center_equations_solved'] and original5['status']=='solved' and
            original5['order']==baseline_g5['order']==5 and baseline_g5['status']=='solved' and
            all(original5[k]==baseline_g5[k]==m[k] for k in ('K','M','x_sha256','C_mm','h_mm')) and
            original5['checkpoint_sha256']==baseline_g5['checkpoint_sha256'] and
            original5['observation']==baseline_g5['latest_observation'] and
            baseline_g5['original_ring_q']==m['original_ring_q'] and
            np.max(abs(old.grid.q[old.rings]-np.asarray(baseline_g5['original_ring_q'])))<1e-13,
            'Different actual F15 G5 state, geometry, h or controls')
    G5,fine_axes=prior.source.original.polynomial(radial.RadialRule(old._geom,5,128,32),
        old._geom,baseline_g5['axes'])
    require(G5.meta==baseline_g5['axes'] and G3.meta==m['axes'],'Source nodes or weights did not reproduce the parent')
    target=float(m['solver_tolerances']['inner'])
    require(target==1.e-8 and p['engineering_gate']==radial.GATE,'Original stationarity gates changed')
    contract=prior.source.nested.signature([a.plan_sha,radial.sha(Path(__file__)),radial.sha(Path(step.__file__)),
        vr['actual_center'],p['signed_virtual_work_sha256'],G3.meta,G5.meta,saved_norm])
    resume(a,tmp,contract)
    if (a.out/'section_result.json').exists():
        complete=json.loads((a.out/'section_result.json').read_bytes())
        require(complete['contract']==contract,'Different completed source section')
        if complete['status'] in ('stationary_assessed','line_search_no_progress'):
            return
    factor,pre=original_factor(tmp,q,D,m['latest_observation'])
    del H,solver,D,old._reference
    shifts=np.asarray(vr['same_control_trial_energy_changes_J'])*1000
    trial=np.asarray(vr['actual_trial_steps'])
    curvatures=(shifts[::2]+shifts[1::2])/trial[::2]**2
    require(np.isfinite(curvatures).all() and np.min(curvatures)>0.,'The measured search curvature is invalid')
    first=m['latest_observation']
    baseline={k:float(first[parent]) for k,parent in zip(step.KEYS,
        ('membrane_J','bending_J','mid_abs','exterior_abs','interior_abs','min_area_ratio'),strict=True)}
    baseline['total_J']=baseline['membrane_J']+baseline['bending_J']
    x0=np.r_[x,0.]
    fold.wall(new,h)
    def feasible(z):
        return bool(np.isfinite(z).all() and np.max(abs(offset+control@z-[C,0.]))<1.e-8
                    and np.max(abs(new.gauge@z))<1.e-8 and new.strains(z)['registration_min_eigen_mm2']>0)
    require(feasible(x0),'The physical initial field is outside the section')
    frame=radial.digest(np.ascontiguousarray(A))
    coordinates=prior.source.nested.signature(dict(native_grid=native_grid,
        extras=[radial.digest(u) for u in new.basis.extra], control=radial.digest(control),
        gauge=radial.digest(new.gauge), raw_chord_norm=saved_norm))
    def witness(z):
        return prior.cp.sampled_jets(new,z)
    atomic_json(a.out/'source.json',dict(contract=contract,plan_sha256=a.plan_sha,
        actual_center=vr['actual_center'],old_section_preconditioner=pre,original_reference_h_mm=.028,
        retained_old_directions=3712,new_allowed_directions=3713,physical_coefficients=3721,
        raw_chord_norm=saved_norm,original_frame_equal=radial.digest(v)==vr['direction_sha256'],
        old_source_G3_reused=True,original_material_registration=old_proof,physical_coordinates=coordinates,initial_gradient_sha256=radial.digest(g0),G3_source_axes=source_axes, G5_source_axes=fine_axes,
        independent_attempted_steps=trial.tolist(),search_curvatures=curvatures.tolist(),
        added_direction_orthogonalization=orth,G3_inner_target=target,engineering_gate=radial.GATE))
    coarse=step.RuleSweep(a,new,G3,'G3/'+coordinates,contract+coordinates,a.cache_blocks)
    z,g3,obs3,state,status=step.relax(a,contract,frame,coordinates,witness,A,x0,g0,baseline,factor,float(curvatures[-1]),coarse,feasible,target)
    del coarse,factor
    result=dict(contract=contract,status=status,actual_parent=vr['actual_center'],state=state,
        starting_G3=baseline,new_fold_thickness_solved=False,deformed_hessian_measured=False,
        fixed_h_mm=h,fixed_C_mm=C,fixed_S_mm=0.)
    if status!='stationary':
        atomic_json(a.out/'section_result.json',result)
        if status=='iteration_budget':
            raise TimeoutError('Signed actual field saved at iteration budget')
        return
    val3=assess(z,g3,obs3,A,L,new,target)
    fine=step.RuleSweep(a,new,G5,'G5/'+coordinates,contract+coordinates,0)
    obs5,g5=fine.read(z)
    val5=assess(z,g5,obs5,A,L,new,target)
    relative={}
    for key in (*step.KEYS[:5],'total_J','C_reaction_N','S_constraint_reaction_N','torque_Nm'):
        lo,hi=val3[key],val5[key]
        absolute=abs(lo-hi)
        fraction=absolute/abs(hi) if hi!=0 else None
        relative[key]=dict(absolute=absolute,relative_to_abs_fine=fraction,
            passes_2pct=bool(fraction<=.02) if fraction is not None else None)
    # At the same actual absolute h and C,S the original M9/F15 G5 receipt is already complete.
    # A changed force is a response of the new section. It is not a zero-force constraint here.
    original_observation=original5['observation']
    contrasts={}
    pairs={'total_J':'energy_J','membrane_J':'membrane_J','bending_J':'bending_J',
           'quadrature_mid_abs':'mid_abs','quadrature_exterior_abs':'exterior_abs',
           'quadrature_interior_abs':'interior_abs','C_reaction_N':'force_N'}
    for key,parent_key in pairs.items():
        before=float(original_observation[parent_key]);after=val5[key]
        absolute=abs(after-before)
        contrasts[key]=dict(original=before,relaxed=after,change=after-before,
                            relative_to_abs_relaxed=absolute/abs(after) if after else None)
    result.update(status='stationary_assessed',G3=val3,G5=val5,source_G3_G5_adjacent=relative,
        same_G5_F15_to_one_chord=contrasts, original_G5_parent=p['accepted_F15_G5_progress'],
        G5_nodes_weights_material_rings_same=True, original_G5_reintegrated=False,
        inner_gate_pass_both=val3['source_stationary'] and val5['source_stationary'],
        engineering_gate_pass_both=max(val3['fixed_section_gradient_inf'],val5['fixed_section_gradient_inf'])<=radial.GATE,
        G3_energy_change_from_signed_parent_J=val3['total_J']-baseline['total_J'],
        final_true_phase_coordinate=float(z[-1]),angular_256_assessed=False)
    atomic_json(a.out/'section_result.json',result)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):
        ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--plan-sha',required=True)
    ap.add_argument('--minutes',type=float,default=260)
    ap.add_argument('--max-steps',type=int,default=30)
    ap.add_argument('--cache-blocks',type=int,default=40)
    ap.add_argument('--resume')
    a=ap.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    p=load_json(a.base,a.plan,a.plan_sha)
    require(a.max_steps>0 and 0<=a.cache_blocks<=80 and all(
        radial.sha(a.base/path)==sha for path,sha in p['sources'].items()),'Different signed source or invalid budget')
    a.deadline=time.monotonic()+60*a.minutes
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as td:
            run(a,p,Path(td))
    except TimeoutError as exc:
        atomic_json(a.out/'incomplete.json',dict(status='recoverable_budget',reason=str(exc)))
    except Exception as exc:
        atomic_json(a.out/'incomplete.json',dict(status='failed',type=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':
    main()
