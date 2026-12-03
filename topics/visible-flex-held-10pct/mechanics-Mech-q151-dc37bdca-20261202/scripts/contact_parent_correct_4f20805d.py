"""Continue a single authenticated fixed-gap 30-degree state on independent shell quadrature."""
import argparse
from copy import copy
import hashlib
from io import BytesIO
import json
from pathlib import Path
import os
import subprocess
import sys
import tempfile
import time
from types import SimpleNamespace
from zipfile import ZipFile

# Match the original common-grid worker before NumPy loads BLAS.
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name]='1'

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize

import contact_compact_backend_4f20805d as back
from contact_compact_backend_check_4f20805d import REFERENCE_RECEIPT_SHA256,SOURCE_PLAN_SHA256,full_reference
from contact_parent_stream_rule_4f20805d import StreamedShell
from contact_phase_analytic_source_4f20805d import AnalyticCapSpectrum

model=back.model
CASE='contact-h060-F5-vs-analytic-cap-30deg-common-n8t256'
SOURCE='61d215769cadac16357d101d06b05bf7d8a561ed'
SCRIPTS=('contact_parent_correct_4f20805d.py','contact_parent_stream_rule_4f20805d.py',
         'contact_compact_backend_4f20805d.py','contact_compact_mapped_4f20805d.py',
         'contact_compact_backend_check_4f20805d.py','koiter_block_tangent_kernel_4f20805d.py',
         'amplitude_radial_equilibrium_4f20805d.py','contact_readback_4f20805d.py','contact_loaded_tangent_4f20805d.py',
         'contact_dense_space_correction_4f20805d.py','contact_dense_seed_residual_4f20805d.py')


def hbytes(data):
    return hashlib.sha256(data).hexdigest()


def same_number(a,b,rtol,atol,label):
    model.check(np.isfinite(a).all() and np.isfinite(b).all() and np.allclose(a,b,rtol=rtol,atol=atol),
                'Parent physical replay differs: '+label)


def recovered_archive(folder,artifact_id,sha256):
    folder.mkdir(parents=True,exist_ok=True)
    archive=folder/(str(artifact_id)+'.zip')
    if not archive.is_file():
        subprocess.run([sys.executable,str(model.BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(folder),str(artifact_id)],check=True)
    model.check(model.sha(archive)==sha256,'Recovered Actions artifact digest differs')
    return archive


def read_parent(a):
    model.check(model.sha(a.parent_receipt)==a.parent_receipt_sha and model.sha(a.parent_archive)==a.parent_zip_sha,
                'Parent receipt or archive digest differs')
    run=json.loads(a.parent_receipt.read_bytes())
    model.check(str(run['run_id'])=='47024586442' and run['source_sha']==SOURCE and run['case']==CASE and
                run['job']['script']=='contact_dense_space_correction_4f20805d.py','Unexpected original two-space physical job')
    name='dense_old' if a.space=='old' else 'dense_richer'
    with ZipFile(a.parent_archive) as z:
        def member(path):
            expected=run['outputs'][path]
            raw=z.read(path)
            model.check(expected['bytes']==len(raw) and hbytes(raw)==expected['sha256'],'Unverified original member '+path)
            return raw
        summary=json.loads(member('physical_comparison.json'))
        result=json.loads(member(name+'/result.json'))
        payload=member(name+'/equilibrium.npz')
    with np.load(BytesIO(payload),allow_pickle=False) as z:
        x,d=z['x'].copy(),z['d'].copy()
        hashes={key+'.npy':model.rawsha(z[key]) for key in z.files}
    row=result['state']
    model.check(hashes==run['outputs'][name+'/equilibrium.npz']['npy_raw_payload_sha256'] and
                row['x_sha256']==model.rawsha(x) and row['d_sha256']==model.rawsha(d) and
                x.shape==((201,) if a.space=='old' else (290,)) and d.shape==(2,) and np.all(d==0.) and
                np.isfinite(x).all() and row['proper_pose'] and summary['source_index']==3 and
                summary['planned_common_native_angular']==256,'Wrong coefficient payload or fixture')
    expected_summary_key='dense_old_sha256' if a.space=='old' else 'dense_richer_sha256'
    if summary.get(expected_summary_key) is not None:
        model.check(summary[expected_summary_key]==run['outputs'][name+'/result.json']['sha256'],'Physical summary linkage differs')
    identity=dict(run=run['run_id'],case=run['case'],source=run['source_sha'],space=a.space,
                  receipt_sha256=a.parent_receipt_sha,zip_sha256=a.parent_zip_sha,
                  result_sha256=run['outputs'][name+'/result.json']['sha256'],state_npz_sha256=hbytes(payload),
                  x_sha256=model.rawsha(x),d_sha256=model.rawsha(d))
    return x,d,row,result,summary,identity


def objective(shell,contact,x,d,p,W):
    u,g,detail=shell.evaluate(x)
    e,c,gd,torque,stats=contact.value(x,np.deg2rad(30.),d,p.penalty)
    scaled=W.T@(g+c)
    info=dict(detail,contact_J=float(e/1000),total_potential_J=float((u+e)/1000),
              drive_torque_Nm=float(torque/1000),finger_force_N=(-gd).tolist(),
              pressure_N=[s['pressure_normal_force_N'] for s in stats['fingers']],
              area_mm2=[s['active_area_mm2'] for s in stats['fingers']],
              peak_overlap_mm=[s['peak_overlap_mm'] for s in stats['fingers']],
              projected_inf=float(max(abs(scaled))),projected_l2=float(np.linalg.norm(scaled)))
    return u+e,scaled,info


def save_state(out,x,d,en,origin_rho,meta):
    rho=np.empty(0) if en is None else en.modes[:,:en.r]@x[201:]
    meta=dict(meta,x_sha256=model.rawsha(x),d_sha256=model.rawsha(d),packed_source_sha256=model.rawsha(rho),
              origin_packed_source_sha256=model.rawsha(origin_rho))
    dest=out/'states'
    dest.mkdir(exist_ok=True)
    pointer=out/'progress.json'
    last=json.loads(pointer.read_bytes()) if pointer.is_file() else {}
    if last:
        model.check(last['origin']==meta['origin'] and last['model_contract']==meta['model_contract'],
                    'Output directory contains a different physical continuation')
    with tempfile.NamedTemporaryFile(dir=dest,suffix='.tmp',delete=False) as f:
        tmp=Path(f.name)
        np.savez_compressed(f,x=x,d=d,source_fourier=rho,origin_source_fourier=origin_rho,metadata=json.dumps(meta,allow_nan=False,sort_keys=True))
        f.flush()
        os.fsync(f.fileno())
    sha=model.sha(tmp)
    path=dest/(sha+'.npz')
    os.replace(tmp,path)
    point=dict(meta,file=str(path.relative_to(out)),state_npz_sha256=sha,
               previous_npz_sha256=last.get('state_npz_sha256'))
    model.save(pointer,point)
    older=last.get('previous_npz_sha256')
    if isinstance(older,str) and len(older)==64 and all(c in '0123456789abcdef' for c in older) and older not in (sha,last.get('state_npz_sha256')):
        stale=dest/(older+'.npz')
        if stale.is_file() and model.sha(stale)==older:
            stale.unlink()
    return point


def portable_state(a,origin,d):
    if a.from_state is None:
        return None
    model.check(model.sha(a.from_state)==a.from_sha,'Fine continuation file SHA differs')
    with np.load(a.from_state,allow_pickle=False) as z:
        state={k:z[k].copy() for k in ('x','d','source_fourier','origin_source_fourier')}
        m=json.loads(str(z['metadata']))
    model.check(m['origin']==origin and m['x_sha256']==model.rawsha(state['x']) and
                m['d_sha256']==model.rawsha(state['d']) and np.array_equal(state['d'],d) and
                m['packed_source_sha256']==model.rawsha(state['source_fourier']) and
                m['origin_packed_source_sha256']==model.rawsha(state['origin_source_fourier']) and
                all(np.isfinite(v).all() for v in state.values()),'Continued material payload or parent differs')
    state['metadata']=m
    return state


def expressed_field(x,rho,old_modes_sha,sp,en):
    if en is None:
        model.check(rho.size==0 and x.shape==(201,),'An old-space checkpoint carries additional fields')
        return x
    Q=en.modes[:,:en.r]
    model.check(x.shape==(201+en.r,) and rho.shape==(sp.ncol,),'Incorrect physical Fourier payload dimensions')
    if model.rawsha(Q)==old_modes_sha:
        same_number(Q@x[201:],rho,1.e-11,1.e-12,'signed physical Fourier field')
        return x
    weights,_,rank,_=np.linalg.lstsq(Q,rho,rcond=None)
    model.check(rank==en.r,'The new coordinates cannot represent the portable source field')
    difference=Q@weights-rho
    for chart,length in (('shoulder',model.L),('cap',model.R)):
        for side in (1,-1):
            q=length*np.array([.071,.433,.887])
            u=np.array([.113,.947,2.701,4.991])
            phi=sp.columns(sp.spectra(chart,q,side),u)
            actual=(phi@rho).reshape(6,-1)
            errors=(phi@difference).reshape(6,-1)
            relative=np.linalg.norm(errors,axis=1)/np.maximum(np.linalg.norm(actual,axis=1),1.e-30)
            model.check(np.all((relative<1.e-7)|(np.max(abs(errors),axis=1)<1.e-11)),
                        'The remapped coefficients change the carried source field on independent material points')
    return np.r_[x[:201],weights]


def spectrum(shell,contact,ex,x,d,p,row,guard,analytic_contact=False):
    W=ex.W
    hs,probe=shell.tangent(x,W)
    if analytic_contact:
        from contact_loaded_tangent_4f20805d import full_loaded_spectrum
        result=full_loaded_spectrum(hs,lambda z:shell.energy_gradient(z)[1],contact,x,np.deg2rad(30.),d,
                                    p.penalty,W,p.hessian_step,p.gtol,
                                    row['proper_pose'] and row['normalized_constraint_residual']<1.e-7,guard=guard)
        result['max_shell_native_HVP_relative']=probe
        return result
    values=[]
    eye=np.eye(W.shape[1]);th=np.deg2rad(30.)
    for step in (p.hessian_step,p.hessian_step/2):
        jac=np.zeros_like(hs)
        for i,col in enumerate(eye):
            guard()
            v=W@col
            plus=contact.value(x+step*v,th,d,p.penalty)[1]
            minus=contact.value(x-step*v,th,d,p.penalty)[1]
            jac[:,i]=W.T@(plus-minus)/(2*step)
        values.append(hs+jac)
    symmetric=[(v+v.T)/2 for v in values]
    coarse=eigh(symmetric[0],eigvals_only=True);lam,vec=eigh(symmetric[1])
    change=float(np.linalg.norm(symmetric[1]-symmetric[0],2))
    skew=max(float(np.linalg.norm(a-a.T,2)/2) for a in values)
    residual=float(np.linalg.norm(values[1]@vec[:,0]-lam[0]*vec[:,0]))
    # Calibrate the weakest allowed mode with the actual nonlinear total gradient.
    calibrations=[]
    w=W@vec[:,0]
    for h in (p.hessian_step,p.hessian_step/2):
        gp=objective(shell,contact,x+h*w,d,p,W)[1]
        gm=objective(shell,contact,x-h*w,d,p,W)[1]
        action=(gp-gm)/(2*h)
        calibrations.append(float(np.linalg.norm(action-lam[0]*vec[:,0])))
    tol=max(2.e-4,5*residual,5*change,5*skew,5*max(calibrations))
    allowed=row['proper_pose'] and row['normalized_constraint_residual']<1.e-7 and row['projected_inf']<=p.gtol
    kind=('inconclusive_nonstationary_or_improper' if not allowed else 'resolved_negative' if lam[0]<-tol else
          'resolved_positive' if lam[0]>tol else 'unresolved')
    return dict(dimension=len(lam),sorted_eigenvalues=lam.tolist(),coarse_eigenvalues=coarse.tolist(),
                max_shell_native_HVP_relative=probe,contact_fd_steps=[p.hessian_step,p.hessian_step/2],
                matrix_change_operator_norm=change,max_skew_half_operator_norm=skew,half_step_eigen_residual=residual,
                weakest_total_gradient_fd_l2=calibrations,classification=kind,tolerance=tol)


def run(a):
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.reference_cache.parent.mkdir(parents=True,exist_ok=True)
    if a.parent_artifact_id is not None:
        a.parent_archive=recovered_archive(a.grid_dir/'held-parent-inputs',a.parent_artifact_id,a.parent_zip_sha)
    if a.continuation_artifact_id is not None:
        archive=recovered_archive(a.grid_dir/'held-parent-inputs',a.continuation_artifact_id,a.continuation_zip_sha)
        name='states/'+a.from_sha+'.npz'
        with ZipFile(archive) as z:
            model.check(z.namelist().count(name)==1,'The continuation archive lacks the single requested physical field')
            payload=z.read(name)
        model.check(hbytes(payload)==a.from_sha,'Continuation artifact member digest differs')
        a.from_state=a.grid_dir/'held-parent-inputs'/(a.from_sha+'.npz')
        a.from_state.write_bytes(payload)
    a.nt=256
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:
            raise TimeoutError('Time budget exhausted; the latest accepted physical field is recorded')
    cfg=json.loads(a.rules.read_bytes())
    model.check(cfg['origin_case']==CASE and cfg['origin_run']==47024586442,'The selected rules belong to another physical origin')
    choices=a.select.split(',') if a.select else cfg['initial']
    known={r['id']:r for r in cfg['rules']}
    model.check(len(known)==len(cfg['rules']) and len(set(choices))==len(choices) and all(k in known for k in choices) and
                (a.correct_rule is None or a.correct_rule in choices),'Invalid rule selection')
    selected=[known[k] for k in choices]
    x,d,parent,parent_result,summary,origin=read_parent(a)
    baseline=model.BASE/'results/contact_dense_seed_residual_4f20805d.json'
    planfile=model.BASE/'parameters/contact_phase_halfstep_plan_4f20805d.json'
    model.check(model.sha(baseline)==REFERENCE_RECEIPT_SHA256 and model.sha(planfile)==SOURCE_PLAN_SHA256,'Frozen F5 source differs')
    plan=json.loads(planfile.read_bytes())
    for folder,required in ((model.HERE,plan['script_sha256']),(model.HERE.parents[1]/'scripts',plan['upstream_geometry_imports_sha256']),
                            (a.cache,plan['input_sha256'])):
        for name,want in required.items():
            model.check(model.sha(folder/name)==want,'Original common-grid source or geometry differs: '+name)
    for key,name in (('source_space_driver_sha256','contact_phase_source_subspace_stream_4f20805d.py'),
                     ('analytic_candidate_driver_sha256','contact_phase_analytic_source_4f20805d.py'),
                     ('packed_cap_helper_sha256','contact_phase_cap_spectrum_4f20805d.py')):
        model.check(summary[key]==model.sha(model.HERE/name),'The parent source trial basis differs: '+name)
    with tempfile.TemporaryDirectory() as t:
        p,_,_,_,frozen=model.unpack_parent(SimpleNamespace(cache=a.cache,archive=a.f5_archive),plan,Path(t))
    model.check(frozen==summary['source_artifact'] and summary['script_sha256']==model.sha(model.HERE/'contact_dense_space_correction_4f20805d.py'),
                'The original saved F5 fixture or two-space driver differs')
    old=model.FreeShell(a.cache,8,64,6,4,.6,angles=model.phase_angles(5.),grid_dir=a.grid_dir)
    sp=AnalyticCapSpectrum(model.Q151Geometry.from_cache(a.cache),model.components)
    old._geom=sp.geometry
    model.save(a.out/'source.json',dict(stage='authentic_physical_parent_loaded',origin=origin,
               original_source=frozen,physical_equilibrium_solves=0))
    en=None
    if a.space=='rich':
        compact,_=model.fit_factor(old,sp)
        n=len(old.basis.extra)
        en=model.Completion(compact[:,:n],compact[:,n:],sp,24,plan['relative_tolerance'])
        model.check(en.r==89,'Expected all 89 material source directions')
    dummy=SimpleNamespace(r=0,modes=np.empty((sp.ncol,0)))
    active=en if en is not None else dummy
    if a.space=='rich':
        base,sh,H,A=back.make_shells(a,old,sp,active)
    else:
        H,A,refid=back.reference_blocks(old,sp,dummy,256,a.reference_cache)
        base=back.build_shell(a,old,sp)
        base.operator_cache=a.operator_cache
        base.reference_stiffness=lambda:H
        back.cache_upper_controls(base,A)
        base.compact_reference_identity=refid
        sh=base
    cp=back.DynamicContact(old,base,sp,active,p)
    ex=model.Experiment(sh,cp,p)
    carried=portable_state(a,origin,d)
    if carried is not None:
        x=expressed_field(x,carried['origin_source_fourier'],carried['metadata']['source_modes_sha256'],sp,en)
    origin_rho=np.empty(0) if en is None else en.modes[:,:en.r]@x[201:]
    W=ex.W
    normal=A/np.linalg.norm(A,axis=1)[:,None]
    model.check(W.shape==(len(x),len(x)-6) and np.linalg.matrix_rank(W)==len(x)-6,'Wrong allowed tangent')
    ue,g=sh.energy_gradient(x)
    ce,gc,gd,torque,common_stats=cp.value(x,np.deg2rad(30.),d,p.penalty)
    native=sh.strains(x)
    checks={}
    for k,v in (('total_potential_J',(ue+ce)/1000),('contact_J',ce/1000),('drive_torque_Nm',torque/1000),
                ('membrane_J',native['membrane_J']),('bending_J',native['bending_J']),('surface_abs',native['surface_abs'])):
        same_number(v,parent[k],2.e-7,2.e-10,k);checks[k]=float(v)
    for key in ('mid_min','mid_max','exterior_min','exterior_max','interior_min','interior_max'):
        same_number(native[key],parent[key],2.e-7,2.e-10,key)
    same_number(-gd,[f['outward_center_force_N'] for f in parent['fingers']],2.e-7,2.e-8,'per-finger force')
    ginf=float(max(abs(W.T@(g+gc))))
    checks['projected_inf']=ginf
    model.check(ginf<=p.gtol if parent['stationary'] else np.isclose(ginf,parent['grad_inf_scaled'],rtol=1.e-4,atol=2.e-7),
                'Returned physical state differs in allowed first variation')
    model.check(ex.pose_branch(x,False)['proper_pose'] and max(abs(normal@x))<1.e-7,'Returned physical pose differs')
    same_number(sh.natural_observables+sh.observables@x,[parent['projected_C_mm'],parent['projected_S_mm']],2.e-7,2.e-8,'original C and S')
    original_contact=dict(bulk_angular=256,waist_radial=p.contact_radial,waist_angular=p.contact_angular,penalty=p.penalty)
    source_modes=None if en is None else model.rawsha(en.modes[:,:en.r])
    contract=dict(geometry=plan['input_sha256'],original_trial_degree=[6,4],space=a.space,
                  upper_pose='original common 8x256 top patch fixed mean position and orientation',upper_allowed_count=len(x)-6,qmax=float(min(model.L,np.ceil(.30*8/model.L)*model.L/8)),
                  contact_radial=p.contact_radial,contact_angular=p.contact_angular,penalty=p.penalty,
                  theta_deg=30.,physical_sources={name:model.sha(model.HERE/name) for name in SCRIPTS})
    result=dict(schema='q151-held-corrected-parent-rule-v1',stage='evaluating_rules',origin=origin,model_contract=contract,
                original_control_replay=checks,source_modes_sha256=source_modes,actual_upper_matrix_sha256=model.rawsha(A),
                parent_native_stationary=parent['stationary'],parent_curve_result_stage=parent_result['stage'],
                parent_mode_transfer=('original 201 material coefficients' if en is None else
                    'Original archive stores 290 coefficients without their Fourier mode matrix. First import reconstructs the signed recipe and checks the native physical response. Continued files also store the origin and current 128 packed physical source amplitudes.'),
                integration_rule_file_sha256=model.sha(a.rules),rules={},physical_solves=0,all_angles_certified=False)
    previous=parent_result.get('independent_shell',{})
    if previous.get('outputs'):
        out=previous['outputs']
        def strict(a,b):
            left={k:a[k] for k in ('membrane_J','bending_J','shell_J')}
            right={k:b[k] for k in left}
            for key,v in a['extrema'].items():
                left[key]=v['strain'];right[key]=b['extrema'][key]['strain']
            for region,vals in a['regional_strains'].items():
                for key,v in vals.items():
                    label=region+'/'+key
                    left[label]=v;right[label]=b['regional_strains'][region][key]
            return {k:model.fine_change(v,right[k]) for k,v in left.items()}
        result['existing_fixed_field_axes']=dict(radial_24_48_at_256=strict(out[1],out[2]),
                        angular_256_512_at_48=strict(out[2],out[3]),
                        contact=parent_result.get('independent_contact_axis_comparisons'))
    if a.backend_receipt is not None:
        model.check(model.sha(a.backend_receipt)==a.backend_sha,'Compact software receipt digest differs')
        cert=json.loads(a.backend_receipt.read_bytes())
        model.check(cert['passes_equivalence_checks'] is True and cert['physical_states_optimized']==0 and
                    cert['actual_W_ranks']==[195,284] and cert['source']==frozen and cert['index']==3 and
                    cert['reference_result_sha256']==REFERENCE_RECEIPT_SHA256 and
                    all(cert['scripts_sha256'][n]==model.sha(model.HERE/n) for n in
                        ('contact_compact_backend_4f20805d.py','contact_compact_backend_check_4f20805d.py','contact_compact_mapped_4f20805d.py')),
                    'The reported software equivalence does not apply to this backend')
        result['published_backend_receipt_sha256']=a.backend_sha
    else:
        actual=full_reference(old,sp,active,[(x,np.deg2rad(30.),d,np.eye(3),np.zeros(3))],p,256)[0]
        greference=actual['shell_gradient']+actual['contact_gradient']
        same_number(ue+ce,sum(actual['shell_energy'])+actual['contact_energy'],2.e-7,2.e-7,'independent total potential N mm')
        for label,left,right in (('physical',g+gc,greference),('allowed',W.T@(g+gc),W.T@greference)):
            difference=np.linalg.norm(left-right)
            model.check(difference<1.e-7*np.linalg.norm(right) or np.max(abs(left-right))<1.e-8,
                        'Independent '+label+' gradient differs at the actual parent')
        same_number(gd,actual['gd'],1.e-7,1.e-8,'independent finger gradient')
        same_number(torque,actual['lab_moment'][2],1.e-7,1.e-7,'independent drive torque')
        model.check([v['active_nodes'] for v in common_stats['fingers']]==[v['active_nodes'] for v in actual['stats']['fingers']],
                    'Original and compact contact active quadrature counts differ')
        result['inline_parent_operator_check']=dict(source='all-node original Band and explicit Cartesian matrices',
                    projected_difference_inf=float(max(abs(W.T@(g+gc-greference)))))
    if carried is not None:
        model.check(carried['metadata']['model_contract']==contract,'The fine continuation model contract differs')
        x=expressed_field(carried['x'],carried['source_fourier'],carried['metadata']['source_modes_sha256'],sp,en)
    model.check(ex.pose_branch(x,False)['proper_pose'] and max(abs(normal@x))<1.e-7,'Continued Fourier field violates the frozen upper control')
    # A continuation may change exactly one contact axis at fixed shell rule.
    # All upper controls and the whitening chart continue to come from the original 8x256 shell.
    incoming=original_contact if carried is None else carried['metadata']['active_contact']
    model.check(set(incoming)==set(original_contact),'Invalid continued contact-rule metadata')
    target=incoming.copy()
    for prop in target:
        requested=getattr(a,prop,None)
        if requested is not None:
            target[prop]=requested
    if target!=incoming:
        model.check(carried is not None and len(selected)==1 and selected[0]==carried['metadata']['rule'],
                    'Contact refinement requires a signed previous field at the identical shell rule')
        before=carried['metadata']['observed']
        model.check(before['proper_pose'] and before['normalized_constraint_residual']<1.e-7 and before['projected_inf']<=p.gtol,
                    'Stationarize the physical predecessor before changing its contact axis')
    if target!=original_contact:
        contact_base=base if target['bulk_angular']==256 else back.build_shell(
            SimpleNamespace(nt=target['bulk_angular'],operator_cache=a.operator_cache),old,sp)
        contact_base=copy(contact_base)
        contact_base.operator_cache=a.operator_cache/('contact-r%d-t%d'%(target['waist_radial'],target['waist_angular']))
        p=copy(p)
        p.contact_radial=target['waist_radial'];p.contact_angular=target['waist_angular'];p.penalty=target['penalty']
        cp=back.DynamicContact(old,contact_base,sp,active,p)
        ex.contact=cp
    result.update(incoming_contact=incoming,active_contact=target,
                  input_checkpoint_sha256=a.from_sha if carried is not None else None)
    x_start=x.copy()
    model.save(a.out/'result.json',result)
    def geom(row,z):
        C,S=sh.natural_observables+sh.observables@z
        row.update(x_sha256=model.rawsha(z),normalized_constraint_residual=float(max(abs(normal@z))),
                   projected_C_mm=float(C),projected_S_mm=float(S),projected_amplitude_ratio=float(np.hypot(C,S)/abs(sh.natural_C)),
                   **ex.pose_branch(z,False))
        return row
    for r in selected:
        guard()
        rid=r['id']
        shell=StreamedShell(old,sp,en,r['kind'],r['angular'],r.get('radial'),r.get('cap'),r['order'],
                            a.grid_dir,a.kernel_cache_mib if rid==a.correct_rule else 0,a.tile_rings,guard)
        try:
            entry=result['rules'][rid]=dict(rule=shell.rule,input_x_sha256=model.rawsha(x_start),
                                            actual_block_calibration=shell.check_actual_field(x_start))
            _,_,first=objective(shell,cp,x_start,d,p,W)
            entry['initial']=geom(first,x_start)
            model.save(a.out/'result.json',result)
            if rid!=a.correct_rule:
                continue
            zbest=x_start.copy()
            state=entry['initial']
            reps=0
            def save_accepted(z,info):
                return save_state(a.out,z,d,en,origin_rho,dict(origin=origin,model_contract=contract,rule=r,
                    source_modes_sha256=source_modes,active_contact=target,observed=info,restart=reps))
            entry['latest_accepted']=save_accepted(zbest,state)
            for reps in range(p.restarts+1):
                if state['projected_inf']<=p.gtol:
                    break
                if reps==0:
                    result['physical_solves']+=1
                origin_x=zbest.copy()
                last={}
                def fg(z):
                    y=origin_x+W@z
                    val,g,info=objective(shell,cp,y,d,p,W)
                    last.update(z=z.copy(),y=y,info=info)
                    return val,g
                def accepted(z):
                    if not last or not np.array_equal(last['z'],z):
                        fg(z)
                    obs=geom(last['info'].copy(),last['y'])
                    entry['latest_accepted']=save_accepted(last['y'],obs)
                ans=minimize(fg,np.zeros(W.shape[1]),jac=True,method='L-BFGS-B',callback=accepted,
                    options=dict(maxiter=p.maxiter,maxcor=24,maxls=40,gtol=p.gtol/4,ftol=2.e-15))
                zbest=origin_x+W@ans.x
                _,_,obs=objective(shell,cp,zbest,d,p,W)
                state=geom(obs,zbest)
                entry['latest_accepted']=save_accepted(zbest,state)
                entry.setdefault('optimizer_exits',[]).append(dict(iterations=int(ans.nit),message=str(ans.message)))
            valid=bool(state['projected_inf']<=p.gtol and state['proper_pose'] and state['normalized_constraint_residual']<1.e-7)
            entry.update(final=state,stationary_and_proper=valid)
            if carried is not None:
                prior=carried['metadata']['observed']
                def observables(f):
                    pairs={k:float(f[k]) for k in ('membrane_J','bending_J','shell_J','contact_J','total_potential_J',
                               'drive_torque_Nm','projected_C_mm','projected_S_mm','projected_amplitude_ratio')}
                    for k in ('finger_force_N','pressure_N','area_mm2','peak_overlap_mm'):
                        for j,value in enumerate(f[k]):
                            pairs[k+'_'+str(j)]=float(value)
                    pairs.update({'quadrature_'+k:v for k,v in f['quadrature_strain_extrema'].items()})
                    return pairs
                left=observables(prior);right=observables(state)
                entry['physical_predecessor_comparison']=dict(predecessor_rule=carried['metadata']['rule'],predecessor_contact=incoming,
                    same_physical_coefficients=model.rawsha(zbest)==model.rawsha(carried['x']),
                    predecessor_stationary_and_proper=bool(prior['projected_inf']<=p.gtol and prior['proper_pose'] and
                                                          prior['normalized_constraint_residual']<1.e-7),
                    current_stationary_and_proper=valid,changes={k:model.fine_change(v,right[k]) for k,v in left.items()},
                    interpretation='Differences use the current fine absolute denominator; a zero denominator has no relative result. The six quadrature-node extrema do not replace the independent boundary and hotspot readback.')
            model.save(a.out/'result.json',result)
            if valid and model.rawsha(zbest)!=origin['x_sha256']:
                # Corrected coefficients describe a new field. Re-read its actual material surfaces.
                fixed=model.fixed_reader(sh,old,sp,en,zbest)
                _,_,_,_,stats=cp.value(zbest,np.deg2rad(30.),d,p.penalty)
                rows=[('loaded',0,dict(fingers=stats['fingers']),zbest,d)]
                fine_rule=r if r['kind']=='uniform' else dict(radial=48,angular=r['angular'])
                audit=model.audit_level(fixed,rows,fine_rule['radial'],fine_rule['angular'],4,False,2,2)
                entry['corrected_uniform_hotspot_readback']=dict(rule=audit[0],fields=audit[1][0])
                model.save(a.out/'result.json',result)
            if a.spectrum and valid:
                entry['full_constrained_spectrum']=spectrum(shell,cp,ex,zbest,d,p,state,guard,a.analytic_contact_tangent)
        finally:
            entry=result['rules'].setdefault(rid,{})
            entry.update(full_rule_evaluations=shell.calls,full_rule_evaluation_seconds=shell.total_seconds,
                         tile_cache_bytes=shell.bytes,tile_cache_hits=shell.hits)
            model.save(a.out/'result.json',result)
            shell.close()
    result['stage']='complete'
    model.save(a.out/'result.json',result)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','parent-receipt','rules','operator-cache','reference-cache'):
        p.add_argument('--'+k,type=Path,required=True)
    source=p.add_mutually_exclusive_group(required=True)
    source.add_argument('--parent-archive',type=Path);source.add_argument('--parent-artifact-id',type=int)
    p.add_argument('--parent-receipt-sha',required=True);p.add_argument('--parent-zip-sha',required=True)
    p.add_argument('--space',choices=('old','rich'),required=True);p.add_argument('--f5-archive',type=Path)
    continuation=p.add_mutually_exclusive_group()
    continuation.add_argument('--from-state',type=Path);continuation.add_argument('--continuation-artifact-id',type=int)
    p.add_argument('--continuation-zip-sha');p.add_argument('--from-sha')
    p.add_argument('--backend-receipt',type=Path);p.add_argument('--backend-sha')
    p.add_argument('--select',help='Comma-separated rule IDs, in actual evaluation order; defaults to the three independent uniform axes')
    p.add_argument('--correct-rule');p.add_argument('--spectrum',action='store_true')
    p.add_argument('--analytic-contact-tangent',action='store_true',help='Assemble and calibrate the loaded unilateral contact tangent on this actual field')
    axis=p.add_mutually_exclusive_group()
    axis.add_argument('--bulk-angular',type=int,choices=(256,512))
    axis.add_argument('--waist-radial',type=int)
    axis.add_argument('--waist-angular',type=int)
    axis.add_argument('--penalty',type=float)
    p.add_argument('--minutes',type=float,default=250.);p.add_argument('--tile-rings',type=int,default=2)
    p.add_argument('--kernel-cache-mib',type=float,default=4096.)
    a=p.parse_args()
    if (bool(a.from_state or a.continuation_artifact_id)!=bool(a.from_sha) or
        bool(a.continuation_artifact_id)!=bool(a.continuation_zip_sha) or bool(a.backend_receipt)!=bool(a.backend_sha) or
        a.spectrum and not a.correct_rule or a.analytic_contact_tangent and not a.spectrum):
        p.error('A continuation or software receipt requires its matching SHA; a spectrum requires an actual correction rule')
    if not np.isfinite([a.minutes,a.kernel_cache_mib]).all() or a.minutes<=0 or a.kernel_cache_mib<0 or a.tile_rings<1:
        p.error('Invalid time or cache budget')
    supplied=[a.parent_receipt_sha,a.parent_zip_sha,a.from_sha,a.continuation_zip_sha,a.backend_sha]
    if (any(x is not None and (len(x)!=64 or any(c not in '0123456789abcdef' for c in x)) for x in supplied) or
        any(x is not None and x<=0 for x in (a.parent_artifact_id,a.continuation_artifact_id))):
        p.error('Invalid archive identifier or SHA256')
    if ((a.waist_radial is not None and a.waist_radial<1) or
        (a.waist_angular is not None and (a.waist_angular<256 or a.waist_angular%64)) or
        (a.penalty is not None and (not np.isfinite(a.penalty) or a.penalty<=0))):
        p.error('Invalid physical contact integration or penalty control')
    try:
        run(a)
    except TimeoutError as e:
        model.save(a.out/'incomplete.json',dict(status='time_budget',message=str(e)))


if __name__=='__main__':
    main()
