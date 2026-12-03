"""Measure actual soft-finger thin-shell histories together and correct only the registered physical candidates."""
import argparse
from hashlib import sha256
from io import BytesIO
import gzip
import json
import os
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
    if p['thickness_mm']==.2:
        ext=original['loaded_extrema']
        check(original['compact_csv_sha256']==p['compact_curve_sha256'] and p['correct']==['return295','out295']
              and ext['drive_torque_Nm']['max_abs'][0]==ext['minus_force_N']['max'][0]==ss['return295']['index']
              and ext['amplitude_ratio']['min'][0]==ss['minimum_amplitude']['index']
              and (ss['out295']['index'],ss['return295']['index'],ss['return_zero']['index'])==(59,85,144)
              and ss['out295']['theta_deg']==ss['return295']['theta_deg']==295.,'Different soft-finger branch pair')
    else:
        ext=original['sampled_whole_cycle_sensor_extrema']
        check(p['thickness_mm']==.4 and p['correct']==['minimum_amplitude']
              and ext['min_true_two_component_amplitude_ratio'][0]==ss['minimum_amplitude']['index']==54
              and ext['minus_hand_force_N'][0]==ss['force_candidate']['index']
              and original['independent_whole_loaded_cycle_peaks']['surface_abs']['fine']['index']==ss['surface_candidate']['index']
              and any(v['sha256']==p['compact_curve_sha256'] for k,v in original['source']['small_output_members'].items()
                      if k.endswith('contact_held_complete_curve_small.csv')),'Different compliant extrema')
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
              and row['drive_torque_Nm']==q['torque_Nm'],'Different physical historical state '+name)
        rows[name]=(x,d,row)
    return cycle,rows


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
        previous=json.loads(z.read('soft_history_summary.json'))
        check(previous['producer_sha256']==receipt['producer_sha256'] and previous['plan_sha256']==receipt['plan_sha256'],
              'Different signed soft-branch calculation')
        for n,s in previous.get('reference_arrays',{}).items():
            b=z.read(s['path']);check(sha256(b).hexdigest()==s['npz_sha256'],'Wrong original chart object')
            dst=a.out/s['path'];dst.parent.mkdir(exist_ok=True,parents=True);dst.write_bytes(b)
            with np.load(BytesIO(b),allow_pickle=False) as v:frame[n]=v['values'].copy()
            check(raw(frame[n])==s['raw_sha256'] and list(frame[n].shape)==s['shape'],'Wrong original chart')
        for zi in z.infolist():
            f=Path(zi.filename)
            if zi.is_dir() or f.is_absolute() or '..' in f.parts:continue
            if f.parts==('native_source_tiles.npz',) or (len(f.parts)>=3 and f.parts[0]=='branches' and f.parts[1] in plan['correct']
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
    vals=[('finger_J',a['finger_J'],b['finger_J'])]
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
        check(spectrum['dimension']==623 and abs(spectrum['projected_inf']-b['final']['projected_inf'])<1.e-8,
              'Incomplete or different 621 shell plus two spring spectrum')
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
                      and digest(root/'spectrum.json')==old['spectrum_sha256'] and old['spectrum_head']['dimension']==623,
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
    check(len(gp)==623 and abs(max(abs(gp))-final['projected_inf'])<1.e-9,'Wrong complete moving-finger derivative')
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
    plan=json.loads(a.plan.read_bytes());cycle,rows=physical_inputs(plan,a.grid_dir/'native-parents')
    manifest_spec=json.loads(DEFAULT.read_bytes());m=BASE/manifest_spec['frozen_model_manifest']
    check(digest(m)==manifest_spec['frozen_model_manifest_sha256'],'Different original model')
    manifest=json.loads(m.read_bytes())
    for n,h in manifest['source_fields_sha256'].items():check(digest(a.cache/n)==h,'Different geometric coefficients '+n)
    receipt=dict(schema='q151-two-compliant-finger-historical-source-reception-v1',producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,
                 original=plan['original'],stage='signed original histories',histories={},branches={})
    def flush():save(a.out/'soft_history_summary.json',receipt)
    restored,previous=recover(a,plan,receipt)
    receipt['branches']=dict(previous.get('branches',{}))
    for key in ('frame','reference_arrays'):
        if key in previous:receipt[key]=previous[key]
    flush()
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('Saved source tiles and branch checkpoints are resumable')
    with tempfile.TemporaryDirectory(prefix='q151-thin-compliant-') as td:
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
              (plan['thickness_mm'],'compliant','free',12,8,16,128,48,1536,128.,10.,1.,2.e-5),'Different spring or shell model')
        geo=Q151Geometry.from_cache(a.cache)
        sh=FreeShell(a.cache,p.nr,p.nt,p.K,p.M,p.h,grid_dir=a.grid_dir);sh._geom=geo
        cp=Contact(sh,p.contact_radial,p.contact_angular,p.radius);ex=Experiment(sh,cp,p)
        A,W,H=ex.constraint_rows,ex.W,sh.reference_stiffness()
        if restored:
            check(set(restored)=={'A','W','H0'},'Incomplete retained original chart')
            a0,w0,h0=(restored[n] for n in ('A','W','H0'))
            delta=H-h0
            check(a0.shape==A.shape and w0.shape==W.shape and h0.shape==H.shape and
                  max(np.linalg.norm(A-a0,axis=1)/np.linalg.norm(a0,axis=1))<2.e-10 and np.linalg.norm(delta)<2.e-8*np.linalg.norm(h0)
                  and np.linalg.norm(w0.T@delta@w0,2)<2.e-4*max(1.,np.linalg.norm(w0.T@h0@w0,2)),'Different rebuilt physical chart')
            A,W,H=a0,w0,h0;ex.constraint_rows=A;ex.W=ex.Wrel=W
        check(W.shape==(627,621) and np.linalg.matrix_rank(W)==621 and np.allclose(cp.rest_centers,cycle['rest_centers_mm'],rtol=1.e-10,atol=1.e-9)
              and np.isclose(sh.natural_C,cycle['natural_projected_C_mm'],rtol=1.e-10,atol=1.e-10),'Wrong native actuation or lobe')
        receipt['reference_arrays']=preserve_arrays(a.out,dict(A=A,W=W,H0=H))
        contract=dict(A_sha256=raw(A),W_sha256=raw(W),H0_sha256=raw(H),geometry=manifest['source_fields_sha256'],
                      model=cycle['model_source_sha256'],source=plan['original'],producer_sha256=receipt['producer_sha256'],
                      K=12,M=8,h_mm=p.h,contact=[48,1536,p.penalty,p.finger_stiffness],gap=p.gap,end=p.end)
        identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        receipt['frame']=dict(W_sha256=raw(W),A_sha256=raw(A),H0_sha256=raw(H),shell_allowed=621,free_fingers=2,complete_allowed=623)
        receipt['actual_model_files']=seen;flush()
        ctx=SimpleNamespace(p=p,ex=ex,sh=sh,W=W,cp=cp,out=a.out,producer=receipt['producer_sha256'],identity=identity,
                            contract=contract,report=receipt,flush=flush,guard=guard)
        controls={};native=ShellRule(None,'native16x128')
        for name,(x,d,row) in rows.items():
            ctrl=LoadedControl(sh,ex,cp,W,p,np.deg2rad(row['theta_deg']),identity)
            ctrl.refine_contact_switch=True
            controls[name]=ctrl
            u,g=sh.energy_gradient(x);v=sh.strains(x)
            details=dict(membrane_J=v['membrane_J'],bending_J=v['bending_J'],shell_J=v['total_J'],min_area_ratio=v['min_area_ratio'],
                     quadrature_strain_extrema={f+'_'+j:v[('mid' if f=='middle' else f)+'_'+j] for f in ('middle','exterior','interior') for j in ('min','max')})
            native.bind_signed(x,u,g,details);_,gn,ob=ctrl.read(native,x,d)
            check(len(gn)==623 and ctrl.allowed(ob) and np.allclose(ob['finger_N'],[f['outward_center_force_N'] for f in row['fingers']],atol=2.e-7,rtol=2.e-7)
                  and max(abs(gn[-2:]))<=p.gtol,'Different recorded native spring balance')
            for field in ('membrane_J','bending_J','contact_J','finger_J','total_potential_J','drive_torque_Nm'):
                check(np.isclose(ob[field],row[field],rtol=2.e-7,atol=2.e-9),'Different native historical read '+field)
            receipt['histories'][name]=dict(origin=plan['states'][name],native=ob,original_native_gradient_inf=row['grad_inf_scaled'])
        available=max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.);budget=min(available,a.kernel_cache_mib)
        def rule(nt,cap,order,share):
            geometry=StreamedShell(sh,SimpleNamespace(geometry=geo),None,'source',nt,None,cap,order,a.grid_dir,
                                   share*budget,a.tile_rings,guard)
            return ShellRule(geometry,f'g{order}t{nt}')
        high=rule(512,32,5,.66);mixed=rule(256,16,3,.34)
        try:
            checkpoint=a.out/'native_source_tiles.npz'
            vals,stats=evaluate_many(high.stream,{k:x for k,(x,d,row) in rows.items()},contract,checkpoint=checkpoint,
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
            receipt['stage']='all registered histories read on independent G5 source';flush()
            for name in plan['correct']:
                q=plan['states'][name]
                z,d,s=correct_one(ctx,name,q,rows[name],controls[name],high,mixed,rule,seeds[name])
                states[name]=(z,d,s)
            if len(states)==2 and all(rec[2]['stage']=='complete' for rec in states.values()):
                xa,da,sa=states['out295'];xb,db,sb=states['return295']
                check(controls['out295'].operator_identity==controls['return295'].operator_identity,'Different control or coordinates at branch pair')
                shape=sh.basis.apply(xa-xb)
                from contact_loaded_tangent_4f20805d import visit
                ca=controls['out295']
                ai,am=visit(cp,xa,ca.theta,da,p.penalty,1.e-8,None,guard=guard)
                bi,bm=visit(cp,xb,ca.theta,db,p.penalty,1.e-8,None,guard=guard)
                if raw(xa)==raw(xb) and raw(da)==raw(db):middle=sa['final']
                else:middle=ca.read(high,.5*(xa+xb),.5*(da+db))[2]
                receipt['same_control_corrected_pair']=dict(theta_deg=295.,out_index=59,return_index=85,
                        source_chart=controls['out295'].operator_identity,exact_same_x=raw(xa)==raw(xb),exact_same_travel=raw(da)==raw(db),
                        native_six_material_jet_max_norm=np.max(np.linalg.norm(shape,axis=-1),axis=(1,2)).tolist(),
                        finger_absolute_travel_difference_mm=np.abs(da-db).tolist(),
                        quantities_out_vs_return=richer_comparison(compare_values,sa['final'],sb['final']),
                        active_material_nodes=dict(outgoing=am,returning=bm,symmetric_difference=len(ai^bi)),
                        actual_coefficient_and_travel_midpoint_G5=middle,
                        spectra=dict(outgoing=sa['spectrum_head'],returning=sb['spectrum_head']),
                        scope='Two independent corrections from the actual stored historical fields at the same signed control. The continuation branch and mechanical loop work are separate measurements.')
            complete=all(s[2]['stage']=='complete' for s in states.values())
            receipt['stage']='complete' if complete else 'one or more source equilibria unresolved';flush()
            return 0 if complete else 2
        finally:high.stream.close();mixed.stream.close()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','out','grid-dir','plan'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=6500.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--resume-artifact-id',type=int);parser.add_argument('--resume-zip-sha256')
    a=parser.parse_args()
    if bool(a.resume_artifact_id)!=bool(a.resume_zip_sha256) or min(a.minutes,a.tile_rings)<=0 or a.kernel_cache_mib<0:
        parser.error('Invalid signed partial or resource budget')
    try:return run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc)[:450],
                frames=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name) for f in traceback.extract_tb(exc.__traceback__)[-6:]]))
        raise


if __name__=='__main__':sys.exit(main())
