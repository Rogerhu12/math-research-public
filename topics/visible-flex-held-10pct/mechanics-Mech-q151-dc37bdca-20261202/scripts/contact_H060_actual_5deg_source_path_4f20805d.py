"""Continue the measured .6 mm fixed-gap path from its signed positive 5-degree predecessor."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[k]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw
from contact_source_path_inputs_4f20805d import anchor,K12_backup,native_fields
from contact_source_path_history_4f20805d import encoded,put
from contact_source_path_material_fields_4f20805d import MaterialHistory,RecordedMaterialRule,recover


def run(a):
    from contact_resume_4f20805d import freeze
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    check(digest(a.path_plan)==a.path_plan_sha256,'Path parameter SHA differs')
    handoff=json.loads(a.handoff.read_bytes())
    check(digest(a.handoff)==a.handoff_sha256 and digest(BASE/handoff['original_driver'])==handoff['original_driver_sha256']
          and a.path_plan_sha256==handoff['original_path_sha256'],'Different signed path handoff')
    for name,want in handoff['method_files'].items():check(digest(BASE/'scripts'/name)==want,'Different current continuation method '+name)
    plan=json.loads(a.path_plan.read_bytes());start=plan['anchor']
    alg=BASE/plan['algorithm_parameters']
    check(digest(alg)==plan['algorithm_sha256'],'Changed source continuation parameters')
    method=json.loads(alg.read_bytes())
    helper_match=True;helper_audit={}
    check(method['predictor']==dict(order=3,angular=256,cap_panels=16) and
          method['fine']==dict(order=5,angular=512,cap_panels=32)
          and method['stationarity']==2.e-5 and method['adjacent_relative_to_fine']==.02,
          'Unexpected source rule or physical acceptance')
    penalty_anchor=start['kind']=='registered-penalty-peak'
    registered=penalty_anchor or start['kind'] in ('registered-angular-peak','registered-radial-peak')
    loader='contact_source_path_measured_space_4f20805d.py'
    if registered:
        if penalty_anchor:
            from contact_source_path_measured_space_4f20805d import native_archive,operator_sources
            from contact_fixed_penalty_terminal_4f20805d import measured as endpoint
            loader='contact_fixed_penalty_terminal_4f20805d.py'
            check(plan['native_registration']==start['original_source'],'Different native seed archive')
        elif plan.get('registered_high_angular_terminal',False):
            from contact_source_higher_angular_terminal_4f20805d import endpoint,native_archive,operator_sources
            loader='contact_source_higher_angular_terminal_4f20805d.py'
        else:
            from contact_source_path_measured_space_4f20805d import endpoint,native_archive,operator_sources
        check(digest(endpoint.__code__.co_filename)==plan['source_loader_sha256'],'Different measured chart loader')
        native,nx,nd,native_id=native_archive(plan['native_registration'],a.grid_dir/'parent-archives')
        helper_audit,helper_match=operator_sources(plan['producer_operator_files'],start['source_sha'])
    else:
        native,nx,nd,native_id=native_fields(plan,a.grid_dir/'parent-archives')
    signed_terminal=registered or start['kind'] in ('K20-terminal-30','K16-terminal-80','K24-terminal-30','K20-terminal-80')
    if signed_terminal:
        from contact_held_signed_terminal_4f20805d import terminal,stability
        if penalty_anchor:
            v=endpoint(start,a.grid_dir/'parent-archives')
            roles=v['physics']['model']
            check(all(roles.get(name)==sha for name,sha in native['model_source_sha256'].items()) and
                  (v['control']['K'],v['control']['M'],v['control']['radial'],v['control']['angular'],v['control']['penalty'])==
                  (24,28,96,3072,256.) and (start['index'],start['direction'],start['h_mm'])==(6,'increasing',.6),
                  'Different measured 30-degree anchor, source coefficients, or fine-hand operator')
        elif registered:
            v=endpoint(start,native,native_id,a.grid_dir/'parent-archives')
        else:
            v=terminal(start,a.grid_dir/'parent-archives')
        x,d,initial,target,frame=v['x'],v['d'],v['final'],v['control'],v['frame']
        gs=frame['shell_gradient'];spectrum=dict(v['original_spectrum'])
        if v['refinement']:spectrum['same_discrete_field_refinement']=v['refinement']
        check(stability(spectrum,v['refinement']) in ('resolved_positive','resolved_positive_at_refined_same_field_probes',
              'resolved_positive_by_same_field_common_lower_bound'),'Signed path anchor has no resolved finite-model stability classification')
    else:
        x,d,initial,spectrum,target,frame,gs=anchor(start,a.grid_dir/'parent-archives')
    i0=start['index'];schedule=plan['indices']
    check(schedule==list(range(145)) and a.through_index in schedule,'Invalid signed chronology or requested prefix')
    indices=schedule[:a.through_index+1]
    start_mode=plan.get('sequence_start','registered_endpoint')
    check(start_mode in ('registered_endpoint','verified_natural_zero'), 'Unknown path start')
    previous_index=-1 if start_mode=='verified_natural_zero' else i0
    check(indices and len(set(indices))==len(indices) and all(0<=i<145 for i in [i0,*indices])
          and all(b==a0+1 for a0,b in zip([previous_index,*indices],indices))
          and np.deg2rad(native['states'][i0]['theta_deg'])==np.deg2rad(target['theta_deg']),
          'Expected forward continuation along the saved 0–360–0 sequence at the signed hand angle')
    reg=json.loads(DEFAULT.read_bytes());manifest=BASE/reg['frozen_model_manifest']
    check(digest(manifest)==reg['frozen_model_manifest_sha256'],'Wrong original model manifest')
    orig=json.loads(manifest.read_bytes())
    for name,h in orig['source_fields_sha256'].items():check(digest(a.cache/name)==h,'Different material geometry '+name)
    p=argparse.Namespace(**native['parameters']);check(p.gtol==2.e-5 and p.K==12 and p.M==8,'Wrong original material model')
    if a.resume_artifact_id==handoff['original_artifact_id']:
        official=BASE/handoff['original_receipt'];check(digest(official)==handoff['original_receipt_sha256'],'Different #72 receipt')
        previous=json.loads(official.read_bytes())
        check(previous['source_sha']==handoff['original_source_sha'] and previous['solver_step']=='failure'
              and previous['script_sha256']==handoff['original_driver_sha256'] and a.resume_zip_sha256==handoff['original_zip_sha256']
              and a.resume_pointer_sha256==previous['outputs']['source_path_progress.json']['sha256'],'Different received path data')
    else:
        check(a.resume_artifact_id and a.continued_receipt and digest(a.continued_receipt)==a.continued_receipt_sha256,'Expected signed subsequent path receipt')
        prev=json.loads(a.continued_receipt.read_bytes())
        check(prev['script_sha256']==digest(__file__) and prev['outputs']['source_path_progress.json']['sha256']==a.resume_pointer_sha256
              and prev['job']['args'][prev['job']['args'].index('--handoff-sha256')+1]==a.handoff_sha256,'Different resumed producer or lineage')
    if a.resume_artifact_id:
        recover(a.out,a.grid_dir,a.resume_artifact_id,a.resume_zip_sha256,a.resume_pointer_sha256)
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('Saved accepted candidates and path nodes are resumable')
    receipt=dict(schema='q151-loaded-source-path-mixed-predictor-v1',plan_sha256=a.path_plan_sha256,algorithm_sha256=digest(alg),
                 source_anchor=start,native=native_id,native_seed_angle_deg=native['states'][i0]['theta_deg'],
                 registered_operator_angle_deg=target['theta_deg'],producer_operator_source_check=helper_audit,stage='signed-inputs',completed=[],driver_sha256=digest(__file__))
    receipt['requested_last_native_index']=a.through_index
    receipt['continuation_numerics']=dict(current_sha256=digest(__file__),method_files=handoff['method_files'],
       inherited_numeric_operator_sha256=handoff['original_driver_sha256'],
       meaning='The original operator fingerprint identifies the unchanged held physics and signed states; new chronological selection and descent methods are registered here.')
    receipt['full_schedule']=dict(first=0,last=144,turnaround_index=72)
    prefix_rows={}
    def flush():
        put(a.out/'source_path_summary.json',encoded(receipt))
        put(a.out/'source_prefix_small.json',encoded(dict(
            run_plan_sha256=a.path_plan_sha256,driver_sha256=receipt['driver_sha256'],stage=receipt['stage'],
            requested_last_index=a.through_index,signed_30_degree_sha256=start['endpoint_sha256'],
            physical_model_sha256=receipt.get('physical_model_sha256'),rows=list(prefix_rows.values()),
            unresolved_index=receipt.get('unresolved_index'))))
    flush()
    with tempfile.TemporaryDirectory(prefix='q151-source-path-') as td:
        before=[Path(k).stem for k in native['model_source_sha256'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),orig);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell,Isometry
        from q151_geometry import Q151Geometry
        from q151_ritz import D,L
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_F15_nested_ritz_4f20805d import coordinate_indices,nested_tangent,embed
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import ShellRule,certificate
        from contact_source_material_tangent_reuse_4f20805d import MaterialTangentCache,PathControl
        from contact_stable_chronological_source_select_4f20805d import advance,physical_label,POSITIVE
        from contact_source_path_measured_reads_4f20805d import audit
        modules=loaded_sources(frozen,native['model_source_sha256'],(Contact,Experiment,FreeShell,Q151Geometry),before)
        check(modules['actual_files_match_signed'],'Unexpected actual imported mechanics modules')
        geo=Q151Geometry.from_cache(a.cache)
        def make(k,m=8):
            ob=FreeShell(a.cache,p.nr,p.nt,k,m,p.h,grid_dir=a.grid_dir);ob._geom=geo
            return ob
        sh12=make(12);ex12=Experiment(sh12,None,p)
        if signed_terminal:
            check(p.end=='free' and target['K'] in (16,20,24) and target['M'] in (8,12,16,20,24,28)
                  and v['physics']['geometry']==orig['source_fields_sha256'],'Wrong signed held chart or material surface')
            if not registered:
                check(p.h==.6 and p.gap=='fixed' and target['M']==8,'Wrong historical terminal schema')
            for basename,h in v['physics']['model'].items():
                check(digest(frozen/basename)==h,'Different actual source coefficient implementation '+basename)
            original_parameters=v['physics']['parameters']
            check(all(native['parameters'][k]==original_parameters[k] for k in
                  ('h','K','M','nr','nt','radius','finger_stiffness','gtol','gap','end','hessian_step')),
                  'Native seed archive and signed terminal use different material or fixture controls')
            sh=make(target['K'],target['M']);W=frame['W']
            direct_metric=registered and helper_match
            if direct_metric:
                # The signed H0 fixes these coordinate scales. The nonlinear shell potential and its loaded tangent
                # still use the actual deformed geometry. Exact member hashes and all W/H0 row blocks were verified.
                sh._reference=frame['H0']
            H=sh.reference_stiffness()
            A=sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side>0))[:,None])
            from copy import copy
            ex=copy(ex12);ex.shell=sh;ex.W=ex.Wrel=W;ex.constraint_rows=frame['A'];ex.iso=Isometry(sh)
            check(W.shape==(sh.size,sh.size-6) and raw(W)==target['W_sha256'] and
                  raw(frame['A'])==target['A_sha256'],'Wrong signed held W or physical patch frame')
            same_h0=H is frame['H0'] or raw(H)==raw(frame['H0'])
            relative_h=0.;metric=0.
            if not same_h0:
                delta=H-frame['H0']
                relative_h=np.linalg.norm(delta)/np.linalg.norm(frame['H0'])
                metric=np.linalg.norm(W.T@delta@W,2)/max(1.,np.linalg.norm(W.T@frame['H0']@W,2))
                del delta
            check(max(np.linalg.norm(A-frame['A'],axis=1)/np.linalg.norm(frame['A'],axis=1))<2.e-10 and
                  relative_h<2.e-8 and metric<2.e-4,
                  'Rebuilt physical patch or Koiter metric differs from its saved arrays')
            replay_spectrum=helper_match and raw(A)==raw(frame['A']) and same_h0
            if registered:
                receipt['actual_signed_matrix_evidence']=v['spectrum_archive']
                assembly=v['material_assembly']
                selected_method=('grouped' if plan.get('use_registered_grouped_tangent',False) else
                                 'shoulder-moment' if plan.get('use_registered_shoulder_moments',False) else 'original')
                if assembly!=selected_method:
                    # Same physical quadrature, different numerical contraction. Never declare an identical replay.
                    replay_spectrum=False
                receipt['source_anchor_material_contraction']=assembly
            from contact_F15_nested_ritz_4f20805d import audit_field
            count=len(sh12.basis.m)
            check(np.array_equal(sh.basis.m[:count],sh12.basis.m) and tuple(sh12.angles)==tuple(sh.angles) and
                  sh12.enrichment==sh.enrichment and len(sh.enrichment)==15,'Different signed F15 phase or harmonic ordering')
            coeff=np.arange(sh.basis.size).reshape(sh.basis.shape)
            kept=np.r_[coeff[:count,:sh12.K,:].ravel(),np.arange(sh.basis.size,sh.size)]
            check(len(kept)==sh12.size and len(np.unique(kept))==sh12.size,'Old material coefficients are missing or repeat')
            receipt['signed_native_trial_injection']=audit_field(sh12,sh,nx[i0],kept)
            rows=ex12.constraint_rows
            check(np.max(np.linalg.norm(A[:,kept]-rows,axis=1)/np.linalg.norm(rows,axis=1))<2.e-10,
                  'Inclusion changed the physical upper-patch constraint')
            receipt['signed_pose_replay']=dict(native_rows_on_embedding_max_relative=float(np.max(np.linalg.norm(A[:,kept]-rows,axis=1)/np.linalg.norm(rows,axis=1))),
                 rebuilt_A_sha256=raw(A),used_A_sha256=raw(frame['A']),used_H0_sha256=raw(H),signed_H0_sha256=raw(frame['H0']),
                 native_reference_source='registered signed physical matrix' if direct_metric else 'reconstructed from natural shell',
                 allowed_reference_metric_change=float(metric))
            A=frame['A']
            def native_embedded(vv):return embed(vv,sh.size,kept)
        elif target['K']==12:
            sh,ex=sh12,ex12;A,W,H=ex.constraint_rows,frame['W'],sh.reference_stiffness()
            rows=np.linalg.norm(A-frame['A'],axis=1)/np.linalg.norm(frame['A'],axis=1)
            dw=W.T@(H-frame['H0'])@W
            metric=float(np.linalg.norm(dw,2)/max(1.,np.linalg.norm(W.T@frame['H0']@W,2)))
            dis=float(np.linalg.norm(H-frame['H0'])/np.linalg.norm(frame['H0']))
            check(max(rows)<2.e-10 and metric<2.e-4 and dis<2.e-8 and raw(W)==target['W_sha256'],
                  'Original upper control or complete natural reference metric differs')
            replay_spectrum=raw(A)==target['A_sha256'] and raw(H)==raw(frame['H0'])
            def native_embedded(v):return v.copy()
        elif target['K']==16:
            ref=K12_backup(a.grid_dir/'parent-archives')
            # This signed source presently exists for the H060 fixed/free fixture.
            check(p.h==.6 and p.end=='free' and p.gap=='fixed','Different signed K12-to-K16 space')
            sh=make(16);ex=Experiment(sh,None,p)
            kept,added=coordinate_indices(sh12,sh)
            A=ex.constraint_rows
            W,rec=nested_tangent(sh12,sh,ref['A'],ref['W'],A,kept,added)
            check(raw(A)==target['A_sha256'] and raw(W)==target['W_sha256'],'Exact signed K16 pose or complete tangent differs')
            replay_spectrum=True
            def native_embedded(v):return embed(v,sh.size,kept)
        else:raise ValueError('No signed source path anchor is registered on this displacement space')
        ex.W=W
        ex.source_face_grid=tuple(v['face_grid']) if registered else (48,512)
        if signed_terminal:ex.Wrel=W
        p.contact_radial=target['radial'];p.contact_angular=target['angular'];p.penalty=target['penalty']
        cp=Contact(sh,p.contact_radial,p.contact_angular,p.radius);ex.contact=cp
        # Two source quadratures coexist. Allocate from a single available disk budget.
        import shutil
        available=max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.)
        budget=min(available,a.kernel_cache_mib)
        def stream(lab,share):
            c=method[lab]
            return StreamedShell(sh,SimpleNamespace(geometry=geo),None,'source',c['angular'],None,c['cap_panels'],
                                 c['order'],a.grid_dir,share*budget,a.tile_rings,guard)
        low=RecordedMaterialRule(stream('predictor',.34),'g3t256')
        fine_stream=stream('fine',.66)
        if registered and plan.get('use_registered_grouped_tangent',False):
            from contact_grouped_material_tangent_4f20805d import GroupedMaterialTangent
            signed_sha=v['grouped_code_sha256']
            check(v['material_assembly']=='grouped' and signed_sha and digest(GroupedMaterialTangent.tangent.__code__.co_filename)==signed_sha,
                  'Cannot reuse a differently assembled recorded spectrum')
            counters={'complete':0,'fallback':0}
            def grouped_event(ob):
                if ob['status']=='complete':counters['complete']+=1
                elif ob['status'].startswith('grouped tangent rejected'):counters['fallback']+=1
                receipt['grouped_material_assemblies']=dict(counters,last_event=ob,implementation_sha256=signed_sha);flush()
            fine_stream=GroupedMaterialTangent(fine_stream,grouped_event)
        if registered and plan.get('use_registered_shoulder_moments',False):
            from contact_material_shoulder_moments_4f20805d import ShoulderMomentTangent
            check(not plan.get('use_registered_grouped_tangent',False) and v['material_assembly']=='shoulder-moment'
                  and digest(ShoulderMomentTangent.tangent.__code__.co_filename)==v['shoulder_moment_sha256'],
                  'Different registered terminal material-moment implementation')
            counts={'complete':0,'fallback':0}
            def moments_event(e):
                if e['status']=='complete':counts['complete']+=1
                elif e['status'].startswith('shoulder moment tangent rejected'):counts['fallback']+=1
                receipt['shoulder_moment_assemblies']=dict(counts,last_event=e);flush()
            fine_stream=ShoulderMomentTangent(fine_stream,moments_event)
        high=RecordedMaterialRule(MaterialTangentCache(fine_stream),'g5t512')
        try:
            identity=dict(geometry=orig['source_fields_sha256'],model_sources=native['model_source_sha256'],h_mm=p.h,
                    path_implementation_sha256={name:digest(Path(__file__).parent/name) for name in (
                      Path(handoff['original_driver']).name,loader,'contact_source_path_measured_reads_4f20805d.py',
                      'contact_source_path_material_fields_4f20805d.py','contact_source_path_history_4f20805d.py',
                      'contact_source_face_axes_4f20805d.py','contact_source_path_select_4f20805d.py','contact_source_predict_correct_4f20805d.py',
                      'contact_source_material_tangent_reuse_4f20805d.py','contact_source_cycle_closure_4f20805d.py',
                      'contact_source_releases_measured_4f20805d.py','contact_source_release_measured_control_4f20805d.py',
                      'contact_released_pose_tangent_4f20805d.py')},
                    previous_equilibrium_direction_sha256=plan.get('previous_equilibrium_direction_sha256') if plan.get('use_previous_equilibrium_direction',False) else None,
                    measured_shoulder_moment_sha256=(v['shoulder_moment_sha256'] if registered and plan.get('use_registered_shoulder_moments',False) else None),
                    signed_grouped_material_sha256=(v['grouped_code_sha256'] if registered and plan.get('use_registered_grouped_tangent',False) else None),
                    source_assembly_blobs={k:vv['current'] for k,vv in helper_audit.items()},material=dict(E_MPa=1300.,nu=.38),native_nr=p.nr,native_nt=p.nt,K=target['K'],M=target['M'],
                    source_angles=list(sh.angles),frozen_W=raw(W),physical_A=raw(A),source_rule=high.stream.rule,
                    contact_grid=[p.contact_radial,p.contact_angular],weights=[raw(b.weights) for b in cp.bands],
                    short_axis_skin_width_mm=cp.short_axis_skin_width_mm,rest_centers=cp.rest_centers.tolist(),
                    waist_qmax=min(L,np.ceil(.30*p.nr/L)*L/p.nr),finger_radius=p.radius,
                    gap=p.gap,end=p.end,kp=p.penalty,finger_stiffness=p.finger_stiffness if p.gap=='compliant' else None)
            physical=hashlib.sha256(encoded(identity)).hexdigest()
            hs=MaterialHistory(a.out,physical,a.path_plan_sha256);hs.attach((low,high))
            receipt.update(stage='registered-target',physical_model_sha256=physical,operator=identity,
                           imported_modules=modules,initial_pose_sha_matches=raw(A)==target['A_sha256']);flush()
            control_class=PathControl
            if plan.get('use_previous_equilibrium_direction',False):
                from contact_source_previous_equilibrium_direction_4f20805d import PreviousEquilibriumDirection
                check(digest(PreviousEquilibriumDirection.solve_candidate.__code__.co_filename)==plan['previous_equilibrium_direction_sha256'],
                      'Different previous-field direction implementation')
                control_class=PreviousEquilibriumDirection
            def ctrl(deg):
                q=control_class(sh,ex,cp,W,p,float(np.deg2rad(deg)),physical)
                q.fine_material_rule=high
                q.refine_contact_switch=(p.gap=='fixed')
                return q
            point=ctrl(target['theta_deg'])
            if gs is not None and helper_match:
                fields={k:initial[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
                high.bind_signed(x,1000*initial['shell_J'],gs,fields)
            _,registered_gradient,start_eval=point.read(high,x,d)
            if signed_terminal:
                if not helper_match:
                    measured=high(x)[1]
                    check(np.allclose(measured,frame['shell_gradient'],rtol=2.e-8,atol=2.e-8),
                          'Actual fine-rule shell derivative changed after a producer helper change')
                _,gc,gd,_,_=cp.value(x,point.theta,d,p.penalty)
                if p.gap=='compliant':
                    check(np.allclose(gd,frame['contact_travel_gradient'],rtol=2.e-8,atol=2.e-8)
                          and np.allclose(registered_gradient[-2:],gd+p.finger_stiffness*d,rtol=2.e-8,atol=2.e-8),
                          'Signed moving-finger equilibrium or shell/finger ordering differs')
                check(np.allclose(gc,frame['contact_gradient'],rtol=2.e-8,atol=2.e-8) and
                      np.allclose(registered_gradient,frame['projected_total'],rtol=2.e-8,atol=2.e-8),
                      'Source terminal replay differs in the saved contact or full admissible gradient')

            for k in ('membrane_J','bending_J','shell_J','contact_J','total_potential_J','drive_torque_Nm','C_over_C0','amplitude_ratio'):
                check(np.isclose(start_eval[k],initial[k],atol=2.e-10,rtol=2.e-7),'Physical anchor replay differs '+k)
            check(point.allowed(start_eval) and np.allclose(start_eval['finger_N'],initial['finger_N'],rtol=2.e-7,atol=2.e-8)
                  and abs(start_eval['projected_inf']-initial['projected_inf'])<=max(5.e-9,.01*p.gtol),
                  'Signed equilibrium or its complete gradient changed')
            known={};signed_faces={};anchor_positive=False
            if registered and replay_spectrum:
                # A previous signed read covers only this very state and pad operator and its recorded surface grid.
                from contact_source_face_axes_4f20805d import REQUIRED
                fs=v['signed_read']
                if all(vals['items'][k]['within_two_percent'] for vals in fs['face_sampling'].values() for k in REQUIRED):
                    signed_faces[point.operator_identity+'-'+raw(x)+'-'+raw(d)]=fs
            if replay_spectrum:
                anchor_positive=physical_label(spectrum) in POSITIVE
                known[point.operator_identity,raw(x),raw(d)]=dict(classification=physical_label(spectrum),original_classification=spectrum['classification'],dimension=spectrum['dimension'],
                    source_anchor=start['receipt_sha256'],lambda_min=spectrum.get('same_discrete_field_refinement',{}).get('lower_bound',spectrum.get('active_side_lowest')),
                    tolerance=spectrum.get('tolerance'),x_sha256=raw(x),d_sha256=raw(d),operator_identity=point.operator_identity)
            elif start_mode=='registered_endpoint':
                current=certificate(point,high,x,d,known,guard)['spectrum'];label=physical_label(current)
                anchor_positive=label in POSITIVE
                receipt['recomputed_registered_anchor_spectrum']=current
                known[point.operator_identity,raw(x),raw(d)]=dict(classification=label,original_classification=current['classification'],
                    dimension=current['dimension'],lambda_min=current.get('same_discrete_field_refinement',{}).get('lower_bound',current['active_side_lowest']),tolerance=current['tolerance'],
                    x_sha256=raw(x),d_sha256=raw(d),operator_identity=point.operator_identity)
            actual=dict(actual=start_eval,theta_deg=target['theta_deg'],endpoint='archived:'+start['endpoint_sha256'],
                        sampled_stationary_chain_from_declared_anchor=True,sampled_positive_chain_from_declared_anchor=anchor_positive)
            signed_x=x.copy();signed_d=d.copy();signed_load=dict(start_eval)
            if start_mode=='verified_natural_zero':
                # This path genuinely starts from the original relaxed model at zero rotation.
                # The signed nonzero-angle parent fixes this model and is an independently saved comparison point.
                x=np.zeros_like(signed_x);d=np.zeros_like(signed_d)
                zero=ctrl(0.);start_eval=zero.read(high,x,d)[2]
                check(zero.allowed(start_eval) and abs(start_eval['total_potential_J'])<=2.e-12 and
                      max(abs(np.asarray(start_eval['finger_N'])))<=2.e-8 and native['states'][0]['theta_deg']==0.,
                      'Natural zero-angle source state is not force-free and independently stationary')
                actual=dict(actual=start_eval,theta_deg=0.,endpoint='natural:'+raw(x)+':'+raw(d),
                            sampled_stationary_chain_from_declared_anchor=True,
                            sampled_positive_chain_from_declared_anchor=True)
                receipt['natural_zero']=dict(actual=start_eval,physical_model=physical,role='Directly checked starting coefficients; stability is computed at node zero.')
            receipt['anchor_replay']=dict(physical=signed_load,source_shell_traversals=high.traversals,
                  spectrum_eligible_for_exact_replay=replay_spectrum,claimed_historical_spectrum=spectrum)
            flush()
            # Restore per-candidate completed spectra from the immutable partial archive.
            for item in hs.doc['candidates'].values():
                if not item['completed']:continue
                entry=json.loads(hs.bytes(item['entry']))
                sp=entry.get('spectrum',{});proof=sp.get('spectrum',sp.get('previous'))
                if proof and entry.get('actual',{}).get('projected_inf',1.)<=p.gtol:
                    key=item['operator_identity'],item['x_sha256'],item['d_sha256']
                    known[key]=dict(classification=physical_label(proof),original_classification=proof['classification'],dimension=proof['dimension'],retained_entry=item['entry'],
                                    lambda_min=proof.get('same_discrete_field_refinement',{}).get('lower_bound',proof.get('active_side_lowest',proof.get('lambda_min'))),
                                    tolerance=proof.get('tolerance'),x_sha256=key[1],d_sha256=key[2],operator_identity=key[0])
            if a.resume_artifact_id==handoff['original_artifact_id']:
                past=hs.candidates(1)['source_predecessor']
                sr=hs.doc['candidates']['1/source_predecessor']
                check(sr['state']==handoff['positive_5deg_state'] and sr['entry']==handoff['positive_5deg_entry'] and
                      past[2]['completed'] and past[2]['entry']['spectrum']['spectrum']['classification']=='resolved_positive'
                      and past[2]['entry']['actual']['projected_inf']<=2.e-5,'The original actual 5-degree candidate is missing')
            for i in indices:
                guard()
                if str(i) in hs.doc['nodes']:
                    x,d,actual=hs.restore(i)
                else:
                    row=native['states'][i];ang=row['theta_deg']
                    flags=[]
                    if i in (schedule[0],schedule[-1]) or i in plan['comparison_indices']:
                        flags.append('predeclared control comparison')
                    if i in (0,72,144):flags.append('original cycle start, turnaround or closure')
                    nominal=5*min(i,144-i)
                    check(abs(ang-nominal)<=4*np.spacing(max(1.,abs(ang),abs(nominal))),
                          'Native chronology does not match the declared five-degree sweep')
                    if nominal in method['both_candidates_at_original_H060_fixed_free_angles'] and p.h==.6 and p.gap=='fixed' and p.end=='free':
                        flags.append('original same-angle outward/return discrepancy')
                    if not row['stability_check'].get('converged',False):flags.append('original unresolved spectrum')
                    origin=dict(index=i,theta_deg=ang,direction=row['direction'],raw_x_sha256=raw(nx[i]),
                                raw_d_sha256=raw(nd[i]),archive=native_id['zip'])
                    new_control=ctrl(ang)
                    from contact_K24_fine_held_descent_4f20805d import correct
                    def direct(predictor,fine,xx,dd,save_step,check_time):
                        first=new_control.read(fine,xx,dd);events=[]
                        zz,dz,yes=correct(new_control,fine,xx,dd,first,save_step,events.append,check_time)
                        same=new_control.read(predictor,zz,dz)[2]
                        from contact_source_predict_correct_4f20805d import source_comparison
                        return zz,dz,dict(final_fine=yes[2],initial_fine=first[2],events=events,
                              optimizer_sha256=handoff['method_files']['contact_K24_fine_held_descent_4f20805d.py'],
                              mixed_same_final_field=dict(projected_inf=same['projected_inf'],projected_l2=same['projected_l2'],
                              proper_pose=same['proper_pose'],stationary=new_control.allowed(same),physics=source_comparison(same,yes[2])))
                    new_control.solve_candidate=direct
                    x,d,record=advance(new_control,low,high,(x,d,actual),(native_embedded(nx[i]),nd[i],origin),
                                     ang,i,flags,known,hs.record,guard,hs.candidates(i),hs.finish)
                    if not record['stationary_on_fine_rule']:
                        put(a.out/('source_unresolved_'+str(i).zfill(3)+'.json'),encoded(record))
                        receipt.update(stage='unresolved-fine-stationarity',unresolved_index=i,
                           last_actual=record['actual'],retry_source='retained final iterates from both actual candidates');flush();return 2
                    if i==i0 and start_mode=='verified_natural_zero':
                        from contact_F15_ritz_source_correct_4f20805d import compare_values
                        record['same_index_archive_anchor']=dict(archived_x=raw(signed_x),selected_x=raw(x),
                               archived_fingers=raw(signed_d),selected_fingers=raw(d),registered_receipt=start['receipt_sha256'],
                               observables=compare_values(signed_load,record['actual']),
                               shell_coefficient_distance_l2=float(np.linalg.norm(x-signed_x)),
                               finger_distance_mm=float(np.linalg.norm(d-signed_d)))
                    actual=hs.node(record)
                obs=actual['actual']
                prefix_rows[i]=dict(index=i,theta_deg=actual['theta_deg'],selected=actual['selected_seed'],
                    endpoint=actual['endpoint'],finger_N=obs['finger_N'],torque_Nm=obs['drive_torque_Nm'],
                    total_potential_J=obs['total_potential_J'],membrane_J=obs['membrane_J'],bending_J=obs['bending_J'],
                    c_over_c0=obs['C_over_C0'],amplitude_ratio=obs['amplitude_ratio'],projected_inf=obs['projected_inf'],
                    fine_stationary=actual['stationary_on_fine_rule'],fine_stable=actual['stable_on_fine_rule'],
                    source_predecessor_chain=actual['sampled_stationary_chain_from_declared_anchor'],
                    positive_predecessor_chain=actual['sampled_positive_chain_from_declared_anchor'])
                receipt['completed'].append(dict(index=i,theta_deg=actual['theta_deg'],endpoint=actual['endpoint'],
                          projected_inf=actual['actual']['projected_inf'],stationary=actual['stationary_on_fine_rule'],
                          stable=actual['stable_on_fine_rule'],selected=actual['selected_seed']))
                receipt['traversals']=dict(mixed=low.traversals,fine=high.traversals,mixed_cache_uses=low.hits,fine_cache_uses=high.hits,
                                           mixed_persisted_reads=low.persisted_reads,fine_persisted_reads=high.persisted_reads,
                                           fine_material_H=high.stream.summary())
                receipt['stage']='path-progress';flush()
                if not actual['stationary_on_fine_rule']:
                    receipt['stage']='unresolved-fine-stationarity';flush();return 2
            receipt['stage']='pointwise-physical-readback';flush()
            def probe(lab):
                c=method[lab]
                return ShellRule(stream(lab,0.),'g'+str(c['order'])+'t'+str(c['angular']))
            receipt['unique_independent_face_reads']=audit(hs,indices,sh,ex,cp,ctrl,native['states'],probe,guard,face_grid=ex.source_face_grid,known=signed_faces)
            work=[hs.restore(i)[2].get('selected_work',{}) for i in indices]
            receipt['discrete_segment_work']=dict(trapezoid_J=sum(y['trapezoidal_control_work_J'] for y in work),
                  delta_energy_J=actual['actual']['total_potential_J']-start_eval['total_potential_J'],
                  scope='Signed work on this sampled segment; candidate restarts and branch ambiguities remain in the node evidence.')
            first_complete=all(str(i) in hs.doc['nodes'] for i in range(145))
            def releases(measured_repeat=None):
                from contact_source_releases_measured_4f20805d import process
                receipt['stage']='actual releases from registered source fields';flush()
                info=process(hs,sh,ex,cp,p,physical,low,high,probe,guard,measured_repeat=measured_repeat)
                receipt['source_release_selection']=info['release_selection']
                receipt['identical_configuration_release_references']=info['identical_configuration_release_references']
                receipt['completed_source_releases']=sum(h['complete'] for h in info['states'])
                receipt['available_source_releases']=len(info['states'])
                receipt['source_release_cycle_final_extrema_known']=info['all_145_actual_loading_points_available']
                return all(h['complete'] for h in info['states'])
            release_complete=True
            if first_complete or plan.get('actual_source_releases',False):
                release_complete=releases()
                if not release_complete and not first_complete:
                    receipt['stage']='unresolved release';flush();return 2
            if first_complete:
                from contact_source_cycle_closure_4f20805d import repeat
                receipt['stage']='compare full source configurations and follow an open first period';flush()
                closure=repeat(hs,sh,cp,ctrl,low,high,known,native,nx,nd,native_embedded,native_id,guard)
                receipt['two_hand_cycle_closure']=closure
                if closure['stage']=='second cycle unresolved fine stationarity':
                    receipt['stage']=closure['stage'];flush();return 2
                if closure.get('last_actual_index',144)>144:
                    twice=native['states']+native['states'][1:]
                    receipt['unique_independent_face_reads']=audit(hs,list(range(145,closure['last_actual_index']+1)),sh,ex,cp,ctrl,twice,probe,guard,face_grid=ex.source_face_grid,known=signed_faces)
                    if release_complete:release_complete=releases(closure)
            if not release_complete:
                receipt['stage']='loaded continuation preserved, one or more release fields unresolved';flush();return 2
            receipt['fine_material_H']=high.stream.summary()
            receipt['stage']='complete' if first_complete else 'requested measured prefix complete';flush()
        finally:
            low.stream.close();high.stream.close()
    return 0


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('out','grid-dir','cache','path-plan'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--through-index',type=int,required=True)
    p.add_argument('--path-plan-sha256',required=True);p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--kernel-cache-mib',type=float,default=7600.);p.add_argument('--tile-rings',type=int,default=4)
    p.add_argument('--handoff',type=Path,required=True);p.add_argument('--handoff-sha256',required=True)
    p.add_argument('--continued-receipt',type=Path);p.add_argument('--continued-receipt-sha256')
    p.add_argument('--resume-artifact-id',type=int);p.add_argument('--resume-zip-sha256');p.add_argument('--resume-pointer-sha256')
    a=p.parse_args()
    if (min(a.minutes,a.tile_rings)<=0 or a.kernel_cache_mib<0 or not
            (bool(a.resume_artifact_id)==bool(a.resume_zip_sha256)==bool(a.resume_pointer_sha256))):
        p.error('Wrong continuation parameters')
    try:return run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True);frames=traceback.extract_tb(exc.__traceback__)
        put(a.out/'failure_small.json',encoded(dict(type=type(exc).__name__,message=str(exc)[:500],
                 stack=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name) for f in frames[-6:]])))
        raise


if __name__=='__main__':sys.exit(main())
