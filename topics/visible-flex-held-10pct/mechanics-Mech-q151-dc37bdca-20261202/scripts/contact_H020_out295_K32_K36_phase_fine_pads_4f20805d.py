"""Radially enrich the actual outgoing 295-degree direct-phase equilibrium on its measured finer moving pads."""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_measured_finer_pad_field_4f20805d import load_field
from contact_loaded_ritz_frame_4f20805d import target_frame
from contact_thin_fixed_peak_K16_K20_4f20805d import matched_peak_reads


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different measured compliant target')
    plan=json.loads(a.plan.read_bytes());parent=plan['anchor']
    from contact_H020_phase_K24_radial_chart_4f20805d import enrich_radial_chart as make_K24
    from contact_H020_phase_K28_radial_chart_4f20805d import enrich_radial_chart as make_K28
    from contact_H020_phase_K32_radial_chart_4f20805d import enrich_radial_chart as make_K32
    from contact_H020_phase_K36_radial_chart_4f20805d import enrich_radial_chart,complete_native_metric,restore_frame,added_work
    from contact_H020_phase_radial_chart_4f20805d import enrich_radial_chart as make_K20
    from contact_measured_finer_pad_field_4f20805d import reconstruct_shell
    from contact_source_path_inputs_4f20805d import archive,member
    for key,expected in plan['implementations'].items():
        check(digest(BASE/'scripts'/key)==expected,'Different registered physical implementation '+key)
    qfile=BASE/plan['source_K32_plan'];gfile=BASE/plan['geometry_plan']
    check(digest(qfile)==plan['source_K32_plan_sha256'] and digest(gfile)==plan['geometry_plan_sha256'],'Different phase or Ritz registration')
    source_plan=json.loads(qfile.read_bytes());geometry_plan=json.loads(gfile.read_bytes())
    k0,k1,m0,m1=32,36,8,8
    n0,n1,w0,w1,old_full,new_full=1659,1863,1653,1857,1655,1859
    check([plan['old_full_allowed'],plan['target_full_allowed'],plan['phase_columns']]==[1655,1859,27],
          'Different radial or phase coordinates')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    sm,unused,original,prior,phys,x,d,frame,_,_=load_field(plan,a.grid_dir/'measured-sources')
    frame['spring_gradient']=d.copy()  # The registered loader compared both raw spring gradients with these travels.
    old=sm['final']
    check(sm['parent']==source_plan['anchor'] and sm['parent']['producer_plan_sha256']==source_plan['source_K28_plan_sha256'] and
          sm['target_frame_identity']==plan['source_K32_frame'] and (sm['old_K'],sm['target_K'],sm['fixed_M'])== (28,32,8) and
          sm['fine_full_allowed']==1655 and sm['face_comparison_grid']==[48,512] and
          sm['spectrum_head']==parent['spectrum_head'] and sm['spectrum_head']['classification']=='resolved_positive' and all(row['stationary'] for row in sm['source_axes'].values()) and
          prior['parent_contract']['parent_contract'] and prior['source_parent_sha256']==source_plan['anchor']['summary_sha256'] and
          (prior['K'],prior['M'],prior['phase_columns'],prior['gap'],prior['end'])== (32,8,27,'compliant','free') and
          np.allclose(np.r_[frame['W'].T@(frame['shell_gradient']+frame['contact_gradient']),frame['contact_travel_gradient']+d],
                      frame['projected_total'],rtol=2e-7,atol=2e-8),'Different actual K32 phase equilibrium')
    signed=dict(parameters=phys,spectrum=sm['spectrum_head'],peak_coordinates=sm['current_peak_coordinates'],hand=sm['current_hand'],
                surface={k:v['fine'] for k,v in sm['face_adjacent'].items()},surface_axes=sm['face_sampling'])
    phys=signed['parameters'];cfg=json.loads(DEFAULT.read_bytes());f=BASE/cfg['frozen_model_manifest']
    check(digest(f)==cfg['frozen_model_manifest_sha256'],'Different original shell geometry declaration')
    manifest=json.loads(f.read_bytes());check(manifest['source_fields_sha256']==original['geometry'],'Different original geometry')
    for n,h in original['geometry'].items():check(digest(a.cache/n)==h,'Different material data '+n)
    receipt=dict(schema='q151-measured-direct-phase-and-two-moving-fingers-K32-K36-v1',stage='verified source parent',parent=parent,
            producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,
            old_spectrum=signed['spectrum'],old_full_allowed=old_full,fine_full_allowed=new_full,timing_s={})
    receipt.update(fixed_M=m0,old_K=k0,target_K=k1,retained_enrichment=27,physical_finger_travels=2)
    def flush():
        dest=a.out/'ritz_result.json';save(dest,receipt)
        omit=('source_modules','material_transfer','trace','spectrum','geometry','target_frame','higher_energy_mixed_candidate')
        small={k:v for k,v in receipt.items() if k not in omit}
        if 'target_frame' in receipt and 'terminal_arrays' not in receipt:small['target_frame']=receipt['target_frame']
        small['detailed_sha256']=digest(dest);save(a.out/'ritz_summary.json',small)
    flush()
    cutoff=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=cutoff:raise TimeoutError('Actual target frame and accepted shell and finger states are resumable')
    with tempfile.TemporaryDirectory(prefix='compliant-fine-pad-ritz-') as td:
        previous=[Path(k).stem for k in original['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment,Isometry
        from q151_geometry import Q151Geometry
        from q151_ritz import D,L
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_F15_nested_ritz_4f20805d import embed,audit_field,pose_inclusion,contact_inclusion
        from contact_F15_ritz_order_map_4f20805d import nested_tangent
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl
        from contact_H020_K36_phase_two_spring_newton_4f20805d import correct
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_held_grid_from_terminal_4f20805d import difference,finger_quantities
        from contact_held_peak_material_locations_4f20805d import read_locations
        from contact_held_finger_vector_4f20805d import optional_vectors
        check(digest(read_locations.__code__.co_filename)==plan['location_reader_sha256'],'Different pressure-location implementation')
        mods=loaded_sources(frozen,original['model'],(FreeShell,Contact,Experiment,Q151Geometry),previous)
        check(mods['actual_files_match_signed'],'Different active shell model');receipt['source_modules']=mods
        p=argparse.Namespace(**phys);theta=np.deg2rad(parent['theta_deg'])
        check((p.h,p.nr,p.nt,p.K,p.M,p.gap,p.end,p.finger_stiffness,p.radius,p.contact_radial,p.contact_angular,p.penalty,p.gtol)==
              (parent['h_mm'],16,128,12,8,'compliant','free',1.,10.,48,1536,128.,2.e-5),'Different actuator, material or physical control')
        check([prior[k] for k in ('contact_radial','contact_angular','penalty','finger_stiffness')]==[96,3072,128.,1.]
              and prior['source_rule']=='g5t512','Different actual finer-pad operator')
        p.contact_radial,p.contact_angular=96,3072
        spec=geometry_plan['anchor']
        rr,pack=archive(spec,a.grid_dir/'measured-sources')
        with pack as z:
            ps=json.loads(member(z,rr,'ritz_summary.json'))
            check(rr['outputs']['ritz_summary.json']['sha256']==spec['summary_sha256'] and
                  ps['stage']=='complete' and ps['target_allowed']==839,'Different source chart convention')
        old16,geom=reconstruct_shell(geometry_plan,ps,original,phys,{'H0':None},a.cache,a.grid_dir,guard)
        bulk20=FreeShell(a.cache,p.nr,p.nt,20,m1,p.h,grid_dir=a.grid_dir);bulk20._geom=old16._geom
        old20,old16map,_=make_K20(old16,bulk20)
        bulk24=FreeShell(a.cache,p.nr,p.nt,24,m1,p.h,grid_dir=a.grid_dir);bulk24._geom=old16._geom
        old24,old20map,_=make_K24(old20,bulk24)
        bulk28=FreeShell(a.cache,p.nr,p.nt,28,m1,p.h,grid_dir=a.grid_dir);bulk28._geom=old16._geom
        old28,old24map,_=make_K28(old24,bulk28)
        bulk32=FreeShell(a.cache,p.nr,p.nt,32,m1,p.h,grid_dir=a.grid_dir);bulk32._geom=old16._geom
        coarse,old28map,_=make_K32(old28,bulk32)
        coarse._reference=frame['H0']
        check(coarse.size==n0 and frame['W'].shape==(n0,w0) and
              len(old16map)==843 and len(old20map)==1047 and len(old24map)==1251 and len(old28map)==1455,'Different actual K32 phase frame')
        del bulk20,bulk24,bulk28,bulk32
        base=FreeShell(a.cache,p.nr,p.nt,k1,m1,p.h,grid_dir=a.grid_dir);base._geom=coarse._geom
        fine,kept,added=enrich_radial_chart(coarse,base)
        del base
        Acurrent=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side>0))[:,None])
        check(max(np.linalg.norm(Acurrent[:,kept]-frame['A'],axis=1)/np.linalg.norm(frame['A'],axis=1))<2.e-10,
              'The K36 six upper control rows do not reduce to the actual K32 frame')
        if a.resume_artifact_id:
            A,W,ref,partial,replay,inc,metric=restore_frame(a,parent,fine,kept,frame['W'],frame['H0'],Acurrent,guard,digest(__file__))
        else:
            metric=complete_native_metric(fine,frame['A'],frame['H0'],guard)
            W,inc=nested_tangent(coarse,fine,frame['A'],frame['W'],Acurrent,kept,added)
            A,W,ref,partial,replay=target_frame(a,parent,fine,kept,frame['W'],Acurrent,W,inc,preserve_arrays,digest(__file__))
        receipt['joined_native_reference']=metric
        def compare(a0,b):
            data=compare_values(a0,b)
            for key,lo,hi in [('finger_J',a0['finger_J'],b['finger_J']),
                 ('plus_travel_mm',a0['finger_travel_mm'][0],b['finger_travel_mm'][0]),
                 ('minus_travel_mm',a0['finger_travel_mm'][1],b['finger_travel_mm'][1])]:
                diff=abs(hi-lo);data[key]=dict(coarse=lo,fine=hi,absolute=diff,relative_to_fine=diff/abs(hi) if hi else None)
            return data
        A0,W0,H0=(frame[k] for k in ('A','W','H0'))
        coarse._reference=H0
        def use_original(rows):
            relative=np.linalg.norm(rows-A0,axis=1)/np.linalg.norm(A0,axis=1)
            check(rows.shape==A0.shape and max(relative)<2.e-10,'Different physical upper registration')
            return W0
        coarse.whitener=use_original
        try:ex0=Experiment(coarse,None,p)
        finally:del coarse.whitener
        da=max(np.linalg.norm(ex0.constraint_rows-A0,axis=1)/np.linalg.norm(A0,axis=1))
        dh=fine.reference_stiffness()[np.ix_(kept,kept)]-H0
        change=np.linalg.norm(W0.T@dh@W0,2)/max(1.,np.linalg.norm(W0.T@H0@W0,2))
        check(da<2.e-10 and np.linalg.norm(dh)<2.e-8*np.linalg.norm(H0) and change<2.e-4,
              'Original physical pose rows or natural stiffness differ')
        ex0.W=W0;ex0.constraint_rows=A0
        check(len(added)==204 and W.shape==(n1,w1) and W0.shape==(n0,w0) and
              np.array_equal(W[kept,:w0],W0) and not np.any(W[added,:w0]),'Wrong nested shell/frame ordering')
        receipt.update(inclusion=inc,target_frame=ref,target_frame_identity={k:v for k,v in ref.items() if k!='files'},
              retained_full_gradient_indices=dict(old_shell_half_open=[0,w0],old_plus_and_minus_fingers=[w1,w1+1]),
              material_waist_partition_source_units=float(min(L,np.ceil(.30*p.nr/L)*L/p.nr)),
              finger_stiffness_N_per_mm=p.finger_stiffness,
              parent_reference=dict(max_patch_row_relative=float(da),allowed_natural_H0_relative=float(change)))
        if replay:receipt['resumed_target_frame']=replay
        ex=copy(ex0);ex.shell=fine;ex.W=ex.Wrel=W;ex.constraint_rows=A
        cp=Contact(fine,p.contact_radial,p.contact_angular,p.radius);z0=embed(x,fine.size,kept)
        receipt['material_transfer']=dict(six_jet=audit_field(coarse,fine,x,kept),
                proper=pose_inclusion(coarse,fine,ex0,ex,x,z0,kept),fingers=contact_inclusion(coarse,fine,cp,x,z0,d,theta,p,kept))
        receipt['parent_material_locations']=read_locations(coarse,x,signed['peak_coordinates'],signed['hand']['fingers'],raw(x))
        ex.iso=Isometry(fine)
        old_hand=finger_quantities(dict(fingers=signed['hand']['fingers']),old['drive_torque_Nm']*1000,old['contact_J']*1000)
        del ex0,dh,H0
        contract=dict(parent_contract=prior,source_parent_sha256=parent['summary_sha256'],K=k1,M=m1,h_mm=p.h,
                A_sha256=raw(A),W_sha256=raw(W),theta_deg=parent['theta_deg'],source_rule='g5t512',phase_columns=27,phase_parent_summary=parent['summary_sha256'],
                contact_radial=p.contact_radial,contact_angular=p.contact_angular,penalty=p.penalty,finger_stiffness=p.finger_stiffness,
                gap=p.gap,end=p.end,producer_sha256=digest(__file__))
        identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        ctrl=LoadedControl(fine,ex,cp,W,p,theta,identity)
        from contact_held_private_tile_transport_4f20805d import attach
        receipt['fixed_material_caches']={}
        budget=a.kernel_cache_mib
        def rule(nt,order,cap,share):
            stream=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,0,a.tile_rings,guard)
            if share:
                receipt['fixed_material_caches'][f'g{order}t{nt}']=attach(stream,a.grid_dir,budget*share,
                    dict(geometry=original['geometry'],frame=raw(W),order=order,theta_nodes=nt),guard)
            return ShellRule(stream,f'g{order}t{nt}')
        high=rule(512,5,32,1.)
        def record(ev):
            with (a.out/'fine_correction_events.jsonl').open('a',encoding='utf-8') as log:
                log.write(json.dumps(ev,separators=(',',':'))+'\n')
        check(digest(correct.__code__.co_filename)==plan['descent_sha256'] and
              digest(ShoulderMomentTangent.tangent.__code__.co_filename)==plan['phase_moment_sha256'],
              'Different direct fine descent or 27-column material Hessian')
        high.stream=ShoulderMomentTangent(high.stream,record)
        def keep(z,travel,ob):
            ptr=snapshot(a.out,z,travel,parent,contract,ob['source_rule'],ob)
            grad=high(z)[1];meta=dict(state_sha256=ptr['state_sha256'],x_sha256=raw(z),d_sha256=raw(travel),
                  operator=ob['operator_identity'],raw_sha256=raw(grad))
            with tempfile.NamedTemporaryFile(dir=a.out,delete=False) as tmp:
                filename=Path(tmp.name);np.savez_compressed(tmp,metadata=json.dumps(meta,sort_keys=True),shell_gradient=grad)
                tmp.flush();os.fsync(tmp.fileno())
            filename.replace(a.out/'latest_accepted_shell_g.npz')
            receipt['last_field']={k:ptr[k] for k in ('file','state_sha256','x_sha256','d_sha256','rule')};flush();return ptr
        try:
            initfile=a.out/'target_embedded_source.npz'
            initial_payload=None
            if partial:
                with ZipFile(partial) as archive0:
                    if 'target_embedded_source.npz' in archive0.namelist():
                        initial_payload=archive0.read('target_embedded_source.npz')
            if initial_payload is None:
                initial_gs,work=added_work(high.stream,z0,kept,added,frame['shell_gradient'],old,guard)
                proof=dict(parent=parent['summary_sha256'],operator=ctrl.operator_identity,
                           x=raw(z0),d=raw(d),work=work)
                with tempfile.NamedTemporaryFile(dir=a.out,delete=False) as temp0:
                    tmp0=Path(temp0.name)
                    np.savez_compressed(temp0,gs=initial_gs,metadata=json.dumps(proof,sort_keys=True))
                    temp0.flush();os.fsync(temp0.fileno())
                tmp0.replace(initfile)
            else:
                with np.load(BytesIO(initial_payload),allow_pickle=False) as stored:
                    initial_gs=stored['gs'].copy();proof=json.loads(stored['metadata'].item())
                work=proof['work']
                check(proof['parent']==parent['summary_sha256'] and proof['operator']==ctrl.operator_identity and
                      proof['x']==raw(z0) and proof['d']==raw(d) and initial_gs.shape==z0.shape and
                      raw(initial_gs)==work['target_gradient'] and raw(frame['shell_gradient'])==work['old_shell_gradient'] and
                      np.array_equal(initial_gs[kept],frame['shell_gradient']),'Different saved initial material derivative')
                initfile.write_bytes(initial_payload)
            parts={k:old[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
            high.bind_signed(z0,1000.*old['shell_J'],initial_gs,parts)
            receipt['added_radial_material_work']=work
            here=ctrl.read(high,z0,d);initial=here[2];first=here
            check(len(here[1])==new_full and np.array_equal(initial['finger_travel_mm'],d),'Spring coordinates changed at inclusion')
            for k,v in compare(old,initial).items():
                check(v['absolute']<=2.e-11+2.e-8*abs(v['coarse']),'Zero extension changed '+k)
            _,gc,gd,_,_=cp.value(z0,theta,d,p.penalty);gs=high(z0)[1]
            retained=np.r_[here[1][:w0],here[1][-2:]]
            errors={}
            for key,fval,oldval in [('shell',gs[kept],frame['shell_gradient']),('contact',gc[kept],frame['contact_gradient']),
                    ('contact_travel',gd,frame['contact_travel_gradient']),('springs',d*p.finger_stiffness,frame['spring_gradient']),
                    ('old_shell_and_both_springs',retained,frame['projected_total'])]:
                err=float(np.max(abs(fval-oldval)));check(err<=2.e-8+2.e-7*np.max(abs(oldval)),'Wrong transferred derivative '+key)
                errors[key]=err
            receipt['initial']=dict(actual=initial,retained_full_system_inf=float(max(abs(retained))),
                     added_shell_residual_inf=float(max(abs(here[1][w0:w1]))),component_error_inf=errors)
            receipt['stage']='actual target residual measured';flush();z,travel=z0,d.copy()
            if partial is not None:
                with ZipFile(partial) as pack:
                    data=pack.read('states/'+a.resume_sha256+'.npz');pointer=pack.read('progress.json')
                    ptr=json.loads(pointer)
                    check(ptr['state_sha256']==a.resume_sha256 and ptr['model_contract']==contract and ptr['origin']==parent
                          and ptr['file']=='states/'+a.resume_sha256+'.npz','Different accepted angular continuation link')
                    dest=a.out/ptr['file'];dest.parent.mkdir(exist_ok=True,parents=True);dest.write_bytes(data)
                    (a.out/'progress.json').write_bytes(pointer)
                check(sha256(data).hexdigest()==a.resume_sha256,'Different partial compliant state')
                with np.load(BytesIO(data),allow_pickle=False) as v:
                    z,travel=v['x'].copy(),v['d'].copy();md=json.loads(v['metadata'].item())
                    check(md['model_contract']==contract and md['origin']==parent and z.shape==(n1,) and travel.shape==(2,)
                          and raw(z)==md['x_sha256'] and raw(travel)==md['d_sha256'] and md['rule']=='g5t512',
                          'Partial state is outside this angular coordinate set or task')
                with ZipFile(partial) as pack:
                    if 'latest_accepted_shell_g.npz' in pack.namelist():
                        with np.load(BytesIO(pack.read('latest_accepted_shell_g.npz')),allow_pickle=False) as bank:
                            gg=bank['shell_gradient'].copy();mm=json.loads(bank['metadata'].item())
                        if mm['state_sha256']==ptr['state_sha256']:
                            check(mm['x_sha256']==raw(z) and mm['d_sha256']==raw(travel) and mm['raw_sha256']==raw(gg)
                                  and mm['operator']==ctrl.operator_identity,'Different retained G5 gradient')
                            ob=ptr['observed'];parts={k:ob[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
                            high.bind_signed(z,1000*ob['shell_J'],gg,parts)
                first=ctrl.read(high,z,travel)
            tm=time.monotonic()
            z,travel,accepted=correct(ctrl,high,z,travel,first,keep,record,guard)
            final=accepted[2];check(final['total_potential_J']<=initial['total_potential_J']+2.e-11,
                                    'The direct G5 correction raised the embedded physical potential')
            receipt['final']=final;receipt['timing_s']['source_relaxation']=time.monotonic()-tm
            last=keep(z,travel,final)
            if not ctrl.allowed(final):
                receipt['stage']='unresolved source stationarity';flush();return 2
            dest=a.out/'completed'/Path(last['file']).name;dest.parent.mkdir(exist_ok=True)
            shutil.copyfile(a.out/last['file'],dest);check(digest(dest)==last['state_sha256'],'Different saved complete state')
            receipt['endpoint']=str(dest.relative_to(a.out));flush()
            ec,gc,gd,mom,stats=cp.value(z,theta,travel,p.penalty);fit=ex.iso.evaluate(z,theta,stats)
            gs=high(z)[1];gp=np.r_[W.T@(gs+gc),gd+p.finger_stiffness*travel]
            check(len(gp)==new_full and abs(max(abs(gp))-final['projected_inf'])<1.e-9,'Wrong saved complete gradient')
            deriv=preserve_arrays(a.out,dict(shell_gradient=gs,contact_gradient=gc,contact_travel_gradient=gd,
                    spring_gradient=p.finger_stiffness*travel,projected_total=gp))
            receipt['terminal_arrays']=dict(files=dict(ref['files'],**deriv),x_sha256=raw(z),d_sha256=raw(travel),
                                           W_sha256=ref['W_sha256'],H0_sha256=ref['H0_sha256'])
            receipt['quantities_adjacent']=compare(old,final)
            receipt['hand_adjacent']=difference(old_hand,finger_quantities(stats,mom,ec))
            receipt['current_hand']=dict(fit=fit,fingers=stats['fingers'],definition_of_inward='Normal offset from a phase-only global family fit, including any change in overall waist amplitude.')
            receipt['world_finger_vectors']=optional_vectors(cp,z,theta,travel,p.penalty,stats,guard)
            receipt['source_axes']={}
            for key,nt,order,cap in [('g3t512',512,3,16),('g5t256',256,5,32)]:
                other=rule(nt,order,cap,0.)
                try:
                    v=ctrl.read(other,z,travel)[2]
                    receipt['source_axes'][key]=dict(projected_inf=v['projected_inf'],stationary=ctrl.allowed(v),physics=compare(v,final))
                finally:other.stream.close()
            tm=time.monotonic()
            if raw(z)==raw(z0) and np.array_equal(travel,d):
                peaks=signed['surface'];receipt['face_sampling']=signed['surface_axes']
                receipt['current_peak_coordinates']=signed['peak_coordinates']
                receipt['current_material_locations']=dict(receipt['parent_material_locations'],x_sha256=raw(z),K=k1,M=m1,reused_from_parent=True)
            else:
                fields=[('loaded',parent['index'],{'fingers':stats['fingers']},z,travel)]
                levels={(nr,nt):read_level(fine,fields,nr,nt)[0] for nr,nt in ((24,512),(48,256),(48,512))}
                peaks=envelope(levels[48,512]);receipt['current_peak_coordinates']=levels[48,512]['extrema']
                receipt['face_sampling']=dict(radial=compare_envelopes(levels[24,512],levels[48,512]),
                                              angular=compare_envelopes(levels[48,256],levels[48,512]))
                receipt['current_material_locations']=read_locations(fine,z,receipt['current_peak_coordinates'],stats['fingers'],raw(z))
            grid=(48,512)
            old_peaks=signed['surface']
            parent_fields=[('loaded',parent['index'],{'fingers':signed['hand']['fingers']},x,d)]
            current_fields=[('loaded',parent['index'],{'fingers':stats['fingers']},z,travel)]
            matched=matched_peak_reads(lambda:coarse,fine,parent_fields,current_fields,old_peaks,peaks,
                                       signed['surface_axes'],receipt['face_sampling'],read_level,envelope,
                                       raw(z)==raw(z0) and np.array_equal(travel,d),grid)
            receipt['face_comparison_grid']=list(grid)
            if matched is not None:
                before,after=matched['fields']['parent'],matched['fields']['current']
                old_peaks,peaks=before['peaks'],after['peaks']
                receipt['face_first_current_axes']=receipt['face_sampling']
                receipt['face_sampling']=after['axes']
                receipt['parent_sampling_on_comparison_grid']=before['axes']
                receipt['face_comparison_grid']=matched['grid']
                receipt['face_grid_trigger']={k:v for k,v in matched.items() if k!='fields'}
                receipt['current_peak_coordinates']=after['extrema']
                receipt['current_material_locations']=read_locations(fine,z,after['extrema'],stats['fingers'],raw(z))
            receipt['face_adjacent']=difference(old_peaks,peaks);receipt['timing_s']['independent_peaks']=time.monotonic()-tm
            receipt['stage']='stationary field and source axes saved';flush();tm=time.monotonic()
            spec,checks=ctrl.spectrum(high,z,travel,guard);check(spec['dimension']==new_full,'Incomplete loaded spectrum')
            save(a.out/'current_soft_spectrum.json',dict(spectrum=spec,material_calibration=checks))
            receipt['spectrum_head']={k:spec[k] for k in ('dimension','classification','active_side_lowest','tolerance','projected_inf')}
            receipt['spectrum_sha256']=digest(a.out/'current_soft_spectrum.json');receipt['timing_s']['full_spectrum']=time.monotonic()-tm
            receipt['stage']='complete';flush()
        finally:high.stream.close()
    return 0


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','out','grid-dir','plan'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--kernel-cache-mib',type=float,default=6500.)
    p.add_argument('--tile-rings',type=int,default=4);p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--resume-artifact-id',type=int);p.add_argument('--resume-zip-sha256');p.add_argument('--resume-sha256')
    a=p.parse_args()
    if not (bool(a.resume_artifact_id)==bool(a.resume_sha256)==bool(a.resume_zip_sha256)) or min(a.minutes,a.tile_rings)<=0:
        p.error('Incomplete resume identity or invalid budget')
    try:return run(a)
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True);save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc)[:450],
              frames=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name) for f in traceback.extract_tb(exc.__traceback__)[-6:]]))
        raise
if __name__=='__main__':sys.exit(main())
