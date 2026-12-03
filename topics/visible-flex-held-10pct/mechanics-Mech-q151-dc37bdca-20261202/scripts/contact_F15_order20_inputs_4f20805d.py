"""Recover one signed K16 field and its original K12 reference arrays entirely within the runner."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw


def archived(plan,cache):
    receipt=BASE/plan['receipt_path']
    check(digest(receipt)==plan['receipt_sha256'],'Official receipt SHA differs')
    run=json.loads(receipt.read_bytes())
    check(run['run_id']==str(plan['run']) and run['source_sha']==plan['source_sha'] and run['case']==plan['case']
          and run['solver_step']=='success','Wrong originating workflow or incomplete solve')
    folder=cache/'signed-source-parents';folder.mkdir(parents=True,exist_ok=True)
    archive=folder/(str(plan['artifact_id'])+'.zip')
    if not archive.exists():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(folder),str(plan['artifact_id'])],check=True)
    check(archive.stat().st_size==plan['zip_bytes'] and digest(archive)==plan['zip_sha256'],'Different source artifact')
    return run,ZipFile(archive)


def member(z,run,path):
    data=z.read(path);m=run['outputs'][path]
    check(len(data)==m['bytes'] and sha256(data).hexdigest()==m['sha256'],'Signed bytes differ: '+path)
    return data


def load(path,plan_sha,cache):
    check(digest(path)==plan_sha,'Different K16 adjacent-space request')
    plan=json.loads(path.read_bytes());src=plan['K16'];run,archive=archived(src,cache)
    with archive as z:
        s=json.loads(member(z,run,'summary.json'))
        check(run['script_sha256']==s['producer_sha256']==src['producer_sha256'] and
              run['outputs']['summary.json']['sha256']==src['summary_sha256'] and
              s['stage']=='complete' and s['direction']==plan['direction'] and
              s['spectrum_head']['classification']==src['old_spectrum'] and src['old_spectrum'] in
              ('resolved_positive','inconclusive_active_set_switch_at_probe') and s['spectrum_head']['dimension']==825
              and s['spectrum_head']['active_side_lowest']==src['old_active_side_lowest'] and s['spectrum_head']['tolerance']==src['old_tolerance']
              and s['nesting']['fine_W_sha256']==src['old_W_sha256']
              and s['final']['proper_pose'] and s['final']['projected_inf']<=2.e-5,
              'Wrong signed K16 source equilibrium, direction or stability')
        check(s['result_sha256']==run['outputs']['result.json']['sha256']==src['detailed_sha256'],
              'Different K16 full spectrum receipt')
        detail=json.loads(member(z,run,'result.json'))
        sp=detail['spectrum']
        check(all(sp[k]==s['spectrum_head'][k] for k in ('classification','dimension','active_side_lowest','tolerance','projected_inf')),
              'K16 complete matrix and summary disagree')
        s['signed_full_spectrum']=sp
        s['prior_updates']=detail['newton_or_lbfgs']
        s['prior_peak_locations']={k:detail.get(k,{}).get('extrema',{}) for k in ('detailed_48x512','K12_detailed_48x512')}
        s['prior_phase_seconds']={k:v for k,v in detail.items() if 'seconds' in k or 'timing' in k}
        s['prior_phase_seconds']['contact_assembly_seconds']=sp['contact_assembly']['geometry_seconds']
        s['prior_phase_seconds']['original_contact_gradient_probes_s']=sp['original_contact_gradient_validation']['calibration_seconds']
        s['prior_output_times']={i.filename:list(i.date_time) for i in z.infolist() if i.filename in
                ('progress.json','summary.json','result.json') or i.filename.startswith('completed/')}
        ep=s['endpoint']
        check(ep==src['endpoint'] and run['outputs'][ep]['sha256']==src['endpoint_sha256'],'Different K16 endpoint')
        with np.load(BytesIO(member(z,run,ep)),allow_pickle=False) as npz:
            check({k+'.npy':raw(npz[k]) for k in npz.files}==run['outputs'][ep]['npy_raw_payload_sha256'],
                  'Different raw K16 coefficient or metadata')
            x,d=npz['x'].copy(),npz['d'].copy();meta=json.loads(npz['metadata'].item())
        check(meta['rule']=='K16-g5t512' and s['final']==meta['observed'] and meta['x_sha256']==raw(x)==src['x_sha256']
              and meta['d_sha256']==raw(d) and x.shape==(831,) and d.shape==(2,) and not d.any()
              and meta['model_contract']['W_sha256']==s['nesting']['fine_W_sha256'],'Wrong K16 coordinate contract')
    # #29 preserved the K12 reference arrays with the same exact A/W as both #26 parents.
    ref=BASE/'parameters/contact_F15_nonstationary_surface_peak80_G5_4f20805d.json'
    check(digest(ref)=='6e6177b9b0d2dd936e79be714fc0e3c885ff9bf01450dbcef1c16225eea5d163','Original frame plan differs')
    orig,original_archive=archived(json.loads(ref.read_bytes()),cache)
    frame={}
    with original_archive as z:
        for k in ('A','W','H0'):
            name='reference_arrays/'+k+'.npz'
            with np.load(BytesIO(member(z,orig,name)),allow_pickle=False) as f:
                v=f['values'].copy()
            check(raw(v)==orig['outputs'][name]['npy_raw_payload_sha256']['values.npy'],'Different original frame '+k)
            frame[k]=v
    previous=meta['model_contract']['parent_model_contract']
    check(raw(frame['A'])==previous['A_sha256'] and raw(frame['W'])==s['nesting']['old_W_sha256'],
          'Wrong K12 reference for this actual K16 branch')
    return plan,s,meta,x,d,frame
