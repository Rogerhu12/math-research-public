"""Checkpoint and correct a fixed-pad held history with its 621 independent material coordinates."""
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from zipfile import ZipFile
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save,snapshot

def recover(a,plan,receipt):
    if not a.resume_artifact_id:return {},{}
    folder=a.grid_dir/'fixed-history-and-release-partial';folder.mkdir(exist_ok=True)
    pack=folder/(str(a.resume_artifact_id)+'.zip')
    if not pack.exists():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(folder),str(a.resume_artifact_id)],check=True)
    check(digest(pack)==a.resume_zip_sha256,'Different partial archive')
    frame={}
    with ZipFile(pack) as z:
        previous=json.loads(z.read('fixed_history_summary.json'))
        check(previous['producer_sha256']==receipt['producer_sha256'] and previous['plan_sha256']==receipt['plan_sha256'],
              'Different signed fixed-gap historical calculation')
        for n,s in previous.get('reference_arrays',{}).items():
            b=z.read(s['path']);check(sha256(b).hexdigest()==s['npz_sha256'],'Wrong original chart object')
            dst=a.out/s['path'];dst.parent.mkdir(exist_ok=True,parents=True);dst.write_bytes(b)
            with np.load(BytesIO(b),allow_pickle=False) as v:frame[n]=v['values'].copy()
            check(raw(frame[n])==s['raw_sha256'] and list(frame[n].shape)==s['shape'],'Wrong original chart')
        for zi in z.infolist():
            f=Path(zi.filename)
            if zi.is_dir() or f.is_absolute() or '..' in f.parts:continue
            release=(len(f.parts)>=3 and f.parts[0]=='release_source' and f.parts[1] in ('144-waist','144-polar')
                     and f.suffix in ('.npz','.json'))
            if release or (len(f.parts)>=3 and f.parts[0]=='branches' and f.parts[1] in plan['correct']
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
    b=dict(schema='q151-fixed-fingers-historical-source-state-v1',name=name,origin=q,stage='signed native starting field',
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
        check(spectrum['dimension']==621 and abs(spectrum['projected_inf']-b['final']['projected_inf'])<1.e-8,
              'Incomplete or different fixed-pad spectrum')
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
                      and digest(root/'spectrum.json')==old['spectrum_sha256'] and old['spectrum_head']['dimension']==621,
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
    gp=W.T@(gs+gc)
    check(len(gp)==621 and np.array_equal(travel,np.zeros(2)) and np.allclose(-gd,final['finger_N'],atol=2.e-8,rtol=2.e-7)
          and abs(max(abs(gp))-final['projected_inf'])<1.e-9,'Wrong fixed-gap material derivative or pad reaction')
    b['terminal_arrays']=dict(x_sha256=raw(z),d_sha256=raw(travel),files=preserve_arrays(root,dict(shell_gradient=gs,
              contact_gradient=gc,contact_travel_gradient=gd,projected_total=gp)))
    b['hand']=dict(fit=ex.iso.evaluate(z,ctrl.theta,stats),fingers=stats['fingers'])
    fields=[('loaded',q['index'],{'fingers':stats['fingers']},z,travel)]
    peaks={(nr,nt):read_level(sh,fields,nr,nt)[0] for nr,nt in ((24,512),(48,256),(48,512))}
    b['surface']=envelope(peaks[48,512]);b['peak_coordinates']=peaks[48,512]['extrema']
    b['face_sampling']=dict(radial=compare_envelopes(peaks[24,512],peaks[48,512]),
                            angular=compare_envelopes(peaks[48,256],peaks[48,512]))
    b['stage']='stationary source and peak reads saved';flush()
    return finish_spectrum(z,travel)

