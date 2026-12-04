"""Test the twelve direct material directions at the actual fine-pad H040 force and surface candidates."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
from time import monotonic
from types import SimpleNamespace
import traceback

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
os.environ['OPENBLAS_CORETYPE']='Zen'
os.environ['NPY_DISABLE_CPU_FEATURES']='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_H040_two_actual_623_phase_parents_4f20805d import read_parents,geometry_arrays,install
from contact_source_path_inputs_4f20805d import member
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def restore(a):
    if a.resume is None:return
    check(digest(a.resume)==a.resume_sha256,'Different additional budget registration')
    q=json.loads(a.resume.read_bytes());rr,packed=branch_archive(q,a.grid_dir/'resume')
    with packed as z:
        args=rr['job']['args']
        check(rr['script_sha256']==digest(__file__) and args[args.index('--plan-sha256')+1]==a.plan_sha256,
              'Different original physical plan or solver')
        for key in rr['outputs']:
            p=Path(key)
            if p.is_absolute() or '..' in p.parts:raise ValueError('Unexpected state path')
            keep=(key in ('summary.json','frame.json','material_work.npz') or
                  p.parts[0] in ('reference_arrays','fields') and p.suffix in ('.json','.npz'))
            if keep:
                dst=a.out/p;dst.parent.mkdir(exist_ok=True,parents=True);dst.write_bytes(member(z,rr,key))


def frame_owner(plan,F,fine,names):
    return dict(source=plan['source']['zip_sha256'],native_geometry=plan['geometry_capture']['capture_sha256'],
                original_A=raw(F['A']),original_W=raw(F['W']),original_H0=raw(F['H0']),new_labels=names[15:],
                new_triangles={k:raw(fine.enrichment_coeff[k]) for k in names[15:]})


def native_frame(old,fine,F,owner,out):
    from contact_actual_family_virtual_work_4f20805d import phase_reference
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    from q151_ritz import D
    fp=out/'frame.json'
    if fp.is_file():
        doc=json.loads(fp.read_bytes());check(doc['owner']==owner,'Different H040 native owner')
        bank={}
        for k,rec in doc['arrays'].items():
            file=out/rec['path'];check(digest(file)==rec['npz_sha256'],'Different stored frame '+k)
            with np.load(file,allow_pickle=False) as z:v=z['values'].copy()
            check(raw(v)==rec['raw_sha256'],'Different stored native coefficients '+k);bank[k]=v
        H,A,W=(bank[k] for k in ('H0','A','W'));fine._reference=H
    else:
        frames,physical=phase_reference(old,fine,F['H0'],{'free':(F['A'],F['W'])})
        H,A,W=fine._reference,frames['free']['A'],frames['free']['W']
        save(fp,dict(owner=owner,source=physical,arrays=preserve_arrays(out,dict(H0=H,A=A,W=W))))
    a=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==1))[:,None])
    check((H.shape,A.shape,W.shape)==((639,639),(6,639),(639,633)) and
          raw(a[:,:627])==raw(F['A']) and max(np.linalg.norm(a-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10 and
          np.array_equal(H[:627,:627],F['H0']) and np.array_equal(W[:627,:621],F['W']) and not W[627:,:621].any() and
          np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1e-7,'Different original six controls or admitted subspace')
    return A,W,digest(fp)


def run(a):
    from contact_resume_4f20805d import freeze
    from contact_actual_family_virtual_work_4f20805d import missing_shell_work
    from contact_source_fixed_tile_cache_4f20805d import attach
    from contact_material_family_source_field_4f20805d import stationary_field
    check(digest(a.plan)==a.plan_sha256,'Different physical source registration')
    plan=json.loads(a.plan.read_bytes())
    used={Path(h.__code__.co_filename).name:digest(h.__code__.co_filename) for h in (read_parents,missing_shell_work,stationary_field,attach)}
    check(used==plan['source_helpers'],'Different material-force or correction implementation')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True);restore(a)
    F,fields=read_parents(plan['source'],a.grid_dir/'source')
    names,values=geometry_arrays(plan['geometry_capture'],a.grid_dir/'capture',a.grid_dir)
    parent=fields['force_candidate']['contract'];geometry=parent['geometry'];model=parent['model']
    cfg=json.loads(DEFAULT.read_bytes());m=BASE/cfg['frozen_model_manifest']
    check(digest(m)==cfg['frozen_model_manifest_sha256'],'Different frozen solver registration')
    manifest=json.loads(m.read_bytes())
    check(geometry==manifest['source_fields_sha256'] and all(digest(a.cache/k)==h for k,h in geometry.items()),
          'Different geometry data')
    if a.verify_native_only:
        from free_shell_4f20805d import FreeShell
        from q151_geometry import Q151Geometry
        from contact_common_phase_carrier_fields_4f20805d import TiledGeometry
        from contact_source_path_inputs_4f20805d import raw_arrays
        from q151_ritz import D
        check(digest(sys.modules[FreeShell.__module__].__file__)==model['free_shell_4f20805d.py'] and
              digest(sys.modules[Q151Geometry.__module__].__file__)==model['q151_geometry.py'],'Different material geometry implementation')
        old=FreeShell(a.cache,16,128,12,8,.4,grid_dir=a.grid_dir);old._reference=F['H0']
        geo=Q151Geometry.from_cache(a.cache);fine=install(old,TiledGeometry(geo),values,names)
        owner=frame_owner(plan,F,fine,names);A,W,sha=native_frame(old,fine,F,owner,a.out)
        A0=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==1))[:,None])[:,:627]
        donor=plan['independent_reference_comparison'];rr,pack=branch_archive(donor,a.grid_dir/'donor')
        with pack as z:
            meta=json.loads(member(z,rr,'frames.json'))
            ref=meta['files']['H0'];H=raw_arrays(z,rr,ref['path'])['values']
            check(rr['outputs']['frames.json']['sha256']==donor['frames_sha256'] and ref==donor['H0'] and
                  np.array_equal(H[:627,:627],F['H0']) and raw(H)==ref['raw_sha256'],'Different independent thickness-specific natural frame')
        diff=np.linalg.norm(fine._reference[:,-12:]-H[:,-12:],axis=0)/np.linalg.norm(fine._reference[:,-12:],axis=0)
        audit=dict(source=plan['source']['zip_sha256'],geometry_owner=plan['geometry_capture']['zip_sha256'],
            independent_reference=donor['zip_sha256'],other_native_y0=donor['source_grid']['y0'],local_native_y0=raw(fine.grid.y0),
            original_six_rows_sha256=raw(F['A']),current_old_six_rows_sha256=raw(A0),
            current_six_rows_sha256=raw(A),current_W_sha256=raw(W),retained_W=np.array_equal(W[:627,:621],F['W']),
            expected_old_H0_sha256=raw(F['H0']),other_H0_sha256=raw(H),actual_H0_sha256=raw(fine._reference),
            other_border_column_relative_l2=diff.tolist(),whole_matrix_relative_l2=float(np.linalg.norm(fine._reference-H)/np.linalg.norm(fine._reference)),
            source_dimensions=[627,639],allowed_including_two_springs=[623,635],fields={k:dict(original_control=t['origin'],x_sha256=raw(t['x']),
                d_sha256=raw(t['d']),travel_mm=t['d'].tolist(),prior_G5_projected_inf=t['final']['projected_inf'],prior_spectrum=t['old_spectrum'])
                for k,t in fields.items()},physical_equilibrium_solves=0,source_tiles_integrated=0)
        save(a.out/'native_check.json',audit)
        return 0
    stop=monotonic()+60*a.minutes
    def guard():
        if monotonic()>=stop:raise TimeoutError('The last accepted hand states and shared material-work tiles are retained')
    summary=a.out/'summary.json'
    report=json.loads(summary.read_bytes()) if summary.is_file() else dict(source=plan['source'],plan=a.plan_sha256,
                    producer=digest(__file__),stage='received both independent states',fields={})
    check(report['plan']==a.plan_sha256 and report['producer']==digest(__file__),'Different resumed implementation')
    save(summary,report)
    with tempfile.TemporaryDirectory(prefix='q151-H040-two-actual-states-') as td:
        before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_common_phase_carrier_fields_4f20805d import TiledGeometry
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        from contact_held_finger_vector_4f20805d import optional_vectors
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope
        from contact_held_grid_from_terminal_4f20805d import difference
        seen=loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)
        check(seen['actual_files_match_signed'],'Different physical code loaded')
        p=argparse.Namespace(**plan['native_physical_parameters'])
        check((p.h,p.nr,p.nt,p.K,p.M,p.gap,p.end,p.finger_stiffness,p.radius,p.penalty,p.gtol,p.hessian_step)==
              (.4,16,128,12,8,'compliant','free',1.,10.,128.,2e-5,2e-5) and
              (p.contact_radial,p.contact_angular)==(48,1536),'Different original control')
        p.contact_radial,p.contact_angular=96,3072
        geo=Q151Geometry.from_cache(a.cache);old=FreeShell(a.cache,16,128,12,8,.4,grid_dir=a.grid_dir)
        fine=install(old,TiledGeometry(geo),values,names);old._reference=F['H0']
        owner=frame_owner(plan,F,fine,names)
        A,W,framesha=native_frame(old,fine,F,owner,a.out);cp=Contact(fine,96,3072,p.radius)
        def whitener(rows):
            check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,
                  'Different true upper polar mean pose')
            return W
        fine.whitener=whitener
        try:ex=Experiment(fine,cp,p)
        finally:del fine.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=W
        available=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-768.))
        cache_owner=dict(frame=framesha,geometry=plan['geometry_capture']['capture_sha256'])
        def rule(order,nt,cap,fraction):
            stream=StreamedShell(fine,SimpleNamespace(geometry=geo),None,'source',nt,None,cap,order,a.grid_dir,0,4,guard)
            if fraction:
                report['fixed_geometry_cache']=attach(stream,a.grid_dir,available*fraction,cache_owner,guard)
            return ShellRule(stream,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.)
        try:
            bank=a.out/'material_work.npz'
            gg={k:dict(x=t['x'],shell_gradient=t['G']['shell_gradient'],shell_J=t['final']['shell_J']) for k,t in fields.items()}
            measured,detail=missing_shell_work(high.stream,gg,owner,bank,guard,previous=bank if bank.is_file() else None)
            report.update(stage='two source derivatives measured',shared_work=detail);todo={}
            for name,t in fields.items():
                x,d=t['x'],t['d'];z=np.r_[x,np.zeros(12)];s=t['final'];G=t['G'];theta=np.deg2rad(t['origin']['theta_deg'])
                contract=dict(parent=t['contract'],original_x=raw(x),original_d=raw(d),index=t['origin']['index'],
                      direction=t['origin']['direction'],theta_deg=t['origin']['theta_deg'],A=raw(A),W=raw(W),H0=raw(fine._reference),
                      actual_pad=[96,3072,128.,1.],material_rule='g5t512',source_frame_sha256=framesha,producer=digest(__file__))
                op=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
                ctrl=LoadedControl(fine,ex,cp,W,p,theta,op)
                gs=np.r_[G['shell_gradient'],measured[name]['new_shell_gradient']]
                high.bind_signed(z,1000*s['shell_J'],gs,{k:s[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')})
                start=ctrl.read(high,z,d);ec,gc,gd,mo,fingers=cp.value(z,theta,d,p.penalty)
                check(np.allclose(G['contact_gradient'],gc[:627],rtol=2e-7,atol=2e-8) and
                      np.allclose(G['contact_travel_gradient'],gd,rtol=2e-7,atol=2e-8) and
                      np.allclose(np.r_[start[1][:621],start[1][-2:]],G['projected_total'],rtol=2e-7,atol=2e-8) and
                      start[2]['proper_pose'] and start[2]['constraint_residual']<1e-7 and
                      np.allclose(start[2]['finger_N'],s['finger_N'],rtol=2e-7,atol=2e-8) and
                      all(c['active_nodes']==d0['active_nodes'] and np.allclose(
                          [c[k] for k in ('active_area_mm2','pressure_normal_force_N','peak_overlap_mm')],
                          [d0[k] for k in ('active_area_mm2','pressure_normal_force_N','peak_overlap_mm')],rtol=2e-7,atol=2e-8)
                          for c,d0 in zip(fingers['fingers'],t['hand']['fingers'])) and
                      all(np.isclose(s[k],start[2][k],rtol=2e-7,atol=2e-10) for k in
                          ('total_potential_J','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','amplitude_ratio')),
                      'The embedded retained forces or physical source observables differ at '+name)
                face=dict(grid=[48,512],envelope=t['surface'],coordinates=t['coordinates'],**t['face_sampling'])
                if 'same_field' not in report['fields'].get(name,{}):
                    report['fields'][name]=dict(origin=t['origin'],actual_prior=s,old_spectrum=t['old_spectrum'],same_field=start[2],
                        old_allowed_dimension=623,new_allowed_dimension=635,new_material_work=start[1][621:633].tolist(),
                        new_material_work_inf=float(np.max(abs(start[1][621:633]))),
                        original_and_current_travel_mm=d.tolist(),finger_force_vectors=optional_vectors(cp,z,theta,d,p.penalty,fingers,guard))
                todo[name]=(ctrl,start,(z,d),contract,face)
            save(summary,report)
            if a.work_only:return 0
            def log(event):
                with (a.out/'tangent_events.jsonl').open('a',encoding='utf8') as fp:fp.write(json.dumps(event,allow_nan=False)+'\n')
            high.stream=ShoulderMomentTangent(high.stream,log)
            for name in plan['targets']:
                ctrl,start,seed,contract,face=todo[name];t=fields[name];folder=a.out/'fields'/name
                done=stationary_field(folder,ctrl,high,start,seed,t['origin'],contract,guard,rule,face)
                report['fields'][name].update(stage=done['stage'],terminal_sha256=digest(folder/'terminal.json'),final=done['final'],
                           independent_source={k:dict(projected_inf=v['actual']['projected_inf'],stationary=v['stationary']) for k,v in done.get('source_axes',{}).items()},
                           spectrum=done.get('spectrum_head'))
                save(summary,report)
                if done['stage']!='complete':continue
                with np.load(folder/done['endpoint'],allow_pickle=False) as a0:xx,dd=a0['x'].copy(),a0['d'].copy()
                check(raw(xx)==done['final']['x_sha256'] and raw(dd)==done['final']['d_sha256'],'Different completed field')
                face_match=folder/'same_grid_peaks.json';grid=t['matched']['grid']
                if face_match.is_file():
                    record=json.loads(face_match.read_bytes())
                    check(record['old_x']==raw(t['x']) and record['new_x']==raw(xx) and record['new_d']==raw(dd) and record['grid']==grid,
                          'Wrong matched terminal peaks')
                else:
                    same=np.array_equal(seed[0],xx) and np.array_equal(seed[1],dd)
                    after=t['matched']['actual'] if same else done['face']['envelope']
                    if grid==[96,512] and not same:
                        guard();objects=[('loaded',t['origin']['index'],{'fingers':done['hand']['fingers']},xx,dd)]
                        after=envelope(read_level(fine,objects,*grid)[0])
                    _,_,_,_,terminal_fingers=cp.value(xx,ctrl.theta,dd,p.penalty)
                    terminal_vectors=optional_vectors(cp,xx,ctrl.theta,dd,p.penalty,terminal_fingers,guard)
                    record=dict(per_finger_force_vectors=terminal_vectors,old_x=raw(t['x']),new_x=raw(xx),new_d=raw(dd),grid=grid,old=t['matched']['actual'],actual=after,
                                adjacent=difference(t['matched']['actual'],after),current_48_to_96=difference(done['face']['envelope'],after) if grid[0]==96 else None)
                    save(face_match,record)
                report['fields'][name]['common_face_sha256']=digest(face_match);save(summary,report)
            report['stage']='both source branches processed';save(summary,report)
            return 0 if all(report['fields'][k].get('stage')=='complete' for k in plan['targets']) else 2
        finally:high.stream.close()


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','cache','out'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--minutes',type=float,default=270.);parser.add_argument('--kernel-cache-mib',type=float,default=7500.)
    parser.add_argument('--work-only',action='store_true');parser.add_argument('--verify-native-only',action='store_true')
    args=parser.parse_args()
    if bool(args.resume)!=bool(args.resume_sha256):parser.error('A continuation needs its signed physical registration')
    try:sys.exit(run(args))
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True);save(args.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-3500:]))
        raise
