"""Resolve the H150 h=.8 soft-pad synchronous release from the actual 45-degree held state."""
import argparse
from hashlib import sha256
from io import BytesIO
import gzip
import json
import os
import signal
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace
from zipfile import ZipFile

for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def physical_inputs(p,work):
    file=BASE/p['received_summary']
    check(digest(file)==p['received_summary_sha256'],'Original compact history differs')
    original=json.loads(file.read_bytes());ss=p['states']
    selection=BASE/p['release_selection']
    check(digest(selection)==p['release_selection_sha256'],'Different native release table')
    reg=json.loads(selection.read_bytes())
    negative=[r for r in reg['actual_original_records'] if r['spectrum']=='negative_at_reported_resolution']
    control={'release45':(9,45,'increasing'),'force90':(18,90,'increasing'),'minimum270':(54,270,'increasing'),
             'torque290':(86,290,'decreasing'),'surface90':(126,90,'decreasing')}
    ext=original['sampled_whole_cycle_sensor_extrema']
    check(original['original_native_and_readback']==reg['source'] and
          all(p['original'][k]==v for k,v in reg['source'].items()) and p['original_members']==original['original_input_identity'] and
          p['thickness_mm']==.8 and p['correct']==['release45'] and p['release_after']=={'release45':['waist','polar']} and
          set(control)==set(ss) and all((ss[n]['index'],ss[n]['theta_deg'],ss[n]['direction'])==v for n,v in control.items()) and
          [(r['from_index'],r['hand'],r['source_x_sha256']) for r in negative]==[(9,'polar',p['native_negative_released_x_sha256'])] and
          ext['plus_hand_force_N'][0]==ext['minus_hand_force_N'][0]==ext['max_total_potential_J'][0]==18 and
          ext['max_abs_control_torque_Nm'][0]==86 and ext['min_true_two_component_amplitude_ratio'][0]==54 and
          original['independent_whole_loaded_cycle_peaks']['surface_abs']['fine']['index']==126 and
          original['source']['small_output_members'][p['curve_member']]['sha256']==p['compact_curve_sha256'],
          'Different actual native history, source, release mode, or independent whole-cycle peak')
    for n,h in p['release_helpers'].items():
        check(Path(n).name==n and digest(BASE/'scripts'/n)==h,'Different signed compliance/release helper '+n)
    run,pack=archive(p['original'],work)
    check(set(p['original_members'])=={'states.npz','cycle.json','readback.json.gz'} and
          all(run['outputs'][k]['sha256']==v for k,v in p['original_members'].items()),'Different original signed physical members')
    with pack as z:
        cycle=json.loads(member(z,run,'cycle.json'));allstates=raw_arrays(z,run,'states.npz')
        audit=json.loads(gzip.decompress(member(z,run,'readback.json.gz')))
    check(cycle==json.loads(allstates['metadata'].item()) and allstates['x'].shape==(145,627)
          and allstates['d'].shape==(145,2) and np.array_equal(allstates['theta_deg'],[v['theta_deg'] for v in cycle['states']])
          and audit['cycle_sha256']==p['original_members']['cycle.json']
          and audit['state_archive_sha256']==p['original_members']['states.npz'],'Wrong actual native trajectory')
    rows={}
    for name,q in ss.items():
        i=q['index'];row=cycle['states'][i];x,d=allstates['x'][i].copy(),allstates['d'][i].copy()
        prop,=[v for v in audit['records'] if v['group']=='loaded' and v['index']==i]
        check(row['stationary'] and row['proper_pose'] and row['direction']==q['direction'] and row['theta_deg']==q['theta_deg']
              and raw(x)==prop['coefficient_raw_sha256']==q['x_sha256'] and np.array_equal(d,q['finger_travel_mm'])
              and np.array_equal(d,prop['finger_travel_mm']) and np.array_equal(q['finger_force_N'],[w['outward_center_force_N'] for w in row['fingers']])
              and row['total_potential_J']==q['total_potential_J'] and row['projected_amplitude_ratio']==q['amplitude_ratio']
              and np.all(np.isfinite(d)) and all(row[k]==q[k] for k in
                  ('upper_drive_torque_Nm','lower_drive_torque_Nm')) and row['drive_torque_Nm']==q['torque_Nm'],'Different physical historical state '+name)
        rows[name]=(x,d,row)
    neg=p['original_negative_release'];j=neg['index'];prior=cycle['releases'][j]
    rx=allstates['release_x'][j].copy();rd=allstates['release_d'][j].copy()
    rv=allstates['release_rotvec_rad'][j].copy();tr=allstates['release_shift_mm'][j].copy()
    check(neg==negative[0] and raw(rx)==neg['source_x_sha256'] and
          allstates['release_from_index'][j]==prior['from_index']==9 and
          allstates['release_hand'][j]==prior['release']=='polar' and
          np.array_equal(rv,prior['pose_increment_rotvec_rad']) and np.array_equal(tr,prior['pose_translation_mm']) and
          prior['total_potential_J']==neg['energy_J'] and prior['projected_amplitude_ratio']==neg['amplitude_ratio'],
          'Different actually released signed field, world pose or release index')
    return cycle,rows,(rx,np.r_[rd,30.*rv,tr],prior)


def recover(a,plan,receipt):
    if not a.resume_artifact_id:return {},{}
    folder=a.grid_dir/'compliant-source-partial';folder.mkdir(exist_ok=True)
    pack=folder/(str(a.resume_artifact_id)+'.zip')
    if not pack.exists():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(folder),str(a.resume_artifact_id)],check=True)
    check(digest(pack)==a.resume_zip_sha256,'Different partial archive')
    frame={}
    with ZipFile(pack) as z:
        previous=json.loads(z.read('compliant_sync_release_summary.json'))
        check(previous['producer_sha256']==receipt['producer_sha256'] and previous['plan_sha256']==receipt['plan_sha256'],
              'Different signed synchronous spring calculation')
        for n,s in previous.get('reference_arrays',{}).items():
            b=z.read(s['path']);check(sha256(b).hexdigest()==s['npz_sha256'],'Wrong original chart object')
            dst=a.out/s['path'];dst.parent.mkdir(exist_ok=True,parents=True);dst.write_bytes(b)
            with np.load(BytesIO(b),allow_pickle=False) as v:frame[n]=v['values'].copy()
            check(raw(frame[n])==s['raw_sha256'] and list(frame[n].shape)==s['shape'],'Wrong original chart')
        for zi in z.infolist():
            f=Path(zi.filename)
            if zi.is_dir() or f.is_absolute() or '..' in f.parts:continue
            release_member=(len(f.parts)>=3 and f.parts[0]=='release_source' and f.parts[1] in ('009-waist','009-polar')
                            and f.suffix in ('.npz','.json'))
            if release_member or f.parts==('native_source_tiles.npz',) or (len(f.parts)>=3 and f.parts[0]=='branches' and f.parts[1] in plan['correct']
                    and f.suffix in ('.npz','.json')):
                dst=a.out/f;dst.parent.mkdir(exist_ok=True,parents=True);dst.write_bytes(z.read(zi))
        registered=previous.setdefault('branches',{})
        check(set(registered)<=set(plan['correct']),'Unexpected recovered branch')
        reconciled={}
        for n in plan['correct']:
            base=a.out/'branches'/n;sf=base/'branch_summary.json';actual=registered.get(n)
            if not sf.is_file():
                check(actual is None,'Archive lacks its registered branch summary')
                continue
            head=json.loads(sf.read_bytes());new_sha=digest(sf);expected=actual['summary_sha256'] if actual else None
            check(head['origin']==plan['states'][n] and head['name']==n and head['producer_sha256']==receipt['producer_sha256'],
                  'Recovered branch name, native history or producer differs')
            if new_sha!=expected:
                check(head['previous_summary_sha256']==expected,'Branch summary is outside the immediately registered update')
                reconciled[n]=dict(registered=expected,accepted_direct_successor=new_sha)
            df=base/'branch_details.json'
            if not df.is_file() or digest(df)!=head['detailed_sha256']:
                prior=base/'previous_branch_details.json'
                check(prior.is_file() and digest(prior)==head['detailed_sha256'],'No intact detail matches the signed branch head')
                shutil.copyfile(prior,df)
            registered[n]=dict(stage=head['stage'],summary_file=str(sf.relative_to(a.out)),summary_sha256=new_sha,
                               detailed_sha256=head['detailed_sha256'])
    receipt['resume']=dict(artifact_id=a.resume_artifact_id,zip_sha256=a.resume_zip_sha256,stage=previous['stage'],
                           branch_summary_direct_successors=reconciled)
    return frame,previous


def richer_comparison(compare,a,b):
    result=compare(a,b)
    vals=[(k,a[k],b[k]) for k in ('finger_J','upper_drive_torque_Nm','lower_drive_torque_Nm')]
    vals.extend((f'finger_travel_mm_{j}',a['finger_travel_mm'][j],b['finger_travel_mm'][j]) for j in range(2))
    for k,c,f in vals:
        diff=abs(c-f);result[k]=dict(coarse=c,fine=f,absolute=diff,relative_to_fine=diff/abs(f) if f else None)
    return result


def correct_one(ctx, name, q, row, ctrl, high, mixed, rule, seed):
    from contact_source_predict_correct_4f20805d import candidate,relax
    from contact_F15_ritz_source_correct_4f20805d import compare_values
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
    p,ex,sh,W,cp=ctx.p,ctx.ex,ctx.sh,ctx.W,ctx.cp
    root=ctx.out/'branches'/name;root.mkdir(parents=True,exist_ok=True)
    summary_file=root/'branch_summary.json';detailed_file=root/'branch_details.json'
    old=json.loads(summary_file.read_bytes()) if summary_file.is_file() else {}
    x0,d0,_=row
    b=dict(schema='q151-actual-compliant-history-source-state-v1',name=name,origin=q,stage='signed native starting field',
           producer_sha256=ctx.producer,contract_id=ctx.identity,initial_source=seed[2])
    def flush():
        previous_sha=None
        if summary_file.is_file():
            previous_sha=digest(summary_file)
            previous_head=json.loads(summary_file.read_bytes())
            check(detailed_file.is_file() and digest(detailed_file)==previous_head['detailed_sha256'],
                  'Branch detail differs before writing its successor')
            # This single retained version covers the interval between the atomic detail and head writes.
            backup=root/'previous_branch_details.tmp'
            shutil.copyfile(detailed_file,backup);os.replace(backup,root/'previous_branch_details.json')
        save(detailed_file,b)
        head={k:v for k,v in b.items() if k not in ('trace','fallback')}
        head['previous_summary_sha256']=previous_sha
        if 'trace' in b:
            tr=b['trace'];head['correction_steps']=dict(mixed_optimized=tr['predictor_optimized'],fine_optimized=tr['fine_optimized'],
                                                    solver_direction_events=len(tr['optimizations']))
        head['detailed_sha256']=digest(detailed_file);save(summary_file,head)
        ctx.report['branches'][name]=dict(stage=b['stage'],summary_file=str(summary_file.relative_to(ctx.out)),
                                           summary_sha256=digest(summary_file),detailed_sha256=head['detailed_sha256'])
        ctx.flush()
    def keep(x,d,obs):
        ptr=snapshot(root,x,d,q,ctx.contract,obs['source_rule'],obs)
        b['last_field']={k:ptr[k] for k in ('file','state_sha256','x_sha256','d_sha256','rule')};flush();return ptr
    def finish_spectrum(z,travel):
        specfile=root/'spectrum.json'
        owner=dict(x_sha256=raw(z),d_sha256=raw(travel),contract_id=ctx.identity,operator=ctrl.operator_identity,
                   producer_sha256=ctx.producer,rule=high.name)
        if specfile.is_file():
            prior=json.loads(specfile.read_bytes())
            check(prior.get('owner')==owner,'Saved terminal spectrum belongs to a different physical field')
            spectrum=prior['spectrum']
        else:
            spectrum,cal=ctrl.spectrum(high,z,travel,ctx.guard)
            save(specfile,dict(owner=owner,spectrum=spectrum,material_calibration=cal))
        check(spectrum['dimension']==622 and abs(spectrum['projected_inf']-b['final']['projected_inf'])<1.e-8,
              'Incomplete or different 620 shell plus two spring spectrum')
        b['spectrum_head']={k:spectrum[k] for k in ('dimension','classification','active_side_lowest','tolerance','projected_inf')}
        b['spectrum_sha256']=digest(root/'spectrum.json')
        b['same_field_switch_refinement']=spectrum.get('same_discrete_field_refinement')
        b['stage']='complete';flush()
        return z,travel,json.loads(summary_file.read_bytes())
    first=seed;x=x0.copy();d=d0.copy()
    progress=root/'progress.json'
    if progress.is_file():
        latest=json.loads(progress.read_bytes())
        keys=('file','state_sha256','x_sha256','d_sha256','rule')
        current={k:latest[k] for k in keys}
        prior=old.get('last_field')
        if current!=prior:
            check(latest['origin']==q and latest['model_contract']==ctx.contract and
                  latest['previous']==(prior['state_sha256'] if prior else None) and
                  latest['file']=='states/'+latest['state_sha256']+'.npz' and latest['rule'] in ('g3t256','g5t512')
                  and old.get('stage') not in ('complete','stationary source and peak reads saved'),
                  'Accepted iterate is not the direct child of the registered branch')
            if prior:
                check(prior['file']=='states/'+prior['state_sha256']+'.npz' and
                      digest(root/prior['file'])==prior['state_sha256'],'Missing parent of the newer accepted iterate')
            b['resumed_direct_state_successor']=dict(parent=latest['previous'],child=latest['state_sha256'])
            old=dict(old or b,last_field=current,stage='accepted iterate awaiting branch publication')
    if old:
        check(old['origin']==q and old['producer_sha256']==ctx.producer and old['contract_id']==ctx.identity
              and old['initial_source']['x_sha256']==raw(x0),'Different archived branch')
        ptr=old.get('last_field')
        if ptr:
            path=root/ptr['file'];check(digest(path)==ptr['state_sha256'],'Wrong retained physical iterate')
            with np.load(path,allow_pickle=False) as v:x,d,meta=v['x'].copy(),v['d'].copy(),json.loads(v['metadata'].item())
            check(x.shape==(627,) and d.shape==(2,) and meta['rule']==ptr['rule'] and
                  meta['observed']['x_sha256']==raw(x) and meta['observed']['d_sha256']==raw(d)
                  and meta['origin']==q and meta['model_contract']==ctx.contract and ptr['x_sha256']==raw(x)==meta['x_sha256']
                  and raw(d)==ptr['d_sha256']==meta['d_sha256'] and
                  all(json.loads((root/'progress.json').read_bytes())[k]==v for k,v in ptr.items()),'Wrong retained source owner or predecessor link')
            if old['stage']=='complete':
                check(old['final']==meta['observed'] and digest(detailed_file)==old['detailed_sha256']
                      and digest(root/'spectrum.json')==old['spectrum_sha256'] and old['spectrum_head']['dimension']==622,
                      'Different previously completed branch')
                for ref in old['terminal_arrays']['files'].values():
                    check(digest(root/ref['path'])==ref['npz_sha256'],'Different completed derivative archive')
                return x,d,old
            if old['stage']=='stationary source and peak reads saved':
                check(old['final']==meta['observed'] and digest(detailed_file)==old['detailed_sha256'],'Different saved stationary field')
                b=json.loads(detailed_file.read_bytes())
                ref=b['terminal_arrays']['files']['shell_gradient']
                for item in b['terminal_arrays']['files'].values():
                    check(digest(root/item['path'])==item['npz_sha256'],'Different saved derivative')
                with np.load(root/ref['path'],allow_pickle=False) as v:gs=v['values'].copy()
                check(raw(gs)==ref['raw_sha256'] and b['terminal_arrays']['x_sha256']==raw(x),'Wrong material response')
                ob=b['final']
                fields={k:ob[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
                high.bind_signed(x,1000.*ob['shell_J'],gs,fields)
                return finish_spectrum(x,d)
            b['last_field']=ptr;first=ctrl.read(high,x,d)
    b['stage']='correcting this historical branch';flush()
    z,travel,tr=candidate(ctrl,mixed,high,x,d,keep,ctx.guard,initial_fine=first);final=tr['final_fine']
    if final['total_potential_J']>seed[2]['total_potential_J']+2.e-11:
        steps=[];z,travel,chosen=relax(ctrl,high,mixed,x0,d0,seed,keep,ctx.guard,steps);final=chosen[2];b['fallback']=steps
    check(final['total_potential_J']<=seed[2]['total_potential_J']+2.e-11,'Source relaxation raised this branch potential')
    keep(z,travel,final);b['trace']=tr;b['final']=final;flush()
    if not ctrl.allowed(final):
        b['stage']='unresolved G5 stationarity';flush();return z,travel,json.loads(summary_file.read_bytes())
    b['native_to_corrected']=richer_comparison(compare_values,ctx.report['histories'][name]['native'],final)
    for lab,nt,cap,order in [('g3t512',512,16,3),('g5t256',256,32,5)]:
        if old.get('final',{}).get('x_sha256')==raw(z) and old['final']['d_sha256']==raw(travel) and lab in old.get('independent_source',{}):
            b.setdefault('independent_source',{})[lab]=old['independent_source'][lab];flush();continue
        other=rule(nt,cap,order,0.)
        try:
            val=ctrl.read(other,z,travel)[2]
            b.setdefault('independent_source',{})[lab]=dict(projected_inf=val['projected_inf'],stationary=ctrl.allowed(val),
                                                      physics=richer_comparison(compare_values,val,final))
            flush()
        finally:other.stream.close()
    ec,gc,gd,m,stats=cp.value(z,ctrl.theta,travel,p.penalty);gs=high(z)[1]
    gp=np.r_[W.T@(gs+gc),gd+p.finger_stiffness*travel]
    check(len(gp)==622 and abs(max(abs(gp))-final['projected_inf'])<1.e-9,'Wrong complete moving-finger derivative')
    b['terminal_arrays']=dict(x_sha256=raw(z),d_sha256=raw(travel),files=preserve_arrays(root,dict(shell_gradient=gs,
              contact_gradient=gc,contact_travel_gradient=gd,spring_gradient=p.finger_stiffness*travel,projected_total=gp)))
    b['hand']=dict(fit=ex.iso.evaluate(z,ctrl.theta,stats),fingers=stats['fingers'])
    fields=[('loaded',q['index'],{'fingers':stats['fingers']},z,travel)]
    peaks={(nr,nt):read_level(sh,fields,nr,nt)[0] for nr,nt in ((24,512),(48,256),(48,512))}
    b['surface']=envelope(peaks[48,512]);b['peak_coordinates']=peaks[48,512]['extrema']
    b['face_sampling']=dict(radial=compare_envelopes(peaks[24,512],peaks[48,512]),
                            angular=compare_envelopes(peaks[48,256],peaks[48,512]))
    b['stage']='stationary source and peak reads saved';flush()
    return finish_spectrum(z,travel)

def run(a):
    from contact_resume_4f20805d import freeze
    from contact_multiple_source_tiles_4f20805d import evaluate_many
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    check(digest(a.plan)==a.plan_sha256,'Different signed branch selection')
    plan=json.loads(a.plan.read_bytes());cycle,rows,negative=physical_inputs(plan,a.grid_dir/'native-parents')
    manifest_spec=json.loads(DEFAULT.read_bytes());m=BASE/manifest_spec['frozen_model_manifest']
    check(digest(m)==manifest_spec['frozen_model_manifest_sha256'],'Different original model')
    manifest=json.loads(m.read_bytes())
    for n,h in manifest['source_fields_sha256'].items():check(digest(a.cache/n)==h,'Different geometric coefficients '+n)
    receipt=dict(schema='q151-registered-synchronous-spring-and-two-releases-v1',producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,
                 original=plan['original'],stage='signed original histories',histories={},branches={})
    def flush():save(a.out/'compliant_sync_release_summary.json',receipt)
    restored,previous=recover(a,plan,receipt)
    receipt['branches']=dict(previous.get('branches',{}));receipt['releases']=dict(previous.get('releases',{}))
    for key in ('frame','reference_arrays'):
        if key in previous:receipt[key]=previous[key]
    flush()
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('Saved source tiles and branch checkpoints are resumable')
    with tempfile.TemporaryDirectory(prefix='q151-compliant-sync-') as td:
        before=[Path(n).stem for n in cycle['model_source_sha256'] if Path(n).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        seen=loaded_sources(frozen,cycle['model_source_sha256'],(FreeShell,Contact,Experiment,Q151Geometry),before)
        check(seen['actual_files_match_signed'],'Different live physical coefficient modules')
        p=argparse.Namespace(**cycle['parameters'])
        check((p.h,p.gap,p.end,p.K,p.M,p.nr,p.nt,p.contact_radial,p.contact_angular,p.penalty,p.radius,p.finger_stiffness,p.gtol)==
              (plan['thickness_mm'],'compliant','sync',12,8,16,128,48,1536,128.,10.,1.,2.e-5),'Different spring or shell model')
        geo=Q151Geometry.from_cache(a.cache)
        sh=FreeShell(a.cache,p.nr,p.nt,p.K,p.M,p.h,grid_dir=a.grid_dir);sh._geom=geo
        cp=Contact(sh,p.contact_radial,p.contact_angular,p.radius);ex=Experiment(sh,cp,p)
        A,W,H=ex.constraint_rows,ex.W,sh.reference_stiffness()
        R=ex.Wrel
        if restored:
            check(set(restored)=={'A','W','H0','W_polar'},'Incomplete retained original chart')
            a0,w0,h0=(restored[n] for n in ('A','W','H0'))
            delta=H-h0
            check(a0.shape==A.shape and w0.shape==W.shape and h0.shape==H.shape and
                  max(np.linalg.norm(A-a0,axis=1)/np.linalg.norm(a0,axis=1))<2.e-10 and np.linalg.norm(delta)<2.e-8*np.linalg.norm(h0)
                  and np.linalg.norm(w0.T@delta@w0,2)<2.e-4*max(1.,np.linalg.norm(w0.T@h0@w0,2)),'Different rebuilt physical chart')
            R=restored['W_polar']
            check(R.shape==(627,621) and np.linalg.norm(R.T@delta@R,2)<2.e-4*max(1.,np.linalg.norm(R.T@h0@R,2)),
                  'Different recovered polar-release natural metric')
            A,W,H=a0,w0,h0;ex.constraint_rows=A;ex.W=W;ex.Wrel=R
        check(A.shape==(7,627) and W.shape==(627,620) and R.shape==(627,621) and np.linalg.matrix_rank(W)==620
              and np.linalg.matrix_rank(R)==621 and np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1.e-7
              and np.max(abs((A[:6]/np.linalg.norm(A[:6],axis=1)[:,None])@R))<1.e-7 and np.allclose(cp.rest_centers,cycle['rest_centers_mm'],rtol=1.e-10,atol=1.e-9)
              and np.isclose(sh.natural_C,cycle['natural_projected_C_mm'],rtol=1.e-10,atol=1.e-10),'Wrong native actuation or lobe')
        receipt['reference_arrays']=preserve_arrays(a.out,dict(A=A,W=W,H0=H,W_polar=R))
        contract=dict(A_sha256=raw(A),W_sha256=raw(W),H0_sha256=raw(H),W_polar_sha256=raw(R),geometry=manifest['source_fields_sha256'],
                      model=cycle['model_source_sha256'],source=plan['original'],producer_sha256=receipt['producer_sha256'],
                      K=12,M=8,h_mm=p.h,contact=[48,1536,p.penalty,p.finger_stiffness],gap=p.gap,end=p.end)
        identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        receipt['frame']=dict(W_sha256=raw(W),A_sha256=raw(A),H0_sha256=raw(H),shell_allowed=620,free_fingers=2,complete_allowed=622,polar_shape=621,polar_complete=629,waist_complete=620,W_polar_sha256=raw(R))
        receipt['actual_model_files']=seen;flush()
        ctx=SimpleNamespace(p=p,ex=ex,sh=sh,W=W,cp=cp,out=a.out,producer=receipt['producer_sha256'],identity=identity,
                            contract=contract,report=receipt,flush=flush,guard=guard)
        controls={};native=ShellRule(None,'native16x128')
        for name,(x,d,row) in rows.items():
            ctrl=LoadedControl(sh,ex,cp,W,p,np.deg2rad(row['theta_deg']),identity)
            controls[name]=ctrl
            u,g=sh.energy_gradient(x);v=sh.strains(x)
            details=dict(membrane_J=v['membrane_J'],bending_J=v['bending_J'],shell_J=v['total_J'],min_area_ratio=v['min_area_ratio'],
                     quadrature_strain_extrema={f+'_'+j:v[('mid' if f=='middle' else f)+'_'+j] for f in ('middle','exterior','interior') for j in ('min','max')})
            native.bind_signed(x,u,g,details);_,gn,ob=ctrl.read(native,x,d)
            check(len(gn)==622 and ctrl.allowed(ob) and np.allclose(ob['finger_N'],[f['outward_center_force_N'] for f in row['fingers']],atol=2.e-7,rtol=2.e-7)
                  and max(abs(gn[-2:]))<=p.gtol,'Different recorded native spring balance')
            for field in ('membrane_J','bending_J','contact_J','finger_J','total_potential_J','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm'):
                check(np.isclose(ob[field],row[field],rtol=2.e-7,atol=2.e-9),'Different native historical read '+field)
            receipt['histories'][name]=dict(origin=plan['states'][name],native=ob,original_native_gradient_inf=row['grad_inf_scaled'])
        available=max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.);budget=min(available,a.kernel_cache_mib)
        class SeededRule(ShellRule):
            def __call__(self,x):
                key=raw(x)
                if key in getattr(self,'pinned',{}) and key not in self.values:self.values[key]=self.pinned[key]
                return super().__call__(x)
        def rule(nt,cap,order,share):
            geometry=StreamedShell(sh,SimpleNamespace(geometry=geo),None,'source',nt,None,cap,order,a.grid_dir,
                                   share*budget,a.tile_rings,guard)
            return SeededRule(geometry,f'g{order}t{nt}')
        high=rule(512,32,5,.66);high.pinned={};mixed=rule(256,16,3,.34)
        try:
            checkpoint=a.out/'native_source_tiles.npz'
            fields={k:x for k,(x,d,row) in rows.items()};fields['native_polar45']=negative[0]
            vals,stats=evaluate_many(high.stream,fields,contract,checkpoint=checkpoint,
                                     restore=checkpoint if previous and checkpoint.is_file() else None,save_every=32)
            receipt['geometry_sharing']={k:stats[k] for k in ('source_states','new_geometry_tiles','restored_tiles','elapsed_seconds')}
            seeds={};states={}
            for name,(x,d,row) in rows.items():
                u,g,props=vals[name];high.bind_signed(x,u,g,props)
                seeds[name]=controls[name].read(high,x,d);ob=seeds[name][2]
                dest=a.out/'original_source_fields'/name;dest.mkdir(parents=True,exist_ok=True)
                refs=preserve_arrays(dest,dict(x=x,d=d,shell_gradient=g))
                receipt['histories'][name].update(same_original_field_on_G5=ob,source_stationary=controls[name].allowed(ob),
                      complete_shell_inf=float(max(abs(seeds[name][1][:-2]))),net_spring_residual_N=seeds[name][1][-2:].tolist(),
                      signed_source_fields=dict(directory=str(dest.relative_to(a.out)),files=refs,shell_energy_Nmm=u,shell_fields=props))
            from contact_source_release_measured_control_4f20805d import ReleaseControl
            rx,tail,native_release=negative
            released=ReleaseControl(sh,ex,cp,p,np.deg2rad(45.),identity,'polar',R,A[:6])
            if raw(rx) not in native.values:
                energ,grad=sh.energy_gradient(rx);strain=sh.strains(rx)
                props=dict(membrane_J=strain['membrane_J'],bending_J=strain['bending_J'],shell_J=strain['total_J'],
                           min_area_ratio=strain['min_area_ratio'],quadrature_strain_extrema={})
                native.bind_signed(rx,energ,grad,props)
            _,_,native_read=released.read(native,rx,tail)
            check(released.allowed(native_read) and
                  np.isclose(native_read['total_potential_J'],native_release['total_potential_J'],atol=5.e-12,rtol=2.e-7) and
                  np.allclose(native_read['finger_N'],[f['outward_center_force_N'] for f in native_release['fingers']],atol=2.e-7,rtol=2.e-7),
                  'Rebuilt original world pose and spring travels do not reproduce the native released point')
            u,g,props=vals['native_polar45'];high.bind_signed(rx,u,g,props)
            _,gr,source_read=released.read(high,rx,tail)
            check(gr.shape==(629,), 'Original polar field lacks an allowed derivative')
            dest=a.out/'original_source_fields'/'native_polar45'; dest.mkdir(parents=True,exist_ok=True)
            refs=preserve_arrays(dest,dict(x=rx,extra=tail,shell_gradient=g,full_released_gradient=gr))
            receipt['original_polar_release_on_source']=dict(origin=plan['original_negative_release'],native=native_read,
                      same_field_G5=source_read,source_stationary=released.allowed(source_read),arrays=refs,
                      scope='The negative classification belongs to the native spectrum. The G5 observation here contains a full gradient at that same released field. The two new releases start from the separately corrected held field.')
            receipt['stage']='all registered histories read on independent G5 source';flush()
            for name in plan['correct']:
                q=plan['states'][name]
                z,d,s=correct_one(ctx,name,q,rows[name],controls[name],high,mixed,rule,seeds[name])
                states[name]=(z,d,s)
            fine=high
            done=[]
            for name in plan['correct']:
                z,travel,row=states[name];complete=row['stage']=='complete';done.append(complete)
                if complete and name in plan['release_after']:
                    from contact_source_releases_measured_4f20805d import sample_parent
                    root=a.out/'branches'/name;pointer=row['last_field']
                    check(digest(root/pointer['file'])==pointer['state_sha256'] and
                          raw(z)==row['final']['x_sha256'] and raw(travel)==row['final']['d_sha256'],
                          'Released hands must start at the actual accepted outgoing 45-degree branch')
                    registered=dict(stationary_on_fine_rule=controls[name].allowed(row['final']),actual=row['final'],
                            endpoint=str((root/pointer['file']).relative_to(a.out)),theta_deg=plan['states'][name]['theta_deg'])
                    with np.load(root/row['terminal_arrays']['files']['shell_gradient']['path'],allow_pickle=False) as arr:
                        gs=arr['values'].copy()
                    gspec=row['terminal_arrays']['files']['shell_gradient']
                    check(digest(root/gspec['path'])==gspec['npz_sha256'] and raw(gs)==gspec['raw_sha256'],
                          'Wrong final held source derivative before actual release')
                    ob=row['final'];keys=('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')
                    fine.bind_signed(z,ob['shell_J']*1000.,gs,{k:ob[k] for k in keys})
                    fine.pinned[raw(z)]=fine.values[raw(z)]
                    def restore(index):
                        check(index==9,'Wrong held endpoint for release')
                        return z.copy(),travel.copy(),registered
                    def blind(axis):
                        nt,cap,order={'radial_probe':(512,16,3),'angular_probe':(256,32,5)}[axis]
                        return rule(nt,cap,order,0.)
                    history=SimpleNamespace(out=a.out,restore=restore)
                    for kind in plan['release_after'][name]:
                        guard()
                        state=sample_parent(history,9,kind,sh,ex,cp,p,identity,mixed,fine,blind,guard)
                        path=a.out/'release_source'/('009-'+kind)/'progress.json'
                        item=dict(stage=state['stage'],complete=bool(state.get('complete')),source=state['origin'],
                                  progress_file=str(path.relative_to(a.out)),progress_sha256=digest(path),
                                  held_spectrum=row['spectrum_head'],held_spectrum_refinement=row.get('same_field_switch_refinement'))
                        if item['complete']:
                            ob=state['observed'];last=state['attempts'][state['chosen']]
                            state_dir=path.parent
                            for field in ('state','lowest_mode'):
                                filename=last[field]
                                check(Path(filename).name==filename and filename.endswith('.npz') and
                                      digest(state_dir/filename)==filename[:-4],
                                      'Missing or different completed release field or mode')
                            with np.load(state_dir/last['state'],allow_pickle=False) as f:
                                released,extra=f['x'],f['extra']
                                check(released.shape==(627,) and extra.shape==((8,) if kind=='polar' else (0,))
                                      and raw(released)==last['x_sha256']==ob['x_sha256'] and
                                      raw(extra)==last['extra_sha256']==ob['extra_sha256'],
                                      'The released field differs from its accepted measured endpoint')
                            with np.load(state_dir/last['lowest_mode'],allow_pickle=False) as f:
                                mode=f['mode']
                                check(mode.shape==(last['spectrum']['dimension'],) and
                                      mode.size==(629 if kind=='polar' else 620) and np.isfinite(mode).all()
                                      and abs(np.linalg.norm(mode)-1.)<1.e-8,'Wrong completed release mode')
                            item.update(observed={k:ob[k] for k in ('projected_inf','projected_l2','constraint_residual','proper_pose',
                                'amplitude_ratio','C_over_C0','shell_J','membrane_J','bending_J','total_potential_J',
                                'finger_N','finger_travel_mm','pose_rotation_rad','pose_translation_mm','x_sha256','extra_sha256')},
                                shape=state['shape'],final_array=last['state'],spectrum=state['spectrum_classification'],
                                full_spectrum_dimension=last['spectrum']['dimension'],minimum_eigenvalue=last['spectrum']['smallest'],
                                exact_pose_orbit_check=last['spectrum'].get('two_sphere_axis_orbit'),
                                face_grid=state['face_grid'],faces=state['fine_faces'],source_axes=state['source_axes'])
                        receipt['releases'][kind]=item;flush()
                        done.append(item['complete'])
                elif not complete and name in plan['release_after']:
                    receipt['release_pending']='The actual held outgoing 45-degree branch has no fine-rule equilibrium yet.';flush()
            receipt['stage']='complete' if all(done) else 'one or more source equilibria unresolved';flush()
            return 0 if all(done) else 2
        finally:high.stream.close();mixed.stream.close()


def receive_native_endpoints(args):
    if args.native_endpoint_plan is None:return
    stage=args.out/'native_endpoints'
    stage.mkdir(parents=True,exist_ok=True)
    receipt=dict(plan_sha256=args.native_endpoint_plan_sha256,reader_sha256=args.native_endpoint_reader_sha256,
                 stage='starting independent original sixteen-cycle endpoint read',primary_result_unchanged=True)
    try:
        reader=BASE/'scripts'/'contact_actual_native_sixteen_endpoints_4f20805d.py'
        check(digest(reader)==args.native_endpoint_reader_sha256 and digest(args.native_endpoint_plan)==args.native_endpoint_plan_sha256,
              'Different independently signed endpoint reader or 16-case registration')
        registered=json.loads(args.native_endpoint_plan.read_bytes())['cases']
        dest=args.grid_dir/'held-native-archives';dest.mkdir(exist_ok=True,parents=True)
        for c in registered:
            leaf=str(c['r']['artifact_id'])+'.zip';src=args.grid_dir/'native-parents'/leaf
            if src.is_file() and not (dest/leaf).exists() and digest(src)==c['r']['zip_sha256']:
                try:os.link(src,dest/leaf)
                except OSError:pass
        command=[sys.executable,str(reader),'--cache',str(args.cache),'--grid-dir',str(args.grid_dir),'--out',str(stage),
                 '--plan',str(args.native_endpoint_plan),'--plan-sha256',args.native_endpoint_plan_sha256]
        if args.native_endpoint_resume_id:
            command+=['--resume-artifact-id',str(args.native_endpoint_resume_id),'--resume-zip-sha256',args.native_endpoint_resume_zip]
        child=subprocess.Popen(command,start_new_session=True)
        try:
            code=child.wait(timeout=1200.)
        except subprocess.TimeoutExpired:
            os.killpg(child.pid,signal.SIGKILL)
            child.wait()
            raise TimeoutError('Independent native endpoint read reached 1200 seconds')
        receipt.update(exit_status=code,stage='completed independent reader' if code==0 else 'independent reader returned nonzero')
    except Exception as exc:
        receipt.update(stage='independent native endpoint read incomplete',type=type(exc).__name__,message=str(exc)[:420])
    summary=stage/'native_endpoint_closure_summary.json'
    if summary.is_file():receipt['partial_or_final_summary_sha256']=digest(summary)
    save(args.out/'native_endpoint_reader_status.json',receipt)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','out','grid-dir','plan'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=6500.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--resume-artifact-id',type=int);parser.add_argument('--resume-zip-sha256')
    parser.add_argument('--native-endpoint-plan',type=Path)
    parser.add_argument('--native-endpoint-plan-sha256');parser.add_argument('--native-endpoint-reader-sha256')
    parser.add_argument('--native-endpoint-resume-id',type=int);parser.add_argument('--native-endpoint-resume-zip')
    a=parser.parse_args()
    if not (bool(a.native_endpoint_plan)==bool(a.native_endpoint_plan_sha256)==bool(a.native_endpoint_reader_sha256)) or (
            bool(a.native_endpoint_resume_id)!=bool(a.native_endpoint_resume_zip)):
        parser.error('Incomplete independent endpoint registration or recovery')
    if bool(a.resume_artifact_id)!=bool(a.resume_zip_sha256) or min(a.minutes,a.tile_rings)<=0 or a.kernel_cache_mib<0:
        parser.error('Invalid signed partial or resource budget')
    try:return run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc)[:450],
                frames=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name) for f in traceback.extract_tb(exc.__traceback__)[-6:]]))
        raise
    finally:
        try:receive_native_endpoints(a)
        except Exception as exc:
            print('Independent native endpoint reader did not publish its status:',type(exc).__name__,str(exc)[:200],file=sys.stderr)


if __name__=='__main__':sys.exit(main())
